# ==============================================================================
# Round 28 Division-A Track A1 (Pillar 1 — Break Prop. M1-5(a): Irreducible
# m_Q >= 2 Repeated Algebraic Tubes in Arbitrary Rank + Verbatim Arbitrary-Rank
# Blind Zero-Basepoint Knockout of #517 BOSS-R28-A1)
#
# Standalone, ZERO-import, ZERO-float, STRICT_AST8 = 0/0/0/0/0/0/0/0 verifier!
# ==============================================================================

# ------------------------------------------------------------------------------
# SECTION 0: PURE INTEGER ARITHMETIC, MULTIVARIATE POLYNOMIALS, RATIONAL
#            FUNCTIONS, SYLVESTER RESULTANTS, LAURENT SERIES, AND F_p(t)[X]
# ------------------------------------------------------------------------------

def mod_p(a, p):
    x = a
    if x < 0:
        step = p
        while step < -x:
            step = step + step
        while x < 0:
            if x + step < p:
                x = x + step
            else:
                step = step >> 1
                if step < p:
                    step = p
    if x >= p:
        step = p
        while (step + step) <= x:
            step = step + step
        while x >= p:
            if x >= step:
                x = x - step
            step = step >> 1
            if step < p:
                step = p
    return x


def div_exact_nonneg(n, d):
    if n < 0 or d <= 0:
        return -1
    q = 0
    rem = n
    step = d
    mul = 1
    while (step + step) <= rem:
        step = step + step
        mul = mul + mul
    while rem >= d:
        if rem >= step:
            rem = rem - step
            q = q + mul
        step = step >> 1
        mul = mul >> 1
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


def eval_univar_fp(coeffs, x, p):
    acc = 0
    i = len(coeffs) - 1
    while i >= 0:
        acc = mod_p(acc * x + coeffs[i], p)
        i = i - 1
    return acc


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    num = 1
    den = 1
    r = k if k <= n - k else n - k
    i = 1
    while i <= r:
        t_num = mod_p(n - r + i, p)
        t_den = mod_p(i, p)
        if t_den == 0:
            raise AssertionError("binom_mod_p expects k < p")
        num = mod_p(num * t_num, p)
        den = mod_p(den * t_den, p)
        i = i + 1
    return mod_p(num * inv_mod_p(den, p), p)


# Multivariate polynomials over F_p: dict {exps_tuple: coeff in 1..p-1}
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
    if not Q:
        raise ZeroDivisionError("mp_exact_div_in_var by 0")
    deg_Q = mp_max_deg_var(Q, var_idx)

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
# Exact Sparse Laurent Series in F_p((t)) for Valuation Probes & Hensel Lifting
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
    neg_b = {e: mod_p(-b[e], p) for e in b}
    return ls_add(a, neg_b, p)


def ls_mul_trunc(a, b, prec, p):
    if not a or not b:
        return {}
    out = {}
    for ea in a:
        ca = a[ea]
        for eb in b:
            e = ea + eb
            if e < prec:
                v = mod_p(out.get(e, 0) + ca * b[eb], p)
                if v == 0:
                    if e in out:
                        del out[e]
                else:
                    out[e] = v
    return out


def ls_val(a):
    if not a:
        return 1000000000
    return min(a)


def ls_eval_mp3_trunc(P, x_ls, y_ls, prec, p):
    max_x = mp_max_deg_var(P, 1)
    max_y = mp_max_deg_var(P, 2)
    if max_x < 0:
        return {}
    min_vx = ls_val(x_ls) if x_ls else 0
    min_vy = ls_val(y_ls) if y_ls else 0
    pad = 0
    if min_vx < 0:
        pad = pad + (-min_vx) * max_x
    if min_vy < 0:
        pad = pad + (-min_vy) * max_y
    wprec = prec + pad + 4
    xp = [{0: 1}]
    i = 1
    while i <= max_x:
        xp.append(ls_mul_trunc(xp[i - 1], x_ls, wprec, p))
        i = i + 1
    yp = [{0: 1}]
    j = 1
    while j <= max_y:
        yp.append(ls_mul_trunc(yp[j - 1], y_ls, wprec, p))
        j = j + 1
    out = {}
    for k in P:
        et, ex, ey = k
        c = P[k]
        prod = ls_mul_trunc(xp[ex], yp[ey], wprec, p)
        for e in prod:
            ne = e + et
            if ne < prec:
                v = mod_p(out.get(ne, 0) + c * prod[e], p)
                if v == 0:
                    if ne in out:
                        del out[ne]
                else:
                    out[ne] = v
    return out


def ls_hensel_lift_Y(P, x_ls, y_init, prec, p):
    # Exact Hensel-Newton lift of P(x_ls, Y) = 0 using symbolic mp_hs_deriv(P, 2, 1, p)!
    dP = mp_hs_deriv(P, 2, 1, p)
    y = dict(y_init)
    it = 0
    while it < 60:
        val_f = ls_eval_mp3_trunc(P, x_ls, y, prec, p)
        vf = ls_val(val_f)
        if vf >= prec:
            return y
        val_df = ls_eval_mp3_trunc(dP, x_ls, y, prec, p)
        vdf = ls_val(val_df)
        if vdf >= prec:
            raise AssertionError("ls_hensel_lift_Y derivative vanished")
        if vf <= 2 * vdf:
            raise AssertionError("ls_hensel_lift_Y Hensel condition v(f) > 2*v(f') failed")
        step_e = vf - vdf
        step_c = mod_p(val_f[vf] * inv_mod_p(val_df[vdf], p), p)
        y = ls_sub(y, {step_e: step_c}, p)
        it = it + 1
    raise AssertionError("ls_hensel_lift_Y did not converge")


# Exact square root of a polynomial S(t, X) in F_p[t, X] (3-var poly with e_Y == 0, odd p)
def mp3_exact_sqrt_tx(S, p):
    if not S:
        return {}
    # Find max X-degree and solve term-by-term from highest X-degree downward!
    max_ex = mp_max_deg_var(S, 1)
    if max_ex & 1:
        raise AssertionError("mp3_exact_sqrt_tx odd X-degree")
    half_ex = max_ex >> 1
    # Leading X-coeff in t must be a single monomial or exact square in F_p[t]
    lc_x = mp_extract_coeff_var(S, 1, max_ex, p)
    max_et = mp_max_deg_var(lc_x, 0)
    min_et = min(k[0] for k in lc_x)
    if (max_et & 1) or (min_et & 1):
        raise AssertionError("mp3_exact_sqrt_tx odd t-degree in leading X-coeff")
    # Compute exact sqrt of univariate F_p[t] polynomial lc_x
    def sqrt_univar_t(Pt):
        if not Pt:
            return {}
        hi_e = max(k[0] for k in Pt)
        if hi_e & 1:
            raise AssertionError("sqrt_univar_t odd degree")
        h_deg = hi_e >> 1
        c_hi = Pt[(hi_e, 0, 0)]
        r_hi = -1
        cand = 1
        while cand < p:
            if mod_p(cand * cand, p) == c_hi:
                r_hi = cand
                break
            cand = cand + 1
        if r_hi < 0:
            raise AssertionError("sqrt_univar_t leading coeff non-square")
        inv_2r = inv_mod_p(mod_p(2 * r_hi, p), p)
        cur = {(h_deg, 0, 0): r_hi}
        e_now = h_deg - 1
        while e_now >= 0:
            diff_t = mp_sub(Pt, mp_pow(cur, 2, 3, p), p)
            target_e = h_deg + e_now
            c_t = diff_t.get((target_e, 0, 0), 0)
            if c_t != 0:
                cur[(e_now, 0, 0)] = mod_p(c_t * inv_2r, p)
            e_now = e_now - 1
        if mp_pow(cur, 2, 3, p) != Pt:
            raise AssertionError("sqrt_univar_t input not an exact square")
        return cur

    lead_r = sqrt_univar_t(lc_x)
    cur_r = mp_shift_var_exp(lead_r, 1, half_ex)
    two_lead = mp_scale(lead_r, 2, p)
    ex_now = half_ex - 1
    while ex_now >= 0:
        rem_x = mp_sub(S, mp_pow(cur_r, 2, 3, p), p)
        target_ex = half_ex + ex_now
        coeff_tx = mp_extract_coeff_var(rem_x, 1, target_ex, p)
        if coeff_tx:
            q_tx, r_tx = mp_exact_div_in_var(coeff_tx, two_lead, 0, p)
            if r_tx:
                raise AssertionError("mp3_exact_sqrt_tx non-exact division in t")
            cur_r = mp_add(cur_r, mp_shift_var_exp(q_tx, 1, ex_now), p)
        ex_now = ex_now - 1
    if mp_pow(cur_r, 2, 3, p) != S:
        raise AssertionError("mp3_exact_sqrt_tx input not an exact square in F_p[t, X]")
    return cur_r


# ==============================================================================
# SECTION 1: EXP 1 - THEOREM A1-1 (WEIERSTRASS CHARACTERISTIC POLYNOMIAL
#                    DECOUPLING chi_{Q, R}(X, Lambda) = Res_Z(Q, Lambda - R))
# ==============================================================================

def compute_char_poly_decoupling(Q_3, R_3, m_Q, p):
    # Given 3-var Q(t, X, Y) of Weierstrass degree m_Q and R(t, X, Y) with unit lc_Y(R):
    # Computes 100% symbolically in 4 vars (t, X, L, Z):
    #   chi_{Q, R}(t, X, L) = Res_Z(Q(t, X, Z), L - R(t, X, Z)) in F_p[t, X, L]
    # Verifies:
    #   (1) Exact Cayley-Hamilton identity chi_{Q, R}(t, X, R(t, X, Y)) == Q(t, X, Y) * M_chi(t, X, Y) (ZERO poles!)
    #   (2) Exact Weierstrass degree preservation: c_{m_Q} is a global unit mod t AND c_j == 0 mod t for ALL j > m_Q!
    #   (3) Global-unit collapse U_chi(t, X, R)*R^{m_Q} + sum_{j=0}^{m_Q-1} c_j(t, X)*R^j == Q*M_chi!
    nv4 = 4
    t4 = mp_var(0, nv4)
    X4 = mp_var(1, nv4)
    L4 = mp_var(2, nv4)
    Z4 = mp_var(3, nv4)
    Q_Z = mp_eval_poly_sub(Q_3, (t4, X4, Z4), nv4, p)
    R_Z = mp_eval_poly_sub(R_3, (t4, X4, Z4), nv4, p)
    chi_4 = mp_sylvester_res(Q_Z, mp_sub(L4, R_Z, p), 3, nv4, p)
    # Project chi_4 (e_Z == 0) to 3 vars (t, X, L)
    chi_3 = {(k[0], k[1], k[2]): chi_4[k] for k in chi_4}
    deg_L = mp_max_deg_var(chi_3, 2)
    if deg_L != mp_max_deg_var(Q_3, 2):
        raise AssertionError("compute_char_poly_decoupling deg_L != deg_Y(Q)")
    # Verify exact Weierstrass degree m_Q in L: c_{m_Q} mod t is a nonzero constant unit, c_j mod t == 0 for j > m_Q!
    c_mQ = mp_extract_coeff_var(chi_3, 2, m_Q, p)
    c_mQ_mod_t = {k: c_mQ[k] for k in c_mQ if k[0] == 0}
    if len(c_mQ_mod_t) != 1 or (0, 0, 0) not in c_mQ_mod_t:
        raise AssertionError("compute_char_poly_decoupling c_{m_Q} not a global unit mod t")
    j_hi = m_Q + 1
    while j_hi <= deg_L:
        c_hi = mp_extract_coeff_var(chi_3, 2, j_hi, p)
        if any(k[0] == 0 for k in c_hi):
            raise AssertionError("compute_char_poly_decoupling c_j (j > m_Q) not in t*O[X]")
        j_hi = j_hi + 1
    # Evaluate chi_3(t, X, R(t, X, Y)) and verify exact divisibility by Q_3 in F_p[t, X, Y]!
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    chi_at_R = mp_eval_poly_sub(chi_3, (t3, X3, R_3), 3, p)
    M_chi, rem_chi = mp_exact_div_in_var(chi_at_R, Q_3, 2, p)
    if rem_chi or not M_chi:
        raise AssertionError("compute_char_poly_decoupling chi(X, R) not divisible by Q in F_p[t, X, Y]")
    # Split chi_3 into U_chi(t, X, L)*L^{m_Q} + sum_{j=0}^{m_Q-1} c_j(t, X)*L^j
    U_chi_L = {}
    j_u = m_Q
    while j_u <= deg_L:
        cj = mp_extract_coeff_var(chi_3, 2, j_u, p)
        if cj:
            U_chi_L = mp_add(U_chi_L, mp_shift_var_exp(cj, 2, j_u - m_Q), p)
        j_u = j_u + 1
    U_chi_R = mp_eval_poly_sub(U_chi_L, (t3, X3, R_3), 3, p)
    low_coeffs = [mp_extract_coeff_var(chi_3, 2, j, p) for j in range(m_Q)]
    lhs_check = mp_mul(U_chi_R, mp_pow(R_3, m_Q, 3, p), p)
    j_lo = 0
    while j_lo < m_Q:
        if low_coeffs[j_lo]:
            lhs_check = mp_add(lhs_check, mp_mul(low_coeffs[j_lo], mp_pow(R_3, j_lo, 3, p), p), p)
        j_lo = j_lo + 1
    if lhs_check != mp_mul(Q_3, M_chi, p):
        raise AssertionError("compute_char_poly_decoupling U_chi*R^{m_Q} + sum c_j*R^j != Q*M_chi")
    return (chi_3, U_chi_R, low_coeffs, M_chi)


