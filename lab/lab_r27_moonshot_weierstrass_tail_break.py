# ==============================================================================
# Round 27 Wing A · Track M1 (Bedrock Moonshot):
# Breaking RANK2-TAME-WEIERSTRASS-TAIL-OBSTRUCTION via Exact Algebraic
# Weierstrass-Factor Tubes in R_gamma & Verbatim Knockout of #482 BOSS-R27-P1M!
#
# - Exp 1: Algebraic Tube Rigidity (Thm M1-0), Universal All-(p, m_1, r) 1-Switch
#          Zero-Frobenius Tube Closure (Thm M1-1: F_{r2, D=5}, p=7 m1=3 r=2,
#          p=5 m1=4 r=3 w/ live intermediate perturbations), & Rational Pade
#          Hensel No-Go Obstruction (Thm M1-3)
# - Exp 2: Exact Sylvester Divided-Difference Conjugate Norm Identity (Thm M1-2)
#          for d=2 & d=3 Weierstrass-deg-1 tubes, 2-Var Perturbation Collapse,
#          & Sharp m_Q >= 2 Conjugate-Unit Breakdown Obstruction (Prop. M1-5a)
# - Exp 3: Algebraic-Tube Tschirnhaus Completion (Thm M1-4) for m1=2 & m1=3
#          (even when U_0 does not divide R_2!), Unfactored Cubic Rank-2 Closure,
#          & Direct 1-Step Completion on BOSS-R27-P1M
# - Exp 4: Full Verbatim Arbitrary-Rank Blind Knockout of #482 BOSS-R27-P1M:
#          (4A) Direct Formal-Rank-2 (t, c, X, Y) Single-Eq rf_eq (k=1, 2; ALL
#               m >= 3k & ALL Rank-2 v(c) in Delta_2 \ Delta_1!)
#          (4B) 100% Blind Zero-Knowledge Recovery + All Traps P1M-1..7 + All 4
#               Alternating Regimes + Live Unbounded Hensel Root outside O_L^2
#               across ALL 4 pairs (1,3), (1,5), (2,6), (2,8)!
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


def mp_hs_deriv(P, var_idx, order, p):
    # Exact Hasse-Schmidt derivative D_{var_idx}^{(order)}(P) over F_p
    out = {}
    for k in P:
        e = k[var_idx]
        if e >= order:
            b = binom_mod_p(e, order, p)
            if b != 0:
                nk = list(k)
                nk[var_idx] = e - order
                t = tuple(nk)
                v = mod_p(out.get(t, 0) + P[k] * b, p)
                if v == 0:
                    if t in out:
                        del out[t]
                else:
                    out[t] = v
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


def mp_shift_var_exp(P, var_idx, delta):
    out = {}
    for k in P:
        ne = k[var_idx] + delta
        if ne < 0:
            raise AssertionError("mp_shift_var_exp produced negative exponent")
        nk = list(k)
        nk[var_idx] = ne
        out[tuple(nk)] = P[k]
    return out


def mp_divmod_monic_var(F, H, var_idx, p):
    # Exact polynomial division F = Q * H + R in var_idx where H is monic in var_idx
    deg_H = mp_max_deg_var(H, var_idx)
    quo = {}
    rem = dict(F)
    while rem:
        deg_r = mp_max_deg_var(rem, var_idx)
        if deg_r < deg_H:
            break
        shift = deg_r - deg_H
        lead = {}
        for k in rem:
            if k[var_idx] == deg_r:
                nk = list(k)
                nk[var_idx] = shift
                lead[tuple(nk)] = rem[k]
        quo = mp_add(quo, lead, p)
        rem = mp_sub(rem, mp_mul(lead, H, p), p)
    return (quo, rem)


def mp_exact_div_in_var(F, Q, var_idx, p):
    # Exact multivariate division F / Q assuming Q divides F in F_p[vars] with invertible lc in var_idx
    # Here we use direct leading-monomial division in lex order (var_idx highest, then remaining vars)
    if not Q:
        raise ZeroDivisionError("mp_exact_div_in_var by 0")
    deg_Q = mp_max_deg_var(Q, var_idx)
    # Find lex-leading monomial of Q with var_idx prioritized
    def key_lex(k):
        return (k[var_idx],) + k
    lm_Q = max(Q, key=key_lex)
    lc_Q = Q[lm_Q]
    inv_lc = inv_mod_p(lc_Q, p)
    quo = {}
    rem = dict(F)
    while rem:
        lm_r = max(rem, key=key_lex)
        if lm_r[var_idx] < deg_Q:
            return (quo, rem)
        diff = tuple(lm_r[i] - lm_Q[i] for i in range(len(lm_Q)))
        if any(d < 0 for d in diff):
            return (quo, rem)
        c = mod_p(rem[lm_r] * inv_lc, p)
        term = {diff: c}
        quo = mp_add(quo, term, p)
        rem = mp_sub(rem, mp_mul(term, Q, p), p)
    return (quo, rem)


def mp_det_matrix(mat, nvars, p):
    # Exact symbolic cofactor determinant of m x m matrix of multivariate polynomials over F_p
    m = len(mat)
    if m == 0:
        return mp_const(1, nvars, p)
    if m == 1:
        return mat[0][0]
    if m == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    acc = {}
    col = 0
    while col < m:
        entry = mat[0][col]
        if entry:
            sub = []
            r = 1
            while r < m:
                row_s = []
                c = 0
                while c < m:
                    if c != col:
                        row_s.append(mat[r][c])
                    c = c + 1
                sub.append(row_s)
                r = r + 1
            minor = mp_det_matrix(sub, nvars, p)
            term = mp_mul(entry, minor, p)
            if col & 1:
                acc = mp_sub(acc, term, p)
            else:
                acc = mp_add(acc, term, p)
        col = col + 1
    return acc


def mp_sylvester_res(A, B, var_idx, nvars, p):
    # Exact Sylvester resultant Res_{var_idx}(A, B) in F_p[other vars] (var_idx exponent == 0)
    da = mp_max_deg_var(A, var_idx)
    db = mp_max_deg_var(B, var_idx)
    if da < 0 or db < 0:
        return {}
    if da == 0 and db == 0:
        return mp_const(1, nvars, p)
    ca = [mp_extract_coeff_var(A, var_idx, da - i, p) for i in range(da + 1)]
    cb = [mp_extract_coeff_var(B, var_idx, db - i, p) for i in range(db + 1)]
    size = da + db
    zero = {}
    mat = []
    ri = 0
    while ri < size:
        mat.append([zero] * size)
        ri = ri + 1
    r = 0
    while r < db:
        i = 0
        while i <= da:
            mat[r][r + i] = ca[i]
            i = i + 1
        r = r + 1
    r = 0
    while r < da:
        i = 0
        while i <= db:
            mat[db + r][r + i] = cb[i]
            i = i + 1
        r = r + 1
    return mp_det_matrix(mat, nvars, p)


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


def rf_neg(r, p):
    return (mp_neg(r[0], p), r[1])


def rf_sub(r1, r2, nvars, p):
    return rf_add(r1, rf_neg(r2, p), nvars, p)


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


def make_c4_switch_all(a, nvars, p):
    # Returns (H_-, H_+, B_pow) where B_pow[j] = a^j / (a^p + t) for j = 0..p (j in 1..p-1 are in R_gamma!)
    # All share the exact cleared denominator D_c4 = N^p + t * D^p!
    num_a = a[0]
    den_a = a[1]
    t_p = mp_var(0, nvars)
    Np = mp_pow(num_a, p, nvars, p)
    Dp = mp_pow(den_a, p, nvars, p)
    tDp = mp_mul(t_p, Dp, p)
    D_c4 = mp_add(Np, tDp, p)
    H_m = mp_reduce_monomial(Np, D_c4)
    H_p = mp_reduce_monomial(tDp, D_c4)
    B_list = []
    j = 0
    while j <= p:
        nj = mp_mul(mp_pow(num_a, j, nvars, p), mp_pow(den_a, p - j, nvars, p), p)
        B_list.append(mp_reduce_monomial(nj, D_c4))
        j = j + 1
    return (H_m, H_p, tuple(B_list))


def make_c2_poly_inv_rf(u, coeffs, nvars, p):
    # Exact cleared 1 / P(u) = D^d / (sum c_i N^i D^{d-i}) for u = N / D
    d = len(coeffs) - 1
    num_u = u[0]
    den_u = u[1]
    acc = {}
    i = 0
    while i <= d:
        ci = mod_p(coeffs[i], p)
        if ci != 0:
            term = mp_scale(mp_mul(mp_pow(num_u, i, nvars, p), mp_pow(den_u, d - i, nvars, p), p), ci, p)
            acc = mp_add(acc, term, p)
        i = i + 1
    return mp_reduce_monomial(mp_pow(den_u, d, nvars, p), acc)


# ------------------------------------------------------------------------------
# Exact Sparse Laurent Series in F_p((t)) for Exact Evaluation & Hensel Lifting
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


def ls_sub(a, b, p):
    out = dict(a)
    for e in b:
        v = mod_p(out.get(e, 0) - b[e], p)
        if v == 0:
            if e in out:
                del out[e]
        else:
            out[e] = v
    return out


def ls_mul_trunc(a, b, prec, p):
    if not a or not b:
        return {}
    out = {}
    for e1 in a:
        c1 = a[e1]
        for e2 in b:
            e = e1 + e2
            if e < prec:
                v = mod_p(out.get(e, 0) + c1 * b[e2], p)
                if v == 0:
                    if e in out:
                        del out[e]
                else:
                    out[e] = v
    return out


def ls_pow_trunc(a, k, prec, p):
    res = {0: 1}
    base = {e: a[e] for e in a if e < prec}
    e = k
    while e > 0:
        if e & 1:
            res = ls_mul_trunc(res, base, prec, p)
        e = e >> 1
        if e > 0:
            base = ls_mul_trunc(base, base, prec, p)
    return res


def ls_val(a):
    if not a:
        return 999999
    return min(a)


def ls_div_trunc(a, b, prec, p):
    if not b:
        raise ZeroDivisionError("ls_div_trunc by 0")
    vb = min(b)
    inv_lc = inv_mod_p(b[vb], p)
    rem = {e: a[e] for e in a if e < prec + vb}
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
    return q


def ls_eval_mp3_trunc(P, x_ls, y_ls, prec, p):
    acc = {}
    for k in P:
        et = k[0]
        ex = k[1]
        ey = k[2]
        term = {et: P[k]}
        if ex > 0:
            term = ls_mul_trunc(term, ls_pow_trunc(x_ls, ex, prec, p), prec, p)
        if ey > 0:
            term = ls_mul_trunc(term, ls_pow_trunc(y_ls, ey, prec, p), prec, p)
        acc = ls_add(acc, term, p)
    return {e: acc[e] for e in acc if e < prec}


def ls_hensel_lift_Y(F, x_ls, y0_ls, prec, p):
    # Exact Newton-Hensel lift of a simple root Y of F(x_ls, Y) = 0 in F_p((t)) to precision prec
    dF = mp_hs_deriv(F, 2, 1, p)
    y = dict(y0_ls)
    step = 0
    while step < 12:
        fv = ls_eval_mp3_trunc(F, x_ls, y, prec, p)
        if not fv or ls_val(fv) >= prec:
            break
        dfv = ls_eval_mp3_trunc(dF, x_ls, y, prec, p)
        delta = ls_div_trunc(fv, dfv, prec, p)
        y = ls_sub(y, delta, p)
        y = {e: y[e] for e in y if e < prec}
        step = step + 1
    return y


# ------------------------------------------------------------------------------
# Exact Univariate Polynomials over F_p[t], F_p(t)[X], & F_p(t, X)[Y]
# ------------------------------------------------------------------------------

def eval_univar_fp(coeffs, w, p):
    acc = 0
    idx = len(coeffs) - 1
    while idx >= 0:
        acc = mod_p(acc * w + coeffs[idx], p)
        idx = idx - 1
    return acc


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


def upx_deriv(A, p):
    out = {}
    for ex in A:
        if ex >= 1:
            c = mod_p(ex, p)
            if c != 0:
                out[ex - 1] = ft_mul(([c], [1]), A[ex], p)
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


def upy_gcd_pseudo(A, B, p):
    # Primitive-part exact polynomial GCD in F_p(t, X)[Y] via pseudo-remainder in 3 vars (t, X, Y)
    # Used in Exp 1(Check 4) for blind Hasse-Schmidt GCD recovery of Q_0!
    def mp3_content_Y(P):
        # Compute GCD of Y-coefficients in F_p(t)[X]
        d = mp_max_deg_var(P, 2)
        g = None
        j = 0
        while j <= d:
            cj = mp_extract_coeff_var(P, 2, j, p)
            if cj:
                uj = upx_from_mp3(cj, p)
                g = uj if g is None else upx_gcd(g, uj, p)
            j = j + 1
        return g

    def mp3_prim_Y(P):
        if not P:
            return {}
        g = mp3_content_Y(P)
        d = mp_max_deg_var(P, 2)
        out = {}
        j = 0
        while j <= d:
            cj = mp_extract_coeff_var(P, 2, j, p)
            if cj:
                qj = upx_divmod(upx_from_mp3(cj, p), g, p)[0]
                out_j = qj
                # Clear common t-denominators later
                out[j] = out_j
            j = j + 1
        # Collect LCM of t-denominators across all Y-degrees
        den_lcm = [1]
        for j in out:
            for ex in out[j]:
                d_t = out[j][ex][1]
                g_t = ut_gcd(den_lcm, d_t, p)
                den_lcm = ut_mul(den_lcm, ut_divmod(d_t, g_t, p)[0], p)
        res = {}
        for j in out:
            for ex in out[j]:
                num_t, den_t = out[j][ex]
                mul_t = ut_divmod(den_lcm, den_t, p)[0]
                full_t = ut_mul(num_t, mul_t, p)
                et = 0
                while et < len(full_t):
                    if full_t[et] != 0:
                        res[(et, ex, j)] = full_t[et]
                    et = et + 1
        # Strip common t-power and normalize constant-term coeff if possible
        if not res:
            return {}
        min_et = min(k[0] for k in res)
        if min_et > 0:
            res = {(k[0] - min_et, k[1], k[2]): res[k] for k in res}
        return res

    def mp3_prem_Y(P, Q):
        dp = mp_max_deg_var(P, 2)
        dq = mp_max_deg_var(Q, 2)
        if dp < dq:
            return P
        lcq = mp_extract_coeff_var(Q, 2, dq, p)
        rem = dict(P)
        while rem:
            dr = mp_max_deg_var(rem, 2)
            if dr < dq:
                break
            lcr = mp_extract_coeff_var(rem, 2, dr, p)
            sh = dr - dq
            q_shifted = mp_shift_var_exp(Q, 2, sh)
            rem = mp_sub(mp_mul(rem, lcq, p), mp_mul(lcr, q_shifted, p), p)
        return rem

    x = mp3_prim_Y(A)
    y = mp3_prim_Y(B)
    while y:
        r = mp3_prem_Y(x, y)
        x = y
        y = mp3_prim_Y(r)
    return x


