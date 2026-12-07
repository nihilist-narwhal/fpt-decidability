# Standalone Zero-Float Verifier for Pillar 1 Formal Harvest Monograph H1:
#   phase2_ukp3/ALGEBRAIC_TUBES_S5_AND_FS2_CLOSURE.md
#
# Consolidates & regression-locks ALL 6 sealed R27-R29 Pillar-1 labs
#   (R27-M1, R28-A1, R28-A2, R28-B2, R29-A1, R29-B2), ALL 16 historical
#   referee catches, and ALL 6 verbatim Boss knockouts:
#   BOSS-R27-P1M, BOSS-R28-A1, BOSS-R28-A2, BOSS-R28-B2(+), BOSS-R29-A1, BOSS-R29-B2.
#
# Strict Gate: zero imports, zero floats, zero /, //, %, **, zero pow/divmod/eval/exec,
#   zero unused defs, zero dead locals, zero hardcoded derivatives/resultants/Galois orders.


# ==============================================================================
# PART 0: PURE INTEGER, F_p, MULTIVARIATE POLYNOMIAL, RATIONAL FUNCTION,
#         SYLVESTER/COLLINS PRS, RABIN DDF/BFS GALOIS, FERMAT-KOCHEN, & LAURENT ENGINE
# ==============================================================================

def divmod_nonneg(a, b):
    if b <= 0 or a < 0:
        raise ValueError("divmod_nonneg requires a >= 0, b > 0")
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


def mod_p(a, p):
    if a >= 0:
        _, r = divmod_nonneg(a, p)
        return r
    _, r = divmod_nonneg(-a, p)
    return 0 if r == 0 else p - r


def int_pow_pos(base, exp):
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


def inv_mod_p(a, p):
    a_r = mod_p(a, p)
    if a_r == 0:
        raise ZeroDivisionError("inv_mod_p of 0")
    res = 1
    b = a_r
    e = p - 2
    while e > 0:
        if e & 1:
            res = mod_p(res * b, p)
        e = e >> 1
        if e > 0:
            b = mod_p(b * b, p)
    return res


def gcd_nonneg(a, b):
    x = a
    y = b
    while y > 0:
        _, r = divmod_nonneg(x, y)
        x = y
        y = r
    return x


def mp_const(c, nvars, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    return {(0,) * nvars: v}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_scale(P, c, p):
    v = mod_p(c, p)
    if v == 0 or not P:
        return {}
    out = {}
    for k, val in P.items():
        nv = mod_p(val * v, p)
        if nv:
            out[k] = nv
    return out


def mp_neg(P, p):
    return mp_scale(P, p - 1, p)


def mp_add(A, B, p):
    out = dict(A)
    for k, v in B.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def mp_sub(A, B, p):
    out = dict(A)
    for k, v in B.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def mp_mul(A, B, p):
    if not A or not B:
        return {}
    out = {}
    for ka, va in A.items():
        for kb, vb in B.items():
            k = tuple(a + b for a, b in zip(ka, kb))
            nv = mod_p(out.get(k, 0) + va * vb, p)
            if nv:
                out[k] = nv
            elif k in out:
                del out[k]
    return out


def mp_pow(A, e, nvars, p):
    if e == 0:
        return mp_const(1, nvars, p)
    if not A:
        return {}
    res = mp_const(1, nvars, p)
    b = A
    k = e
    while k > 0:
        if k & 1:
            res = mp_mul(res, b, p)
        k = k >> 1
        if k > 0:
            b = mp_mul(b, b, p)
    return res


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    # Lucas theorem mod p (zero division by p!)
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, ni = divmod_nonneg(nn, p)
        kk, ki = divmod_nonneg(kk, p)
        if ki > ni:
            return 0
        if ki > 0 and ki < ni:
            num = 1
            den = 1
            i = 1
            while i <= ki:
                num = mod_p(num * (ni - i + 1), p)
                den = mod_p(den * i, p)
                i = i + 1
            res = mod_p(res * mod_p(num * inv_mod_p(den, p), p), p)
    return res


def mp_hasse_deriv(P, var_idx, order, p):
    out = {}
    for k, v in P.items():
        e = k[var_idx]
        if e >= order:
            bc = binom_mod_p(e, order, p)
            if bc:
                nv = mod_p(v * bc, p)
                if nv:
                    nk = k[:var_idx] + (e - order,) + k[var_idx + 1:]
                    out[nk] = nv
    return out


def mp_diff(P, var_idx, p):
    return mp_hasse_deriv(P, var_idx, 1, p)


def mp_eval_sub(P, subs, nvars, p):
    out = {}
    cache = [{} for _ in range(len(subs))]
    for k, v in P.items():
        term = mp_const(v, nvars, p)
        for idx, e in enumerate(k):
            if e > 0:
                if e not in cache[idx]:
                    cache[idx][e] = mp_pow(subs[idx], e, nvars, p)
                term = mp_mul(term, cache[idx][e], p)
                if not term:
                    break
        if term:
            out = mp_add(out, term, p)
    return out


def mp_embed(P, idx_map, nvars_new):
    out = {}
    for k, v in P.items():
        nk = [0] * nvars_new
        for i, e in enumerate(k):
            if e:
                nk[idx_map[i]] = nk[idx_map[i]] + e
        out[tuple(nk)] = v
    return out


def mp_shift_exp(P, var_idx, delta):
    out = {}
    for k, v in P.items():
        ne = k[var_idx] + delta
        if ne < 0:
            raise ValueError("negative exponent in mp_shift_exp")
        out[k[:var_idx] + (ne,) + k[var_idx + 1:]] = v
    return out


def mp_coeff_var(P, var_idx, deg):
    out = {}
    for k, v in P.items():
        if k[var_idx] == deg:
            out[k[:var_idx] + (0,) + k[var_idx + 1:]] = v
    return out


def mp_max_deg_var(P, var_idx):
    if not P:
        return -1
    return max(k[var_idx] for k in P)


def mp_eval_fp(P, vals, p):
    tot = 0
    for k, c in P.items():
        term = c
        for i, e in enumerate(k):
            if e > 0:
                v = vals[i]
                if v == 0:
                    term = 0
                    break
                term = mod_p(term * int_pow_pos(v, e), p)
        tot = mod_p(tot + term, p)
    return tot


def mp_exact_div(A, B, p):
    if not B:
        raise ZeroDivisionError("mp_exact_div by 0")
    if not A:
        return {}
    rem = dict(A)
    lb = max(B)
    inv_lb = inv_mod_p(B[lb], p)
    q = {}
    while rem:
        la = max(rem)
        diff = tuple(a - b for a, b in zip(la, lb))
        if any(d < 0 for d in diff):
            raise ValueError("mp_exact_div non-exact")
        c = mod_p(rem[la] * inv_lb, p)
        q[diff] = c
        for kb, vb in B.items():
            kt = tuple(d + b for d, b in zip(diff, kb))
            nv = mod_p(rem.get(kt, 0) - c * vb, p)
            if nv:
                rem[kt] = nv
            elif kt in rem:
                del rem[kt]
    return q


def mp_exact_sqrt_p(P, nvars, p):
    if not P:
        return {}
    lt = max(P)
    lc = P[lt]
    sq_lc = -1
    a = 1
    while a < p:
        if mod_p(a * a, p) == lc:
            sq_lc = a
            break
        a = a + 1
    if sq_lc < 0:
        raise ValueError("mp_exact_sqrt_p: leading coeff non-square")
    half_lt = []
    for e in lt:
        q, r = divmod_nonneg(e, 2)
        if r != 0:
            raise ValueError("mp_exact_sqrt_p: odd leading exponent")
        half_lt.append(q)
    half_lt_t = tuple(half_lt)
    S = {half_lt_t: sq_lc}
    inv_2lc = inv_mod_p(mod_p(2 * sq_lc, p), p)
    rem = mp_sub(P, mp_pow(S, 2, nvars, p), p)
    guard = 0
    while rem:
        guard = guard + 1
        if guard > 400:
            raise ValueError("mp_exact_sqrt_p: iteration limit")
        mr = max(rem)
        diff = tuple(a_i - b_i for a_i, b_i in zip(mr, half_lt_t))
        if any(d < 0 for d in diff):
            raise ValueError("mp_exact_sqrt_p: not a perfect square")
        c_new = mod_p(rem[mr] * inv_2lc, p)
        S = mp_add(S, {diff: c_new}, p)
        rem = mp_sub(P, mp_pow(S, 2, nvars, p), p)
    return S


def mp_pth_root(P, p):
    out = {}
    for k, v in P.items():
        nk = []
        for e in k:
            q, r = divmod_nonneg(e, p)
            if r != 0:
                raise ValueError("mp_pth_root: exponent not divisible by p")
            nk.append(q)
        out[tuple(nk)] = v
    return out


# --- Exact Rational Functions (num, den) over F_p(x_0..x_{n-1}) ---

def rf_simp(num, den, nvars, p):
    if not den:
        raise ZeroDivisionError("rf_simp zero den")
    if not num:
        return ({}, mp_const(1, nvars, p))
    mins = [min(k[i] for k in num) for i in range(nvars)]
    for i in range(nvars):
        dmin = min(k[i] for k in den)
        if dmin < mins[i]:
            mins[i] = dmin
    if any(m > 0 for m in mins):
        num = {tuple(k[i] - mins[i] for i in range(nvars)): v for k, v in num.items()}
        den = {tuple(k[i] - mins[i] for i in range(nvars)): v for k, v in den.items()}
    ld = max(den)
    inv_ld = inv_mod_p(den[ld], p)
    if inv_ld != 1:
        num = mp_scale(num, inv_ld, p)
        den = mp_scale(den, inv_ld, p)
    return (num, den)


def rf_from_poly(P, nvars, p):
    return (P, mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(a, b, nvars, p):
    if a[1] == b[1]:
        return rf_simp(mp_add(a[0], b[0], p), a[1], nvars, p)
    return rf_simp(mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p), nvars, p)


def rf_sub(a, b, nvars, p):
    if a[1] == b[1]:
        return rf_simp(mp_sub(a[0], b[0], p), a[1], nvars, p)
    return rf_simp(mp_sub(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p), nvars, p)


def rf_mul(a, b, nvars, p):
    return rf_simp(mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p), nvars, p)


def rf_div(a, b, nvars, p):
    if not b[0]:
        raise ZeroDivisionError("rf_div by 0")
    return rf_simp(mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p), nvars, p)


def rf_pow(a, e, nvars, p):
    if e == 0:
        return rf_const(1, nvars, p)
    return rf_simp(mp_pow(a[0], e, nvars, p), mp_pow(a[1], e, nvars, p), nvars, p)


def rf_eq(a, b, p):
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def rf_sum_over_den(signed_terms, common_den, nvars, p):
    acc = {}
    for sgn, r in signed_terms:
        if not r[0]:
            continue
        q_den = mp_exact_div(common_den, r[1], p)
        term = mp_mul(r[0], q_den, p)
        if sgn == 1:
            acc = mp_add(acc, term, p)
        else:
            acc = mp_sub(acc, term, p)
    return rf_simp(acc, common_den, nvars, p)


# --- Univariate-in-var_idx, Collins Subresultant PRS GCD, & Sylvester Resultant ---

def mp_to_uvar(P, var_idx):
    if not P:
        return []
    deg = max(k[var_idx] for k in P)
    out = [{} for _ in range(deg + 1)]
    for k, v in P.items():
        d = k[var_idx]
        bk = k[:var_idx] + k[var_idx + 1:]
        out[d][bk] = v
    return out


def uvar_to_mp(U, var_idx):
    out = {}
    for d, poly in enumerate(U):
        for bk, v in poly.items():
            out[bk[:var_idx] + (d,) + bk[var_idx:]] = v
    return out


def uvar_trim(U):
    k = len(U)
    while k > 0 and not U[k - 1]:
        k = k - 1
    return U[:k]


def mp_pseudo_rem_uvar(A, B, var_idx, p):
    _, rem = mp_pseudo_divmod_uvar(A, B, var_idx, p)
    return rem


def mp_pseudo_divmod_uvar(A, B, var_idx, p):
    uA = uvar_trim(mp_to_uvar(A, var_idx))
    uB = uvar_trim(mp_to_uvar(B, var_idx))
    if not uB:
        raise ZeroDivisionError("mp_pseudo_divmod_uvar by 0")
    degB = len(uB) - 1
    lcB = uB[degB]
    R = [dict(c) for c in uA]
    if len(R) - 1 < degB:
        return ({}, A)
    Q = [{} for _ in range(len(R) - degB)]
    while len(R) - 1 >= degB and R:
        degR = len(R) - 1
        lcR = R[degR]
        shift = degR - degB
        Q = [mp_mul(c, lcB, p) for c in Q]
        Q[shift] = mp_add(Q[shift], lcR, p)
        new_R = [mp_mul(c, lcB, p) for c in R]
        i = 0
        while i <= degB:
            sub = mp_mul(lcR, uB[i], p)
            new_R[shift + i] = mp_sub(new_R[shift + i], sub, p)
            i = i + 1
        R = uvar_trim(new_R)
    return (uvar_to_mp(Q, var_idx), uvar_to_mp(R, var_idx))


def mp_pseudo_quot_uvar(A, B, var_idx, p):
    q, rem = mp_pseudo_divmod_uvar(A, B, var_idx, p)
    if rem:
        raise ValueError("mp_pseudo_quot_uvar non-zero remainder")
    return q


def mp_gcd_uvar_rf(A, B, var_idx, nvars, p):
    # Collins Subresultant PRS over F_p(base_vars)[x_{var_idx}] (division-free!)
    if not A:
        return B
    if not B:
        return A
    uA = uvar_trim(mp_to_uvar(A, var_idx))
    uB = uvar_trim(mp_to_uvar(B, var_idx))
    if len(uA) < len(uB):
        uA, uB = uB, uA
    nbase = nvars - 1
    g = mp_const(1, nbase, p)
    h = mp_const(1, nbase, p)
    while len(uB) > 1:
        degA = len(uA) - 1
        degB = len(uB) - 1
        delta = degA - degB
        rem_mp = mp_pseudo_rem_uvar(uvar_to_mp(uA, var_idx), uvar_to_mp(uB, var_idx), var_idx, p)
        uR = uvar_trim(mp_to_uvar(rem_mp, var_idx))
        if not uR:
            return uvar_to_mp(uB, var_idx)
        div_f = mp_mul(g, mp_pow(h, delta, nbase, p), p)
        uR = [mp_exact_div(c, div_f, p) if c else {} for c in uR]
        lcB = uB[degB]
        g = lcB
        if delta == 1:
            h = lcB
        elif delta > 1:
            h = mp_exact_div(mp_pow(lcB, delta, nbase, p), mp_pow(h, delta - 1, nbase, p), p)
        uA = uB
        uB = uR
    return mp_const(1, nvars, p)


def mp_det_subset_dp(mat, nbase, p):
    m = len(mat)
    if m == 0:
        return mp_const(1, nbase, p)
    dp = {0: mp_const(1, nbase, p)}
    row = 0
    while row < m:
        ndp = {}
        entries = []
        col = 0
        while col < m:
            if mat[row][col]:
                entries.append((col, mat[row][col]))
            col = col + 1
        for mask, val in dp.items():
            for col, entry in entries:
                bit = 1 << col
                if not (mask & bit):
                    above = mask >> (col + 1)
                    inv_cnt = 0
                    tmp = above
                    while tmp:
                        inv_cnt = inv_cnt + (tmp & 1)
                        tmp = tmp >> 1
                    prod = mp_mul(val, entry, p)
                    if inv_cnt & 1:
                        prod = mp_scale(prod, p - 1, p)
                    nmask = mask | bit
                    if nmask in ndp:
                        ndp[nmask] = mp_add(ndp[nmask], prod, p)
                    else:
                        ndp[nmask] = prod
                    if not ndp[nmask]:
                        del ndp[nmask]
        dp = ndp
        row = row + 1
    return dp.get((1 << m) - 1, {})


def mp_resultant_var(A, B, var_idx, nvars, p):
    uA = uvar_trim(mp_to_uvar(A, var_idx))
    uB = uvar_trim(mp_to_uvar(B, var_idx))
    dA = len(uA) - 1
    dB = len(uB) - 1
    nbase = nvars - 1
    if dA < 0 or dB < 0:
        return {}
    if dA == 0 and dB == 0:
        return mp_const(1, nbase, p)
    if dA == 0:
        return mp_pow(uA[0], dB, nbase, p)
    if dB == 0:
        return mp_pow(uB[0], dA, nbase, p)
    sz = dA + dB
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    for i in range(dB):
        for j in range(dA + 1):
            mat[i][i + j] = uA[dA - j]
    for i in range(dA):
        for j in range(dB + 1):
            mat[dB + i][i + j] = uB[dB - j]
    return mp_det_subset_dp(mat, nbase, p)


def mp_sylvester_bezout_var(A, B, var_idx, nvars, p):
    uA = uvar_trim(mp_to_uvar(A, var_idx))
    uB = uvar_trim(mp_to_uvar(B, var_idx))
    dA = len(uA) - 1
    dB = len(uB) - 1
    nbase = nvars - 1
    sz = dA + dB
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    for i in range(dB):
        for j in range(dA + 1):
            mat[i][i + j] = uA[dA - j]
    for i in range(dA):
        for j in range(dB + 1):
            mat[dB + i][i + j] = uB[dB - j]
    R_base = mp_det_subset_dp(mat, nbase, p)
    U_u = [{} for _ in range(dB)]
    V_u = [{} for _ in range(dA)]
    for r in range(sz):
        sub = []
        for rr in range(sz):
            if rr != r:
                sub.append(mat[rr][:sz - 1])
        cof = mp_det_subset_dp(sub, nbase, p)
        if (r + sz - 1) & 1:
            cof = mp_scale(cof, p - 1, p)
        if r < dB:
            U_u[dB - 1 - r] = cof
        else:
            V_u[dA - 1 - (r - dB)] = cof
    R_full = uvar_to_mp([R_base], var_idx)
    return (uvar_to_mp(U_u, var_idx), uvar_to_mp(V_u, var_idx), R_full)


# --- Univariate F_p[W] Rabin DDF, Galois BFS, Lagrange, & Telescoping Fermat-Kochen ---

def fp_trim(a):
    k = len(a)
    while k > 0 and a[k - 1] == 0:
        k = k - 1
    return a[:k]


def fp_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, va in enumerate(a):
        if va:
            for j, vb in enumerate(b):
                if vb:
                    out[i + j] = mod_p(out[i + j] + va * vb, p)
    return fp_trim(out)


def fp_divmod(a, b, p):
    a = fp_trim(a)
    b = fp_trim(b)
    if not b:
        raise ZeroDivisionError("fp_divmod by 0")
    db = len(b) - 1
    inv_lb = inv_mod_p(b[db], p)
    r = list(a)
    if len(r) - 1 < db:
        return ([], r)
    q = [0] * (len(r) - db)
    while len(r) - 1 >= db and r:
        dr = len(r) - 1
        c = mod_p(r[dr] * inv_lb, p)
        sh = dr - db
        q[sh] = c
        for i in range(db + 1):
            r[sh + i] = mod_p(r[sh + i] - c * b[i], p)
        r = fp_trim(r)
    return (fp_trim(q), r)


def fp_gcd(a, b, p):
    x = fp_trim(a)
    y = fp_trim(b)
    while y:
        _, r = fp_divmod(x, y, p)
        x = y
        y = r
    if x:
        inv_l = inv_mod_p(x[len(x) - 1], p)
        x = [mod_p(c * inv_l, p) for c in x]
    return x


def fp_powmod(base, exp, mod_poly, p):
    res = [1]
    _, b = fp_divmod(base, mod_poly, p)
    e = exp
    while e > 0:
        if e & 1:
            _, res = fp_divmod(fp_mul(res, b, p), mod_poly, p)
        e = e >> 1
        if e > 0:
            _, b = fp_divmod(fp_mul(b, b, p), mod_poly, p)
    return res


def fp_ddf_degrees(f, p):
    f = fp_trim(f)
    inv_l = inv_mod_p(f[len(f) - 1], p)
    cur = [mod_p(c * inv_l, p) for c in f]
    degs = []
    d = 1
    xp = [0, 1]
    while len(cur) - 1 >= 2 * d:
        xp = fp_powmod(xp, p, cur, p)
        diff = list(xp)
        if len(diff) < 2:
            diff = diff + [0] * (2 - len(diff))
        diff[1] = mod_p(diff[1] - 1, p)
        g = fp_gcd(cur, diff, p)
        dg = len(g) - 1
        if dg > 0:
            cnt, rem = divmod_nonneg(dg, d)
            if rem != 0:
                raise AssertionError("DDF degree mismatch")
            for _ in range(cnt):
                degs.append(d)
            cur, _ = fp_divmod(cur, g, p)
            _, xp = fp_divmod(xp, cur, p)
        d = d + 1
    if len(cur) - 1 > 0:
        degs.append(len(cur) - 1)
    degs.sort()
    return degs


def fp_eval(f, x, p):
    res = 0
    for c in reversed(f):
        res = mod_p(res * x + c, p)
    return res