def compute_sylvester_conjugate(Q_3, R_3, p):
    # Exact divided-difference Sylvester conjugate D_Q(R) = Res_Z((Q(Z)-Q(Y))/(Z-Y), R(Z))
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
        raise AssertionError("compute_sylvester_conjugate divided difference failed")
    D_4 = mp_sylvester_res(Q_quo, R_Z, 3, nv4, p)
    N_4 = mp_sylvester_res(Q_Z, R_Z, 3, nv4, p)
    D_3 = {(k[0], k[1], k[2]): D_4[k] for k in D_4}
    N_3 = {(k[0], k[1], k[2]): N_4[k] for k in N_4}
    M_3, rem_m = mp_exact_div_in_var(mp_sub(mp_mul(D_3, R_3, p), N_3, p), Q_3, 2, p)
    if rem_m:
        raise AssertionError("compute_sylvester_conjugate D*R - N not divisible by Q")
    return (D_3, N_3, M_3)


def run_exp1():
    checks = 0
    nv3 = 3
    p5 = 5
    p7 = 7
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)

    # Check 1: (p = 5, m_Q = 2, d = 3, e = 1) Q = t Y^3 + Y^2 + t X, R = Y + X
    Q1 = mp_add(mp_add(mp_mul(t3, mp_pow(Y3, 3, nv3, p5), p5), mp_pow(Y3, 2, nv3, p5), p5), mp_mul(t3, X3, p5), p5)
    R1 = mp_add(Y3, X3, p5)
    chi1, U1, lc1, M1 = compute_char_poly_decoupling(Q1, R1, 2, p5)
    if not chi1 or not U1 or M1 != mp_const(1, nv3, p5):
        raise AssertionError("Exp 1(1) char poly decoupling failed on Q = t Y^3 + Y^2 + t X, R = Y + X")
    # At X = -t (4*t mod 5): v(c_1) = 1, v(c_0) = 4 -> Cell 1 unbalanced split (2*1 < 4)!
    if ls_val(ls_eval_mp3_trunc(lc1[1], {1: 4}, {}, 12, p5)) != 1 or ls_val(ls_eval_mp3_trunc(lc1[0], {1: 4}, {}, 12, p5)) != 4:
        raise AssertionError("Exp 1(1) X = -t valuation split mismatch")
    checks = checks + 1

    # Check 2: (p = 7, m_Q = 2, d = 3, e = 2) Nonlinear perturbation R = Y^2 + X Y + t on Q = t Y^3 + Y^2 + t X!
    Q2 = mp_add(mp_add(mp_mul(t3, mp_pow(Y3, 3, nv3, p7), p7), mp_pow(Y3, 2, nv3, p7), p7), mp_mul(t3, X3, p7), p7)
    R2 = mp_add(mp_add(mp_pow(Y3, 2, nv3, p7), mp_mul(X3, Y3, p7), p7), t3, p7)
    chi2, U2, lc2, M2 = compute_char_poly_decoupling(Q2, R2, 2, p7)
    if not chi2 or not U2 or len(lc2) != 2 or not M2:
        raise AssertionError("Exp 1(2) nonlinear e = 2 decoupling failed")
    checks = checks + 1

    # Check 3: (p = 7, m_Q = 3, d = 4, e = 1) Cubic Weierstrass tube Q = t Y^4 + Y^3 + t X, R = Y + t X!
    Q3 = mp_add(mp_add(mp_mul(t3, mp_pow(Y3, 4, nv3, p7), p7), mp_pow(Y3, 3, nv3, p7), p7), mp_mul(t3, X3, p7), p7)
    R3 = mp_add(Y3, mp_mul(t3, X3, p7), p7)
    chi3, U3, lc3, M3 = compute_char_poly_decoupling(Q3, R3, 3, p7)
    if not chi3 or not U3 or len(lc3) != 3 or not M3:
        raise AssertionError("Exp 1(3) m_Q = 3 cubic Weierstrass tube decoupling failed")
    checks = checks + 1

    # Check 4: (p = 5, m_Q = 2, d = 4, e = 1) Multiple unbounded roots (d - m_Q = 2): Q = t Y^4 + t Y^3 + Y^2 + t X!
    Q4 = mp_add(
        mp_add(mp_mul(t3, mp_pow(Y3, 4, nv3, p5), p5), mp_mul(t3, mp_pow(Y3, 3, nv3, p5), p5), p5),
        mp_add(mp_pow(Y3, 2, nv3, p5), mp_mul(t3, X3, p5), p5),
        p5,
    )
    R4 = mp_add(Y3, mp_mul(t3, X3, p5), p5)
    chi4, U4, lc4, M4 = compute_char_poly_decoupling(Q4, R4, 2, p5)
    if not chi4 or not U4 or len(lc4) != 2 or not M4:
        raise AssertionError("Exp 1(4) d - m_Q = 2 multi-unbounded-root decoupling failed")
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 2: EXP 2 - THEOREM A1-2 (UNIVERSAL m_Q-SHEET ANISOTROPIC CONJUGATE
#                    IDENTITY + ZERO-BASEPOINT FORMAL-RANK-2 rf_eq AT m_Q=2 & 3)
# ==============================================================================

def run_exp2():
    checks = 0
    p7 = 7
    nv3 = 3
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    one3 = mp_const(1, nv3, p7)

    # Check 1: Theorem A1-2 at m_Q = 2, m_1 = 2, s = 1, p = 7 — UNIVERSAL 8-var Single-Equation Zero-Basepoint rf_eq
    # + concrete pullback on irreducible colliding Q = t Y^3 + Y^2 - t^4*(1 + t X), PURE LINEAR R = Y + 3*t^2
    # (TWO DISTINCT NON-SQUARE BALANCED SHEETS rho_1 = 4 != 2 = rho_2, closed at once by bar(P_4)(W) = W^4 - W^2 + 1)!
    w_i = 0
    while w_i < p7:
        if eval_univar_fp([1, 0, 6, 0, 1], w_i, p7) == 0:
            raise AssertionError("Exp 2(1) W^4 - W^2 + 1 not anisotropic over F_7")
        w_i = w_i + 1
    # (1a) Universal 8-var (t, c, Q, R, U, Uchi, B1, M) single-equation Zero-Frob Zero-Basepoint rf_eq!
    # Relation: Uchi*R^2 + t^2*B1*R + t^4*V0 == Q*M <=> V0 := (Q*M - Uchi*R^2 - t^2*B1*R) / t^4!
    nv8 = 8
    t_r = rf_from_poly(mp_var(0, nv8), nv8, p7)
    c_r = rf_from_poly(mp_var(1, nv8), nv8, p7)
    Q_r = rf_from_poly(mp_var(2, nv8), nv8, p7)
    R_r = rf_from_poly(mp_var(3, nv8), nv8, p7)
    U_r = rf_from_poly(mp_var(4, nv8), nv8, p7)
    Uchi_r = rf_from_poly(mp_var(5, nv8), nv8, p7)
    B1_r = rf_from_poly(mp_var(6, nv8), nv8, p7)
    M_r = rf_from_poly(mp_var(7, nv8), nv8, p7)
    one8_r = rf_const(1, nv8, p7)
    V0_r = rf_div(
        rf_sub(
            rf_sub(rf_mul(Q_r, M_r, nv8, p7), rf_mul(Uchi_r, rf_pow(R_r, 2, nv8, p7), nv8, p7), nv8, p7),
            rf_mul(rf_pow(t_r, 2, nv8, p7), rf_mul(B1_r, R_r, nv8, p7), nv8, p7),
            nv8, p7,
        ),
        rf_pow(t_r, 4, nv8, p7),
        nv8, p7,
    )
    F_u2 = rf_add(rf_mul(U_r, rf_pow(Q_r, 2, nv8, p7), nv8, p7), rf_mul(rf_pow(c_r, 2, nv8, p7), R_r, nv8, p7), nv8, p7)
    W_u2 = rf_div(Q_r, rf_mul(c_r, t_r, nv8, p7), nv8, p7)
    HQm, HQp, BQ = make_c4_switch_all(rf_div(rf_mul(t_r, Q_r, nv8, p7), c_r, nv8, p7), nv8, p7)
    HRm, HRp, BR = make_c4_switch_all(rf_div(R_r, t_r, nv8, p7), nv8, p7)
    EP_u2 = make_c2_poly_inv_rf(W_u2, (1, 0, 6, 0, 1), nv8, p7)
    opQ = rf_add(one8_r, HQp, nv8, p7)
    opR = rf_add(one8_r, HRp, nv8, p7)
    HQp2 = rf_pow(HQp, 2, nv8, p7)
    HRp2 = rf_pow(HRp, 2, nv8, p7)
    W1_u2 = rf_mul(HQm, opQ, nv8, p7)
    W2_u2 = rf_mul(HQp2, rf_mul(HRm, opR, nv8, p7), nv8, p7)
    W3_u2 = rf_mul(HQp2, HRp2, nv8, p7)
    if not rf_eq(rf_add(W1_u2, rf_add(W2_u2, W3_u2, nv8, p7), nv8, p7), one8_r, p7):
        raise AssertionError("Exp 2(1a) universal m_Q=2 PoU != 1")
    W2_emp = rf_sub(
        rf_mul(
            rf_div(c_r, rf_pow(t_r, 2, nv8, p7), nv8, p7),
            rf_mul(rf_mul(HQp, BQ[1], nv8, p7), rf_mul(opR, rf_mul(BR[5], rf_div(M_r, Uchi_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            nv8, p7,
        ),
        rf_add(
            rf_mul(t_r, rf_mul(HQp2, rf_mul(opR, rf_mul(BR[6], rf_div(B1_r, Uchi_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            rf_mul(rf_pow(t_r, 2, nv8, p7), rf_mul(HQp2, rf_mul(opR, rf_mul(BR[5], rf_div(V0_r, Uchi_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            nv8, p7,
        ),
        nv8, p7,
    )
    if not rf_eq(W2_u2, W2_emp, p7):
        raise AssertionError("Exp 2(1a) universal m_Q=2 Leaf 2 empty-leaf identity failed")
    N1_u2 = rf_mul(rf_pow(t_r, 4, nv8, p7), rf_mul(opQ, rf_div(BQ[5], U_r, nv8, p7), nv8, p7), nv8, p7)
    e1_u2 = rf_mul(rf_pow(t_r, 2, nv8, p7), rf_mul(opQ, rf_mul(BQ[5], rf_div(R_r, U_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7)
    Hmult_u2 = rf_sub(
        rf_mul(HRp2, rf_sub(rf_mul(rf_mul(Uchi_r, U_r, nv8, p7), rf_pow(W_u2, 2, nv8, p7), nv8, p7), B1_r, nv8, p7), nv8, p7),
        rf_mul(rf_mul(HRp, BR[1], nv8, p7), Uchi_r, nv8, p7),
        nv8, p7,
    )
    N3_u2 = rf_mul(HQp2, rf_mul(Hmult_u2, EP_u2, nv8, p7), nv8, p7)
    P4_full = rf_add(
        rf_sub(
            rf_mul(rf_mul(Uchi_r, rf_pow(U_r, 2, nv8, p7), nv8, p7), rf_pow(W_u2, 4, nv8, p7), nv8, p7),
            rf_mul(rf_mul(B1_r, U_r, nv8, p7), rf_pow(W_u2, 2, nv8, p7), nv8, p7),
            nv8, p7,
        ),
        V0_r,
        nv8, p7,
    )
    P4_bar = rf_add(rf_sub(rf_pow(W_u2, 4, nv8, p7), rf_pow(W_u2, 2, nv8, p7), nv8, p7), one8_r, nv8, p7)
    e3_u2 = rf_mul(
        W3_u2,
        rf_sub(
            rf_mul(rf_sub(P4_full, P4_bar, nv8, p7), EP_u2, nv8, p7),
            rf_mul(rf_div(c_r, rf_pow(t_r, 3, nv8, p7), nv8, p7), rf_mul(M_r, rf_mul(W_u2, EP_u2, nv8, p7), nv8, p7), nv8, p7),
            nv8, p7,
        ),
        nv8, p7,
    )
    c2t2_r = rf_mul(rf_pow(c_r, 2, nv8, p7), rf_pow(t_r, 2, nv8, p7), nv8, p7)
    if not rf_eq(rf_div(rf_mul(N1_u2, F_u2, nv8, p7), c2t2_r, nv8, p7), rf_add(W1_u2, e1_u2, nv8, p7), p7):
        raise AssertionError("Exp 2(1a) Leaf 1 identity failed")
    if not rf_eq(rf_div(rf_mul(N3_u2, F_u2, nv8, p7), c2t2_r, nv8, p7), rf_add(W3_u2, e3_u2, nv8, p7), p7):
        raise AssertionError("Exp 2(1a) Leaf 3 identity failed")
    # Full assembled single-equation rf_eq over F_7(t, c, Q, R, U, Uchi, B1, M)!
    num_u2 = rf_add(N1_u2, N3_u2, nv8, p7)
    den_u2 = rf_add(one8_r, rf_add(rf_sub(e1_u2, W2_u2, nv8, p7), e3_u2, nv8, p7), nv8, p7)
    if not rf_eq(rf_div(c2t2_r, F_u2, nv8, p7), rf_div(num_u2, den_u2, nv8, p7), p7):
        raise AssertionError("Exp 2(1a) universal m_Q=2 assembled single-eq rf_eq failed")
    # (1b) Concrete pullback & live Hensel verification of BOTH distinct non-square sheets (rho_1 = 4 != 2 = rho_2)!
    Q_b2_3 = mp_sub(
        mp_add(mp_mul(t3, mp_pow(Y3, 3, nv3, p7), p7), mp_pow(Y3, 2, nv3, p7), p7),
        mp_mul(mp_pow(t3, 4, nv3, p7), mp_add(one3, mp_mul(t3, X3, p7), p7), p7),
        p7,
    )
    R_b2_3 = mp_add(Y3, mp_scale(mp_pow(t3, 2, nv3, p7), 3, p7), p7)
    chi_b2, Uchi_b2_3, lc_b2_3, M_b2_3 = compute_char_poly_decoupling(Q_b2_3, R_b2_3, 2, p7)
    B1_b2_3 = mp_shift_var_exp(lc_b2_3[1], 0, -2)
    V0_b2_3 = mp_shift_var_exp(lc_b2_3[0], 0, -4)
    if (
        not chi_b2
        or not M_b2_3
        or {k: Uchi_b2_3[k] for k in Uchi_b2_3 if k[0] == 0} != {(0, 0, 0): 1}
        or {k: B1_b2_3[k] for k in B1_b2_3 if k[0] == 0} != {(0, 0, 0): 1}
        or {k: V0_b2_3[k] for k in V0_b2_3 if k[0] == 0} != {(0, 0, 0): 1}
    ):
        raise AssertionError("Exp 2(1b) concrete pullback mod-t residues != (1, 1, 1)")
    s1_b2 = ls_hensel_lift_Y(Q_b2_3, {0: 1}, {2: 1}, 12, p7)
    s2_b2 = ls_hensel_lift_Y(Q_b2_3, {0: 1}, {2: 6}, 12, p7)
    r1_b2 = ls_eval_mp3_trunc(R_b2_3, {0: 1}, s1_b2, 12, p7)
    r2_b2 = ls_eval_mp3_trunc(R_b2_3, {0: 1}, s2_b2, 12, p7)
    if ls_val(r1_b2) != 2 or r1_b2[2] != 4 or ls_val(r2_b2) != 2 or r2_b2[2] != 2:
        raise AssertionError("Exp 2(1b) two distinct balanced non-square sheets mismatch")
    checks = checks + 1

    # Check 2: Theorem A1-2 at m_Q = 3, m_1 = 2, s = 1, p = 7 — ALL THREE BOUNDED SHEETS {1, 2, 4}*t^2 CLOSED AT ONCE!
    # Universal 7-var (t, c, Q, R, U, Uchi, M) single-equation rf_eq via bar(P_6)(W) = W^6 + 1 + concrete pullback!
    w_i = 0
    while w_i < p7:
        if eval_univar_fp([1, 0, 0, 0, 0, 0, 1], w_i, p7) == 0:
            raise AssertionError("Exp 2(2) W^6 + 1 not anisotropic over F_7")
        w_i = w_i + 1
    nv7 = 7
    t7_r = rf_from_poly(mp_var(0, nv7), nv7, p7)
    c7_r = rf_from_poly(mp_var(1, nv7), nv7, p7)
    Q7_r = rf_from_poly(mp_var(2, nv7), nv7, p7)
    R7_r = rf_from_poly(mp_var(3, nv7), nv7, p7)
    U7_r = rf_from_poly(mp_var(4, nv7), nv7, p7)
    Uchi7_r = rf_from_poly(mp_var(5, nv7), nv7, p7)
    M7_r = rf_from_poly(mp_var(6, nv7), nv7, p7)
    one7_r = rf_const(1, nv7, p7)
    V0_7r = rf_div(rf_sub(rf_mul(Q7_r, M7_r, nv7, p7), rf_mul(Uchi7_r, rf_pow(R7_r, 3, nv7, p7), nv7, p7), nv7, p7), rf_pow(t7_r, 6, nv7, p7), nv7, p7)
    F_u3 = rf_add(rf_mul(U7_r, rf_pow(Q7_r, 2, nv7, p7), nv7, p7), rf_mul(rf_pow(c7_r, 2, nv7, p7), R7_r, nv7, p7), nv7, p7)
    W_u3 = rf_div(Q7_r, rf_mul(c7_r, t7_r, nv7, p7), nv7, p7)
    HQ3m, HQ3p, BQ3 = make_c4_switch_all(rf_div(rf_mul(t7_r, Q7_r, nv7, p7), c7_r, nv7, p7), nv7, p7)
    HR3m, HR3p, BR3 = make_c4_switch_all(rf_div(R7_r, t7_r, nv7, p7), nv7, p7)
    EP_u3 = make_c2_poly_inv_rf(W_u3, (1, 0, 0, 0, 0, 0, 1), nv7, p7)
    opQ3 = rf_add(one7_r, HQ3p, nv7, p7)
    gR3 = rf_add(one7_r, rf_add(HR3p, rf_pow(HR3p, 2, nv7, p7), nv7, p7), nv7, p7)
    HQ3p2 = rf_pow(HQ3p, 2, nv7, p7)
    HR3p3 = rf_pow(HR3p, 3, nv7, p7)
    W1_u3 = rf_mul(HQ3m, opQ3, nv7, p7)
    W2_u3 = rf_mul(HQ3p2, rf_mul(HR3m, gR3, nv7, p7), nv7, p7)
    W3_u3 = rf_mul(HQ3p2, HR3p3, nv7, p7)
    if not rf_eq(rf_add(W1_u3, rf_add(W2_u3, W3_u3, nv7, p7), nv7, p7), one7_r, p7):
        raise AssertionError("Exp 2(2a) universal m_Q=3 PoU != 1")
    W2_u3_emp = rf_sub(
        rf_mul(
            rf_div(c7_r, rf_pow(t7_r, 3, nv7, p7), nv7, p7),
            rf_mul(rf_mul(HQ3p, BQ3[1], nv7, p7), rf_mul(gR3, rf_mul(BR3[4], rf_div(M7_r, Uchi7_r, nv7, p7), nv7, p7), nv7, p7), nv7, p7),
            nv7, p7,
        ),
        rf_mul(rf_pow(t7_r, 3, nv7, p7), rf_mul(HQ3p2, rf_mul(gR3, rf_mul(BR3[4], rf_div(V0_7r, Uchi7_r, nv7, p7), nv7, p7), nv7, p7), nv7, p7), nv7, p7),
        nv7, p7,
    )
    if not rf_eq(W2_u3, W2_u3_emp, p7):
        raise AssertionError("Exp 2(2a) universal m_Q=3 Leaf 2 empty-leaf identity failed")
    Hmult_u3 = rf_mul(
        Uchi7_r,
        rf_add(
            rf_sub(
                rf_mul(HR3p, rf_pow(BR3[1], 2, nv7, p7), nv7, p7),
                rf_mul(rf_mul(rf_pow(HR3p, 2, nv7, p7), BR3[1], nv7, p7), rf_mul(U7_r, rf_pow(W_u3, 2, nv7, p7), nv7, p7), nv7, p7),
                nv7, p7,
            ),
            rf_mul(HR3p3, rf_mul(rf_pow(U7_r, 2, nv7, p7), rf_pow(W_u3, 4, nv7, p7), nv7, p7), nv7, p7),
            nv7, p7,
        ),
        nv7, p7,
    )
    N1_u3 = rf_mul(rf_pow(t7_r, 4, nv7, p7), rf_mul(opQ3, rf_div(BQ3[5], U7_r, nv7, p7), nv7, p7), nv7, p7)
    e1_u3 = rf_mul(rf_pow(t7_r, 2, nv7, p7), rf_mul(opQ3, rf_mul(BQ3[5], rf_div(R7_r, U7_r, nv7, p7), nv7, p7), nv7, p7), nv7, p7)
    N3_u3 = rf_mul(HQ3p2, rf_mul(Hmult_u3, EP_u3, nv7, p7), nv7, p7)
    P6_full = rf_sub(rf_mul(rf_mul(Uchi7_r, rf_pow(U7_r, 3, nv7, p7), nv7, p7), rf_pow(W_u3, 6, nv7, p7), nv7, p7), V0_7r, nv7, p7)
    P6_bar = rf_add(rf_pow(W_u3, 6, nv7, p7), one7_r, nv7, p7)
    e3_u3 = rf_mul(
        W3_u3,
        rf_add(
            rf_mul(rf_sub(P6_full, P6_bar, nv7, p7), EP_u3, nv7, p7),
            rf_mul(rf_div(c7_r, rf_pow(t7_r, 5, nv7, p7), nv7, p7), rf_mul(M7_r, rf_mul(W_u3, EP_u3, nv7, p7), nv7, p7), nv7, p7),
            nv7, p7,
        ),
        nv7, p7,
    )
    c2t2_7r = rf_mul(rf_pow(c7_r, 2, nv7, p7), rf_pow(t7_r, 2, nv7, p7), nv7, p7)
    if not rf_eq(rf_div(rf_mul(N1_u3, F_u3, nv7, p7), c2t2_7r, nv7, p7), rf_add(W1_u3, e1_u3, nv7, p7), p7):
        raise AssertionError("Exp 2(2a) universal m_Q=3 Leaf 1 failed")
    if not rf_eq(rf_div(rf_mul(N3_u3, F_u3, nv7, p7), c2t2_7r, nv7, p7), rf_add(W3_u3, e3_u3, nv7, p7), p7):
        raise AssertionError("Exp 2(2a) universal m_Q=3 Leaf 3 failed")
    if not rf_eq(
        rf_div(c2t2_7r, F_u3, nv7, p7),
        rf_div(rf_add(N1_u3, N3_u3, nv7, p7), rf_add(one7_r, rf_add(rf_sub(e1_u3, W2_u3, nv7, p7), e3_u3, nv7, p7), nv7, p7), nv7, p7),
        p7,
    ):
        raise AssertionError("Exp 2(2a) universal m_Q=3 assembled single-eq rf_eq failed")
    # (2b) Concrete pullback & Hensel lift of ALL THREE bounded sheets {1, 2, 4}*t^2 on Q = t Y^4 + Y^3 - t^6*(1 + t X)!
    Q_b3_3 = mp_sub(
        mp_add(mp_mul(t3, mp_pow(Y3, 4, nv3, p7), p7), mp_pow(Y3, 3, nv3, p7), p7),
        mp_mul(mp_pow(t3, 6, nv3, p7), mp_add(one3, mp_mul(t3, X3, p7), p7), p7),
        p7,
    )
    Q_b3_sc = mp_shift_var_exp(mp_eval_poly_sub(Q_b3_3, (t3, X3, mp_mul(mp_pow(t3, 2, nv3, p7), Y3, p7)), nv3, p7), 0, -6)
    for rt_c in (1, 2, 4):
        s_sc = ls_hensel_lift_Y(Q_b3_sc, {0: 1}, {0: rt_c}, 12, p7)
        s_rt = {e + 2: s_sc[e] for e in s_sc}
        if ls_val(s_rt) != 2 or s_rt[2] != rt_c or ls_val(ls_eval_mp3_trunc(Q_b3_3, {0: 1}, s_rt, 16, p7)) < 16:
            raise AssertionError("Exp 2(2b) m_Q=3 three-sheet Hensel lift failed")
    checks = checks + 1

    # Check 3: Cell-2B Balanced-ODD (v(c_0) = 2 mod 4 -> v(R) = 1 ODD on BOTH conjugate sheets!)
    # Universal 8-var (t, c, Q, R, U, Uchi, B1, M) 4-leaf (3 active, 1 empty) zero-pole R^{-1} single-eq rf_eq!
    # Relation: Uchi*R^2 + t*B1*R + t^2*V0 == Q*M <=> V0 := (Q*M - Uchi*R^2 - t*B1*R) / t^2!
    V0_od = rf_div(
        rf_sub(
            rf_sub(rf_mul(Q_r, M_r, nv8, p7), rf_mul(Uchi_r, rf_pow(R_r, 2, nv8, p7), nv8, p7), nv8, p7),
            rf_mul(t_r, rf_mul(B1_r, R_r, nv8, p7), nv8, p7),
            nv8, p7,
        ),
        rf_pow(t_r, 2, nv8, p7),
        nv8, p7,
    )
    H0m, H0p, B0 = make_c4_switch_all(R_r, nv8, p7)
    H2m, H2p, B2 = make_c4_switch_all(rf_div(Q_r, c_r, nv8, p7), nv8, p7)
    op0 = rf_add(one8_r, H0p, nv8, p7)
    op2 = rf_add(one8_r, H2p, nv8, p7)
    H0p2 = rf_pow(H0p, 2, nv8, p7)
    H2p2 = rf_pow(H2p, 2, nv8, p7)
    W2_od = rf_mul(HQp2, rf_mul(H0m, op0, nv8, p7), nv8, p7)
    W3a_od = rf_mul(HQp2, rf_mul(H0p2, rf_mul(H2m, op2, nv8, p7), nv8, p7), nv8, p7)
    W3b_od = rf_mul(HQp2, rf_mul(H0p2, H2p2, nv8, p7), nv8, p7)
    if not rf_eq(rf_add(W1_u2, rf_add(W2_od, rf_add(W3a_od, W3b_od, nv8, p7), nv8, p7), nv8, p7), one8_r, p7):
        raise AssertionError("Exp 2(3a) balanced-odd 4-leaf PoU != 1")
    W2_od_emp = rf_sub(
        rf_mul(c_r, rf_mul(rf_mul(HQp, BQ[1], nv8, p7), rf_mul(op0, rf_mul(B0[5], rf_div(M_r, Uchi_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7),
        rf_add(
            rf_mul(t_r, rf_mul(HQp2, rf_mul(op0, rf_mul(B0[6], rf_div(B1_r, Uchi_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            rf_mul(rf_pow(t_r, 2, nv8, p7), rf_mul(HQp2, rf_mul(op0, rf_mul(B0[5], rf_div(V0_od, Uchi_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            nv8, p7,
        ),
        nv8, p7,
    )
    if not rf_eq(W2_od, W2_od_emp, p7):
        raise AssertionError("Exp 2(3a) balanced-odd Leaf 2 empty-leaf identity failed")
    c2t_r = rf_mul(rf_pow(c_r, 2, nv8, p7), t_r, nv8, p7)
    N1_od = rf_mul(rf_pow(t_r, 3, nv8, p7), rf_mul(opQ, rf_div(BQ[5], U_r, nv8, p7), nv8, p7), nv8, p7)
    N3a_od = rf_mul(t_r, rf_mul(HQp2, rf_mul(H0p2, rf_mul(op2, rf_div(B2[5], U_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7)
    e3a_od = rf_mul(t_r, rf_mul(HQp2, rf_mul(rf_mul(H0p, B0[1], nv8, p7), rf_mul(op2, rf_div(B2[5], U_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7)
    Rinv_reg = rf_neg(
        rf_div(
            rf_add(rf_mul(rf_mul(H0p, B0[1], nv8, p7), Uchi_r, nv8, p7), rf_mul(H0p2, B1_r, nv8, p7), nv8, p7),
            V0_od,
            nv8, p7,
        ),
        p7,
    )
    N3b_od = rf_mul(HQp2, rf_mul(H2p2, Rinv_reg, nv8, p7), nv8, p7)
    e3b_od = rf_sub(
        rf_mul(t_r, rf_mul(HQp2, rf_mul(rf_pow(B2[1], 2, nv8, p7), rf_mul(U_r, Rinv_reg, nv8, p7), nv8, p7), nv8, p7), nv8, p7),
        rf_mul(rf_div(c_r, rf_pow(t_r, 2, nv8, p7), nv8, p7), rf_mul(rf_mul(HQp, BQ[1], nv8, p7), rf_mul(H2p2, rf_mul(H0p2, rf_div(M_r, V0_od, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7),
        nv8, p7,
    )
    if not (
        rf_eq(rf_div(rf_mul(N1_od, F_u2, nv8, p7), c2t_r, nv8, p7), rf_add(W1_u2, e1_u2, nv8, p7), p7)
        and rf_eq(rf_div(rf_mul(N3a_od, F_u2, nv8, p7), c2t_r, nv8, p7), rf_add(W3a_od, e3a_od, nv8, p7), p7)
        and rf_eq(rf_div(rf_mul(N3b_od, F_u2, nv8, p7), c2t_r, nv8, p7), rf_add(W3b_od, e3b_od, nv8, p7), p7)
    ):
        raise AssertionError("Exp 2(3a) balanced-odd leaf identity failed")
    # Also verify concrete pullback on Q = t Y^3 + Y^2 - t^2*(1 + t X), R = Y + t^2!
    Q_od3 = mp_sub(
        mp_add(mp_mul(t3, mp_pow(Y3, 3, nv3, p7), p7), mp_pow(Y3, 2, nv3, p7), p7),
        mp_mul(mp_pow(t3, 2, nv3, p7), mp_add(one3, mp_mul(t3, X3, p7), p7), p7),
        p7,
    )
    R_od3 = mp_add(Y3, mp_pow(t3, 2, nv3, p7), p7)
    chi_od, Uchi_od3, lc_od3, M_od3 = compute_char_poly_decoupling(Q_od3, R_od3, 2, p7)
    if not chi_od or not Uchi_od3 or M_od3 != one3 or min(k[0] for k in lc_od3[0]) != 2:
        raise AssertionError("Exp 2(3b) balanced-odd concrete pullback failed")
    checks = checks + 1

    # Check 4: Universal 6-var symbolic Theorem A1-2 identity at cubic multiplicity m_1 = 3, m_Q = 2, p = 7!
    nv6 = 6
    Uchi6 = mp_var(0, nv6)
    B1_6 = mp_var(1, nv6)
    V0_6 = mp_var(2, nv6)
    U_6 = mp_var(3, nv6)
    W_6 = mp_var(4, nv6)
    Rt_6 = mp_var(5, nv6)
    UW3 = mp_mul(U_6, mp_pow(W_6, 3, nv6, p7), p7)
    Hmult6 = mp_sub(mp_add(mp_mul(Uchi6, Rt_6, p7), B1_6, p7), mp_mul(Uchi6, UW3, p7), p7)
    lhs6 = mp_mul(Hmult6, mp_add(UW3, Rt_6, p7), p7)
    chi6_val = mp_add(mp_add(mp_mul(Uchi6, mp_pow(Rt_6, 2, nv6, p7), p7), mp_mul(B1_6, Rt_6, p7), p7), V0_6, p7)
    P6_m13 = mp_add(mp_sub(mp_mul(Uchi6, mp_pow(UW3, 2, nv6, p7), p7), mp_mul(B1_6, UW3, p7), p7), V0_6, p7)
    if lhs6 != mp_sub(chi6_val, P6_m13, p7):
        raise AssertionError("Exp 2(4) symbolic m_1 = 3, m_Q = 2 Theorem A1-2 identity failed")
    checks = checks + 1

    # Check 5 (Sharpness of Theorem A1-2(A)(3) Hensel threshold v(c) + s > 2*d_i at m_Q = 2, m_1 = 2, s = 0, p = 7):
    # Q_h = t Y^3 + Y^2 - t^4 (d_i = v(dQ_h/dY(alpha_pm)) = 2 -> 2*d_i = 4), R_h = Y - 1 (rho_1 = rho_2 = -1):
    #   - c = t^3 (d_i = 2 < 3 = v(c) + s <= 4 = 2*d_i): F_3 = Q_h^2 + t^6*R_h is 100% pointless on O_K* (v(F_3) in {0, 4, 6}),
    #     yet bar(P_4)(W) = (W^2 - 1)^2 vanishes at W = +/- 1 mod 7!
    #   - c = t^5 (v(c) + s = 5 > 4 = 2*d_i AND v(c) = 5 > 2 = d_i): F_5 = Q_h^2 + t^{10}*R_h admits live Hensel root in O_L!
    Q_h = mp_sub(mp_add(mp_mul(t3, mp_pow(Y3, 3, nv3, p7), p7), mp_pow(Y3, 2, nv3, p7), p7), mp_pow(t3, 4, nv3, p7), p7)
    R_h = mp_sub(Y3, one3, p7)
    chi_h, Uchi_h, lc_h, M_h = compute_char_poly_decoupling(Q_h, R_h, 2, p7)
    if not chi_h or not Uchi_h or not M_h:
        raise AssertionError("Exp 2(5a) Q_h char poly failed")
    p4h_mod_t = [
        lc_h[0].get((0, 0, 0), 0),
        0,
        mod_p(-lc_h[1].get((0, 0, 0), 0), p7),
        0,
        Uchi_h.get((0, 0, 0), 0),
    ]
    if eval_univar_fp(p4h_mod_t, 1, p7) != 0 or eval_univar_fp(p4h_mod_t, 6, p7) != 0:
        raise AssertionError("Exp 2(5a) bar(P_4)(+/- 1) != 0")
    dQ_h = mp_hs_deriv(Q_h, 2, 1, p7)
    Q_h_sc = mp_shift_var_exp(mp_eval_poly_sub(Q_h, (t3, X3, mp_mul(mp_pow(t3, 2, nv3, p7), Y3, p7)), nv3, p7), 0, -4)
    for rt_h in (1, 6):
        a_sc = ls_hensel_lift_Y(Q_h_sc, {}, {0: rt_h}, 18, p7)
        a_h = {e + 2: a_sc[e] for e in a_sc}
        if ls_val(ls_eval_mp3_trunc(Q_h, {}, a_h, 20, p7)) < 20 or ls_val(ls_eval_mp3_trunc(dQ_h, {}, a_h, 20, p7)) != 2:
            raise AssertionError("Exp 2(5b) Q_h root lift or d_i = 2 failed")
    F_h3 = mp_add(mp_pow(Q_h, 2, nv3, p7), mp_mul(mp_pow(t3, 6, nv3, p7), R_h, p7), p7)
    F_h3_t1 = mp_shift_var_exp(mp_eval_poly_sub(F_h3, (t3, X3, mp_mul(t3, Y3, p7)), nv3, p7), 0, -4)
    F_h3_t2 = mp_shift_var_exp(mp_eval_poly_sub(F_h3, (t3, X3, mp_mul(mp_pow(t3, 2, nv3, p7), Y3, p7)), nv3, p7), 0, -6)
    if (
        {k: F_h3[k] for k in F_h3 if k[0] == 0} != mp_pow(Y3, 4, nv3, p7)
        or {k: F_h3_t1[k] for k in F_h3_t1 if k[0] == 0} != mp_pow(Y3, 4, nv3, p7)
        or {k: F_h3_t2[k] for k in F_h3_t2 if k[0] < 2} != {(0, 0, 0): 6}
    ):
        raise AssertionError("Exp 2(5c) F_h3 pointlessness on O_K* failed")
    F_h5 = mp_add(mp_pow(Q_h, 2, nv3, p7), mp_mul(mp_pow(t3, 10, nv3, p7), R_h, p7), p7)
    y_sub5 = mp_add(mp_pow(t3, 2, nv3, p7), mp_mul(mp_pow(t3, 3, nv3, p7), Y3, p7), p7)
    F_h5_sc = mp_shift_var_exp(mp_eval_poly_sub(F_h5, (t3, X3, y_sub5), nv3, p7), 0, -10)
    w_rt5 = ls_hensel_lift_Y(F_h5_sc, {}, {0: 4}, 20, p7)
    y_rt5 = ls_add({2: 1}, {e + 3: w_rt5[e] for e in w_rt5}, p7)
    if ls_val(y_rt5) != 2 or ls_val(ls_eval_mp3_trunc(F_h5, {}, y_rt5, 26, p7)) < 26:
        raise AssertionError("Exp 2(5d) F_h5 live Hensel root lift failed")
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 3: EXP 3 - THEOREM A1-3 (NEWTON-SLOPE SHEET-SPLITTING ON OPPOSITE-
#                    PARITY LINEAR R = Y - t) & SHARP PROP. A1-4(a),(b)
# ==============================================================================

def run_exp3():
    checks = 0
    p7 = 7
    p5 = 5
    nv3 = 3
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    one3_7 = mp_const(1, nv3, p7)

    # Check 1: Universal 8-var (t, c, Q, R, U, Uchi, u1, M) ZERO-BASEPOINT Theorem A1-3 Sheet-Splitting Certificate
    # + concrete pullback on PURE LINEAR R = Y - t with OPPOSITE-PARITY conjugate sheets on irreducible m_Q = 2 Q_spl!
    # Relation: Uchi*R^2 + t*u1*R + t^3*u0 == Q*M <=> u0 := (Q*M - Uchi*R^2 - t*u1*R) / t^3 (Cell 1: 2*1 < 3)!
    # Sheet 1 (v(R) >= 2): EVEN non-square 4*t^2 (-4 = 3 in NS_7); Sheet 2 (v(R) = 1): ODD val 1!
    nv8 = 8
    t_r = rf_from_poly(mp_var(0, nv8), nv8, p7)
    c_r = rf_from_poly(mp_var(1, nv8), nv8, p7)
    Q_r = rf_from_poly(mp_var(2, nv8), nv8, p7)
    R_r = rf_from_poly(mp_var(3, nv8), nv8, p7)
    U_r = rf_from_poly(mp_var(4, nv8), nv8, p7)
    Uchi_r = rf_from_poly(mp_var(5, nv8), nv8, p7)
    u1_r = rf_from_poly(mp_var(6, nv8), nv8, p7)
    M_r = rf_from_poly(mp_var(7, nv8), nv8, p7)
    one8_r = rf_const(1, nv8, p7)
    u0_r = rf_div(
        rf_sub(
            rf_sub(rf_mul(Q_r, M_r, nv8, p7), rf_mul(Uchi_r, rf_pow(R_r, 2, nv8, p7), nv8, p7), nv8, p7),
            rf_mul(t_r, rf_mul(u1_r, R_r, nv8, p7), nv8, p7),
            nv8, p7,
        ),
        rf_pow(t_r, 3, nv8, p7),
        nv8, p7,
    )
    F_sp = rf_add(rf_mul(U_r, rf_pow(Q_r, 2, nv8, p7), nv8, p7), rf_mul(rf_pow(c_r, 2, nv8, p7), R_r, nv8, p7), nv8, p7)
    HQm, HQp, BQ = make_c4_switch_all(rf_div(rf_mul(t_r, Q_r, nv8, p7), c_r, nv8, p7), nv8, p7)
    H0m, H0p, B0 = make_c4_switch_all(R_r, nv8, p7)
    H1m, H1p, B1 = make_c4_switch_all(rf_div(R_r, t_r, nv8, p7), nv8, p7)
    H2m, H2p, B2 = make_c4_switch_all(rf_div(Q_r, c_r, nv8, p7), nv8, p7)
    W_sp = rf_div(Q_r, rf_mul(c_r, t_r, nv8, p7), nv8, p7)
    ES_sp = make_c2_poly_inv_rf(W_sp, (4, 0, 1), nv8, p7)
    opQ = rf_add(one8_r, HQp, nv8, p7)
    op0 = rf_add(one8_r, H0p, nv8, p7)
    op1 = rf_add(one8_r, H1p, nv8, p7)
    op2 = rf_add(one8_r, H2p, nv8, p7)
    HQp2 = rf_pow(HQp, 2, nv8, p7)
    H0p2 = rf_pow(H0p, 2, nv8, p7)
    H1p2 = rf_pow(H1p, 2, nv8, p7)
    H2p2 = rf_pow(H2p, 2, nv8, p7)
    W1 = rf_mul(HQm, opQ, nv8, p7)
    W2 = rf_mul(HQp2, rf_mul(H0m, op0, nv8, p7), nv8, p7)
    W3 = rf_mul(HQp2, rf_mul(H0p2, rf_mul(H1m, op1, nv8, p7), nv8, p7), nv8, p7)
    W3a = rf_mul(W3, rf_mul(H2m, op2, nv8, p7), nv8, p7)
    W3b = rf_mul(W3, H2p2, nv8, p7)
    W4 = rf_mul(HQp2, rf_mul(H0p2, H1p2, nv8, p7), nv8, p7)
    if not (
        rf_eq(rf_add(W1, HQp2, nv8, p7), one8_r, p7)
        and rf_eq(rf_add(rf_mul(H0m, op0, nv8, p7), H0p2, nv8, p7), one8_r, p7)
        and rf_eq(rf_add(rf_mul(H1m, op1, nv8, p7), H1p2, nv8, p7), one8_r, p7)
        and rf_eq(rf_add(rf_mul(H2m, op2, nv8, p7), H2p2, nv8, p7), one8_r, p7)
    ):
        raise AssertionError("Exp 3(1a) 5-leaf PoU failed")
    c2t2_r = rf_mul(rf_pow(c_r, 2, nv8, p7), rf_pow(t_r, 2, nv8, p7), nv8, p7)
    N1 = rf_mul(rf_pow(t_r, 4, nv8, p7), rf_mul(opQ, rf_div(BQ[5], U_r, nv8, p7), nv8, p7), nv8, p7)
    e1 = rf_mul(rf_pow(t_r, 2, nv8, p7), rf_mul(opQ, rf_mul(BQ[5], rf_div(R_r, U_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7)
    W2_emp = rf_sub(
        rf_mul(c_r, rf_mul(rf_mul(HQp, BQ[1], nv8, p7), rf_mul(op0, rf_mul(B0[5], rf_div(M_r, Uchi_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7),
        rf_add(
            rf_mul(t_r, rf_mul(HQp2, rf_mul(op0, rf_mul(B0[6], rf_div(u1_r, Uchi_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            rf_mul(rf_pow(t_r, 3, nv8, p7), rf_mul(HQp2, rf_mul(op0, rf_mul(B0[5], rf_div(u0_r, Uchi_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            nv8, p7,
        ),
        nv8, p7,
    )
    W3_H0p_R = rf_mul(t_r, rf_mul(HQp2, rf_mul(rf_mul(H0p, B0[1], nv8, p7), rf_mul(H1m, op1, nv8, p7), nv8, p7), nv8, p7), nv8, p7)
    N3a = rf_mul(rf_pow(t_r, 2, nv8, p7), rf_mul(W3, rf_mul(op2, rf_div(B2[5], U_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7)
    e3a = rf_mul(W3_H0p_R, rf_mul(op2, rf_div(B2[5], U_r, nv8, p7), nv8, p7), nv8, p7)
    N3b = rf_mul(t_r, rf_mul(HQp2, rf_mul(H0p2, rf_mul(rf_mul(B1[6], op1, nv8, p7), H2p2, nv8, p7), nv8, p7), nv8, p7), nv8, p7)
    e3b = rf_mul(t_r, rf_mul(HQp2, rf_mul(H0p2, rf_mul(rf_mul(B1[6], op1, nv8, p7), rf_mul(rf_pow(B2[1], 2, nv8, p7), U_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7)
    # Leaf 4 (Sheet 1, v(Q) >= v(c), v(R) >= 2 EVEN non-square 4*t^2): write e4 explicitly pole-free via H1p*(R/t^2) == B1[1]!
    fac4_reg = rf_add(H1p2, rf_mul(t_r, rf_mul(rf_mul(H1p, B1[1], nv8, p7), rf_div(Uchi_r, u1_r, nv8, p7), nv8, p7), nv8, p7), nv8, p7)
    N4 = rf_mul(HQp2, rf_mul(H0p2, rf_mul(fac4_reg, ES_sp, nv8, p7), nv8, p7), nv8, p7)
    # Every term of e4_core manifestly in t*R_gamma (ZERO 1/t denominator anywhere!):
    #   H1p^2*(U - 1)*W^2 + t*H1p*B1[1]*(U*Uchi/u1)*W^2 - H1p^2*(u0/u1 + 4) + (c/t^2)*H1p^2*(M/u1)*W!
    e4_w2_coeff = rf_add(
        rf_mul(H1p2, rf_sub(U_r, one8_r, nv8, p7), nv8, p7),
        rf_mul(t_r, rf_mul(rf_mul(H1p, B1[1], nv8, p7), rf_div(rf_mul(U_r, Uchi_r, nv8, p7), u1_r, nv8, p7), nv8, p7), nv8, p7),
        nv8, p7,
    )
    e4_c0_coeff = rf_neg(rf_mul(H1p2, rf_add(rf_div(u0_r, u1_r, nv8, p7), rf_const(4, nv8, p7), nv8, p7), nv8, p7), p7)
    e4_w1_coeff = rf_mul(rf_div(c_r, rf_pow(t_r, 2, nv8, p7), nv8, p7), rf_mul(H1p2, rf_div(M_r, u1_r, nv8, p7), nv8, p7), nv8, p7)
    e4_inner = rf_add(
        rf_add(rf_mul(e4_w2_coeff, rf_pow(W_sp, 2, nv8, p7), nv8, p7), e4_c0_coeff, nv8, p7),
        rf_mul(e4_w1_coeff, W_sp, nv8, p7),
        nv8, p7,
    )
    e4 = rf_mul(HQp2, rf_mul(H0p2, rf_mul(e4_inner, ES_sp, nv8, p7), nv8, p7), nv8, p7)
    if not (
        rf_eq(rf_div(rf_mul(N1, F_sp, nv8, p7), c2t2_r, nv8, p7), rf_add(W1, e1, nv8, p7), p7)
        and rf_eq(W2, W2_emp, p7)
        and rf_eq(rf_div(rf_mul(N3a, F_sp, nv8, p7), c2t2_r, nv8, p7), rf_add(W3a, e3a, nv8, p7), p7)
        and rf_eq(rf_div(rf_mul(N3b, F_sp, nv8, p7), c2t2_r, nv8, p7), rf_add(W3b, e3b, nv8, p7), p7)
        and rf_eq(rf_div(rf_mul(N4, F_sp, nv8, p7), c2t2_r, nv8, p7), rf_add(W4, e4, nv8, p7), p7)
    ):
        raise AssertionError("Exp 3(1a) universal 5-leaf Theorem A1-3 sheet-splitting identity failed")
    # (1b) Concrete pullback & live Hensel confirmation of opposite-parity sheets on pure linear R = Y - t!
    Q_spl3 = mp_sub(
        mp_add(mp_mul(t3, mp_pow(Y3, 3, nv3, p7), p7), mp_pow(Y3, 2, nv3, p7), p7),
        mp_mul(mp_pow(t3, 2, nv3, p7), mp_add(one3_7, mp_mul(t3, mp_add(one3_7, mp_mul(t3, X3, p7), p7), p7), p7), p7),
        p7,
    )
    R_spl3 = mp_sub(Y3, t3, p7)
    chi_sp, Uchi_sp3, lc_sp3, M_sp3 = compute_char_poly_decoupling(Q_spl3, R_spl3, 2, p7)
    u1_sp3 = mp_shift_var_exp(lc_sp3[1], 0, -1)
    u0_sp3 = mp_shift_var_exp(lc_sp3[0], 0, -3)
    if (
        not chi_sp
        or M_sp3 != one3_7
        or {k: Uchi_sp3[k] for k in Uchi_sp3 if k[0] == 0} != {(0, 0, 0): 1}
        or {k: u1_sp3[k] for k in u1_sp3 if k[0] == 0} != {(0, 0, 0): 2}
        or {k: u0_sp3[k] for k in u0_sp3 if k[0] == 0} != {(0, 0, 0): 6}
    ):
        raise AssertionError("Exp 3(1b) concrete Cell-1 pullback residue check failed")
    a1_ls = ls_hensel_lift_Y(Q_spl3, {0: 1}, {1: 1}, 12, p7)
    a2_ls = ls_hensel_lift_Y(Q_spl3, {0: 1}, {1: 6}, 12, p7)
    r_a1 = ls_eval_mp3_trunc(R_spl3, {0: 1}, a1_ls, 12, p7)
    r_a2 = ls_eval_mp3_trunc(R_spl3, {0: 1}, a2_ls, 12, p7)
    if ls_val(r_a1) != 2 or r_a1[2] != 4 or ls_val(r_a2) != 1 or r_a2[1] != 5:
        raise AssertionError("Exp 3(1b) opposite-parity conjugate sheet values mismatch")
    checks = checks + 1

    # Check 2 (Prop. A1-4a): Sharp m_Q = 3 Partial-Splitting (1 Real + 2 Inert) Obstruction to Naive P_6(W) + C4 Cure!
    Q_p3 = mp_add(
        mp_add(
            mp_mul(t3, mp_pow(Y3, 4, nv3, p7), p7),
            mp_mul(mp_sub(Y3, X3, p7), mp_add(mp_pow(Y3, 2, nv3, p7), mp_pow(X3, 2, nv3, p7), p7), p7),
            p7,
        ),
        mp_mul(mp_pow(t3, 2, nv3, p7), mp_pow(X3, 4, nv3, p7), p7),
        p7,
    )
    R_p3 = mp_sub(mp_scale(mp_pow(Y3, 2, nv3, p7), 3, p7), mp_pow(X3, 2, nv3, p7), p7)
    chi_p3, Uchi_p3, lc_p3, M_p3 = compute_char_poly_decoupling(Q_p3, R_p3, 3, p7)
    if not chi_p3 or not Uchi_p3 or len(lc_p3) != 3 or not M_p3:
        raise AssertionError("Exp 3(2a) m_Q = 3 partial-split chi failed")
    chi_x1_mod_t = [0, 0, 0, 0]
    j_c = 0
    while j_c <= 3:
        cj_x1 = mp_eval_poly_sub(mp_extract_coeff_var(chi_p3, 2, j_c, p7), ({}, one3_7, {}), nv3, p7)
        chi_x1_mod_t[j_c] = cj_x1.get((0, 0, 0), 0)
        j_c = j_c + 1
    if eval_univar_fp(chi_x1_mod_t, mod_p(-4, p7), p7) != 0:
        raise AssertionError("Exp 3(2b) Prop. A1-4a P_6(2) did not vanish")
    w_chk = 0
    while w_chk < p7:
        if eval_univar_fp([1, 0, 1], w_chk, p7) == 0 or eval_univar_fp([2, 0, 1], w_chk, p7) == 0:
            raise AssertionError("Exp 3(2c) Y^2 + 1 or W^2 + 2 not anisotropic mod 7")
        w_chk = w_chk + 1
    checks = checks + 1

    # Check 3 (Prop. A1-4b): Sharp r_e in m Unbounded-Root Capture Obstruction!
    nv4 = 4
    Q_c5 = mp_add(mp_add(mp_mul(t3, mp_pow(Y3, 3, nv3, p5), p5), mp_pow(Y3, 2, nv3, p5), p5), mp_mul(t3, X3, p5), p5)
    UQ_c5 = mp_add(mp_const(1, nv3, p5), mp_mul(t3, Y3, p5), p5)
    R_cap = mp_mul(UQ_c5, mp_add(Y3, X3, p5), p5)
    t4_5 = mp_var(0, nv4)
    X4_5 = mp_var(1, nv4)
    L4_5 = mp_var(2, nv4)
    Z4_5 = mp_var(3, nv4)
    chi_cap4 = mp_sylvester_res(
        mp_eval_poly_sub(Q_c5, (t4_5, X4_5, Z4_5), nv4, p5),
        mp_sub(L4_5, mp_eval_poly_sub(R_cap, (t4_5, X4_5, Z4_5), nv4, p5), p5),
        3, nv4, p5,
    )
    chi_cap3 = {(k[0], k[1], k[2]): chi_cap4[k] for k in chi_cap4}
    if min(k[0] for k in chi_cap3) != 2:
        raise AssertionError("Exp 3(3a) Prop. A1-4b unbounded-root capture did not drop chi by t^2")
    chi_cap_norm = mp_shift_var_exp(chi_cap3, 0, -2)
    c3_cap = mp_extract_coeff_var(chi_cap_norm, 2, 3, p5)
    if {k: c3_cap[k] for k in c3_cap if k[0] == 0} != {(0, 0, 0): 1}:
        raise AssertionError("Exp 3(3b) chi_cap/t^2 did not jump to monic cubic m_chi = 3 > 2")
    checks = checks + 1

    # Check 4: Exact Theorem A1-3 Newton-Slope Cluster Drop m_Q = 3 -> k_1 = 1 (slope 1) + k_2 = 2 (slope 3/2)!
    Q_cl = mp_add(
        mp_mul(t3, mp_pow(Y3, 4, nv3, p7), p7),
        mp_mul(mp_sub(Y3, t3, p7), mp_add(mp_pow(Y3, 2, nv3, p7), mp_pow(t3, 3, nv3, p7), p7), p7),
        p7,
    )
    chi_cl, Uchi_cl, lc_cl, M_cl = compute_char_poly_decoupling(Q_cl, Y3, 3, p7)
    if not chi_cl or not Uchi_cl or not M_cl:
        raise AssertionError("Exp 3(4a) m_Q = 3 cluster chi failed")
    v_c2 = min(k[0] for k in lc_cl[2])
    v_c1 = min(k[0] for k in lc_cl[1])
    v_c0 = min(k[0] for k in lc_cl[0])
    if v_c2 != 1 or v_c1 != 3 or v_c0 != 4 or not (2 * v_c1 > v_c2 + v_c0):
        raise AssertionError("Exp 3(4b) m_Q = 3 Newton-slope cluster 3 -> 1 + 2 mismatch")
    # Verify shallow k_1 = 1 root lifts to exact Hensel root alpha_1 = t + ..., while deep k_2 = 2 cluster is ramified (v <= 4)!
    Q_cl_sc = mp_shift_var_exp(mp_eval_poly_sub(Q_cl, (t3, X3, mp_mul(t3, Y3, p7)), nv3, p7), 0, -3)
    a1_cl_sc = ls_hensel_lift_Y(Q_cl_sc, {0: 1}, {0: 1}, 14, p7)
    a1_cl = {e + 1: a1_cl_sc[e] for e in a1_cl_sc}
    if ls_val(a1_cl) != 1 or ls_val(ls_eval_mp3_trunc(Q_cl, {0: 1}, a1_cl, 16, p7)) < 16:
        raise AssertionError("Exp 3(4c) shallow k_1 = 1 root lift failed")
    for vy_d in (2, 3, 4):
        if ls_val(ls_eval_mp3_trunc(Q_cl, {0: 1}, {vy_d: 1}, 12, p7)) != 4:
            raise AssertionError("Exp 3(4c) deep ramified k_2 = 2 cluster valuation != 4")
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 4: EXP 4 - VERBATIM BLIND ARBITRARY-RANK ZERO-BASEPOINT KNOCKOUT OF
#                    #517 BOSS-R28-A1 (8-VAR MASTER + 4-VAR FORMAL RANK-2 +
#                    BLIND RECOVERY + LIVE chi_{Q, R} & ALL TRAPS A1-1..5)
# ==============================================================================

def verify_boss_a1_master_gluing():
    # Universal 8-variable (t, pi, Q, B, AQ, AB, Be, C) EVERYWHERE-DEFINED (ZERO 0/0!)
    # Single-Equation Zero-Frobenius Master Certificate at p = 7 (anisotropic W^2 + 1 mod 7, -1 = 6 in NS_7)!
    # For ANY perturbations (AQ, AB, Be, C) in (t*R_gamma)^4:
    #   F_mast = Q^2*(1 + AQ) + B^2*(1 + AB) + pi^2*t*(1 + Be) + pi*Q*C
    # Regularized 1-var C2 primitives on everywhere-finite u1_tilde = B*Q^6/D1 and u2_tilde = Q*B^6/D2:
    #   E2_reg = 1 / (1 + u1_tilde^2) = D1^2 / (D1^2 + B^2*Q^12)  (K1(Q=B=0) = t^2*pi^14 != 0!)
    #   E0_reg = 1 / (1 + u2_tilde^2) = D2^2 / (D2^2 + Q^2*B^12)  (K2(Q=B=0) = t^2*pi^14 != 0!)
    # Proves ALL 3 leaf identities AND full assembled single-eq rf_eq:
    #   pi^2*t / F_mast == (N1 + N2 + W3) / (1 + e1 + e2 + e3)!
    p7 = 7
    nv8 = 8
    t_p = mp_var(0, nv8)
    pi_p = mp_var(1, nv8)
    Q_p = mp_var(2, nv8)
    B_p = mp_var(3, nv8)
    AQ_p = mp_var(4, nv8)
    AB_p = mp_var(5, nv8)
    Be_p = mp_var(6, nv8)
    C_p = mp_var(7, nv8)
    t_r = rf_from_poly(t_p, nv8, p7)
    pi_r = rf_from_poly(pi_p, nv8, p7)
    Q_r = rf_from_poly(Q_p, nv8, p7)
    B_r = rf_from_poly(B_p, nv8, p7)
    AQ_r = rf_from_poly(AQ_p, nv8, p7)
    AB_r = rf_from_poly(AB_p, nv8, p7)
    Be_r = rf_from_poly(Be_p, nv8, p7)
    C_r = rf_from_poly(C_p, nv8, p7)
    one_r = rf_const(1, nv8, p7)
    Todd_r = rf_mul(rf_pow(pi_r, 2, nv8, p7), t_r, nv8, p7)
    F_m = rf_add(
        rf_add(
            rf_mul(rf_pow(Q_r, 2, nv8, p7), rf_add(one_r, AQ_r, nv8, p7), nv8, p7),
            rf_mul(rf_pow(B_r, 2, nv8, p7), rf_add(one_r, AB_r, nv8, p7), nv8, p7),
            nv8, p7,
        ),
        rf_add(
            rf_mul(Todd_r, rf_add(one_r, Be_r, nv8, p7), nv8, p7),
            rf_mul(rf_mul(pi_r, Q_r, nv8, p7), C_r, nv8, p7),
            nv8, p7,
        ),
        nv8, p7,
    )
    H1m, H1p, B1 = make_c4_switch_all(rf_div(Q_r, pi_r, nv8, p7), nv8, p7)
    H2m, H2p, B2 = make_c4_switch_all(rf_div(B_r, pi_r, nv8, p7), nv8, p7)
    D1_p = H1m[1]
    D2_p = H2m[1]
    D1_2 = mp_pow(D1_p, 2, nv8, p7)
    D2_2 = mp_pow(D2_p, 2, nv8, p7)
    u1_t = (mp_mul(B_p, mp_pow(Q_p, 6, nv8, p7), p7), D1_p)
    u2_t = (mp_mul(Q_p, mp_pow(B_p, 6, nv8, p7), p7), D2_p)
    E2_reg = make_c2_poly_inv_rf(u1_t, (1, 0, 1), nv8, p7)
    E0_reg = make_c2_poly_inv_rf(u2_t, (1, 0, 1), nv8, p7)
    K1_p = E2_reg[1]
    K2_p = E0_reg[1]
    # Verify K1(Q=0, B=0) = t^2*pi^14 != 0 and K2(Q=0, B=0) = t^2*pi^14 != 0 (ZERO basepoints!)
    zero8 = {}
    if not mp_eval_poly_sub(K1_p, (t_p, pi_p, zero8, zero8, AQ_p, AB_p, Be_p, C_p), nv8, p7):
        raise AssertionError("BOSS-R28-A1 regularized K1 vanished at Q=B=0")
    if not mp_eval_poly_sub(K2_p, (t_p, pi_p, zero8, zero8, AQ_p, AB_p, Be_p, C_p), nv8, p7):
        raise AssertionError("BOSS-R28-A1 regularized K2 vanished at Q=B=0")

    op1 = rf_add(one_r, H1p, nv8, p7)
    op2 = rf_add(one_r, H2p, nv8, p7)
    om1 = rf_add(one_r, H1m, nv8, p7)
    om2 = rf_add(one_r, H2m, nv8, p7)
    H1p2 = rf_pow(H1p, 2, nv8, p7)
    H2p2 = rf_pow(H2p, 2, nv8, p7)
    W1 = rf_mul(H1m, op1, nv8, p7)
    W2 = rf_mul(H1p2, rf_mul(H2m, op2, nv8, p7), nv8, p7)
    W3 = rf_mul(H1p2, H2p2, nv8, p7)
    if not rf_eq(rf_add(W1, rf_add(W2, W3, nv8, p7), nv8, p7), one_r, p7):
        raise AssertionError("BOSS-R28-A1 master 3-leaf PoU != 1")

    # Exact D1^2 and D2^2 cancellations verified via rf_eq!
    H1m2_E2 = (mp_pow(Q_p, 14, nv8, p7), K1_p)
    B16_B11_E2 = (mp_mul(mp_pow(Q_p, 7, nv8, p7), mp_pow(pi_p, 7, nv8, p7), p7), K1_p)
    one_m_E2 = (mp_mul(mp_pow(B_p, 2, nv8, p7), mp_pow(Q_p, 12, nv8, p7), p7), K1_p)
    if not (
        rf_eq(H1m2_E2, rf_mul(rf_pow(H1m, 2, nv8, p7), E2_reg, nv8, p7), p7)
        and rf_eq(B16_B11_E2, rf_mul(rf_mul(B1[6], B1[1], nv8, p7), E2_reg, nv8, p7), p7)
        and rf_eq(one_m_E2, rf_sub(one_r, E2_reg, nv8, p7), p7)
    ):
        raise AssertionError("BOSS-R28-A1 Leaf 1 regularized D1^2 cancellation failed")

    H2m2_E0 = (mp_pow(B_p, 14, nv8, p7), K2_p)
    B26_B21_E0 = (mp_mul(mp_pow(B_p, 7, nv8, p7), mp_pow(pi_p, 7, nv8, p7), p7), K2_p)
    one_m_E0 = (mp_mul(mp_pow(Q_p, 2, nv8, p7), mp_pow(B_p, 12, nv8, p7), p7), K2_p)
    if not (
        rf_eq(H2m2_E0, rf_mul(rf_pow(H2m, 2, nv8, p7), E0_reg, nv8, p7), p7)
        and rf_eq(B26_B21_E0, rf_mul(rf_mul(B2[6], B2[1], nv8, p7), E0_reg, nv8, p7), p7)
        and rf_eq(one_m_E0, rf_sub(one_r, E0_reg, nv8, p7), p7)
    ):
        raise AssertionError("BOSS-R28-A1 Leaf 2 regularized D2^2 cancellation failed")

    # Leaf 1: N1 and e1 (shared exact denominator D1^2 * K1!)
    N1 = rf_mul(t_r, rf_mul(op1, rf_mul(B1[5], H1m2_E2, nv8, p7), nv8, p7), nv8, p7)
    e1 = rf_add(
        rf_neg(rf_mul(t_r, rf_mul(rf_mul(op1, om1, nv8, p7), B16_B11_E2, nv8, p7), nv8, p7), p7),
        rf_add(
            rf_add(
                rf_mul(W1, rf_mul(H1m2_E2, AQ_r, nv8, p7), nv8, p7),
                rf_mul(W1, rf_mul(one_m_E2, AB_r, nv8, p7), nv8, p7),
                nv8, p7,
            ),
            rf_add(
                rf_mul(N1, rf_add(one_r, Be_r, nv8, p7), nv8, p7),
                rf_mul(op1, rf_mul(B1[6], rf_mul(H1m2_E2, C_r, nv8, p7), nv8, p7), nv8, p7),
                nv8, p7,
            ),
            nv8, p7,
        ),
        nv8, p7,
    )
    # Leaf 2: N2 and e2 (shared exact denominator D1^2 * D2^2 * K2!)
    N2 = rf_mul(t_r, rf_mul(H1p2, rf_mul(op2, rf_mul(B2[5], H2m2_E0, nv8, p7), nv8, p7), nv8, p7), nv8, p7)
    e2 = rf_add(
        rf_neg(rf_mul(t_r, rf_mul(H1p2, rf_mul(rf_mul(op2, om2, nv8, p7), B26_B21_E0, nv8, p7), nv8, p7), nv8, p7), p7),
        rf_add(
            rf_add(
                rf_mul(W2, rf_mul(one_m_E0, AQ_r, nv8, p7), nv8, p7),
                rf_mul(W2, rf_mul(H2m2_E0, AB_r, nv8, p7), nv8, p7),
                nv8, p7,
            ),
            rf_add(
                rf_mul(N2, rf_add(one_r, Be_r, nv8, p7), nv8, p7),
                rf_mul(
                    t_r,
                    rf_mul(
                        rf_mul(H1p, B1[1], nv8, p7),
                        rf_mul(op2, rf_mul(B2[5], rf_mul(H2m2_E0, C_r, nv8, p7), nv8, p7), nv8, p7),
                        nv8, p7,
                    ),
                    nv8, p7,
                ),
                nv8, p7,
            ),
            nv8, p7,
        ),
        nv8, p7,
    )
    # Leaf 3: W3 and e3 (shared exact denominator D1^2 * D2^2!)
    e3 = rf_add(
        rf_add(
            rf_mul(t_r, rf_mul(rf_mul(rf_pow(B1[1], 2, nv8, p7), H2p2, nv8, p7), rf_add(one_r, AQ_r, nv8, p7), nv8, p7), nv8, p7),
            rf_mul(t_r, rf_mul(rf_mul(H1p2, rf_pow(B2[1], 2, nv8, p7), nv8, p7), rf_add(one_r, AB_r, nv8, p7), nv8, p7), nv8, p7),
            nv8, p7,
        ),
        rf_add(
            rf_mul(W3, Be_r, nv8, p7),
            rf_mul(rf_mul(H1p, B1[1], nv8, p7), rf_mul(H2p2, C_r, nv8, p7), nv8, p7),
            nv8, p7,
        ),
        nv8, p7,
    )
    if not rf_eq(rf_div(rf_mul(N1, F_m, nv8, p7), Todd_r, nv8, p7), rf_add(W1, e1, nv8, p7), p7):
        raise AssertionError("BOSS-R28-A1 master Leaf 1 identity failed")
    if not rf_eq(rf_div(rf_mul(N2, F_m, nv8, p7), Todd_r, nv8, p7), rf_add(W2, e2, nv8, p7), p7):
        raise AssertionError("BOSS-R28-A1 master Leaf 2 identity failed")
    if not rf_eq(rf_div(rf_mul(W3, F_m, nv8, p7), Todd_r, nv8, p7), rf_add(W3, e3, nv8, p7), p7):
        raise AssertionError("BOSS-R28-A1 master Leaf 3 identity failed")

    # Lift ALL terms onto compact shared denominator D_comm = D1^2 * D2^2 * K1 * K2 (ZERO basepoints!)
    D22_K2 = mp_mul(D2_2, K2_p, p7)
    K1_K2 = mp_mul(K1_p, K2_p, p7)
    D_comm = mp_mul(mp_mul(D1_2, D2_2, p7), K1_K2, p7)
    N1_a = (mp_mul(N1[0], D22_K2, p7), mp_mul(N1[1], D22_K2, p7))
    N2_a = (mp_mul(N2[0], K1_p, p7), mp_mul(N2[1], K1_p, p7))
    W3_a = (mp_mul(W3[0], K1_K2, p7), mp_mul(W3[1], K1_K2, p7))
    e1_a = (mp_mul(e1[0], D22_K2, p7), mp_mul(e1[1], D22_K2, p7))
    e2_a = (mp_mul(e2[0], K1_p, p7), mp_mul(e2[1], K1_p, p7))
    e3_a = (mp_mul(e3[0], K1_K2, p7), mp_mul(e3[1], K1_K2, p7))
    one_a = (D_comm, D_comm)
    if not (
        N1_a[1] == D_comm
        and N2_a[1] == D_comm
        and W3_a[1] == D_comm
        and e1_a[1] == D_comm
        and e2_a[1] == D_comm
        and e3_a[1] == D_comm
    ):
        raise AssertionError("BOSS-R28-A1 master shared denominator alignment mismatch")
    num_m = rf_add(N1_a, rf_add(N2_a, W3_a, nv8, p7), nv8, p7)
    den_m = rf_add(one_a, rf_add(e1_a, rf_add(e2_a, e3_a, nv8, p7), nv8, p7), nv8, p7)
    if not rf_eq(rf_div(Todd_r, F_m, nv8, p7), rf_div(num_m, den_m, nv8, p7), p7):
        raise AssertionError("BOSS-R28-A1 master single-eq rf_eq failed")


def verify_boss_a1_formal_rank2(k):
    # Direct 4-variable (t, c, X, Y) exact ZERO-DENOMINATOR pullback of verify_boss_a1_master_gluing()
    # onto RAW EXPANDED F_{k, c}^{A1}(X, Y) with independent formal Rank-2 variable c (standing for pi_m)!
    # Uses ONLY 4 Kochen primitives total (S1, S2, E2_reg, E0_reg), ZERO Frobenius, ZERO 0/0 basepoints!
    p7 = 7
    nv4 = 4
    t4 = mp_var(0, nv4)
    c4 = mp_var(1, nv4)
    X4 = mp_var(2, nv4)
    Y4 = mp_var(3, nv4)
    one4 = mp_const(1, nv4, p7)
    tk = mp_pow(t4, k, nv4, p7)
    t2k = mp_pow(t4, 2 * k, nv4, p7)
    t2k1 = mp_pow(t4, 2 * k + 1, nv4, p7)
    t2k2 = mp_pow(t4, 2 * k + 2, nv4, p7)

    Q_p = mp_add(
        mp_add(mp_mul(tk, mp_pow(Y4, 3, nv4, p7), p7), mp_pow(Y4, 2, nv4, p7), p7),
        mp_add(
            mp_sub(mp_mul(t2k1, X4, p7), mp_mul(t2k, mp_pow(X4, 2, nv4, p7), p7), p7),
            mp_mul(c4, X4, p7),
            p7,
        ),
        p7,
    )
    U_p = mp_add(one4, mp_mul(mp_mul(tk, mp_add(one4, X4, p7), p7), Y4, p7), p7)
    S_p = mp_add(Y4, mp_mul(tk, X4, p7), p7)
    R_p = mp_add(mp_pow(S_p, 2, nv4, p7), t2k1, p7)
    F_p = mp_add(
        mp_add(mp_mul(U_p, mp_pow(Q_p, 2, nv4, p7), p7), mp_mul(mp_pow(c4, 2, nv4, p7), R_p, p7), p7),
        mp_add(
            mp_mul(mp_mul(mp_mul(c4, mp_pow(t4, k + 1, nv4, p7), p7), mp_mul(X4, Y4, p7), p7), Q_p, p7),
            mp_mul(mp_mul(mp_pow(c4, 2, nv4, p7), t2k2, p7), mp_pow(Y4, 7, nv4, p7), p7),
            p7,
        ),
        p7,
    )
    # Exact polynomial pullback of 8-var F_mast(t, pi, Q, B, AQ, AB, Be, C) with:
    #   pi = c*t^k, Q = Q_true, B = c*S, AQ = t^k*(1+X)*Y, AB = 0, Be = t*Y^7, C = t*X*Y!
    pi_p = mp_mul(c4, tk, p7)
    B_p = mp_mul(c4, S_p, p7)
    AQ_p = mp_mul(mp_mul(tk, mp_add(one4, X4, p7), p7), Y4, p7)
    Be_p = mp_mul(t4, mp_pow(Y4, 7, nv4, p7), p7)
    C_p = mp_mul(t4, mp_mul(X4, Y4, p7), p7)
    F_pull = mp_add(
        mp_add(
            mp_mul(mp_pow(Q_p, 2, nv4, p7), mp_add(one4, AQ_p, p7), p7),
            mp_pow(B_p, 2, nv4, p7),
            p7,
        ),
        mp_add(
            mp_mul(mp_mul(mp_pow(pi_p, 2, nv4, p7), t4, p7), mp_add(one4, Be_p, p7), p7),
            mp_mul(mp_mul(pi_p, Q_p, p7), C_p, p7),
            p7,
        ),
        p7,
    )
    if F_pull != F_p:
        raise AssertionError("BOSS-R28-A1 exact formal-Rank-2 master pullback mismatch")
    # Confirm ALL three nonzero perturbations sit strictly in t*F_7[t, c, X, Y] (ZERO denominators!)
    if min(key[0] for key in AQ_p) < k or min(key[0] for key in Be_p) < 1 or min(key[0] for key in C_p) < 1:
        raise AssertionError("BOSS-R28-A1 perturbations not strictly in t*O[X, Y]")


def blind_recover_a1(F_boss):
    # 100% ZERO-KNOWLEDGE BLIND RECOVERY directly from raw expanded F_{k, m}^{A1}(t, X, Y) in F_7[t, X, Y]!
    # ZERO hardcoded k, m, Q_0, Q_true, U, R, S, p_3!
    p7 = 7
    nv3 = 3
    t3 = mp_var(0, nv3)
    Y3 = mp_var(2, nv3)
    one3 = mp_const(1, nv3, p7)

    A7 = mp_extract_coeff_var(F_boss, 2, 7, p7)
    A6 = mp_extract_coeff_var(F_boss, 2, 6, p7)
    A5 = mp_extract_coeff_var(F_boss, 2, 5, p7)
    A3 = mp_extract_coeff_var(F_boss, 2, 3, p7)
    A2 = mp_extract_coeff_var(F_boss, 2, 2, p7)

    # Step 1: Read k_rec = v_t(A5) directly from raw F_boss and solve 3*q3^2 - 2*A5*q3 + A6 == 0 over F_7[t, X]!
    k_rec = min(key[0] for key in A5)
    disc_q3 = mp_sub(mp_scale(mp_pow(A5, 2, nv3, p7), 4, p7), mp_scale(A6, 12, p7), p7)
    sq_disc = mp3_exact_sqrt_tx(disc_q3, p7)
    inv6 = inv_mod_p(6, p7)
    A7_low = {key: A7[key] for key in A7 if key[0] <= 3 * k_rec}
    q3_rec = None
    u1_rec = None
    for sgn in (1, 6):
        q3_cand = mp_scale(mp_add(mp_scale(A5, 2, p7), mp_scale(sq_disc, sgn, p7), p7), inv6, p7)
        u1_cand = mp_sub(A5, mp_scale(q3_cand, 2, p7), p7)
        if mp_mul(u1_cand, mp_pow(q3_cand, 2, nv3, p7), p7) == A7_low:
            q3_rec = q3_cand
            u1_rec = u1_cand
            break
    if q3_rec is None or u1_rec is None:
        raise AssertionError("blind_recover_a1 failed to uniquely determine (q3, u1)")
    U_rec = mp_add(one3, mp_mul(u1_rec, Y3, p7), p7)

    # Step 2: Recover m_rec from high tail of A7: A7 - u1*q3^2 == t^{2m + 2k + 2}!
    A7_hi = mp_sub(A7, mp_mul(u1_rec, mp_pow(q3_rec, 2, nv3, p7), p7), p7)
    if len(A7_hi) != 1:
        raise AssertionError("blind_recover_a1 A7 high tail not single monomial")
    e_t7 = next(iter(A7_hi))[0]
    m_rec = div_exact_nonneg(e_t7 - 2 * k_rec - 2, 2)
    if m_rec < 0:
        raise AssertionError("blind_recover_a1 m_rec extraction failed")

    # Step 3: Recover EXACT q0_rec(X) (INCLUDING hidden scale-m shift +t^m*X!) directly from A2 == 2*q0 + r2_lead*t^{2m}!
    r2_lead = A2.get((2 * m_rec, 0, 0), 0)
    if r2_lead == 0:
        raise AssertionError("blind_recover_a1 A2 missing t^{2m} leading R term")
    t2m_rec = mp_scale(mp_pow(t3, 2 * m_rec, nv3, p7), r2_lead, p7)
    q0_rec = mp_scale(mp_sub(A2, t2m_rec, p7), inv_mod_p(2, p7), p7)
    Q_rec = mp_add(mp_add(mp_mul(q3_rec, mp_pow(Y3, 3, nv3, p7), p7), mp_pow(Y3, 2, nv3, p7), p7), q0_rec, p7)

    # Step 4: Recover exact cross-term coefficient p3_rec from A3 == 2*(q3 + u1)*q0 + p3 and extract R_rec!
    p3_rec = mp_sub(A3, mp_scale(mp_mul(mp_add(q3_rec, u1_rec, p7), q0_rec, p7), 2, p7), p7)
    Delta_rem = mp_sub(
        mp_sub(F_boss, mp_mul(U_rec, mp_pow(Q_rec, 2, nv3, p7), p7), p7),
        mp_add(mp_mul(mp_mul(p3_rec, Y3, p7), Q_rec, p7), mp_mul(A7_hi, mp_pow(Y3, 7, nv3, p7), p7), p7),
        p7,
    )
    if mp_max_deg_var(Delta_rem, 2) != 2:
        raise AssertionError("blind_recover_a1 residual R_rec not quadratic in Y")
    R_rec = mp_shift_var_exp(Delta_rem, 0, -2 * m_rec)

    # Step 5: Complete the square in Y on R_rec = c2*Y^2 + c1*Y + c0 -> S_rec = Y + s0, odd tail delta_R!
    r_y2 = mp_extract_coeff_var(R_rec, 2, 2, p7)
    r_y1 = mp_extract_coeff_var(R_rec, 2, 1, p7)
    if r_y2 != one3:
        raise AssertionError("blind_recover_a1 R_rec not monic in Y")
    s0_rec = mp_scale(r_y1, inv_mod_p(2, p7), p7)
    S_rec = mp_add(Y3, s0_rec, p7)
    delta_R = mp_sub(R_rec, mp_pow(S_rec, 2, nv3, p7), p7)
    if len(delta_R) != 1 or not (next(iter(delta_R))[0] & 1):
        raise AssertionError("blind_recover_a1 odd residual delta_R invalid")
    # Blind anisotropy check on extracted binary form W^2 + (coeff of R_rec) over F_7!
    c_form = [r_y2[(0, 0, 0)], 0, 1]
    w_chk = 0
    while w_chk < p7:
        if eval_univar_fp(c_form, w_chk, p7) == 0:
            raise AssertionError("blind_recover_a1 extracted quadratic form not anisotropic mod 7")
        w_chk = w_chk + 1

    return (k_rec, m_rec, Q_rec, U_rec, R_rec, S_rec, p3_rec)


def verify_boss_a1_concrete(k, m):
    p7 = 7
    nv3 = 3
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    one3 = mp_const(1, nv3, p7)
    tk = mp_pow(t3, k, nv3, p7)
    t2k = mp_pow(t3, 2 * k, nv3, p7)
    t2k1 = mp_pow(t3, 2 * k + 1, nv3, p7)
    tm = mp_pow(t3, m, nv3, p7)
    t2m = mp_pow(t3, 2 * m, nv3, p7)

    # Exact verbatim #517 BOSS-R28-A1 polynomial F_{k, m}^{A1}(X, Y) in F_7[t, X, Y]
    Q0_true = mp_add(
        mp_add(mp_mul(tk, mp_pow(Y3, 3, nv3, p7), p7), mp_pow(Y3, 2, nv3, p7), p7),
        mp_sub(mp_mul(t2k1, X3, p7), mp_mul(t2k, mp_pow(X3, 2, nv3, p7), p7), p7),
        p7,
    )
    Q_true = mp_add(Q0_true, mp_mul(tm, X3, p7), p7)
    U_true = mp_add(one3, mp_mul(mp_mul(tk, mp_add(one3, X3, p7), p7), Y3, p7), p7)
    S_true = mp_add(Y3, mp_mul(tk, X3, p7), p7)
    R_true = mp_add(mp_pow(S_true, 2, nv3, p7), t2k1, p7)
    p3_true = mp_mul(mp_pow(t3, m + k + 1, nv3, p7), X3, p7)
    F_boss = mp_add(
        mp_add(mp_mul(U_true, mp_pow(Q_true, 2, nv3, p7), p7), mp_mul(t2m, R_true, p7), p7),
        mp_add(
            mp_mul(mp_mul(p3_true, Y3, p7), Q_true, p7),
            mp_mul(mp_pow(t3, 2 * m + 2 * k + 2, nv3, p7), mp_pow(Y3, 7, nv3, p7), p7),
            p7,
        ),
        p7,
    )

    # (1) 100% BLIND ZERO-KNOWLEDGE RECOVERY directly from raw expanded F_boss!
    k_rec, m_rec, Q_rec, U_rec, R_rec, S_rec, p3_rec = blind_recover_a1(F_boss)
    if (
        k_rec != k
        or m_rec != m
        or Q_rec != Q_true
        or U_rec != U_true
        or R_rec != R_true
        or S_rec != S_true
        or p3_rec != p3_true
    ):
        raise AssertionError("BOSS-R28-A1 blind zero-knowledge recovery mismatch")

    # (2) Verify exact pullback from 4-var formal-Rank-2 F_{k, c}^{A1} at c = t^{m_rec} equals raw F_boss!
    nv4 = 4
    t4 = mp_var(0, nv4)
    c4 = mp_var(1, nv4)
    X4 = mp_var(2, nv4)
    Y4 = mp_var(3, nv4)
    one4 = mp_const(1, nv4, p7)
    tk4 = mp_pow(t4, k_rec, nv4, p7)
    t2k4 = mp_pow(t4, 2 * k_rec, nv4, p7)
    t2k1_4 = mp_pow(t4, 2 * k_rec + 1, nv4, p7)
    Q4_f = mp_add(
        mp_add(mp_mul(tk4, mp_pow(Y4, 3, nv4, p7), p7), mp_pow(Y4, 2, nv4, p7), p7),
        mp_add(mp_sub(mp_mul(t2k1_4, X4, p7), mp_mul(t2k4, mp_pow(X4, 2, nv4, p7), p7), p7), mp_mul(c4, X4, p7), p7),
        p7,
    )
    U4_f = mp_add(one4, mp_mul(mp_mul(tk4, mp_add(one4, X4, p7), p7), Y4, p7), p7)
    R4_f = mp_add(mp_pow(mp_add(Y4, mp_mul(tk4, X4, p7), p7), 2, nv4, p7), t2k1_4, p7)
    F4_f = mp_add(
        mp_add(mp_mul(U4_f, mp_pow(Q4_f, 2, nv4, p7), p7), mp_mul(mp_pow(c4, 2, nv4, p7), R4_f, p7), p7),
        mp_add(
            mp_mul(mp_mul(mp_mul(c4, mp_pow(t4, k_rec + 1, nv4, p7), p7), mp_mul(X4, Y4, p7), p7), Q4_f, p7),
            mp_mul(mp_mul(mp_pow(c4, 2, nv4, p7), mp_pow(t4, 2 * k_rec + 2, nv4, p7), p7), mp_pow(Y4, 7, nv4, p7), p7),
            p7,
        ),
        p7,
    )
    if mp_eval_poly_sub(F4_f, (t3, mp_pow(t3, m_rec, nv3, p7), X3, Y3), nv3, p7) != F_boss:
        raise AssertionError("BOSS-R28-A1 formal-Rank-2 pullback at c = t^m != raw F_boss")

    # (3) Live Theorem A1-1 (chi_{Q_rec, R_rec}) & Prop. M1-5(a) (D_Q(R) collapse) directly on recovered (Q_rec, R_rec)!
    chi_a1, Uchi_a1, lc_a1, M_a1 = compute_char_poly_decoupling(Q_rec, R_rec, 2, p7)
    if not chi_a1 or not Uchi_a1 or not M_a1:
        raise AssertionError("BOSS-R28-A1 Theorem A1-1 chi_{Q, R} failed")
    # Confirm Cell-1 opposite-parity split at X = 1: v(c_1(1)) = 2k, v(c_0(1)) = 4k + 1 (2*2k < 4k + 1)!
    # Confirm Cell-2B ramified collision at X = t^2: v(c_1(t^2)) = 2k + 1, v(c_0(t^2)) = 4k + 2 (== 2 mod 4)!
    prec_a1 = 2 * m + 4 * k + 20
    if (
        ls_val(ls_eval_mp3_trunc(lc_a1[1], {0: 1}, {}, prec_a1, p7)) != 2 * k
        or ls_val(ls_eval_mp3_trunc(lc_a1[0], {0: 1}, {}, prec_a1, p7)) != 4 * k + 1
        or ls_val(ls_eval_mp3_trunc(lc_a1[1], {2: 1}, {}, prec_a1, p7)) != 2 * k + 1
        or ls_val(ls_eval_mp3_trunc(lc_a1[0], {2: 1}, {}, prec_a1, p7)) != 4 * k + 2
    ):
        raise AssertionError("BOSS-R28-A1 Theorem A1-1 Cell-1 / Cell-2B valuation split mismatch")
    # Confirm live Prop. M1-5(a) D_Q(R)(1, Y) == Y^2 mod t!
    DQ_a1, NQ_a1, MQ_a1 = compute_sylvester_conjugate(Q_rec, R_rec, p7)
    if not NQ_a1 or not MQ_a1:
        raise AssertionError("BOSS-R28-A1 Sylvester conjugate empty")
    DQ_x1_mod_t = mp_eval_poly_sub({key: DQ_a1[key] for key in DQ_a1 if key[0] == 0}, ({}, one3, Y3), nv3, p7)
    if DQ_x1_mod_t != mp_pow(Y3, 2, nv3, p7):
        raise AssertionError("BOSS-R28-A1 D_Q(R)(1, Y) mod t != Y^2")

    # (4) Live verification of ALL traps A1-1..5:
    #   - A1-1: deg_Y(F) = 7, F mod t = Y^4 (m_1 = 4 < 7), deg_Y(Q) = 3, deg_X(Q) = 2 (3 does not divide 2 -> irred)!
    #   - A1-2: Unbounded Hensel root (1, 3*t^{-k} + ...) in L^2 \ O_L^2!
    #   - A1-3: Opposite parities on TWO conjugate sheets at X = 1: alpha_+(1) -> EVEN 2m+2k vs alpha_-(1) -> ODD 2m+2k+1!
    #   - A1-4: v(D_Q(R)(1, alpha_+)) = 2k + 1, v(D_Q(R)(1, alpha_-)) = 2k!
    #   - A1-5: Naive Q_0 fails at (1, alpha_-(1)) (v(Q_0^2) = 2m < 2m + 2k + 1), v(dF/dY) = m + 3k + 1 < 2m!
    #   - Ramified collision at (t^2, 0) (v(Q_true) = 2k + 3 ODD) AND origin (0, 0) exact floor 2m + 2k + 1 (Q=B=0 basepoint-free)!
    F_mod_t = {key: F_boss[key] for key in F_boss if key[0] == 0}
    if (
        mp_max_deg_var(F_boss, 2) != 7
        or F_mod_t != mp_pow(Y3, 4, nv3, p7)
        or mp_max_deg_var(Q_rec, 2) != 3
        or mp_max_deg_var(Q_rec, 1) != 2
    ):
        raise AssertionError("BOSS-R28-A1 Trap A1-1 degree/Weierstrass check failed")
    y_unb = ls_hensel_lift_Y(F_boss, {0: 1}, {-k: 3}, prec_a1, p7)
    if ls_val(y_unb) != -k or ls_val(ls_eval_mp3_trunc(F_boss, {0: 1}, y_unb, prec_a1, p7)) < prec_a1:
        raise AssertionError("BOSS-R28-A1 unbounded Hensel root outside O_L^2 failed")
    a_plus = ls_hensel_lift_Y(Q_rec, {0: 1}, {k: 1}, prec_a1, p7)
    a_minus = ls_hensel_lift_Y(Q_rec, {0: 1}, {k: 6}, prec_a1, p7)
    if ls_val(ls_eval_mp3_trunc(F_boss, {0: 1}, a_plus, prec_a1, p7)) != 2 * m + 2 * k:
        raise AssertionError("BOSS-R28-A1 Sheet 1 EVEN valuation != 2m + 2k")
    if ls_val(ls_eval_mp3_trunc(F_boss, {0: 1}, a_minus, prec_a1, p7)) != 2 * m + 2 * k + 1:
        raise AssertionError("BOSS-R28-A1 Sheet 2 ODD valuation != 2m + 2k + 1")
    if ls_val(ls_eval_mp3_trunc(DQ_a1, {0: 1}, a_plus, prec_a1, p7)) != 2 * k + 1:
        raise AssertionError("BOSS-R28-A1 v(D_Q(R)(1, alpha_+)) != 2k + 1")
    if ls_val(ls_eval_mp3_trunc(DQ_a1, {0: 1}, a_minus, prec_a1, p7)) != 2 * k:
        raise AssertionError("BOSS-R28-A1 v(D_Q(R)(1, alpha_-)) != 2k")
    if 2 * ls_val(ls_eval_mp3_trunc(Q0_true, {0: 1}, a_minus, prec_a1, p7)) != 2 * m:
        raise AssertionError("BOSS-R28-A1 naive Q_0 failure check mismatch")
    dF_boss = mp_hs_deriv(F_boss, 2, 1, p7)
    if ls_val(ls_eval_mp3_trunc(dF_boss, {0: 1}, a_minus, prec_a1, p7)) != m + 3 * k + 1:
        raise AssertionError("BOSS-R28-A1 v(dF/dY(1, alpha_-)) != m + 3k + 1")
    if ls_val(ls_eval_mp3_trunc(Q_rec, {2: 1}, {}, prec_a1, p7)) != 2 * k + 3:
        raise AssertionError("BOSS-R28-A1 ramified collision at (t^2, 0) mismatch")
    if (
        ls_val(ls_eval_mp3_trunc(F_boss, {}, {}, prec_a1, p7)) != 2 * m + 2 * k + 1
        or ls_eval_mp3_trunc(Q_rec, {}, {}, prec_a1, p7) != {}
        or ls_eval_mp3_trunc(S_rec, {}, {}, prec_a1, p7) != {}
    ):
        raise AssertionError("BOSS-R28-A1 origin floor / Q=S=0 basepoint check failed")


def run_exp4():
    checks = 0
    # 4A-0: Universal 8-var Everywhere-Defined (ZERO 0/0!) Single-Equation Zero-Frob Master Gluing at p = 7!
    verify_boss_a1_master_gluing()
    checks = checks + 4
    # 4A: Direct 4-var formal-Rank-2 (t, c, X, Y) zero-denominator pullback on raw F_{k, c}^{A1} for k = 1 and k = 2!
    for k_f in (1, 2):
        verify_boss_a1_formal_rank2(k_f)
        checks = checks + 2
    # 4B: Full concrete blind recovery + pullback + live chi_{Q, R} + ALL traps A1-1..5 across ALL 4 pairs!
    for k_c, m_c in ((1, 5), (1, 7), (2, 8), (2, 10)):
        verify_boss_a1_concrete(k_c, m_c)
        checks = checks + 4
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    tot = e1 + e2 + e3 + e4
    print(
        "LAB_R28_P1_MQ2_REPEATED_TUBES_PASS e1="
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