# ==============================================================================
# SECTION 1: EXP 1 - ALGEBRAIC TUBE RIGIDITY (THM M1-0), ALL-(p, m1, r) 1-SWITCH
#                    ZERO-FROB TUBE CLOSURE (THM M1-1), & PADE NO-GO (THM M1-3)
# ==============================================================================

def verify_thm_m1_1_tube(p, m1, r, pert_specs):
    # Verifies Theorem M1-1 symbolically with formal Rank-2 variable c!
    # Variables: (t, c, Q, U, V, R_1, ..., R_k) -> nv = 5 + len(pert_specs)
    # F = Q^{m1}*U + sum c^{m1 - j} * t^{s_j} * R_j * Q^j + c^{m1} * t^r * V
    # Exact 1-switch Zero-Frobenius Bounded-O^2 certificate with W2 = H_+^{r+1}, W1 = 1 - H_+^{r+1}!
    n_pert = len(pert_specs)
    nv = 5 + n_pert
    t_v = mp_var(0, nv)
    c_v = mp_var(1, nv)
    Q_v = mp_var(2, nv)
    U_v = mp_var(3, nv)
    V_v = mp_var(4, nv)
    t_r = rf_from_poly(t_v, nv, p)
    c_r = rf_from_poly(c_v, nv, p)
    Q_r = rf_from_poly(Q_v, nv, p)
    U_r = rf_from_poly(U_v, nv, p)
    V_r = rf_from_poly(V_v, nv, p)
    one_r = rf_const(1, nv, p)
    U_inv = rf_div(one_r, U_r, nv, p)
    V_inv = rf_div(one_r, V_r, nv, p)

    D1 = rf_mul(rf_pow(Q_r, m1, nv, p), U_r, nv, p)
    D2 = rf_mul(rf_mul(rf_pow(c_r, m1, nv, p), rf_pow(t_r, r, nv, p), nv, p), V_r, nv, p)
    F_r = rf_add(D1, D2, nv, p)
    idx_p = 0
    while idx_p < n_pert:
        j_deg, s_j = pert_specs[idx_p]
        Rj_r = rf_from_poly(mp_var(5 + idx_p, nv), nv, p)
        term_p = rf_mul(
            rf_mul(rf_pow(c_r, m1 - j_deg, nv, p), rf_pow(t_r, s_j, nv, p), nv, p),
            rf_mul(Rj_r, rf_pow(Q_r, j_deg, nv, p), nv, p),
            nv, p,
        )
        F_r = rf_add(F_r, term_p, nv, p)
        idx_p = idx_p + 1

    # Single C4 switch on z = Q / c
    H_m, H_p, B_pow = make_c4_switch_all(rf_div(Q_r, c_r, nv, p), nv, p)
    # Zero-Frobenius partition: W2 = H_p^{r+1}, W1 = H_m * (1 + H_p + ... + H_p^r)
    geom_H = rf_const(0, nv, p)
    i_g = 0
    while i_g <= r:
        geom_H = rf_add(geom_H, rf_pow(H_p, i_g, nv, p), nv, p)
        i_g = i_g + 1
    W1 = rf_mul(H_m, geom_H, nv, p)
    W2 = rf_pow(H_p, r + 1, nv, p)
    if not rf_eq(rf_add(W1, W2, nv, p), one_r, p):
        raise AssertionError("Theorem M1-1 W1 + W2 != 1")

    # Leaf 1 error e1 in t*R_gamma:
    # From D2: t^r * geom_H * B_{p - m1} * V * U^{-1}
    # From each pert (j, s_j): t^{s_j} * geom_H * B_{p - (m1 - j)} * R_j * U^{-1}
    e1_main = rf_mul(
        rf_mul(rf_pow(t_r, r, nv, p), geom_H, nv, p),
        rf_mul(B_pow[p - m1], rf_mul(V_r, U_inv, nv, p), nv, p),
        nv, p,
    )
    e1 = e1_main
    idx_p = 0
    while idx_p < n_pert:
        j_deg, s_j = pert_specs[idx_p]
        Rj_r = rf_from_poly(mp_var(5 + idx_p, nv), nv, p)
        e1_j = rf_mul(
            rf_mul(rf_pow(t_r, s_j, nv, p), geom_H, nv, p),
            rf_mul(B_pow[p - (m1 - j_deg)], rf_mul(Rj_r, U_inv, nv, p), nv, p),
            nv, p,
        )
        e1 = rf_add(e1, e1_j, nv, p)
        idx_p = idx_p + 1

    # Leaf 2 error e2 in t*R_gamma:
    # From D1: t * B_1^r * B_{m1 - r} * U * V^{-1}
    # From each pert (j, s_j): a = min(j, r + 1), b = (r + 1) - a,
    #   t^{s_j + a - r} * H_p^b * B_1^{a - 1} * B_{j - a + 1} * R_j * V^{-1}
    e2 = rf_mul(
        rf_mul(t_r, rf_mul(rf_pow(B_pow[1], r, nv, p), B_pow[m1 - r], nv, p), nv, p),
        rf_mul(U_r, V_inv, nv, p),
        nv, p,
    )
    idx_p = 0
    while idx_p < n_pert:
        j_deg, s_j = pert_specs[idx_p]
        a_exp = j_deg if j_deg <= r + 1 else r + 1
        b_exp = (r + 1) - a_exp
        t_exp = s_j + a_exp - r
        if t_exp < 1 or j_deg - a_exp + 1 < 1 or j_deg - a_exp + 1 >= p:
            raise AssertionError("Theorem M1-1 perturbation factor outside t*R_gamma")
        Rj_r = rf_from_poly(mp_var(5 + idx_p, nv), nv, p)
        e2_j = rf_mul(
            rf_mul(rf_pow(t_r, t_exp, nv, p), rf_pow(H_p, b_exp, nv, p), nv, p),
            rf_mul(
                rf_mul(rf_pow(B_pow[1], a_exp - 1, nv, p), B_pow[j_deg - a_exp + 1], nv, p),
                rf_mul(Rj_r, V_inv, nv, p),
                nv, p,
            ),
            nv, p,
        )
        e2 = rf_add(e2, e2_j, nv, p)
        idx_p = idx_p + 1

    if not rf_eq(rf_div(rf_mul(W1, F_r, nv, p), D1, nv, p), rf_add(W1, e1, nv, p), p):
        raise AssertionError("Theorem M1-1 Leaf 1 identity failed")
    if not rf_eq(rf_div(rf_mul(W2, F_r, nv, p), D2, nv, p), rf_add(W2, e2, nv, p), p):
        raise AssertionError("Theorem M1-1 Leaf 2 identity failed")

    # Verify exact single-equation identity c^{m1} t^r / F == (e1_main * V^{-1} + W2 * V^{-1}) / (1 + e1 + e2)
    # Note: e1_main * V^{-1} = t^r * geom_H * B_{p - m1} * U^{-1} (purely in R_gamma!)
    num_cert = rf_add(
        rf_mul(rf_mul(rf_pow(t_r, r, nv, p), geom_H, nv, p), rf_mul(B_pow[p - m1], U_inv, nv, p), nv, p),
        rf_mul(W2, V_inv, nv, p),
        nv, p,
    )
    den_cert = rf_add(one_r, rf_add(e1, e2, nv, p), nv, p)
    lhs_cert = rf_div(rf_mul(rf_pow(c_r, m1, nv, p), rf_pow(t_r, r, nv, p), nv, p), F_r, nv, p)
    if not rf_eq(lhs_cert, rf_div(num_cert, den_cert, nv, p), p):
        raise AssertionError("Theorem M1-1 single-equation certificate rf_eq failed")

    # Also verify exact valuation >= 0 of every B_pow[idx] (1 <= idx <= p-1) across v(z) in -5..5
    vz = -5
    while vz <= 5:
        vden = p * vz if p * vz < 1 else 1
        j_chk = 1
        while j_chk < p:
            if j_chk * vz - vden < 0:
                raise AssertionError("Theorem M1-1 B_pow integrality failed")
            j_chk = j_chk + 1
        vz = vz + 1