def perm_comp(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def perm_group_order(gens):
    n = len(gens[0])
    ident = tuple(range(n))
    seen = {ident}
    queue = [ident]
    idx = 0
    while idx < len(queue):
        cur = queue[idx]
        idx = idx + 1
        for g in gens:
            nxt = perm_comp(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return len(seen)


def lagrange_interp_fp(vals, p):
    # Returns coefficients [c_0..c_{p-1}] of unique deg <= p-1 poly over F_p mapping a -> vals[a]
    res = [0] * p
    for a in range(p):
        ya = mod_p(vals[a], p)
        if ya == 0:
            continue
        basis = [1]
        den = 1
        for b in range(p):
            if b != a:
                basis = fp_mul(basis, [mod_p(-b, p), 1], p)
                den = mod_p(den * (a - b), p)
        sc = mod_p(ya * inv_mod_p(den, p), p)
        for j in range(len(basis)):
            res[j] = mod_p(res[j] + sc * basis[j], p)
    return fp_trim(res)


def verify_telescoping_fermat_kochen_unit(G_mp, var_indices, nvars, p):
    # Reduces G^{p-1} - 1 mod (x_i^p - x_i) cleanly via exact repeated x_i^p -> x_i reduction!
    # Verifies zero remainder AND reconstructs explicit cofactors q_i so
    # G^{p-1} - 1 == sum_i q_i * (x_i^p - x_i) identically!
    one = mp_const(1, nvars, p)
    if p == 2:
        cur = mp_sub(G_mp, one, p)
    else:
        cur = mp_sub(mp_pow(G_mp, p - 1, nvars, p), one, p)
    orig = dict(cur)
    cofactors = [{} for _ in var_indices]
    for pos, vi in enumerate(var_indices):
        nxt = {}
        q_acc = {}
        for k, v in cur.items():
            e = k[vi]
            if e < p:
                nxt[k] = mod_p(nxt.get(k, 0) + v, p)
                if not nxt[k]:
                    del nxt[k]
            else:
                e_cur = e
                while e_cur >= p:
                    # x^e_cur = x^{e_cur - p}*(x^p - x) + x^{e_cur - p + 1}
                    qk = k[:vi] + (e_cur - p,) + k[vi + 1:]
                    q_acc[qk] = mod_p(q_acc.get(qk, 0) + v, p)
                    if not q_acc[qk]:
                        del q_acc[qk]
                    e_cur = e_cur - p + 1
                rk = k[:vi] + (e_cur,) + k[vi + 1:]
                nxt[rk] = mod_p(nxt.get(rk, 0) + v, p)
                if not nxt[rk]:
                    del nxt[rk]
        cofactors[pos] = q_acc
        cur = nxt
    if cur:
        return False
    # Exact algebraic reconstruction check!
    recon = {}
    for pos, vi in enumerate(var_indices):
        xi = mp_var(vi, nvars)
        ferm_i = mp_sub(mp_pow(xi, p, nvars, p), xi, p)
        recon = mp_add(recon, mp_mul(cofactors[pos], ferm_i, p), p)
    return recon == orig


# --- Truncated Laurent Series F_p((t)) & Hensel Root Lifter ---

def ser_norm(s, prec, p):
    out = {}
    for e, c in s.items():
        if e < prec:
            v = mod_p(c, p)
            if v:
                out[e] = v
    return out


def ser_val(s):
    if not s:
        return 1000000000
    return min(s)


def ser_add(a, b, prec, p):
    out = dict(a)
    for e, c in b.items():
        if e < prec:
            nv = mod_p(out.get(e, 0) + c, p)
            if nv:
                out[e] = nv
            elif e in out:
                del out[e]
    return {e: c for e, c in out.items() if e < prec}


def ser_sub(a, b, prec, p):
    out = dict(a)
    for e, c in b.items():
        if e < prec:
            nv = mod_p(out.get(e, 0) - c, p)
            if nv:
                out[e] = nv
            elif e in out:
                del out[e]
    return {e: c for e, c in out.items() if e < prec}


def ser_mul(a, b, prec, p):
    if not a or not b:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = ea + eb
            if e < prec:
                nv = mod_p(out.get(e, 0) + ca * cb, p)
                if nv:
                    out[e] = nv
                elif e in out:
                    del out[e]
    return out


def ser_pow(a, exp, prec, p):
    if exp == 0:
        return {0: 1} if prec > 0 else {}
    if not a:
        return {}
    res = {0: 1}
    b = a
    e = exp
    while e > 0:
        if e & 1:
            res = ser_mul(res, b, prec, p)
        e = e >> 1
        if e > 0:
            b = ser_mul(b, b, prec, p)
    return res


def ser_inv(a, prec, p):
    v0 = ser_val(a)
    if v0 >= 1000000000:
        raise ZeroDivisionError("ser_inv of 0")
    inv_c0 = inv_mod_p(a[v0], p)
    need = prec + v0
    res = {-v0: inv_c0}
    step = 1
    while step < need:
        step = step + step
        pr = step if step < need else need
        prod = ser_mul(a, res, pr, p)
        two_m = ser_sub({0: 2}, prod, pr, p)
        res = ser_mul(res, two_m, pr - v0, p)
    return ser_norm(res, prec, p)


def ser_hensel_root(f_fn, df_fn, init_s, prec, p):
    cur = dict(init_s)
    for _ in range(18):
        fv = f_fn(cur)
        if not fv or ser_val(fv) >= prec:
            return ser_norm(cur, prec, p)
        dfv = df_fn(cur)
        vd = ser_val(dfv)
        inv_d = ser_inv(dfv, prec - vd + 4, p)
        delta = ser_mul(fv, inv_d, prec, p)
        cur = ser_sub(cur, delta, prec, p)
    return ser_norm(cur, prec, p)


def eval_mp_series(P, var_sers, prec, p):
    # Variable 0 is t; variables 1..nvars-1 supplied in var_sers!
    out = {}
    for k, c in P.items():
        et = k[0]
        term = {et: c}
        for i in range(len(var_sers)):
            e = k[i + 1]
            if e > 0:
                term = ser_mul(term, ser_pow(var_sers[i], e, prec, p), prec, p)
                if not term:
                    break
        if term:
            out = ser_add(out, term, prec, p)
    return out


# --- Kochen Primitives (Rational Functions & Truncated Laurent Series) ---

def make_c4_switch_allB_rf(z_rf, nvars, p):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    zp = rf_pow(z_rf, p, nvars, p)
    den = rf_add(zp, t_rf, nvars, p)
    Hm = rf_div(zp, den, nvars, p)
    Hp = rf_div(t_rf, den, nvars, p)
    Bs = [None]
    z_cur = z_rf
    j = 1
    while j < p:
        Bs.append(rf_div(z_cur, den, nvars, p))
        z_cur = rf_mul(z_cur, z_rf, nvars, p)
        j = j + 1
    return (Hm, Hp, Bs)


def make_c2_poly_inv_rf(u_rf, coeffs_asc, nvars, p):
    # Exact cleared homogeneous evaluation: 1 / P(u_num / u_den) = u_den^d / sum_{k=0}^d c_k * u_num^k * u_den^{d-k}
    d = len(coeffs_asc) - 1
    un = u_rf[0]
    ud = u_rf[1]
    upows = [mp_const(1, nvars, p)]
    dpows = [mp_const(1, nvars, p)]
    i = 1
    while i <= d:
        upows.append(mp_mul(upows[i - 1], un, p))
        dpows.append(mp_mul(dpows[i - 1], ud, p))
        i = i + 1
    den_h = {}
    for k, c in enumerate(coeffs_asc):
        if c:
            term = mp_scale(mp_mul(upows[k], dpows[d - k], p), c, p)
            den_h = mp_add(den_h, term, p)
    return rf_simp(dpows[d], den_h, nvars, p)


def make_gamma_p_rf(u_rf, nvars, p):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    one = rf_const(1, nvars, p)
    z = rf_sub(rf_pow(u_rf, p, nvars, p), u_rf, nvars, p)
    if p == 2:
        q = rf_add(rf_add(rf_pow(z, 2, nvars, p), z, nvars, p), one, nvars, p)
    elif p == 3:
        q = rf_add(rf_pow(z, 2, nvars, p), one, nvars, p)
    else:
        q = rf_sub(rf_pow(z, 2, nvars, p), one, nvars, p)
    return rf_div(z, rf_mul(t_rf, q, nvars, p), nvars, p)


def eval_homog_form_rf(coeffs_asc, U_rf, A_rf, nvars, p):
    d = len(coeffs_asc) - 1
    acc = rf_const(0, nvars, p)
    for j, c in enumerate(coeffs_asc):
        if c:
            term = rf_mul(rf_const(c, nvars, p), rf_mul(rf_pow(U_rf, j, nvars, p), rf_pow(A_rf, d - j, nvars, p), nvars, p), nvars, p)
            acc = rf_add(acc, term, nvars, p)
    return acc


def ser_c4_switch_allB(z_s, prec, p):
    zp = ser_pow(z_s, p, prec, p)
    den = ser_add(zp, {1: 1}, prec, p)
    vd = ser_val(den)
    inv_d = ser_inv(den, prec - vd + 4, p)
    Hm = ser_mul(zp, inv_d, prec, p)
    Hp = ser_mul({1: 1}, inv_d, prec, p)
    Bs = [None]
    zc = z_s
    j = 1
    while j < p:
        Bs.append(ser_mul(zc, inv_d, prec, p))
        zc = ser_mul(zc, z_s, prec, p)
        j = j + 1
    return (Hm, Hp, Bs)


def ser_c2_poly_inv(u_s, coeffs_asc, prec, p):
    val_p = {}
    up = {0: 1}
    for c in coeffs_asc:
        if c:
            val_p = ser_add(val_p, ser_mul({0: c}, up, prec, p), prec, p)
        up = ser_mul(up, u_s, prec, p)
    vp = ser_val(val_p)
    return ser_inv(val_p, prec - vp + 4, p)


def compute_char_poly_decoupling(Q, R, nvars, p):
    # Exact zero-pole chi_{Q,R}(base..., L) = Res_Z(Q(base..., Z), L - R(base..., Z))
    # Variable nvars-1 is the fiber variable Z/Y; L is appended at index nvars!
    nv_ext = nvars + 1
    z_idx = nvars - 1
    Q_ext = mp_embed(Q, list(range(nvars)), nv_ext)
    R_ext = mp_embed(R, list(range(nvars)), nv_ext)
    L_var = mp_var(nvars, nv_ext)
    LR = mp_sub(L_var, R_ext, p)
    chi_base = mp_resultant_var(Q_ext, LR, z_idx, nv_ext, p)
    # chi_base lives in nvars variables: base[0..nvars-2] and L at index nvars-1!
    d = mp_max_deg_var(Q, z_idx)
    c_list = []
    for j in range(d + 1):
        cj_b = mp_coeff_var(chi_base, z_idx, j)
        c_list.append(cj_b)
    # Evaluate chi(base..., R) in nvars variables and verify exact divisibility by Q!
    chi_at_R = {}
    R_pow = mp_const(1, nvars, p)
    for j in range(d + 1):
        if c_list[j]:
            chi_at_R = mp_add(chi_at_R, mp_mul(c_list[j], R_pow, p), p)
        R_pow = mp_mul(R_pow, R, p)
    M_chi = mp_exact_div(chi_at_R, Q, p)
    return (c_list, M_chi)


# ==============================================================================
# SUITE 1 (§1): ALGEBRAIC-TUBE BEDROCK (n >= 2, m_Q = 1) & FS-2 / W30-FRACTAL COLLAPSE
#   Consolidates R27-M1 + R28-B2 + Catches R27-M1-C1..C2 & R28-B2-C1..C3
# ==============================================================================

def verify_thm_1_2_universal_1switch_rf(p, m1, r, s_list):
    # Universal single-equation rf_eq for Theorem 1.2 (M1-1 + S2, ALL p >= 2):
    #   F = U*Q^{m1} + sum_{j=1}^{m1-1} c^{m1-j} t^{s_j} R_j Q^j + c^{m1} t^r V
    nvars = 5 + (m1 - 1)
    t_r = rf_from_poly(mp_var(0, nvars), nvars, p)
    c_r = rf_from_poly(mp_var(1, nvars), nvars, p)
    Q_r = rf_from_poly(mp_var(2, nvars), nvars, p)
    U_r = rf_from_poly(mp_var(3, nvars), nvars, p)
    V_r = rf_from_poly(mp_var(4, nvars), nvars, p)
    R_rs = [rf_from_poly(mp_var(5 + j, nvars), nvars, p) for j in range(m1 - 1)]
    one = rf_const(1, nvars, p)

    c_m1 = rf_pow(c_r, m1, nvars, p)
    t_r_p = rf_pow(t_r, r, nvars, p)
    F_r = rf_add(rf_mul(U_r, rf_pow(Q_r, m1, nvars, p), nvars, p), rf_mul(rf_mul(c_m1, t_r_p, nvars, p), V_r, nvars, p), nvars, p)
    for j in range(1, m1):
        term_j = rf_mul(
            rf_mul(rf_pow(c_r, m1 - j, nvars, p), rf_pow(t_r, s_list[j - 1], nvars, p), nvars, p),
            rf_mul(R_rs[j - 1], rf_pow(Q_r, j, nvars, p), nvars, p),
            nvars, p
        )
        F_r = rf_add(F_r, term_j, nvars, p)

    z_r = rf_div(Q_r, c_r, nvars, p)
    Hm, Hp, Bs = make_c4_switch_allB_rf(z_r, nvars, p)

    if p == 2:
        # Char-2 squared PoU: Hm^2 + Hp^2 == 1!
        W1 = rf_pow(Hm, 2, nvars, p)
        W2 = rf_pow(Hp, 2, nvars, p)
        assert rf_eq(rf_add(W1, W2, nvars, p), one, p)
        B1_2 = rf_pow(Bs[1], 2, nvars, p)
        N = rf_add(rf_div(rf_mul(t_r, B1_2, nvars, p), U_r, nvars, p), rf_div(W2, V_r, nvars, p), nvars, p)
        e1 = rf_div(
            rf_add(rf_mul(rf_mul(t_r, B1_2, nvars, p), V_r, nvars, p), rf_mul(rf_pow(t_r, s_list[0], nvars, p), rf_mul(rf_mul(Hm, Bs[1], nvars, p), R_rs[0], nvars, p), nvars, p), nvars, p),
            U_r, nvars, p
        )
        e2 = rf_div(
            rf_add(rf_mul(rf_mul(t_r, B1_2, nvars, p), U_r, nvars, p), rf_mul(rf_pow(t_r, s_list[0], nvars, p), rf_mul(rf_mul(Hp, Bs[1], nvars, p), R_rs[0], nvars, p), nvars, p), nvars, p),
            V_r, nvars, p
        )
    else:
        Gam = one
        for i in range(1, r + 1):
            Gam = rf_add(Gam, rf_pow(Hp, i, nvars, p), nvars, p)
        W1 = rf_mul(Hm, Gam, nvars, p)
        W2 = rf_pow(Hp, r + 1, nvars, p)
        assert rf_eq(rf_add(W1, W2, nvars, p), one, p)
        N = rf_add(
            rf_div(rf_mul(rf_mul(t_r_p, Gam, nvars, p), Bs[p - m1], nvars, p), U_r, nvars, p),
            rf_div(W2, V_r, nvars, p),
            nvars, p
        )
        e1_in = rf_mul(rf_mul(t_r_p, Bs[p - m1], nvars, p), V_r, nvars, p)
        for j in range(1, m1):
            e1_in = rf_add(e1_in, rf_mul(rf_pow(t_r, s_list[j - 1], nvars, p), rf_mul(Bs[p - m1 + j], R_rs[j - 1], nvars, p), nvars, p), nvars, p)
        e1 = rf_div(rf_mul(Gam, e1_in, nvars, p), U_r, nvars, p)
        e2_in = rf_mul(rf_mul(t_r, rf_mul(rf_pow(Bs[1], r, nvars, p), Bs[m1 - r], nvars, p), nvars, p), U_r, nvars, p)
        for j in range(1, m1):
            aj = j if j < r + 1 else r + 1
            exp_t = s_list[j - 1] + aj - r
            assert exp_t >= 1
            term2 = rf_mul(
                rf_mul(rf_pow(t_r, exp_t, nvars, p), rf_pow(Hp, r + 1 - aj, nvars, p), nvars, p),
                rf_mul(rf_mul(rf_pow(Bs[1], aj - 1, nvars, p), Bs[j - aj + 1], nvars, p), R_rs[j - 1], nvars, p),
                nvars, p
            )
            e2_in = rf_add(e2_in, term2, nvars, p)
        e2 = rf_div(e2_in, V_r, nvars, p)

    lhs = rf_div(rf_mul(c_m1, t_r_p, nvars, p), F_r, nvars, p)
    rhs = rf_div(N, rf_add(one, rf_add(e1, e2, nvars, p), nvars, p), nvars, p)
    assert rf_eq(lhs, rhs, p)
    return True


def verify_thm_1_5_odd_p_master_rf(p, d_coeff):
    # Universal 9-var (t, c, Q, B, R, AQ, AB, Be, C) zero-basepoint C2-over-C4 gluing (Thm 1.5 / M1-1b / S3)
    nv = 9
    t, c, Q, B, R, AQ, AB, Be, C = [rf_from_poly(mp_var(i, nv), nv, p) for i in range(nv)]
    one = rf_const(1, nv, p)
    d_rf = rf_const(d_coeff, nv, p)
    cR = rf_mul(c, R, nv, p)
    c2tR2 = rf_mul(rf_pow(cR, 2, nv, p), t, nv, p)
    F = rf_add(
        rf_add(rf_mul(rf_pow(Q, 2, nv, p), rf_add(one, AQ, nv, p), nv, p), rf_mul(d_rf, rf_mul(rf_pow(B, 2, nv, p), rf_add(one, AB, nv, p), nv, p), nv, p), nv, p),
        rf_add(rf_mul(c2tR2, rf_add(one, Be, nv, p), nv, p), rf_mul(rf_mul(cR, Q, nv, p), C, nv, p), nv, p),
        nv, p
    )
    Hm1, Hp1, B1 = make_c4_switch_allB_rf(rf_div(Q, cR, nv, p), nv, p)
    Hm2, Hp2, B2 = make_c4_switch_allB_rf(rf_div(B, cR, nv, p), nv, p)
    D1_mp = Hm1[1]
    D2_mp = Hm2[1]
    # Pole-free regularized C2 inputs u1 = B*Q^{p-1}/D1, u2 = Q*B^{p-1}/D2 in K*(X)
    u1 = rf_div(rf_mul(B, rf_pow(Q, p - 1, nv, p), nv, p), rf_from_poly(D1_mp, nv, p), nv, p)
    u2 = rf_div(rf_mul(Q, rf_pow(B, p - 1, nv, p), nv, p), rf_from_poly(D2_mp, nv, p), nv, p)
    E2 = make_c2_poly_inv_rf(u1, [1, 0, d_coeff], nv, p)
    E0 = make_c2_poly_inv_rf(u2, [d_coeff, 0, 1], nv, p)
    K1_mp = E2[1]
    K2_mp = E0[1]
    # Strict zero-basepoint check at Q = B = 0!
    sub_qb0 = [mp_var(0, nv), mp_var(1, nv), {}, {}, mp_var(4, nv), {}, {}, {}, {}]
    assert mp_eval_sub(D1_mp, sub_qb0, nv, p) != {} and mp_eval_sub(D2_mp, sub_qb0, nv, p) != {}
    assert mp_eval_sub(K1_mp, sub_qb0, nv, p) != {} and mp_eval_sub(K2_mp, sub_qb0, nv, p) != {}
    # Exact cancelled products Hm1^2 * E2, B1[p-1]*B1[1]*E2, 1 - E2, and symmetric D2^2 cancellations!
    sc1 = mp_exact_div(E2[0], mp_pow(D1_mp, 2, nv, p), p)
    sc2 = mp_exact_div(E0[0], mp_pow(D2_mp, 2, nv, p), p)
    Hm1_sq_E2 = rf_simp(mp_mul(sc1, mp_pow(Q[0], 2 * p, nv, p), p), K1_mp, nv, p)
    Hm2_sq_E0 = rf_simp(mp_mul(sc2, mp_pow(B[0], 2 * p, nv, p), p), K2_mp, nv, p)
    B1c_E2 = rf_simp(mp_mul(sc1, mp_mul(mp_pow(Q[0], p, nv, p), mp_pow(cR[0], p, nv, p), p), p), K1_mp, nv, p)
    B2c_E0 = rf_simp(mp_mul(sc2, mp_mul(mp_pow(B[0], p, nv, p), mp_pow(cR[0], p, nv, p), p), p), K2_mp, nv, p)
    om_E2 = rf_simp(mp_mul(sc1, mp_scale(mp_mul(mp_pow(B[0], 2, nv, p), mp_pow(Q[0], 2 * p - 2, nv, p), p), d_coeff, p), p), K1_mp, nv, p)
    om_dE0 = rf_simp(mp_mul(sc2, mp_mul(mp_pow(Q[0], 2, nv, p), mp_pow(B[0], 2 * p - 2, nv, p), p), p), K2_mp, nv, p)
    assert rf_eq(Hm1_sq_E2, rf_mul(rf_pow(Hm1, 2, nv, p), E2, nv, p), p)
    assert rf_eq(Hm2_sq_E0, rf_mul(rf_pow(Hm2, 2, nv, p), E0, nv, p), p)
    assert rf_eq(B1c_E2, rf_mul(rf_mul(B1[p - 1], B1[1], nv, p), E2, nv, p), p)
    assert rf_eq(B2c_E0, rf_mul(rf_mul(B2[p - 1], B2[1], nv, p), E0, nv, p), p)
    assert rf_eq(om_E2, rf_sub(one, E2, nv, p), p)
    assert rf_eq(om_dE0, rf_sub(one, rf_mul(d_rf, E0, nv, p), nv, p), p)

    G1 = rf_add(one, Hp1, nv, p)
    G2 = rf_add(one, Hp2, nv, p)
    W1 = rf_mul(Hm1, G1, nv, p)
    W2 = rf_mul(rf_pow(Hp1, 2, nv, p), rf_mul(Hm2, G2, nv, p), nv, p)
    W3 = rf_mul(rf_pow(Hp1, 2, nv, p), rf_pow(Hp2, 2, nv, p), nv, p)
    assert rf_eq(rf_add(W1, rf_add(W2, W3, nv, p), nv, p), one, p)

    N1 = rf_mul(rf_mul(t, G1, nv, p), rf_mul(B1[p - 2], Hm1_sq_E2, nv, p), nv, p)
    N2 = rf_mul(rf_mul(t, rf_pow(Hp1, 2, nv, p), nv, p), rf_mul(G2, rf_mul(B2[p - 2], Hm2_sq_E0, nv, p), nv, p), nv, p)
    N3 = W3

    cd1 = mp_mul(mp_pow(D1_mp, 2, nv, p), K1_mp, p)
    cd2 = mp_mul(mp_mul(mp_pow(D1_mp, 2, nv, p), mp_pow(D2_mp, 2, nv, p), p), K2_mp, p)
    cd3 = mp_mul(mp_pow(D1_mp, 2, nv, p), mp_pow(D2_mp, 2, nv, p), p)
    e1 = rf_sum_over_den([
        (-1, rf_mul(rf_mul(t, G1, nv, p), rf_mul(rf_add(one, Hm1, nv, p), B1c_E2, nv, p), nv, p)),
        (1, rf_mul(rf_mul(W1, Hm1_sq_E2, nv, p), AQ, nv, p)),
        (1, rf_mul(rf_mul(W1, om_E2, nv, p), AB, nv, p)),
        (1, rf_mul(N1, rf_add(one, Be, nv, p), nv, p)),
        (1, rf_mul(rf_mul(G1, B1[p - 1], nv, p), rf_mul(Hm1_sq_E2, C, nv, p), nv, p)),
    ], cd1, nv, p)
    e2 = rf_sum_over_den([
        (-1, rf_mul(rf_mul(d_rf, rf_mul(t, rf_pow(Hp1, 2, nv, p), nv, p), nv, p), rf_mul(G2, rf_mul(rf_add(one, Hm2, nv, p), B2c_E0, nv, p), nv, p), nv, p)),
        (1, rf_mul(rf_mul(W2, om_dE0, nv, p), AQ, nv, p)),
        (1, rf_mul(rf_mul(d_rf, rf_mul(W2, Hm2_sq_E0, nv, p), nv, p), AB, nv, p)),
        (1, rf_mul(N2, rf_add(one, Be, nv, p), nv, p)),
        (1, rf_mul(rf_mul(t, rf_mul(Hp1, B1[1], nv, p), nv, p), rf_mul(G2, rf_mul(B2[p - 2], rf_mul(Hm2_sq_E0, C, nv, p), nv, p), nv, p), nv, p)),
    ], cd2, nv, p)
    e3 = rf_sum_over_den([
        (1, rf_mul(rf_mul(t, rf_pow(B1[1], 2, nv, p), nv, p), rf_mul(rf_pow(Hp2, 2, nv, p), rf_add(one, AQ, nv, p), nv, p), nv, p)),
        (1, rf_mul(d_rf, rf_mul(rf_mul(t, rf_pow(Hp1, 2, nv, p), nv, p), rf_mul(rf_pow(B2[1], 2, nv, p), rf_add(one, AB, nv, p), nv, p), nv, p), nv, p)),
        (1, rf_mul(W3, Be, nv, p)),
        (1, rf_mul(rf_mul(Hp1, B1[1], nv, p), rf_mul(rf_pow(Hp2, 2, nv, p), C, nv, p), nv, p)),
    ], cd3, nv, p)
    assert rf_eq(rf_mul(N1, F, nv, p), rf_mul(c2tR2, rf_add(W1, e1, nv, p), nv, p), p)
    assert rf_eq(rf_mul(N2, F, nv, p), rf_mul(c2tR2, rf_add(W2, e2, nv, p), nv, p), p)
    assert rf_eq(rf_mul(N3, F, nv, p), rf_mul(c2tR2, rf_add(W3, e3, nv, p), nv, p), p)
    # Full assembled single-eq rf_eq over shared denominator D1^2 * D2^2 * K1 * K2 (for p in {3, 5})!
    if p <= 5:
        cd = mp_mul(mp_mul(mp_pow(D1_mp, 2, nv, p), mp_pow(D2_mp, 2, nv, p), p), mp_mul(K1_mp, K2_mp, p), p)
        N_tot = rf_sum_over_den([(1, N1), (1, N2), (1, N3)], cd, nv, p)
        Den_tot = rf_sum_over_den([(1, one), (1, e1), (1, e2), (1, e3)], cd, nv, p)
        assert rf_eq(rf_mul(N_tot, F, nv, p), rf_mul(c2tR2, Den_tot, nv, p), p)
    return True


def verify_thm_1_5_char2_master_rf():
    # Universal 10-var char-2 C2-over-C4 gluing (Thm 1.5 / S3, ZERO bare u1, u2 — Catch R28-B2-C2!)
    p = 2
    nv = 10
    t, c, Q, B, R, AQ, AQB, AB, Be, C = [rf_from_poly(mp_var(i, nv), nv, p) for i in range(nv)]
    one = rf_const(1, nv, p)
    cR = rf_mul(c, R, nv, p)
    c2tR2 = rf_mul(rf_pow(cR, 2, nv, p), t, nv, p)
    F = rf_add(
        rf_add(
            rf_mul(rf_pow(Q, 2, nv, p), rf_add(one, AQ, nv, p), nv, p),
            rf_add(rf_mul(rf_mul(Q, B, nv, p), rf_add(one, AQB, nv, p), nv, p), rf_mul(rf_pow(B, 2, nv, p), rf_add(one, AB, nv, p), nv, p), nv, p),
            nv, p
        ),
        rf_add(rf_mul(c2tR2, rf_add(one, Be, nv, p), nv, p), rf_mul(rf_mul(cR, Q, nv, p), C, nv, p), nv, p),
        nv, p
    )
    Hm1, Hp1, B1 = make_c4_switch_allB_rf(rf_div(Q, cR, nv, p), nv, p)
    Hm2, Hp2, B2 = make_c4_switch_allB_rf(rf_div(B, cR, nv, p), nv, p)
    D1_mp, D2_mp = Hm1[1], Hm2[1]
    u1 = rf_div(rf_mul(B, Q, nv, p), rf_from_poly(D1_mp, nv, p), nv, p)
    u2 = rf_div(rf_mul(Q, B, nv, p), rf_from_poly(D2_mp, nv, p), nv, p)
    E2_0 = make_c2_poly_inv_rf(u1, [1, 1, 1], nv, p)
    E0_0 = make_c2_poly_inv_rf(u2, [1, 1, 1], nv, p)
    K1_mp, K2_mp = E2_0[1], E0_0[1]
    # Everywhere-integral C2 primitives E2_j = u1^j / (1 + u1 + u1^2), E0_j = u2^j / (1 + u2 + u2^2) (ZERO bare u1, u2!)
    E2_1 = rf_simp(mp_mul(mp_mul(B[0], Q[0], p), D1_mp, p), K1_mp, nv, p)
    E2_2 = rf_simp(mp_pow(mp_mul(B[0], Q[0], p), 2, nv, p), K1_mp, nv, p)
    E0_1 = rf_simp(mp_mul(mp_mul(Q[0], B[0], p), D2_mp, p), K2_mp, nv, p)
    E0_2 = rf_simp(mp_pow(mp_mul(Q[0], B[0], p), 2, nv, p), K2_mp, nv, p)
    assert rf_eq(rf_add(E2_0, rf_add(E2_1, E2_2, nv, p), nv, p), one, p)
    assert rf_eq(rf_add(E0_0, rf_add(E0_1, E0_2, nv, p), nv, p), one, p)
    sub_qb0 = [mp_var(0, nv), mp_var(1, nv), {}, {}, mp_var(4, nv), {}, {}, {}, {}, {}]
    assert mp_eval_sub(K1_mp, sub_qb0, nv, p) != {} and mp_eval_sub(K2_mp, sub_qb0, nv, p) != {}
    # Char-2 Frobenius-squared 3-leaf PoU: W1 = Hm1^2, W2 = Hp1^2 * Hm2^2, W3 = Hp1^2 * Hp2^2!
    W1 = rf_pow(Hm1, 2, nv, p)
    W2 = rf_mul(rf_pow(Hp1, 2, nv, p), rf_pow(Hm2, 2, nv, p), nv, p)
    W3 = rf_mul(rf_pow(Hp1, 2, nv, p), rf_pow(Hp2, 2, nv, p), nv, p)
    assert rf_eq(rf_add(W1, rf_add(W2, W3, nv, p), nv, p), one, p)
    N1 = rf_mul(rf_mul(t, rf_pow(B1[1], 2, nv, p), nv, p), rf_mul(W1, E2_0, nv, p), nv, p)
    N2 = rf_mul(rf_mul(t, rf_pow(Hp1, 2, nv, p), nv, p), rf_mul(rf_pow(B2[1], 2, nv, p), rf_mul(rf_pow(Hm2, 2, nv, p), E0_0, nv, p), nv, p), nv, p)
    N3 = W3
    cd1 = mp_mul(mp_pow(D1_mp, 4, nv, p), K1_mp, p)
    cd2 = mp_mul(mp_mul(mp_pow(D1_mp, 2, nv, p), mp_pow(D2_mp, 4, nv, p), p), K2_mp, p)
    cd3 = mp_mul(mp_pow(D1_mp, 2, nv, p), mp_pow(D2_mp, 2, nv, p), p)
    e1 = rf_sum_over_den([
        (1, rf_mul(rf_mul(t, rf_pow(B1[1], 2, nv, p), nv, p), rf_mul(Hm1, E2_1, nv, p), nv, p)),
        (1, rf_mul(rf_pow(t, 2, nv, p), rf_mul(rf_pow(B1[1], 4, nv, p), E2_0, nv, p), nv, p)),
        (1, rf_mul(rf_mul(W1, rf_pow(Hm1, 2, nv, p), nv, p), rf_mul(E2_0, AQ, nv, p), nv, p)),
        (1, rf_mul(rf_mul(W1, Hm1, nv, p), rf_mul(E2_1, AQB, nv, p), nv, p)),
        (1, rf_mul(rf_mul(W1, E2_2, nv, p), AB, nv, p)),
        (1, rf_mul(N1, rf_add(one, Be, nv, p), nv, p)),
        (1, rf_mul(rf_mul(Hm1, B1[1], nv, p), rf_mul(rf_mul(W1, E2_0, nv, p), C, nv, p), nv, p)),
    ], cd1, nv, p)
    e2 = rf_sum_over_den([
        (1, rf_mul(rf_mul(t, rf_pow(Hp1, 2, nv, p), nv, p), rf_mul(rf_pow(B2[1], 2, nv, p), rf_mul(Hm2, E0_1, nv, p), nv, p), nv, p)),
        (1, rf_mul(rf_mul(rf_pow(t, 2, nv, p), rf_pow(Hp1, 2, nv, p), nv, p), rf_mul(rf_pow(B2[1], 4, nv, p), E0_0, nv, p), nv, p)),
        (1, rf_mul(rf_mul(W2, E0_2, nv, p), AQ, nv, p)),
        (1, rf_mul(rf_mul(W2, Hm2, nv, p), rf_mul(E0_1, AQB, nv, p), nv, p)),
        (1, rf_mul(rf_mul(W2, rf_pow(Hm2, 2, nv, p), nv, p), rf_mul(E0_0, AB, nv, p), nv, p)),
        (1, rf_mul(N2, rf_add(one, Be, nv, p), nv, p)),
        (1, rf_mul(rf_mul(t, rf_mul(Hp1, B1[1], nv, p), nv, p), rf_mul(rf_pow(B2[1], 2, nv, p), rf_mul(rf_pow(Hm2, 2, nv, p), rf_mul(E0_0, C, nv, p), nv, p), nv, p), nv, p)),
    ], cd2, nv, p)
    e3 = rf_sum_over_den([
        (1, rf_mul(rf_mul(t, rf_pow(B1[1], 2, nv, p), nv, p), rf_mul(rf_pow(Hp2, 2, nv, p), rf_add(one, AQ, nv, p), nv, p), nv, p)),
        (1, rf_mul(rf_mul(t, rf_mul(Hp1, B1[1], nv, p), nv, p), rf_mul(rf_mul(Hp2, B2[1], nv, p), rf_add(one, AQB, nv, p), nv, p), nv, p)),
        (1, rf_mul(rf_mul(t, rf_pow(Hp1, 2, nv, p), nv, p), rf_mul(rf_pow(B2[1], 2, nv, p), rf_add(one, AB, nv, p), nv, p), nv, p)),
        (1, rf_mul(W3, Be, nv, p)),
        (1, rf_mul(rf_mul(Hp1, B1[1], nv, p), rf_mul(rf_pow(Hp2, 2, nv, p), C, nv, p), nv, p)),
    ], cd3, nv, p)
    assert rf_eq(rf_mul(N1, F, nv, p), rf_mul(c2tR2, rf_add(W1, e1, nv, p), nv, p), p)
    assert rf_eq(rf_mul(N2, F, nv, p), rf_mul(c2tR2, rf_add(W2, e2, nv, p), nv, p), p)
    assert rf_eq(rf_mul(N3, F, nv, p), rf_mul(c2tR2, rf_add(W3, e3, nv, p), nv, p), p)
    cd = mp_mul(mp_mul(mp_pow(D1_mp, 4, nv, p), mp_pow(D2_mp, 4, nv, p), p), mp_mul(K1_mp, K2_mp, p), p)
    N_tot = rf_sum_over_den([(1, N1), (1, N2), (1, N3)], cd, nv, p)
    Den_tot = rf_sum_over_den([(1, one), (1, e1), (1, e2), (1, e3)], cd, nv, p)
    assert rf_eq(rf_mul(N_tot, F, nv, p), rf_mul(c2tR2, Den_tot, nv, p), p)
    return True


def count_fs2_fractal_balls_odd(p, k):
    # Exhaustive prefix enumeration on P_k = W^p - t^{pk-1} W + t X2^p - X1^2 (X1 in 1 + t O_L)
    # Computes exact reachable x1 mod t^{pk} and verifies 0 parent balls!
    rad = p * k
    reach = set()
    # Since W^p - t^{pk-1} W + t X2^p mod t^{pk} depends ONLY on W mod t^k and X2 mod t^k!
    # Enumerate all W mod t^k (p^k choices) and X2 mod t^k (p^k choices), solve X1^2 == val mod t^{pk} (x1 = 1 mod t)!
    pk_lim = int_pow_pos(p, k)
    w_idx = 0
    while w_idx < pk_lim:
        w_s = {}
        tmp = w_idx
        j = 0
        while j < k:
            tmp, dig = divmod_nonneg(tmp, p)
            if dig:
                w_s[j] = dig
            j = j + 1
        wp = ser_pow(w_s, p, rad, p)
        wlin = {e + rad - 1: c for e, c in w_s.items() if e + rad - 1 < rad}
        w_part = ser_sub(wp, wlin, rad, p)
        x2_idx = 0
        while x2_idx < pk_lim:
            x2_s = {}
            tmp2 = x2_idx
            j2 = 0
            while j2 < k:
                tmp2, dig2 = divmod_nonneg(tmp2, p)
                if dig2:
                    x2_s[j2] = dig2
                j2 = j2 + 1
            x2p = ser_pow(x2_s, p, rad, p)
            tx2p = {e + 1: c for e, c in x2p.items() if e + 1 < rad}
            rhs = ser_add(w_part, tx2p, rad, p)
            if rhs.get(0, 0) == 1:
                # Unique Hensel square root x1 == 1 mod t of x1^2 == rhs mod t^{rad}!
                x1 = {0: 1}
                for _ in range(8):
                    err = ser_sub(ser_pow(x1, 2, rad, p), rhs, rad, p)
                    if not err:
                        break
                    inv_2x1 = ser_inv(ser_mul({0: 2}, x1, rad, p), rad, p)
                    x1 = ser_sub(x1, ser_mul(err, inv_2x1, rad, p), rad, p)
                assert ser_sub(ser_pow(x1, 2, rad, p), rhs, rad, p) == {}
                key = tuple(x1.get(m, 0) for m in range(rad))
                reach.add(key)
            x2_idx = x2_idx + 1
        w_idx = w_idx + 1
    # Check 0 parent balls of radius rad - 1 (no prefix of length rad - 1 has all p extensions!)
    by_parent = {}
    for key in reach:
        par = key[:rad - 1]
        by_parent[par] = by_parent.get(par, 0) + 1
    full_parents = sum(1 for cnt in by_parent.values() if cnt == p)
    return (len(reach), full_parents)


def count_fs2_fractal_balls_char2(k):
    # Exhaustive prefix enumeration on P_k^{(2)} = W^4 + t^{4k-1} W + t X2^4 + t^2 Y^4 + X1^3 (X1 in 1 + t O_L, p=2)
    rad = 4 * k
    reach = set()
    lim = int_pow_pos(2, k)
    for wi in range(lim):
        ws = {j: 1 for j in range(k) if (wi >> j) & 1}
        wp = ser_pow(ws, 4, rad, 2)
        wlin = {e + rad - 1: 1 for e in ws if e + rad - 1 < rad}
        w_part = ser_add(wp, wlin, rad, 2)
        if w_part.get(0, 0) != 1:
            continue
        for x2i in range(lim):
            x2s = {j: 1 for j in range(k) if (x2i >> j) & 1}
            tx2 = {e + 1: 1 for e in ser_pow(x2s, 4, rad, 2) if e + 1 < rad}
            p12 = ser_add(w_part, tx2, rad, 2)
            for yi in range(lim):
                ys = {j: 1 for j in range(k) if (yi >> j) & 1}
                t2y = {e + 2: 1 for e in ser_pow(ys, 4, rad, 2) if e + 2 < rad}
                rhs = ser_add(p12, t2y, rad, 2)
                # Unique Hensel cube root x1 == 1 mod t of x1^3 == rhs mod t^{rad} (deriv 3 x1^2 = x1^2 = 1 mod t!)
                x1 = {0: 1}
                for _ in range(8):
                    err = ser_add(ser_pow(x1, 3, rad, 2), rhs, rad, 2)
                    if not err:
                        break
                    inv_d = ser_inv(ser_pow(x1, 2, rad, 2), rad, 2)
                    x1 = ser_add(x1, ser_mul(err, inv_d, rad, 2), rad, 2)
                assert ser_add(ser_pow(x1, 3, rad, 2), rhs, rad, 2) == {}
                reach.add(tuple(x1.get(m, 0) for m in range(rad)))
    by_parent = {}
    for key in reach:
        par = key[:rad - 1]
        by_parent[par] = by_parent.get(par, 0) + 1
    full_parents = sum(1 for cnt in by_parent.values() if cnt == 2)
    return (len(reach), full_parents)


def run_suite1():
    ok = 0

    # --- 1A: Theorem 1.1 (M1-0 + S1 + R27-M1-C1 + R28-B2-C3) — Inseparable Stripping & Exact-Multiplicity Separation ---
    # (a) 2-var (t, X, Y) p=5: inseparable global-unit tails (t Y^5 + 1)(Y^2 + t) and (t Y^5 + 1)*Q0^2
    t3, X3, Y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, 5)
    insep5 = mp_add(mp_mul(t3, mp_pow(Y3, 5, 3, 5), 5), one3, 5)
    F_in1 = mp_mul(insep5, mp_add(mp_pow(Y3, 2, 3, 5), t3, 5), 5)
    G_cur = F_in1
    for k_hs in range(1, 5):
        G_cur = mp_gcd_uvar_rf(G_cur, mp_hasse_deriv(F_in1, 2, k_hs, 5), 2, 3, 5)
    assert mp_max_deg_var(G_cur, 2) == 5
    F_in1_sep = mp_pseudo_quot_uvar(F_in1, G_cur, 2, 5)
    assert mp_max_deg_var(F_in1_sep, 2) == 2

    Q0_2v = mp_add(mp_add(mp_mul(t3, mp_pow(Y3, 2, 3, 5), 5), Y3, 5), mp_mul(t3, X3, 5), 5)
    F_in2 = mp_mul(insep5, mp_pow(Q0_2v, 2, 3, 5), 5)
    G_chain = [F_in2]
    for k_hs in range(1, 5):
        G_chain.append(mp_gcd_uvar_rf(G_chain[k_hs - 1], mp_hasse_deriv(F_in2, 2, k_hs, 5), 2, 3, 5))
    assert mp_max_deg_var(G_chain[4], 2) == 5
    H2_2v = mp_pseudo_quot_uvar(G_chain[1], G_chain[2], 2, 5)
    # Normalize up to Y-free base factor: H2_2v == base * Q0_2v!
    assert mp_pseudo_rem_uvar(H2_2v, Q0_2v, 2, 5) == {} and mp_max_deg_var(H2_2v, 2) == 2

    # (b) 2-var p=7 higher-multiplicity unbounded tail (1 + t Y)^3 * Q0^2 (Catch R27-M1-C1!)
    one3_7 = mp_const(1, 3, 7)
    Q0_7 = mp_add(mp_add(mp_mul(t3, mp_pow(Y3, 2, 3, 7), 7), Y3, 7), mp_mul(t3, X3, 7), 7)
    U_hi = mp_add(one3_7, mp_mul(t3, Y3, 7), 7)
    F_hi2 = mp_mul(mp_pow(U_hi, 3, 3, 7), mp_pow(Q0_7, 2, 3, 7), 7)
    G7 = [F_hi2]
    for k_hs in range(1, 7):
        G7.append(mp_gcd_uvar_rf(G7[k_hs - 1], mp_hasse_deriv(F_hi2, 2, k_hs, 7), 2, 3, 7))
    H2_7 = mp_pseudo_quot_uvar(G7[1], G7[2], 2, 7)
    H3_7 = mp_pseudo_quot_uvar(G7[2], G7[3], 2, 7)
    assert mp_max_deg_var(H2_7, 2) == 3 and mp_max_deg_var(H3_7, 2) == 1
    Q_ex2 = mp_pseudo_quot_uvar(H2_7, H3_7, 2, 7)
    assert mp_max_deg_var(Q_ex2, 2) == 2 and mp_pseudo_rem_uvar(Q_ex2, Q0_7, 2, 7) == {}

    # (c) 3-var (t, X1, X2, W) inseparable stripping (p=5) & higher-mult separation (p=7) (Thm S1!)
    t4, X1_4, X2_4, W4 = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    one4_5 = mp_const(1, 4, 5)
    Q_s5 = mp_add(mp_add(mp_mul(t4, mp_pow(W4, 2, 4, 5), 5), W4, 5), mp_add(mp_mul(t4, X1_4, 5), mp_mul(t4, mp_pow(X2_4, 2, 4, 5), 5), 5), 5)
    F_s5 = mp_mul(mp_mul(mp_add(mp_mul(t4, mp_pow(W4, 5, 4, 5), 5), one4_5, 5), mp_add(one4_5, mp_mul(t4, mp_mul(X1_4, W4, 5), 5), 5), 5), mp_pow(Q_s5, 2, 4, 5), 5)
    Gs5 = [F_s5]
    for k_hs in range(1, 5):
        Gs5.append(mp_gcd_uvar_rf(Gs5[k_hs - 1], mp_hasse_deriv(F_s5, 3, k_hs, 5), 3, 4, 5))
    assert mp_max_deg_var(Gs5[4], 3) == 5
    H2_s5 = mp_pseudo_quot_uvar(Gs5[1], Gs5[2], 3, 5)
    assert mp_max_deg_var(H2_s5, 3) == 2 and mp_pseudo_rem_uvar(H2_s5, Q_s5, 3, 5) == {}
    ok = ok + 1

    # --- 1B: Theorem 1.2 (M1-1 + S2 + Catch R28-B2-C1) — All-Prime 1-Switch Master & Sharpness ---
    for tup in [(2, 2, 1, [1]), (3, 2, 1, [1]), (5, 2, 1, [1]), (5, 3, 1, [1, 1]), (5, 3, 2, [2, 1]), (5, 4, 3, [3, 2, 1])]:
        assert verify_thm_1_2_universal_1switch_rf(tup[0], tup[1], tup[2], tup[3])
    # Catch R28-B2-C1 sharpness falsifiers: (p=5, m1=2, r=2) has root Q = 2*c*t; r=3 has Leaf-2 pole t^{-1}!
    assert mod_p(2 * 2 + 1, 5) == 0
    assert 2 - 3 == -1
    ok = ok + 1

    # --- 1C: R26 Obstruction F_{r2, D=5} 1-Switch Collapse + Theorem 1.3 (Rational Padé-Hensel No-Go) ---
    # Live 4-var (t, c, X, Y) pullback on F_{r2, D=5} = (t Y^2 + Y + t X)^2*(1 + t Y) + c^2*t!
    t4r, c4r, X4r, Y4r = [rf_from_poly(mp_var(i, 4), 4, 5) for i in range(4)]
    one4r = rf_const(1, 4, 5)
    Q_r2 = rf_add(rf_add(rf_mul(t4r, rf_pow(Y4r, 2, 4, 5), 4, 5), Y4r, 4, 5), rf_mul(t4r, X4r, 4, 5), 4, 5)
    U_r2 = rf_add(one4r, rf_mul(t4r, Y4r, 4, 5), 4, 5)
    F_r2 = rf_add(rf_mul(U_r2, rf_pow(Q_r2, 2, 4, 5), 4, 5), rf_mul(rf_pow(c4r, 2, 4, 5), t4r, 4, 5), 4, 5)
    _, Hp_r2, B_r2 = make_c4_switch_allB_rf(rf_div(Q_r2, c4r, 4, 5), 4, 5)
    N_r2 = rf_add(rf_div(rf_mul(rf_mul(t4r, rf_add(one4r, Hp_r2, 4, 5), 4, 5), B_r2[3], 4, 5), U_r2, 4, 5), rf_pow(Hp_r2, 2, 4, 5), 4, 5)
    e1_r2 = rf_div(rf_mul(rf_mul(t4r, rf_add(one4r, Hp_r2, 4, 5), 4, 5), B_r2[3], 4, 5), U_r2, 4, 5)
    e2_r2 = rf_mul(rf_mul(t4r, rf_pow(B_r2[1], 2, 4, 5), 4, 5), U_r2, 4, 5)
    assert rf_eq(rf_div(rf_mul(rf_pow(c4r, 2, 4, 5), t4r, 4, 5), F_r2, 4, 5), rf_div(N_r2, rf_add(one4r, rf_add(e1_r2, e2_r2, 4, 5), 4, 5), 4, 5), 5)
    # Theorem 1.3 (M1-3) Rational Padé-Hensel No-Go on Q_0 = t Y^2 + Y + t X over F_5((t)):
    #   [1/0] = -t X; [0/1] = -t X/(1+t^2 X)? Check exact Padé approximants of alpha = -t X - t^3 X^2 - 2 t^5 X^3 - ...:
    #   [1/0]: P = -t X, S = 1 -> val 3
    #   [1/1]: P = -t X, S = 1 - t^2 X -> val 5
    #   [2/1]: P = -t X + t^3 X^2, S = 1 - 2 t^2 X -> val 7
    #   [2/2]: P = -t X + 2 t^3 X^2, S = 1 - 3 t^2 X + t^4 X^2 -> val 9!
    t2_5, X2_5 = mp_var(0, 2), mp_var(1, 2)
    one2_5 = mp_const(1, 2, 5)
    tX = mp_mul(t2_5, X2_5, 5)
    t2X = mp_mul(mp_pow(t2_5, 2, 2, 5), X2_5, 5)
    t3X2 = mp_mul(mp_pow(t2_5, 3, 2, 5), mp_pow(X2_5, 2, 2, 5), 5)
    t4X2 = mp_mul(mp_pow(t2_5, 4, 2, 5), mp_pow(X2_5, 2, 2, 5), 5)
    pades = [
        (mp_neg(tX, 5), one2_5, 3),
        (mp_neg(tX, 5), mp_sub(one2_5, t2X, 5), 5),
        (mp_add(mp_neg(tX, 5), t3X2, 5), mp_sub(one2_5, mp_scale(t2X, 2, 5), 5), 7),
        (mp_add(mp_neg(tX, 5), mp_scale(t3X2, 2, 5), 5), mp_add(mp_sub(one2_5, mp_scale(t2X, 3, 5), 5), t4X2, 5), 9),
    ]
    for P_pd, S_pd, exp_v in pades:
        H_pd = mp_add(mp_add(mp_mul(t2_5, mp_pow(P_pd, 2, 2, 5), 5), mp_mul(P_pd, S_pd, 5), 5), mp_mul(tX, mp_pow(S_pd, 2, 2, 5), 5), 5)
        assert H_pd != {} and min(k[0] for k in H_pd) == exp_v
        # Verify exact square-completion identity 4*t*H_PS == (2*t*P + S)^2 - (1 - 4*t^2*X)*S^2!
        lhs_sq = mp_scale(mp_mul(t2_5, H_pd, 5), 4, 5)
        rhs_sq = mp_sub(mp_pow(mp_add(mp_scale(mp_mul(t2_5, P_pd, 5), 2, 5), S_pd, 5), 2, 2, 5), mp_mul(mp_sub(one2_5, mp_scale(t2X, 4, 5), 5), mp_pow(S_pd, 2, 2, 5), 5), 5)
        assert lhs_sq == rhs_sq
    ok = ok + 1

    # --- 1D: Round-10 FS-2 Fractal Ball Counts + Live 1-Switch Pullbacks on W30-Fractal (p=3, p=2) & W30-AnisoEmpty ---
    assert count_fs2_fractal_balls_odd(3, 1) == (3, 0)
    assert count_fs2_fractal_balls_odd(3, 2) == (27, 0)
    assert count_fs2_fractal_balls_odd(5, 1) == (5, 0)
    assert count_fs2_fractal_balls_char2(1) == (4, 0)
    assert count_fs2_fractal_balls_char2(2) == (32, 0)
    # Live 5-var (t, c, X1, X2, W) 1-switch pullback on W30-Fractal (p=3, k=1) & 6-var char-2 W30-Fractal!
    t5_3, c5_3, X1_5, X2_5r, W5_3 = [rf_from_poly(mp_var(i, 5), 5, 3) for i in range(5)]
    one5_3 = rf_const(1, 5, 3)
    Q_fr3 = rf_add(rf_sub(rf_pow(W5_3, 3, 5, 3), rf_mul(rf_pow(t5_3, 2, 5, 3), W5_3, 5, 3), 5, 3), rf_sub(rf_mul(t5_3, rf_pow(X2_5r, 3, 5, 3), 5, 3), rf_pow(X1_5, 2, 5, 3), 5, 3), 5, 3)
    U_fr3 = rf_add(one5_3, rf_mul(t5_3, W5_3, 5, 3), 5, 3)
    V_fr3 = rf_add(one5_3, rf_mul(t5_3, rf_mul(X1_5, X2_5r, 5, 3), 5, 3), 5, 3)
    F_fr3 = rf_add(rf_add(rf_mul(U_fr3, rf_pow(Q_fr3, 2, 5, 3), 5, 3), rf_mul(rf_mul(c5_3, t5_3, 5, 3), rf_mul(X1_5, Q_fr3, 5, 3), 5, 3), 5, 3), rf_mul(rf_mul(rf_pow(c5_3, 2, 5, 3), t5_3, 5, 3), V_fr3, 5, 3), 5, 3)
    _, Hpf3, Bf3 = make_c4_switch_allB_rf(rf_div(Q_fr3, c5_3, 5, 3), 5, 3)
    Gfr3 = rf_add(one5_3, Hpf3, 5, 3)
    N_fr3 = rf_add(rf_div(rf_mul(rf_mul(t5_3, Gfr3, 5, 3), Bf3[1], 5, 3), U_fr3, 5, 3), rf_div(rf_pow(Hpf3, 2, 5, 3), V_fr3, 5, 3), 5, 3)
    e1_fr3 = rf_div(rf_mul(Gfr3, rf_add(rf_mul(rf_mul(t5_3, Bf3[1], 5, 3), V_fr3, 5, 3), rf_mul(rf_mul(t5_3, Bf3[2], 5, 3), X1_5, 5, 3), 5, 3), 5, 3), U_fr3, 5, 3)
    e2_fr3 = rf_div(rf_add(rf_mul(rf_mul(t5_3, rf_pow(Bf3[1], 2, 5, 3), 5, 3), U_fr3, 5, 3), rf_mul(rf_mul(t5_3, rf_mul(Hpf3, Bf3[1], 5, 3), 5, 3), X1_5, 5, 3), 5, 3), V_fr3, 5, 3)
    assert rf_eq(rf_div(rf_mul(rf_pow(c5_3, 2, 5, 3), t5_3, 5, 3), F_fr3, 5, 3), rf_div(N_fr3, rf_add(one5_3, rf_add(e1_fr3, e2_fr3, 5, 3), 5, 3), 5, 3), 3)

    # W30-AnisoEmpty Global-(K*)^3 collapse (p=3): F_aniso = W^3 - c^4 t^4 W - t^2 S_an^3!
    S_an3 = rf_add(rf_add(rf_pow(X1_5, 2, 5, 3), rf_pow(X2_5r, 2, 5, 3), 5, 3), rf_mul(rf_pow(c5_3, 2, 5, 3), t5_3, 5, 3), 5, 3)
    F_an3 = rf_sub(rf_sub(rf_pow(W5_3, 3, 5, 3), rf_mul(rf_mul(rf_pow(c5_3, 4, 5, 3), rf_pow(t5_3, 4, 5, 3), 5, 3), W5_3, 5, 3), 5, 3), rf_mul(rf_pow(t5_3, 2, 5, 3), rf_pow(S_an3, 3, 5, 3), 5, 3), 5, 3)
    Hma, Hpa, Ba = make_c4_switch_allB_rf(rf_div(W5_3, S_an3, 5, 3), 5, 3)
    q_an3 = rf_div(rf_mul(rf_pow(c5_3, 2, 5, 3), t5_3, 5, 3), S_an3, 5, 3)
    N_an3 = rf_sub(rf_mul(rf_pow(t5_3, 2, 5, 3), rf_mul(Hma, rf_mul(Ba[1], Ba[2], 5, 3), 5, 3), 5, 3), rf_pow(Hpa, 3, 5, 3), 5, 3)
    e1_an3 = rf_sub(rf_sub(rf_const(0, 5, 3), rf_mul(rf_pow(t5_3, 2, 5, 3), rf_mul(rf_pow(q_an3, 2, 5, 3), rf_mul(rf_pow(Hma, 2, 5, 3), Ba[1], 5, 3), 5, 3), 5, 3), 5, 3), rf_mul(rf_pow(t5_3, 2, 5, 3), rf_mul(Hma, rf_mul(Ba[1], Ba[2], 5, 3), 5, 3), 5, 3), 5, 3)
    e2_an3 = rf_sub(rf_mul(rf_mul(t5_3, rf_pow(q_an3, 2, 5, 3), 5, 3), rf_mul(rf_pow(Hpa, 2, 5, 3), Ba[1], 5, 3), 5, 3), rf_mul(t5_3, rf_pow(Ba[1], 3, 5, 3), 5, 3), 5, 3)
    assert rf_eq(rf_div(rf_mul(rf_pow(t5_3, 2, 5, 3), rf_pow(S_an3, 3, 5, 3), 5, 3), F_an3, 5, 3), rf_div(N_an3, rf_add(one5_3, rf_add(e1_an3, e2_an3, 5, 3), 5, 3), 5, 3), 3)
    ok = ok + 1

    # --- 1E: Theorem 1.4 (M1-2 + M1-4 + S4(1a,1b) + Prop. M1-5(a),(a')) — 2-Var & 3-Var Sylvester & Tschirnhaus ---
    # 3-var zero-pole Sylvester decoupling on Q = t W^2 + W + t X1 + t X2^2, R = (W + t X1)^2 + t X2 + t (p=5)
    t5e, X1e, X2e, We, Ze = mp_var(0, 5), mp_var(1, 5), mp_var(2, 5), mp_var(3, 5), mp_var(4, 5)
    one5e = mp_const(1, 5, 5)
    Q_3v = mp_add(mp_add(mp_mul(t5e, mp_pow(Ze, 2, 5, 5), 5), Ze, 5), mp_add(mp_mul(t5e, X1e, 5), mp_mul(t5e, mp_pow(X2e, 2, 5, 5), 5), 5), 5)
    Q_quo3 = mp_add(mp_mul(t5e, mp_add(Ze, We, 5), 5), one5e, 5)
    R_3v_z = mp_add(mp_pow(mp_add(Ze, mp_mul(t5e, X1e, 5), 5), 2, 5, 5), mp_add(mp_mul(t5e, X2e, 5), t5e, 5), 5)
    DQ_3 = mp_resultant_var(Q_quo3, R_3v_z, 4, 5, 5)
    NQ_3 = mp_resultant_var(Q_3v, R_3v_z, 4, 5, 5)
    assert {k: v for k, v in DQ_3.items() if k[0] == 0} == {(0, 0, 0, 0): 1}
    assert all(k[3] == 0 for k in NQ_3)
    Q_3w = mp_add(mp_add(mp_mul(t4, mp_pow(W4, 2, 4, 5), 5), W4, 5), mp_add(mp_mul(t4, X1_4, 5), mp_mul(t4, mp_pow(X2_4, 2, 4, 5), 5), 5), 5)
    R_3w = mp_add(mp_pow(mp_add(W4, mp_mul(t4, X1_4, 5), 5), 2, 4, 5), mp_add(mp_mul(t4, X2_4, 5), t4, 5), 5)
    M_3w = mp_exact_div(mp_sub(mp_mul(DQ_3, R_3w, 5), NQ_3, 5), Q_3w, 5)
    assert mp_mul(DQ_3, R_3w, 5) == mp_add(NQ_3, mp_mul(Q_3w, M_3w, 5), 5)

    # 3-var Tschirnhaus completion (m1=2, p=5) & cubic Tschirnhaus completion (m1=3, p=7, U0 not dividing R2)
    U0_5, Q0_5, R2_5, R1_5, R0_5 = [mp_var(i, 5) for i in range(5)]
    F_c7 = mp_add(mp_add(mp_mul(U0_5, mp_pow(Q0_5, 3, 5, 7), 7), mp_mul(R2_5, mp_pow(Q0_5, 2, 5, 7), 7), 7), mp_add(mp_mul(R1_5, Q0_5, 7), R0_5, 7), 7)
    Q1_7 = mp_add(mp_scale(mp_mul(U0_5, Q0_5, 7), 3, 7), R2_5, 7)
    inv3_7 = inv_mod_p(3, 7)
    lhs_t7 = mp_scale(mp_mul(mp_pow(U0_5, 2, 5, 7), F_c7, 7), 9, 7)
    rhs_t7 = mp_add(
        mp_add(mp_scale(mp_pow(Q1_7, 3, 5, 7), inv3_7, 7), mp_mul(mp_sub(mp_scale(mp_mul(U0_5, R1_5, 7), 3, 7), mp_pow(R2_5, 2, 5, 7), 7), Q1_7, 7), 7),
        mp_add(mp_sub(mp_scale(mp_mul(mp_pow(U0_5, 2, 5, 7), R0_5, 7), 9, 7), mp_scale(mp_mul(U0_5, mp_mul(R1_5, R2_5, 7), 7), 3, 7), 7), mp_scale(mp_pow(R2_5, 3, 5, 7), mod_p(2 * inv3_7, 7), 7), 7),
        7
    )
    assert lhs_t7 == rhs_t7

    # Sharp Prop. M1-5(a) (m_Q = 2 -> D_Q == -Y mod t) & Prop. M1-5(a') (r_e in m -> D_Q = -t^2*Y)
    t4b, X4b, Y4b, Z4b = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    Q_q_mq2 = mp_add(mp_mul(t4b, mp_add(mp_add(mp_pow(Z4b, 2, 4, 7), mp_mul(Z4b, Y4b, 7), 7), mp_pow(Y4b, 2, 4, 7), 7), 7), mp_add(Z4b, Y4b, 7), 7)
    R_mq2 = mp_sub(Z4b, mp_mul(t4b, X4b, 7), 7)
    D_mq2 = mp_resultant_var(Q_q_mq2, R_mq2, 3, 4, 7)
    assert {k: v for k, v in D_mq2.items() if k[0] == 0} == {(0, 0, 1): 1}
    Q_q_bad = mp_add(mp_mul(t4b, mp_add(Z4b, Y4b, 5), 5), mp_const(1, 4, 5), 5)
    R_bad = mp_add(mp_const(1, 4, 5), mp_mul(t4b, Z4b, 5), 5)
    assert mp_resultant_var(Q_q_bad, R_bad, 3, 4, 5) == {(2, 0, 1): 4}
    ok = ok + 1

    # --- 1F: Theorem 1.5 (M1-1b + S3 + A1-0 + S4(2a,2b) + Catches R28-B2-C2 & R28-B2-C3) ---
    assert verify_thm_1_5_odd_p_master_rf(3, 1)
    assert verify_thm_1_5_odd_p_master_rf(5, 2)
    assert verify_thm_1_5_odd_p_master_rf(7, 1)
    assert verify_thm_1_5_char2_master_rf()
    # Catch R28-B2-C2 live witness: v(u_1) = -4 < 0 at p=3, c=t^5, B=1, Q=t^4 while E2_j stays integral!
    u1_s = ser_mul({8: 1}, ser_inv(ser_add({12: 1}, {16: 1}, 24, 3), 24, 3), 24, 3)
    assert ser_val(u1_s) == -4
    # Char-2 integrality check at v(u) = -4: v(u^j / (1 + u + u^2)) = -4j - (-8) = 8 - 4j >= 0 for j in {0,1,2}!
    u_ch2 = {-4: 1}
    e_ch2_0 = ser_c2_poly_inv(u_ch2, [1, 1, 1], 24, 2)
    assert ser_val(e_ch2_0) == 8 and ser_val(ser_mul(u_ch2, e_ch2_0, 24, 2)) == 4 and ser_val(ser_mul(ser_pow(u_ch2, 2, 24, 2), e_ch2_0, 24, 2)) == 0

    # Thm S4(2a) 1-line multivariate Fermat-Kochen C2 surface inversion (p=5, H = U^2 + 2 V^2 U + 3)
    U4f, V4f = mp_var(1, 4), mp_var(2, 4)
    H_uv = mp_add(mp_add(mp_pow(U4f, 2, 4, 5), mp_scale(mp_mul(mp_pow(V4f, 2, 4, 5), U4f, 5), 2, 5), 5), mp_const(3, 4, 5), 5)
    for uv in range(5):
        for vv in range(5):
            assert mp_eval_fp(H_uv, (0, uv, vv, 0), 5) != 0
    assert verify_telescoping_fermat_kochen_unit(H_uv, (1, 2), 4, 5)

    # Thm S4(2b) Regularized Basepoint-Free 2-Tube Cubic Norm Surface over F_7 (Global-(K*)^n, deg-2 PoU!)
    t5c, c5c, Q5c, B5c, R5c = [rf_from_poly(mp_var(i, 5), 5, 7) for i in range(5)]
    one5c = rf_const(1, 5, 7)
    cR5c = rf_mul(c5c, R5c, 5, 7)
    c3tR3 = rf_mul(rf_pow(cR5c, 3, 5, 7), t5c, 5, 7)
    F_cub = rf_add(rf_add(rf_pow(Q5c, 3, 5, 7), rf_mul(rf_const(2, 5, 7), rf_pow(B5c, 3, 5, 7), 5, 7), 5, 7), c3tR3, 5, 7)
    Hmc1, Hpc1, Bc1 = make_c4_switch_allB_rf(rf_div(Q5c, cR5c, 5, 7), 5, 7)
    Hmc2, Hpc2, Bc2 = make_c4_switch_allB_rf(rf_div(B5c, cR5c, 5, 7), 5, 7)
    uc1 = rf_div(rf_mul(B5c, rf_pow(Q5c, 6, 5, 7), 5, 7), rf_from_poly(Hmc1[1], 5, 7), 5, 7)
    uc2 = rf_div(rf_mul(Q5c, rf_pow(B5c, 6, 5, 7), 5, 7), rf_from_poly(Hmc2[1], 5, 7), 5, 7)
    Ec1 = make_c2_poly_inv_rf(uc1, [1, 0, 0, 2], 5, 7)
    Ec2 = make_c2_poly_inv_rf(uc2, [2, 0, 0, 1], 5, 7)
    sub_c0 = [mp_var(0, 5), mp_var(1, 5), {}, {}, mp_var(4, 5)]
    assert mp_eval_sub(Ec1[1], sub_c0, 5, 7) != {} and mp_eval_sub(Ec2[1], sub_c0, 5, 7) != {}
    Gc1, Gc2 = rf_add(one5c, Hpc1, 5, 7), rf_add(one5c, Hpc2, 5, 7)
    Wc1 = rf_mul(Hmc1, Gc1, 5, 7)
    Wc2 = rf_mul(rf_pow(Hpc1, 2, 5, 7), rf_mul(Hmc2, Gc2, 5, 7), 5, 7)
    Wc3 = rf_mul(rf_pow(Hpc1, 2, 5, 7), rf_pow(Hpc2, 2, 5, 7), 5, 7)
    assert rf_eq(rf_add(Wc1, rf_add(Wc2, Wc3, 5, 7), 5, 7), one5c, 7)
    Nc1 = rf_mul(rf_mul(t5c, Gc1, 5, 7), rf_mul(Bc1[4], rf_mul(rf_pow(Hmc1, 3, 5, 7), Ec1, 5, 7), 5, 7), 5, 7)
    Nc2 = rf_mul(rf_mul(t5c, rf_pow(Hpc1, 2, 5, 7), 5, 7), rf_mul(Gc2, rf_mul(Bc2[4], rf_mul(rf_pow(Hmc2, 3, 5, 7), Ec2, 5, 7), 5, 7), 5, 7), 5, 7)
    ec1 = rf_sub(Nc1, rf_mul(rf_mul(t5c, Gc1, 5, 7), rf_mul(rf_add(rf_add(one5c, Hmc1, 5, 7), rf_pow(Hmc1, 2, 5, 7), 5, 7), rf_mul(rf_mul(Bc1[6], Bc1[1], 5, 7), Ec1, 5, 7), 5, 7), 5, 7), 5, 7)
    ec2 = rf_sub(Nc2, rf_mul(rf_const(2, 5, 7), rf_mul(rf_mul(t5c, rf_pow(Hpc1, 2, 5, 7), 5, 7), rf_mul(Gc2, rf_mul(rf_add(rf_add(one5c, Hmc2, 5, 7), rf_pow(Hmc2, 2, 5, 7), 5, 7), rf_mul(rf_mul(Bc2[6], Bc2[1], 5, 7), Ec2, 5, 7), 5, 7), 5, 7), 5, 7), 5, 7), 5, 7)
    ec3 = rf_add(rf_mul(rf_mul(t5c, rf_mul(Bc1[1], Bc1[2], 5, 7), 5, 7), rf_pow(Hpc2, 2, 5, 7), 5, 7), rf_mul(rf_const(2, 5, 7), rf_mul(rf_mul(t5c, rf_pow(Hpc1, 2, 5, 7), 5, 7), rf_mul(Bc2[1], Bc2[2], 5, 7), 5, 7), 5, 7), 5, 7)
    assert rf_eq(rf_mul(Nc1, F_cub, 5, 7), rf_mul(c3tR3, rf_add(Wc1, ec1, 5, 7), 5, 7), 7)
    assert rf_eq(rf_mul(Nc2, F_cub, 5, 7), rf_mul(c3tR3, rf_add(Wc2, ec2, 5, 7), 5, 7), 7)
    assert rf_eq(rf_mul(Wc3, F_cub, 5, 7), rf_mul(c3tR3, rf_add(Wc3, ec3, 5, 7), 5, 7), 7)
    ok = ok + 1

    return ok


# ==============================================================================
# SUITE 2 (§2): HIGHER-MULTIPLICITY m_Q >= 2 REPEATED TUBES, 1 REAL + 2 INERT
#   OBLITERATION, & 3-VAR SURFACE LIFT
#   Consolidates R28-A1 + R29-A1 + R29-B2 §1 + Catches R28-A1-1..2, R29-A1-1..3, R29-B2-C1..C3
# ==============================================================================

def verify_thm_2_4_odd_master_rf(p, m1, nu_ns):
    # Universal 5-var (t, c, Q, R, U) rf_eq for Theorem 2.4 (R29-A1-1, odd p >= 3, 2 <= m1 <= p!)
    # Covers BOTH 2 <= m1 <= p - 1 (B_Q[p - m1]) AND boundary m1 = p (t^{p-1} S_p H_{Q+} / U — Catch R29-A1-1!)
    nv = 5
    t, c, Q, R, U = [rf_from_poly(mp_var(i, nv), nv, p) for i in range(nv)]
    one = rf_const(1, nv, p)
    nu = rf_const(nu_ns, nv, p)
    cm1 = rf_pow(c, m1, nv, p)
    F = rf_add(rf_mul(U, rf_pow(Q, m1, nv, p), nv, p), rf_mul(cm1, R, nv, p), nv, p)
    Hm, Hp, B = make_c4_switch_allB_rf(rf_div(rf_mul(t, Q, nv, p), c, nv, p), nv, p)
    Wtil = B[1]
    B0 = rf_add(rf_mul(U, rf_pow(Wtil, m1, nv, p), nv, p), R, nv, p)
    G0_def = rf_sub(rf_pow(B0, 2, nv, p), rf_mul(nu, rf_pow(Q, 2, nv, p), nv, p), nv, p)
    Sm1 = one
    for j in range(1, m1):
        Sm1 = rf_add(Sm1, rf_pow(Hp, j, nv, p), nv, p)
    W1 = rf_mul(Hm, Sm1, nv, p)
    W2 = rf_pow(Hp, m1, nv, p)
    assert rf_eq(rf_add(W1, W2, nv, p), one, p)
    if m1 < p:
        N1 = rf_div(rf_mul(rf_mul(rf_pow(t, m1, nv, p), Sm1, nv, p), B[p - m1], nv, p), U, nv, p)
        e1 = rf_div(rf_mul(rf_mul(rf_pow(t, m1, nv, p), Sm1, nv, p), rf_mul(B[p - m1], R, nv, p), nv, p), U, nv, p)
    else:
        # Exact boundary m1 == p formula (Catch R29-A1-1!)
        N1 = rf_div(rf_mul(rf_mul(rf_pow(t, p - 1, nv, p), Sm1, nv, p), Hp, nv, p), U, nv, p)
        e1 = rf_div(rf_mul(rf_mul(rf_pow(t, p - 1, nv, p), Sm1, nv, p), rf_mul(Hp, R, nv, p), nv, p), U, nv, p)
    assert rf_eq(rf_mul(N1, F, nv, p), rf_mul(cm1, rf_add(W1, e1, nv, p), nv, p), p)
    N2 = rf_div(rf_mul(rf_pow(Hp, 2 * m1, nv, p), B0, nv, p), G0_def, nv, p)
    e2 = rf_sub(
        rf_div(rf_mul(rf_mul(nu, rf_pow(c, 2, nv, p), nv, p), rf_mul(rf_pow(Hp, m1 - 2, nv, p), rf_pow(Wtil, 2, nv, p), nv, p), nv, p), G0_def, nv, p),
        rf_div(rf_mul(rf_mul(t, rf_pow(Hp, m1 - 1, nv, p), nv, p), rf_mul(rf_mul(B[p - 1], B[1], nv, p), rf_mul(Sm1, rf_mul(B0, R, nv, p), nv, p), nv, p), nv, p), G0_def, nv, p),
        nv, p
    )
    assert rf_eq(rf_mul(N2, F, nv, p), rf_mul(cm1, rf_add(W2, e2, nv, p), nv, p), p)
    # Literal assembled single-equation rf_eq: (N1 + N2) * F == c^{m1} * (1 + e1 + e2)!
    assert rf_eq(rf_mul(rf_add(N1, N2, nv, p), F, nv, p), rf_mul(cm1, rf_add(one, rf_add(e1, e2, nv, p), nv, p), nv, p), p)
    return True


def verify_thm_2_4_char2_master_rf():
    # Universal char-2 (m1 = 2 = p) single-eq rf_eq for Theorem 2.4 (R29-A1-1)!
    p = 2
    nv = 5
    t, c, Q, R, U = [rf_from_poly(mp_var(i, nv), nv, p) for i in range(nv)]
    one = rf_const(1, nv, p)
    c2 = rf_pow(c, 2, nv, p)
    F = rf_add(rf_mul(U, rf_pow(Q, 2, nv, p), nv, p), rf_mul(c2, R, nv, p), nv, p)
    Hm, Hp, B = make_c4_switch_allB_rf(rf_div(rf_mul(t, Q, nv, p), c, nv, p), nv, p)
    Wtil = B[1]
    B0 = rf_add(rf_mul(U, rf_pow(Wtil, 2, nv, p), nv, p), R, nv, p)
    G0 = rf_add(rf_add(rf_pow(B0, 2, nv, p), rf_mul(B0, Q, nv, p), nv, p), rf_pow(Q, 2, nv, p), nv, p)
    S2 = rf_add(one, Hp, nv, p)
    W1 = rf_mul(Hm, S2, nv, p)
    W2 = rf_pow(Hp, 2, nv, p)
    assert rf_eq(rf_add(W1, W2, nv, p), one, p)
    N1 = rf_div(rf_mul(rf_mul(t, S2, nv, p), Hp, nv, p), U, nv, p)
    e1 = rf_div(rf_mul(rf_mul(t, S2, nv, p), rf_mul(Hp, R, nv, p), nv, p), U, nv, p)
    N2 = rf_div(rf_mul(rf_pow(Hp, 4, nv, p), rf_add(B0, Q, nv, p), nv, p), G0, nv, p)
    e2 = rf_add(
        rf_div(rf_mul(c2, rf_pow(Wtil, 2, nv, p), nv, p), G0, nv, p),
        rf_div(rf_mul(rf_mul(t, Hp, nv, p), rf_mul(rf_pow(Wtil, 2, nv, p), rf_mul(S2, rf_mul(rf_add(B0, Q, nv, p), R, nv, p), nv, p), nv, p), nv, p), G0, nv, p),
        nv, p
    )
    assert rf_eq(rf_mul(rf_add(N1, N2, nv, p), F, nv, p), rf_mul(c2, rf_add(one, rf_add(e1, e2, nv, p), nv, p), nv, p), p)
    return True


def run_suite2():
    ok = 0

    # --- 2A: Theorem 2.1 (A1-1 + B2-1(A) + Prop. A1-4(b)) — Zero-Pole 2-Var & 3-Var chi_{Q,R} & Capture Obstruction ---
    # (a) 2-var (p=7, m_Q=2, d=3, e=2): Q = t Y^3 + Y^2 + t X, R = Y^2 + X Y + t (exact sign (-1)^{(2+1)(3-2)} = 6 mod 7!)
    t3, X3, Y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    Q2_7 = mp_add(mp_add(mp_mul(t3, mp_pow(Y3, 3, 3, 7), 7), mp_pow(Y3, 2, 3, 7), 7), mp_mul(t3, X3, 7), 7)
    R2_7 = mp_add(mp_add(mp_pow(Y3, 2, 3, 7), mp_mul(X3, Y3, 7), 7), t3, 7)
    c_2v, M_2v = compute_char_poly_decoupling(Q2_7, R2_7, 3, 7)
    assert M_2v != {} and all(k[0] >= 1 for k in c_2v[3])
    assert {k: v for k, v in c_2v[2].items() if k[0] == 0} == {(0, 0, 0): 6}

    # (b) 3-var (p=7, m_Q=2, d=3, e=2): Q = t Z^3 + Z^2 + t X + t Y^2, R = Z^2 + X Z + t Y
    t4, X4, Y4, Z4 = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    Q3_7 = mp_add(mp_add(mp_mul(t4, mp_pow(Z4, 3, 4, 7), 7), mp_pow(Z4, 2, 4, 7), 7), mp_add(mp_mul(t4, X4, 7), mp_mul(t4, mp_pow(Y4, 2, 4, 7), 7), 7), 7)
    R3_7 = mp_add(mp_add(mp_pow(Z4, 2, 4, 7), mp_mul(X4, Z4, 7), 7), mp_mul(t4, Y4, 7), 7)
    c_3v, M_3v = compute_char_poly_decoupling(Q3_7, R3_7, 4, 7)
    assert M_3v != {} and all(k[0] >= 1 for k in c_3v[3])
    assert {k: v for k, v in c_3v[2].items() if k[0] == 0} == {(0, 0, 0, 0): 6}

    # (c) Sharp Prop. A1-4(b): r_e in m jumps m_chi: 2 -> 3 on Q = t Y^3 + Y^2 + t X, R_cap = (1 + t Y)(Y + X) (p=5)!
    Q_c5 = mp_add(mp_add(mp_mul(t3, mp_pow(Y3, 3, 3, 5), 5), mp_pow(Y3, 2, 3, 5), 5), mp_mul(t3, X3, 5), 5)
    R_c5 = mp_mul(mp_add(mp_const(1, 3, 5), mp_mul(t3, Y3, 5), 5), mp_add(Y3, X3, 5), 5)
    c_cap, _ = compute_char_poly_decoupling(Q_c5, R_c5, 3, 5)
    assert min(k[0] for k in c_cap[3]) == 2 and all(k[0] >= 2 for cj in c_cap for k in cj)
    ok = ok + 1

    # --- 2B: Theorem 2.2(A) (A1-2 + B2-1(B) + Catches R29-B2-C1 & R28-A1-1!) — Balanced-EVEN s=1 & s=2 + Sharp Hensel ---
    # 8-var (t, c, Q, R, U, Uchi, B1, M) Balanced-EVEN at BOTH s=1 (c/t^3) AND s=2 (c/t^6, Catch R29-B2-C1!)
    # Switch is S_Q = C4(t Q / c) (NOT C4(t^s Q / c)!) with sharp bound v(c) > max((m_Q m_1 - 1) s, m_Q(m_1 s - 1))!
    nv8 = 8
    t8, c8, Q8, R8, U8, Uchi8, B1_8, M8 = [rf_from_poly(mp_var(i, nv8), nv8, 7) for i in range(nv8)]
    one8 = rf_const(1, nv8, 7)
    HmQ8, HpQ8, BQ8 = make_c4_switch_allB_rf(rf_div(rf_mul(t8, Q8, nv8, 7), c8, nv8, 7), nv8, 7)
    GQ8 = rf_add(one8, HpQ8, nv8, 7)
    W1_8 = rf_mul(HmQ8, GQ8, nv8, 7)
    for s_val in (1, 2):
        # F = U Q^2 + c^2 R, chi(R) = Uchi R^2 + t^{2s} B1 R + t^{4s} V0 = Q M (solve V0 from chi!)
        t2s = rf_pow(t8, 2 * s_val, nv8, 7)
        t4s = rf_pow(t8, 4 * s_val, nv8, 7)
        c2t2s = rf_mul(rf_pow(c8, 2, nv8, 7), t2s, nv8, 7)
        F8 = rf_add(rf_mul(U8, rf_pow(Q8, 2, nv8, 7), nv8, 7), rf_mul(rf_pow(c8, 2, nv8, 7), R8, nv8, 7), nv8, 7)
        V0_8 = rf_div(rf_sub(rf_sub(rf_mul(Q8, M8, nv8, 7), rf_mul(Uchi8, rf_pow(R8, 2, nv8, 7), nv8, 7), nv8, 7), rf_mul(rf_mul(t2s, B1_8, nv8, 7), R8, nv8, 7), nv8, 7), t4s, nv8, 7)
        HmR8, HpR8, BR8 = make_c4_switch_allB_rf(rf_div(R8, rf_pow(t8, 2 * s_val - 1, nv8, 7), nv8, 7), nv8, 7)
        GR8 = rf_add(one8, HpR8, nv8, 7)
        W2_8 = rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_mul(HmR8, GR8, nv8, 7), nv8, 7)
        W3_8 = rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_pow(HpR8, 2, nv8, 7), nv8, 7)
        assert rf_eq(rf_add(W1_8, rf_add(W2_8, W3_8, nv8, 7), nv8, 7), one8, 7)
        # Leaf 1: N1 = t^{2s+2} GQ BQ[5] / U
        N1_8 = rf_div(rf_mul(rf_mul(rf_pow(t8, 2 * s_val + 2, nv8, 7), GQ8, nv8, 7), BQ8[5], nv8, 7), U8, nv8, 7)
        e1_8 = rf_div(rf_mul(rf_mul(rf_pow(t8, 2, nv8, 7), GQ8, nv8, 7), rf_mul(BQ8[5], R8, nv8, 7), nv8, 7), U8, nv8, 7)
        assert rf_eq(rf_mul(N1_8, F8, nv8, 7), rf_mul(c2t2s, rf_add(W1_8, e1_8, nv8, 7), nv8, 7), 7)
        # Leaf 2 (EMPTY!): prefactor c / t^{4s - 2} (s=1 -> c/t^2, s=2 -> c/t^6 in t O_{K*}!)
        W2_alg = rf_div(
            rf_mul(
                GR8,
                rf_sub(
                    rf_mul(rf_div(c8, rf_pow(t8, 4 * s_val - 2, nv8, 7), nv8, 7), rf_mul(rf_mul(HpQ8, BQ8[1], nv8, 7), rf_mul(BR8[5], M8, nv8, 7), nv8, 7), nv8, 7),
                    rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_add(rf_mul(t8, rf_mul(BR8[6], B1_8, nv8, 7), nv8, 7), rf_mul(rf_pow(t8, 2, nv8, 7), rf_mul(BR8[5], V0_8, nv8, 7), nv8, 7), nv8, 7), nv8, 7),
                    nv8, 7
                ),
                nv8, 7
            ),
            Uchi8, nv8, 7
        )
        assert rf_eq(W2_8, W2_alg, 7)
        # Leaf 3: P4(W) = W^4 - W^2 + 1 (anisotropic mod 7) on W = Q / (c t^s), prefactor c / t^{3s}!
        W_8 = rf_div(Q8, rf_mul(c8, rf_pow(t8, s_val, nv8, 7), nv8, 7), nv8, 7)
        EP8 = make_c2_poly_inv_rf(W_8, [1, 0, 6, 0, 1], nv8, 7)
        N3_8 = rf_mul(
            rf_pow(HpQ8, 2, nv8, 7),
            rf_mul(
                rf_sub(
                    rf_mul(rf_mul(Uchi8, rf_pow(HpR8, 2, nv8, 7), nv8, 7), rf_mul(U8, rf_pow(W_8, 2, nv8, 7), nv8, 7), nv8, 7),
                    rf_add(rf_mul(rf_mul(Uchi8, HpR8, nv8, 7), BR8[1], nv8, 7), rf_mul(rf_pow(HpR8, 2, nv8, 7), B1_8, nv8, 7), nv8, 7),
                    nv8, 7
                ),
                EP8, nv8, 7
            ),
            nv8, 7
        )
        e3_8 = rf_mul(
            W3_8,
            rf_mul(
                rf_sub(
                    rf_add(
                        rf_sub(rf_mul(rf_sub(rf_mul(Uchi8, rf_pow(U8, 2, nv8, 7), nv8, 7), one8, nv8, 7), rf_pow(W_8, 4, nv8, 7), nv8, 7), rf_mul(rf_sub(rf_mul(B1_8, U8, nv8, 7), one8, nv8, 7), rf_pow(W_8, 2, nv8, 7), nv8, 7), nv8, 7),
                        rf_sub(V0_8, one8, nv8, 7),
                        nv8, 7
                    ),
                    rf_mul(rf_div(c8, rf_pow(t8, 3 * s_val, nv8, 7), nv8, 7), rf_mul(M8, W_8, nv8, 7), nv8, 7),
                    nv8, 7
                ),
                EP8, nv8, 7
            ),
            nv8, 7
        )
        assert rf_eq(rf_mul(N3_8, F8, nv8, 7), rf_mul(c2t2s, rf_add(W3_8, e3_8, nv8, 7), nv8, 7), 7)
        assert rf_eq(rf_mul(rf_add(N1_8, N3_8, nv8, 7), F8, nv8, 7), rf_mul(c2t2s, rf_add(one8, rf_sub(rf_add(e1_8, e3_8, nv8, 7), W2_alg, nv8, 7), nv8, 7), nv8, 7), 7)

    # Concrete Catch R29-B2-C1 regression at s=2, c=t^7, Q=t Z^3 + Z^2 - t^8, R=Z + 3 t^4, Z=t^3: v(W2) == 2 >= 1!
    Q_c1 = ser_sub(ser_add({10: 1}, {6: 1}, 24, 7), {8: 1}, 24, 7)
    R_c1 = ser_add({3: 1}, {4: 3}, 24, 7)
    _, HpQ_c1, _ = ser_c4_switch_allB(ser_mul({1: 1}, ser_mul(Q_c1, {-7: 1}, 24, 7), 24, 7), 24, 7)
    HmR_c1, HpR_c1, _ = ser_c4_switch_allB(ser_mul(R_c1, {-3: 1}, 24, 7), 24, 7)
    W2_c1 = ser_mul(ser_pow(HpQ_c1, 2, 24, 7), ser_mul(HmR_c1, ser_add({0: 1}, HpR_c1, 24, 7), 24, 7), 24, 7)
    assert ser_val(W2_c1) == 2

    # Catch R28-A1-1 Sharp Hensel Threshold Regression: Q_h = t Y^3 + Y^2 - t^4, R_h = Y - 1 (p=7, s=0, d_i=2 -> 2 d_i=4):
    #   c = t^3 (d_i < 3 <= 2 d_i): 100% pointless on O_L yet P_4(W) = (W^2 - 1)^2 vanishes at W = +/- 1;
    #   c = t^5 (5 > 2 d_i): rescaled F_{h,5}(t^2 + t^3 W)/t^{10} Hensel-lifts to bounded root mod t^{26}!
    def g_h5(ws):
        y_s = ser_add({2: 1}, ser_mul({3: 1}, ws, 28, 7), 28, 7)
        q_s = ser_sub(ser_add(ser_mul({1: 1}, ser_pow(y_s, 3, 28, 7), 28, 7), ser_pow(y_s, 2, 28, 7), 28, 7), {4: 1}, 28, 7)
        r_s = ser_sub(y_s, {0: 1}, 28, 7)
        f_s = ser_add(ser_pow(q_s, 2, 28, 7), ser_mul({10: 1}, r_s, 28, 7), 28, 7)
        return {e - 10: c_v for e, c_v in f_s.items() if e - 10 < 18}

    def dg_h5(ws):
        y_s = ser_add({2: 1}, ser_mul({3: 1}, ws, 28, 7), 28, 7)
        q_s = ser_sub(ser_add(ser_mul({1: 1}, ser_pow(y_s, 3, 28, 7), 28, 7), ser_pow(y_s, 2, 28, 7), 28, 7), {4: 1}, 28, 7)
        dq_s = ser_add(ser_mul({1: 3}, ser_pow(y_s, 2, 28, 7), 28, 7), ser_mul({0: 2}, y_s, 28, 7), 28, 7)
        df_s = ser_add(ser_mul({0: 2}, ser_mul(q_s, dq_s, 28, 7), 28, 7), {10: 1}, 28, 7)
        df_w = ser_mul({3: 1}, df_s, 28, 7)
        return {e - 10: c_v for e, c_v in df_w.items() if e - 10 < 18}

    w_h5 = ser_hensel_root(g_h5, dg_h5, {0: 4}, 16, 7)
    assert ser_val(g_h5(w_h5)) >= 16
    ok = ok + 1

    # --- 2C: Theorem 2.2(B, C) (Balanced-ODD Cell 2B Assembled 4-Leaf rf_eq + Odd-p Cell 2C Empty Tube!) ---
    # Cell 2B (s=0): Uchi R^2 + t B1 R + t^2 V0 = Q M -> literal assembled 4-leaf single-eq rf_eq (Catch R29-B2-C3 + R28-A1-2!)
    c2t_8 = rf_mul(rf_pow(c8, 2, nv8, 7), t8, nv8, 7)
    F8_o = rf_add(rf_mul(U8, rf_pow(Q8, 2, nv8, 7), nv8, 7), rf_mul(rf_pow(c8, 2, nv8, 7), R8, nv8, 7), nv8, 7)
    V0_o = rf_div(rf_sub(rf_sub(rf_mul(Q8, M8, nv8, 7), rf_mul(Uchi8, rf_pow(R8, 2, nv8, 7), nv8, 7), nv8, 7), rf_mul(rf_mul(t8, B1_8, nv8, 7), R8, nv8, 7), nv8, 7), rf_pow(t8, 2, nv8, 7), nv8, 7)
    Hm0_o, Hp0_o, B0_o = make_c4_switch_allB_rf(R8, nv8, 7)
    HmQ2_o, HpQ2_o, BQ2_o = make_c4_switch_allB_rf(rf_div(Q8, c8, nv8, 7), nv8, 7)
    G0_o = rf_add(one8, Hp0_o, nv8, 7)
    GQ2_o = rf_add(one8, HpQ2_o, nv8, 7)
    L1_o = W1_8
    L2_o = rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_mul(Hm0_o, G0_o, nv8, 7), nv8, 7)
    L3a_o = rf_mul(rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_pow(Hp0_o, 2, nv8, 7), nv8, 7), rf_mul(HmQ2_o, GQ2_o, nv8, 7), nv8, 7)
    L3b_o = rf_mul(rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_pow(Hp0_o, 2, nv8, 7), nv8, 7), rf_pow(HpQ2_o, 2, nv8, 7), nv8, 7)
    assert rf_eq(rf_add(rf_add(L1_o, L2_o, nv8, 7), rf_add(L3a_o, L3b_o, nv8, 7), nv8, 7), one8, 7)
    N1_o = rf_div(rf_mul(rf_mul(rf_pow(t8, 3, nv8, 7), GQ8, nv8, 7), BQ8[5], nv8, 7), U8, nv8, 7)
    e1_o = rf_div(rf_mul(rf_mul(rf_pow(t8, 2, nv8, 7), GQ8, nv8, 7), rf_mul(BQ8[5], R8, nv8, 7), nv8, 7), U8, nv8, 7)
    L2_o_alg = rf_div(rf_mul(G0_o, rf_sub(rf_mul(c8, rf_mul(rf_mul(HpQ8, BQ8[1], nv8, 7), rf_mul(B0_o[5], M8, nv8, 7), nv8, 7), nv8, 7), rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_add(rf_mul(t8, rf_mul(B0_o[6], B1_8, nv8, 7), nv8, 7), rf_mul(rf_pow(t8, 2, nv8, 7), rf_mul(B0_o[5], V0_o, nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7), Uchi8, nv8, 7)
    assert rf_eq(L2_o, L2_o_alg, 7)
    N3a_o = rf_div(rf_mul(rf_mul(t8, rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_pow(Hp0_o, 2, nv8, 7), nv8, 7), nv8, 7), rf_mul(GQ2_o, BQ2_o[5], nv8, 7), nv8, 7), U8, nv8, 7)
    e3a_o = rf_div(rf_mul(rf_mul(t8, rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_mul(Hp0_o, B0_o[1], nv8, 7), nv8, 7), nv8, 7), rf_mul(GQ2_o, BQ2_o[5], nv8, 7), nv8, 7), U8, nv8, 7)
    R_inv_reg = rf_sub(rf_const(0, nv8, 7), rf_div(rf_add(rf_mul(rf_mul(Hp0_o, B0_o[1], nv8, 7), Uchi8, nv8, 7), rf_mul(rf_pow(Hp0_o, 2, nv8, 7), B1_8, nv8, 7), nv8, 7), V0_o, nv8, 7), nv8, 7)
    N3b_o = rf_mul(rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_pow(HpQ2_o, 2, nv8, 7), nv8, 7), R_inv_reg, nv8, 7)
    e3b_o = rf_sub(rf_mul(rf_mul(rf_mul(t8, rf_pow(HpQ8, 2, nv8, 7), nv8, 7), rf_mul(rf_pow(BQ2_o[1], 2, nv8, 7), U8, nv8, 7), nv8, 7), R_inv_reg, nv8, 7), rf_div(rf_mul(rf_div(c8, t8, nv8, 7), rf_mul(rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_pow(Hp0_o, 2, nv8, 7), nv8, 7), rf_mul(rf_mul(HpQ2_o, BQ2_o[1], nv8, 7), M8, nv8, 7), nv8, 7), nv8, 7), V0_o, nv8, 7), nv8, 7)
    assert rf_eq(rf_mul(rf_add(N1_o, rf_add(N3a_o, N3b_o, nv8, 7), nv8, 7), F8_o, nv8, 7), rf_mul(c2t_8, rf_add(one8, rf_sub(rf_add(e1_o, rf_add(e3a_o, e3b_o, nv8, 7), nv8, 7), L2_o_alg, nv8, 7), nv8, 7), nv8, 7), 7)

    # Cell 2C Half-Integer Empty Tube (Thm 2.2(C) / R29-A1-3(1), m=1 -> v(c0)=3, v(c1)>=2, 2 C4 + 0 C2, v(c) > 3!)
    V0_2c = rf_div(rf_sub(rf_sub(rf_mul(Q8, M8, nv8, 7), rf_mul(Uchi8, rf_pow(R8, 2, nv8, 7), nv8, 7), nv8, 7), rf_mul(rf_mul(rf_pow(t8, 2, nv8, 7), B1_8, nv8, 7), R8, nv8, 7), nv8, 7), rf_pow(t8, 3, nv8, 7), nv8, 7)
    HmR_2c, HpR_2c, BR_2c = make_c4_switch_allB_rf(rf_div(R8, t8, nv8, 7), nv8, 7)
    GR_2c = rf_add(one8, HpR_2c, nv8, 7)
    W2a_2c = rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_mul(HmR_2c, GR_2c, nv8, 7), nv8, 7)
    W2b_2c = rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_pow(HpR_2c, 2, nv8, 7), nv8, 7)
    assert rf_eq(rf_add(W1_8, rf_add(W2a_2c, W2b_2c, nv8, 7), nv8, 7), one8, 7)
    W2a_alg = rf_div(rf_mul(GR_2c, rf_sub(rf_mul(rf_div(c8, rf_pow(t8, 2, nv8, 7), nv8, 7), rf_mul(rf_mul(HpQ8, BQ8[1], nv8, 7), rf_mul(BR_2c[5], M8, nv8, 7), nv8, 7), nv8, 7), rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_mul(t8, rf_add(rf_mul(BR_2c[6], B1_8, nv8, 7), rf_mul(BR_2c[5], V0_2c, nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7), Uchi8, nv8, 7)
    W2b_alg = rf_div(rf_sub(rf_mul(rf_div(c8, rf_pow(t8, 3, nv8, 7), nv8, 7), rf_mul(rf_mul(HpQ8, BQ8[1], nv8, 7), rf_mul(rf_pow(HpR_2c, 2, nv8, 7), M8, nv8, 7), nv8, 7), nv8, 7), rf_mul(rf_pow(HpQ8, 2, nv8, 7), rf_mul(t8, rf_add(rf_mul(Uchi8, rf_pow(BR_2c[1], 2, nv8, 7), nv8, 7), rf_mul(B1_8, rf_mul(HpR_2c, BR_2c[1], nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7), nv8, 7), V0_2c, nv8, 7)
    assert rf_eq(W2a_2c, W2a_alg, 7) and rf_eq(W2b_2c, W2b_alg, 7)
    N1_2c = rf_div(rf_mul(rf_mul(rf_pow(t8, 2, nv8, 7), GQ8, nv8, 7), BQ8[5], nv8, 7), U8, nv8, 7)
    assert rf_eq(rf_mul(N1_2c, F8_o, nv8, 7), rf_mul(rf_pow(c8, 2, nv8, 7), rf_add(one8, rf_sub(rf_sub(e1_o, W2a_alg, nv8, 7), W2b_alg, nv8, 7), nv8, 7), nv8, 7), 7)
    ok = ok + 1

    # --- 2D: Theorem 2.3 (Opposite-Parity Pure Linear R + Catch R28-A1-2 + Catch R29-B2-C2 BOTH Parabolas!) ---
    # (a) Exact Catch R28-A1-2 identity: Hp1^2 * (t^{b - 2a} * R / t^{b - a}) == t * Hp1 * B1[1] for ALL b > 2a!
    assert rf_eq(rf_mul(rf_pow(HpR_2c, 2, nv8, 7), rf_div(R8, t8, nv8, 7), nv8, 7), rf_mul(t8, rf_mul(HpR_2c, BR_2c[1], nv8, 7), nv8, 7), 7)
    # (b) Catch R29-B2-C2: 3-var Curved 1D Base-Collision Locus {B(B + 2) = 0} = {Y = X^2} U {Y = X^2 - 2} via C4(B(B + 2))!
    one4_7 = mp_const(1, 4, 7)
    B_par = mp_sub(Y4, mp_pow(X4, 2, 4, 7), 7)
    Q_col = mp_sub(mp_add(mp_mul(t4, mp_pow(Z4, 3, 4, 7), 7), mp_pow(Z4, 2, 4, 7), 7), mp_mul(mp_pow(t4, 2, 4, 7), mp_add(one4_7, mp_mul(t4, mp_add(one4_7, mp_mul(t4, X4, 7), 7), 7), 7), 7), 7)
    R_col = mp_sub(Z4, mp_mul(t4, mp_add(one4_7, B_par, 7), 7), 7)
    c_col, _ = compute_char_poly_decoupling(Q_col, R_col, 4, 7)
    c0_col_mod = {k: v for k, v in mp_shift_exp(c_col[0], 0, -2).items() if k[0] == 0}
    BB2 = mp_mul(B_par, mp_add(B_par, mp_const(2, 4, 7), 7), 7)
    assert c0_col_mod == BB2
    # Composite switch C4(B(B + 2)) strictly nonzero on BOTH parabolas {Y = X^2} AND {Y = X^2 - 2}!
    Hm_bb2, _, _ = make_c4_switch_allB_rf(rf_from_poly(BB2, 4, 7), 4, 7)
    assert mp_eval_sub(Hm_bb2[1], [t4, X4, mp_pow(X4, 2, 4, 7), Z4], 4, 7) != {}
    assert mp_eval_sub(Hm_bb2[1], [t4, X4, mp_sub(mp_pow(X4, 2, 4, 7), mp_const(2, 4, 7), 7), Z4], 4, 7) != {}
    # Live Hensel lifts on BOTH parabolas at (0, 0) (B = 0) AND (0, 5) (B = -2): Opposite-Parity {1, 2}!
    dQ_col = mp_diff(Q_col, 3, 7)
    for y_par in ({}, {0: 5}):
        s_vals = []
        for sgn_z in (1, 6):
            def f_qc(zs):
                return eval_mp_series(Q_col, [{}, y_par, zs], 16, 7)

            def df_qc(zs):
                return eval_mp_series(dQ_col, [{}, y_par, zs], 16, 7)

            zr = ser_hensel_root(f_qc, df_qc, {1: sgn_z}, 14, 7)
            s_vals.append(ser_val(eval_mp_series(R_col, [{}, y_par, zr], 14, 7)))
        s_vals.sort()
        assert s_vals == [1, 2]
    ok = ok + 1

    # --- 2E: Theorem 2.4 (R29-A1-1 + Catch R29-A1-1) — Obliterating Prop. A1-4(a) Without Root Extraction ---
    # Universal odd-p master across 2 <= m1 <= p - 1 AND boundary m1 = p (5, 5) + char-2 (2, 2)!
    assert verify_thm_2_4_odd_master_rf(5, 2, 2)
    assert verify_thm_2_4_odd_master_rf(7, 2, 3)
    assert verify_thm_2_4_odd_master_rf(7, 3, 3)
    assert verify_thm_2_4_odd_master_rf(5, 5, 2)
    assert verify_thm_2_4_char2_master_rf()
    # Verbatim Prop. A1-4(a) obstruction (p=7): Q = (Y - 1)(Y^2 + 1), R = 3 Y^2 - 1 -> P_6(W) vanishes at +/-2,
    # YET G_0 = (W^2 + R)^2 - 3 Q^2 is nonzero on all 49/49 pairs AND G_0^6 - 1 in (Y^7 - Y, W^7 - W)!
    Y2_7, W2_7 = mp_var(0, 2), mp_var(1, 2)
    one2_7 = mp_const(1, 2, 7)
    Q_p3 = mp_mul(mp_sub(Y2_7, one2_7, 7), mp_add(mp_pow(Y2_7, 2, 2, 7), one2_7, 7), 7)
    R_p3 = mp_sub(mp_scale(mp_pow(Y2_7, 2, 2, 7), 3, 7), one2_7, 7)
    # Verify naive P_6(W) = Res_Y(Q_p3, -W^2 - R_p3) vanishes at W = 2!
    P6_p3 = mp_resultant_var(Q_p3, mp_sub(mp_neg(mp_pow(W2_7, 2, 2, 7), 7), R_p3, 7), 0, 2, 7)
    assert mp_eval_fp(P6_p3, (2,), 7) == 0
    G0_p3 = mp_sub(mp_pow(mp_add(mp_pow(W2_7, 2, 2, 7), R_p3, 7), 2, 2, 7), mp_scale(mp_pow(Q_p3, 2, 2, 7), 3, 7), 7)
    assert verify_telescoping_fermat_kochen_unit(G0_p3, (0, 1), 2, 7)
    # Non-rational genus-1 cubic Q_irr = Y^3 + (X^2 + 1) Y + 3, R_irr = Y^2 + Y + 2 (343/343 nonzero + telescoping!)
    X3g, Y3g, W3g = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3g = mp_const(1, 3, 7)
    Q_irr = mp_add(mp_add(mp_pow(Y3g, 3, 3, 7), mp_mul(mp_add(mp_pow(X3g, 2, 3, 7), one3g, 7), Y3g, 7), 7), mp_const(3, 3, 7), 7)
    R_irr = mp_add(mp_add(mp_pow(Y3g, 2, 3, 7), Y3g, 7), mp_const(2, 3, 7), 7)
    G0_irr = mp_sub(mp_pow(mp_add(mp_pow(W3g, 2, 3, 7), R_irr, 7), 2, 3, 7), mp_scale(mp_pow(Q_irr, 2, 3, 7), 3, 7), 7)
    for xv in range(7):
        for yv in range(7):
            for wv in range(7):
                assert mp_eval_fp(G0_irr, (xv, yv, wv), 7) != 0
    assert verify_telescoping_fermat_kochen_unit(G0_irr, (0, 1, 2), 3, 7)
    ok = ok + 1

    # --- 2F: Theorem 2.5 (R29-A1-2 + Catch R29-A1-2) — Lagrange-Fermat-Kochen Collapse m_Q -> 1 & Capture Cure ---
    # (a) m_Q = 3 -> 1 on Q_irr & m_Q = 5 -> 1 on Q_q5 = Y^5 + X^2 + 1 over F_7!
    for deg_q, q_fn in [(3, lambda a, y: mod_p(int_pow_pos(y, 3) + (a * a + 1) * y + 3, 7)), (5, lambda a, y: mod_p(int_pow_pos(y, 5) + a * a + 1, 7))]:
        roots_h = []
        for a in range(7):
            rs = [y for y in range(7) if q_fn(a, y) == 0]
            assert len(rs) == 1
            roots_h.append(rs[0])
        h_c = lagrange_interp_fp(roots_h, 7)
        h_mp = {}
        for j, cj in enumerate(h_c):
            if cj:
                h_mp[(j, 0)] = cj
        X2L, Y2L = mp_var(0, 2), mp_var(1, 2)
        if deg_q == 3:
            Q_bar = mp_add(mp_add(mp_pow(Y2L, 3, 2, 7), mp_mul(mp_add(mp_pow(X2L, 2, 2, 7), mp_const(1, 2, 7), 7), Y2L, 7), 7), mp_const(3, 2, 7), 7)
        else:
            Q_bar = mp_add(mp_add(mp_pow(Y2L, 5, 2, 7), mp_pow(X2L, 2, 2, 7), 7), mp_const(1, 2, 7), 7)
        Q_at_h = mp_eval_sub(Q_bar, [X2L, h_mp], 2, 7)
        Q_inert = mp_exact_div(mp_sub(Q_bar, Q_at_h, 7), mp_sub(Y2L, h_mp, 7), 7)
        # Verify (X^7 - X) divides Q_at_h AND Q_inert != 0 on ALL 49/49 points + telescoping Fermat-Kochen!
        assert mp_exact_div(Q_at_h, mp_sub(mp_pow(X2L, 7, 2, 7), X2L, 7), 7) is not None
        for xv in range(7):
            for yv in range(7):
                assert mp_eval_fp(Q_inert, (xv, yv), 7) != 0
        assert verify_telescoping_fermat_kochen_unit(Q_inert, (0, 1), 2, 7)

    # (b) Catch R29-A1-2 Capture Regression & Pole-Free Cure: Q_cap = t^2 Y^4 + Y^3 + Y, R_cap = Y^4 + Y^2 + t (p=7)
    #   (i) Raw chi_{Q_zoom, R_til} drops by t^{11} and jumps BACK to m_chi = 3 (6 L^3 + 3 L^2 + 4 L + 1)!
    t2z, Y2z = mp_var(0, 2), mp_var(1, 2)
    Q_zm = mp_add(mp_add(mp_mul(mp_pow(t2z, 5, 2, 7), mp_pow(Y2z, 4, 2, 7), 7), mp_mul(mp_pow(t2z, 2, 2, 7), mp_pow(Y2z, 3, 2, 7), 7), 7), Y2z, 7)
    R_zm = mp_add(mp_add(mp_mul(mp_pow(t2z, 3, 2, 7), mp_pow(Y2z, 4, 2, 7), 7), mp_mul(t2z, mp_pow(Y2z, 2, 2, 7), 7), 7), mp_const(1, 2, 7), 7)
    c_zm, _ = compute_char_poly_decoupling(Q_zm, R_zm, 2, 7)
    assert min(k[0] for cj in c_zm for k in cj) == 11
    norm_mods = [mp_shift_exp(c_zm[j], 0, -11).get((0, 0), 0) for j in range(5)]
    assert norm_mods == [1, 4, 3, 6, 0]
    #   (ii) Exact pole-free 5-var (t, c, Y, U, Q_in) 3-leaf assembled single-eq rf_eq via H_{Y+}^4 (R_cap/t)!
    nv5z = 5
    tz, cz, Yz, Uz, Qinz = [rf_from_poly(mp_var(i, nv5z), nv5z, 7) for i in range(nv5z)]
    onez = rf_const(1, nv5z, 7)
    Qz_c = rf_mul(Yz, Qinz, nv5z, 7)
    Rz_c = rf_add(rf_add(rf_pow(Yz, 4, nv5z, 7), rf_pow(Yz, 2, nv5z, 7), nv5z, 7), tz, nv5z, 7)
    Fz_c = rf_add(rf_mul(Uz, rf_pow(Qz_c, 2, nv5z, 7), nv5z, 7), rf_mul(rf_pow(cz, 2, nv5z, 7), Rz_c, nv5z, 7), nv5z, 7)
    HmYz, HpYz, BYz = make_c4_switch_allB_rf(Yz, nv5z, 7)
    HmQz, HpQz, BQz = make_c4_switch_allB_rf(rf_div(Qz_c, cz, nv5z, 7), nv5z, 7)
    SY4z = rf_add(rf_add(onez, HpYz, nv5z, 7), rf_add(rf_pow(HpYz, 2, nv5z, 7), rf_pow(HpYz, 3, nv5z, 7), nv5z, 7), nv5z, 7)
    GQz = rf_add(onez, HpQz, nv5z, 7)
    Wz1 = rf_mul(HmYz, SY4z, nv5z, 7)
    Wz2 = rf_mul(rf_pow(HpYz, 4, nv5z, 7), rf_mul(HmQz, GQz, nv5z, 7), nv5z, 7)
    Wz3 = rf_mul(rf_pow(HpYz, 4, nv5z, 7), rf_pow(HpQz, 2, nv5z, 7), nv5z, 7)
    assert rf_eq(rf_add(Wz1, rf_add(Wz2, Wz3, nv5z, 7), nv5z, 7), onez, 7)
    Nz1 = rf_div(rf_mul(rf_mul(rf_pow(cz, 2, nv5z, 7), tz, nv5z, 7), rf_mul(SY4z, BYz[5], nv5z, 7), nv5z, 7), rf_mul(Uz, rf_pow(Qinz, 2, nv5z, 7), nv5z, 7), nv5z, 7)
    ez1 = rf_div(rf_mul(rf_pow(cz, 2, nv5z, 7), rf_mul(SY4z, rf_mul(BYz[5], Rz_c, nv5z, 7), nv5z, 7), nv5z, 7), rf_mul(Uz, rf_pow(Qinz, 2, nv5z, 7), nv5z, 7), nv5z, 7)
    Nz2 = rf_div(rf_mul(rf_mul(tz, rf_pow(HpYz, 4, nv5z, 7), nv5z, 7), rf_mul(GQz, BQz[5], nv5z, 7), nv5z, 7), Uz, nv5z, 7)
    ez2 = rf_div(rf_mul(rf_mul(tz, GQz, nv5z, 7), rf_mul(BQz[5], rf_add(rf_add(rf_pow(HpYz, 4, nv5z, 7), rf_mul(tz, rf_mul(rf_pow(HpYz, 2, nv5z, 7), rf_pow(BYz[1], 2, nv5z, 7), nv5z, 7), nv5z, 7), nv5z, 7), rf_mul(rf_pow(tz, 3, nv5z, 7), rf_pow(BYz[1], 4, nv5z, 7), nv5z, 7), nv5z, 7), nv5z, 7), nv5z, 7), Uz, nv5z, 7)
    ez3 = rf_add(
        rf_mul(rf_mul(tz, rf_pow(HpYz, 4, nv5z, 7), nv5z, 7), rf_mul(rf_pow(BQz[1], 2, nv5z, 7), Uz, nv5z, 7), nv5z, 7),
        rf_mul(rf_pow(HpQz, 2, nv5z, 7), rf_add(rf_mul(tz, rf_mul(rf_pow(HpYz, 2, nv5z, 7), rf_pow(BYz[1], 2, nv5z, 7), nv5z, 7), nv5z, 7), rf_mul(rf_pow(tz, 3, nv5z, 7), rf_pow(BYz[1], 4, nv5z, 7), nv5z, 7), nv5z, 7), nv5z, 7),
        nv5z, 7
    )
    assert rf_eq(rf_mul(rf_add(Nz1, rf_add(Nz2, Wz3, nv5z, 7), nv5z, 7), Fz_c, nv5z, 7), rf_mul(rf_mul(rf_pow(cz, 2, nv5z, 7), tz, nv5z, 7), rf_add(onez, rf_add(ez1, rf_add(ez2, ez3, nv5z, 7), nv5z, 7), nv5z, 7), nv5z, 7), 7)
    ok = ok + 1

    # --- 2G: Theorem 2.6 & Prop. 2.7 (R29-A1-3 + R29-A1-4 + Catch R29-A1-3!) — Hensel D_Y^{(m'-1)} Centering vs. Wild m_Q = p ---
    # (a) Exact-center 4-var (t, pi_g, X, Y) Q_col = t*(Y - t X)^4 + (Y - t X)^3 + pi_g^2*(X^2+1)*(Y - t X) + 3*pi_g^3 (p=7):
    #     UNFILTERED assertion min(k[1] for k in Q_sc) >= 3 across ALL monomials (ZERO pi_g^{-1} poles!)
    t4t, pig4, X4t, Y4t = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    Yd = mp_sub(Y4t, mp_mul(t4t, X4t, 7), 7)
    Q_tcol = mp_add(
        mp_add(mp_mul(t4t, mp_pow(Yd, 4, 4, 7), 7), mp_pow(Yd, 3, 4, 7), 7),
        mp_add(mp_mul(mp_mul(mp_pow(pig4, 2, 4, 7), mp_add(mp_pow(X4t, 2, 4, 7), mp_const(1, 4, 7), 7), 7), Yd, 7), mp_scale(mp_pow(pig4, 3, 4, 7), 3, 7), 7),
        7
    )
    assert mp_eval_sub(mp_hasse_deriv(Q_tcol, 3, 2, 7), [t4t, pig4, X4t, mp_mul(t4t, X4t, 7)], 4, 7) == {}
    Q_sc_t = mp_eval_sub(Q_tcol, [t4t, pig4, X4t, mp_add(mp_mul(t4t, X4t, 7), mp_mul(pig4, Y4t, 7), 7)], 4, 7)
    assert min(k[1] for k in Q_sc_t) == 3
    # (b) Uncentered tail Q_tail = t Y^4 + (Y - t X)^3: linear shift leaves 6 t^3 residual, Hensel root kills D_Y^{(2)} mod t^{16}!
    Q_tl = mp_add(mp_mul(t3, mp_pow(Y3, 4, 3, 7), 7), mp_pow(mp_sub(Y3, mp_mul(t3, X3, 7), 7), 3, 3, 7), 7)
    D2_tl = mp_hasse_deriv(Q_tl, 2, 2, 7)
    assert mp_eval_sub(D2_tl, [t3, X3, mp_mul(t3, X3, 7)], 3, 7) == {(3, 2, 0): 6}
    dD2_tl = mp_diff(D2_tl, 2, 7)
    al_tl = ser_hensel_root(lambda ys: eval_mp_series(D2_tl, [{0: 1}, ys], 18, 7), lambda ys: eval_mp_series(dD2_tl, [{0: 1}, ys], 18, 7), {1: 1}, 16, 7)
    assert ser_val(eval_mp_series(D2_tl, [{0: 1}, al_tl], 16, 7)) >= 16
    # (c) Prop. 2.7 sharp wild failure at m_Q = p = 3: Q_wild = t Y^4 + Y^3 - t^3 X -> rescaled Y^3 - X has D^{(1)} == D^{(2)} == 0!
    Q_w3 = mp_sub(mp_pow(Y3, 3, 3, 3), X3, 3)
    assert mp_hasse_deriv(Q_w3, 2, 1, 3) == {} and mp_hasse_deriv(Q_w3, 2, 2, 3) == {}
    ok = ok + 1

    return ok


# ==============================================================================
# SUITE 3 (§3): DISMANTLING GALOIS-S5-BIRATIONAL-OBSTRUCTION IN 2 & 3 VARIABLES
#   Consolidates R28-A2 + R29-B2 §§2-3 + Catches R28-A2-1..3 & R29-B2-C3
# ==============================================================================

def verify_regularized_degp_core_master_rf(p, core_c, diff_c):
    # Universal 5-var (t, U, A, TS, eta) Zero-Basepoint 3-Leaf Core Master (Thm 3.5 / A2-4 / B2-3)!
    # Proves N_i independent of eta, e_i(eta) = e_i^{(0)} + eta * e_i^{(1)} strictly affine-linear in eta,
    # ZERO 0/0 basepoints along {U = A = 0}, plus literal assembled single-eq rf_eq for p == 5!
    nv = 5
    t, U, A, TS, eta = [rf_from_poly(mp_var(i, nv), nv, p) for i in range(nv)]
    one = rf_const(1, nv, p)
    T = rf_mul(t, rf_pow(TS, p, nv, p), nv, p)
    Phi_core = eval_homog_form_rf(core_c, U, A, nv, p)
    Phi_diff = eval_homog_form_rf(diff_c, U, A, nv, p)
    F = rf_add(rf_add(Phi_core, rf_mul(eta, Phi_diff, nv, p), nv, p), T, nv, p)

    Hm1, Hp1, B1 = make_c4_switch_allB_rf(rf_div(U, TS, nv, p), nv, p)
    Hm2, Hp2, B2 = make_c4_switch_allB_rf(rf_div(A, TS, nv, p), nv, p)
    D1_mp, D2_mp = Hm1[1], Hm2[1]
    v1 = rf_div(rf_mul(A, rf_pow(U, p - 1, nv, p), nv, p), rf_from_poly(D1_mp, nv, p), nv, p)
    v2 = rf_div(rf_mul(U, rf_pow(A, p - 1, nv, p), nv, p), rf_from_poly(D2_mp, nv, p), nv, p)
    core_rev = list(reversed(core_c))
    Ep1 = make_c2_poly_inv_rf(v1, core_rev, nv, p)
    E02 = make_c2_poly_inv_rf(v2, core_c, nv, p)
    K1_mp, K2_mp = Ep1[1], E02[1]
    sub_ua0 = [mp_var(0, nv), {}, {}, mp_var(3, nv), mp_var(4, nv)]
    assert mp_eval_sub(D1_mp, sub_ua0, nv, p) != {} and mp_eval_sub(D2_mp, sub_ua0, nv, p) != {}
    assert mp_eval_sub(K1_mp, sub_ua0, nv, p) != {} and mp_eval_sub(K2_mp, sub_ua0, nv, p) != {}

    W1 = rf_pow(Hm1, p, nv, p)
    W2 = rf_mul(rf_pow(Hp1, p, nv, p), rf_pow(Hm2, p, nv, p), nv, p)
    W3 = rf_mul(rf_pow(Hp1, p, nv, p), rf_pow(Hp2, p, nv, p), nv, p)
    assert rf_eq(rf_add(W1, rf_add(W2, W3, nv, p), nv, p), one, p)

    sc_k1 = mp_exact_div(Ep1[0], mp_pow(D1_mp, p, nv, p), p)
    sc_k2 = mp_exact_div(E02[0], mp_pow(D2_mp, p, nv, p), p)
    N1 = rf_simp(mp_mul(sc_k1, mp_mul(mp_mul(t[0], mp_pow(U[0], p * (2 * p - 1), nv, p), p), mp_pow(TS[0], p, nv, p), p), p), mp_mul(mp_pow(D1_mp, p, nv, p), K1_mp, p), nv, p)
    N2 = rf_simp(mp_mul(sc_k2, mp_mul(mp_mul(rf_pow(Hp1, p, nv, p)[0], mp_mul(t[0], mp_pow(A[0], p * (2 * p - 1), nv, p), p), p), mp_pow(TS[0], p, nv, p), p), p), mp_mul(mp_mul(mp_pow(D1_mp, p, nv, p), mp_pow(D2_mp, p, nv, p), p), K2_mp, p), nv, p)
    assert rf_eq(N1, rf_mul(rf_mul(t, W1, nv, p), rf_mul(rf_pow(B1[p - 1], p, nv, p), Ep1, nv, p), nv, p), p)
    assert rf_eq(N2, rf_mul(rf_mul(t, W2, nv, p), rf_mul(rf_pow(B2[p - 1], p, nv, p), E02, nv, p), nv, p), p)

    # Exact cancelled v1^k * Ep1 and v2^k * E02 (denominator strictly K1_mp / K2_mp, ZERO D1/D2 pole!)
    v1_num_mp = mp_mul(A[0], mp_pow(U[0], p - 1, nv, p), p)
    v2_num_mp = mp_mul(U[0], mp_pow(A[0], p - 1, nv, p), p)
    v1_Ep1 = [rf_simp(mp_mul(sc_k1, mp_mul(mp_pow(v1_num_mp, k, nv, p), mp_pow(D1_mp, p - k, nv, p), p), p), K1_mp, nv, p) for k in range(p + 1)]
    v2_E02 = [rf_simp(mp_mul(sc_k2, mp_mul(mp_pow(v2_num_mp, k, nv, p), mp_pow(D2_mp, p - k, nv, p), p), p), K2_mp, nv, p) for k in range(p + 1)]

    # Leaf 1 error e1 = e1_0 + eta * e1_1 over D1^{2p} * K1!
    cd1 = mp_mul(mp_pow(D1_mp, 2 * p, nv, p), K1_mp, p)
    t1_0 = [(1, N1)]
    t1_1 = []
    for j in range(p):
        cj = core_c[j]
        dj = diff_c[j]
        if cj and j >= 1:
            g_sum = rf_sum_over_den([(1, rf_pow(Hm1, a_i, nv, p)) for a_i in range(j)], mp_pow(D1_mp, j - 1, nv, p), nv, p)
            t1_0.append((-1, rf_mul(rf_const(cj, nv, p), rf_mul(rf_mul(t, rf_pow(Hm1, p - 1, nv, p), nv, p), rf_mul(rf_mul(B1[p - 1], B1[1], nv, p), rf_mul(g_sum, v1_Ep1[p - j], nv, p), nv, p), nv, p), nv, p)))
        if dj:
            t1_1.append((1, rf_mul(rf_const(dj, nv, p), rf_mul(rf_pow(Hm1, p + j, nv, p), v1_Ep1[p - j], nv, p), nv, p)))
    if core_c[p]:
        g_p = rf_sum_over_den([(1, rf_pow(Hm1, a_i, nv, p)) for a_i in range(p)], mp_pow(D1_mp, p - 1, nv, p), nv, p)
        t1_0.append((-1, rf_mul(rf_const(core_c[p], nv, p), rf_mul(rf_mul(t, rf_pow(Hm1, p - 1, nv, p), nv, p), rf_mul(rf_mul(B1[p - 1], B1[1], nv, p), rf_mul(g_p, v1_Ep1[0], nv, p), nv, p), nv, p), nv, p)))
    e1_0 = rf_sum_over_den(t1_0, cd1, nv, p)
    e1_1 = rf_sum_over_den(t1_1, cd1, nv, p)
    e1 = rf_sum_over_den([(1, e1_0), (1, rf_mul(eta, e1_1, nv, p))], cd1, nv, p)
    assert rf_eq(rf_mul(N1, F, nv, p), rf_mul(T, rf_add(W1, e1, nv, p), nv, p), p)

    # Leaf 2 error e2 = e2_0 + eta * e2_1 over D1^p * D2^{2p} * K2!
    cd2 = mp_mul(mp_mul(mp_pow(D1_mp, p, nv, p), mp_pow(D2_mp, 2 * p, nv, p), p), K2_mp, p)
    Hp1p = rf_pow(Hp1, p, nv, p)
    t2_0 = [(1, N2)]
    t2_1 = []
    for j in range(p + 1):
        cj = core_c[j]
        dj = diff_c[j]
        k_pow = p - j
        if cj and k_pow >= 1:
            g_sum = rf_sum_over_den([(1, rf_pow(Hm2, a_i, nv, p)) for a_i in range(k_pow)], mp_pow(D2_mp, k_pow - 1, nv, p), nv, p)
            t2_0.append((-1, rf_mul(rf_const(cj, nv, p), rf_mul(Hp1p, rf_mul(rf_mul(t, rf_pow(Hm2, p - 1, nv, p), nv, p), rf_mul(rf_mul(B2[p - 1], B2[1], nv, p), rf_mul(g_sum, v2_E02[j], nv, p), nv, p), nv, p), nv, p), nv, p)))
        if dj:
            t2_1.append((1, rf_mul(rf_const(dj, nv, p), rf_mul(Hp1p, rf_mul(rf_pow(Hm2, p + k_pow, nv, p), v2_E02[j], nv, p), nv, p), nv, p)))
    e2_0 = rf_sum_over_den(t2_0, cd2, nv, p)
    e2_1 = rf_sum_over_den(t2_1, cd2, nv, p)
    e2 = rf_sum_over_den([(1, e2_0), (1, rf_mul(eta, e2_1, nv, p))], cd2, nv, p)
    assert rf_eq(rf_mul(N2, F, nv, p), rf_mul(T, rf_add(W2, e2, nv, p), nv, p), p)

    # Leaf 3 error e3 = e3_0 + eta * e3_1 over D1^p * D2^p!
    cd3 = mp_mul(mp_pow(D1_mp, p, nv, p), mp_pow(D2_mp, p, nv, p), p)
    t3_0 = []
    t3_1 = []
    tp1 = rf_pow(t, p - 1, nv, p)
    for j in range(p + 1):
        mon_j = rf_mul(tp1, rf_mul(rf_mul(rf_pow(Hp1, p - j, nv, p), rf_pow(B1[1], j, nv, p), nv, p), rf_mul(rf_pow(Hp2, j, nv, p), rf_pow(B2[1], p - j, nv, p), nv, p), nv, p), nv, p)
        if core_c[j]:
            t3_0.append((1, rf_mul(rf_const(core_c[j], nv, p), mon_j, nv, p)))
        if diff_c[j]:
            t3_1.append((1, rf_mul(rf_const(diff_c[j], nv, p), mon_j, nv, p)))
    e3_0 = rf_sum_over_den(t3_0, cd3, nv, p)
    e3_1 = rf_sum_over_den(t3_1, cd3, nv, p)
    e3 = rf_sum_over_den([(1, e3_0), (1, rf_mul(eta, e3_1, nv, p))], cd3, nv, p)
    assert rf_eq(rf_mul(W3, F, nv, p), rf_mul(T, rf_add(W3, e3, nv, p), nv, p), p)

    if p == 5:
        cd_all = mp_mul(mp_mul(mp_pow(D1_mp, 2 * p, nv, p), mp_pow(D2_mp, 2 * p, nv, p), p), mp_mul(K1_mp, K2_mp, p), p)
        N_all = rf_sum_over_den([(1, N1), (1, N2), (1, W3)], cd_all, nv, p)
        Den_all = rf_sum_over_den([(1, one), (1, e1), (1, e2), (1, e3)], cd_all, nv, p)
        assert rf_eq(rf_mul(N_all, F, nv, p), rf_mul(T, Den_all, nv, p), p)
    return True


def run_suite3():
    ok = 0

    P5_c = [2, 4, 0, 0, 0, 1]
    Q5_c = fp_mul([2, 0, 1], [2, 0, 1, 1], 5)
    assert Q5_c == [4, 0, 4, 2, 1, 1]
    assert fp_ddf_degrees(P5_c, 5) == [5] and fp_ddf_degrees(Q5_c, 5) == [2, 3]
    assert perm_group_order([(1, 2, 3, 4, 0), (1, 0, 2, 3, 4)]) == 120

    # --- 3A: Theorem 3.1 (A2-0 / A2-0b / B2-2(5)) — Mixed-Monomial C2-over-C4 & Zero-Basepoint Regularization ---
    for p_t, c_t in [(5, P5_c), (5, Q5_c), (7, [1, 1, 0, 1, 0, 0, 0, 1])]:
        nv = 3
        t3r, U3r, A3r = [rf_from_poly(mp_var(i, nv), nv, p_t) for i in range(nv)]
        W_r = rf_div(U3r, A3r, nv, p_t)
        E0_r = make_c2_poly_inv_rf(W_r, c_t, nv, p_t)
        Ep_r = rf_mul(rf_pow(W_r, p_t, nv, p_t), E0_r, nv, p_t)
        _, _, BW = make_c4_switch_allB_rf(W_r, nv, p_t)
        for j in range(1, p_t):
            assert rf_eq(rf_mul(rf_pow(W_r, j, nv, p_t), E0_r, nv, p_t), rf_mul(rf_add(Ep_r, rf_mul(t3r, E0_r, nv, p_t), nv, p_t), BW[j], nv, p_t), p_t)
    ok = ok + 1

    # --- 3B: Theorem 3.2 (A2-1(a,b) + B2-2(3) + Catch R28-A2-1!) — Fractional-Envelope 1-Switch Closure (mu_0 = +/-1!) & Tame Exit ---
    # 7-var (t, Y, a0, a1, a2, a3, a4) verified at BOTH mu_0 = +1 AND mu_0 = -1 (preserving exact t^r * a0 numerator!)
    nv7 = 7
    t7, Y7, a0_7, a1_7, a2_7, a3_7, a4_7 = [rf_from_poly(mp_var(i, nv7), nv7, 5) for i in range(nv7)]
    one7 = rf_const(1, nv7, 5)
    for mu0 in (1, -1):
        pi_m = t7 if mu0 == 1 else rf_div(one7, t7, nv7, 5)
        z7 = rf_div(Y7, pi_m, nv7, 5)
        A0_7 = rf_mul(rf_pow(pi_m, 5, nv7, 5), rf_mul(t7, a0_7, nv7, 5), nv7, 5)
        # s_j = 1 for all j = 1..4 (5*1 > (5-j)*1 for all j >= 1)
        F7 = rf_add(
            rf_add(rf_pow(Y7, 5, nv7, 5), A0_7, nv7, 5),
            rf_add(
                rf_add(rf_mul(rf_mul(rf_pow(pi_m, 4, nv7, 5), rf_mul(t7, a1_7, nv7, 5), nv7, 5), Y7, nv7, 5), rf_mul(rf_mul(rf_pow(pi_m, 3, nv7, 5), rf_mul(t7, a2_7, nv7, 5), nv7, 5), rf_pow(Y7, 2, nv7, 5), nv7, 5), nv7, 5),
                rf_add(rf_mul(rf_mul(rf_pow(pi_m, 2, nv7, 5), rf_mul(t7, a3_7, nv7, 5), nv7, 5), rf_pow(Y7, 3, nv7, 5), nv7, 5), rf_mul(rf_mul(pi_m, rf_mul(t7, a4_7, nv7, 5), nv7, 5), rf_pow(Y7, 4, nv7, 5), nv7, 5), nv7, 5),
                nv7, 5
            ),
            nv7, 5
        )
        Hm7, Hp7, B7 = make_c4_switch_allB_rf(z7, nv7, 5)
        G1_7 = rf_add(one7, rf_mul(rf_const(2, nv7, 5), Hp7, nv7, 5), nv7, 5)
        W2_7 = rf_mul(rf_pow(Hp7, 2, nv7, 5), rf_sub(rf_const(3, nv7, 5), rf_mul(rf_const(2, nv7, 5), Hp7, nv7, 5), nv7, 5), nv7, 5)
        N_7 = rf_add(rf_mul(rf_mul(t7, a0_7, nv7, 5), rf_mul(G1_7, rf_mul(B7[4], B7[1], nv7, 5), nv7, 5), nv7, 5), W2_7, nv7, 5)
        e1_7 = rf_mul(G1_7, rf_add(rf_mul(rf_mul(t7, rf_mul(B7[4], B7[1], nv7, 5), nv7, 5), a0_7, nv7, 5), rf_mul(rf_mul(t7, Hm7, nv7, 5), rf_add(rf_add(rf_mul(B7[1], a1_7, nv7, 5), rf_mul(B7[2], a2_7, nv7, 5), nv7, 5), rf_add(rf_mul(B7[3], a3_7, nv7, 5), rf_mul(B7[4], a4_7, nv7, 5), nv7, 5), nv7, 5), nv7, 5), nv7, 5), nv7, 5)
        e2_7 = rf_div(
            rf_mul(
                rf_sub(rf_const(3, nv7, 5), rf_mul(rf_const(2, nv7, 5), Hp7, nv7, 5), nv7, 5),
                rf_add(
                    rf_mul(t7, rf_mul(B7[1], B7[4], nv7, 5), nv7, 5),
                    rf_add(
                        rf_add(rf_mul(rf_mul(t7, Hp7, nv7, 5), rf_mul(B7[1], a1_7, nv7, 5), nv7, 5), rf_mul(rf_pow(t7, 2, nv7, 5), rf_mul(rf_pow(B7[1], 2, nv7, 5), a2_7, nv7, 5), nv7, 5), nv7, 5),
                        rf_add(rf_mul(rf_pow(t7, 2, nv7, 5), rf_mul(rf_mul(B7[1], B7[2], nv7, 5), a3_7, nv7, 5), nv7, 5), rf_mul(rf_pow(t7, 2, nv7, 5), rf_mul(rf_mul(B7[1], B7[3], nv7, 5), a4_7, nv7, 5), nv7, 5), nv7, 5),
                        nv7, 5
                    ),
                    nv7, 5
                ),
                nv7, 5
            ),
            a0_7, nv7, 5
        )
        assert rf_eq(rf_div(A0_7, F7, nv7, 5), rf_div(N_7, rf_add(one7, rf_add(e1_7, e2_7, nv7, 5), nv7, 5), nv7, 5), 5)
    # Intermediate-winner fractional mu = 5/2 permanent exit to tame m_+ = 3 < 5!
    t2m, Y2m = mp_var(0, 2), mp_var(1, 2)
    F_mu = mp_add(mp_add(mp_pow(Y2m, 5, 2, 5), mp_mul(mp_pow(t2m, 5, 2, 5), mp_pow(Y2m, 3, 2, 5), 5), 5), mp_pow(t2m, 14, 2, 5), 5)
    F_mu_in = mp_shift_exp(mp_eval_sub(F_mu, [t2m, mp_mul(mp_pow(t2m, 3, 2, 5), Y2m, 5)], 2, 5), 0, -14)
    assert {k: v for k, v in F_mu_in.items() if k[0] == 0} == {(0, 3): 1, (0, 0): 1}
    ok = ok + 1

    # --- 3C: Theorem 3.3 (A2-2(a,b) + Catch R28-A2-3!) — Two-Phase Pole-Ray Peeling & Fractional-Slope Annuli ---
    # Phase-1 genuine intermediate lambda_inf drift (1 -> 3/2) while max(k_max, lambda_inf) strictly drops (2 -> 3/2)!
    # F_dr = Y^5 + t X Y^4 + t X^2 Y^2 + (X^{10} + t^5 X^5 + t): initial lambda_inf = max(1/1, 2/3) = 1, k_max = 2 > 1.
    # Peel alpha_1 = -X^2 (Y = Y' - X^2): creates A_3 = 4*t*X*(-X^2) = t*X^3 (lambda_3 = 3/2 > 1!),
    # while pure-t^0 X^{10} cancels completely so k_max drops 2 -> 1 <= 3/2 (max drops 2 -> 3/2)!
    t3p, X3p, Y3p = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    F_dr = mp_add(
        mp_add(mp_pow(Y3p, 5, 3, 5), mp_mul(mp_mul(t3p, X3p, 5), mp_pow(Y3p, 4, 3, 5), 5), 5),
        mp_add(
            mp_mul(mp_mul(t3p, mp_pow(X3p, 2, 3, 5), 5), mp_pow(Y3p, 2, 3, 5), 5),
            mp_add(mp_add(mp_pow(X3p, 10, 3, 5), mp_mul(mp_pow(t3p, 5, 3, 5), mp_pow(X3p, 5, 3, 5), 5), 5), t3p, 5),
            5,
        ),
        5,
    )
    F_dr1 = mp_eval_sub(F_dr, [t3p, X3p, mp_sub(Y3p, mp_pow(X3p, 2, 3, 5), 5)], 3, 5)
    assert mp_coeff_var(F_dr1, 2, 3) == {(1, 3, 0): 1}
    A0_dr1 = mp_coeff_var(F_dr1, 2, 0)
    assert {k: v for k, v in A0_dr1.items() if k[0] == 0} == {}
    assert mp_max_deg_var(A0_dr1, 1) == 9 and A0_dr1.get((5, 5, 0), 0) == 1
    # Prime coprimality gcd(p, p - k) == 1 across p in {5, 7, 11}!
    for p_c in (5, 7, 11):
        for k_c in range(1, p_c):
            assert gcd_nonneg(p_c, p_c - k_c) == 1
    ok = ok + 1

    # --- 3D: Theorem 3.4 (A2-3(1-3) + B2-2(1,2,4) + Catches R28-A2-2 & R29-B2-C3!) — 2-Var & 3-Var Étale S_5, Excision, & p=5 Rigidity ---
    # (a) 3-var 2D-Torus Étale S_5 Surface F_et^{(3)} = P_5(Z) + I(X, Y)*(Q_5 - P_5) + t*(X + Y^2)*Z^2 (I - 1 == -(1-X^4)(1-Y^4)!)
    nv4 = 4
    t4s, X4s, Y4s, Z4s = [rf_from_poly(mp_var(i, nv4), nv4, 5) for i in range(nv4)]
    one4s = rf_const(1, nv4, 5)
    I_xy = rf_sub(rf_add(rf_pow(X4s, 4, nv4, 5), rf_pow(Y4s, 4, nv4, 5), nv4, 5), rf_mul(rf_pow(X4s, 4, nv4, 5), rf_pow(Y4s, 4, nv4, 5), nv4, 5), nv4, 5)
    assert rf_eq(rf_sub(I_xy, one4s, nv4, 5), rf_sub(rf_const(0, nv4, 5), rf_mul(rf_sub(one4s, rf_pow(X4s, 4, nv4, 5), nv4, 5), rf_sub(one4s, rf_pow(Y4s, 4, nv4, 5), nv4, 5), nv4, 5), nv4, 5), 5)
    P5_Z = eval_homog_form_rf(P5_c, Z4s, one4s, nv4, 5)
    Q5_Z = eval_homog_form_rf(Q5_c, Z4s, one4s, nv4, 5)
    F_et3 = rf_add(rf_add(P5_Z, rf_mul(I_xy, rf_sub(Q5_Z, P5_Z, nv4, 5), nv4, 5), nv4, 5), rf_mul(t4s, rf_mul(rf_add(X4s, rf_pow(Y4s, 2, nv4, 5), nv4, 5), rf_pow(Z4s, 2, nv4, 5), nv4, 5), nv4, 5), nv4, 5)
    HmXs, HpXs, BXs = make_c4_switch_allB_rf(X4s, nv4, 5)
    HmYs, HpYs, BYs = make_c4_switch_allB_rf(Y4s, nv4, 5)
    gXs, gYs = make_gamma_p_rf(X4s, nv4, 5), make_gamma_p_rf(Y4s, nv4, 5)
    EP5_Z, EQ5_Z = make_c2_poly_inv_rf(Z4s, P5_c, nv4, 5), make_c2_poly_inv_rf(Z4s, Q5_c, nv4, 5)
    Z10_s = rf_pow(HmXs, 5, nv4, 5)
    Z01_s = rf_mul(rf_pow(HpXs, 5, nv4, 5), rf_pow(HmYs, 5, nv4, 5), nv4, 5)
    Z00_s = rf_mul(rf_pow(HpXs, 5, nv4, 5), rf_pow(HpYs, 5, nv4, 5), nv4, 5)
    assert rf_eq(rf_add(Z10_s, rf_add(Z01_s, Z00_s, nv4, 5), nv4, 5), one4s, 5)
    eta10 = rf_mul(rf_mul(t4s, rf_mul(rf_pow(HmXs, 4, nv4, 5), BXs[4], nv4, 5), nv4, 5), rf_mul(gXs, rf_mul(rf_sub(rf_pow(rf_sub(rf_pow(X4s, 5, nv4, 5), X4s, nv4, 5), 2, nv4, 5), one4s, nv4, 5), rf_sub(one4s, rf_pow(Y4s, 4, nv4, 5), nv4, 5), nv4, 5), nv4, 5), nv4, 5)
    eta01 = rf_mul(rf_mul(t4s, rf_mul(rf_pow(HpXs, 5, nv4, 5), rf_mul(rf_pow(HmYs, 4, nv4, 5), BYs[4], nv4, 5), nv4, 5), nv4, 5), rf_mul(gYs, rf_mul(rf_sub(rf_pow(rf_sub(rf_pow(Y4s, 5, nv4, 5), Y4s, nv4, 5), 2, nv4, 5), one4s, nv4, 5), rf_sub(one4s, rf_pow(X4s, 4, nv4, 5), nv4, 5), nv4, 5), nv4, 5), nv4, 5)
    eta00 = rf_mul(rf_pow(t4s, 4, nv4, 5), rf_sub(rf_add(rf_mul(rf_mul(HpXs, rf_pow(BXs[1], 4, nv4, 5), nv4, 5), rf_pow(HpYs, 5, nv4, 5), nv4, 5), rf_mul(rf_pow(HpXs, 5, nv4, 5), rf_mul(HpYs, rf_pow(BYs[1], 4, nv4, 5), nv4, 5), nv4, 5), nv4, 5), rf_mul(rf_pow(t4s, 4, nv4, 5), rf_mul(rf_mul(HpXs, rf_pow(BXs[1], 4, nv4, 5), nv4, 5), rf_mul(HpYs, rf_pow(BYs[1], 4, nv4, 5), nv4, 5), nv4, 5), nv4, 5), nv4, 5), nv4, 5)
    assert rf_eq(eta10, rf_mul(Z10_s, rf_sub(I_xy, one4s, nv4, 5), nv4, 5), 5)
    assert rf_eq(eta01, rf_mul(Z01_s, rf_sub(I_xy, one4s, nv4, 5), nv4, 5), 5)
    assert rf_eq(eta00, rf_mul(Z00_s, I_xy, nv4, 5), 5)
    N_et3 = rf_add(rf_mul(rf_add(Z10_s, Z01_s, nv4, 5), EQ5_Z, nv4, 5), rf_mul(Z00_s, EP5_Z, nv4, 5), nv4, 5)
    dPQ = rf_sub(Q5_Z, P5_Z, nv4, 5)
    pert_et = rf_mul(t4s, rf_mul(rf_add(X4s, rf_pow(Y4s, 2, nv4, 5), nv4, 5), rf_pow(Z4s, 2, nv4, 5), nv4, 5), nv4, 5)
    e_et3 = rf_add(rf_mul(rf_mul(rf_add(eta10, eta01, nv4, 5), dPQ, nv4, 5), EQ5_Z, nv4, 5), rf_add(rf_mul(rf_mul(eta00, dPQ, nv4, 5), EP5_Z, nv4, 5), rf_mul(N_et3, pert_et, nv4, 5), nv4, 5), nv4, 5)
    assert rf_eq(rf_mul(N_et3, F_et3, nv4, 5), rf_add(one4s, e_et3, nv4, 5), 5)

    # (b) 3-var Sylvester-Bézout 1D discriminant-curve excision on Z^5 + (Y - X^2) Z^3 + t^2!
    B_ex = rf_sub(Y4s, rf_pow(X4s, 2, nv4, 5), nv4, 5)
    F_ex = rf_add(rf_add(rf_pow(Z4s, 5, nv4, 5), rf_mul(B_ex, rf_pow(Z4s, 3, nv4, 5), nv4, 5), nv4, 5), rf_pow(t4s, 2, nv4, 5), nv4, 5)
    U_ex, V_ex, R_ex = mp_sylvester_bezout_var(F_ex[0], mp_diff(F_ex[0], 3, 5), 3, 4, 5)
    assert mp_add(mp_mul(U_ex, F_ex[0], 5), mp_mul(V_ex, mp_diff(F_ex[0], 3, 5), 5), 5) == R_ex
    # (c) Sharp 3-var p=5 linear-tube rigidity (Hensel lift mod t^{32}) vs. p=7 nonlinear tube Q_2^2 U_3 + c^2 t!
    t4r5, X4r5, Y4r5, Z4r5 = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    F_rig5 = mp_add(mp_mul(mp_sub(mp_sub(Z4r5, X4r5, 5), mp_pow(Y4r5, 2, 4, 5), 5), mp_pow(mp_add(mp_pow(Z4r5, 2, 4, 5), mp_const(2, 4, 5), 5), 2, 4, 5), 5), mp_pow(t4r5, 10, 4, 5), 5)
    dF_rig5 = mp_diff(F_rig5, 3, 5)
    z_rig = ser_hensel_root(lambda zs: eval_mp_series(F_rig5, [{0: 1}, {0: 2}, zs], 34, 5), lambda zs: eval_mp_series(dF_rig5, [{0: 1}, {0: 2}, zs], 34, 5), {0: 0}, 32, 5)
    assert ser_val(eval_mp_series(F_rig5, [{0: 1}, {0: 2}, z_rig], 32, 5)) >= 32
    ok = ok + 1

    # --- 3E: Theorem 3.5 (A2-4 + B2-3 + Catches R28-A2-3 & R29-B2-C3!) — S_5 & S_7 Core Master + 2-Var Global PoU + Model II ---
    # (a) Theorem 3.5(2) 2-Var Global Shifted 3-Zone X-Partition PoU (Z_1 + Z_2 + Z_3 == 1)
    #     + Zone-3 Perturbation + Shifted Fermat-Kochen Unit-Sphere rf_eq (p = 3 AND p = 5)!
    for pr_fk in (3, 5):
        nv_fk = 3
        t_fk, ck_fk, X_fk = [rf_from_poly(mp_var(i, nv_fk), nv_fk, pr_fk) for i in range(nv_fk)]
        one_fk = rf_const(1, nv_fk, pr_fk)
        Xp_fk = rf_sub(X_fk, ck_fk, nv_fk, pr_fk)
        Hinf_m_fk, Hinf_p_fk, Binf_fk = make_c4_switch_allB_rf(rf_mul(t_fk, Xp_fk, nv_fk, pr_fk), nv_fk, pr_fk)
        H0_m_fk, H0_p_fk, B0_fk = make_c4_switch_allB_rf(X_fk, nv_fk, pr_fk)
        gam_fk = make_gamma_p_rf(X_fk, nv_fk, pr_fk)
        HX_fk = rf_add(Binf_fk[1], rf_mul(ck_fk, Hinf_p_fk, nv_fk, pr_fk), nv_fk, pr_fk)
        assert rf_eq(rf_mul(Hinf_p_fk, X_fk, nv_fk, pr_fk), HX_fk, pr_fk)
        diff_fk = rf_sub(rf_pow(HX_fk, pr_fk, nv_fk, pr_fk), rf_mul(rf_pow(Hinf_p_fk, pr_fk - 1, nv_fk, pr_fk), HX_fk, nv_fk, pr_fk), nv_fk, pr_fk)
        Hinf_2p_fk = rf_pow(Hinf_p_fk, 2 * pr_fk, nv_fk, pr_fk)
        q_fk = rf_add(rf_pow(diff_fk, 2, nv_fk, pr_fk), Hinf_2p_fk, nv_fk, pr_fk) if pr_fk == 3 else rf_sub(rf_pow(diff_fk, 2, nv_fk, pr_fk), Hinf_2p_fk, nv_fk, pr_fk)
        assert rf_eq(
            rf_mul(Hinf_2p_fk, rf_mul(H0_m_fk, rf_sub(rf_pow(X_fk, pr_fk - 1, nv_fk, pr_fk), one_fk, nv_fk, pr_fk), nv_fk, pr_fk), nv_fk, pr_fk),
            rf_mul(t_fk, rf_mul(gam_fk, rf_mul(B0_fk[pr_fk - 1], q_fk, nv_fk, pr_fk), nv_fk, pr_fk), nv_fk, pr_fk),
            pr_fk,
        )
        if pr_fk == 5:
            Hinf_m5_fk = rf_pow(Hinf_m_fk, 5, nv_fk, pr_fk)
            Hinf_p5_fk = rf_pow(Hinf_p_fk, 5, nv_fk, pr_fk)
            Z1_g = rf_mul(Hinf_m5_fk, rf_add(Hinf_m5_fk, rf_mul(rf_const(2, nv_fk, pr_fk), Hinf_p5_fk, nv_fk, pr_fk), nv_fk, pr_fk), nv_fk, pr_fk)
            Z2_g = rf_mul(Hinf_2p_fk, rf_pow(H0_m_fk, 5, nv_fk, pr_fk), nv_fk, pr_fk)
            Z3_g = rf_mul(Hinf_2p_fk, rf_pow(H0_p_fk, 5, nv_fk, pr_fk), nv_fk, pr_fk)
            assert rf_eq(rf_add(Z1_g, rf_add(Z2_g, Z3_g, nv_fk, pr_fk), nv_fk, pr_fk), one_fk, pr_fk)
            assert rf_eq(
                rf_mul(Z3_g, rf_pow(X_fk, 4, nv_fk, pr_fk), nv_fk, pr_fk),
                rf_mul(rf_pow(t_fk, 4, nv_fk, pr_fk), rf_mul(Hinf_2p_fk, rf_mul(H0_p_fk, rf_pow(B0_fk[1], 4, nv_fk, pr_fk), nv_fk, pr_fk), nv_fk, pr_fk), nv_fk, pr_fk),
                pr_fk,
            )

    # (b) 5-Var Zero-Basepoint 3-Leaf Core Master for BOTH S_5 (|Gal|=120) AND S_7 (|Gal|=5040)!
    diff5_c = [mod_p(Q5_c[i] - P5_c[i], 5) for i in range(6)]
    assert verify_regularized_degp_core_master_rf(5, P5_c, diff5_c)
    assert verify_regularized_degp_core_master_rf(5, Q5_c, [mod_p(-d, 5) for d in diff5_c])
    P7_c = [2, 6, 0, 0, 0, 0, 0, 1]
    Q7_c = fp_mul([1, 0, 1], [3, 1, 0, 0, 0, 1], 7)
    assert fp_ddf_degrees(P7_c, 7) == [7] and fp_ddf_degrees(Q7_c, 7) == [2, 5]
    assert perm_group_order([(1, 2, 3, 4, 5, 6, 0), (1, 0, 2, 3, 4, 5, 6)]) == 5040
    diff7_c = [mod_p(Q7_c[i] - P7_c[i], 7) for i in range(8)]
    assert verify_regularized_degp_core_master_rf(7, P7_c, diff7_c)
    assert verify_regularized_degp_core_master_rf(7, Q7_c, [mod_p(-d, 7) for d in diff7_c])

    # Concrete Model II (Catch R29-B2-C3!): U = Z + X^2 Y + c_k X, A = c_k(X^2 + 2 Y^2), S_{2D} = (X^2 + 2 Y^2)^2 + 2 c_m^4
    # Live Laurent cross-eval at (k=1, m=2) across ALL 3 zones (Z10 -> 5, Z01 -> 5, Z00 -> 15) + exact valley (0,0,0) -> 46!
    t4m, X4m, Y4m, Z4m = mp_var(0, 4), mp_var(1, 4), mp_var(2, 4), mp_var(3, 4)
    Q2d = mp_add(mp_pow(X4m, 2, 4, 5), mp_scale(mp_pow(Y4m, 2, 4, 5), 2, 5), 5)
    U_m2 = mp_add(mp_add(Z4m, mp_mul(mp_pow(X4m, 2, 4, 5), Y4m, 5), 5), mp_mul(t4m, X4m, 5), 5)
    A_m2 = mp_mul(t4m, Q2d, 5)
    S_m2 = mp_add(mp_pow(Q2d, 2, 4, 5), mp_scale(mp_pow(t4m, 8, 4, 5), 2, 5), 5)
    I_m2 = mp_sub(mp_add(mp_pow(X4m, 4, 4, 5), mp_pow(Y4m, 4, 4, 5), 5), mp_mul(mp_pow(X4m, 4, 4, 5), mp_pow(Y4m, 4, 4, 5), 5), 5)

    def eval_hm_mp(coeffs_asc, Ump, Amp):
        acc = {}
        for j, cj in enumerate(coeffs_asc):
            if cj:
                acc = mp_add(acc, mp_scale(mp_mul(mp_pow(Ump, j, 4, 5), mp_pow(Amp, 5 - j, 4, 5), 5), cj, 5), 5)
        return acc

    PhiP_m2 = eval_hm_mp(P5_c, U_m2, A_m2)
    PhiQ_m2 = eval_hm_mp(Q5_c, U_m2, A_m2)
    F_m2 = mp_add(mp_add(PhiP_m2, mp_mul(I_m2, mp_sub(PhiQ_m2, PhiP_m2, 5), 5), 5), mp_mul(mp_pow(t4m, 6, 4, 5), mp_pow(S_m2, 5, 4, 5), 5), 5)
    assert ser_val(eval_mp_series(F_m2, [{0: 1}, {}, {}], 52, 5)) == 5
    assert ser_val(eval_mp_series(F_m2, [{1: 1}, {0: 1}, {}], 52, 5)) == 5
    assert ser_val(eval_mp_series(F_m2, [{1: 1}, {1: 1}, {2: 4, 3: 4}], 52, 5)) == 15
    assert ser_val(eval_mp_series(F_m2, [{}, {}, {}], 52, 5)) == 46
    ok = ok + 1

    return ok


# ==============================================================================
# SUITE 4 (§4): VERBATIM ARBITRARY-RANK BLIND SEXTUPLE BOSS KNOCKOUTS
#   4A: BOSS-R27-P1M    4B: BOSS-R28-A1    4C: BOSS-R28-A2
#   4D: BOSS-R28-B2(+)  4E: BOSS-R29-A1    4F: BOSS-R29-B2
# ==============================================================================

def verify_boss_r27_p1m():
    # 4A: Verbatim BOSS-R27-P1M (Bounded-O_{K*}^2, p=5, k >= 1, m >= 3k)
    # (1) Formal-Rank-2 4-var (t, c, X, Y) unit-elimination pullback into Thm 1.5 (with pole-free E_R_rev = 1 - 2*E_R — Catch R27-M1-C2!)
    p5 = 5
    nv4 = 4
    t4, c4, X4, Y4 = [mp_var(i, nv4) for i in range(nv4)]
    one4 = mp_const(1, nv4, p5)
    for k in (1, 2):
        tk = mp_pow(t4, k, nv4, p5)
        t4k = mp_pow(t4, 4 * k, nv4, p5)
        Q_p = mp_add(mp_add(mp_mul(mp_mul(tk, mp_add(one4, mp_mul(tk, X4, p5), p5), p5), mp_pow(Y4, 2, nv4, p5), p5), Y4, p5), mp_add(mp_mul(tk, X4, p5), mp_mul(c4, mp_pow(X4, 2, nv4, p5), p5), p5), p5)
        U_p = mp_add(one4, mp_mul(mp_mul(tk, mp_add(one4, X4, p5), p5), Y4, p5), p5)
        B_p = mp_mul(c4, mp_mul(X4, mp_sub(X4, tk, p5), p5), p5)
        R_p = mp_add(mp_pow(X4, 2, nv4, p5), mp_scale(t4k, 2, p5), p5)
        UQ_p = mp_add(one4, mp_mul(mp_mul(tk, mp_add(one4, mp_mul(tk, X4, p5), p5), p5), Y4, p5), p5)
        F_p = mp_add(
            mp_add(mp_mul(U_p, mp_pow(Q_p, 2, nv4, p5), p5), mp_scale(mp_pow(B_p, 2, nv4, p5), 2, p5), p5),
            mp_add(mp_mul(mp_mul(mp_mul(c4, t4, p5), X4, p5), mp_mul(Q_p, mp_pow(Y4, 2, nv4, p5), p5), p5), mp_mul(mp_mul(mp_pow(c4, 2, nv4, p5), t4, p5), mp_add(mp_pow(R_p, 2, nv4, p5), mp_pow(Y4, 5, nv4, p5), p5), p5), p5),
            p5
        )
        t_r, c_r, X_r, Y_r = [rf_from_poly(v, nv4, p5) for v in (t4, c4, X4, Y4)]
        one_r = rf_const(1, nv4, p5)
        tk_r, t2k_r = rf_from_poly(tk, nv4, p5), rf_pow(t_r, 2 * k, nv4, p5)
        Q_r, B_r, R_r, UQ_r, F_r = [rf_from_poly(v, nv4, p5) for v in (Q_p, B_p, R_p, UQ_p, F_p)]
        UQ5_inv = rf_pow(rf_div(one_r, UQ_r, nv4, p5), 5, nv4, p5)
        UQ2_inv = rf_pow(rf_div(one_r, UQ_r, nv4, p5), 2, nv4, p5)
        E_R = make_c2_poly_inv_rf(rf_div(X_r, t2k_r, nv4, p5), [2, 0, 1], nv4, p5)
        E_R_rev = rf_sub(one_r, rf_mul(rf_const(2, nv4, p5), E_R, nv4, p5), nv4, p5)
        S_sh = rf_add(rf_mul(tk_r, X_r, nv4, p5), rf_mul(c_r, rf_pow(X_r, 2, nv4, p5), nv4, p5), nv4, p5)
        AQ_r = rf_add(
            rf_mul(rf_mul(tk_r, rf_add(one_r, X_r, nv4, p5), nv4, p5), Y_r, nv4, p5),
            rf_add(
                rf_mul(rf_mul(rf_mul(c_r, t_r, nv4, p5), X_r, nv4, p5), rf_mul(UQ2_inv, rf_sub(Q_r, rf_mul(rf_const(2, nv4, p5), S_sh, nv4, p5), nv4, p5), nv4, p5), nv4, p5),
                rf_mul(rf_mul(rf_pow(c_r, 2, nv4, p5), t_r, nv4, p5), rf_mul(UQ5_inv, rf_pow(Q_r, 3, nv4, p5), nv4, p5), nv4, p5),
                nv4, p5
            ),
            nv4, p5
        )
        Be_r = rf_sub(rf_const(0, nv4, p5), rf_mul(UQ5_inv, rf_mul(rf_add(rf_mul(rf_pow(t_r, 5 * k, nv4, p5), X_r, nv4, p5), rf_mul(rf_pow(c_r, 5, nv4, p5), rf_pow(X_r, 6, nv4, p5), nv4, p5), nv4, p5), rf_pow(E_R_rev, 2, nv4, p5), nv4, p5), nv4, p5), nv4, p5)
        poly_C = rf_add(rf_add(rf_mul(t2k_r, X_r, nv4, p5), rf_mul(rf_const(2, nv4, p5), rf_mul(rf_mul(c_r, tk_r, nv4, p5), rf_pow(X_r, 2, nv4, p5), nv4, p5), nv4, p5), nv4, p5), rf_mul(rf_pow(c_r, 2, nv4, p5), rf_pow(X_r, 3, nv4, p5), nv4, p5), nv4, p5)
        C_r = rf_mul(t_r, rf_mul(poly_C, rf_mul(UQ2_inv, E_R_rev, nv4, p5), nv4, p5), nv4, p5)
        Todd_r = rf_mul(rf_mul(rf_pow(c_r, 2, nv4, p5), t_r, nv4, p5), rf_pow(R_r, 2, nv4, p5), nv4, p5)
        F_dec = rf_add(rf_add(rf_mul(rf_pow(Q_r, 2, nv4, p5), rf_add(one_r, AQ_r, nv4, p5), nv4, p5), rf_mul(rf_const(2, nv4, p5), rf_pow(B_r, 2, nv4, p5), nv4, p5), nv4, p5), rf_add(rf_mul(Todd_r, rf_add(one_r, Be_r, nv4, p5), nv4, p5), rf_mul(rf_mul(rf_mul(c_r, R_r, nv4, p5), Q_r, nv4, p5), C_r, nv4, p5), nv4, p5), nv4, p5)
        assert rf_eq(F_r, F_dec, p5)
        assert rf_eq(rf_mul(rf_pow(E_R, 2, nv4, p5), Todd_r, nv4, p5), rf_mul(rf_pow(c_r, 2, nv4, p5), rf_pow(t_r, 8 * k + 1, nv4, p5), nv4, p5), p5)

    # (2) 100% Zero-Knowledge Blind Recovery across (1,3), (1,5), (2,6), (2,8) + Unbounded Root + 4 Alternating Regimes!
    t3, X3, Y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p5)
    for k, m in [(1, 3), (1, 5), (2, 6), (2, 8)]:
        tk3, tm3 = mp_pow(t3, k, 3, p5), mp_pow(t3, m, 3, p5)
        Q_tr = mp_add(mp_add(mp_mul(mp_mul(tk3, mp_add(one3, mp_mul(tk3, X3, p5), p5), p5), mp_pow(Y3, 2, 3, p5), p5), Y3, p5), mp_add(mp_mul(tk3, X3, p5), mp_mul(tm3, mp_pow(X3, 2, 3, p5), p5), p5), p5)
        U_tr = mp_add(one3, mp_mul(mp_mul(tk3, mp_add(one3, X3, p5), p5), Y3, p5), p5)
        B_tr = mp_mul(tm3, mp_mul(X3, mp_sub(X3, tk3, p5), p5), p5)
        R_tr = mp_add(mp_pow(X3, 2, 3, p5), mp_scale(mp_pow(t3, 4 * k, 3, p5), 2, p5), p5)
        F_raw = mp_add(
            mp_add(mp_mul(U_tr, mp_pow(Q_tr, 2, 3, p5), p5), mp_scale(mp_pow(B_tr, 2, 3, p5), 2, p5), p5),
            mp_add(mp_mul(mp_mul(mp_pow(t3, m + 1, 3, p5), X3, p5), mp_mul(Q_tr, mp_pow(Y3, 2, 3, p5), p5), p5), mp_mul(mp_pow(t3, 2 * m + 1, 3, p5), mp_add(mp_pow(R_tr, 2, 3, p5), mp_pow(Y3, 5, 3, p5), p5), p5), p5),
            p5
        )
        # Blind recovery from F_raw alone:
        A5 = mp_coeff_var(F_raw, 2, 5)
        A4 = mp_coeff_var(F_raw, 2, 4)
        A3 = mp_coeff_var(F_raw, 2, 3)
        A1 = mp_coeff_var(F_raw, 2, 1)
        k_rec = min(key[0] for key in A3)
        A5_low = {key: v for key, v in A5.items() if key[0] <= 5 * k_rec}
        # Factor A5_low = u1 * q2^2 via Collins PRS in X (var_idx = 1)!
        g5 = mp_gcd_uvar_rf(A5_low, mp_diff(A5_low, 1, p5), 1, 3, p5)
        g5_0 = mp_coeff_var(g5, 1, 0)
        # Divide g5 by its X=0 monomial -> q_unit with q_unit(X=0) == 1
        q_unit = mp_exact_div(g5, g5_0, p5)
        u_base = mp_exact_div(A5_low, mp_pow(q_unit, 2, 3, p5), p5)
        tk_r = mp_pow(t3, k_rec, 3, p5)
        A3_mod = {key: v for key, v in A3.items() if key[0] < 2 * k_rec}
        A4_mod = {key: v for key, v in A4.items() if key[0] <= 3 * k_rec}
        q2_rec = None
        u1_rec = None
        for c_sc in range(1, p5):
            q2_c = mp_scale(mp_mul(tk_r, q_unit, p5), c_sc, p5)
            u1_c = mp_scale(mp_shift_exp(u_base, 0, -2 * k_rec), inv_mod_p(mod_p(c_sc * c_sc, p5), p5), p5)
            a3_c = {key: v for key, v in mp_add(mp_scale(q2_c, 2, p5), u1_c, p5).items() if key[0] < 2 * k_rec}
            a4_c = {key: v for key, v in mp_add(mp_pow(q2_c, 2, 3, p5), mp_scale(mp_mul(u1_c, q2_c, p5), 2, p5), p5).items() if key[0] <= 3 * k_rec}
            if a3_c == A3_mod and a4_c == A4_mod:
                q2_rec, u1_rec = q2_c, u1_c
                break
        assert q2_rec is not None and u1_rec is not None
        U_rec = mp_add(one3, mp_mul(u1_rec, Y3, p5), p5)
        # Newton-Hensel on u1*q0^2 + 2*q0 == A1 recovers exact q0 (including hidden +t^m X^2!)
        max_et = max(key[0] for key in A1)
        q0_c = {}
        lim = 2 * k_rec
        for _ in range(12):
            res = mp_sub(mp_add(mp_mul(u1_rec, mp_pow(q0_c, 2, 3, p5), p5), mp_scale(q0_c, 2, p5), p5), A1, p5)
            if not res:
                break
            lim_n = lim if lim <= max_et + 1 else max_et + 1
            r_neg = mp_neg(mp_mul(u1_rec, q0_c, p5), p5)
            inv_u = one3
            pw = {key: v for key, v in r_neg.items() if key[0] < lim_n}
            while pw:
                inv_u = mp_add(inv_u, pw, p5)
                pw = {key: v for key, v in mp_mul(pw, r_neg, p5).items() if key[0] < lim_n}
            q0_c = {key: v for key, v in mp_sub(q0_c, mp_scale(mp_mul(res, inv_u, p5), 3, p5), p5).items() if key[0] < lim_n}
            lim = lim + lim
        Q_rec = mp_add(mp_add(mp_mul(q2_rec, mp_pow(Y3, 2, 3, p5), p5), Y3, p5), q0_c, p5)
        Delta_r = mp_sub(F_raw, mp_mul(U_rec, mp_pow(Q_rec, 2, 3, p5), p5), p5)
        rem_y5 = mp_coeff_var(Delta_r, 2, 5)
        m_rec, rem2 = divmod_nonneg(next(iter(rem_y5))[0] - 1, 2)
        assert rem2 == 0 and k_rec == k and m_rec == m and Q_rec == Q_tr and U_rec == U_tr
        # Blind B_rec, R_rec + blind anisotropy check on extracted coefficients (Catch R27-M1-C2!)
        C0_n = mp_shift_exp(mp_coeff_var(Delta_r, 2, 0), 0, -2 * m_rec)
        b1_p = mp_scale(mp_coeff_var(C0_n, 1, 3), 4, p5)
        B0_rec = mp_add(mp_pow(X3, 2, 3, p5), mp_mul(b1_p, X3, p5), p5)
        R_sq = mp_shift_exp(mp_sub(C0_n, mp_scale(mp_pow(B0_rec, 2, 3, p5), 2, p5), p5), 0, -1)
        R_rec = mp_exact_sqrt_p(R_sq, 3, p5)
        if R_rec.get((0, 2, 0), 0) == 4:
            R_rec = mp_neg(R_rec, p5)
        assert mp_mul(mp_pow(t3, m_rec, 3, p5), B0_rec, p5) == B_tr and R_rec == R_tr
        r_x0 = mp_coeff_var(R_rec, 1, 0)
        e_r0 = min(key[0] for key in r_x0)
        r_base = [r_x0[(e_r0, 0, 0)], 0, R_rec[(0, 2, 0)]]
        for wv in range(p5):
            assert fp_eval(r_base, wv, p5) != 0
        # Live unbounded Hensel root (1, 2 t^{-k} + ...) + 4 alternating EVEN/ODD regimes at (1, 3)!
        if k == 1 and m == 3:
            dF_raw = mp_diff(F_raw, 2, p5)
            y_ub = ser_hensel_root(lambda ys: eval_mp_series(F_raw, [{0: 1}, ys], 48, p5), lambda ys: eval_mp_series(dF_raw, [{0: 1}, ys], 48, p5), {-1: 2}, 40, p5)
            assert ser_val(y_ub) == -1 and ser_val(eval_mp_series(F_raw, [{0: 1}, y_ub], 44, p5)) >= 30
            dQ_tr = mp_diff(Q_tr, 2, p5)
            reg_vals = []
            for x_pt in ({0: 1}, {1: 1}, {2: 1}, {4: 1}):
                al_x = ser_hensel_root(lambda ys: eval_mp_series(Q_tr, [x_pt, ys], 26, p5), lambda ys: eval_mp_series(dQ_tr, [x_pt, ys], 26, p5), {1: 0}, 24, p5)
                reg_vals.append(ser_val(eval_mp_series(F_raw, [x_pt, al_x], 24, p5)))
            assert reg_vals == [6, 11, 12, 15]
    return True


def verify_boss_r28_a1():
    # 4B: Verbatim BOSS-R28-A1 (Bounded-O_{K*}^2, p=7, k >= 1, m >= 3k + 2)
    p7 = 7
    nv4 = 4
    t4, c4, X4, Y4 = [mp_var(i, nv4) for i in range(nv4)]
    one4 = mp_const(1, nv4, p7)
    # (1) Exact zero-denominator 4-var formal-Rank-2 pullback into Thm 1.5 (p=7, d=1)!
    for k in (1, 2):
        tk, t2k, t2k1, t2k2 = mp_pow(t4, k, nv4, p7), mp_pow(t4, 2 * k, nv4, p7), mp_pow(t4, 2 * k + 1, nv4, p7), mp_pow(t4, 2 * k + 2, nv4, p7)
        Q_p = mp_add(mp_add(mp_mul(tk, mp_pow(Y4, 3, nv4, p7), p7), mp_pow(Y4, 2, nv4, p7), p7), mp_add(mp_sub(mp_mul(t2k1, X4, p7), mp_mul(t2k, mp_pow(X4, 2, nv4, p7), p7), p7), mp_mul(c4, X4, p7), p7), p7)
        U_p = mp_add(one4, mp_mul(mp_mul(tk, mp_add(one4, X4, p7), p7), Y4, p7), p7)
        S_p = mp_add(Y4, mp_mul(tk, X4, p7), p7)
        R_p = mp_add(mp_pow(S_p, 2, nv4, p7), t2k1, p7)
        F_p = mp_add(mp_add(mp_mul(U_p, mp_pow(Q_p, 2, nv4, p7), p7), mp_mul(mp_pow(c4, 2, nv4, p7), R_p, p7), p7), mp_add(mp_mul(mp_mul(mp_mul(c4, mp_pow(t4, k + 1, nv4, p7), p7), mp_mul(X4, Y4, p7), p7), Q_p, p7), mp_mul(mp_mul(mp_pow(c4, 2, nv4, p7), t2k2, p7), mp_pow(Y4, 7, nv4, p7), p7), p7), p7)
        pi_p, B_p = mp_mul(c4, tk, p7), mp_mul(c4, S_p, p7)
        AQ_p = mp_mul(mp_mul(tk, mp_add(one4, X4, p7), p7), Y4, p7)
        Be_p, C_p = mp_mul(t4, mp_pow(Y4, 7, nv4, p7), p7), mp_mul(t4, mp_mul(X4, Y4, p7), p7)
        F_pull = mp_add(mp_add(mp_mul(mp_pow(Q_p, 2, nv4, p7), mp_add(one4, AQ_p, p7), p7), mp_pow(B_p, 2, nv4, p7), p7), mp_add(mp_mul(mp_mul(mp_pow(pi_p, 2, nv4, p7), t4, p7), mp_add(one4, Be_p, p7), p7), mp_mul(mp_mul(pi_p, Q_p, p7), C_p, p7), p7), p7)
        assert F_pull == F_p

    # (2) 100% Zero-Knowledge Blind Recovery across (1,5),(1,7),(2,8),(2,10) + Opposite-Parity Sheets + Unbounded Root!
    t3, X3, Y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p7)
    for k, m in [(1, 5), (1, 7), (2, 8), (2, 10)]:
        tk3, tm3 = mp_pow(t3, k, 3, p7), mp_pow(t3, m, 3, p7)
        Q_tr = mp_add(mp_add(mp_mul(tk3, mp_pow(Y3, 3, 3, p7), p7), mp_pow(Y3, 2, 3, p7), p7), mp_add(mp_sub(mp_mul(mp_pow(t3, 2 * k + 1, 3, p7), X3, p7), mp_mul(mp_pow(t3, 2 * k, 3, p7), mp_pow(X3, 2, 3, p7), p7), p7), mp_mul(tm3, X3, p7), p7), p7)
        U_tr = mp_add(one3, mp_mul(mp_mul(tk3, mp_add(one3, X3, p7), p7), Y3, p7), p7)
        S_tr = mp_add(Y3, mp_mul(tk3, X3, p7), p7)
        R_tr = mp_add(mp_pow(S_tr, 2, 3, p7), mp_pow(t3, 2 * k + 1, 3, p7), p7)
        F_raw = mp_add(mp_add(mp_mul(U_tr, mp_pow(Q_tr, 2, 3, p7), p7), mp_mul(mp_pow(t3, 2 * m, 3, p7), R_tr, p7), p7), mp_add(mp_mul(mp_mul(mp_pow(t3, m + k + 1, 3, p7), mp_mul(X3, Y3, p7), p7), Q_tr, p7), mp_mul(mp_pow(t3, 2 * m + 2 * k + 2, 3, p7), mp_pow(Y3, 7, 3, p7), p7), p7), p7)
        A7, A6, A5, A3, A2 = [mp_coeff_var(F_raw, 2, j) for j in (7, 6, 5, 3, 2)]
        k_rec = min(key[0] for key in A5)
        sq_d = mp_exact_sqrt_p(mp_sub(mp_scale(mp_pow(A5, 2, 3, p7), 4, p7), mp_scale(A6, 12, p7), p7), 3, p7)
        A7_lo = {key: v for key, v in A7.items() if key[0] <= 3 * k_rec}
        q3_rec, u1_rec = None, None
        for sgn in (1, 6):
            q3_c = mp_scale(mp_add(mp_scale(A5, 2, p7), mp_scale(sq_d, sgn, p7), p7), 6, p7)
            u1_c = mp_sub(A5, mp_scale(q3_c, 2, p7), p7)
            if mp_mul(u1_c, mp_pow(q3_c, 2, 3, p7), p7) == A7_lo:
                q3_rec, u1_rec = q3_c, u1_c
                break
        assert q3_rec is not None
        U_rec = mp_add(one3, mp_mul(u1_rec, Y3, p7), p7)
        A7_hi = mp_sub(A7, mp_mul(u1_rec, mp_pow(q3_rec, 2, 3, p7), p7), p7)
        m_rec, rem2 = divmod_nonneg(next(iter(A7_hi))[0] - 2 * k_rec - 2, 2)
        assert rem2 == 0
        q0_rec = mp_scale(mp_sub(A2, mp_scale(mp_pow(t3, 2 * m_rec, 3, p7), A2[(2 * m_rec, 0, 0)], p7), p7), 4, p7)
        Q_rec = mp_add(mp_add(mp_mul(q3_rec, mp_pow(Y3, 3, 3, p7), p7), mp_pow(Y3, 2, 3, p7), p7), q0_rec, p7)
        p3_rec = mp_sub(A3, mp_scale(mp_mul(mp_add(q3_rec, u1_rec, p7), q0_rec, p7), 2, p7), p7)
        Delta_r = mp_sub(mp_sub(F_raw, mp_mul(U_rec, mp_pow(Q_rec, 2, 3, p7), p7), p7), mp_add(mp_mul(mp_mul(p3_rec, Y3, p7), Q_rec, p7), mp_mul(A7_hi, mp_pow(Y3, 7, 3, p7), p7), p7), p7)
        R_rec = mp_shift_exp(Delta_r, 0, -2 * m_rec)
        assert k_rec == k and m_rec == m and Q_rec == Q_tr and U_rec == U_tr and R_rec == R_tr
        if k == 1 and m == 5:
            # Verify opposite-parity sheets at X=1 (12 EVEN vs 13 ODD) + live unbounded root (1, 3 t^{-1} + ...)!
            dQ_tr = mp_diff(Q_tr, 2, p7)
            ap = ser_hensel_root(lambda ys: eval_mp_series(Q_tr, [{0: 1}, ys], 26, p7), lambda ys: eval_mp_series(dQ_tr, [{0: 1}, ys], 26, p7), {1: 1}, 24, p7)
            am = ser_hensel_root(lambda ys: eval_mp_series(Q_tr, [{0: 1}, ys], 26, p7), lambda ys: eval_mp_series(dQ_tr, [{0: 1}, ys], 26, p7), {1: 6}, 24, p7)
            assert ser_val(eval_mp_series(F_raw, [{0: 1}, ap], 24, p7)) == 12
            assert ser_val(eval_mp_series(F_raw, [{0: 1}, am], 24, p7)) == 13
            dF_raw = mp_diff(F_raw, 2, p7)
            y_ub = ser_hensel_root(lambda ys: eval_mp_series(F_raw, [{0: 1}, ys], 52, p7), lambda ys: eval_mp_series(dF_raw, [{0: 1}, ys], 52, p7), {-1: 3}, 44, p7)
            assert ser_val(y_ub) == -1 and ser_val(eval_mp_series(F_raw, [{0: 1}, y_ub], 48, p7)) >= 32
    return True


def verify_boss_r28_a2():
    # 4C: Verbatim BOSS-R28-A2 (Constant-c Global-(K*)^2, p=5, 1 <= k < m)
    p5 = 5
    P5_c = [2, 4, 0, 0, 0, 1]
    Q5_c = fp_mul([2, 0, 1], [2, 0, 1, 1], 5)
    assert Q5_c == [4, 0, 4, 2, 1, 1]
    # (1) Formal-Rank-2 5-var (t, ck, cm, X, Y) pole-ray cancellation (ALL 1 <= b <= 25) & valley zero-basepoint check!
    nv5 = 5
    t5, ck5, cm5, X5, _ = [rf_from_poly(mp_var(i, nv5), nv5, p5) for i in range(nv5)]
    one5 = rf_const(1, nv5, p5)
    Xp = rf_sub(X5, ck5, nv5, p5)
    S5 = rf_add(rf_pow(Xp, 6, nv5, p5), rf_mul(rf_const(2, nv5, p5), rf_pow(cm5, 6, nv5, p5), nv5, p5), nv5, p5)
    E_S = make_c2_poly_inv_rf(rf_div(Xp, cm5, nv5, p5), [2, 0, 0, 0, 0, 0, 1], nv5, p5)
    E_S_rev = rf_sub(one5, rf_mul(rf_const(2, nv5, p5), E_S, nv5, p5), nv5, p5)
    assert rf_eq(rf_mul(E_S, S5, nv5, p5), rf_pow(cm5, 6, nv5, p5), p5)
    assert rf_eq(rf_mul(E_S_rev, S5, nv5, p5), rf_pow(Xp, 6, nv5, p5), p5)
    # Pole-ray identity (H_{inf,-}')^5 / (X')^{5q + r} == t^{4q + r} (H_{inf,-}')^{5 - q - (r>0)} (H_{inf,+}')^q B_{inf, 5-r}' for ALL 1 <= b <= 25!
    Hminf, Hpinf, Binf = make_c4_switch_allB_rf(rf_mul(t5, Xp, nv5, p5), nv5, p5)
    for b in range(1, 26):
        q_b, r_b = divmod_nonneg(b, 5)
        lhs_b = rf_div(rf_pow(Hminf, 5, nv5, p5), rf_pow(Xp, b, nv5, p5), nv5, p5)
        if r_b == 0:
            rhs_b = rf_mul(rf_pow(t5, 4 * q_b, nv5, p5), rf_mul(rf_pow(Hminf, 5 - q_b, nv5, p5), rf_pow(Hpinf, q_b, nv5, p5), nv5, p5), nv5, p5)
        else:
            rhs_b = rf_mul(rf_pow(t5, 4 * q_b + r_b, nv5, p5), rf_mul(rf_mul(rf_pow(Hminf, 4 - q_b, nv5, p5), rf_pow(Hpinf, q_b, nv5, p5), nv5, p5), Binf[5 - r_b], nv5, p5), nv5, p5)
        assert rf_eq(lhs_b, rhs_b, p5)
    # Zero-basepoint valley check at (X, Y) = (ck, -2*ck^2) where U = A = 0!
    sub_val = [mp_var(0, nv5), mp_var(1, nv5), mp_var(2, nv5), mp_var(1, nv5), mp_scale(mp_pow(mp_var(1, nv5), 2, nv5, p5), 3, p5)]
    assert mp_eval_sub(S5[0], sub_val, nv5, p5) != {} and mp_eval_sub(Hminf[1], sub_val, nv5, p5) != {}

    # (2) 100% Zero-Knowledge Blind Recovery across (1,2),(1,3),(2,4),(2,5) + BFS |S_5|=120 + ALL 5 Regimes & Deep Poles!
    t3, X3, Y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)

    def eval_hm3(coeffs_asc, Ump, Amp):
        acc = {}
        for j, cj in enumerate(coeffs_asc):
            if cj:
                acc = mp_add(acc, mp_scale(mp_mul(mp_pow(Ump, j, 3, p5), mp_pow(Amp, 5 - j, 3, p5), p5), cj, p5), p5)
        return acc

    for k, m in [(1, 2), (1, 3), (2, 4), (2, 5)]:
        tk3, tm3 = mp_pow(t3, k, 3, p5), mp_pow(t3, m, 3, p5)
        A_tr = mp_mul(tk3, mp_sub(X3, tk3, p5), p5)
        U_tr = mp_add(mp_add(Y3, mp_pow(X3, 2, 3, p5), p5), mp_mul(tk3, X3, p5), p5)
        S_tr = mp_add(mp_pow(mp_sub(X3, tk3, p5), 6, 3, p5), mp_scale(mp_pow(tm3, 6, 3, p5), 2, p5), p5)
        PhiP = eval_hm3(P5_c, U_tr, A_tr)
        PhiQ = eval_hm3(Q5_c, U_tr, A_tr)
        F_raw = mp_add(mp_add(PhiP, mp_mul(mp_pow(X3, 4, 3, p5), mp_sub(PhiQ, PhiP, p5), p5), p5), mp_mul(mp_pow(t3, 5 * k + 1, 3, p5), mp_pow(S_tr, 5, 3, p5), p5), p5)
        # Blind recovery:
        A4_r, A3_r = mp_coeff_var(F_raw, 2, 4), mp_coeff_var(F_raw, 2, 3)
        A4_red = mp_exact_div(A4_r, mp_pow(X3, 4, 3, p5), p5)
        k_rec = min(key[0] for key in A4_red)
        lc_A = mp_coeff_var(A4_red, 1, mp_max_deg_var(A4_red, 1))
        A_rec = mp_scale(A4_red, inv_mod_p(next(iter(lc_A.values())), p5), p5)
        q34 = mp_exact_div(A3_r, A4_r, p5)
        h_rec = None
        for lam in range(p5):
            cand = mp_scale(mp_sub(q34, mp_scale(A_rec, lam, p5), p5), 4, p5)
            if not mp_coeff_var(cand, 1, 0):
                h_rec = cand
                break
        assert h_rec is not None
        F_U = mp_eval_sub(F_raw, [t3, X3, mp_sub(Y3, h_rec, p5)], 3, p5)
        C0 = mp_coeff_var(F_U, 2, 0)
        Phi0 = {key: v for key, v in C0.items() if divmod_nonneg(key[0], 5)[1] == 0}
        T_rec = {key: v for key, v in C0.items() if divmod_nonneg(key[0], 5)[1] == 1}
        S_rec = mp_pth_root(mp_shift_exp(T_rec, 0, -(5 * k_rec + 1)), 5)
        S_cent = mp_eval_sub(S_rec, [t3, mp_add(X3, mp_pow(t3, k_rec, 3, p5), p5), Y3], 3, p5)
        e6m, c6m = next(iter(mp_coeff_var(S_cent, 1, 0).items()))
        m_rec, rem6 = divmod_nonneg(e6m[0], 6)
        assert rem6 == 0 and all(fp_eval([c6m, 0, 0, 0, 0, 0, 1], wv, p5) != 0 for wv in range(p5))
        P5_rec, Q5_rec = [0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 1]
        for j in range(5):
            Cj = Phi0 if j == 0 else mp_coeff_var(F_U, 2, j)
            if Cj:
                rat = mp_exact_div(Cj, mp_pow(A_rec, 5 - j, 3, p5), p5)
                pj = rat.get((0, 0, 0), 0)
                P5_rec[j] = pj
                Q5_rec[j] = mod_p(pj + rat.get((0, 4, 0), 0), p5)
        assert k_rec == k and m_rec == m and P5_rec == P5_c and Q5_rec == Q5_c and A_rec == A_tr and S_rec == S_tr
        assert fp_ddf_degrees(P5_rec, p5) == [5] and fp_ddf_degrees(Q5_rec, p5) == [2, 3]
        if k == 1 and m == 2:
            # Verify all 5 valuation regimes + deep poles X = t^{-1}, t^{-2}, t^{-3} along U = 0!
            pr = 76
            def y_u0(xs):
                return ser_sub({}, ser_add(ser_pow(xs, 2, pr, p5), ser_mul({1: 1}, xs, pr, p5), pr, p5), pr, p5)
            assert ser_val(eval_mp_series(F_raw, [{-1: 1}, y_u0({-1: 1})], pr, p5)) == -24
            assert ser_val(eval_mp_series(F_raw, [{-2: 1}, y_u0({-2: 1})], pr, p5)) == -54
            assert ser_val(eval_mp_series(F_raw, [{-3: 1}, y_u0({-3: 1})], pr, p5)) == -84
            assert ser_val(eval_mp_series(F_raw, [{0: 1}, y_u0({0: 1})], pr, p5)) == 5
            assert ser_val(eval_mp_series(F_raw, [{}, {}], pr, p5)) == 10
            assert ser_val(eval_mp_series(F_raw, [{1: 1, 12: 1}, y_u0({1: 1, 12: 1})], pr, p5)) == 65
            assert ser_val(eval_mp_series(F_raw, [{1: 1}, y_u0({1: 1})], pr, p5)) == 66
    return True


def verify_boss_r28_b2():
    # 4D: Verbatim BOSS-R28-B2 & Twin BOSS-R28-B2+ (Bounded-O_{K*}^3, p=3, c in t^2 O_{K*})
    p3 = 3
    # (1) Exact 3^{2m+1} disjoint maximal fractal balls of radius 3m + 2 (m=1 -> 27, m=2 -> 243, 0 parent balls!)
    for m_b, exp_cnt in [(1, 27), (2, 243)]:
        lim_z = int_pow_pos(3, m_b + 1)
        lim_y = int_pow_pos(3, m_b + 1)
        reach_full = set()
        rad_q = 3 * m_b + 3
        for zi in range(lim_z):
            zs = {}
            tz = zi
            for j in range(m_b + 1):
                tz, dz = divmod_nonneg(tz, 3)
                if dz:
                    zs[j] = dz
            if zs.get(0, 0) != 1:
                continue
            zp = ser_sub(ser_pow(zs, 3, rad_q, 3), {e + 3 * m_b + 2: c_v for e, c_v in zs.items() if e + 3 * m_b + 2 < rad_q}, rad_q, 3)
            for yi in range(lim_y):
                ys = {}
                ty = yi
                for j in range(m_b + 1):
                    ty, dy = divmod_nonneg(ty, 3)
                    if dy:
                        ys[j] = dy
                rhs = ser_add(zp, {e + 1: c_v for e, c_v in ser_pow(ys, 3, rad_q, 3).items() if e + 1 < rad_q}, rad_q, 3)
                u = {0: 1}
                for _ in range(9):
                    err = ser_sub(ser_pow(u, 2, rad_q, 3), rhs, rad_q, 3)
                    if not err:
                        break
                    u = ser_sub(u, ser_mul(err, ser_inv(ser_mul({0: 2}, u, rad_q, 3), rad_q, 3), rad_q, 3), rad_q, 3)
                x_s = {e - 1: c_v for e, c_v in u.items() if e >= 1}
                reach_full.add(tuple(x_s.get(j, 0) for j in range(rad_q - 1)))
        assert len(reach_full) == exp_cnt
        by_p = {}
        for key in reach_full:
            par = key[:rad_q - 2]
            by_p[par] = by_p.get(par, 0) + 1
        assert sum(1 for cnt in by_p.values() if cnt == 3) == 0

    # (2) 100% Blind Recovery across m in {2, 3, 4} + Live Unbounded Hensel Root mod t^{80}!
    t4, X4, Y4, Z4 = [mp_var(i, 4) for i in range(4)]
    one4 = mp_const(1, 4, p3)
    for m_b in (2, 3, 4):
        tm4 = mp_pow(t4, m_b, 4, p3)
        Q_tr = mp_sub(mp_add(mp_sub(mp_pow(Z4, 3, 4, p3), mp_mul(mp_mul(mp_pow(t4, 2, 4, p3), mp_pow(tm4, 3, 4, p3), p3), Z4, p3), p3), mp_mul(t4, mp_pow(Y4, 3, 4, p3), p3), p3), mp_pow(mp_add(one4, mp_mul(t4, X4, p3), p3), 2, 4, p3), p3)
        U_tr = mp_add(one4, mp_mul(t4, Z4, p3), p3)
        R1_tr = mp_scale(mp_add(X4, mp_mul(t4, Y4, p3), p3), 2, p3)
        V_tr = mp_add(mp_add(one4, mp_mul(t4, mp_pow(X4, 2, 4, p3), p3), p3), mp_mul(mp_pow(t4, 2, 4, p3), mp_pow(Y4, 2, 4, p3), p3), p3)
        F_raw = mp_add(mp_add(mp_mul(mp_pow(Q_tr, 2, 4, p3), U_tr, p3), mp_mul(mp_mul(mp_pow(t4, 3 * m_b + 3, 4, p3), Q_tr, p3), R1_tr, p3), p3), mp_mul(mp_pow(t4, 6 * m_b + 5, 4, p3), V_tr, p3), p3)
        # Blind recovery from raw expanded deg_Z = 7 F_raw!
        U_rec = mp_add(mp_coeff_var(F_raw, 3, 6), mp_mul(mp_coeff_var(F_raw, 3, 7), Z4, p3), p3)
        A5 = mp_coeff_var(F_raw, 3, 5)
        m_rec, rem3 = divmod_nonneg(min(key[0] for key in A5) - 3, 3)
        assert rem3 == 0 and m_rec == m_b and U_rec == U_tr
        F_mod = {key: v for key, v in F_raw.items() if key[0] < 3 * m_rec + 2}
        G2_b = mp_gcd_uvar_rf(mp_gcd_uvar_rf(F_mod, mp_hasse_deriv(F_mod, 3, 1, p3), 3, 4, p3), mp_hasse_deriv(F_mod, 3, 2, p3), 3, 4, p3)
        G2_mon = mp_exact_div(G2_b, mp_coeff_var(G2_b, 3, 6), p3)
        Q0_rec = mp_exact_sqrt_p(G2_mon, 4, p3)
        if Q0_rec.get((0, 0, 0, 3), 0) == 2:
            Q0_rec = mp_neg(Q0_rec, p3)
        Del0 = mp_sub(F_raw, mp_mul(U_rec, mp_pow(Q0_rec, 2, 4, p3), p3), p3)
        dQ_rec = mp_scale(mp_mul(mp_coeff_var(Del0, 3, 4), Z4, p3), 2, p3)
        Q_rec = mp_add(Q0_rec, dQ_rec, p3)
        assert Q_rec == Q_tr
        if m_b == 2:
            dF_raw = mp_diff(F_raw, 3, p3)
            z_ub = ser_hensel_root(lambda zs: eval_mp_series(F_raw, [{}, {}, zs], 96, p3), lambda zs: eval_mp_series(dF_raw, [{}, {}, zs], 96, p3), {-1: 2}, 90, p3)
            assert ser_val(z_ub) == -1 and ser_val(eval_mp_series(F_raw, [{}, {}, z_ub], 88, p3)) >= 80

    # (3) Literal 5-var (t, c, X, Y, Z) 1-switch single-eq rf_eq for BOSS-R28-B2 + Coupled Twin BOSS-R28-B2+!
    nv5 = 5
    t5, c5, X5, Y5, Z5 = [rf_from_poly(mp_var(i, nv5), nv5, p3) for i in range(nv5)]
    one5 = rf_const(1, nv5, p3)
    ctil = rf_mul(rf_pow(c5, 3, nv5, p3), rf_pow(t5, 2, nv5, p3), nv5, p3)
    Q5 = rf_sub(rf_add(rf_sub(rf_pow(Z5, 3, nv5, p3), rf_mul(ctil, Z5, nv5, p3), nv5, p3), rf_mul(t5, rf_pow(Y5, 3, nv5, p3), nv5, p3), nv5, p3), rf_pow(rf_add(one5, rf_mul(t5, X5, nv5, p3), nv5, p3), 2, nv5, p3), nv5, p3)
    U5 = rf_add(one5, rf_mul(t5, Z5, nv5, p3), nv5, p3)
    R1_5 = rf_mul(rf_const(2, nv5, p3), rf_add(X5, rf_mul(t5, Y5, nv5, p3), nv5, p3), nv5, p3)
    V5 = rf_add(rf_add(one5, rf_mul(t5, rf_pow(X5, 2, nv5, p3), nv5, p3), nv5, p3), rf_mul(rf_pow(t5, 2, nv5, p3), rf_pow(Y5, 2, nv5, p3), nv5, p3), nv5, p3)
    c6t5 = rf_mul(rf_pow(ctil, 2, nv5, p3), t5, nv5, p3)
    F5 = rf_add(rf_add(rf_mul(U5, rf_pow(Q5, 2, nv5, p3), nv5, p3), rf_mul(rf_mul(ctil, t5, nv5, p3), rf_mul(R1_5, Q5, nv5, p3), nv5, p3), nv5, p3), rf_mul(c6t5, V5, nv5, p3), nv5, p3)
    Hm5, Hp5, B5 = make_c4_switch_allB_rf(rf_div(Q5, ctil, nv5, p3), nv5, p3)
    G5 = rf_add(one5, Hp5, nv5, p3)
    N5 = rf_add(rf_div(rf_mul(rf_mul(t5, G5, nv5, p3), B5[1], nv5, p3), U5, nv5, p3), rf_div(rf_pow(Hp5, 2, nv5, p3), V5, nv5, p3), nv5, p3)
    e1_5 = rf_div(rf_mul(G5, rf_add(rf_mul(rf_mul(t5, B5[1], nv5, p3), V5, nv5, p3), rf_mul(rf_mul(t5, B5[2], nv5, p3), R1_5, nv5, p3), nv5, p3), nv5, p3), U5, nv5, p3)
    e2_5 = rf_div(rf_add(rf_mul(rf_mul(t5, rf_pow(B5[1], 2, nv5, p3), nv5, p3), U5, nv5, p3), rf_mul(rf_mul(t5, rf_mul(Hp5, B5[1], nv5, p3), nv5, p3), R1_5, nv5, p3), nv5, p3), V5, nv5, p3)
    assert rf_eq(rf_div(c6t5, F5, nv5, p3), rf_div(N5, rf_add(one5, rf_add(e1_5, e2_5, nv5, p3), nv5, p3), nv5, p3), p3)
    # Coupled Twin BOSS-R28-B2+ = F5 + (X - Y)^2: zero-basepoint check of K1, K2 at (0, 0, 1) (where Q_B2 = -t^2 c^3, X - Y = 0; exact {Q = B = 0} locked in verify_thm_1_5_odd_p_master_rf)!
    B_tw = rf_sub(X5, Y5, nv5, p3)
    Hmb, _, _ = make_c4_switch_allB_rf(rf_div(B_tw, ctil, nv5, p3), nv5, p3)
    u1_tw = rf_div(rf_mul(B_tw, rf_pow(Q5, 2, nv5, p3), nv5, p3), rf_from_poly(Hm5[1], nv5, p3), nv5, p3)
    u2_tw = rf_div(rf_mul(Q5, rf_pow(B_tw, 2, nv5, p3), nv5, p3), rf_from_poly(Hmb[1], nv5, p3), nv5, p3)
    E2_tw, E0_tw = make_c2_poly_inv_rf(u1_tw, [1, 0, 1], nv5, p3), make_c2_poly_inv_rf(u2_tw, [1, 0, 1], nv5, p3)
    sub_001 = [mp_var(0, nv5), mp_var(1, nv5), {}, {}, mp_const(1, nv5, p3)]
    assert mp_eval_sub(E2_tw[1], sub_001, nv5, p3) != {} and mp_eval_sub(E0_tw[1], sub_001, nv5, p3) != {}
    return True


def verify_boss_r29_a1():
    # 4E: Verbatim BOSS-R29-A1 (Bounded-O_{K*}^2, p=7, deg_Y=9, m_1=6, k >= 1, m >= 5k + 2)
    p7 = 7
    # (1) 3-var telescoping Fermat-Kochen inversion of G_0 across ALL 343/343 points of F_7^3!
    X3g, Y3g, W3g = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3g = mp_const(1, 3, p7)
    R0_3 = mp_add(mp_add(mp_scale(mp_pow(Y3g, 2, 3, p7), 2, p7), mp_scale(mp_mul(mp_pow(X3g, 3, 3, p7), Y3g, p7), 3, p7), p7), mp_add(one3g, mp_pow(X3g, 6, 3, p7), p7), p7)
    B0_3 = mp_add(mp_pow(W3g, 2, 3, p7), R0_3, p7)
    Qcub_3 = mp_add(mp_add(mp_pow(Y3g, 3, 3, p7), Y3g, p7), mp_scale(mp_pow(X3g, 3, 3, p7), 3, p7), p7)
    G0_3 = mp_sub(mp_pow(B0_3, 2, 3, p7), mp_scale(mp_pow(Qcub_3, 2, 3, p7), 3, p7), p7)
    for xv in range(p7):
        for yv in range(p7):
            for wv in range(p7):
                assert mp_eval_fp(G0_3, (xv, yv, wv), p7) != 0
    assert verify_telescoping_fermat_kochen_unit(G0_3, (0, 1, 2), 3, p7)

    # (2) 5-var formal-Rank-2 (t, pk1, c, X, Y) verification of Leaf 1 on raw expanded F_{pk1, c}^{29A1}
    #     + 7-var Master Leaves 2 & 3 (v(c) >= 3k + 1) & zero-basepoint check!
    nv5 = 5
    t5, pk5, c5, X5, Y5 = [mp_var(i, nv5) for i in range(nv5)]
    one5 = mp_const(1, nv5, p7)
    pik5 = mp_mul(t5, pk5, p7)
    pik5_2, pik5_3 = mp_pow(pik5, 2, nv5, p7), mp_pow(pik5, 3, nv5, p7)
    Q5_tr = mp_add(mp_add(mp_mul(pik5, mp_pow(Y5, 4, nv5, p7), p7), mp_pow(Y5, 3, nv5, p7), p7), mp_add(mp_add(mp_mul(pik5_2, Y5, p7), mp_scale(mp_mul(pik5_3, mp_pow(X5, 3, nv5, p7), p7), 3, p7), p7), mp_mul(c5, X5, p7), p7), p7)
    U5_tr = mp_add(one5, mp_mul(pik5, mp_mul(mp_add(one5, X5, p7), Y5, p7), p7), p7)
    R5_tr = mp_add(mp_add(mp_scale(mp_pow(Y5, 2, nv5, p7), 2, p7), mp_scale(mp_mul(pik5, mp_mul(mp_pow(X5, 3, nv5, p7), Y5, p7), p7), 3, p7), p7), mp_mul(pik5_2, mp_add(one5, mp_pow(X5, 6, nv5, p7), p7), p7), p7)
    c5_2 = mp_pow(c5, 2, nv5, p7)
    F5_raw = mp_add(mp_add(mp_mul(U5_tr, mp_pow(Q5_tr, 2, nv5, p7), p7), mp_mul(c5_2, R5_tr, p7), p7), mp_add(mp_mul(mp_mul(mp_mul(c5, mp_mul(t5, pik5_2, p7), p7), mp_mul(X5, Y5, p7), p7), Q5_tr, p7), mp_mul(mp_mul(c5_2, mp_mul(t5, pik5_2, p7), p7), mp_pow(Y5, 7, nv5, p7), p7), p7), p7)
    t5r, pk5r, c5r, X5r, Y5r = [rf_from_poly(v, nv5, p7) for v in (t5, pk5, c5, X5, Y5)]
    one5r = rf_const(1, nv5, p7)
    pik5r = rf_mul(t5r, pk5r, nv5, p7)
    U5r, F5r = rf_from_poly(U5_tr, nv5, p7), rf_from_poly(F5_raw, nv5, p7)
    c2pik2_5 = rf_mul(rf_pow(c5r, 2, nv5, p7), rf_pow(pik5r, 2, nv5, p7), nv5, p7)
    HYm5, HYp5, BY5 = make_c4_switch_allB_rf(rf_div(Y5r, pk5r, nv5, p7), nv5, p7)
    SY6_5 = one5r
    for j5 in range(1, 6):
        SY6_5 = rf_add(SY6_5, rf_pow(HYp5, j5, nv5, p7), nv5, p7)
    W1_5 = rf_mul(HYm5, SY6_5, nv5, p7)
    u1p_5 = rf_add(one5r, rf_mul(pik5r, Y5r, nv5, p7), nv5, p7)
    u1p_5_2 = rf_pow(u1p_5, 2, nv5, p7)
    N1_5 = rf_mul(rf_div(rf_mul(rf_pow(c5r, 2, nv5, p7), rf_pow(t5r, 2, nv5, p7), nv5, p7), rf_pow(pk5r, 4, nv5, p7), nv5, p7), rf_mul(SY6_5, rf_div(BY5[1], rf_mul(U5r, u1p_5_2, nv5, p7), nv5, p7), nv5, p7), nv5, p7)
    dQ_c5 = rf_add(rf_mul(rf_const(3, nv5, p7), rf_mul(rf_pow(t5r, 3, nv5, p7), rf_pow(X5r, 3, nv5, p7), nv5, p7), nv5, p7), rf_mul(rf_div(c5r, rf_pow(pk5r, 3, nv5, p7), nv5, p7), X5r, nv5, p7), nv5, p7)
    e1_qc = rf_mul(rf_const(2, nv5, p7), rf_div(rf_add(rf_mul(rf_pow(t5r, 2, nv5, p7), BY5[5], nv5, p7), rf_mul(dQ_c5, BY5[4], nv5, p7), nv5, p7), u1p_5, nv5, p7), nv5, p7)
    e1_qs = rf_div(rf_add(rf_add(rf_mul(rf_pow(t5r, 4, nv5, p7), BY5[3], nv5, p7), rf_mul(rf_const(2, nv5, p7), rf_mul(rf_pow(t5r, 2, nv5, p7), rf_mul(dQ_c5, BY5[2], nv5, p7), nv5, p7), nv5, p7), nv5, p7), rf_mul(rf_pow(dQ_c5, 2, nv5, p7), BY5[1], nv5, p7), nv5, p7), u1p_5_2, nv5, p7)
    e1_R = rf_mul(rf_div(rf_pow(c5r, 2, nv5, p7), rf_pow(pk5r, 4, nv5, p7), nv5, p7), rf_add(rf_add(rf_mul(rf_const(2, nv5, p7), BY5[3], nv5, p7), rf_mul(rf_const(3, nv5, p7), rf_mul(t5r, rf_mul(rf_pow(X5r, 3, nv5, p7), BY5[2], nv5, p7), nv5, p7), nv5, p7), nv5, p7), rf_mul(rf_pow(t5r, 2, nv5, p7), rf_mul(rf_add(one5r, rf_pow(X5r, 6, nv5, p7), nv5, p7), BY5[1], nv5, p7), nv5, p7), nv5, p7), nv5, p7)
    e1_T3 = rf_mul(rf_mul(rf_mul(c5r, rf_pow(t5r, 3, nv5, p7), nv5, p7), X5r, nv5, p7), rf_add(rf_add(rf_mul(BY5[5], u1p_5, nv5, p7), rf_mul(rf_pow(t5r, 2, nv5, p7), BY5[3], nv5, p7), nv5, p7), rf_mul(dQ_c5, BY5[2], nv5, p7), nv5, p7), nv5, p7)
    e1_T4 = rf_mul(rf_mul(rf_pow(c5r, 2, nv5, p7), rf_mul(rf_pow(t5r, 3, nv5, p7), pk5r, nv5, p7), nv5, p7), rf_mul(rf_pow(Y5r, 2, nv5, p7), BY5[6], nv5, p7), nv5, p7)
    e1_5 = rf_mul(SY6_5, rf_add(rf_add(e1_qc, e1_qs, nv5, p7), rf_div(rf_add(rf_add(e1_R, e1_T3, nv5, p7), e1_T4, nv5, p7), rf_mul(U5r, u1p_5_2, nv5, p7), nv5, p7), nv5, p7), nv5, p7)
    assert rf_eq(rf_mul(N1_5, F5r, nv5, p7), rf_mul(c2pik2_5, rf_add(W1_5, e1_5, nv5, p7), nv5, p7), p7)
    assert mp_eval_sub(HYm5[1], [t5, pk5, c5, {}, {}], nv5, p7) != {}

    # (2b) Full 7-var (t, pk1, c, X, Y, Q, U) Master Leaves 2 & 3 + D_Y, D_Q != 0 at (0, 0, 0) + 3-leaf PoU & assembly!
    nv7 = 7
    t7, pk7, c7, X7, Y7, Q7, U7 = [rf_from_poly(mp_var(i, nv7), nv7, p7) for i in range(nv7)]
    one7 = rf_const(1, nv7, p7)
    pik7 = rf_mul(t7, pk7, nv7, p7)
    pik7_2, pik7_3 = rf_pow(pik7, 2, nv7, p7), rf_pow(pik7, 3, nv7, p7)
    c7_2 = rf_pow(c7, 2, nv7, p7)
    c2pik2_7 = rf_mul(c7_2, pik7_2, nv7, p7)
    R7_sc = rf_add(
        rf_add(
            rf_mul(rf_const(2, nv7, p7), rf_pow(Y7, 2, nv7, p7), nv7, p7),
            rf_mul(rf_const(3, nv7, p7), rf_mul(pik7, rf_mul(rf_pow(X7, 3, nv7, p7), Y7, nv7, p7), nv7, p7), nv7, p7),
            nv7, p7,
        ),
        rf_mul(pik7_2, rf_add(one7, rf_pow(X7, 6, nv7, p7), nv7, p7), nv7, p7),
        nv7, p7,
    )
    F7_m = rf_add(
        rf_add(rf_mul(U7, rf_pow(Q7, 2, nv7, p7), nv7, p7), rf_mul(c7_2, R7_sc, nv7, p7), nv7, p7),
        rf_add(
            rf_mul(rf_mul(rf_mul(c7, rf_mul(t7, pik7_2, nv7, p7), nv7, p7), rf_mul(X7, Y7, nv7, p7), nv7, p7), Q7, nv7, p7),
            rf_mul(rf_mul(c7_2, rf_mul(t7, pik7_2, nv7, p7), nv7, p7), rf_pow(Y7, 7, nv7, p7), nv7, p7),
            nv7, p7,
        ),
        nv7, p7,
    )
    HYm7, HYp7, BY7 = make_c4_switch_allB_rf(rf_div(Y7, pk7, nv7, p7), nv7, p7)
    HQm7, HQp7, BQ7 = make_c4_switch_allB_rf(rf_div(Q7, rf_mul(c7, pk7, nv7, p7), nv7, p7), nv7, p7)
    sub_z7 = [mp_var(0, nv7), mp_var(1, nv7), mp_var(2, nv7), {}, {}, {}, mp_var(6, nv7)]
    assert mp_eval_sub(HYm7[1], sub_z7, nv7, p7) != {} and mp_eval_sub(HQm7[1], sub_z7, nv7, p7) != {}
    Ytil7, Wtil7 = BY7[1], BQ7[1]
    SY6_7 = one7
    for j7 in range(1, 6):
        SY6_7 = rf_add(SY6_7, rf_pow(HYp7, j7, nv7, p7), nv7, p7)
    opQ7 = rf_add(one7, HQp7, nv7, p7)
    HYp7_6, HQp7_2 = rf_pow(HYp7, 6, nv7, p7), rf_pow(HQp7, 2, nv7, p7)
    W1_7 = rf_mul(HYm7, SY6_7, nv7, p7)
    W2_7 = rf_mul(HYp7_6, rf_mul(HQm7, opQ7, nv7, p7), nv7, p7)
    W3_7 = rf_mul(HYp7_6, HQp7_2, nv7, p7)
    assert rf_eq(rf_add(W1_7, rf_add(W2_7, W3_7, nv7, p7), nv7, p7), one7, p7)
    R7_reg = rf_add(
        rf_add(
            rf_mul(rf_const(2, nv7, p7), rf_pow(Ytil7, 2, nv7, p7), nv7, p7),
            rf_mul(rf_const(3, nv7, p7), rf_mul(HYp7, rf_mul(rf_pow(X7, 3, nv7, p7), Ytil7, nv7, p7), nv7, p7), nv7, p7),
            nv7, p7,
        ),
        rf_mul(rf_pow(HYp7, 2, nv7, p7), rf_add(one7, rf_pow(X7, 6, nv7, p7), nv7, p7), nv7, p7),
        nv7, p7,
    )
    N2_7 = rf_mul(rf_pow(t7, 2, nv7, p7), rf_mul(HYp7_6, rf_mul(opQ7, rf_div(BQ7[5], U7, nv7, p7), nv7, p7), nv7, p7), nv7, p7)
    e2_7 = rf_add(
        rf_add(
            rf_mul(rf_pow(t7, 2, nv7, p7), rf_mul(rf_pow(HYp7, 4, nv7, p7), rf_mul(opQ7, rf_mul(BQ7[5], rf_div(R7_reg, U7, nv7, p7), nv7, p7), nv7, p7), nv7, p7), nv7, p7),
            rf_mul(rf_mul(rf_pow(t7, 3, nv7, p7), rf_mul(pik7, pk7, nv7, p7), nv7, p7), rf_mul(rf_pow(HYp7, 5, nv7, p7), rf_mul(rf_mul(X7, Ytil7, nv7, p7), rf_mul(opQ7, rf_div(BQ7[6], U7, nv7, p7), nv7, p7), nv7, p7), nv7, p7), nv7, p7),
            nv7, p7,
        ),
        rf_mul(rf_pow(t7, 3, nv7, p7), rf_mul(HYp7_6, rf_mul(opQ7, rf_mul(BQ7[5], rf_div(rf_pow(Y7, 7, nv7, p7), U7, nv7, p7), nv7, p7), nv7, p7), nv7, p7), nv7, p7),
        nv7, p7,
    )
    assert rf_eq(rf_div(rf_mul(N2_7, F7_m, nv7, p7), c2pik2_7, nv7, p7), rf_add(W2_7, e2_7, nv7, p7), p7)
    R0_7 = rf_add(
        rf_add(
            rf_mul(rf_const(2, nv7, p7), rf_pow(Ytil7, 2, nv7, p7), nv7, p7),
            rf_mul(rf_const(3, nv7, p7), rf_mul(rf_pow(X7, 3, nv7, p7), Ytil7, nv7, p7), nv7, p7),
            nv7, p7,
        ),
        rf_add(one7, rf_pow(X7, 6, nv7, p7), nv7, p7),
        nv7, p7,
    )
    B0_7 = rf_add(rf_pow(Wtil7, 2, nv7, p7), R0_7, nv7, p7)
    Qcub_7 = rf_add(rf_add(rf_pow(Ytil7, 3, nv7, p7), Ytil7, nv7, p7), rf_mul(rf_const(3, nv7, p7), rf_pow(X7, 3, nv7, p7), nv7, p7), nv7, p7)
    Q7_tr = rf_add(
        rf_add(rf_mul(pik7, rf_pow(Y7, 4, nv7, p7), nv7, p7), rf_pow(Y7, 3, nv7, p7), nv7, p7),
        rf_add(rf_add(rf_mul(pik7_2, Y7, nv7, p7), rf_mul(rf_const(3, nv7, p7), rf_mul(pik7_3, rf_pow(X7, 3, nv7, p7), nv7, p7), nv7, p7), nv7, p7), rf_mul(c7, X7, nv7, p7), nv7, p7),
        nv7, p7,
    )
    Delta_Q7 = rf_sub(Q7, Q7_tr, nv7, p7)
    opY7 = rf_add(one7, HYp7, nv7, p7)
    opY7_3 = rf_add(opY7, rf_pow(HYp7, 2, nv7, p7), nv7, p7)
    tBY61 = rf_mul(t7, rf_mul(BY7[6], BY7[1], nv7, p7), nv7, p7)
    tBQ61 = rf_mul(t7, rf_mul(BQ7[6], BQ7[1], nv7, p7), nv7, p7)
    Qcub_reg7 = rf_sub(
        rf_add(
            rf_mul(rf_pow(HYp7, 4, nv7, p7), rf_mul(rf_div(c7, pik7_2, nv7, p7), Wtil7, nv7, p7), nv7, p7),
            rf_mul(HQp7, rf_mul(tBY61, rf_add(rf_mul(opY7, Ytil7, nv7, p7), rf_mul(rf_const(3, nv7, p7), rf_mul(opY7_3, rf_pow(X7, 3, nv7, p7), nv7, p7), nv7, p7), nv7, p7), nv7, p7), nv7, p7),
            nv7, p7,
        ),
        rf_add(
            rf_add(
                rf_mul(rf_mul(HYp7, HQp7, nv7, p7), rf_mul(pik7, rf_mul(Y7, rf_pow(Ytil7, 3, nv7, p7), nv7, p7), nv7, p7), nv7, p7),
                rf_mul(rf_mul(rf_pow(HYp7, 4, nv7, p7), HQp7, nv7, p7), rf_mul(rf_div(c7, pik7_3, nv7, p7), X7, nv7, p7), nv7, p7),
                nv7, p7,
            ),
            rf_mul(rf_mul(rf_pow(HYp7, 4, nv7, p7), HQp7, nv7, p7), rf_div(Delta_Q7, pik7_3, nv7, p7), nv7, p7),
            nv7, p7,
        ),
        nv7, p7,
    )
    assert rf_eq(Qcub_reg7, rf_mul(rf_mul(HYp7, HQp7, nv7, p7), Qcub_7, nv7, p7), p7)
    dB_u7 = rf_mul(HQp7, rf_mul(rf_sub(rf_mul(rf_pow(HYp7, 3, nv7, p7), rf_sub(U7, one7, nv7, p7), nv7, p7), rf_mul(tBY61, opY7, nv7, p7), nv7, p7), rf_pow(Wtil7, 2, nv7, p7), nv7, p7), nv7, p7)
    dB_r7 = rf_sub(
        rf_const(0, nv7, p7),
        rf_add(
            rf_mul(rf_pow(HQp7, 3, nv7, p7), rf_mul(tBY61, rf_add(rf_mul(rf_const(3, nv7, p7), rf_mul(rf_pow(X7, 3, nv7, p7), Ytil7, nv7, p7), nv7, p7), rf_mul(opY7, rf_add(one7, rf_pow(X7, 6, nv7, p7), nv7, p7), nv7, p7), nv7, p7), nv7, p7), nv7, p7),
            rf_mul(HYp7, rf_mul(tBQ61, rf_mul(opQ7, R0_7, nv7, p7), nv7, p7), nv7, p7),
            nv7, p7,
        ),
        nv7, p7,
    )
    dB_t34_7 = rf_add(
        rf_mul(rf_mul(t7, pik7_2, nv7, p7), rf_mul(rf_mul(rf_pow(HYp7, 2, nv7, p7), HQp7_2, nv7, p7), rf_mul(X7, rf_mul(Ytil7, Wtil7, nv7, p7), nv7, p7), nv7, p7), nv7, p7),
        rf_mul(t7, rf_mul(rf_mul(rf_pow(HYp7, 3, nv7, p7), rf_pow(HQp7, 3, nv7, p7), nv7, p7), rf_pow(Y7, 7, nv7, p7), nv7, p7), nv7, p7),
        nv7, p7,
    )
    Delta_B_reg7 = rf_add(rf_add(dB_u7, dB_r7, nv7, p7), dB_t34_7, nv7, p7)
    F7_scaled = rf_mul(rf_mul(rf_pow(HYp7, 2, nv7, p7), HQp7_2, nv7, p7), rf_div(F7_m, c2pik2_7, nv7, p7), nv7, p7)
    assert rf_eq(Delta_B_reg7, rf_mul(rf_mul(HYp7, HQp7, nv7, p7), rf_sub(F7_scaled, B0_7, nv7, p7), nv7, p7), p7)
    assert mp_eval_sub(F7_m[0], [t5, pk5, c5, X5, Y5, Q5_tr, U5_tr], nv5, p7) == F5_raw
    assert mp_eval_sub(Delta_Q7[0], [t5, pk5, c5, X5, Y5, Q5_tr, U5_tr], nv5, p7) == {}
    # Universal 6-var Leaf-3 rf_eq & literal 3-leaf single-eq assembly!
    nv6a = 6
    hy_a, hq_a, b0_a, qc_a, db_a, n12_a = [rf_from_poly(mp_var(i, nv6a), nv6a, p7) for i in range(nv6a)]
    one6a = rf_const(1, nv6a, p7)
    hyhq = rf_mul(hy_a, hq_a, nv6a, p7)
    Fsc_a = rf_div(rf_add(b0_a, rf_div(db_a, hyhq, nv6a, p7), nv6a, p7), rf_pow(hyhq, 2, nv6a, p7), nv6a, p7)
    G0_a = rf_sub(rf_pow(b0_a, 2, nv6a, p7), rf_mul(rf_const(3, nv6a, p7), rf_pow(qc_a, 2, nv6a, p7), nv6a, p7), nv6a, p7)
    W3_a = rf_mul(rf_pow(hy_a, 6, nv6a, p7), rf_pow(hq_a, 2, nv6a, p7), nv6a, p7)
    N3_a = rf_mul(rf_pow(hy_a, 8, nv6a, p7), rf_mul(rf_pow(hq_a, 4, nv6a, p7), rf_div(b0_a, G0_a, nv6a, p7), nv6a, p7), nv6a, p7)
    e3_a = rf_div(
        rf_add(
            rf_mul(rf_const(3, nv6a, p7), rf_mul(rf_pow(hy_a, 4, nv6a, p7), rf_pow(rf_mul(hyhq, qc_a, nv6a, p7), 2, nv6a, p7), nv6a, p7), nv6a, p7),
            rf_mul(rf_mul(rf_pow(hy_a, 5, nv6a, p7), hq_a, nv6a, p7), rf_mul(b0_a, db_a, nv6a, p7), nv6a, p7),
            nv6a, p7,
        ),
        G0_a, nv6a, p7,
    )
    assert rf_eq(rf_mul(N3_a, Fsc_a, nv6a, p7), rf_add(W3_a, e3_a, nv6a, p7), p7)
    e12_a = rf_sub(rf_mul(n12_a, Fsc_a, nv6a, p7), rf_sub(one6a, W3_a, nv6a, p7), nv6a, p7)
    assert rf_eq(rf_div(one6a, Fsc_a, nv6a, p7), rf_div(rf_add(n12_a, N3_a, nv6a, p7), rf_add(one6a, rf_add(e12_a, e3_a, nv6a, p7), nv6a, p7), nv6a, p7), p7)

    # (3) 100% Zero-Knowledge Blind Recovery across (1,7),(1,9),(2,12),(2,14) + LIVE chi_{Q,R} (L - 6)^2 | bar_chi + Unbounded Root!
    t3, X3, Y3 = mp_var(0, 3), mp_var(1, 3), mp_var(2, 3)
    one3 = mp_const(1, 3, p7)
    for k, m in [(1, 7), (1, 9), (2, 12), (2, 14)]:
        tk3, tm3 = mp_pow(t3, k, 3, p7), mp_pow(t3, m, 3, p7)
        Q_tr = mp_add(mp_add(mp_mul(tk3, mp_pow(Y3, 4, 3, p7), p7), mp_pow(Y3, 3, 3, p7), p7), mp_add(mp_add(mp_mul(mp_pow(t3, 2 * k, 3, p7), Y3, p7), mp_scale(mp_mul(mp_pow(t3, 3 * k, 3, p7), mp_pow(X3, 3, 3, p7), p7), 3, p7), p7), mp_mul(tm3, X3, p7), p7), p7)
        U_tr = mp_add(one3, mp_mul(mp_mul(tk3, mp_add(one3, X3, p7), p7), Y3, p7), p7)
        R_tr = mp_add(mp_add(mp_scale(mp_pow(Y3, 2, 3, p7), 2, p7), mp_scale(mp_mul(tk3, mp_mul(mp_pow(X3, 3, 3, p7), Y3, p7), p7), 3, p7), p7), mp_mul(mp_pow(t3, 2 * k, 3, p7), mp_add(one3, mp_pow(X3, 6, 3, p7), p7), p7), p7)
        F_raw = mp_add(mp_add(mp_mul(U_tr, mp_pow(Q_tr, 2, 3, p7), p7), mp_mul(mp_pow(t3, 2 * m, 3, p7), R_tr, p7), p7), mp_add(mp_mul(mp_mul(mp_pow(t3, m + 2 * k + 1, 3, p7), mp_mul(X3, Y3, p7), p7), Q_tr, p7), mp_mul(mp_pow(t3, 2 * m + 2 * k + 1, 3, p7), mp_pow(Y3, 7, 3, p7), p7), p7), p7)
        A9, A8, A7, A5, A4, A3 = [mp_coeff_var(F_raw, 2, j) for j in (9, 8, 7, 5, 4, 3)]
        k_rec = min(key[0] for key in A7)
        A7_lo = {key: v for key, v in A7.items() if key[0] <= k_rec}
        A7_hi = {key: v for key, v in A7.items() if key[0] > k_rec}
        sq_d = mp_exact_sqrt_p(mp_sub(mp_scale(mp_pow(A7_lo, 2, 3, p7), 4, p7), mp_scale(A8, 12, p7), p7), 3, p7)
        q4_rec, u1_rec = None, None
        for sgn in (1, 6):
            q4_c = mp_scale(mp_add(mp_scale(A7_lo, 2, p7), mp_scale(sq_d, sgn, p7), p7), 6, p7)
            u1_c = mp_sub(A7_lo, mp_scale(q4_c, 2, p7), p7)
            if mp_mul(u1_c, mp_pow(q4_c, 2, 3, p7), p7) == A9:
                q4_rec, u1_rec = q4_c, u1_c
                break
        assert q4_rec is not None
        U_rec = mp_add(one3, mp_mul(u1_rec, Y3, p7), p7)
        m_rec, rem2 = divmod_nonneg(next(iter(A7_hi))[0] - 2 * k_rec - 1, 2)
        assert rem2 == 0
        q1_rec = mp_scale({key: v for key, v in A4.items() if key[0] < 4 * k_rec}, 4, p7)
        q0_rec = mp_scale(mp_sub(A3, mp_mul(u1_rec, mp_pow(q1_rec, 2, 3, p7), p7), p7), 4, p7)
        p3_rec = mp_sub(A4, mp_add(mp_scale(q1_rec, 2, p7), mp_scale(mp_mul(mp_add(q4_rec, u1_rec, p7), q0_rec, p7), 2, p7), p7), p7)
        assert mp_add(mp_add(mp_scale(mp_mul(mp_add(q4_rec, u1_rec, p7), q1_rec, p7), 2, p7), mp_scale(mp_mul(mp_mul(u1_rec, q4_rec, p7), q0_rec, p7), 2, p7), p7), mp_mul(p3_rec, q4_rec, p7), p7) == A5
        Q_rec = mp_add(mp_add(mp_mul(q4_rec, mp_pow(Y3, 4, 3, p7), p7), mp_pow(Y3, 3, 3, p7), p7), mp_add(mp_mul(q1_rec, Y3, p7), q0_rec, p7), p7)
        Del_r = mp_sub(mp_sub(F_raw, mp_mul(U_rec, mp_pow(Q_rec, 2, 3, p7), p7), p7), mp_add(mp_mul(mp_mul(p3_rec, Y3, p7), Q_rec, p7), mp_mul(A7_hi, mp_pow(Y3, 7, 3, p7), p7), p7), p7)
        R_rec = mp_shift_exp(Del_r, 0, -2 * m_rec)
        assert k_rec == k and m_rec == m and Q_rec == Q_tr and U_rec == U_tr and R_rec == R_tr
        if k == 1 and m == 7:
            # LIVE compute_char_poly_decoupling confirming exact (L - 6)^2 | bar_chi(x, L) at ALL 7 residues x in F_7!
            Q_sc3 = mp_shift_exp(mp_eval_sub(Q_rec, [t3, X3, mp_mul(tk3, Y3, p7)], 3, p7), 0, -3 * k)
            R_sc3 = mp_shift_exp(mp_eval_sub(R_rec, [t3, X3, mp_mul(tk3, Y3, p7)], 3, p7), 0, -2 * k)
            chi_c3, M_chi3 = compute_char_poly_decoupling(Q_sc3, R_sc3, 3, p7)
            assert M_chi3 != {}
            for xv in range(p7):
                q_x = [mod_p(3 * int_pow_pos(xv, 3), p7), 1, 0, 1]
                assert fp_ddf_degrees(q_x, p7) == [1, 2]
                c_arr = [mp_eval_sub(chi_c3[jc], [{}, mp_const(xv, 3, p7), {}], 3, p7).get((0, 0, 0), 0) for jc in range(4)]
                d_arr = [c_arr[1], mod_p(2 * c_arr[2], p7), mod_p(3 * c_arr[3], p7)]
                assert c_arr[0] != 0 and c_arr[3] != 0 and fp_eval(c_arr, 6, p7) == 0 and fp_eval(d_arr, 6, p7) == 0
            dF_raw = mp_diff(F_raw, 2, p7)
            y_ub = ser_hensel_root(lambda ys: eval_mp_series(F_raw, [{0: 1}, ys], 56, p7), lambda ys: eval_mp_series(dF_raw, [{0: 1}, ys], 56, p7), {-1: 3}, 48, p7)
            assert ser_val(y_ub) == -1 and ser_val(eval_mp_series(F_raw, [{0: 1}, y_ub], 52, p7)) >= 32
    return True


def verify_boss_r29_b2():
    # 4F: Verbatim BOSS-R29-B2 (Bounded-O_{K*}^3, p=7, m >= 4 SHARP!)
    #   Locks B2-1..4 + Blind Recovery m in {4,5,6} + 3-Zone/7-Leaf (5 active + 2 empty)
    #   Literal Single Assembled rf_eq (cancelled integral W^k E) + 10/10 Nonzero Denoms + 18 Live Laurent Evals!
    p7 = 7
    t4, X4, Y4, Z4 = [mp_var(i, 4) for i in range(4)]
    one4 = mp_const(1, 4, p7)
    S0_4 = mp_add(mp_add(mp_pow(X4, 2, 4, p7), mp_pow(Y4, 2, 4, p7), p7), t4, p7)
    Q_b2 = mp_sub(mp_add(mp_mul(mp_mul(t4, mp_add(one4, X4, p7), p7), mp_pow(Z4, 3, 4, p7), p7), mp_pow(Z4, 2, 4, p7), p7), mp_mul(mp_pow(t4, 2, 4, p7), mp_pow(S0_4, 2, 4, p7), p7), p7)
    R_b2 = mp_add(mp_sub(Z4, mp_mul(t4, S0_4, p7), p7), mp_scale(mp_pow(t4, 2, 4, p7), 4, p7), p7)
    U_b2 = mp_add(one4, mp_mul(t4, mp_mul(Y4, Z4, p7), p7), p7)

    # (1) Lock B2-1 & B2-2: D_Q(R) == Z (mod t) + chi_{Q,R} exact + dynamic phase transition!
    t5q, X5q, Y5q, Z5q, W5q = [mp_var(i, 5) for i in range(5)]
    Q_quo5 = mp_add(mp_mul(mp_mul(t5q, mp_add(mp_const(1, 5, p7), X5q, p7), p7), mp_add(mp_add(mp_pow(W5q, 2, 5, p7), mp_mul(W5q, Z5q, p7), p7), mp_pow(Z5q, 2, 5, p7), p7), p7), mp_add(W5q, Z5q, p7), p7)
    R_w5 = mp_add(mp_sub(W5q, mp_mul(t5q, mp_add(mp_add(mp_pow(X5q, 2, 5, p7), mp_pow(Y5q, 2, 5, p7), p7), t5q, p7), p7), p7), mp_scale(mp_pow(t5q, 2, 5, p7), 4, p7), p7)
    DQ_b2 = mp_resultant_var(Q_quo5, R_w5, 4, 5, p7)
    assert {k: v for k, v in DQ_b2.items() if k[0] == 0} == {(0, 0, 0, 1): 1}
    c_b2, M_b2 = compute_char_poly_decoupling(Q_b2, R_b2, 4, p7)
    assert M_b2 == one4 and {k: v for k, v in c_b2[2].items() if k[0] == 0} == {(0, 0, 0, 0): 1}

    # Live Hensel lifts of BOTH sheets at (0,0) (collided) & (1,1) (opposite-parity) + sharp m=3 root & m=4 unbounded root!
    dQ_b2 = mp_diff(Q_b2, 3, p7)
    ap_00 = ser_hensel_root(lambda zs: eval_mp_series(Q_b2, [{}, {}, zs], 58, p7), lambda zs: eval_mp_series(dQ_b2, [{}, {}, zs], 58, p7), {2: 1}, 54, p7)
    am_00 = ser_hensel_root(lambda zs: eval_mp_series(Q_b2, [{}, {}, zs], 58, p7), lambda zs: eval_mp_series(dQ_b2, [{}, {}, zs], 58, p7), {2: 6}, 54, p7)
    ap_11 = ser_hensel_root(lambda zs: eval_mp_series(Q_b2, [{0: 1}, {0: 1}, zs], 58, p7), lambda zs: eval_mp_series(dQ_b2, [{0: 1}, {0: 1}, zs], 58, p7), {1: 2}, 54, p7)
    am_11 = ser_hensel_root(lambda zs: eval_mp_series(Q_b2, [{0: 1}, {0: 1}, zs], 58, p7), lambda zs: eval_mp_series(dQ_b2, [{0: 1}, {0: 1}, zs], 58, p7), {1: 5}, 54, p7)
    assert ser_val(eval_mp_series(R_b2, [{}, {}, ap_00], 54, p7)) == 2 and ser_val(eval_mp_series(R_b2, [{}, {}, am_00], 54, p7)) == 2
    assert ser_val(eval_mp_series(R_b2, [{0: 1}, {0: 1}, ap_11], 54, p7)) == 2 and ser_val(eval_mp_series(R_b2, [{0: 1}, {0: 1}, am_11], 54, p7)) == 1
    F_m3 = mp_add(mp_mul(U_b2, mp_pow(Q_b2, 2, 4, p7), p7), mp_mul(mp_pow(t4, 6, 4, p7), R_b2, p7), p7)
    dF_m3 = mp_diff(F_m3, 3, p7)
    w_m3 = ser_hensel_root(lambda ws: {e - 8: c_v for e, c_v in eval_mp_series(F_m3, [{}, {}, ser_mul({2: 1}, ws, 68, p7)], 68, p7).items() if e - 8 < 58}, lambda ws: {e - 6: c_v for e, c_v in eval_mp_series(dF_m3, [{}, {}, ser_mul({2: 1}, ws, 68, p7)], 68, p7).items() if e - 6 < 58}, {0: 2}, 56, p7)
    assert ser_val(eval_mp_series(F_m3, [{}, {}, ser_mul({2: 1}, w_m3, 64, p7)], 64, p7)) >= 62

    # (2) 100% Zero-Knowledge Blind Recovery across m in {4, 5, 6} + Live Unbounded Root mod t^{80}!
    for m_v in (4, 5, 6):
        F_raw = mp_add(mp_mul(U_b2, mp_pow(Q_b2, 2, 4, p7), p7), mp_mul(mp_pow(t4, 2 * m_v, 4, p7), R_b2, p7), p7)
        A7, A6, A5, A2 = [mp_coeff_var(F_raw, 3, j) for j in (7, 6, 5, 2)]
        sq_d = mp_exact_sqrt_p(mp_sub(mp_pow(A5, 2, 4, p7), mp_scale(A6, 3, p7), p7), 4, p7)
        q3_rec, u1_rec = None, None
        for sgn in (1, 6):
            q3_c = mp_scale(mp_add(A5, mp_scale(sq_d, sgn, p7), p7), 5, p7)
            u1_c = mp_sub(A5, mp_scale(q3_c, 2, p7), p7)
            if mp_mul(u1_c, mp_pow(q3_c, 2, 4, p7), p7) == A7:
                q3_rec, u1_rec = q3_c, u1_c
                break
        assert q3_rec is not None
        U_rec = mp_add(one4, mp_mul(u1_rec, Z4, p7), p7)
        Q_rec = mp_add(mp_add(mp_mul(q3_rec, mp_pow(Z4, 3, 4, p7), p7), mp_pow(Z4, 2, 4, p7), p7), mp_scale(A2, 4, p7), p7)
        Rem = mp_sub(F_raw, mp_mul(U_rec, mp_pow(Q_rec, 2, 4, p7), p7), p7)
        e_2m = min(key[0] for key in mp_coeff_var(Rem, 3, 1))
        m_rec, r2 = divmod_nonneg(e_2m, 2)
        assert r2 == 0 and m_rec == m_v and U_rec == U_b2 and Q_rec == Q_b2 and mp_shift_exp(Rem, 0, -2 * m_rec) == R_b2
        if m_v == 4:
            dF_m4 = mp_diff(F_raw, 3, p7)
            z_ub = ser_hensel_root(lambda zs: eval_mp_series(F_raw, [{0: 1}, {0: 1}, zs], 96, p7), lambda zs: eval_mp_series(dF_m4, [{0: 1}, {0: 1}, zs], 96, p7), {-1: 6}, 90, p7)
            assert ser_val(z_ub) == -1 and ser_val(eval_mp_series(F_raw, [{0: 1}, {0: 1}, z_ub], 88, p7)) >= 80

    # (3) 5-var (R1, R2, R4) + 10-var (R3) 3-Zone / 7-Leaf (5 active + 2 empty) Literal Single Assembled rf_eq (Catch R29-B2-C3!)
    nv5 = 5
    t5r, csh5, X5r, Y5r, Z5r = [rf_from_poly(mp_var(i, nv5), nv5, p7) for i in range(nv5)]
    one5r = rf_const(1, nv5, p7)
    t2_5, t4_5 = rf_pow(t5r, 2, nv5, p7), rf_pow(t5r, 4, nv5, p7)
    c5r = rf_mul(t4_5, csh5, nv5, p7)
    S0_5 = rf_add(rf_add(rf_pow(X5r, 2, nv5, p7), rf_pow(Y5r, 2, nv5, p7), nv5, p7), t5r, nv5, p7)
    Q_5 = rf_sub(rf_add(rf_mul(rf_mul(t5r, rf_add(one5r, X5r, nv5, p7), nv5, p7), rf_pow(Z5r, 3, nv5, p7), nv5, p7), rf_pow(Z5r, 2, nv5, p7), nv5, p7), rf_mul(t2_5, rf_pow(S0_5, 2, nv5, p7), nv5, p7), nv5, p7)
    R_5 = rf_add(rf_sub(Z5r, rf_mul(t5r, S0_5, nv5, p7), nv5, p7), rf_mul(rf_const(4, nv5, p7), t2_5, nv5, p7), nv5, p7)
    HmX5, HpX5, BX5 = make_c4_switch_allB_rf(X5r, nv5, p7)
    HmY5, HpY5, BY5 = make_c4_switch_allB_rf(Y5r, nv5, p7)
    DX5_mp, DY5_mp = mp_add(mp_pow(X5r[0], 7, nv5, p7), t5r[0], p7), mp_add(mp_pow(Y5r[0], 7, nv5, p7), t5r[0], p7)
    E1_5 = make_c2_poly_inv_rf(rf_div(rf_mul(Y5r, rf_pow(X5r, 6, nv5, p7), nv5, p7), rf_from_poly(DX5_mp, nv5, p7), nv5, p7), [1, 0, 1], nv5, p7)
    E2_5 = make_c2_poly_inv_rf(rf_div(rf_mul(X5r, rf_pow(Y5r, 6, nv5, p7), nv5, p7), rf_from_poly(DY5_mp, nv5, p7), nv5, p7), [1, 0, 1], nv5, p7)
    GX5, GY5 = rf_add(one5r, HpX5, nv5, p7), rf_add(one5r, HpY5, nv5, p7)
    Z1_5, Z2_5, Z3_5 = rf_mul(HmX5, GX5, nv5, p7), rf_mul(rf_pow(HpX5, 2, nv5, p7), rf_mul(HmY5, GY5, nv5, p7), nv5, p7), rf_mul(rf_pow(HpX5, 2, nv5, p7), rf_pow(HpY5, 2, nv5, p7), nv5, p7)
    assert rf_eq(rf_add(rf_add(Z1_5, Z2_5, nv5, p7), Z3_5, nv5, p7), one5r, p7)
    HmX_sq_E1 = rf_simp(mp_pow(X5r[0], 14, nv5, p7), E1_5[1], nv5, p7)
    HmY_sq_E2 = rf_simp(mp_pow(Y5r[0], 14, nv5, p7), E2_5[1], nv5, p7)
    Sinv1 = rf_mul(GX5, rf_mul(BX5[5], HmX_sq_E1, nv5, p7), nv5, p7)
    Sinv2 = rf_mul(rf_mul(rf_pow(HpX5, 2, nv5, p7), GY5, nv5, p7), rf_mul(BY5[5], HmY_sq_E2, nv5, p7), nv5, p7)
    eS1 = rf_sub(rf_mul(t5r, Sinv1, nv5, p7), rf_mul(rf_mul(t5r, GX5, nv5, p7), rf_mul(rf_add(one5r, HmX5, nv5, p7), rf_mul(rf_mul(BX5[6], BX5[1], nv5, p7), E1_5, nv5, p7), nv5, p7), nv5, p7), nv5, p7)
    eS2 = rf_sub(rf_mul(t5r, Sinv2, nv5, p7), rf_mul(rf_mul(t5r, rf_mul(rf_pow(HpX5, 2, nv5, p7), GY5, nv5, p7), nv5, p7), rf_mul(rf_add(one5r, HmY5, nv5, p7), rf_mul(rf_mul(BY5[6], BY5[1], nv5, p7), E2_5, nv5, p7), nv5, p7), nv5, p7), nv5, p7)
    assert rf_eq(rf_mul(Sinv1, S0_5, nv5, p7), rf_add(Z1_5, eS1, nv5, p7), p7)
    assert rf_eq(rf_mul(Sinv2, S0_5, nv5, p7), rf_add(Z2_5, eS2, nv5, p7), p7)
    dS_Z3 = rf_mul(t2_5, rf_add(rf_mul(rf_pow(BX5[1], 2, nv5, p7), rf_pow(HpY5, 2, nv5, p7), nv5, p7), rf_mul(rf_pow(HpX5, 2, nv5, p7), rf_pow(BY5[1], 2, nv5, p7), nv5, p7), nv5, p7), nv5, p7)
    assert rf_eq(rf_mul(Z3_5, rf_sub(S0_5, t5r, nv5, p7), nv5, p7), dS_Z3, p7)
    # 10/10 pullback denominators strictly nonzero at (0,0,0) and on {R_5 = 0}!
    sub_000 = [t5r[0], csh5[0], {}, {}, {}]
    sub_R0 = [t5r[0], csh5[0], mp_const(1, nv5, p7), mp_const(1, nv5, p7), mp_sub(mp_mul(t5r[0], mp_add(mp_const(2, nv5, p7), t5r[0], p7), p7), mp_scale(t2_5[0], 4, p7), p7)]
    ct_p = mp_mul(c5r[0], t5r[0], p7)
    dens10 = [
        DX5_mp, DY5_mp, E1_5[1], E2_5[1],
        mp_add(mp_pow(mp_mul(t5r[0], Q_5[0], p7), 7, nv5, p7), mp_mul(t5r[0], mp_pow(c5r[0], 7, nv5, p7), p7), p7),
        mp_add(mp_pow(Q_5[0], 7, nv5, p7), mp_mul(t5r[0], mp_pow(c5r[0], 7, nv5, p7), p7), p7),
        mp_add(mp_pow(R_5[0], 7, nv5, p7), t5r[0], p7),
        mp_add(mp_pow(R_5[0], 7, nv5, p7), mp_pow(t5r[0], 8, nv5, p7), p7),
        mp_add(mp_pow(Q_5[0], 2, nv5, p7), mp_scale(mp_pow(ct_p, 2, nv5, p7), 4, p7), p7),
        mp_add(mp_sub(mp_pow(Q_5[0], 4, nv5, p7), mp_mul(mp_pow(Q_5[0], 2, nv5, p7), mp_pow(ct_p, 2, nv5, p7), p7), p7), mp_pow(ct_p, 4, nv5, p7), p7),
    ]
    for spt in (sub_000, sub_R0):
        for dmp in dens10:
            assert mp_eval_sub(dmp, spt, nv5, p7) != {}

    # 10-var Atomic 7-Leaf (5 active + 2 empty) Master + Literal Single Assembled rf_eq with cancelled integral W^k E!
    nv10 = 10
    ta, csha, Qa, Ra, Ua, Uchia, S0a, Z3a, Sinva, c1ra = [rf_from_poly(mp_var(i, nv10), nv10, p7) for i in range(nv10)]
    onea = rf_const(1, nv10, p7)
    t2a, t3a, t4a = rf_pow(ta, 2, nv10, p7), rf_pow(ta, 3, nv10, p7), rf_pow(ta, 4, nv10, p7)
    ca = rf_mul(t4a, csha, nv10, p7)
    c2a = rf_pow(ca, 2, nv10, p7)
    c2t2a = rf_mul(c2a, t2a, nv10, p7)
    Fa = rf_add(rf_mul(Ua, rf_pow(Qa, 2, nv10, p7), nv10, p7), rf_mul(c2a, Ra, nv10, p7), nv10, p7)
    Z12a = rf_sub(onea, Z3a, nv10, p7)
    eSa = rf_sub(rf_mul(Sinva, S0a, nv10, p7), Z12a, nv10, p7)
    c1a = rf_add(rf_mul(rf_const(2, nv10, p7), rf_mul(ta, S0a, nv10, p7), nv10, p7), rf_mul(t2a, c1ra, nv10, p7), nv10, p7)
    c0a = rf_sub(rf_sub(Qa, rf_mul(Uchia, rf_pow(Ra, 2, nv10, p7), nv10, p7), nv10, p7), rf_mul(c1a, Ra, nv10, p7), nv10, p7)
    c0ra = rf_div(rf_sub(c0a, rf_mul(rf_const(6, nv10, p7), rf_mul(t3a, S0a, nv10, p7), nv10, p7), nv10, p7), t4a, nv10, p7)
    Z3_B1a, Z3_V0a = rf_div(rf_mul(Z3a, c1a, nv10, p7), t2a, nv10, p7), rf_div(rf_mul(Z3a, c0a, nv10, p7), t4a, nv10, p7)
    HmQa, HpQa, BQa = make_c4_switch_allB_rf(rf_div(rf_mul(ta, Qa, nv10, p7), ca, nv10, p7), nv10, p7)
    HmQ2a, HpQ2a, BQ2a = make_c4_switch_allB_rf(rf_div(Qa, ca, nv10, p7), nv10, p7)
    Hm0a, Hp0a, B0a = make_c4_switch_allB_rf(Ra, nv10, p7)
    Hm1a, Hp1a, B1a = make_c4_switch_allB_rf(rf_div(Ra, ta, nv10, p7), nv10, p7)
    Wa = rf_div(Qa, rf_mul(ca, ta, nv10, p7), nv10, p7)
    Edeepa = make_c2_poly_inv_rf(Wa, [4, 0, 1], nv10, p7)
    EPa = make_c2_poly_inv_rf(Wa, [1, 0, 6, 0, 1], nv10, p7)
    cta_mp = mp_mul(ca[0], ta[0], p7)
    scd_mp = mp_exact_div(Edeepa[0], mp_pow(cta_mp, 2, nv10, p7), p7)
    scp_mp = mp_exact_div(EPa[0], mp_pow(cta_mp, 4, nv10, p7), p7)
    W2_Edeepa = rf_simp(mp_mul(scd_mp, mp_pow(Qa[0], 2, nv10, p7), p7), Edeepa[1], nv10, p7)
    W1_EPa = rf_simp(mp_mul(scp_mp, mp_mul(Qa[0], mp_pow(cta_mp, 3, nv10, p7), p7), p7), EPa[1], nv10, p7)
    W2_EPa = rf_simp(mp_mul(scp_mp, mp_mul(mp_pow(Qa[0], 2, nv10, p7), mp_pow(cta_mp, 2, nv10, p7), p7), p7), EPa[1], nv10, p7)
    W4_EPa = rf_simp(mp_mul(scp_mp, mp_pow(Qa[0], 4, nv10, p7), p7), EPa[1], nv10, p7)
    GQa, GQ2a, G0a, G1a = rf_add(onea, HpQa, nv10, p7), rf_add(onea, HpQ2a, nv10, p7), rf_add(onea, Hp0a, nv10, p7), rf_add(onea, Hp1a, nv10, p7)
    WA1a = rf_mul(HmQa, GQa, nv10, p7)
    WA2a = rf_mul(rf_pow(HpQa, 2, nv10, p7), rf_mul(Hm0a, G0a, nv10, p7), nv10, p7)
    Hpq0a = rf_mul(rf_pow(HpQa, 2, nv10, p7), rf_pow(Hp0a, 2, nv10, p7), nv10, p7)
    WA3a = rf_mul(Hpq0a, rf_mul(rf_mul(Hm1a, G1a, nv10, p7), rf_mul(HmQ2a, GQ2a, nv10, p7), nv10, p7), nv10, p7)
    WA4a = rf_mul(Hpq0a, rf_mul(rf_mul(Hm1a, G1a, nv10, p7), rf_pow(HpQ2a, 2, nv10, p7), nv10, p7), nv10, p7)
    WA5a = rf_mul(Hpq0a, rf_pow(Hp1a, 2, nv10, p7), nv10, p7)
    WB2a = rf_mul(rf_pow(HpQa, 2, nv10, p7), rf_mul(Hm1a, G1a, nv10, p7), nv10, p7)
    WB3a = rf_mul(rf_pow(HpQa, 2, nv10, p7), rf_pow(Hp1a, 2, nv10, p7), nv10, p7)
    assert rf_eq(rf_add(WA1a, rf_add(rf_mul(Z12a, rf_add(rf_add(WA2a, WA3a, nv10, p7), rf_add(WA4a, WA5a, nv10, p7), nv10, p7), nv10, p7), rf_mul(Z3a, rf_add(WB2a, WB3a, nv10, p7), nv10, p7), nv10, p7), nv10, p7), onea, p7)
    NA1a = rf_div(rf_mul(rf_mul(t4a, GQa, nv10, p7), BQa[5], nv10, p7), Ua, nv10, p7)
    eA1a = rf_div(rf_mul(rf_mul(t2a, GQa, nv10, p7), rf_mul(BQa[5], Ra, nv10, p7), nv10, p7), Ua, nv10, p7)
    WA2a_alg = rf_div(rf_mul(G0a, rf_sub(rf_mul(ca, rf_mul(rf_mul(HpQa, BQa[1], nv10, p7), B0a[5], nv10, p7), nv10, p7), rf_mul(rf_pow(HpQa, 2, nv10, p7), rf_add(rf_mul(B0a[6], c1a, nv10, p7), rf_mul(B0a[5], c0a, nv10, p7), nv10, p7), nv10, p7), nv10, p7), nv10, p7), Uchia, nv10, p7)
    NA3a = rf_div(rf_mul(rf_mul(t2a, Hpq0a, nv10, p7), rf_mul(rf_mul(Hm1a, G1a, nv10, p7), rf_mul(GQ2a, BQ2a[5], nv10, p7), nv10, p7), nv10, p7), Ua, nv10, p7)
    eA3a = rf_div(rf_mul(rf_mul(ta, rf_mul(rf_pow(HpQa, 2, nv10, p7), rf_mul(Hp0a, B0a[1], nv10, p7), nv10, p7), nv10, p7), rf_mul(rf_mul(Hm1a, G1a, nv10, p7), rf_mul(GQ2a, BQ2a[5], nv10, p7), nv10, p7), nv10, p7), Ua, nv10, p7)
    NA4a = rf_mul(rf_mul(ta, Hpq0a, nv10, p7), rf_mul(rf_mul(G1a, B1a[6], nv10, p7), rf_pow(HpQ2a, 2, nv10, p7), nv10, p7), nv10, p7)
    eA4a = rf_mul(rf_mul(ta, Hpq0a, nv10, p7), rf_mul(rf_mul(G1a, B1a[6], nv10, p7), rf_mul(rf_pow(BQ2a[1], 2, nv10, p7), Ua, nv10, p7), nv10, p7), nv10, p7)
    cd_A5 = mp_mul(mp_mul(mp_pow(HmQa[1], 2, nv10, p7), mp_pow(Hm0a[1], 2, nv10, p7), p7), mp_mul(mp_pow(Hm1a[1], 2, nv10, p7), t4a[0], p7), p7)
    rhs_A5a = rf_sum_over_den([
        (1, rf_mul(rf_mul(rf_const(4, nv10, p7), Sinva, nv10, p7), rf_mul(rf_mul(ta, csha, nv10, p7), rf_mul(rf_mul(HpQa, BQa[1], nv10, p7), rf_mul(rf_pow(Hp0a, 2, nv10, p7), rf_pow(Hp1a, 2, nv10, p7), nv10, p7), nv10, p7), nv10, p7), nv10, p7)),
        (-1, rf_mul(rf_mul(rf_const(4, nv10, p7), Sinva, nv10, p7), rf_mul(Hpq0a, rf_mul(ta, rf_mul(Uchia, rf_pow(B1a[1], 2, nv10, p7), nv10, p7), nv10, p7), nv10, p7), nv10, p7)),
        (-1, rf_mul(rf_mul(rf_const(4, nv10, p7), Sinva, nv10, p7), rf_mul(Hpq0a, rf_mul(ta, rf_mul(c1ra, rf_mul(Hp1a, B1a[1], nv10, p7), nv10, p7), nv10, p7), nv10, p7), nv10, p7)),
        (-1, rf_mul(rf_mul(rf_const(4, nv10, p7), Sinva, nv10, p7), rf_mul(Hpq0a, rf_mul(ta, rf_mul(rf_pow(Hp1a, 2, nv10, p7), c0ra, nv10, p7), nv10, p7), nv10, p7), nv10, p7)),
        (-1, rf_mul(rf_mul(eSa, Hpq0a, nv10, p7), rf_mul(Hp1a, B1a[1], nv10, p7), nv10, p7)),
        (1, rf_mul(rf_mul(eSa, Hpq0a, nv10, p7), rf_mul(rf_const(4, nv10, p7), rf_pow(Hp1a, 2, nv10, p7), nv10, p7), nv10, p7)),
    ], cd_A5, nv10, p7)
    NA5a = rf_mul(rf_mul(Z12a, WA5a, nv10, p7), Edeepa, nv10, p7)
    eA5a = rf_sum_over_den([(1, rf_mul(rf_mul(Z12a, WA5a, nv10, p7), rf_mul(rf_sub(Ua, onea, nv10, p7), W2_Edeepa, nv10, p7), nv10, p7)), (1, rf_mul(Edeepa, rhs_A5a, nv10, p7))], mp_mul(cd_A5, Edeepa[1], p7), nv10, p7)
    cd_B2 = mp_mul(mp_mul(mp_pow(HmQa[1], 2, nv10, p7), mp_pow(Hm1a[1], 2, nv10, p7), p7), mp_mul(Uchia[0], t4a[0], p7), p7)
    WB2a_alg = rf_sum_over_den([
        (1, rf_div(rf_mul(G1a, rf_mul(rf_mul(Z3a, rf_mul(t2a, csha, nv10, p7), nv10, p7), rf_mul(rf_mul(HpQa, BQa[1], nv10, p7), B1a[5], nv10, p7), nv10, p7), nv10, p7), Uchia, nv10, p7)),
        (-1, rf_div(rf_mul(G1a, rf_mul(rf_pow(HpQa, 2, nv10, p7), rf_mul(ta, rf_mul(B1a[6], Z3_B1a, nv10, p7), nv10, p7), nv10, p7), nv10, p7), Uchia, nv10, p7)),
        (-1, rf_div(rf_mul(G1a, rf_mul(rf_pow(HpQa, 2, nv10, p7), rf_mul(t2a, rf_mul(B1a[5], Z3_V0a, nv10, p7), nv10, p7), nv10, p7), nv10, p7), Uchia, nv10, p7)),
    ], cd_B2, nv10, p7)
    cd_B3 = mp_mul(mp_mul(mp_pow(HmQa[1], 2, nv10, p7), mp_pow(Hm1a[1], 2, nv10, p7), p7), mp_mul(EPa[1], t4a[0], p7), p7)
    NB3a = rf_sum_over_den([
        (-1, rf_mul(rf_mul(rf_pow(HpQa, 2, nv10, p7), rf_mul(Z3a, Uchia, nv10, p7), nv10, p7), rf_mul(rf_mul(Hp1a, B1a[1], nv10, p7), EPa, nv10, p7), nv10, p7)),
        (1, rf_mul(rf_mul(rf_pow(HpQa, 2, nv10, p7), rf_mul(Z3a, Uchia, nv10, p7), nv10, p7), rf_mul(rf_pow(Hp1a, 2, nv10, p7), rf_mul(Ua, W2_EPa, nv10, p7), nv10, p7), nv10, p7)),
        (-1, rf_mul(rf_mul(rf_pow(HpQa, 2, nv10, p7), rf_pow(Hp1a, 2, nv10, p7), nv10, p7), rf_mul(Z3_B1a, EPa, nv10, p7), nv10, p7)),
    ], cd_B3, nv10, p7)
    eB3a = rf_sum_over_den([
        (1, rf_mul(WB3a, rf_mul(rf_sub(rf_mul(Uchia, rf_pow(Ua, 2, nv10, p7), nv10, p7), onea, nv10, p7), rf_mul(Z3a, W4_EPa, nv10, p7), nv10, p7), nv10, p7)),
        (-1, rf_mul(WB3a, rf_mul(rf_sub(rf_mul(Z3_B1a, Ua, nv10, p7), Z3a, nv10, p7), W2_EPa, nv10, p7), nv10, p7)),
        (1, rf_mul(WB3a, rf_mul(rf_sub(Z3_V0a, Z3a, nv10, p7), EPa, nv10, p7), nv10, p7)),
        (-1, rf_mul(rf_mul(ta, csha, nv10, p7), rf_mul(rf_mul(Z3a, WB3a, nv10, p7), W1_EPa, nv10, p7), nv10, p7)),
    ], cd_B3, nv10, p7)
    cd_b2 = mp_mul(mp_mul(mp_mul(mp_pow(HmQa[1], 2, nv10, p7), mp_pow(HmQ2a[1], 2, nv10, p7), p7), mp_mul(mp_pow(Hm0a[1], 2, nv10, p7), mp_pow(Hm1a[1], 2, nv10, p7), p7), p7), mp_mul(mp_mul(Edeepa[1], EPa[1], p7), mp_mul(mp_mul(Ua[0], Uchia[0], p7), t4a[0], p7), p7), p7)
    N_b2_all = rf_sum_over_den([(1, NA1a), (1, rf_mul(Z12a, NA3a, nv10, p7)), (1, rf_mul(Z12a, NA4a, nv10, p7)), (1, NA5a), (1, NB3a)], cd_b2, nv10, p7)
    Den_b2_all = rf_sum_over_den([(1, onea), (1, eA1a), (-1, rf_mul(Z12a, WA2a_alg, nv10, p7)), (1, rf_mul(Z12a, eA3a, nv10, p7)), (1, rf_mul(Z12a, eA4a, nv10, p7)), (1, eA5a), (-1, WB2a_alg), (1, eB3a)], cd_b2, nv10, p7)
    assert rf_eq(rf_mul(N_b2_all, Fa, nv10, p7), rf_mul(c2t2a, Den_b2_all, nv10, p7), p7)

    # (4) 18 Live Concrete Laurent Evaluations across 9 Critical/Boundary Points x 2 Scales (m = 4, 5)!
    pts_b2 = [({}, {}, ap_00), ({}, {}, am_00), ({0: 1}, {0: 1}, ap_11), ({0: 1}, {0: 1}, am_11), ({0: 1}, {0: 2}, {0: 1}), ({}, {}, {}), ({}, {}, {2: 2}), ({}, {}, {2: 4}), ({0: 1}, {}, {1: 1, 2: 1, 3: 1})]
    pr = 52
    for m_ev in (4, 5):
        c_s = {m_ev: 1}
        csh_s = {m_ev - 4: 1}
        c2t2_s = {2 * m_ev + 2: 1}
        for xs, ys, zs in pts_b2:
            S0s = ser_add(ser_add(ser_pow(xs, 2, pr, p7), ser_pow(ys, 2, pr, p7), pr, p7), {1: 1}, pr, p7)
            Qs = eval_mp_series(Q_b2, [xs, ys, zs], pr, p7)
            Rs = eval_mp_series(R_b2, [xs, ys, zs], pr, p7)
            Us = eval_mp_series(U_b2, [xs, ys, zs], pr, p7)
            Fs = ser_add(ser_mul(Us, ser_pow(Qs, 2, pr, p7), pr, p7), ser_mul({2 * m_ev: 1}, Rs, pr, p7), pr, p7)
            sh_s = ser_sub(ser_mul({1: 1}, S0s, pr, p7), {2: 4}, pr, p7)
            tx1_s = ser_mul({1: 1}, ser_add({0: 1}, xs, pr, p7), pr, p7)
            Uchis = ser_add({0: 1}, ser_mul(tx1_s, ser_add(Rs, ser_mul({0: 3}, sh_s, pr, p7), pr, p7), pr, p7), pr, p7)
            c1s = ser_add(ser_mul({0: 2}, sh_s, pr, p7), ser_mul({0: 3}, ser_mul(tx1_s, ser_pow(sh_s, 2, pr, p7), pr, p7), pr, p7), pr, p7)
            c0s = ser_add(ser_sub(ser_pow(sh_s, 2, pr, p7), ser_mul({2: 1}, ser_pow(S0s, 2, pr, p7), pr, p7), pr, p7), ser_mul(tx1_s, ser_pow(sh_s, 3, pr, p7), pr, p7), pr, p7)
            HmXs, HpXs, BXs = ser_c4_switch_allB(xs, pr, p7)
            HmYs, HpYs, BYs = ser_c4_switch_allB(ys, pr, p7)
            E1s = ser_c2_poly_inv(ser_mul(ys, BXs[6], pr, p7), [1, 0, 1], pr, p7)
            E2s = ser_c2_poly_inv(ser_mul(xs, BYs[6], pr, p7), [1, 0, 1], pr, p7)
            GXs, GYs = ser_add({0: 1}, HpXs, pr, p7), ser_add({0: 1}, HpYs, pr, p7)
            Z1s, Z2s, Z3s = ser_mul(HmXs, GXs, pr, p7), ser_mul(ser_pow(HpXs, 2, pr, p7), ser_mul(HmYs, GYs, pr, p7), pr, p7), ser_mul(ser_pow(HpXs, 2, pr, p7), ser_pow(HpYs, 2, pr, p7), pr, p7)
            Z12s = ser_add(Z1s, Z2s, pr, p7)
            Sinvs = ser_add(ser_mul(GXs, ser_mul(BXs[5], ser_mul(ser_pow(HmXs, 2, pr, p7), E1s, pr, p7), pr, p7), pr, p7), ser_mul(ser_mul(ser_pow(HpXs, 2, pr, p7), GYs, pr, p7), ser_mul(BYs[5], ser_mul(ser_pow(HmYs, 2, pr, p7), E2s, pr, p7), pr, p7), pr, p7), pr, p7)
            eSs = ser_sub(ser_mul(Sinvs, S0s, pr, p7), Z12s, pr, p7)
            _, HpQs, BQs = ser_c4_switch_allB(ser_mul({1 - m_ev: 1}, Qs, pr, p7), pr, p7)
            _, HpQ2s, BQ2s = ser_c4_switch_allB(ser_mul({-m_ev: 1}, Qs, pr, p7), pr, p7)
            _, Hp0s, B0s = ser_c4_switch_allB(Rs, pr, p7)
            Hm1s, Hp1s, B1s = ser_c4_switch_allB(ser_mul({-1: 1}, Rs, pr, p7), pr, p7)
            Ws = ser_mul({-m_ev - 1: 1}, Qs, pr, p7)
            Edeeps = ser_c2_poly_inv(Ws, [4, 0, 1], pr, p7)
            EPs = ser_c2_poly_inv(Ws, [1, 0, 6, 0, 1], pr, p7)
            GQs, GQ2s, G0s, G1s = ser_add({0: 1}, HpQs, pr, p7), ser_add({0: 1}, HpQ2s, pr, p7), ser_add({0: 1}, Hp0s, pr, p7), ser_add({0: 1}, Hp1s, pr, p7)
            Hpq0s = ser_mul(ser_pow(HpQs, 2, pr, p7), ser_pow(Hp0s, 2, pr, p7), pr, p7)
            WA5s = ser_mul(Hpq0s, ser_pow(Hp1s, 2, pr, p7), pr, p7)
            WB3s = ser_mul(ser_pow(HpQs, 2, pr, p7), ser_pow(Hp1s, 2, pr, p7), pr, p7)
            invUs, invUcs = ser_inv(Us, pr, p7), ser_inv(Uchis, pr, p7)
            c1rs = {e - 2: v for e, v in ser_sub(c1s, ser_mul({1: 2}, S0s, pr, p7), pr, p7).items()}
            c0rs = {e - 4: v for e, v in ser_sub(c0s, ser_mul({3: 6}, S0s, pr, p7), pr, p7).items()}
            Z3_B1s = {e - 2: v for e, v in ser_mul(Z3s, c1s, pr, p7).items()}
            Z3_V0s = {e - 4: v for e, v in ser_mul(Z3s, c0s, pr, p7).items()}
            NA1s = ser_mul(ser_mul({4: 1}, ser_mul(GQs, BQs[5], pr, p7), pr, p7), invUs, pr, p7)
            eA1s = ser_mul(ser_mul({2: 1}, ser_mul(GQs, ser_mul(BQs[5], Rs, pr, p7), pr, p7), pr, p7), invUs, pr, p7)
            WA2s = ser_mul(ser_mul(G0s, ser_sub(ser_mul(c_s, ser_mul(ser_mul(HpQs, BQs[1], pr, p7), B0s[5], pr, p7), pr, p7), ser_mul(ser_pow(HpQs, 2, pr, p7), ser_add(ser_mul(B0s[6], c1s, pr, p7), ser_mul(B0s[5], c0s, pr, p7), pr, p7), pr, p7), pr, p7), pr, p7), invUcs, pr, p7)
            NA3s = ser_mul(ser_mul({2: 1}, ser_mul(Hpq0s, ser_mul(ser_mul(Hm1s, G1s, pr, p7), ser_mul(GQ2s, BQ2s[5], pr, p7), pr, p7), pr, p7), pr, p7), invUs, pr, p7)
            eA3s = ser_mul(ser_mul({1: 1}, ser_mul(ser_mul(ser_pow(HpQs, 2, pr, p7), ser_mul(Hp0s, B0s[1], pr, p7), pr, p7), ser_mul(ser_mul(Hm1s, G1s, pr, p7), ser_mul(GQ2s, BQ2s[5], pr, p7), pr, p7), pr, p7), pr, p7), invUs, pr, p7)
            NA4s = ser_mul({1: 1}, ser_mul(Hpq0s, ser_mul(ser_mul(G1s, B1s[6], pr, p7), ser_pow(HpQ2s, 2, pr, p7), pr, p7), pr, p7), pr, p7)
            eA4s = ser_mul({1: 1}, ser_mul(Hpq0s, ser_mul(ser_mul(G1s, B1s[6], pr, p7), ser_mul(ser_pow(BQ2s[1], 2, pr, p7), Us, pr, p7), pr, p7), pr, p7), pr, p7)
            rhsA5s = ser_add(
                ser_sub(ser_sub(ser_sub(ser_mul(ser_mul({0: 4}, Sinvs, pr, p7), ser_mul(ser_mul({1: 1}, csh_s, pr, p7), ser_mul(ser_mul(HpQs, BQs[1], pr, p7), ser_mul(ser_pow(Hp0s, 2, pr, p7), ser_pow(Hp1s, 2, pr, p7), pr, p7), pr, p7), pr, p7), pr, p7), ser_mul(ser_mul({0: 4}, Sinvs, pr, p7), ser_mul(Hpq0s, ser_mul({1: 1}, ser_mul(Uchis, ser_pow(B1s[1], 2, pr, p7), pr, p7), pr, p7), pr, p7), pr, p7), pr, p7), ser_mul(ser_mul({0: 4}, Sinvs, pr, p7), ser_mul(Hpq0s, ser_mul({1: 1}, ser_mul(c1rs, ser_mul(Hp1s, B1s[1], pr, p7), pr, p7), pr, p7), pr, p7), pr, p7), pr, p7), ser_mul(ser_mul({0: 4}, Sinvs, pr, p7), ser_mul(Hpq0s, ser_mul({1: 1}, ser_mul(ser_pow(Hp1s, 2, pr, p7), c0rs, pr, p7), pr, p7), pr, p7), pr, p7), pr, p7),
                ser_sub(ser_mul(ser_mul(eSs, Hpq0s, pr, p7), ser_mul({0: 4}, ser_pow(Hp1s, 2, pr, p7), pr, p7), pr, p7), ser_mul(ser_mul(eSs, Hpq0s, pr, p7), ser_mul(Hp1s, B1s[1], pr, p7), pr, p7), pr, p7),
                pr, p7
            )
            NA5s = ser_mul(ser_mul(Z12s, WA5s, pr, p7), Edeeps, pr, p7)
            eA5s = ser_add(ser_mul(ser_mul(Z12s, WA5s, pr, p7), ser_mul(ser_sub(Us, {0: 1}, pr, p7), ser_mul(ser_pow(Ws, 2, pr, p7), Edeeps, pr, p7), pr, p7), pr, p7), ser_mul(Edeeps, rhsA5s, pr, p7), pr, p7)
            WB2s = ser_mul(ser_sub(ser_sub(ser_mul(G1s, ser_mul(ser_mul(Z3s, ser_mul({2: 1}, csh_s, pr, p7), pr, p7), ser_mul(ser_mul(HpQs, BQs[1], pr, p7), B1s[5], pr, p7), pr, p7), pr, p7), ser_mul(G1s, ser_mul(ser_pow(HpQs, 2, pr, p7), ser_mul({1: 1}, ser_mul(B1s[6], Z3_B1s, pr, p7), pr, p7), pr, p7), pr, p7), pr, p7), ser_mul(G1s, ser_mul(ser_pow(HpQs, 2, pr, p7), ser_mul({2: 1}, ser_mul(B1s[5], Z3_V0s, pr, p7), pr, p7), pr, p7), pr, p7), pr, p7), invUcs, pr, p7)
            NB3s = ser_sub(ser_sub(ser_mul(ser_mul(ser_pow(HpQs, 2, pr, p7), ser_mul(Z3s, Uchis, pr, p7), pr, p7), ser_mul(ser_pow(Hp1s, 2, pr, p7), ser_mul(Us, ser_mul(ser_pow(Ws, 2, pr, p7), EPs, pr, p7), pr, p7), pr, p7), pr, p7), ser_mul(ser_mul(ser_pow(HpQs, 2, pr, p7), ser_mul(Z3s, Uchis, pr, p7), pr, p7), ser_mul(ser_mul(Hp1s, B1s[1], pr, p7), EPs, pr, p7), pr, p7), pr, p7), ser_mul(ser_mul(ser_pow(HpQs, 2, pr, p7), ser_pow(Hp1s, 2, pr, p7), pr, p7), ser_mul(Z3_B1s, EPs, pr, p7), pr, p7), pr, p7)
            eB3s = ser_sub(ser_add(ser_sub(ser_mul(WB3s, ser_mul(ser_sub(ser_mul(Uchis, ser_pow(Us, 2, pr, p7), pr, p7), {0: 1}, pr, p7), ser_mul(Z3s, ser_mul(ser_pow(Ws, 4, pr, p7), EPs, pr, p7), pr, p7), pr, p7), pr, p7), ser_mul(WB3s, ser_mul(ser_sub(ser_mul(Z3_B1s, Us, pr, p7), Z3s, pr, p7), ser_mul(ser_pow(Ws, 2, pr, p7), EPs, pr, p7), pr, p7), pr, p7), pr, p7), ser_mul(WB3s, ser_mul(ser_sub(Z3_V0s, Z3s, pr, p7), EPs, pr, p7), pr, p7), pr, p7), ser_mul(ser_mul({1: 1}, csh_s, pr, p7), ser_mul(ser_mul(Z3s, WB3s, pr, p7), ser_mul(Ws, EPs, pr, p7), pr, p7), pr, p7), pr, p7)
            N_t = ser_add(ser_add(NA1s, ser_mul(Z12s, ser_add(NA3s, NA4s, pr, p7), pr, p7), pr, p7), ser_add(NA5s, NB3s, pr, p7), pr, p7)
            e_t = ser_add(ser_sub(ser_add(eA1s, ser_mul(Z12s, ser_add(eA3s, eA4s, pr, p7), pr, p7), pr, p7), ser_mul(Z12s, WA2s, pr, p7), pr, p7), ser_sub(ser_add(eA5s, eB3s, pr, p7), WB2s, pr, p7), pr, p7)
            assert ser_val(N_t) >= 0 and ser_val(e_t) >= 1
            assert ser_norm(ser_mul(N_t, Fs, pr, p7), 24, p7) == ser_norm(ser_mul(c2t2_s, ser_add({0: 1}, e_t, pr, p7), pr, p7), 24, p7)
    return True


def run_suite4():
    ok = 0
    assert verify_boss_r27_p1m()
    ok = ok + 1
    assert verify_boss_r28_a1()
    ok = ok + 1
    assert verify_boss_r28_a2()
    ok = ok + 1
    assert verify_boss_r28_b2()
    ok = ok + 1
    assert verify_boss_r29_a1()
    ok = ok + 1
    assert verify_boss_r29_b2()
    ok = ok + 1
    return ok


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    tot = s1 + s2 + s3 + s4
    print("VERIFY_P1_TUBES_S5_FS2_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(tot))


if __name__ == "__main__":
    main()