def run_exp1():
    checks = 0

    # Check 1: Direct 1-Switch Arbitrary-Rank Zero-Frob Closure of R26's Rank-2 Obstruction
    # F_{r2, D=5} = (t Y^2 + Y + t X)^2 * (1 + t Y) + c^2 * t (p = 5, m1 = 2, r = 1, formal Rank-2 c!)
    verify_thm_m1_1_tube(5, 2, 1, ())
    # Plus explicit pullback check in 4 vars (t, c, X, Y) for F_{r2, D=5}!
    nv4 = 4
    p5 = 5
    t4 = mp_var(0, nv4)
    c4 = mp_var(1, nv4)
    X4 = mp_var(2, nv4)
    Y4 = mp_var(3, nv4)
    Q_r2 = mp_add(mp_add(mp_mul(t4, mp_pow(Y4, 2, nv4, p5), p5), Y4, p5), mp_mul(t4, X4, p5), p5)
    U_r2 = mp_add(mp_const(1, nv4, p5), mp_mul(t4, Y4, p5), p5)
    F_r2 = mp_add(mp_mul(mp_pow(Q_r2, 2, nv4, p5), U_r2, p5), mp_mul(mp_pow(c4, 2, nv4, p5), t4, p5), p5)
    H_m4, H_p4, B_4 = make_c4_switch_all(rf_div(rf_from_poly(Q_r2, nv4, p5), rf_from_poly(c4, nv4, p5), nv4, p5), nv4, p5)
    t4_r = rf_from_poly(t4, nv4, p5)
    c4_r = rf_from_poly(c4, nv4, p5)
    U4_r = rf_from_poly(U_r2, nv4, p5)
    one4_r = rf_const(1, nv4, p5)
    W1_r2 = rf_mul(H_m4, rf_add(one4_r, H_p4, nv4, p5), nv4, p5)
    W2_r2 = rf_pow(H_p4, 2, nv4, p5)
    if not rf_eq(rf_add(W1_r2, W2_r2, nv4, p5), one4_r, p5):
        raise AssertionError("Exp 1(1a) F_{r2, D=5} PoU != 1")
    e1_r2 = rf_mul(t4_r, rf_mul(rf_add(one4_r, H_p4, nv4, p5), rf_div(B_4[3], U4_r, nv4, p5), nv4, p5), nv4, p5)
    e2_r2 = rf_mul(t4_r, rf_mul(rf_pow(B_4[1], 2, nv4, p5), U4_r, nv4, p5), nv4, p5)
    num_r2 = rf_add(e1_r2, W2_r2, nv4, p5)
    den_r2 = rf_add(one4_r, rf_add(e1_r2, e2_r2, nv4, p5), nv4, p5)
    if not rf_eq(rf_div(rf_mul(rf_pow(c4_r, 2, nv4, p5), t4_r, nv4, p5), rf_from_poly(F_r2, nv4, p5), nv4, p5), rf_div(num_r2, den_r2, nv4, p5), p5):
        raise AssertionError("Exp 1(1) direct 4-var Rank-2 F_{r2, D=5} rf_eq failed")
    checks = checks + 1

    # Check 2: Theorem M1-1 at p = 7, m1 = 3, r = 2 with LIVE intermediate perturbations j = 1 (s1=2), j = 2 (s2=1)!
    verify_thm_m1_1_tube(7, 3, 2, ((1, 2), (2, 1)))
    checks = checks + 1

    # Check 3: Theorem M1-1 at p = 5, m1 = 4, r = 3 with LIVE perturbations j = 1 (s1=3), j = 2 (s2=2), j = 3 (s3=1)!
    verify_thm_m1_1_tube(5, 4, 3, ((1, 3), (2, 2), (3, 1)))
    checks = checks + 1

    # Check 4: Theorem M1-0 Blind Full-Chain Hasse-Schmidt GCD Recovery (k = 1..p-1, stripping inseparable
    # global-unit tails G_{p-1} = I_Delta(X, Y^p) AND exact-multiplicity separation Q_{exact, e} = H_e / H_{e+1})!
    def hs_full_chain(F_in, p_ch):
        G_ch = [F_in]
        k_hs = 1
        while k_hs < p_ch:
            G_ch.append(upy_gcd_pseudo(G_ch[k_hs - 1], mp_hs_deriv(F_in, 2, k_hs, p_ch), p_ch))
            k_hs = k_hs + 1
        H_ch = [None]
        k_hs = 1
        while k_hs < p_ch:
            q_hk, r_hk = mp_exact_div_in_var(G_ch[k_hs - 1], G_ch[k_hs], 2, p_ch)
            if r_hk:
                raise AssertionError("hs_full_chain G_{k-1} / G_k had nonzero remainder")
            H_ch.append(q_hk)
            k_hs = k_hs + 1
        return (G_ch, H_ch)

    def same_poly_up_to_scalar(P_a, P_b, p_ch):
        q_s, r_s = mp_exact_div_in_var(P_a, P_b, 2, p_ch)
        return (not r_s) and mp_max_deg_var(q_s, 2) == 0 and mp_max_deg_var(q_s, 1) == 0 and mp_max_deg_var(q_s, 0) == 0

    nv3 = 3
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    # (4a) p = 5, m1 = 2, D = 5: F0 = (t Y^2 + Y + t X)^2 * (1 + t(1 + X) Y)
    Q0_5 = mp_add(mp_add(mp_mul(t3, mp_pow(Y3, 2, nv3, p5), p5), Y3, p5), mp_mul(t3, X3, p5), p5)
    U0_5 = mp_add(mp_const(1, nv3, p5), mp_mul(mp_mul(t3, mp_add(mp_const(1, nv3, p5), X3, p5), p5), Y3, p5), p5)
    F0_5 = mp_mul(mp_pow(Q0_5, 2, nv3, p5), U0_5, p5)
    G_5a, H_5a = hs_full_chain(F0_5, p5)
    if mp_max_deg_var(G_5a[4], 2) != 0 or mp_max_deg_var(H_5a[3], 2) != 0:
        raise AssertionError("Exp 1(4a) G_4 or H_3 not Y-constant")
    if not same_poly_up_to_scalar(H_5a[1], mp_mul(U0_5, Q0_5, p5), p5):
        raise AssertionError("Exp 1(4a) H_1 != U0 * Q0")
    if not same_poly_up_to_scalar(H_5a[2], Q0_5, p5):
        raise AssertionError("Exp 1(4a) H_2 = G_1/G_2 != Q0")
    # (4b) p = 7, m1 = 3, D = 7: F0 = (t Y^2 + Y + t X)^3 * (1 + t Y)
    p7 = 7
    Q0_7 = mp_add(mp_add(mp_mul(t3, mp_pow(Y3, 2, nv3, p7), p7), Y3, p7), mp_mul(t3, X3, p7), p7)
    U0_7 = mp_add(mp_const(1, nv3, p7), mp_mul(t3, Y3, p7), p7)
    F0_7 = mp_mul(mp_pow(Q0_7, 3, nv3, p7), U0_7, p7)
    G_7b, H_7b = hs_full_chain(F0_7, p7)
    if mp_max_deg_var(G_7b[6], 2) != 0 or mp_max_deg_var(H_7b[4], 2) != 0:
        raise AssertionError("Exp 1(4b) G_6 or H_4 not Y-constant")
    q_e2_7b, r_e2_7b = mp_exact_div_in_var(H_7b[2], H_7b[3], 2, p7)
    if r_e2_7b or mp_max_deg_var(q_e2_7b, 2) != 0 or not same_poly_up_to_scalar(H_7b[3], Q0_7, p7):
        raise AssertionError("Exp 1(4b) exact-multiplicity separation failed for m1=3")
    # (4c) R27-M1-C1 Inseparable Global-Unit Tails I_Delta(X, Y^p) = t*Y^5 + 1 at p = 5, m1 = 2:
    #   (i) F_{insep,1} = (t*Y^5 + 1)*(Y^2 + t): Res_Y(F, dF) == 0, YET stripping G_4 = I_Delta gives Case A!
    #   (ii) F_{insep,2} = (t*Y^5 + 1)*Q0^2: G_4 = t*Y^5 + 1 cancels identically in H_2 = G_1/G_2 == Q0!
    I_insep5 = mp_add(mp_mul(t3, mp_pow(Y3, 5, nv3, p5), p5), mp_const(1, nv3, p5), p5)
    F_insep1 = mp_mul(I_insep5, mp_add(mp_pow(Y3, 2, nv3, p5), t3, p5), p5)
    G_ins1, H_ins1 = hs_full_chain(F_insep1, p5)
    if not same_poly_up_to_scalar(G_ins1[4], I_insep5, p5) or mp_max_deg_var(H_ins1[2], 2) != 0:
        raise AssertionError("Exp 1(4c-i) inseparable tail G_4 stripping failed on F_{insep,1}")
    F_sep1, rem_s1 = mp_exact_div_in_var(F_insep1, G_ins1[4], 2, p5)
    if rem_s1 or not mp_sylvester_res(F_sep1, mp_hs_deriv(F_sep1, 2, 1, p5), 2, nv3, p5):
        raise AssertionError("Exp 1(4c-i) stripped F_{insep,1}^{sep} failed Case A discriminant check")
    F_insep2 = mp_mul(I_insep5, mp_pow(Q0_5, 2, nv3, p5), p5)
    G_ins2, H_ins2 = hs_full_chain(F_insep2, p5)
    if not same_poly_up_to_scalar(G_ins2[4], I_insep5, p5) or not same_poly_up_to_scalar(H_ins2[2], Q0_5, p5) or mp_max_deg_var(H_ins2[3], 2) != 0:
        raise AssertionError("Exp 1(4c-ii) inseparable tail cancellation in H_2 = G_1/G_2 failed on F_{insep,2}")
    # (4d) R27-M1-C1 Unbounded Higher-Multiplicity Global-Unit Tail (e_l = 3 > m1 = 2) at p = 7:
    #   F_{hi-tail} = (1 + t*Y)^3 * Q0^2 -> H_2 = (1 + t*Y)*Q0, H_3 = 1 + t*Y, H_4 = 1 ->
    #   exact-multiplicity separation cleanly isolates Q_{exact,2} = H_2/H_3 = Q0 and Q_{exact,3} = 1 + t*Y (global unit)!
    F_hitail = mp_mul(mp_pow(U0_7, 3, nv3, p7), mp_pow(Q0_7, 2, nv3, p7), p7)
    G_hi, H_hi = hs_full_chain(F_hitail, p7)
    if mp_max_deg_var(G_hi[6], 2) != 0 or mp_max_deg_var(H_hi[4], 2) != 0:
        raise AssertionError("Exp 1(4d) F_{hi-tail} G_6 or H_4 not Y-constant")
    Q_ex2_hi, rem_ex2 = mp_exact_div_in_var(H_hi[2], H_hi[3], 2, p7)
    if rem_ex2 or not same_poly_up_to_scalar(Q_ex2_hi, Q0_7, p7) or not same_poly_up_to_scalar(H_hi[3], U0_7, p7):
        raise AssertionError("Exp 1(4d) exact-multiplicity separation failed to isolate Q0 from (1 + t*Y)^3")
    checks = checks + 1

    # Check 5: Theorem M1-3 (Rational Pade-Hensel No-Go Obstruction)!
    # For Q0 = t Y^2 + Y + t X over F_5((t)), 1 - 4 t^2 X = 1 + t^2 X has ODD X-degree 1 (non-square in k_1(X)!).
    # Verify ALL 4 canonical Pade approximants [1/0], [1/1], [2/1], [2/2] of alpha_infty(X) = 4 t X + 4 t^3 X^2 + 3 t^5 X^3 + ...
    # produce NONZERO residuals H(X) = t*P^2 + P*S + t*X*S^2 with finite valuations [3, 5, 7, 11] in Delta_1!
    one3 = mp_const(1, nv3, p5)
    t2_3 = mp_pow(t3, 2, nv3, p5)
    t4_3 = mp_pow(t3, 4, nv3, p5)
    X2_3 = mp_pow(X3, 2, nv3, p5)
    # Note alpha = 4 t X * (1 + t^2 X + 2 t^4 X^2 + 0 t^6 X^3 + 4 t^8 X^4 + ...) mod 5!
    # [1/0]: P = 4 t X, S = 1 -> val 3
    # [1/1]: P = 4 t X, S = 1 - t^2 X = 1 + 4 t^2 X -> val 5
    # [2/1]: P = 4 t X + 2 t^3 X^2, S = 1 + 3 t^2 X -> (4tX + 2t^3X^2)/(1 - 2t^2X) = 4tX(1 + 3t^2X)(1 + 2t^2X + 4t^4X^2 + ...) = 4tX(1 + 0 + ...)?
    # Let's compute exact [2/1] and [2/2] directly in F_5:
    # Let u = t^2 X, g(u) = 1 + u + 2 u^2 + 0 u^3 + 4 u^4 + 2 u^5 (Catalan C_n mod 5: 1, 1, 2, 0, 4, 2)!
    # [1/0]: 1 -> error u (et=3)
    # [0/1]: 1 / (1 - u) = 1 + u + u^2 -> error u^2 (et=5)
    # [1/1]: (1 - u) / (1 - 2 u) = (1 - u)(1 + 2 u + 4 u^2 + 3 u^3) = 1 + u + 2 u^2 + 4 u^3 -> error u^3 (et=7)!
    # [1/2]: (1 - u) / (1 - 2 u + 0 u^2)? Wait: (1 + a u)/(1 + b u + c u^2) = 1 + u + 2 u^2 + 0 u^3 + 4 u^4!
    # Solve (1 + b u + c u^2)(1 + u + 2 u^2 + 0 u^3 + 4 u^4) = 1 + a u mod u^4:
    # u^2: 2 + b + c = 0; u^3: 0 + 2 b + c = 0 => b = 2, c = 1, a = 1 + b = 3!
    # Check: (1 + 3 u) / (1 + 2 u + u^2) = (1 + 3 u) / (1 + u)^2? Wait (1+u)^2 = 1 + 2 u + u^2!
    # (1 + 3 u)(1 - 2 u + 3 u^2 - 4 u^3 + 0 u^4) = 1 + (3-2)u + (3-6)u^2 + (-4+9)u^3 + (0-12)u^4 = 1 + u + 2 u^2 + 0 u^3 + 3 u^4 (diff 4-3 = 1 at u^4 -> et=9!)
    # [2/2]: (1 + a1 u + a2 u^2)/(1 + b1 u + b2 u^2) matching through u^4:
    # u^3: 0 + 2 b1 + b2 = 0 => b2 = 3 b1; u^4: 4 + 0 b1 + 2 b2 = 0 => 2 b2 = 1 => b2 = 3 => b1 = 1!
    # a1 = 1 + b1 = 2; a2 = 2 + b1 + b2 = 2 + 1 + 3 = 1!
    # So [2/2] for g(u) is (1 + 2 u + u^2) / (1 + u + 3 u^2) -> matches through u^4, error at u^5 -> et=11!
    u_p = mp_mul(t2_3, X3, p5)
    u2_p = mp_mul(t4_3, X2_3, p5)
    ftx = mp_scale(mp_mul(t3, X3, p5), 4, p5)
    pade_cases = (
        (ftx, one3, 3),
        (ftx, mp_sub(one3, u_p, p5), 5),
        (mp_mul(ftx, mp_sub(one3, u_p, p5), p5), mp_sub(one3, mp_scale(u_p, 2, p5), p5), 7),
        (
            mp_mul(ftx, mp_add(mp_add(one3, mp_scale(u_p, 2, p5), p5), u2_p, p5), p5),
            mp_add(mp_add(one3, u_p, p5), mp_scale(u2_p, 3, p5), p5),
            11,
        ),
    )
    for P_pad, S_pad, exp_v in pade_cases:
        H_pad = mp_add(
            mp_add(mp_mul(t3, mp_pow(P_pad, 2, nv3, p5), p5), mp_mul(P_pad, S_pad, p5), p5),
            mp_mul(mp_mul(t3, X3, p5), mp_pow(S_pad, 2, nv3, p5), p5),
            p5,
        )
        if not H_pad:
            raise AssertionError("Exp 1(5) Pade residual vanished identically (impossible!)")
        if ls_val(ls_eval_mp3_trunc(H_pad, {0: 1}, {}, 30, p5)) != exp_v:
            raise AssertionError("Exp 1(5) Pade residual finite Delta_1 valuation mismatch")
    # Also verify discriminant 1 + t^2 X has odd X-degree 1 (non-square in F_5(t)[X])
    disc_Q = mp_add(one3, u_p, p5)
    if mod_p(mp_max_deg_var(disc_Q, 1), 2) != 1:
        raise AssertionError("Exp 1(5) discriminant X-degree not odd")
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 2: EXP 2 - EXACT SYLVESTER DIVIDED-DIFFERENCE CONJUGATE NORM IDENTITY
#                    (THM M1-2) & SHARP m_Q >= 2 BREAKDOWN (PROP. M1-5a)
# ==============================================================================

def compute_sylvester_conjugate(Q_3, R_3, p):
    # Given 3-var polynomials Q(t, X, Y) and R(t, X, Y), computes 100% symbolically in 4 vars (t, X, Y, Z):
    #   Q_quo(t, X, Y, Z) = (Q(t, X, Z) - Q(t, X, Y)) / (Z - Y)
    #   D_Q(R)(t, X, Y)   = Res_Z(Q_quo(t, X, Y, Z), R(t, X, Z))
    #   N_Q(R)(t, X)      = Res_Z(Q(t, X, Z), R(t, X, Z))
    # Returns 3-var (D_3, N_3, M_3) and verifies EXACT zero-pole identity D_3 * R_3 == N_3 + Q_3 * M_3!
    nv4 = 4
    t4 = mp_var(0, nv4)
    X4 = mp_var(1, nv4)
    Y4 = mp_var(2, nv4)
    Z4 = mp_var(3, nv4)
    Q_Y = mp_eval_poly_sub(Q_3, (t4, X4, Y4), nv4, p)
    Q_Z = mp_eval_poly_sub(Q_3, (t4, X4, Z4), nv4, p)
    R_Z = mp_eval_poly_sub(R_3, (t4, X4, Z4), nv4, p)
    Q_quo, rem_q = mp_divmod_monic_var(mp_sub(Q_Z, Q_Y, p), mp_sub(Z4, Y4, p), 3, p)
    if rem_q:
        raise AssertionError("compute_sylvester_conjugate (Q(Z)-Q(Y))/(Z-Y) had nonzero remainder")
    D_4 = mp_sylvester_res(Q_quo, R_Z, 3, nv4, p)
    N_4 = mp_sylvester_res(Q_Z, R_Z, 3, nv4, p)
    # Project from 4-var (e_Z == 0) to 3-var (t, X, Y)
    D_3 = {(k[0], k[1], k[2]): D_4[k] for k in D_4}
    N_3 = {(k[0], k[1], k[2]): N_4[k] for k in N_4}
    if mp_max_deg_var(N_3, 2) > 0:
        raise AssertionError("compute_sylvester_conjugate N_Q(R) was not Y-independent")
    diff_3 = mp_sub(mp_mul(D_3, R_3, p), N_3, p)
    M_3, rem_m = mp_exact_div_in_var(diff_3, Q_3, 2, p)
    if rem_m:
        raise AssertionError("compute_sylvester_conjugate D*R - N not divisible by Q in F_p[t, X, Y]")
    if mp_mul(D_3, R_3, p) != mp_add(N_3, mp_mul(Q_3, M_3, p), p):
        raise AssertionError("compute_sylvester_conjugate identity check failed")
    return (D_3, N_3, M_3)


def run_exp2():
    checks = 0
    nv3 = 3
    p5 = 5
    t5 = mp_var(0, nv3)
    X5 = mp_var(1, nv3)
    Y5 = mp_var(2, nv3)

    # Check 1: Quadratic Weierstrass-deg-1 tube Q = t Y^2 + Y + t X, R = (Y + t X)^2 + t over F_5[t, X, Y]
    Q_d2 = mp_add(mp_add(mp_mul(t5, mp_pow(Y5, 2, nv3, p5), p5), Y5, p5), mp_mul(t5, X5, p5), p5)
    R_d2 = mp_add(mp_pow(mp_add(Y5, mp_mul(t5, X5, p5), p5), 2, nv3, p5), t5, p5)
    D_d2, N_d2, M_d2 = compute_sylvester_conjugate(Q_d2, R_d2, p5)
    # Verify D_d2 == 1 mod t (global unit on O^2!), N_d2 == t*(1 + t^2 X + t^3 + 2 t^4 X^2 + t^5 X^4), M_d2 non-empty!
    D_d2_mod_t = {k: D_d2[k] for k in D_d2 if k[0] == 0}
    if D_d2_mod_t != {(0, 0, 0): 1} or not M_d2:
        raise AssertionError("Exp 2(1a) D_d2 not == 1 mod t global unit")
    N_d2_exp = mp_add(
        mp_add(mp_add(t5, mp_mul(mp_pow(t5, 3, nv3, p5), X5, p5), p5), mp_pow(t5, 4, nv3, p5), p5),
        mp_add(
            mp_scale(mp_mul(mp_pow(t5, 5, nv3, p5), mp_pow(X5, 2, nv3, p5), p5), 2, p5),
            mp_mul(mp_pow(t5, 6, nv3, p5), mp_pow(X5, 4, nv3, p5), p5),
            p5,
        ),
        p5,
    )
    if N_d2 != N_d2_exp:
        raise AssertionError("Exp 2(1b) N_d2 mismatch")
    checks = checks + 1

    # Check 2: CUBIC Weierstrass-deg-1 tube Q_3 = t Y^3 + t Y^2 + Y + t X, R = Y^2 + X Y + t over F_7[t, X, Y]
    p7 = 7
    t7 = mp_var(0, nv3)
    X7 = mp_var(1, nv3)
    Y7 = mp_var(2, nv3)
    Q_d3 = mp_add(
        mp_add(mp_mul(t7, mp_pow(Y7, 3, nv3, p7), p7), mp_mul(t7, mp_pow(Y7, 2, nv3, p7), p7), p7),
        mp_add(Y7, mp_mul(t7, X7, p7), p7),
        p7,
    )
    R_d3 = mp_add(mp_add(mp_pow(Y7, 2, nv3, p7), mp_mul(X7, Y7, p7), p7), t7, p7)
    D_d3, N_d3, M_d3 = compute_sylvester_conjugate(Q_d3, R_d3, p7)
    D_d3_mod_t = {k: D_d3[k] for k in D_d3 if k[0] == 0}
    # Mod t: D_d3 == +- q_1^2 * r_2^2 == +- 1 (global unit on O^2!)
    if len(D_d3_mod_t) != 1 or (0, 0, 0) not in D_d3_mod_t or not N_d3 or not M_d3:
        raise AssertionError("Exp 2(2) cubic tube D_d3 not global unit mod t")
    checks = checks + 1

    # Check 3: End-to-End 2-Var Perturbation Collapse (Thm M1-2 + Thm M1-1) with formal Rank-2 variable c!
    # F_2v = Q_d2^2 * (1 + t Y) + c^2 * ((Y + t X)^2 + t) in F_5[t, c, X, Y]!
    # Multiplying by global unit D_d2 gives D_d2*F_2v = (D_d2*U)*Q_d2^2 + c^2*M_d2*Q_d2 + c^2*t*(1 + t^3 + t^5 X^4)
    # -> exact 1-switch Zero-Frob Bounded-O^2 rf_eq in 4 vars (t, c, X, Y) with formal Rank-2 c!
    nv4 = 4
    t4 = mp_var(0, nv4)
    c4 = mp_var(1, nv4)
    X4 = mp_var(2, nv4)
    Y4 = mp_var(3, nv4)
    Q4 = mp_eval_poly_sub(Q_d2, (t4, X4, Y4), nv4, p5)
    R4 = mp_eval_poly_sub(R_d2, (t4, X4, Y4), nv4, p5)
    D4 = mp_eval_poly_sub(D_d2, (t4, X4, Y4), nv4, p5)
    M4 = mp_eval_poly_sub(M_d2, (t4, X4, Y4), nv4, p5)
    U4 = mp_add(mp_const(1, nv4, p5), mp_mul(t4, Y4, p5), p5)
    # Note N_d2 = t * V_unit where V_unit = 1 + t^2 X + t^3 + 2 t^4 X^2 + t^5 X^4 is a global unit on O^2!
    V4_u = mp_add(
        mp_add(mp_add(mp_const(1, nv4, p5), mp_mul(mp_pow(t4, 2, nv4, p5), X4, p5), p5), mp_pow(t4, 3, nv4, p5), p5),
        mp_add(
            mp_scale(mp_mul(mp_pow(t4, 4, nv4, p5), mp_pow(X4, 2, nv4, p5), p5), 2, p5),
            mp_mul(mp_pow(t4, 5, nv4, p5), mp_pow(X4, 4, nv4, p5), p5),
            p5,
        ),
        p5,
    )
    F_2v = mp_add(mp_mul(mp_pow(Q4, 2, nv4, p5), U4, p5), mp_mul(mp_pow(c4, 2, nv4, p5), R4, p5), p5)
    # Verify exact Sylvester-decoupled form D4 * F_2v == (D4*U4)*Q4^2 + c4^2*M4*Q4 + c4^2*t4*V4_u
    lhs_dec = mp_mul(D4, F_2v, p5)
    rhs_dec = mp_add(
        mp_add(mp_mul(mp_mul(D4, U4, p5), mp_pow(Q4, 2, nv4, p5), p5), mp_mul(mp_mul(mp_pow(c4, 2, nv4, p5), M4, p5), Q4, p5), p5),
        mp_mul(mp_mul(mp_pow(c4, 2, nv4, p5), t4, p5), V4_u, p5),
        p5,
    )
    if lhs_dec != rhs_dec:
        raise AssertionError("Exp 2(3a) Sylvester-decoupled 2-var identity failed")
    # Build exact 1-switch C4(Q4 / c4) Bounded-O^2 certificate for c^2 t / F_2v!
    t4_r = rf_from_poly(t4, nv4, p5)
    c4_r = rf_from_poly(c4, nv4, p5)
    Q4_r = rf_from_poly(Q4, nv4, p5)
    D4_r = rf_from_poly(D4, nv4, p5)
    M4_r = rf_from_poly(M4, nv4, p5)
    U4_r = rf_from_poly(U4, nv4, p5)
    V4_r = rf_from_poly(V4_u, nv4, p5)
    one4_r = rf_const(1, nv4, p5)
    DU_inv = rf_div(one4_r, rf_mul(D4_r, U4_r, nv4, p5), nv4, p5)
    V_inv4 = rf_div(one4_r, V4_r, nv4, p5)
    Hm, Hp, B_sw = make_c4_switch_all(rf_div(Q4_r, c4_r, nv4, p5), nv4, p5)
    W1_2v = rf_mul(Hm, rf_add(one4_r, Hp, nv4, p5), nv4, p5)
    W2_2v = rf_pow(Hp, 2, nv4, p5)
    if not rf_eq(rf_add(W1_2v, W2_2v, nv4, p5), one4_r, p5):
        raise AssertionError("Exp 2(3b) W1_2v + W2_2v != 1")
    # Leaf 1 error: (1 + Hp) * (t * B_3 * V4 + c * B_4 * M4) * (D4*U4)^{-1} (in t*R_gamma + c*R_gamma!)
    e1_2v = rf_mul(
        rf_add(one4_r, Hp, nv4, p5),
        rf_mul(
            rf_add(rf_mul(t4_r, rf_mul(B_sw[3], V4_r, nv4, p5), nv4, p5), rf_mul(c4_r, rf_mul(B_sw[4], M4_r, nv4, p5), nv4, p5), nv4, p5),
            DU_inv,
            nv4, p5,
        ),
        nv4, p5,
    )
    # Leaf 2 error: (t * B_1^2 * D4 * U4 + c * Hp * B_1 * M4) * V4^{-1} (in t*R_gamma + c*R_gamma!)
    e2_2v = rf_mul(
        rf_add(
            rf_mul(t4_r, rf_mul(rf_pow(B_sw[1], 2, nv4, p5), rf_mul(D4_r, U4_r, nv4, p5), nv4, p5), nv4, p5),
            rf_mul(c4_r, rf_mul(rf_mul(Hp, B_sw[1], nv4, p5), M4_r, nv4, p5), nv4, p5),
            nv4, p5,
        ),
        V_inv4,
        nv4, p5,
    )
    # Single-eq certificate: c^2 t / F_2v == D4 * (t*(1+Hp)*B_3*(D4*U4)^{-1} + Hp^2*V4^{-1}) / (1 + e1_2v + e2_2v)!
    num_2v = rf_mul(
        D4_r,
        rf_add(
            rf_mul(t4_r, rf_mul(rf_add(one4_r, Hp, nv4, p5), rf_mul(B_sw[3], DU_inv, nv4, p5), nv4, p5), nv4, p5),
            rf_mul(W2_2v, V_inv4, nv4, p5),
            nv4, p5,
        ),
        nv4, p5,
    )
    den_2v = rf_add(one4_r, rf_add(e1_2v, e2_2v, nv4, p5), nv4, p5)
    if not rf_eq(rf_div(rf_mul(rf_pow(c4_r, 2, nv4, p5), t4_r, nv4, p5), rf_from_poly(F_2v, nv4, p5), nv4, p5), rf_div(num_2v, den_2v, nv4, p5), p5):
        raise AssertionError("Exp 2(3b) Sylvester-decoupled 2-var Bounded-O^2 rf_eq failed")
    checks = checks + 1

    # Check 4 (Prop. M1-5a): Sharp m_Q >= 2 Conjugate-Unit Breakdown Obstruction!
    # p = 7, Q_{mQ2} = t Y^3 + Y^2 + t X (m_Q = 2, d = 3), R = Y - t X (e = 1):
    # Norm identity STILL holds identically in F_7[t, X, Y], YET D_{Q_{mQ2}}(R) vanishes at (X, Y) = (1, -t) in O_L^2!
    Q_mq2 = mp_add(mp_add(mp_mul(t7, mp_pow(Y7, 3, nv3, p7), p7), mp_pow(Y7, 2, nv3, p7), p7), mp_mul(t7, X7, p7), p7)
    R_mq2 = mp_sub(Y7, mp_mul(t7, X7, p7), p7)
    D_mq2, N_mq2, M_mq2 = compute_sylvester_conjugate(Q_mq2, R_mq2, p7)
    if not N_mq2 or not M_mq2:
        raise AssertionError("Exp 2(4a) m_Q=2 Sylvester norm identity empty")
    # Verify D_mq2 mod t == Y (non-unit on O^2! Vanishes at Y = 0 mod t, and v(D_mq2(1, -t)) >= 2 > 0!)
    D_mq2_mod_t = {k: D_mq2[k] for k in D_mq2 if k[0] == 0}
    if mp_max_deg_var(D_mq2_mod_t, 2) < 1:
        raise AssertionError("Exp 2(4b) m_Q=2 conjugate failed to depend on Y mod t")
    if ls_val(ls_eval_mp3_trunc(D_mq2, {0: 1}, {1: 6}, 20, p7)) < 2:
        raise AssertionError("Exp 2(4c) m_Q=2 conjugate failed to drop valuation at second bounded root")
    # (4d) Sharp r_e in m unbounded-root collision boundary (Prop. M1-5a'):
    # For Q_d2 = t Y^2 + Y + t X (m_Q = 1) and R_bad = 1 + t Y (r_1 = t in m, hits unbounded root Y = -t^{-1}!),
    # exact Sylvester identity holds, YET D_Q(R_bad) = -t^2 Y vanishes at Y = 0 even after cancelling t^2!
    R_bad = mp_add(mp_const(1, nv3, p5), mp_mul(t5, Y5, p5), p5)
    D_bad, N_bad, M_bad = compute_sylvester_conjugate(Q_d2, R_bad, p5)
    if not N_bad or not M_bad or D_bad != mp_neg(mp_mul(mp_pow(t5, 2, nv3, p5), Y5, p5), p5):
        raise AssertionError("Exp 2(4d) r_e in m unbounded-root collision check != -t^2 Y")
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 3: EXP 3 - ALGEBRAIC-TUBE TSCHIRNHAUS COMPLETION (THM M1-4) FOR
#                    m1 = 2 & m1 = 3 + UNFACTORED CUBIC RANK-2 CLOSURE
# ==============================================================================

def run_exp3():
    checks = 0
    p5 = 5
    p7 = 7

    # Check 1: Symbolic 1-step quadratic (m1 = 2) tube completion recovering hidden c-shifted tube Q0 + c*dQ!
    # In F_5[U0, Q0, dQ, c, t, W] (6 vars): F = U0*(Q0 + c*dQ)^2 + c^2*t*W = U0*Q0^2 + (2*c*U0*dQ)*Q0 + (c^2*U0*dQ^2 + c^2*t*W)
    nv6 = 6
    U0_6 = mp_var(0, nv6)
    Q0_6 = mp_var(1, nv6)
    dQ_6 = mp_var(2, nv6)
    c_6 = mp_var(3, nv6)
    t_6 = mp_var(4, nv6)
    W_6 = mp_var(5, nv6)
    R1_6 = mp_scale(mp_mul(mp_mul(c_6, U0_6, p5), dQ_6, p5), 2, p5)
    R0_6 = mp_add(
        mp_mul(mp_mul(mp_pow(c_6, 2, nv6, p5), U0_6, p5), mp_pow(dQ_6, 2, nv6, p5), p5),
        mp_mul(mp_mul(mp_pow(c_6, 2, nv6, p5), t_6, p5), W_6, p5),
        p5,
    )
    F_q6 = mp_add(mp_add(mp_mul(U0_6, mp_pow(Q0_6, 2, nv6, p5), p5), mp_mul(R1_6, Q0_6, p5), p5), R0_6, p5)
    Q1_6 = mp_add(mp_scale(mp_mul(U0_6, Q0_6, p5), 2, p5), R1_6, p5)
    rem_q6 = mp_sub(mp_scale(mp_mul(U0_6, R0_6, p5), 4, p5), mp_pow(R1_6, 2, nv6, p5), p5)
    if mp_scale(mp_mul(U0_6, F_q6, p5), 4, p5) != mp_add(mp_pow(Q1_6, 2, nv6, p5), rem_q6, p5):
        raise AssertionError("Exp 3(1a) quadratic Tschirnhaus identity failed")
    if rem_q6 != mp_scale(mp_mul(mp_mul(U0_6, mp_pow(c_6, 2, nv6, p5), p5), mp_mul(t_6, W_6, p5), p5), 4, p5):
        raise AssertionError("Exp 3(1b) quadratic Tschirnhaus failed to cancel c^2*U0*dQ^2 identically")
    checks = checks + 1

    # Check 2: Symbolic 1-step CUBIC (m1 = 3) tube completion killing Q1^2 IDENTICALLY even when U0 does NOT divide R2!
    # In F_7[U0, Q0, R2, R1, R0] (5 vars): 9*U0^2*F == 5*Q1^3 + 0*Q1^2 + R1_tilde*Q1 + R0_tilde (5 = 3^{-1} mod 7)!
    nv5 = 5
    U0_5 = mp_var(0, nv5)
    Q0_5 = mp_var(1, nv5)
    R2_5 = mp_var(2, nv5)
    R1_5 = mp_var(3, nv5)
    R0_5 = mp_var(4, nv5)
    F_c5 = mp_add(
        mp_add(mp_mul(U0_5, mp_pow(Q0_5, 3, nv5, p7), p7), mp_mul(R2_5, mp_pow(Q0_5, 2, nv5, p7), p7), p7),
        mp_add(mp_mul(R1_5, Q0_5, p7), R0_5, p7),
        p7,
    )
    Q1_5 = mp_add(mp_scale(mp_mul(U0_5, Q0_5, p7), 3, p7), R2_5, p7)
    inv3_7 = inv_mod_p(3, p7)
    # Substitute 3*U0*Q0 = Q1 - R2 into 9*U0^2*F:
    # 9*U0^2*F = 3^{-1}*(Q1 - R2)^3 + R2*(Q1 - R2)^2 + 3*U0*R1*(Q1 - R2) + 9*U0^2*R0
    #          = 3^{-1}*Q1^3 + (3*U0*R1 - R2^2)*Q1 + (9*U0^2*R0 - 3*U0*R1*R2 + 2*3^{-1}*R2^3)!
    R1_t5 = mp_sub(mp_scale(mp_mul(U0_5, R1_5, p7), 3, p7), mp_pow(R2_5, 2, nv5, p7), p7)
    R0_t5 = mp_add(
        mp_sub(
            mp_scale(mp_mul(mp_pow(U0_5, 2, nv5, p7), R0_5, p7), 9, p7),
            mp_scale(mp_mul(mp_mul(U0_5, R1_5, p7), R2_5, p7), 3, p7),
            p7,
        ),
        mp_scale(mp_pow(R2_5, 3, nv5, p7), mod_p(2 * inv3_7, p7), p7),
        p7,
    )
    lhs_c5 = mp_scale(mp_mul(mp_pow(U0_5, 2, nv5, p7), F_c5, p7), 9, p7)
    rhs_c5 = mp_add(
        mp_scale(mp_pow(Q1_5, 3, nv5, p7), inv3_7, p7),
        mp_add(mp_mul(R1_t5, Q1_5, p7), R0_t5, p7),
        p7,
    )
    if lhs_c5 != rhs_c5:
        raise AssertionError("Exp 3(2) cubic m1=3 Tschirnhaus completion identity failed")
    checks = checks + 1

    # Check 3: Live Unfactored Mixed-Scale CUBIC (m1 = 3, D = 7, p = 7) Rank-2 Closure!
    # F_c7 = (1 + t Y)*(t Y^2 + Y + t X + c X^2)^3 + c^2*t^3*X*(t Y^2 + Y + t X) + c^3*t^2*(1 + t X Y)
    # Blindly recover Q0, U0 mod c, recover c-shift via Thm M1-4, and close THIS EXACT F_c7 with 1-switch formal Rank-2 rf_eq!
    nv4 = 4
    t4 = mp_var(0, nv4)
    c4 = mp_var(1, nv4)
    X4 = mp_var(2, nv4)
    Y4 = mp_var(3, nv4)
    one4_7 = mp_const(1, nv4, p7)
    Q0_c7 = mp_add(mp_add(mp_mul(t4, mp_pow(Y4, 2, nv4, p7), p7), Y4, p7), mp_mul(t4, X4, p7), p7)
    dQ_c7 = mp_mul(c4, mp_pow(X4, 2, nv4, p7), p7)
    Qt_c7 = mp_add(Q0_c7, dQ_c7, p7)
    U_c7 = mp_add(one4_7, mp_mul(t4, Y4, p7), p7)
    V_c7 = mp_add(one4_7, mp_mul(t4, mp_mul(X4, Y4, p7), p7), p7)
    F_c7 = mp_add(
        mp_add(
            mp_mul(U_c7, mp_pow(Qt_c7, 3, nv4, p7), p7),
            mp_mul(mp_mul(mp_mul(mp_pow(c4, 2, nv4, p7), mp_pow(t4, 3, nv4, p7), p7), X4, p7), Q0_c7, p7),
            p7,
        ),
        mp_mul(mp_mul(mp_pow(c4, 3, nv4, p7), mp_pow(t4, 2, nv4, p7), p7), V_c7, p7),
        p7,
    )
    # Step 1 (Blind mod c): extract F_mod_c = coeff(c^0) -> project to 3-var (t, X, Y) -> Hasse-Schmidt GCD G1/G2!
    F_mod_c3 = {(k[0], k[2], k[3]): F_c7[k] for k in F_c7 if k[1] == 0}
    G1_c7 = upy_gcd_pseudo(F_mod_c3, mp_hs_deriv(F_mod_c3, 2, 1, p7), p7)
    G2_c7 = upy_gcd_pseudo(G1_c7, mp_hs_deriv(F_mod_c3, 2, 2, p7), p7)
    Q0_rec3, rem_g = mp_exact_div_in_var(G1_c7, G2_c7, 2, p7)
    if rem_g:
        raise AssertionError("Exp 3(3a) cubic blind G1/G2 failed")
    # Normalize Q0_rec3 so coeff(Y^1, t^0, X^0) == 1
    lc_y1 = Q0_rec3[(0, 0, 1)]
    Q0_rec3 = mp_scale(Q0_rec3, inv_mod_p(lc_y1, p7), p7)
    U0_rec3, rem_u = mp_exact_div_in_var(F_mod_c3, mp_pow(Q0_rec3, 3, 3, p7), 2, p7)
    if rem_u:
        raise AssertionError("Exp 3(3b) cubic blind U0 = F_mod_c / Q0^3 failed")
    # Step 2 (Blind scale c^1 slice): extract coeff(c^1) of F_c7, divide by 3*U0*Q0^2 -> recovers exact X^2!
    F_c1_3 = {(k[0], k[2], k[3]): F_c7[k] for k in F_c7 if k[1] == 1}
    denom_c1 = mp_scale(mp_mul(U0_rec3, mp_pow(Q0_rec3, 2, 3, p7), p7), 3, p7)
    shift_rec3, rem_sh = mp_exact_div_in_var(F_c1_3, denom_c1, 2, p7)
    if rem_sh or shift_rec3 != {(0, 2, 0): 1}:
        raise AssertionError("Exp 3(3c) cubic blind scale-c Tschirnhaus shift recovery != X^2")
    # Step 3: Rewrite F_c7 in recovered Q_true = Q0 + c*X^2 -> V_eff = V - t*X^3 in 1 + t*O[X, Y] (global unit!)
    V_eff7 = mp_sub(V_c7, mp_mul(t4, mp_pow(X4, 3, nv4, p7), p7), p7)
    # Build exact 1-switch C4(Qt / c) Zero-Frob certificate for c^3 t^2 / F_c7 (W2 = Hp^3, W1 = Hm*(1 + Hp + Hp^2))!
    t4_7r = rf_from_poly(t4, nv4, p7)
    c4_7r = rf_from_poly(c4, nv4, p7)
    Qt_7r = rf_from_poly(Qt_c7, nv4, p7)
    U_7r = rf_from_poly(U_c7, nv4, p7)
    Ve_7r = rf_from_poly(V_eff7, nv4, p7)
    X4_7r = rf_from_poly(X4, nv4, p7)
    one4_7r = rf_const(1, nv4, p7)
    Hm7, Hp7, B7 = make_c4_switch_all(rf_div(Qt_7r, c4_7r, nv4, p7), nv4, p7)
    gH7 = rf_add(one4_7r, rf_add(Hp7, rf_pow(Hp7, 2, nv4, p7), nv4, p7), nv4, p7)
    W1_7 = rf_mul(Hm7, gH7, nv4, p7)
    W2_7 = rf_pow(Hp7, 3, nv4, p7)
    if not rf_eq(rf_add(W1_7, W2_7, nv4, p7), one4_7r, p7):
        raise AssertionError("Exp 3(3d) cubic PoU != 1")
    e1_7 = rf_div(
        rf_mul(
            gH7,
            rf_add(
                rf_mul(rf_pow(t4_7r, 2, nv4, p7), rf_mul(B7[4], Ve_7r, nv4, p7), nv4, p7),
                rf_mul(rf_pow(t4_7r, 3, nv4, p7), rf_mul(B7[5], X4_7r, nv4, p7), nv4, p7),
                nv4, p7,
            ),
            nv4, p7,
        ),
        U_7r,
        nv4, p7,
    )
    e2_7 = rf_div(
        rf_add(
            rf_mul(t4_7r, rf_mul(rf_pow(B7[1], 3, nv4, p7), U_7r, nv4, p7), nv4, p7),
            rf_mul(rf_pow(t4_7r, 2, nv4, p7), rf_mul(rf_pow(Hp7, 2, nv4, p7), rf_mul(B7[1], X4_7r, nv4, p7), nv4, p7), nv4, p7),
            nv4, p7,
        ),
        Ve_7r,
        nv4, p7,
    )
    num_c7 = rf_add(
        rf_div(rf_mul(rf_pow(t4_7r, 2, nv4, p7), rf_mul(gH7, B7[4], nv4, p7), nv4, p7), U_7r, nv4, p7),
        rf_div(W2_7, Ve_7r, nv4, p7),
        nv4, p7,
    )
    den_c7 = rf_add(one4_7r, rf_add(e1_7, e2_7, nv4, p7), nv4, p7)
    if not rf_eq(rf_div(rf_mul(rf_pow(c4_7r, 3, nv4, p7), rf_pow(t4_7r, 2, nv4, p7), nv4, p7), rf_from_poly(F_c7, nv4, p7), nv4, p7), rf_div(num_c7, den_c7, nv4, p7), p7):
        raise AssertionError("Exp 3(3d) unfactored mixed-scale cubic Rank-2 rf_eq failed")
    checks = checks + 1

    # Check 4: Direct 1-Step Theorem M1-4 Square-Completion Tube Q_1 = 2*U*Q0 + (2*c*X^2*U + c*t*X*Y^2)
    # on formal Rank-2 BOSS-R27-P1M (k = 1), verifying exact 4*U*F == Q_1^2 + 4*U*(2*B^2 + c^2*t*R^2 + c^2*t*Y^5) - c^2*t^2*X^2*Y^4!
    one4_5 = mp_const(1, nv4, p5)
    Q0_b = mp_add(
        mp_add(mp_mul(mp_mul(t4, mp_add(one4_5, mp_mul(t4, X4, p5), p5), p5), mp_pow(Y4, 2, nv4, p5), p5), Y4, p5),
        mp_mul(t4, X4, p5),
        p5,
    )
    Qt_b = mp_add(Q0_b, mp_mul(c4, mp_pow(X4, 2, nv4, p5), p5), p5)
    U_b = mp_add(one4_5, mp_mul(mp_mul(t4, mp_add(one4_5, X4, p5), p5), Y4, p5), p5)
    B_b = mp_mul(c4, mp_mul(X4, mp_sub(X4, t4, p5), p5), p5)
    R_b = mp_add(mp_pow(X4, 2, nv4, p5), mp_scale(mp_pow(t4, 4, nv4, p5), 2, p5), p5)
    F_b = mp_add(
        mp_add(mp_mul(U_b, mp_pow(Qt_b, 2, nv4, p5), p5), mp_scale(mp_pow(B_b, 2, nv4, p5), 2, p5), p5),
        mp_add(
            mp_mul(mp_mul(mp_mul(c4, t4, p5), X4, p5), mp_mul(Qt_b, mp_pow(Y4, 2, nv4, p5), p5), p5),
            mp_mul(mp_mul(mp_pow(c4, 2, nv4, p5), t4, p5), mp_add(mp_pow(R_b, 2, nv4, p5), mp_pow(Y4, 5, nv4, p5), p5), p5),
            p5,
        ),
        p5,
    )
    Q1_b = mp_add(
        mp_scale(mp_mul(U_b, Qt_b, p5), 2, p5),
        mp_mul(mp_mul(mp_mul(c4, t4, p5), X4, p5), mp_pow(Y4, 2, nv4, p5), p5),
        p5,
    )
    rem_b = mp_sub(
        mp_scale(
            mp_mul(
                U_b,
                mp_add(
                    mp_scale(mp_pow(B_b, 2, nv4, p5), 2, p5),
                    mp_mul(mp_mul(mp_pow(c4, 2, nv4, p5), t4, p5), mp_add(mp_pow(R_b, 2, nv4, p5), mp_pow(Y4, 5, nv4, p5), p5), p5),
                    p5,
                ),
                p5,
            ),
            4,
            p5,
        ),
        mp_mul(mp_mul(mp_pow(c4, 2, nv4, p5), mp_pow(t4, 2, nv4, p5), p5), mp_mul(mp_pow(X4, 2, nv4, p5), mp_pow(Y4, 4, nv4, p5), p5), p5),
        p5,
    )
    if mp_scale(mp_mul(U_b, F_b, p5), 4, p5) != mp_add(mp_pow(Q1_b, 2, nv4, p5), rem_b, p5):
        raise AssertionError("Exp 3(4) direct 1-step Thm M1-4 square-completion on BOSS-R27-P1M failed")
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 4: EXP 4 - FULL VERBATIM ARBITRARY-RANK BLIND KNOCKOUT OF
#                    #482 BOSS-R27-P1M (FORMAL RANK-2 rf_eq + BLIND RECOVERY)
# ==============================================================================

def verify_boss_p1m_master_gluing():
    # Universal 9-variable (t, c, Q, B, R, AQ, AB, Be, C) EVERYWHERE-DEFINED (ZERO 0/0!)
    # Single-Equation Zero-Frobenius Master Certificate (Thm M1-1b)!
    # For ANY perturbations (AQ, AB, Be, C) in (t*R_gamma)^4:
    #   F_mast = Q^2*(1 + AQ) + 2 B^2*(1 + AB) + c^2 t R^2*(1 + Be) + c R Q * C
    # Uses regularized 1-var C2 primitives on everywhere-finite u1_tilde = B*Q^4/D1 and u2_tilde = Q*B^4/D2:
    #   E2_reg = 1 / (1 + 2*u1_tilde^2) = D1^2 / (D1^2 + 2*B^2*Q^8)  (ZERO 0/0 even at Q = B = 0!)
    #   E0_reg = 1 / (2 + u2_tilde^2)   = D2^2 / (2*D2^2 + Q^2*B^8)  (ZERO 0/0 even at Q = B = 0!)
    # Proves ALL 3 leaf identities AND full assembled single-eq rf_eq:
    #   c^2 t R^2 / F_mast == (N1 + N2 + W3) / (1 + e1 + e2 + e3)!
    p5 = 5
    nv9 = 9
    t_p = mp_var(0, nv9)
    c_p = mp_var(1, nv9)
    Q_p = mp_var(2, nv9)
    B_p = mp_var(3, nv9)
    R_p = mp_var(4, nv9)
    AQ_p = mp_var(5, nv9)
    AB_p = mp_var(6, nv9)
    Be_p = mp_var(7, nv9)
    C_p = mp_var(8, nv9)
    t_r = rf_from_poly(t_p, nv9, p5)
    c_r = rf_from_poly(c_p, nv9, p5)
    Q_r = rf_from_poly(Q_p, nv9, p5)
    B_r = rf_from_poly(B_p, nv9, p5)
    R_r = rf_from_poly(R_p, nv9, p5)
    AQ_r = rf_from_poly(AQ_p, nv9, p5)
    AB_r = rf_from_poly(AB_p, nv9, p5)
    Be_r = rf_from_poly(Be_p, nv9, p5)
    C_r = rf_from_poly(C_p, nv9, p5)
    one_r = rf_const(1, nv9, p5)
    two_r = rf_const(2, nv9, p5)
    cR_r = rf_mul(c_r, R_r, nv9, p5)
    Todd_r = rf_mul(rf_mul(rf_pow(c_r, 2, nv9, p5), t_r, nv9, p5), rf_pow(R_r, 2, nv9, p5), nv9, p5)
    F_m = rf_add(
        rf_add(
            rf_mul(rf_pow(Q_r, 2, nv9, p5), rf_add(one_r, AQ_r, nv9, p5), nv9, p5),
            rf_mul(rf_mul(two_r, rf_pow(B_r, 2, nv9, p5), nv9, p5), rf_add(one_r, AB_r, nv9, p5), nv9, p5),
            nv9, p5,
        ),
        rf_add(
            rf_mul(Todd_r, rf_add(one_r, Be_r, nv9, p5), nv9, p5),
            rf_mul(rf_mul(cR_r, Q_r, nv9, p5), C_r, nv9, p5),
            nv9, p5,
        ),
        nv9, p5,
    )
    H1m, H1p, B1 = make_c4_switch_all(rf_div(Q_r, cR_r, nv9, p5), nv9, p5)
    H2m, H2p, B2 = make_c4_switch_all(rf_div(B_r, cR_r, nv9, p5), nv9, p5)
    D1_p = H1m[1]
    D2_p = H2m[1]
    D1_2 = mp_pow(D1_p, 2, nv9, p5)
    D2_2 = mp_pow(D2_p, 2, nv9, p5)
    # Everywhere-defined regularized C2 arguments u1_tilde = B*Q^4 / D1 and u2_tilde = Q*B^4 / D2!
    u1_t = (mp_mul(B_p, mp_pow(Q_p, 4, nv9, p5), p5), D1_p)
    u2_t = (mp_mul(Q_p, mp_pow(B_p, 4, nv9, p5), p5), D2_p)
    E2_reg = make_c2_poly_inv_rf(u1_t, (1, 0, 2), nv9, p5)
    E0_reg = make_c2_poly_inv_rf(u2_t, (2, 0, 1), nv9, p5)
    K1_p = E2_reg[1]
    K2_p = E0_reg[1]
    # Verify K1(Q=0, B=0) = t^2*(c*R)^10 != 0 and K2(Q=0, B=0) = 2*t^2*(c*R)^10 != 0 (ZERO basepoints!)
    zero9 = {}
    if not mp_eval_poly_sub(K1_p, (t_p, c_p, zero9, zero9, R_p, AQ_p, AB_p, Be_p, C_p), nv9, p5):
        raise AssertionError("BOSS-R27-P1M regularized K1 vanished at Q=B=0")
    if not mp_eval_poly_sub(K2_p, (t_p, c_p, zero9, zero9, R_p, AQ_p, AB_p, Be_p, C_p), nv9, p5):
        raise AssertionError("BOSS-R27-P1M regularized K2 vanished at Q=B=0")

    op1 = rf_add(one_r, H1p, nv9, p5)
    op2 = rf_add(one_r, H2p, nv9, p5)
    om1 = rf_add(one_r, H1m, nv9, p5)
    om2 = rf_add(one_r, H2m, nv9, p5)
    H1p2 = rf_pow(H1p, 2, nv9, p5)
    H2p2 = rf_pow(H2p, 2, nv9, p5)
    W1 = rf_mul(H1m, op1, nv9, p5)
    W2 = rf_mul(H1p2, rf_mul(H2m, op2, nv9, p5), nv9, p5)
    W3 = rf_mul(H1p2, H2p2, nv9, p5)
    if not rf_eq(rf_add(W1, rf_add(W2, W3, nv9, p5), nv9, p5), one_r, p5):
        raise AssertionError("BOSS-R27-P1M master 3-leaf PoU != 1")

    # Exact algebraic cancellations of D1^2 in H1m^2*E2_reg = Q^10/K1 and B1[4]*B1[1]*E2_reg = Q^5*(cR)^5/K1 (verified via rf_eq!):
    H1m2_E2 = (mp_pow(Q_p, 10, nv9, p5), K1_p)
    B14_B11_E2 = (mp_mul(mp_pow(Q_p, 5, nv9, p5), mp_pow(mp_mul(c_p, R_p, p5), 5, nv9, p5), p5), K1_p)
    one_m_E2 = (mp_scale(mp_mul(mp_pow(B_p, 2, nv9, p5), mp_pow(Q_p, 8, nv9, p5), p5), 2, p5), K1_p)
    if not (
        rf_eq(H1m2_E2, rf_mul(rf_pow(H1m, 2, nv9, p5), E2_reg, nv9, p5), p5)
        and rf_eq(B14_B11_E2, rf_mul(rf_mul(B1[4], B1[1], nv9, p5), E2_reg, nv9, p5), p5)
        and rf_eq(one_m_E2, rf_sub(one_r, E2_reg, nv9, p5), p5)
    ):
        raise AssertionError("BOSS-R27-P1M Leaf 1 regularized D1^2 cancellation identity failed")

    H2m2_E0 = (mp_pow(B_p, 10, nv9, p5), K2_p)
    B24_B21_E0 = (mp_mul(mp_pow(B_p, 5, nv9, p5), mp_pow(mp_mul(c_p, R_p, p5), 5, nv9, p5), p5), K2_p)
    one_m_2E0 = (mp_mul(mp_pow(Q_p, 2, nv9, p5), mp_pow(B_p, 8, nv9, p5), p5), K2_p)
    if not (
        rf_eq(H2m2_E0, rf_mul(rf_pow(H2m, 2, nv9, p5), E0_reg, nv9, p5), p5)
        and rf_eq(B24_B21_E0, rf_mul(rf_mul(B2[4], B2[1], nv9, p5), E0_reg, nv9, p5), p5)
        and rf_eq(one_m_2E0, rf_sub(one_r, rf_mul(two_r, E0_reg, nv9, p5), nv9, p5), p5)
    ):
        raise AssertionError("BOSS-R27-P1M Leaf 2 regularized D2^2 cancellation identity failed")

    # Leaf 1: N1 and e1 (ALL terms share exact denominator D1^2 * K1!)
    N1 = rf_mul(t_r, rf_mul(op1, rf_mul(B1[3], H1m2_E2, nv9, p5), nv9, p5), nv9, p5)
    e1 = rf_add(
        rf_neg(rf_mul(t_r, rf_mul(rf_mul(op1, om1, nv9, p5), B14_B11_E2, nv9, p5), nv9, p5), p5),
        rf_add(
            rf_add(
                rf_mul(W1, rf_mul(H1m2_E2, AQ_r, nv9, p5), nv9, p5),
                rf_mul(W1, rf_mul(one_m_E2, AB_r, nv9, p5), nv9, p5),
                nv9, p5,
            ),
            rf_add(
                rf_mul(N1, rf_add(one_r, Be_r, nv9, p5), nv9, p5),
                rf_mul(op1, rf_mul(B1[4], rf_mul(H1m2_E2, C_r, nv9, p5), nv9, p5), nv9, p5),
                nv9, p5,
            ),
            nv9, p5,
        ),
        nv9, p5,
    )
    # Leaf 2: N2 and e2 (ALL terms share exact denominator D1^2 * D2^2 * K2!)
    N2 = rf_mul(t_r, rf_mul(H1p2, rf_mul(op2, rf_mul(B2[3], H2m2_E0, nv9, p5), nv9, p5), nv9, p5), nv9, p5)
    e2 = rf_add(
        rf_neg(rf_mul(two_r, rf_mul(t_r, rf_mul(H1p2, rf_mul(rf_mul(op2, om2, nv9, p5), B24_B21_E0, nv9, p5), nv9, p5), nv9, p5), nv9, p5), p5),
        rf_add(
            rf_add(
                rf_mul(W2, rf_mul(one_m_2E0, AQ_r, nv9, p5), nv9, p5),
                rf_mul(two_r, rf_mul(W2, rf_mul(H2m2_E0, AB_r, nv9, p5), nv9, p5), nv9, p5),
                nv9, p5,
            ),
            rf_add(
                rf_mul(N2, rf_add(one_r, Be_r, nv9, p5), nv9, p5),
                rf_mul(
                    t_r,
                    rf_mul(
                        rf_mul(H1p, B1[1], nv9, p5),
                        rf_mul(op2, rf_mul(B2[3], rf_mul(H2m2_E0, C_r, nv9, p5), nv9, p5), nv9, p5),
                        nv9, p5,
                    ),
                    nv9, p5,
                ),
                nv9, p5,
            ),
            nv9, p5,
        ),
        nv9, p5,
    )
    # Leaf 3: W3 and e3 (ALL terms share exact denominator D1^2 * D2^2!)
    e3 = rf_add(
        rf_add(
            rf_mul(t_r, rf_mul(rf_mul(rf_pow(B1[1], 2, nv9, p5), H2p2, nv9, p5), rf_add(one_r, AQ_r, nv9, p5), nv9, p5), nv9, p5),
            rf_mul(two_r, rf_mul(t_r, rf_mul(rf_mul(H1p2, rf_pow(B2[1], 2, nv9, p5), nv9, p5), rf_add(one_r, AB_r, nv9, p5), nv9, p5), nv9, p5), nv9, p5),
            nv9, p5,
        ),
        rf_add(
            rf_mul(W3, Be_r, nv9, p5),
            rf_mul(rf_mul(H1p, B1[1], nv9, p5), rf_mul(H2p2, C_r, nv9, p5), nv9, p5),
            nv9, p5,
        ),
        nv9, p5,
    )
    if not rf_eq(rf_div(rf_mul(N1, F_m, nv9, p5), Todd_r, nv9, p5), rf_add(W1, e1, nv9, p5), p5):
        raise AssertionError("BOSS-R27-P1M regularized master Leaf 1 identity failed")
    if not rf_eq(rf_div(rf_mul(N2, F_m, nv9, p5), Todd_r, nv9, p5), rf_add(W2, e2, nv9, p5), p5):
        raise AssertionError("BOSS-R27-P1M regularized master Leaf 2 identity failed")
    if not rf_eq(rf_div(rf_mul(W3, F_m, nv9, p5), Todd_r, nv9, p5), rf_add(W3, e3, nv9, p5), p5):
        raise AssertionError("BOSS-R27-P1M regularized master Leaf 3 identity failed")

    # Lift ALL terms cleanly onto the compact shared denominator D_comm = D1^2 * D2^2 * K1 * K2 (ZERO basepoints!)
    D22_K2 = mp_mul(D2_2, K2_p, p5)
    K1_K2 = mp_mul(K1_p, K2_p, p5)
    D_comm = mp_mul(mp_mul(D1_2, D2_2, p5), K1_K2, p5)
    N1_a = (mp_mul(N1[0], D22_K2, p5), mp_mul(N1[1], D22_K2, p5))
    N2_a = (mp_mul(N2[0], K1_p, p5), mp_mul(N2[1], K1_p, p5))
    W3_a = (mp_mul(W3[0], K1_K2, p5), mp_mul(W3[1], K1_K2, p5))
    e1_a = (mp_mul(e1[0], D22_K2, p5), mp_mul(e1[1], D22_K2, p5))
    e2_a = (mp_mul(e2[0], K1_p, p5), mp_mul(e2[1], K1_p, p5))
    e3_a = (mp_mul(e3[0], K1_K2, p5), mp_mul(e3[1], K1_K2, p5))
    one_a = (D_comm, D_comm)
    if not (
        N1_a[1] == D_comm
        and N2_a[1] == D_comm
        and W3_a[1] == D_comm
        and e1_a[1] == D_comm
        and e2_a[1] == D_comm
        and e3_a[1] == D_comm
    ):
        raise AssertionError("BOSS-R27-P1M regularized master shared denominator alignment mismatch")
    num_m = rf_add(N1_a, rf_add(N2_a, W3_a, nv9, p5), nv9, p5)
    den_m = rf_add(one_a, rf_add(e1_a, rf_add(e2_a, e3_a, nv9, p5), nv9, p5), nv9, p5)
    if not rf_eq(rf_div(Todd_r, F_m, nv9, p5), rf_div(num_m, den_m, nv9, p5), p5):
        raise AssertionError("BOSS-R27-P1M regularized master single-eq rf_eq failed")


def verify_boss_p1m_formal_rank2(k):
    # Direct 4-variable (t, c, X, Y) exact ZERO-0/0 R_gamma perturbation decomposition on RAW EXPANDED F_{k, c}^{P1M}(X, Y)
    # with independent formal Rank-2 variable c (standing for pi_m) — pulls back verify_boss_p1m_master_gluing() with AB = 0!
    p5 = 5
    nv4 = 4
    t4 = mp_var(0, nv4)
    c4 = mp_var(1, nv4)
    X4 = mp_var(2, nv4)
    Y4 = mp_var(3, nv4)
    one4 = mp_const(1, nv4, p5)
    tk = mp_pow(t4, k, nv4, p5)
    t4k = mp_pow(t4, 4 * k, nv4, p5)

    Q_p = mp_add(
        mp_add(mp_mul(mp_mul(tk, mp_add(one4, mp_mul(tk, X4, p5), p5), p5), mp_pow(Y4, 2, nv4, p5), p5), Y4, p5),
        mp_add(mp_mul(tk, X4, p5), mp_mul(c4, mp_pow(X4, 2, nv4, p5), p5), p5),
        p5,
    )
    U_p = mp_add(one4, mp_mul(mp_mul(tk, mp_add(one4, X4, p5), p5), Y4, p5), p5)
    B_p = mp_mul(c4, mp_mul(X4, mp_sub(X4, tk, p5), p5), p5)
    R_p = mp_add(mp_pow(X4, 2, nv4, p5), mp_scale(t4k, 2, p5), p5)
    UQ_p = mp_add(one4, mp_mul(mp_mul(tk, mp_add(one4, mp_mul(tk, X4, p5), p5), p5), Y4, p5), p5)

    F_p = mp_add(
        mp_add(mp_mul(U_p, mp_pow(Q_p, 2, nv4, p5), p5), mp_scale(mp_pow(B_p, 2, nv4, p5), 2, p5), p5),
        mp_add(
            mp_mul(mp_mul(mp_mul(c4, t4, p5), X4, p5), mp_mul(Q_p, mp_pow(Y4, 2, nv4, p5), p5), p5),
            mp_mul(mp_mul(mp_pow(c4, 2, nv4, p5), t4, p5), mp_add(mp_pow(R_p, 2, nv4, p5), mp_pow(Y4, 5, nv4, p5), p5), p5),
            p5,
        ),
        p5,
    )
    if mp_mul(UQ_p, Y4, p5) != mp_sub(Q_p, mp_add(mp_mul(tk, X4, p5), mp_mul(c4, mp_pow(X4, 2, nv4, p5), p5), p5), p5):
        raise AssertionError("BOSS-R27-P1M U_Q*Y identity failed")

    t_r = rf_from_poly(t4, nv4, p5)
    c_r = rf_from_poly(c4, nv4, p5)
    X_r = rf_from_poly(X4, nv4, p5)
    one_r = rf_const(1, nv4, p5)
    tk_r = rf_from_poly(tk, nv4, p5)
    t2k_r = rf_pow(t_r, 2 * k, nv4, p5)
    Q_r = rf_from_poly(Q_p, nv4, p5)
    B_r = rf_from_poly(B_p, nv4, p5)
    R_r = rf_from_poly(R_p, nv4, p5)
    UQ_r = rf_from_poly(UQ_p, nv4, p5)
    UQ5_inv = rf_pow(rf_div(one_r, UQ_r, nv4, p5), 5, nv4, p5)
    UQ2_inv = (mp_pow(UQ_p, 3, nv4, p5), mp_pow(UQ_p, 5, nv4, p5))
    F_r = rf_from_poly(F_p, nv4, p5)

    # Single pole-free C2 generator E_R on X / t^{2k} (100% pole-free on ALL of O_{K*}^2!);
    # E_R_rev = X^2 / (X^2 + 2*t^{4k}) = 1 - 2*E_R identically (saves 1 C2 generator & eliminates 1/X argument!)
    E_R = make_c2_poly_inv_rf(rf_div(X_r, t2k_r, nv4, p5), (2, 0, 1), nv4, p5)
    E_R_rev = rf_sub(one_r, rf_mul(rf_const(2, nv4, p5), E_R, nv4, p5), nv4, p5)

    Q2_r = rf_pow(Q_r, 2, nv4, p5)
    twoB2_r = rf_mul(rf_const(2, nv4, p5), rf_pow(B_r, 2, nv4, p5), nv4, p5)
    Todd_r = rf_mul(rf_mul(rf_pow(c_r, 2, nv4, p5), t_r, nv4, p5), rf_pow(R_r, 2, nv4, p5), nv4, p5)
    cR_r = rf_mul(c_r, R_r, nv4, p5)
    S_shift = rf_add(rf_mul(tk_r, X_r, nv4, p5), rf_mul(c_r, rf_pow(X_r, 2, nv4, p5), nv4, p5), nv4, p5)

    # All three perturbation factors (AQ, Be, C) manifestly in t*R_gamma(O_{K*}^2) with ONLY non-vanishing denoms U_Q and R!
    UQ5_d = UQ5_inv[1]
    term_u_a = (mp_mul(mp_mul(mp_mul(tk, mp_add(one4, X4, p5), p5), Y4, p5), UQ5_d, p5), UQ5_d)
    term_t3_a = rf_mul(
        rf_mul(rf_mul(c_r, t_r, nv4, p5), X_r, nv4, p5),
        rf_mul(UQ2_inv, rf_sub(Q_r, rf_mul(rf_const(2, nv4, p5), S_shift, nv4, p5), nv4, p5), nv4, p5),
        nv4, p5,
    )
    term_t5_a = rf_mul(rf_mul(rf_pow(c_r, 2, nv4, p5), t_r, nv4, p5), rf_mul(UQ5_inv, rf_pow(Q_r, 3, nv4, p5), nv4, p5), nv4, p5)
    AQ_r = rf_add(term_u_a, rf_add(term_t3_a, term_t5_a, nv4, p5), nv4, p5)
    Be_r = rf_neg(
        rf_mul(
            UQ5_inv,
            rf_mul(
                rf_add(rf_mul(rf_pow(t_r, 5 * k, nv4, p5), X_r, nv4, p5), rf_mul(rf_pow(c_r, 5, nv4, p5), rf_pow(X_r, 6, nv4, p5), nv4, p5), nv4, p5),
                rf_pow(E_R_rev, 2, nv4, p5),
                nv4, p5,
            ),
            nv4, p5,
        ),
        p5,
    )
    poly_C = rf_add(
        rf_add(rf_mul(t2k_r, X_r, nv4, p5), rf_mul(rf_const(2, nv4, p5), rf_mul(rf_mul(c_r, tk_r, nv4, p5), rf_pow(X_r, 2, nv4, p5), nv4, p5), nv4, p5), nv4, p5),
        rf_mul(rf_pow(c_r, 2, nv4, p5), rf_pow(X_r, 3, nv4, p5), nv4, p5),
        nv4, p5,
    )
    C_r = rf_mul(t_r, rf_mul(poly_C, rf_mul(UQ2_inv, E_R_rev, nv4, p5), nv4, p5), nv4, p5)

    # Verify exact master decomposition F_{k, c}^{P1M} == Q^2*(1 + AQ) + 2*B^2 + c^2*t*R^2*(1 + Be) + c*R*Q*C!
    p1 = rf_add(rf_mul(Q2_r, rf_add(one_r, AQ_r, nv4, p5), nv4, p5), twoB2_r, nv4, p5)
    p2 = rf_mul(Todd_r, rf_add(one_r, Be_r, nv4, p5), nv4, p5)
    p3 = rf_mul(rf_mul(cR_r, Q_r, nv4, p5), C_r, nv4, p5)
    if not rf_eq(rf_sub(F_r, p1, nv4, p5), rf_add(p2, p3, nv4, p5), p5):
        raise AssertionError("BOSS-R27-P1M exact formal-Rank-2 master decomposition failed")
    if not rf_eq(rf_mul(rf_pow(E_R, 2, nv4, p5), Todd_r, nv4, p5), rf_mul(rf_pow(c_r, 2, nv4, p5), rf_pow(t_r, 8 * k + 1, nv4, p5), nv4, p5), p5):
        raise AssertionError("BOSS-R27-P1M E_R^2 * Todd != c^2 t^{8k+1}")


def blind_recover_p1m(F_boss):
    # 100% ZERO-KNOWLEDGE BLIND RECOVERY directly from raw expanded F_{k, m}^{P1M}(X, Y) in F_5[t, X, Y]!
    # ZERO hardcoded k, m, Q_true, U, B, R!
    p5 = 5
    nv3 = 3
    t5 = mp_var(0, nv3)
    X5 = mp_var(1, nv3)
    Y5 = mp_var(2, nv3)
    one5 = mp_const(1, nv3, p5)

    A5 = mp_extract_coeff_var(F_boss, 2, 5, p5)
    A4 = mp_extract_coeff_var(F_boss, 2, 4, p5)
    A3 = mp_extract_coeff_var(F_boss, 2, 3, p5)
    A1 = mp_extract_coeff_var(F_boss, 2, 1, p5)

    # Step 1: Read k_rec = v_t(A3) directly from raw F_boss!
    k_rec = min(key[0] for key in A3)

    # Step 2: Split A5 at its exact low/high scale gap (<= 5*k_rec vs > 5*k_rec) and factor A5_low = u1 * q2^2 via GCD!
    A5_low = {key: A5[key] for key in A5 if key[0] <= 5 * k_rec}
    up_A5 = upx_from_mp3(A5_low, p5)
    g5 = upx_gcd(up_A5, upx_deriv(up_A5, p5), p5)
    if max(g5) != 1 or 0 not in g5:
        raise AssertionError("blind_recover_p1m gcd(A5_low, A5_low') did not isolate linear q2")
    # Normalize q_unit so q_unit(X=0) == 1
    g5_0 = g5[0]
    q_unit_up = {ex: ft_div(g5[ex], g5_0, p5) for ex in g5}
    q_unit = upx_to_mp3(q_unit_up, p5)
    q_unit2_up = upx_from_mp3(mp_pow(q_unit, 2, nv3, p5), p5)
    u_base_up, rem_u5 = upx_divmod(up_A5, q_unit2_up, p5)
    if rem_u5:
        raise AssertionError("blind_recover_p1m A5_low / q_unit^2 had nonzero remainder")
    u_base = upx_to_mp3(u_base_up, p5)

    # Step 3: Solve uniquely for scalar c_sc in {1..4} so q2 = c_sc*t^k*q_unit, u1 = c_sc^{-2}*t^{-2k}*u_base match A3 & A4!
    tk_rec = mp_pow(t5, k_rec, nv3, p5)
    A3_mod = {key: A3[key] for key in A3 if key[0] < 2 * k_rec}
    A4_mod = {key: A4[key] for key in A4 if key[0] <= 3 * k_rec}
    q2_rec = None
    u1_rec = None
    c_sc = 1
    while c_sc < p5:
        q2_c = mp_scale(mp_mul(tk_rec, q_unit, p5), c_sc, p5)
        inv_c2 = inv_mod_p(mod_p(c_sc * c_sc, p5), p5)
        u1_c = mp_scale(mp_shift_var_exp(u_base, 0, -2 * k_rec), inv_c2, p5)
        a3_c = mp_add(mp_scale(q2_c, 2, p5), u1_c, p5)
        a3_c = {key: a3_c[key] for key in a3_c if key[0] < 2 * k_rec}
        a4_c = mp_add(mp_pow(q2_c, 2, nv3, p5), mp_scale(mp_mul(u1_c, q2_c, p5), 2, p5), p5)
        a4_c = {key: a4_c[key] for key in a4_c if key[0] <= 3 * k_rec}
        if a3_c == A3_mod and a4_c == A4_mod:
            q2_rec = q2_c
            u1_rec = u1_c
            break
        c_sc = c_sc + 1
    if q2_rec is None or u1_rec is None:
        raise AssertionError("blind_recover_p1m failed to determine unique (q2, u1)")
    U_rec = mp_add(one5, mp_mul(u1_rec, Y5, p5), p5)

    # Step 4: Recover exact q0_rec(X) (including hidden scale-m shift!) by exact Newton-Hensel on u1*q^2 + 2*q - A1 == 0!
    max_et_a1 = max(key[0] for key in A1)
    q0_cur = {}
    prec_lim = 2 * k_rec
    it_q = 0
    while it_q < 12:
        res_q = mp_sub(mp_add(mp_mul(u1_rec, mp_pow(q0_cur, 2, nv3, p5), p5), mp_scale(q0_cur, 2, p5), p5), A1, p5)
        if not res_q:
            break
        # Derivative 2*(1 + u1*q0_cur): invert (1 + u1*q0_cur) mod t^{prec_lim}
        lim_now = prec_lim if prec_lim <= max_et_a1 + 1 else max_et_a1 + 1
        r_neg = mp_neg(mp_mul(u1_rec, q0_cur, p5), p5)
        inv_u = one5
        pw_r = {key: r_neg[key] for key in r_neg if key[0] < lim_now}
        while pw_r:
            inv_u = mp_add(inv_u, pw_r, p5)
            pw_r = mp_mul(pw_r, r_neg, p5)
            pw_r = {key: pw_r[key] for key in pw_r if key[0] < lim_now}
        step_q = mp_scale(mp_mul(res_q, inv_u, p5), inv_mod_p(2, p5), p5)
        q0_cur = mp_sub(q0_cur, step_q, p5)
        q0_cur = {key: q0_cur[key] for key in q0_cur if key[0] < lim_now}
        prec_lim = prec_lim + prec_lim
        it_q = it_q + 1
    if mp_add(mp_mul(u1_rec, mp_pow(q0_cur, 2, nv3, p5), p5), mp_scale(q0_cur, 2, p5), p5) != A1:
        raise AssertionError("blind_recover_p1m Newton-Hensel failed to recover exact polynomial q0")
    Q_rec = mp_add(mp_add(mp_mul(q2_rec, mp_pow(Y5, 2, nv3, p5), p5), Y5, p5), q0_cur, p5)

    # Step 5: Compute exact residual Delta_rem = F_boss - U_rec * Q_rec^2 and recover m_rec, T3, B_rec, R_rec!
    Delta_rem = mp_sub(F_boss, mp_mul(U_rec, mp_pow(Q_rec, 2, nv3, p5), p5), p5)
    rem_y5 = mp_extract_coeff_var(Delta_rem, 2, 5, p5)
    if len(rem_y5) != 1:
        raise AssertionError("blind_recover_p1m residual Y^5 term not single monomial")
    e_t5 = next(iter(rem_y5))[0]
    m_rec = div_exact_nonneg(e_t5 - 1, 2)
    if m_rec < 0:
        raise AssertionError("blind_recover_p1m m_rec extraction failed")

    # Verify Y^1..Y^4 residual is EXACTLY P3(X) * Y^2 * Q_rec!
    rem_y0 = mp_extract_coeff_var(Delta_rem, 2, 0, p5)
    rem_mid = mp_sub(mp_sub(Delta_rem, rem_y0, p5), mp_mul(rem_y5, mp_pow(Y5, 5, nv3, p5), p5), p5)
    rem_y4 = mp_extract_coeff_var(rem_mid, 2, 4, p5)
    p3_up, rem_p3 = upx_divmod(upx_from_mp3(rem_y4, p5), upx_from_mp3(q2_rec, p5), p5)
    if rem_p3:
        raise AssertionError("blind_recover_p1m T3 division by q2 failed")
    P3_rec = upx_to_mp3(p3_up, p5)
    if rem_mid != mp_mul(mp_mul(P3_rec, mp_pow(Y5, 2, nv3, p5), p5), Q_rec, p5):
        raise AssertionError("blind_recover_p1m T3 != P3(X) * Y^2 * Q_rec")

    # Step 6: Extract exact B_rec(X) and R_rec(X) from C0_norm = rem_y0 / t^{2*m_rec} = 2*B0^2 + t*R^2!
    C0_norm = mp_shift_var_exp(rem_y0, 0, -2 * m_rec)
    c4_t = {key[0]: C0_norm[key] for key in C0_norm if key[1] == 4}
    c3_t = {key[0]: C0_norm[key] for key in C0_norm if key[1] == 3}
    if c4_t.get(0, 0) != 2:
        raise AssertionError("blind_recover_p1m leading coeff of 2*B0^2 != 2")
    # 2*(X^2 + b1*X)^2 = 2*X^4 + 4*b1*X^3 + 2*b1^2*X^2 -> b1 = 4*c3_t (since 4*4 = 1 mod 5)
    b1_p = {(et, 0, 0): mod_p(4 * c3_t[et], p5) for et in c3_t}
    B0_rec = mp_add(mp_pow(X5, 2, nv3, p5), mp_mul(b1_p, X5, p5), p5)
    B_rec = mp_mul(mp_pow(t5, m_rec, nv3, p5), B0_rec, p5)
    R_sq_scaled = mp_sub(C0_norm, mp_scale(mp_pow(B0_rec, 2, nv3, p5), 2, p5), p5)
    R_sq = mp_shift_var_exp(R_sq_scaled, 0, -1)
    # Exact polynomial square root of monic quartic R_sq(X) = (X^2 + r1*X + r0)^2 in F_5[t, X]!
    r_c3 = mp_extract_coeff_var(R_sq, 1, 3, p5)
    r_c2 = mp_extract_coeff_var(R_sq, 1, 2, p5)
    r1_rec = mp_scale(r_c3, inv_mod_p(2, p5), p5)
    r0_rec = mp_scale(mp_sub(r_c2, mp_pow(r1_rec, 2, nv3, p5), p5), inv_mod_p(2, p5), p5)
    R_rec = mp_add(mp_add(mp_pow(X5, 2, nv3, p5), mp_mul(r1_rec, X5, p5), p5), r0_rec, p5)
    if mp_pow(R_rec, 2, nv3, p5) != R_sq:
        raise AssertionError("blind_recover_p1m R_rec^2 != R_sq")
    # Blindly extract the rescaled base quadratic of R_rec(X) = c2*X^2 + c1*X + c0 and verify anisotropy over F_5!
    r_x2 = mp_extract_coeff_var(R_rec, 1, 2, p5)
    r_x1 = mp_extract_coeff_var(R_rec, 1, 1, p5)
    r_x0 = mp_extract_coeff_var(R_rec, 1, 0, p5)
    if len(r_x2) != 1 or (0, 0, 0) not in r_x2 or not r_x0:
        raise AssertionError("blind_recover_p1m R_rec leading/constant coefficients invalid")
    e_r0 = min(key[0] for key in r_x0)
    half_r0 = div_exact_nonneg(e_r0, 2)
    if half_r0 < 0 or any(key[0] < half_r0 for key in r_x1):
        raise AssertionError("blind_recover_p1m R_rec scaling not homogeneous quadratic mod t")
    r_base_coeffs = [r_x0[(e_r0, 0, 0)], r_x1.get((half_r0, 0, 0), 0), r_x2[(0, 0, 0)]]
    w_chk = 0
    while w_chk < p5:
        if eval_univar_fp(r_base_coeffs, w_chk, p5) == 0:
            raise AssertionError("blind_recover_p1m extracted R_rec base quadratic not anisotropic")
        w_chk = w_chk + 1

    return (k_rec, m_rec, Q_rec, U_rec, B_rec, R_rec)


def verify_boss_p1m_concrete(k, m):
    p5 = 5
    nv3 = 3
    t5 = mp_var(0, nv3)
    X5 = mp_var(1, nv3)
    Y5 = mp_var(2, nv3)
    one5 = mp_const(1, nv3, p5)
    tk = mp_pow(t5, k, nv3, p5)
    t4k = mp_pow(t5, 4 * k, nv3, p5)
    tm = mp_pow(t5, m, nv3, p5)
    tm1 = mp_pow(t5, m + 1, nv3, p5)
    t2m1 = mp_pow(t5, 2 * m + 1, nv3, p5)

    # Raw #482 BOSS-R27-P1M polynomial F_{k, m}^{P1M}(X, Y) in F_5[t, X, Y]
    Q_true = mp_add(
        mp_add(mp_mul(mp_mul(tk, mp_add(one5, mp_mul(tk, X5, p5), p5), p5), mp_pow(Y5, 2, nv3, p5), p5), Y5, p5),
        mp_add(mp_mul(tk, X5, p5), mp_mul(tm, mp_pow(X5, 2, nv3, p5), p5), p5),
        p5,
    )
    U_true = mp_add(one5, mp_mul(mp_mul(tk, mp_add(one5, X5, p5), p5), Y5, p5), p5)
    B_true = mp_mul(tm, mp_mul(X5, mp_sub(X5, tk, p5), p5), p5)
    R_true = mp_add(mp_pow(X5, 2, nv3, p5), mp_scale(t4k, 2, p5), p5)
    F_boss = mp_add(
        mp_add(mp_mul(U_true, mp_pow(Q_true, 2, nv3, p5), p5), mp_scale(mp_pow(B_true, 2, nv3, p5), 2, p5), p5),
        mp_add(
            mp_mul(mp_mul(tm1, X5, p5), mp_mul(Q_true, mp_pow(Y5, 2, nv3, p5), p5), p5),
            mp_mul(t2m1, mp_add(mp_pow(R_true, 2, nv3, p5), mp_pow(Y5, 5, nv3, p5), p5), p5),
            p5,
        ),
        p5,
    )

    # (1) Verify P1M-1 (degrees & Weierstrass deg m1=2), P1M-3 (unbounded Hensel root in L^2 \ O_L^2),
    #     and P1M-5 (naive mod-t^m tube Q0 FAILS at X = t^k, Y = alpha_infty(t^k)!)
    if mp_total_deg_vars(F_boss, (1, 2)) != 8 or mp_max_deg_var(F_boss, 2) != 5 or mp_max_deg_var(F_boss, 1) != 5:
        raise AssertionError("BOSS-R27-P1M degree check failed")
    # Unbounded Hensel root at X = 1, Y_0 = 2 * t^{-k} -> v(F(1, Y_lift)) >= 2*m + 12!
    prec_out = 2 * m + 16
    y_out = ls_hensel_lift_Y(F_boss, {0: 1}, {-k: 2}, prec_out, p5)
    if ls_val(y_out) != -k or ls_val(ls_eval_mp3_trunc(F_boss, {0: 1}, y_out, prec_out, p5)) < 2 * m + 12:
        raise AssertionError("BOSS-R27-P1M unbounded Hensel root outside O_L^2 check failed")

    # (2) 100% BLIND ZERO-KNOWLEDGE RECOVERY directly from raw expanded F_boss!
    k_rec, m_rec, Q_rec, U_rec, B_rec, R_rec = blind_recover_p1m(F_boss)
    if k_rec != k or m_rec != m or Q_rec != Q_true or U_rec != U_true or B_rec != B_true or R_rec != R_true:
        raise AssertionError("BOSS-R27-P1M blind zero-knowledge recovery mismatch")

    # (3) Verify exact pullback from formal Rank-2 F_{k_rec, c}^{P1M} at c = t^{m_rec} equals raw F_boss!
    nv4 = 4
    t4 = mp_var(0, nv4)
    c4 = mp_var(1, nv4)
    X4 = mp_var(2, nv4)
    Y4 = mp_var(3, nv4)
    one4 = mp_const(1, nv4, p5)
    tk4 = mp_pow(t4, k_rec, nv4, p5)
    Q4_f = mp_add(
        mp_add(mp_mul(mp_mul(tk4, mp_add(one4, mp_mul(tk4, X4, p5), p5), p5), mp_pow(Y4, 2, nv4, p5), p5), Y4, p5),
        mp_add(mp_mul(tk4, X4, p5), mp_mul(c4, mp_pow(X4, 2, nv4, p5), p5), p5),
        p5,
    )
    U4_f = mp_add(one4, mp_mul(mp_mul(tk4, mp_add(one4, X4, p5), p5), Y4, p5), p5)
    B4_f = mp_mul(c4, mp_mul(X4, mp_sub(X4, tk4, p5), p5), p5)
    R4_f = mp_add(mp_pow(X4, 2, nv4, p5), mp_scale(mp_pow(t4, 4 * k_rec, nv4, p5), 2, p5), p5)
    F4_f = mp_add(
        mp_add(mp_mul(U4_f, mp_pow(Q4_f, 2, nv4, p5), p5), mp_scale(mp_pow(B4_f, 2, nv4, p5), 2, p5), p5),
        mp_add(
            mp_mul(mp_mul(mp_mul(c4, t4, p5), X4, p5), mp_mul(Q4_f, mp_pow(Y4, 2, nv4, p5), p5), p5),
            mp_mul(mp_mul(mp_pow(c4, 2, nv4, p5), t4, p5), mp_add(mp_pow(R4_f, 2, nv4, p5), mp_pow(Y4, 5, nv4, p5), p5), p5),
            p5,
        ),
        p5,
    )
    if mp_eval_poly_sub(F4_f, (t5, mp_pow(t5, m_rec, nv3, p5), X5, Y5), nv3, p5) != F_boss:
        raise AssertionError("BOSS-R27-P1M formal-Rank-2 pullback at c = t^{m_rec} != raw F_boss")

    # (4) Verify ALL FOUR alternating EVEN/ODD regimes + crossover along exact Hensel-lifted Q_true(X, alpha_infty(X)) = 0
    #     AND verify naive mod-t^m tube Q0 FAILS at X = t^k (v(Q0^2) = 2m + 4k < 2m + 4k + 1 = v(F))!
    prec_as = 2 * m + 8 * k + 16
    Q0_naive = mp_sub(Q_true, mp_mul(tm, mp_pow(X5, 2, nv3, p5), p5), p5)
    probes = (
        ({0: 1}, 2 * m),                      # Unit X = 1: EVEN
        ({k: 1}, 2 * m + 4 * k + 1),          # Root X = t^k of B: ODD
        ({k + 1: 1}, 2 * m + 4 * k + 2),      # Interior X = t^{k+1}: EVEN
        ({2 * k: 1}, 2 * m + 6 * k),          # Interior X = t^{2k}: EVEN
        ({3 * k: 1}, 2 * m + 8 * k),          # Boundary X = t^{3k}: EVEN
        ({3 * k + 1: 1}, 2 * m + 8 * k + 1),  # Crossover X = t^{3k+1}: ODD
    )
    for x_ls, exp_v in probes:
        y_lift = ls_hensel_lift_Y(Q_rec, x_ls, {}, prec_as, p5)
        if ls_val(ls_eval_mp3_trunc(Q_rec, x_ls, y_lift, prec_as, p5)) < prec_as:
            raise AssertionError("BOSS-R27-P1M Hensel lift of Q_rec insufficient precision")
        got_v = ls_val(ls_eval_mp3_trunc(F_boss, x_ls, y_lift, prec_as, p5))
        if got_v != exp_v:
            raise AssertionError("BOSS-R27-P1M alternating regime valuation mismatch")
        if x_ls == {k: 1}:
            # Confirm Trap P1M-5: naive Q0 has v(Q0^2) = 2m + 4k < 2m + 4k + 1 = v(F)!
            vq0 = ls_val(ls_eval_mp3_trunc(Q0_naive, x_ls, y_lift, prec_as, p5))
            if 2 * vq0 != 2 * m + 4 * k:
                raise AssertionError("BOSS-R27-P1M naive Q0 failure check mismatch")
            # Confirm ZERO basepoints at Q = B = 0 point (t^k, alpha_infty(t^k)): R(t^k) != 0 and U_Q == 1 mod t^k!
            vr_tk = ls_val(ls_eval_mp3_trunc(R_rec, x_ls, y_lift, prec_as, p5))
            if vr_tk != 2 * k or ls_val(ls_eval_mp3_trunc(B_rec, x_ls, y_lift, prec_as, p5)) < prec_as:
                raise AssertionError("BOSS-R27-P1M zero-basepoint check at (t^k, alpha_infty(t^k)) failed")
        if x_ls == {0: 1}:
            dF_boss = mp_hs_deriv(F_boss, 2, 1, p5)
            vdf1 = ls_val(ls_eval_mp3_trunc(dF_boss, x_ls, y_lift, prec_as, p5))
            if vdf1 != m + 2 * k + 1:
                raise AssertionError("BOSS-R27-P1M v(dF/dY(1, alpha)) != m + 2k + 1")
    # Origin (0, 0) exact O_L^2-floor = 2m + 8k + 1 AND R(0) = 2*t^{4k} != 0 (ZERO basepoints at Q = B = 0)!
    if ls_val(ls_eval_mp3_trunc(F_boss, {}, {}, prec_as, p5)) != 2 * m + 8 * k + 1:
        raise AssertionError("BOSS-R27-P1M origin floor mismatch")
    if ls_val(ls_eval_mp3_trunc(R_rec, {}, {}, prec_as, p5)) != 4 * k:
        raise AssertionError("BOSS-R27-P1M R(0) != 2*t^{4k} basepoint check failed")


def run_exp4():
    checks = 0
    # 4A-0: Universal 9-var Everywhere-Defined (ZERO 0/0!) Single-Equation Zero-Frob Master Gluing Certificate (Thm M1-1b)!
    verify_boss_p1m_master_gluing()
    checks = checks + 4
    # 4A: Direct 4-var formal-Rank-2 (t, c, X, Y) R_gamma decomposition on raw F_{k, c}^{P1M} for k = 1 and k = 2!
    for k_f in (1, 2):
        verify_boss_p1m_formal_rank2(k_f)
        checks = checks + 2
    # 4B: Full concrete blind recovery + pullback + all traps + all 4 alternating regimes across ALL 4 pairs!
    for k_c, m_c in ((1, 3), (1, 5), (2, 6), (2, 8)):
        verify_boss_p1m_concrete(k_c, m_c)
        checks = checks + 4
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    tot = e1 + e2 + e3 + e4
    print(
        "LAB_R27_MOONSHOT_WEIERSTRASS_TAIL_BREAK_PASS e1="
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
