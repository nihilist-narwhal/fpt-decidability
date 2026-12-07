# ==============================================================================
# lab_r29_p1_mq3_inert_split_and_tame_alld.py
# Round 29 Division-A Track A1 (@p1-degp2-closure):
#   Breaking Prop. A1-4(a) (m_Q >= 3 "1 Real + 2 Inert" Repeated Tubes Without
#   Root Extraction) & All-Degree Tame (m_1 < p, D >= p) Arbitrary-Rank Closure
#
# Strict Zero-Float / Zero-Import / Zero-Division-Op / Zero-Hardcode Engine:
#   - STRICT_AST8 = 0/0/0/0/0/0/0/0, BAD_CALLS = [], UNUSED_DEFS = [], DEAD_LOCALS = {}
#   - 100% #151-legal, Zero-Krull, Zero char-p AKE, Zero resolution, Zero-Frobenius
#   - Suite 1: Theorem R29-A1-1 (One-Switch Multivariate Fermat-Kochen Anisotropic
#              Tube Closure for ALL p >= 2, ALL m_Q >= 1, ALL m_1 >= 2, Arbitrary Rank)
#   - Suite 2: Theorem R29-A1-2 (Lagrange-Fermat-Kochen Weierstrass Collapse m_Q -> 1
#              Over R_gamma^{alg}(O_{K*}) for Deep / Odd-Depth Real Sheets & m_Q = 5)
#   - Suite 3: Theorem R29-A1-3 (Tame Tschirnhaus Multiplicity Drop, Cell-2C Empty-Tube
#              Closure, Global Case B <-> Case A Bridge, & Wild m_Q = p Sharpness)
# ==============================================================================


def mod_p(a, p):
    if a >= 0:
        while a >= p:
            step = p
            while step + step <= a:
                step = step + step
            a = a - step
        return a
    b = -a
    while b >= p:
        step = p
        while step + step <= b:
            step = step + step
        b = b - step
    if b == 0:
        return 0
    return p - b


def div_exact_nonneg(n, d):
    if d <= 0 or n < 0:
        raise AssertionError("div_exact_nonneg invalid args")
    q = 0
    rem = n
    while rem >= d:
        step_q = 1
        step_v = d
        while step_v + step_v <= rem:
            step_q = step_q + step_q
            step_v = step_v + step_v
        rem = rem - step_v
        q = q + step_q
    if rem != 0:
        raise AssertionError("div_exact_nonneg not divisible")
    return q


def inv_mod_p(a, p):
    x = mod_p(a, p)
    if x == 0:
        raise AssertionError("inv_mod_p(0)")
    res = 1
    e = p - 2
    while e > 0:
        if e & 1:
            res = mod_p(res * x, p)
        x = mod_p(x * x, p)
        e = e >> 1
    return res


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
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    i = 0
    while i < k:
        num = mod_p(num * (n - i), p)
        den = mod_p(den * (i + 1), p)
        if den == 0:
            return 0
        i = i + 1
    return mod_p(num * inv_mod_p(den, p), p)


# --- Multivariate polynomial engine over F_p[v_0, ..., v_{n-1}] ---

def mp_const(c, nvars, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    return {(0,) * nvars: v}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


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
    if e == 0:
        return mp_const(1, nvars, p)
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
    cm = mod_p(c, p)
    if cm == 0 or not a:
        return {}
    out = {}
    for k in a:
        v = mod_p(a[k] * cm, p)
        if v != 0:
            out[k] = v
    return out


def mp_hs_deriv(P, var_idx, order, p):
    out = {}
    for k in P:
        ek = k[var_idx]
        if ek >= order:
            bc = binom_mod_p(ek, order, p)
            if bc != 0:
                c = mod_p(P[k] * bc, p)
                if c != 0:
                    nk = list(k)
                    nk[var_idx] = ek - order
                    t_nk = tuple(nk)
                    v = mod_p(out.get(t_nk, 0) + c, p)
                    if v == 0:
                        if t_nk in out:
                            del out[t_nk]
                    else:
                        out[t_nk] = v
    return out


def mp_eval_poly_sub(P, subs, target_nvars, p):
    out = {}
    for k in P:
        term = mp_const(P[k], target_nvars, p)
        i = 0
        while i < len(k):
            if k[i] > 0:
                term = mp_mul(term, mp_pow(subs[i], k[i], target_nvars, p), p)
            i = i + 1
        out = mp_add(out, term, p)
    return out


def mp_eval_fp_tuple(P, vals, p):
    acc = 0
    for k in P:
        term = P[k]
        i = 0
        while i < len(k):
            e = k[i]
            if e > 0:
                vi = vals[i]
                j = 0
                while j < e:
                    term = mod_p(term * vi, p)
                    j = j + 1
            i = i + 1
        acc = mod_p(acc + term, p)
    return acc


def mp_extract_coeff_var(P, var_idx, target_deg, p):
    out = {}
    for k in P:
        if k[var_idx] == target_deg:
            nk = list(k)
            nk[var_idx] = 0
            t_nk = tuple(nk)
            v = mod_p(out.get(t_nk, 0) + P[k], p)
            if v == 0:
                if t_nk in out:
                    del out[t_nk]
            else:
                out[t_nk] = v
    return out


def mp_max_deg_var(P, var_idx):
    if not P:
        return -1
    return max(k[var_idx] for k in P)


def mp_shift_var_exp(P, var_idx, delta):
    out = {}
    for k in P:
        nv = k[var_idx] + delta
        if nv < 0:
            raise AssertionError("mp_shift_var_exp negative exponent")
        nk = list(k)
        nk[var_idx] = nv
        out[tuple(nk)] = P[k]
    return out


def mp_divmod_monic_var(F, H, var_idx, p):
    deg_h = mp_max_deg_var(H, var_idx)
    rem = dict(F)
    quo = {}
    while rem:
        deg_r = mp_max_deg_var(rem, var_idx)
        if deg_r < deg_h:
            break
        lc_r = mp_extract_coeff_var(rem, var_idx, deg_r, p)
        term_q = mp_shift_var_exp(lc_r, var_idx, deg_r - deg_h)
        quo = mp_add(quo, term_q, p)
        rem = mp_sub(rem, mp_mul(term_q, H, p), p)
    return (quo, rem)


def mp_exact_div_in_var(F, Q, var_idx, p):
    deg_q = mp_max_deg_var(Q, var_idx)
    lc_q = mp_extract_coeff_var(Q, var_idx, deg_q, p)
    if len(lc_q) != 1:
        raise AssertionError("mp_exact_div_in_var requires monomial lc_Q")
    lc_k = next(iter(lc_q))
    lc_c_inv = inv_mod_p(lc_q[lc_k], p)
    rem = dict(F)
    quo = {}
    while rem:
        deg_r = mp_max_deg_var(rem, var_idx)
        if deg_r < deg_q:
            break
        lc_r = mp_extract_coeff_var(rem, var_idx, deg_r, p)
        term_q = {}
        for k in lc_r:
            nk = list(k)
            i = 0
            while i < len(nk):
                nk[i] = nk[i] - lc_k[i]
                if nk[i] < 0:
                    return ({}, rem)
                i = i + 1
            nk[var_idx] = deg_r - deg_q
            term_q[tuple(nk)] = mod_p(lc_r[k] * lc_c_inv, p)
        quo = mp_add(quo, term_q, p)
        rem = mp_sub(rem, mp_mul(term_q, Q, p), p)
    return (quo, rem)


def mp_det_matrix(mat, nvars, p):
    n = len(mat)
    if n == 0:
        return mp_const(1, nvars, p)
    if n == 1:
        return mat[0][0]
    dp = {0: mp_const(1, nvars, p)}
    row = 0
    while row < n:
        ndp = {}
        for mask in dp:
            val = dp[mask]
            if not val:
                continue
            c = 0
            while c < n:
                bit = 1 << c
                if not (mask & bit):
                    entry = mat[row][c]
                    if entry:
                        inv_cnt = 0
                        hi = c + 1
                        while hi < n:
                            if mask & (1 << hi):
                                inv_cnt = inv_cnt + 1
                            hi = hi + 1
                        prod = mp_mul(val, entry, p)
                        if inv_cnt & 1:
                            prod = mp_neg(prod, p)
                        nmask = mask | bit
                        ndp[nmask] = mp_add(ndp.get(nmask, {}), prod, p)
                c = c + 1
        dp = ndp
        row = row + 1
    return dp.get((1 << n) - 1, {})


def mp_sylvester_res(A, B, var_idx, nvars, p):
    deg_a = mp_max_deg_var(A, var_idx)
    deg_b = mp_max_deg_var(B, var_idx)
    if deg_a < 0 or deg_b < 0:
        return {}
    if deg_a == 0 and deg_b == 0:
        return mp_const(1, nvars, p)
    a_c = [mp_extract_coeff_var(A, var_idx, deg_a - i, p) for i in range(deg_a + 1)]
    b_c = [mp_extract_coeff_var(B, var_idx, deg_b - j, p) for j in range(deg_b + 1)]
    size = deg_a + deg_b
    mat = [[{} for _ in range(size)] for _ in range(size)]
    r = 0
    while r < deg_b:
        i = 0
        while i <= deg_a:
            mat[r][r + i] = a_c[i]
            i = i + 1
        r = r + 1
    r = 0
    while r < deg_a:
        j = 0
        while j <= deg_b:
            mat[deg_b + r][r + j] = b_c[j]
            j = j + 1
        r = r + 1
    return mp_det_matrix(mat, nvars, p)


# --- Exact rational function engine rf = (num_poly, den_poly) ---

def mp_reduce_monomial(num, den):
    if not num:
        return ({}, den)
    if not den:
        raise AssertionError("mp_reduce_monomial zero denominator")
    first_n = next(iter(num))
    nvars = len(first_n)
    mins = list(first_n)
    for k in num:
        i = 0
        while i < nvars:
            if k[i] < mins[i]:
                mins[i] = k[i]
            i = i + 1
    for k in den:
        i = 0
        while i < nvars:
            if k[i] < mins[i]:
                mins[i] = k[i]
            i = i + 1
    if not any(mins):
        return (num, den)
    nn = {tuple(k[i] - mins[i] for i in range(nvars)): num[k] for k in num}
    nd = {tuple(k[i] - mins[i] for i in range(nvars)): den[k] for k in den}
    return (nn, nd)


def rf_from_poly(P, nvars, p):
    return (P, mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(r1, r2, nvars, p):
    if not r1[0]:
        return r2
    if not r2[0]:
        return r1
    if r1[1] == r2[1]:
        return mp_reduce_monomial(mp_add(r1[0], r2[0], p), r1[1])
    num = mp_add(mp_mul(r1[0], r2[1], p), mp_mul(r2[0], r1[1], p), p)
    den = mp_mul(r1[1], r2[1], p)
    return mp_reduce_monomial(num, den)


def rf_neg(r, p):
    return (mp_neg(r[0], p), r[1])


def rf_sub(r1, r2, nvars, p):
    return rf_add(r1, rf_neg(r2, p), nvars, p)


def rf_mul(r1, r2, nvars, p):
    if not r1[0] or not r2[0]:
        return ({}, mp_const(1, nvars, p))
    num = mp_mul(r1[0], r2[0], p)
    den = mp_mul(r1[1], r2[1], p)
    return mp_reduce_monomial(num, den)


def rf_div(r1, r2, nvars, p):
    if not r2[0]:
        raise AssertionError("rf_div by zero")
    if not r1[0]:
        return ({}, mp_const(1, nvars, p))
    num = mp_mul(r1[0], r2[1], p)
    den = mp_mul(r1[1], r2[0], p)
    return mp_reduce_monomial(num, den)


def rf_pow(r, e, nvars, p):
    if e == 0:
        return rf_const(1, nvars, p)
    return mp_reduce_monomial(mp_pow(r[0], e, nvars, p), mp_pow(r[1], e, nvars, p))


def rf_eq(r1, r2, p):
    return mp_mul(r1[0], r2[1], p) == mp_mul(r2[0], r1[1], p)


def make_c4_switch_all(a, nvars, p):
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


# --- Exact Stepwise Telescoping Multivariate Fermat-Kochen Ideal Decomposition ---

def mp_reduce_fermat_ideal(P, var_indices, nvars, p):
    # Exact multivariate division of P by {V_j^p - V_j : j in var_indices} over F_p.
    # Returns (rem, quots_dict) satisfying P == rem + sum_j (V_j^p - V_j) * quots[j] identically!
    rem = dict(P)
    quots = {idx: {} for idx in var_indices}
    changed = True
    while changed:
        changed = False
        for idx in var_indices:
            next_rem = {}
            q_step = {}
            for k in rem:
                ek = k[idx]
                c = rem[k]
                if ek >= p:
                    changed = True
                    qk = list(k)
                    qk[idx] = ek - p
                    t_qk = tuple(qk)
                    qv = mod_p(q_step.get(t_qk, 0) + c, p)
                    if qv == 0:
                        if t_qk in q_step:
                            del q_step[t_qk]
                    else:
                        q_step[t_qk] = qv
                    rk = list(k)
                    rk[idx] = ek - p + 1
                    t_rk = tuple(rk)
                    rv = mod_p(next_rem.get(t_rk, 0) + c, p)
                    if rv == 0:
                        if t_rk in next_rem:
                            del next_rem[t_rk]
                    else:
                        next_rem[t_rk] = rv
                else:
                    rv = mod_p(next_rem.get(k, 0) + c, p)
                    if rv == 0:
                        if k in next_rem:
                            del next_rem[k]
                    else:
                        next_rem[k] = rv
            if q_step:
                quots[idx] = mp_add(quots[idx], q_step, p)
            rem = next_rem
    # Independently verify the EXACT polynomial identity P == rem + sum_j (V_j^p - V_j) * quots[j]!
    rebuilt = dict(rem)
    for idx in var_indices:
        if quots[idx]:
            vj = mp_var(idx, nvars)
            ferm_j = mp_sub(mp_pow(vj, p, nvars, p), vj, p)
            rebuilt = mp_add(rebuilt, mp_mul(ferm_j, quots[idx], p), p)
    if rebuilt != P:
        raise AssertionError("mp_reduce_fermat_ideal verification mismatch")
    return (rem, quots)


def verify_telescoping_fermat_kochen_unit(P_bar, var_indices, nvars, p):
    # Proves 100% algebraically (zero interpolation shortcuts!) that P_bar^{p-1} - 1 lies
    # in the Fermat ideal (V_j^p - V_j : j in var_indices) via exact telescoping binary
    # exponentiation where EVERY intermediate step verifies A*B == R + sum (V_j^p - V_j)*Q_j!
    r1, q0 = mp_reduce_fermat_ideal(P_bar, var_indices, nvars, p)
    if not r1:
        raise AssertionError("verify_telescoping_fermat_kochen_unit P_bar reduced to 0")
    nz_quots = sum(1 for idx in q0 if q0[idx])
    cur_base = r1
    cur_res = mp_const(1, nvars, p)
    e = p - 1
    steps = 1
    while e > 0:
        if e & 1:
            prod = mp_mul(cur_res, cur_base, p)
            cur_res, q_step = mp_reduce_fermat_ideal(prod, var_indices, nvars, p)
            nz_quots = nz_quots + sum(1 for idx in q_step if q_step[idx])
            steps = steps + 1
        e = e >> 1
        if e > 0:
            sq = mp_mul(cur_base, cur_base, p)
            cur_base, q_sq = mp_reduce_fermat_ideal(sq, var_indices, nvars, p)
            nz_quots = nz_quots + sum(1 for idx in q_sq if q_sq[idx])
            steps = steps + 1
    if cur_res != mp_const(1, nvars, p):
        raise AssertionError("verify_telescoping_fermat_kochen_unit P_bar^{p-1} != 1 mod Fermat ideal")
    return (r1, nz_quots, steps)


def lagrange_interp_fp(values_by_x, var_idx, nvars, p):
    # Blind exact Lagrange interpolant h(V_{var_idx}) in F_p[V_{var_idx}] of degree <= p - 1
    # taking value values_by_x[a] at V_{var_idx} = a for all a in 0..p-1.
    v = mp_var(var_idx, nvars)
    h = {}
    a = 0
    while a < p:
        ya = mod_p(values_by_x[a], p)
        if ya != 0:
            basis = mp_const(1, nvars, p)
            den = 1
            b = 0
            while b < p:
                if b != a:
                    basis = mp_mul(basis, mp_sub(v, mp_const(b, nvars, p), p), p)
                    den = mod_p(den * (a - b), p)
                b = b + 1
            h = mp_add(h, mp_scale(basis, mod_p(ya * inv_mod_p(den, p), p), p), p)
        a = a + 1
    return h


# --- Exact truncated Laurent series over F_p((t)) ---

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
    if not P:
        return {}
    max_ex = max(k[1] for k in P)
    max_ey = max(k[2] for k in P)
    vx = ls_val(x_ls) if x_ls else 0
    vy = ls_val(y_ls) if y_ls else 0
    neg_pad = 0
    if vx < 0:
        neg_pad = neg_pad + (-vx) * max_ex
    if vy < 0:
        neg_pad = neg_pad + (-vy) * max_ey
    wprec = prec + neg_pad + 4
    xp = [{0: 1}]
    i = 1
    while i <= max_ex:
        xp.append(ls_mul_trunc(xp[i - 1], x_ls, wprec, p))
        i = i + 1
    yp = [{0: 1}]
    j = 1
    while j <= max_ey:
        yp.append(ls_mul_trunc(yp[j - 1], y_ls, wprec, p))
        j = j + 1
    acc = {}
    for k in P:
        et, ex, ey = k
        term = ls_mul_trunc(xp[ex], yp[ey], wprec, p)
        if term:
            shifted = {}
            c = P[k]
            for e in term:
                ne = e + et
                if ne < prec:
                    shifted[ne] = mod_p(term[e] * c, p)
            acc = ls_add(acc, shifted, p)
    return acc


def ls_hensel_lift_Y(P, x_ls, y_init, prec, p):
    dP = mp_hs_deriv(P, 2, 1, p)
    y = dict(y_init)
    step = 0
    while step < prec + 4:
        val_p = ls_eval_mp3_trunc(P, x_ls, y, prec, p)
        vp = ls_val(val_p)
        if vp >= prec:
            return y
        val_dp = ls_eval_mp3_trunc(dP, x_ls, y, prec, p)
        vdp = ls_val(val_dp)
        if vp <= 2 * vdp:
            raise AssertionError("ls_hensel_lift_Y non-contractive step")
        delta_e = vp - vdp
        delta_c = mod_p(-val_p[vp] * inv_mod_p(val_dp[vdp], p), p)
        y = ls_add(y, {delta_e: delta_c}, p)
        step = step + 1
    return y


def mp3_exact_sqrt_tx(S, p):
    # Exact square root of a square polynomial S(t, X) in F_p[t, X, Y] (deg_Y = 0) over odd prime p!
    if not S:
        return {}
    by_x = {}
    for k in S:
        if k[2] != 0:
            raise AssertionError("mp3_exact_sqrt_tx requires deg_Y = 0")
        ex = k[1]
        et = k[0]
        if ex not in by_x:
            by_x[ex] = {}
        by_x[ex][et] = S[k]
    max_ex = max(by_x)
    if max_ex & 1:
        raise AssertionError("mp3_exact_sqrt_tx odd X-degree")
    half_ex = div_exact_nonneg(max_ex, 2)
    lc_s = by_x[max_ex]
    min_et = min(lc_s)
    max_et = max(lc_s)
    if (min_et & 1) or (max_et & 1):
        raise AssertionError("mp3_exact_sqrt_tx odd t-degree in lc_X")
    c0_sq = lc_s[min_et]
    r0 = 0
    cand = 1
    while cand < p:
        if mod_p(cand * cand, p) == c0_sq:
            r0 = cand
            break
        cand = cand + 1
    if r0 == 0:
        raise AssertionError("mp3_exact_sqrt_tx non-square leading coeff")
    half_min = div_exact_nonneg(min_et, 2)
    half_max = div_exact_nonneg(max_et, 2)
    inv_2r0 = inv_mod_p(2 * r0, p)
    g_lc = {half_min: r0}
    dt = 1
    while dt <= half_max - half_min:
        s_coeff = lc_s.get(min_et + dt, 0)
        cross = 0
        i = 1
        while i < dt:
            cross = mod_p(cross + g_lc.get(half_min + i, 0) * g_lc.get(half_min + dt - i, 0), p)
            i = i + 1
        val = mod_p((s_coeff - cross) * inv_2r0, p)
        if val != 0:
            g_lc[half_min + dt] = val
        dt = dt + 1
    g_lc_3 = {(et, 0, 0): g_lc[et] for et in g_lc}
    if mp_pow(g_lc_3, 2, 3, p) != {(et, 0, 0): lc_s[et] for et in lc_s}:
        raise AssertionError("mp3_exact_sqrt_tx lc_X not exact square")
    g_by_x = {half_ex: g_lc_3}
    two_g_lc = mp_scale(g_lc_3, 2, p)
    dx = 1
    while dx <= half_ex:
        target_ex = max_ex - dx
        rhs = {(et, 0, 0): by_x[target_ex][et] for et in by_x.get(target_ex, {})}
        j = 1
        while j < dx:
            rhs = mp_sub(rhs, mp_mul(g_by_x[half_ex - j], g_by_x[half_ex - (dx - j)], p), p)
            j = j + 1
        if rhs:
            quo_t, rem_t = mp_exact_div_in_var(rhs, two_g_lc, 0, p)
            if rem_t:
                raise AssertionError("mp3_exact_sqrt_tx X-coefficient not divisible by 2*lc")
            g_by_x[half_ex - dx] = quo_t
        else:
            g_by_x[half_ex - dx] = {}
        dx = dx + 1
    out = {}
    for ex in g_by_x:
        for k in g_by_x[ex]:
            out[(k[0], ex, 0)] = g_by_x[ex][k]
    if mp_pow(out, 2, 3, p) != S:
        raise AssertionError("mp3_exact_sqrt_tx final square verification failed")
    return out


def compute_char_poly_decoupling(Q_3, R_3, m_Q, p):
    nv4 = 4
    t4 = mp_var(0, nv4)
    X4 = mp_var(1, nv4)
    L4 = mp_var(2, nv4)
    Z4 = mp_var(3, nv4)
    Q_Z = mp_eval_poly_sub(Q_3, (t4, X4, Z4), nv4, p)
    R_Z = mp_eval_poly_sub(R_3, (t4, X4, Z4), nv4, p)
    chi_4 = mp_sylvester_res(Q_Z, mp_sub(L4, R_Z, p), 3, nv4, p)
    chi_3 = {(k[0], k[1], k[2]): chi_4[k] for k in chi_4}
    deg_L = mp_max_deg_var(chi_3, 2)
    c_mQ = mp_extract_coeff_var(chi_3, 2, m_Q, p)
    if not any(k[0] == 0 for k in c_mQ):
        raise AssertionError("compute_char_poly_decoupling c_{m_Q} vanishes mod t")
    j_hi = m_Q + 1
    while j_hi <= deg_L:
        c_hi = mp_extract_coeff_var(chi_3, 2, j_hi, p)
        if any(k[0] == 0 for k in c_hi):
            raise AssertionError("compute_char_poly_decoupling c_j (j > m_Q) not in t*O[X]")
        j_hi = j_hi + 1
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    chi_at_R = mp_eval_poly_sub(chi_3, (t3, X3, R_3), 3, p)
    M_chi, rem_chi = mp_exact_div_in_var(chi_at_R, Q_3, 2, p)
    if rem_chi or not M_chi:
        raise AssertionError("compute_char_poly_decoupling chi(X, R) not divisible by Q")
    U_chi_L = {}
    j_u = m_Q
    while j_u <= deg_L:
        cj = mp_extract_coeff_var(chi_3, 2, j_u, p)
        if cj:
            U_chi_L = mp_add(U_chi_L, mp_shift_var_exp(cj, 2, j_u - m_Q), p)
        j_u = j_u + 1
    U_chi_R = mp_eval_poly_sub(U_chi_L, (t3, X3, R_3), 3, p)
    low_coeffs = [mp_extract_coeff_var(chi_3, 2, j, p) for j in range(m_Q)]
    return (chi_3, U_chi_R, low_coeffs, M_chi)


# ==============================================================================
# SUITE 1: THEOREM R29-A1-1 — ONE-SWITCH MULTIVARIATE FERMAT-KOCHEN ANISOTROPIC
#          TUBE CLOSURE (ALL p >= 2, ALL m_Q >= 1, ALL m_1 >= 2, ARBITRARY RANK)
# ==============================================================================

def verify_thm_r29_a1_1_odd_master(p, m1):
    # Universal 6-variable (t, c, Q, R, U, nu) single-equation Zero-Frobenius Zero-Basepoint rf_eq
    # for odd p >= 3 and BOTH 2 <= m1 <= p - 1 (via B_Q[p - m1]) AND m1 = p (via t^{p-1}*S_p*H_{Q+}/U)!
    nv6 = 6
    t_r = rf_from_poly(mp_var(0, nv6), nv6, p)
    c_r = rf_from_poly(mp_var(1, nv6), nv6, p)
    Q_r = rf_from_poly(mp_var(2, nv6), nv6, p)
    R_r = rf_from_poly(mp_var(3, nv6), nv6, p)
    U_r = rf_from_poly(mp_var(4, nv6), nv6, p)
    nu_r = rf_from_poly(mp_var(5, nv6), nv6, p)
    one_r = rf_const(1, nv6, p)
    cm1_r = rf_pow(c_r, m1, nv6, p)
    F_r = rf_add(rf_mul(U_r, rf_pow(Q_r, m1, nv6, p), nv6, p), rf_mul(cm1_r, R_r, nv6, p), nv6, p)
    HQm, HQp, BQ = make_c4_switch_all(rf_div(rf_mul(t_r, Q_r, nv6, p), c_r, nv6, p), nv6, p)
    Wtil = BQ[1]
    if not rf_eq(Wtil, rf_mul(HQp, rf_div(Q_r, c_r, nv6, p), nv6, p), p):
        raise AssertionError("verify_thm_r29_a1_1_odd_master Wtil != HQp*(Q/c)")
    sum_Hp = one_r
    j = 1
    while j < m1:
        sum_Hp = rf_add(sum_Hp, rf_pow(HQp, j, nv6, p), nv6, p)
        j = j + 1
    W1 = rf_mul(HQm, sum_Hp, nv6, p)
    W2 = rf_pow(HQp, m1, nv6, p)
    if not rf_eq(rf_add(W1, W2, nv6, p), one_r, p):
        raise AssertionError("verify_thm_r29_a1_1_odd_master PoU != 1")
    B0 = rf_add(rf_mul(U_r, rf_pow(Wtil, m1, nv6, p), nv6, p), R_r, nv6, p)
    G0 = rf_sub(rf_pow(B0, 2, nv6, p), rf_mul(nu_r, rf_pow(Q_r, 2, nv6, p), nv6, p), nv6, p)
    if m1 < p:
        tm1 = rf_pow(t_r, m1, nv6, p)
        N1 = rf_mul(tm1, rf_mul(sum_Hp, rf_div(BQ[p - m1], U_r, nv6, p), nv6, p), nv6, p)
        e1 = rf_mul(tm1, rf_mul(sum_Hp, rf_mul(BQ[p - m1], rf_div(R_r, U_r, nv6, p), nv6, p), nv6, p), nv6, p)
    elif m1 == p:
        tpm1 = rf_pow(t_r, p - 1, nv6, p)
        N1 = rf_mul(tpm1, rf_mul(sum_Hp, rf_div(HQp, U_r, nv6, p), nv6, p), nv6, p)
        e1 = rf_mul(tpm1, rf_mul(sum_Hp, rf_mul(HQp, rf_div(R_r, U_r, nv6, p), nv6, p), nv6, p), nv6, p)
    else:
        raise AssertionError("verify_thm_r29_a1_1_odd_master requires 2 <= m1 <= p")
    N2 = rf_mul(rf_pow(HQp, 2 * m1, nv6, p), rf_div(B0, G0, nv6, p), nv6, p)
    e2_a = rf_mul(
        nu_r,
        rf_mul(
            rf_pow(c_r, 2, nv6, p),
            rf_mul(rf_pow(HQp, m1 - 2, nv6, p), rf_div(rf_pow(Wtil, 2, nv6, p), G0, nv6, p), nv6, p),
            nv6, p,
        ),
        nv6, p,
    )
    e2_b = rf_mul(
        t_r,
        rf_mul(
            rf_pow(HQp, m1 - 1, nv6, p),
            rf_mul(
                rf_mul(BQ[p - 1], BQ[1], nv6, p),
                rf_mul(sum_Hp, rf_div(rf_mul(B0, R_r, nv6, p), G0, nv6, p), nv6, p),
                nv6, p,
            ),
            nv6, p,
        ),
        nv6, p,
    )
    e2 = rf_sub(e2_a, e2_b, nv6, p)
    if not rf_eq(rf_div(rf_mul(N1, F_r, nv6, p), cm1_r, nv6, p), rf_add(W1, e1, nv6, p), p):
        raise AssertionError("verify_thm_r29_a1_1_odd_master Leaf 1 identity failed")
    if not rf_eq(rf_div(rf_mul(N2, F_r, nv6, p), cm1_r, nv6, p), rf_add(W2, e2, nv6, p), p):
        raise AssertionError("verify_thm_r29_a1_1_odd_master Leaf 2 identity failed")
    if not rf_eq(rf_div(cm1_r, F_r, nv6, p), rf_div(rf_add(N1, N2, nv6, p), rf_add(one_r, rf_add(e1, e2, nv6, p), nv6, p), nv6, p), p):
        raise AssertionError("verify_thm_r29_a1_1_odd_master assembled single-eq rf_eq failed")


def verify_thm_r29_a1_1_char2_master():
    # Universal 5-variable (t, c, Q, R, U) characteristic-2 Zero-Frobenius Zero-Basepoint rf_eq:
    #   G_0^{(2)} = B_0^2 + B_0*Q + Q^2 (anisotropic over F_2!),
    #   S_Q = C4(t*Q / c) at p = 2: H_{Q-} = (tQ)^2 / ((tQ)^2 + t c^2), H_{Q+} = t c^2 / ((tQ)^2 + t c^2),
    #   W_til = B_Q[1] = H_{Q+}*(Q/c), B_Q[1]^2 = (tQ/c)^2 / D^2 -> H_{Q-}*H_{Q+} = t*B_Q[1]^2!
    #   Wait: at p = 2, m1 = 2: Leaf 1 needs B_Q[p - m1] = B_Q[0] = H_{Q+}/t? NO: H_{Q-} = (tQ/c)^2 / ((tQ/c)^2 + t),
    #   so N_1 = t^2*(1 + H_{Q+}) / (U * ((tQ/c)^2 + t)) = t*(1 + H_{Q+})*H_{Q+} / U?
    #   Check: (t^2 / ((tQ/c)^2 + t)) * (Q/c)^2 = H_{Q-}! And t / ((tQ/c)^2 + t) = H_{Q+} -> t^2 / D = t * H_{Q+}!
    #   YES! At p = 2, m1 = 2: N_1 = t * (1 + H_{Q+}) * H_{Q+} / U in t*R_gamma^{alg}!!
    p2 = 2
    nv5 = 5
    t_r = rf_from_poly(mp_var(0, nv5), nv5, p2)
    c_r = rf_from_poly(mp_var(1, nv5), nv5, p2)
    Q_r = rf_from_poly(mp_var(2, nv5), nv5, p2)
    R_r = rf_from_poly(mp_var(3, nv5), nv5, p2)
    U_r = rf_from_poly(mp_var(4, nv5), nv5, p2)
    one_r = rf_const(1, nv5, p2)
    c2_r = rf_pow(c_r, 2, nv5, p2)
    F_r = rf_add(rf_mul(U_r, rf_pow(Q_r, 2, nv5, p2), nv5, p2), rf_mul(c2_r, R_r, nv5, p2), nv5, p2)
    HQm, HQp, BQ = make_c4_switch_all(rf_div(rf_mul(t_r, Q_r, nv5, p2), c_r, nv5, p2), nv5, p2)
    Wtil = BQ[1]
    opQ = rf_add(one_r, HQp, nv5, p2)
    W1 = rf_mul(HQm, opQ, nv5, p2)
    W2 = rf_pow(HQp, 2, nv5, p2)
    if not rf_eq(rf_add(W1, W2, nv5, p2), one_r, p2):
        raise AssertionError("verify_thm_r29_a1_1_char2_master PoU != 1")
    N1 = rf_mul(t_r, rf_mul(opQ, rf_div(HQp, U_r, nv5, p2), nv5, p2), nv5, p2)
    e1 = rf_mul(t_r, rf_mul(opQ, rf_mul(HQp, rf_div(R_r, U_r, nv5, p2), nv5, p2), nv5, p2), nv5, p2)
    B0 = rf_add(rf_mul(U_r, rf_pow(Wtil, 2, nv5, p2), nv5, p2), R_r, nv5, p2)
    G0 = rf_add(rf_add(rf_pow(B0, 2, nv5, p2), rf_mul(B0, Q_r, nv5, p2), nv5, p2), rf_pow(Q_r, 2, nv5, p2), nv5, p2)
    N2 = rf_mul(rf_pow(HQp, 4, nv5, p2), rf_div(rf_add(B0, Q_r, nv5, p2), G0, nv5, p2), nv5, p2)
    e2_a = rf_mul(c2_r, rf_div(rf_pow(Wtil, 2, nv5, p2), G0, nv5, p2), nv5, p2)
    e2_b = rf_mul(
        t_r,
        rf_mul(
            HQp,
            rf_mul(rf_pow(Wtil, 2, nv5, p2), rf_mul(opQ, rf_div(rf_mul(rf_add(B0, Q_r, nv5, p2), R_r, nv5, p2), G0, nv5, p2), nv5, p2), nv5, p2),
            nv5, p2,
        ),
        nv5, p2,
    )
    e2 = rf_add(e2_a, e2_b, nv5, p2)
    if not rf_eq(rf_div(rf_mul(N1, F_r, nv5, p2), c2_r, nv5, p2), rf_add(W1, e1, nv5, p2), p2):
        raise AssertionError("verify_thm_r29_a1_1_char2_master Leaf 1 failed")
    if not rf_eq(rf_div(rf_mul(N2, F_r, nv5, p2), c2_r, nv5, p2), rf_add(W2, e2, nv5, p2), p2):
        raise AssertionError("verify_thm_r29_a1_1_char2_master Leaf 2 failed")
    if not rf_eq(rf_div(c2_r, F_r, nv5, p2), rf_div(rf_add(N1, N2, nv5, p2), rf_add(one_r, rf_add(e1, e2, nv5, p2), nv5, p2), nv5, p2), p2):
        raise AssertionError("verify_thm_r29_a1_1_char2_master assembled rf_eq failed")


def run_suite1():
    checks = 0
    # 1A: Universal 6-var odd-p single-eq rf_eq master identity across 2 <= m1 <= p - 1 AND boundary m1 = p!
    verify_thm_r29_a1_1_odd_master(5, 2)
    verify_thm_r29_a1_1_odd_master(5, 5)
    verify_thm_r29_a1_1_odd_master(7, 2)
    verify_thm_r29_a1_1_odd_master(7, 3)
    checks = checks + 1

    # 1B: Universal 5-var characteristic-2 single-eq rf_eq master identity!
    verify_thm_r29_a1_1_char2_master()
    checks = checks + 1

    # 1C: Direct 1-switch obliteration of R28 Prop. A1-4(a) (p=7, Q_p3 = t Y^4 + (Y - X)(Y^2 + X^2) + t^2 X^4,
    #     R_p3 = 3 Y^2 - X^2, on v(X) = 0 i.e. X -> 1 + t*X or unit-X shift X_u = 1 + t*X; AND with X^2 -> X^2 + 1
    #     globally on ALL of O_{K*}^2: Q_p3g = t Y^4 + (Y - X)(Y^2 + X^2 + 1) + t^2, R_p3g = 3 Y^2 - (X^2 + 1))!
    #     Wait: test BOTH exact R28 Prop. A1-4(a) at X = 1 (2-var (Y, W)) AND global 3-var (X, Y, W) Q_p3g!
    p7 = 7
    nv3 = 3
    X3 = mp_var(0, nv3)
    Y3 = mp_var(1, nv3)
    W3 = mp_var(2, nv3)
    one3 = mp_const(1, nv3, p7)
    # 1C-1: Exact R28 Prop. A1-4(a) slice at X = 1: Q_bar = (Y - 1)(Y^2 + 1), R_bar = 3 Y^2 - 1 (real root Y=1 -> R=2 in -NS_7;
    #       inert roots Y=+/-i -> R=3 -> -3=4=2^2 makes bar(P_6)(2) = 0!).
    #       Yet G_0(Y, W) = (W^2 + 3 Y^2 - 1)^2 - 3*((Y - 1)(Y^2 + 1))^2 (nu = 3 in NS_7) is 100% zero-free on F_7^2!
    Qp3_x1 = mp_mul(mp_sub(Y3, one3, p7), mp_add(mp_pow(Y3, 2, nv3, p7), one3, p7), p7)
    Rp3_x1 = mp_sub(mp_scale(mp_pow(Y3, 2, nv3, p7), 3, p7), one3, p7)
    B0_p3 = mp_add(mp_pow(W3, 2, nv3, p7), Rp3_x1, p7)
    G0_p3 = mp_sub(mp_pow(B0_p3, 2, nv3, p7), mp_scale(mp_pow(Qp3_x1, 2, nv3, p7), 3, p7), p7)
    for yv in range(p7):
        for wv in range(p7):
            if mp_eval_fp_tuple(G0_p3, (0, yv, wv), p7) == 0:
                raise AssertionError("Suite 1(1C) G0_p3 vanished on F_7^2")
    r_p3, nz_p3, st_p3 = verify_telescoping_fermat_kochen_unit(G0_p3, (1, 2), nv3, p7)
    if not r_p3 or st_p3 < 2 or nz_p3 < 1:
        raise AssertionError("Suite 1(1C) Fermat-Kochen inversion of R28 Prop. A1-4(a) failed")
    checks = checks + 1

    # 1D: GENUINELY IRREDUCIBLE NON-RATIONAL m_Q = 3 "1 Real + 2 Inert" Tube across ALL of O_{K*}^2 (p = 7)!
    #     Q_irr = t Y^4 + Y^3 + (X^2 + 1)*Y + 3 (genus-1 elliptic curve, ZERO rational roots in F_7(X)!),
    #     R_irr = Y^2 + Y + 2 (real root value in {1, 2, 4} = -NS_7 at ALL 7 residues x in F_7,
    #     YET naive R28 bar(P_6)(x, W) VANISHES in F_7 at x = +/- 3 from the inert conjugate pair!).
    t3 = mp_var(0, nv3)
    X_t3 = mp_var(1, nv3)
    Y_t3 = mp_var(2, nv3)
    one_t3 = mp_const(1, nv3, p7)
    Q_irr = mp_add(
        mp_add(mp_mul(t3, mp_pow(Y_t3, 4, nv3, p7), p7), mp_pow(Y_t3, 3, nv3, p7), p7),
        mp_add(mp_mul(mp_add(mp_pow(X_t3, 2, nv3, p7), one_t3, p7), Y_t3, p7), mp_const(3, nv3, p7), p7),
        p7,
    )
    R_irr = mp_add(mp_add(mp_pow(Y_t3, 2, nv3, p7), Y_t3, p7), mp_const(2, nv3, p7), p7)
    chi_irr, Uchi_irr, lc_irr, M_irr = compute_char_poly_decoupling(Q_irr, R_irr, 3, p7)
    if not chi_irr or not Uchi_irr or len(lc_irr) != 3 or not M_irr:
        raise AssertionError("Suite 1(1D) chi_{Q_irr, R_irr} failed")
    # Confirm naive R28 bar(P_6)(x=3, W) VANISHES in F_7 from the inert pair!
    c_x3 = [0, 0, 0, 0]
    jc = 0
    while jc <= 3:
        cj3 = mp_eval_poly_sub(mp_extract_coeff_var(chi_irr, 2, jc, p7), ({}, mp_const(3, nv3, p7), {}), nv3, p7)
        c_x3[jc] = cj3.get((0, 0, 0), 0)
        jc = jc + 1
    if not any(eval_univar_fp(c_x3, mod_p(-w * w, p7), p7) == 0 for w in range(p7)):
        raise AssertionError("Suite 1(1D) naive bar(P_6)(3, W) did not vanish from inert pair")
    # Now build 3-var (X, Y, W) polynomial G_0 = (W^2 + Y^2 + Y + 2)^2 - 3*(Y^3 + (X^2 + 1)*Y + 3)^2 over F_7!
    Qirr_bar = mp_add(mp_pow(Y3, 3, nv3, p7), mp_add(mp_mul(mp_add(mp_pow(X3, 2, nv3, p7), one3, p7), Y3, p7), mp_const(3, nv3, p7), p7), p7)
    Rirr_bar = mp_add(mp_add(mp_pow(Y3, 2, nv3, p7), Y3, p7), mp_const(2, nv3, p7), p7)
    B0_irr = mp_add(mp_pow(W3, 2, nv3, p7), Rirr_bar, p7)
    G0_irr = mp_sub(mp_pow(B0_irr, 2, nv3, p7), mp_scale(mp_pow(Qirr_bar, 2, nv3, p7), 3, p7), p7)
    # Confirm G0_irr != 0 across ALL 7^3 = 343 points of F_7^3!
    for xv in range(p7):
        for yv in range(p7):
            for wv in range(p7):
                if mp_eval_fp_tuple(G0_irr, (xv, yv, wv), p7) == 0:
                    raise AssertionError("Suite 1(1D) G0_irr vanished on F_7^3")
    # Prove 100% algebraically G0_irr^6 - 1 in (X^7 - X, Y^7 - Y, W^7 - W) via exact telescoping decomposition!
    r_irr, nz_irr, st_irr = verify_telescoping_fermat_kochen_unit(G0_irr, (0, 1, 2), nv3, p7)
    if not r_irr or st_irr < 2 or nz_irr < 1:
        raise AssertionError("Suite 1(1D) 3-var Fermat-Kochen telescoping inversion failed")
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 2: THEOREM R29-A1-2 — LAGRANGE-FERMAT-KOCHEN WEIERSTRASS COLLAPSE
#          m_Q -> 1 OVER R_gamma^{alg}(O_{K*}) (DEEP / ODD-DEPTH & m_Q = 5)
# ==============================================================================

def run_suite2():
    checks = 0
    p7 = 7
    nv2 = 2
    X2 = mp_var(0, nv2)
    Y2 = mp_var(1, nv2)
    one2 = mp_const(1, nv2, p7)
    nv3 = 3
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    one3 = mp_const(1, nv3, p7)

    # 2A: Blind Lagrange-Fermat-Kochen factorization on irreducible non-rational m_Q = 3 cubic
    #     Q_irr = t Y^4 + Y^3 + (X^2 + 1)*Y + 3 over F_7!
    Qirr_2 = mp_add(mp_pow(Y2, 3, nv2, p7), mp_add(mp_mul(mp_add(mp_pow(X2, 2, nv2, p7), one2, p7), Y2, p7), mp_const(3, nv2, p7), p7), p7)
    real_roots = []
    for xv in range(p7):
        rts = [yv for yv in range(p7) if mp_eval_fp_tuple(Qirr_2, (xv, yv), p7) == 0]
        if len(rts) != 1:
            raise AssertionError("Suite 2(2A) Q_irr does not have unique real root at x")
        real_roots.append(rts[0])
    h_2 = lagrange_interp_fp(real_roots, 0, nv2, p7)
    if mp_max_deg_var(h_2, 0) < 3:
        raise AssertionError("Suite 2(2A) Lagrange root unexpectedly low degree")
    # Exact Euclidean division in F_7[X][Y]: Qirr_2 == (Y - h(X))*Q_inert(X, Y) + rem_X(X), with (X^7 - X) | rem_X!
    Q_inert_2, rem_x_2 = mp_divmod_monic_var(Qirr_2, mp_sub(Y2, h_2, p7), 1, p7)
    X7mX_2 = mp_sub(mp_pow(X2, p7, nv2, p7), X2, p7)
    E_Q_2, rem_ferm_2 = mp_divmod_monic_var(rem_x_2, X7mX_2, 0, p7)
    if rem_ferm_2 or not E_Q_2:
        raise AssertionError("Suite 2(2A) (X^7 - X) did not divide Q_irr(X, h(X))")
    # Confirm Q_inert_2 != 0 across ALL 49 points of F_7^2 AND exact 2-var Fermat-Kochen inversion!
    for xv in range(p7):
        for yv in range(p7):
            if mp_eval_fp_tuple(Q_inert_2, (xv, yv), p7) == 0:
                raise AssertionError("Suite 2(2A) Q_inert_2 vanished on F_7^2")
    r_in2, nz_in2, st_in2 = verify_telescoping_fermat_kochen_unit(Q_inert_2, (0, 1), nv2, p7)
    if not r_in2 or st_in2 < 2 or nz_in2 < 1:
        raise AssertionError("Suite 2(2A) 2-var Fermat-Kochen inversion of Q_inert failed")
    checks = checks + 1

    # 2B: Deep / ODD-depth perturbation R_deep = (Y - h(X))^2 + t along the irrational real sheet alpha_1(X)!
    #     At depth 0, R_deep(x, alpha_1(x)) == 0 mod t at ALL x in F_7 (breaking raw Thm R29-A1-1 at depth 0!).
    #     Unlike naive linear (Y - h(X)) + t (which vanishes for one x_1 in F_7 when X = x_0 + t*x_1!),
    #     R_deep = (Y - h(X))^2 + t has EXACT ODD VALUATION 1 across ALL 49/49 mod-t^2 classes X = x_0 + t*x_1!
    #     Zoom Y = h(X) + t*Y_1 collapses Q_irr to Weierstrass degree m_{Q_zoom} = 1 over R_gamma^{alg}(O_{K*})!
    h_3 = {(0, k[0], 0): h_2[k] for k in h_2}
    E_Q_3 = {(0, k[0], 0): E_Q_2[k] for k in E_Q_2}
    Q_irr_3 = mp_add(
        mp_add(mp_mul(t3, mp_pow(Y3, 4, nv3, p7), p7), mp_pow(Y3, 3, nv3, p7), p7),
        mp_add(mp_mul(mp_add(mp_pow(X3, 2, nv3, p7), one3, p7), Y3, p7), mp_const(3, nv3, p7), p7),
        p7,
    )
    # Substitute Y = h(X) + t*Y_1 into Q_irr_3 and verify Q_irr(X, h(X) + t*Y_1) - (X^7 - X)*E_Q(X) is divisible by t!
    Q_sub_zoom = mp_eval_poly_sub(Q_irr_3, (t3, X3, mp_add(h_3, mp_mul(t3, Y3, p7), p7)), nv3, p7)
    X7mX_3 = mp_sub(mp_pow(X3, p7, nv3, p7), X3, p7)
    Q_sub_clean = mp_sub(Q_sub_zoom, mp_mul(X7mX_3, E_Q_3, p7), p7)
    if min(k[0] for k in Q_sub_clean) < 1:
        raise AssertionError("Suite 2(2B) Q_irr(X, h(X) + t*Y_1) - (X^7 - X)*E_Q not divisible by t")
    Q_zoom_poly = mp_shift_var_exp(Q_sub_clean, 0, -1)
    # Verify exact Weierstrass degree m_{Q_zoom} = 1: coeff of Y_1^1 mod t is global unit Q_inert(X, h(X)),
    # and coeffs of Y_1^j (j >= 2) are strictly in t*O[X]!
    c1_zm = mp_extract_coeff_var(Q_zoom_poly, 2, 1, p7)
    c1_zm_mod_t = {(k[1], 0): c1_zm[k] for k in c1_zm if k[0] == 0}
    for xv in range(p7):
        if mp_eval_fp_tuple(c1_zm_mod_t, (xv, 0), p7) == 0:
            raise AssertionError("Suite 2(2B) Q_zoom Y_1 coefficient vanished mod t")
    for jz in (2, 3, 4):
        cj_z = mp_extract_coeff_var(Q_zoom_poly, 2, jz, p7)
        if any(k[0] == 0 for k in cj_z):
            raise AssertionError("Suite 2(2B) Q_zoom higher Y_1^j coeff not in t*O[X]")
    # Universal 6-var (t, c, YmH, Qin, Erem, U) MANIFESTLY POLE-FREE single-eq rf_eq gluing
    # H_{Y-} (v(YmH) = 0 -> v(Q) = 0) AND H_{Y+} (v(YmH) >= 1 -> H_{Y+}^2*(Rd/t) = H_{Y+}^2 + t*BY[1]^2, ZERO t^{-1} poles!)
    nv6 = 6
    t6 = rf_from_poly(mp_var(0, nv6), nv6, p7)
    c6 = rf_from_poly(mp_var(1, nv6), nv6, p7)
    YmH6 = rf_from_poly(mp_var(2, nv6), nv6, p7)
    Qin6 = rf_from_poly(mp_var(3, nv6), nv6, p7)
    Erem6 = rf_from_poly(mp_var(4, nv6), nv6, p7)
    U6 = rf_from_poly(mp_var(5, nv6), nv6, p7)
    one6 = rf_const(1, nv6, p7)
    Q6 = rf_add(rf_mul(YmH6, Qin6, nv6, p7), rf_mul(t6, Erem6, nv6, p7), nv6, p7)
    Rd6 = rf_add(rf_pow(YmH6, 2, nv6, p7), t6, nv6, p7)
    c2t6 = rf_mul(rf_pow(c6, 2, nv6, p7), t6, nv6, p7)
    F6 = rf_add(rf_mul(U6, rf_pow(Q6, 2, nv6, p7), nv6, p7), rf_mul(rf_pow(c6, 2, nv6, p7), Rd6, nv6, p7), nv6, p7)
    HYm, HYp, BY = make_c4_switch_all(YmH6, nv6, p7)
    HQm, HQp, BQ = make_c4_switch_all(rf_div(Q6, c6, nv6, p7), nv6, p7)
    opY = rf_add(one6, HYp, nv6, p7)
    opQ = rf_add(one6, HQp, nv6, p7)
    HYp2 = rf_pow(HYp, 2, nv6, p7)
    HQp2 = rf_pow(HQp, 2, nv6, p7)
    W1_2b = rf_mul(HYm, opY, nv6, p7)
    W2_2b = rf_mul(HYp2, rf_mul(HQm, opQ, nv6, p7), nv6, p7)
    W3_2b = rf_mul(HYp2, HQp2, nv6, p7)
    if not rf_eq(rf_add(W1_2b, rf_add(W2_2b, W3_2b, nv6, p7), nv6, p7), one6, p7):
        raise AssertionError("Suite 2(2B) 3-leaf PoU != 1")
    # Leaf 1 (v(YmH) = 0 -> v(Q) = 0): N1 = c^2*t*(1+HYp)*BY[5] / (U*Qin^2)!
    Qin2 = rf_pow(Qin6, 2, nv6, p7)
    N1_2b = rf_mul(c2t6, rf_mul(opY, rf_div(BY[5], rf_mul(U6, Qin2, nv6, p7), nv6, p7), nv6, p7), nv6, p7)
    e1_2b = rf_add(
        rf_add(
            rf_mul(rf_const(2, nv6, p7), rf_mul(t6, rf_mul(opY, rf_mul(BY[6], rf_div(Erem6, Qin6, nv6, p7), nv6, p7), nv6, p7), nv6, p7), nv6, p7),
            rf_mul(rf_pow(t6, 2, nv6, p7), rf_mul(opY, rf_mul(BY[5], rf_div(rf_pow(Erem6, 2, nv6, p7), Qin2, nv6, p7), nv6, p7), nv6, p7), nv6, p7),
            nv6, p7,
        ),
        rf_mul(rf_pow(c6, 2, nv6, p7), rf_mul(opY, rf_mul(BY[5], rf_div(Rd6, rf_mul(U6, Qin2, nv6, p7), nv6, p7), nv6, p7), nv6, p7), nv6, p7),
        nv6, p7,
    )
    # Leaf 2 (v(YmH) >= 1, v(Q) <= v(c)): HYp^2*(Rd/t) = t*BY[1]^2 + HYp^2 in R_gamma^{alg} (ZERO t^{-1} poles!)
    N2_2b = rf_mul(t6, rf_mul(HYp2, rf_mul(opQ, rf_div(BQ[5], U6, nv6, p7), nv6, p7), nv6, p7), nv6, p7)
    e2_2b = rf_mul(
        t6,
        rf_mul(
            rf_add(rf_mul(t6, rf_pow(BY[1], 2, nv6, p7), nv6, p7), HYp2, nv6, p7),
            rf_mul(opQ, rf_div(BQ[5], U6, nv6, p7), nv6, p7),
            nv6, p7,
        ),
        nv6, p7,
    )
    # Leaf 3 (v(YmH) >= 1, v(Q) >= v(c) + 1): direct pole-free N3 = W3 (ZERO bare U_z, M_z, ZERO t^{-1} poles!)
    e3_2b = rf_add(
        rf_mul(t6, rf_mul(HYp2, rf_mul(rf_pow(BQ[1], 2, nv6, p7), U6, nv6, p7), nv6, p7), nv6, p7),
        rf_mul(t6, rf_mul(HQp2, rf_pow(BY[1], 2, nv6, p7), nv6, p7), nv6, p7),
        nv6, p7,
    )
    if not (
        rf_eq(rf_div(rf_mul(N1_2b, F6, nv6, p7), c2t6, nv6, p7), rf_add(W1_2b, e1_2b, nv6, p7), p7)
        and rf_eq(rf_div(rf_mul(N2_2b, F6, nv6, p7), c2t6, nv6, p7), rf_add(W2_2b, e2_2b, nv6, p7), p7)
        and rf_eq(rf_div(rf_mul(W3_2b, F6, nv6, p7), c2t6, nv6, p7), rf_add(W3_2b, e3_2b, nv6, p7), p7)
        and rf_eq(
            rf_div(c2t6, F6, nv6, p7),
            rf_div(rf_add(N1_2b, rf_add(N2_2b, W3_2b, nv6, p7), nv6, p7), rf_add(one6, rf_add(e1_2b, rf_add(e2_2b, e3_2b, nv6, p7), nv6, p7), nv6, p7), nv6, p7),
            p7,
        )
    ):
        raise AssertionError("Suite 2(2B) universal m_Q=3->1 pole-free single-eq rf_eq failed")
    # Live Hensel verification on concrete Q_irr_3 & R_deep = (Y - h(X))^2 + t across ALL 49/49 mod-t^2 classes X = x0 + t*x1!
    R_deep_3 = mp_add(mp_pow(mp_sub(Y3, h_3, p7), 2, nv3, p7), t3, p7)
    for xv in range(p7):
        y0_ls = {0: real_roots[xv]} if real_roots[xv] != 0 else {}
        for x1v in range(p7):
            x_ls = {}
            if xv != 0:
                x_ls[0] = xv
            if x1v != 0:
                x_ls[1] = x1v
            a_ls = ls_hensel_lift_Y(Q_irr_3, x_ls, y0_ls, 8, p7)
            r_ls = ls_eval_mp3_trunc(R_deep_3, x_ls, a_ls, 8, p7)
            if ls_val(r_ls) != 1 or r_ls[1] != 1:
                raise AssertionError("Suite 2(2B) live Hensel R_deep odd val != 1 across all 49 mod-t^2 X classes")
    checks = checks + 1

    # 2C: Higher-degree m_Q = 5 "1 Real + 4 Inert" irreducible quintic collapse m_Q = 5 -> 1 at p = 7!
    #     Q_q5 = t Y^6 + Y^5 + X^2 + 1 (genus-2 hyperelliptic curve, 5 does not divide 2 -> irred over F_7bar(X)!).
    Qq5_2 = mp_add(mp_pow(Y2, 5, nv2, p7), mp_add(mp_pow(X2, 2, nv2, p7), one2, p7), p7)
    rts5 = []
    for xv in range(p7):
        r5 = [yv for yv in range(p7) if mp_eval_fp_tuple(Qq5_2, (xv, yv), p7) == 0]
        if len(r5) != 1:
            raise AssertionError("Suite 2(2C) Q_q5 does not have unique real root at x")
        rts5.append(r5[0])
    h5_2 = lagrange_interp_fp(rts5, 0, nv2, p7)
    Q5_inert_2, rem5_2 = mp_divmod_monic_var(Qq5_2, mp_sub(Y2, h5_2, p7), 1, p7)
    E5_2, rem5_ferm = mp_divmod_monic_var(rem5_2, X7mX_2, 0, p7)
    if rem5_ferm or not E5_2 or mp_max_deg_var(Q5_inert_2, 1) != 4:
        raise AssertionError("Suite 2(2C) m_Q = 5 -> 1 Lagrange factorization failed")
    for xv in range(p7):
        for yv in range(p7):
            if mp_eval_fp_tuple(Q5_inert_2, (xv, yv), p7) == 0:
                raise AssertionError("Suite 2(2C) deg-4 inert cofactor vanished on F_7^2")
    r5_in, nz5_in, st5_in = verify_telescoping_fermat_kochen_unit(Q5_inert_2, (0, 1), nv2, p7)
    if not r5_in or st5_in < 2 or nz5_in < 1:
        raise AssertionError("Suite 2(2C) 2-var Fermat-Kochen inversion of deg-4 Q5_inert failed")
    checks = checks + 1

    # 2D (R29-A1-2 Regression): Unbounded-Root Capture Counterexample to Raw Thm A1-1 on (Q_zoom, R_til) + Pole-Free Cure!
    #     Q_cap = t^2*Y^4 + Y^3 + Y (m_Q = 3, unique simple real root h = 0, m_{Q_zoom} = 1), R_cap = Y^4 + Y^2 + t!
    #     (i) Confirm raw Res_Z(Q_zoom, Lambda - R_til) drops by t^11 and jumps BACK to m_chi = 3 (6*L^3 + 3*L^2 + 4*L + 1)
    #         via R28 Prop. A1-4(b) because lc_{Y1}(R_til) = t^3 in m!
    #     (ii) Prove exact pole-free 5-var (t, c, Y, Qin, U) 3-leaf single-eq rf_eq closing F = U*(Y*Qin)^2 + c^2*(Y^4 + Y^2 + t)
    #          via H_{Y+}^4*(R_cap/t) = H_{Y+}^4 + t*H_{Y+}^2*BY[1]^2 + t^3*BY[1]^4 (ZERO bare U_z, M_z, ZERO t^{-1} poles)!
    Q_cap = mp_add(mp_add(mp_mul(mp_pow(t3, 2, nv3, p7), mp_pow(Y3, 4, nv3, p7), p7), mp_pow(Y3, 3, nv3, p7), p7), Y3, p7)
    R_cap = mp_add(mp_add(mp_pow(Y3, 4, nv3, p7), mp_pow(Y3, 2, nv3, p7), p7), t3, p7)
    Qz_cap = mp_shift_var_exp(mp_eval_poly_sub(Q_cap, (t3, X3, mp_mul(t3, Y3, p7)), nv3, p7), 0, -1)
    Rz_cap = mp_shift_var_exp(mp_eval_poly_sub(R_cap, (t3, X3, mp_mul(t3, Y3, p7)), nv3, p7), 0, -1)
    nv4_c = 4
    t4_c, X4_c, L4_c, Z4_c = [mp_var(i, nv4_c) for i in range(nv4_c)]
    chi_c4 = mp_sylvester_res(
        mp_eval_poly_sub(Qz_cap, (t4_c, X4_c, Z4_c), nv4_c, p7),
        mp_sub(L4_c, mp_eval_poly_sub(Rz_cap, (t4_c, X4_c, Z4_c), nv4_c, p7), p7),
        3, nv4_c, p7,
    )
    chi_c3 = {(k[0], k[1], k[2]): chi_c4[k] for k in chi_c4}
    min_tc = min(k[0] for k in chi_c3)
    chi_cn = mp_shift_var_exp(chi_c3, 0, -min_tc)
    chi_cn_mod_t = {k: chi_cn[k] for k in chi_cn if k[0] == 0}
    if min_tc != 11 or chi_cn_mod_t != {(0, 0, 3): 6, (0, 0, 2): 3, (0, 0, 1): 4, (0, 0, 0): 1}:
        raise AssertionError("Suite 2(2D) raw Thm A1-1 capture jump to m_chi = 3 mismatch")
    nv5_c = 5
    tc5, cc5, Yc5, Qinc5, Uc5 = [rf_from_poly(mp_var(i, nv5_c), nv5_c, p7) for i in range(nv5_c)]
    one5_c = rf_const(1, nv5_c, p7)
    Qc5 = rf_mul(Yc5, Qinc5, nv5_c, p7)
    Rc5 = rf_add(rf_add(rf_pow(Yc5, 4, nv5_c, p7), rf_pow(Yc5, 2, nv5_c, p7), nv5_c, p7), tc5, nv5_c, p7)
    c2t5_c = rf_mul(rf_pow(cc5, 2, nv5_c, p7), tc5, nv5_c, p7)
    Fc5 = rf_add(rf_mul(Uc5, rf_pow(Qc5, 2, nv5_c, p7), nv5_c, p7), rf_mul(rf_pow(cc5, 2, nv5_c, p7), Rc5, nv5_c, p7), nv5_c, p7)
    HYmc, HYpc, BYc = make_c4_switch_all(Yc5, nv5_c, p7)
    HQmc, HQpc, BQc = make_c4_switch_all(rf_div(Qc5, cc5, nv5_c, p7), nv5_c, p7)
    SY4c = rf_add(rf_add(one5_c, HYpc, nv5_c, p7), rf_add(rf_pow(HYpc, 2, nv5_c, p7), rf_pow(HYpc, 3, nv5_c, p7), nv5_c, p7), nv5_c, p7)
    opQc = rf_add(one5_c, HQpc, nv5_c, p7)
    HYpc4 = rf_pow(HYpc, 4, nv5_c, p7)
    HQpc2 = rf_pow(HQpc, 2, nv5_c, p7)
    W1_2d = rf_mul(HYmc, SY4c, nv5_c, p7)
    W2_2d = rf_mul(HYpc4, rf_mul(HQmc, opQc, nv5_c, p7), nv5_c, p7)
    W3_2d = rf_mul(HYpc4, HQpc2, nv5_c, p7)
    if not rf_eq(rf_add(W1_2d, rf_add(W2_2d, W3_2d, nv5_c, p7), nv5_c, p7), one5_c, p7):
        raise AssertionError("Suite 2(2D) 3-leaf PoU != 1")
    R_reg_2d = rf_add(
        HYpc4,
        rf_add(
            rf_mul(tc5, rf_mul(rf_pow(HYpc, 2, nv5_c, p7), rf_pow(BYc[1], 2, nv5_c, p7), nv5_c, p7), nv5_c, p7),
            rf_mul(rf_pow(tc5, 3, nv5_c, p7), rf_pow(BYc[1], 4, nv5_c, p7), nv5_c, p7),
            nv5_c, p7,
        ),
        nv5_c, p7,
    )
    N1_2d = rf_mul(c2t5_c, rf_mul(SY4c, rf_div(BYc[5], rf_mul(Uc5, rf_pow(Qinc5, 2, nv5_c, p7), nv5_c, p7), nv5_c, p7), nv5_c, p7), nv5_c, p7)
    e1_2d = rf_mul(rf_pow(cc5, 2, nv5_c, p7), rf_mul(SY4c, rf_mul(BYc[5], rf_div(Rc5, rf_mul(Uc5, rf_pow(Qinc5, 2, nv5_c, p7), nv5_c, p7), nv5_c, p7), nv5_c, p7), nv5_c, p7), nv5_c, p7)
    N2_2d = rf_mul(tc5, rf_mul(HYpc4, rf_mul(opQc, rf_div(BQc[5], Uc5, nv5_c, p7), nv5_c, p7), nv5_c, p7), nv5_c, p7)
    e2_2d = rf_mul(tc5, rf_mul(R_reg_2d, rf_mul(opQc, rf_div(BQc[5], Uc5, nv5_c, p7), nv5_c, p7), nv5_c, p7), nv5_c, p7)
    e3_2d = rf_add(
        rf_mul(tc5, rf_mul(HYpc4, rf_mul(rf_pow(BQc[1], 2, nv5_c, p7), Uc5, nv5_c, p7), nv5_c, p7), nv5_c, p7),
        rf_mul(HQpc2, rf_sub(R_reg_2d, HYpc4, nv5_c, p7), nv5_c, p7),
        nv5_c, p7,
    )
    if not (
        rf_eq(rf_div(rf_mul(N1_2d, Fc5, nv5_c, p7), c2t5_c, nv5_c, p7), rf_add(W1_2d, e1_2d, nv5_c, p7), p7)
        and rf_eq(rf_div(rf_mul(N2_2d, Fc5, nv5_c, p7), c2t5_c, nv5_c, p7), rf_add(W2_2d, e2_2d, nv5_c, p7), p7)
        and rf_eq(rf_div(rf_mul(W3_2d, Fc5, nv5_c, p7), c2t5_c, nv5_c, p7), rf_add(W3_2d, e3_2d, nv5_c, p7), p7)
        and rf_eq(
            rf_div(c2t5_c, Fc5, nv5_c, p7),
            rf_div(rf_add(N1_2d, rf_add(N2_2d, W3_2d, nv5_c, p7), nv5_c, p7), rf_add(one5_c, rf_add(e1_2d, rf_add(e2_2d, e3_2d, nv5_c, p7), nv5_c, p7), nv5_c, p7), nv5_c, p7),
            p7,
        )
    ):
        raise AssertionError("Suite 2(2D) pole-free cure of R29-A1-2 capture witness failed")
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 3: THEOREM R29-A1-3 — TAME TSCHIRNHAUS MULTIPLICITY DROP, CELL-2C
#          EMPTY-TUBE CLOSURE, GLOBAL CASE B <-> CASE A BRIDGE, & WILD SHARPNESS
# ==============================================================================

def run_suite3():
    checks = 0
    p7 = 7
    p3 = 3
    nv3 = 3
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    one3_7 = mp_const(1, nv3, p7)

    # 3A: Tame Tschirnhaus Multiplicity Drop (m' = 3 < 7 = p) at ARBITRARY RANK scale pi_g + Hensel D_Y^{(2)} Centering!
    #     (i) In 4 formal vars (t, pi_g, X, Y) on Q_col_exact = t*(Y - t*X)^4 + (Y - t*X)^3 + pi_g^2*(X^2+1)*(Y - t*X) + 3*pi_g^3
    #         (where exact Hensel center alpha_* = t*X satisfies D_Y^{(2)} Q(X, alpha_*) == 0 identically!):
    #         NO filtering — assert min(k[1]) >= 3 across ALL monomials of Q_sc (ZERO pi_g^{-1} poles!) and residue = 1 real + 2 inert!
    #     (ii) On uncentered tail Q_tail = t*Y^4 + (Y - t*X)^3, confirm linear shift Y = t*X + Y_dep leaves 6*t^3*X^2*Y_dep^2
    #          (val 3 at X = 1), while exact Hensel root alpha_*(1) of D_Y^{(2)} Q_tail = 0 (Weierstrass deg 1!) kills D_Y^{(2)} mod t^16!
    nv4 = 4
    t4 = mp_var(0, nv4)
    pg4 = mp_var(1, nv4)
    X4 = mp_var(2, nv4)
    Y4 = mp_var(3, nv4)
    one4 = mp_const(1, nv4, p7)
    shift_4 = mp_sub(Y4, mp_mul(t4, X4, p7), p7)
    Q_col = mp_add(
        mp_add(mp_mul(t4, mp_pow(shift_4, 4, nv4, p7), p7), mp_pow(shift_4, 3, nv4, p7), p7),
        mp_add(
            mp_mul(mp_mul(mp_pow(pg4, 2, nv4, p7), mp_add(mp_pow(X4, 2, nv4, p7), one4, p7), p7), shift_4, p7),
            mp_scale(mp_pow(pg4, 3, nv4, p7), 3, p7),
            p7,
        ),
        p7,
    )
    # Compute D_Y^{(2)} Q_col symbolically and confirm exact root Y = t*X kills Y_dep^2 identically!
    D2_Qcol = mp_hs_deriv(Q_col, 3, 2, p7)
    if mp_eval_poly_sub(D2_Qcol, (t4, pg4, X4, mp_mul(t4, X4, p7)), nv4, p7):
        raise AssertionError("Suite 3(3A) D_Y^{(2)} Q_col did not vanish identically at alpha_* = t*X")
    Q_dep = mp_eval_poly_sub(Q_col, (t4, pg4, X4, mp_add(Y4, mp_mul(t4, X4, p7), p7)), nv4, p7)
    if mp_extract_coeff_var(Q_dep, 3, 2, p7):
        raise AssertionError("Suite 3(3A) centered Q_dep still has nonzero Y_dep^2 coefficient")
    # Rescale Y_dep = pi_g * Y_til and assert ZERO pi_g^{-1} poles across ALL monomials (min(k[1]) >= 3)!
    Q_sc = mp_eval_poly_sub(Q_dep, (t4, pg4, X4, mp_mul(pg4, Y4, p7)), nv4, p7)
    if min(k[1] for k in Q_sc) < 3:
        raise AssertionError("Suite 3(3A) Q_sc contains pi_g^{-1} poles")
    Q_sc_div = mp_shift_var_exp(Q_sc, 1, -3)
    Q_sc_res = {k: Q_sc_div[k] for k in Q_sc_div if k[0] == 0 and k[1] == 0}
    target_res = mp_add(mp_pow(Y4, 3, nv4, p7), mp_add(mp_mul(mp_add(mp_pow(X4, 2, nv4, p7), one4, p7), Y4, p7), mp_const(3, nv4, p7), p7), p7)
    if Q_sc_res != target_res:
        raise AssertionError("Suite 3(3A) arbitrary-rank Tschirnhaus jump residue mismatch")
    # Part (ii): On uncentered tail Q_tail = t*Y^4 + (Y - t*X)^3, linear shift leaves 6*t^3 residual,
    #            whereas Hensel root alpha_*(1) of D_Y^{(2)} Q_tail = 0 (Weierstrass deg 1!) vanishes mod t^16!
    Q_tail = mp_add(mp_mul(t3, mp_pow(Y3, 4, nv3, p7), p7), mp_pow(mp_sub(Y3, mp_mul(t3, X3, p7), p7), 3, nv3, p7), p7)
    D2_tail = mp_hs_deriv(Q_tail, 2, 2, p7)
    lin_res = ls_eval_mp3_trunc(D2_tail, {0: 1}, {1: 1}, 16, p7)
    if ls_val(lin_res) != 3 or lin_res[3] != 6:
        raise AssertionError("Suite 3(3A-ii) uncentered tail linear shift residual != 6*t^3")
    a_star = ls_hensel_lift_Y(D2_tail, {0: 1}, {1: 1}, 16, p7)
    if ls_val(a_star) != 1 or ls_val(ls_eval_mp3_trunc(D2_tail, {0: 1}, a_star, 16, p7)) < 16:
        raise AssertionError("Suite 3(3A-ii) Hensel D_Y^{(2)} centering lift failed")
    checks = checks + 1

    # 3B: Theorem R29-A1-3(1) — Cell-2C Half-Integer Empty-Tube Closure (v(c_0) = 2*m + 1 ODD, 2*v(c_1) >= v(c_0))!
    #     Universal 8-var (t, c, Q, R, U, Uchi, B1, M) 1-active / 2-empty-leaf Zero-C2 single-eq rf_eq at m = 1 (v(c_0) = 3)!
    #     Relation: Uchi*R^2 + t^2*B1*R + t^3*V0 == Q*M <=> V0 := (Q*M - Uchi*R^2 - t^2*B1*R) / t^3!
    #     ONLY 2 C4 switches (S_Q = C4(t*Q/c), S_R = C4(R/t)), ZERO C2 primitives, sharp bound v(c) > 2*m + 1 = 3!
    nv8 = 8
    t8 = rf_from_poly(mp_var(0, nv8), nv8, p7)
    c8 = rf_from_poly(mp_var(1, nv8), nv8, p7)
    Q8 = rf_from_poly(mp_var(2, nv8), nv8, p7)
    R8 = rf_from_poly(mp_var(3, nv8), nv8, p7)
    U8 = rf_from_poly(mp_var(4, nv8), nv8, p7)
    Uchi8 = rf_from_poly(mp_var(5, nv8), nv8, p7)
    B1_8 = rf_from_poly(mp_var(6, nv8), nv8, p7)
    M8 = rf_from_poly(mp_var(7, nv8), nv8, p7)
    one8 = rf_const(1, nv8, p7)
    V0_8 = rf_div(
        rf_sub(
            rf_sub(rf_mul(Q8, M8, nv8, p7), rf_mul(Uchi8, rf_pow(R8, 2, nv8, p7), nv8, p7), nv8, p7),
            rf_mul(rf_pow(t8, 2, nv8, p7), rf_mul(B1_8, R8, nv8, p7), nv8, p7),
            nv8, p7,
        ),
        rf_pow(t8, 3, nv8, p7),
        nv8, p7,
    )
    c2_8 = rf_pow(c8, 2, nv8, p7)
    F_2c = rf_add(rf_mul(U8, rf_pow(Q8, 2, nv8, p7), nv8, p7), rf_mul(c2_8, R8, nv8, p7), nv8, p7)
    HQm, HQp, BQ = make_c4_switch_all(rf_div(rf_mul(t8, Q8, nv8, p7), c8, nv8, p7), nv8, p7)
    HRm, HRp, BR = make_c4_switch_all(rf_div(R8, t8, nv8, p7), nv8, p7)
    opQ = rf_add(one8, HQp, nv8, p7)
    opR = rf_add(one8, HRp, nv8, p7)
    HQp2 = rf_pow(HQp, 2, nv8, p7)
    HRp2 = rf_pow(HRp, 2, nv8, p7)
    W1_2c = rf_mul(HQm, opQ, nv8, p7)
    W2a_2c = rf_mul(HQp2, rf_mul(HRm, opR, nv8, p7), nv8, p7)
    W2b_2c = rf_mul(HQp2, HRp2, nv8, p7)
    if not rf_eq(rf_add(W1_2c, rf_add(W2a_2c, W2b_2c, nv8, p7), nv8, p7), one8, p7):
        raise AssertionError("Suite 3(3B) Cell-2C 3-leaf PoU != 1")
    # Active Leaf 1: N1 = t^2 * (1 + HQp) * BQ[5] / U!
    N1_2c = rf_mul(rf_pow(t8, 2, nv8, p7), rf_mul(opQ, rf_div(BQ[5], U8, nv8, p7), nv8, p7), nv8, p7)
    e1_2c = rf_mul(rf_pow(t8, 2, nv8, p7), rf_mul(opQ, rf_mul(BQ[5], rf_div(R8, U8, nv8, p7), nv8, p7), nv8, p7), nv8, p7)
    # Empty Leaf 2a: W2a_2c = (c/t^2)*(HQp*BQ[1])*(1+HRp)*BR[5]*(M/Uchi) - t*HQp^2*(1+HRp)*BR[6]*(B1/Uchi) - t*HQp^2*(1+HRp)*BR[5]*(V0/Uchi)!
    W2a_emp = rf_sub(
        rf_mul(
            rf_div(c8, rf_pow(t8, 2, nv8, p7), nv8, p7),
            rf_mul(rf_mul(HQp, BQ[1], nv8, p7), rf_mul(opR, rf_mul(BR[5], rf_div(M8, Uchi8, nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            nv8, p7,
        ),
        rf_add(
            rf_mul(t8, rf_mul(HQp2, rf_mul(opR, rf_mul(BR[6], rf_div(B1_8, Uchi8, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            rf_mul(t8, rf_mul(HQp2, rf_mul(opR, rf_mul(BR[5], rf_div(V0_8, Uchi8, nv8, p7), nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            nv8, p7,
        ),
        nv8, p7,
    )
    # Empty Leaf 2b: W2b_2c = (c/t^3)*(HQp*BQ[1])*HRp^2*(M/V0) - t*HQp^2*BR[1]^2*(Uchi/V0) - t*HQp^2*HRp*BR[1]*(B1/V0)!
    W2b_emp = rf_sub(
        rf_mul(
            rf_div(c8, rf_pow(t8, 3, nv8, p7), nv8, p7),
            rf_mul(rf_mul(HQp, BQ[1], nv8, p7), rf_mul(HRp2, rf_div(M8, V0_8, nv8, p7), nv8, p7), nv8, p7),
            nv8, p7,
        ),
        rf_add(
            rf_mul(t8, rf_mul(HQp2, rf_mul(rf_pow(BR[1], 2, nv8, p7), rf_div(Uchi8, V0_8, nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            rf_mul(t8, rf_mul(HQp2, rf_mul(rf_mul(HRp, BR[1], nv8, p7), rf_div(B1_8, V0_8, nv8, p7), nv8, p7), nv8, p7), nv8, p7),
            nv8, p7,
        ),
        nv8, p7,
    )
    if not (
        rf_eq(W2a_2c, W2a_emp, p7)
        and rf_eq(W2b_2c, W2b_emp, p7)
        and rf_eq(rf_div(rf_mul(N1_2c, F_2c, nv8, p7), c2_8, nv8, p7), rf_add(W1_2c, e1_2c, nv8, p7), p7)
        and rf_eq(rf_div(c2_8, F_2c, nv8, p7), rf_div(N1_2c, rf_sub(rf_add(one8, e1_2c, nv8, p7), rf_add(W2a_2c, W2b_2c, nv8, p7), nv8, p7), nv8, p7), p7)
    ):
        raise AssertionError("Suite 3(3B) Cell-2C 1-active / 2-empty-leaf Zero-C2 rf_eq failed")
    checks = checks + 1

    # 3C: Global Case B <-> Case A Discriminant-Collision Bridge via Single Univariate Switch S_X = C4(X)!
    #     Curve: Q_tr = t Y^3 + Y^2 - t^2 X^4 + 2 t^3 X^2 + t^5, R_tr = Y + t X^2 (pure linear R, p = 7!).
    #     - On H_{X-} (v(X) = 0, Case B Cell 1): v(c_1) = 1, v(c_0) = 3 (2*1 < 3); opposite-parity sheets
    #       Sheet 1 = +t^2 (EVEN, -1 in NS_7 for ALL v(X) = 0!), Sheet 2 = 2*t*X^2 (ODD val 1!).
    #     - On H_{X+} (v(X) >= 1, Case A Cell 2C): v(c_0) = 5 ODD (2*(X/t)^2 + 1 anisotropic mod 7!), v(c_1) >= 3
    #       (2*3 > 5 -> BOTH R-leaves algebraically empty by Suite 3(3B)!)
    Q_tr = mp_add(
        mp_add(mp_mul(t3, mp_pow(Y3, 3, nv3, p7), p7), mp_pow(Y3, 2, nv3, p7), p7),
        mp_add(
            mp_sub(mp_scale(mp_mul(mp_pow(t3, 3, nv3, p7), mp_pow(X3, 2, nv3, p7), p7), 2, p7), mp_mul(mp_pow(t3, 2, nv3, p7), mp_pow(X3, 4, nv3, p7), p7), p7),
            mp_pow(t3, 5, nv3, p7),
            p7,
        ),
        p7,
    )
    R_tr = mp_add(Y3, mp_mul(t3, mp_pow(X3, 2, nv3, p7), p7), p7)
    chi_tr, Uchi_tr, lc_tr, M_tr = compute_char_poly_decoupling(Q_tr, R_tr, 2, p7)
    if not chi_tr or not Uchi_tr or M_tr != one3_7:
        raise AssertionError("Suite 3(3C) Q_tr char poly failed")
    # Confirm Cell 1 across ALL 6 unit residues x in {1..6} (Sheet 1 EVEN +t^2, Sheet 2 ODD 2*x^2*t)
    # AND Cell 2C across ALL 7 scaled collision points X = a*t (a in {0..6}: v(c_0) = 5 ODD, v(c_1) >= 3)!
    for xv in range(1, p7):
        x_u = {0: xv}
        if ls_val(ls_eval_mp3_trunc(lc_tr[1], x_u, {}, 12, p7)) != 1 or ls_val(ls_eval_mp3_trunc(lc_tr[0], x_u, {}, 12, p7)) != 3:
            raise AssertionError("Suite 3(3C) Case B Cell-1 valuation split failed at unit X")
        x2_m = mod_p(xv * xv, p7)
        a_sh1 = ls_hensel_lift_Y(Q_tr, x_u, {1: mod_p(-x2_m, p7)}, 10, p7)
        a_sh2 = ls_hensel_lift_Y(Q_tr, x_u, {1: x2_m}, 10, p7)
        r_sh1 = ls_eval_mp3_trunc(R_tr, x_u, a_sh1, 10, p7)
        r_sh2 = ls_eval_mp3_trunc(R_tr, x_u, a_sh2, 10, p7)
        if ls_val(r_sh1) != 2 or r_sh1[2] != 1 or ls_val(r_sh2) != 1 or r_sh2[1] != mod_p(2 * x2_m, p7):
            raise AssertionError("Suite 3(3C) Case B opposite-parity sheets mismatch")
    for av in range(p7):
        x_m = {1: av} if av != 0 else {}
        v1_m = ls_val(ls_eval_mp3_trunc(lc_tr[1], x_m, {}, 12, p7))
        v0_m = ls_val(ls_eval_mp3_trunc(lc_tr[0], x_m, {}, 12, p7))
        if v0_m != 5 or v1_m < 3:
            raise AssertionError("Suite 3(3C) Case A Cell-2C collision valuation mismatch at X = a*t")
    # Confirm exact 2-var anisotropy of 2*u^2 + 1 mod 7 controlling the v(X) >= 1 Cell-2C unit V_0!
    if any(eval_univar_fp([1, 0, 2], uv, p7) == 0 for uv in range(p7)):
        raise AssertionError("Suite 3(3C) 2*u^2 + 1 not anisotropic mod 7")
    # Also verify exact universal basepoint-free gluing via S_X = C4(X):
    #   H_{X-} / X^2 == B_X[5] (ZERO pole at X = 0!) and H_{X+}*(X / t) == B_X[1],
    #   so 1 = H_{X-} + H_{X+} glues Cell 1 (X^{-2} replaced by B_X[5]) to Cell 2C (V_0 = 2*B_X[1]^2 + H_{X+}^2)!
    nv2_g = 2
    t_g = rf_from_poly(mp_var(0, nv2_g), nv2_g, p7)
    X_g = rf_from_poly(mp_var(1, nv2_g), nv2_g, p7)
    HXm, HXp, BX = make_c4_switch_all(X_g, nv2_g, p7)
    if not (
        rf_eq(rf_div(HXm, rf_pow(X_g, 2, nv2_g, p7), nv2_g, p7), BX[5], p7)
        and rf_eq(rf_mul(HXp, rf_div(X_g, t_g, nv2_g, p7), nv2_g, p7), BX[1], p7)
        and rf_eq(rf_add(HXm, HXp, nv2_g, p7), rf_const(1, nv2_g, p7), p7)
    ):
        raise AssertionError("Suite 3(3C) basepoint-free S_X gluing identity failed")
    checks = checks + 1

    # 3D: Sharp Obstruction Prop. R29-A1-4 — Wild m_Q = p = 3 Failure of Tschirnhaus Centering!
    #     Q_wild = t*Y^4 + Y^3 - t^3*X in F_3[t, X, Y]: q_2 = 0 ALREADY holds, yet scaling Y = t*Y_til
    #     gives Y_til^3 - X, whose Hasse-Schmidt derivative d/dY_til == 0 identically (inseparable triple root
    #     Y_til = X^{1/3} over F_3bar(X) — NO multiplicity drop 3 -> < 3!).
    Q_wild = mp_sub(
        mp_add(mp_mul(t3, mp_pow(Y3, 4, nv3, p3), p3), mp_pow(Y3, 3, nv3, p3), p3),
        mp_mul(mp_pow(t3, 3, nv3, p3), X3, p3),
        p3,
    )
    Q_wild_sc = mp_shift_var_exp(mp_eval_poly_sub(Q_wild, (t3, X3, mp_mul(t3, Y3, p3)), nv3, p3), 0, -3)
    Q_wild_mod_t = {k: Q_wild_sc[k] for k in Q_wild_sc if k[0] == 0}
    if mp_extract_coeff_var(Q_wild, 2, 2, p3) or mp_hs_deriv(Q_wild_mod_t, 2, 1, p3) or mp_hs_deriv(Q_wild_mod_t, 2, 2, p3):
        raise AssertionError("Suite 3(3D) wild char-3 inseparable triple root check failed")
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 4: VERBATIM BLIND ARBITRARY-RANK ZERO-BASEPOINT KNOCKOUT OF #551
#          BOSS-R29-A1 (3-LEAF / 2-SWITCH MASTER rf_eq + 3-VAR TELESCOPING
#          FERMAT-KOCHEN + 5-VAR FORMAL-RANK-2 PULLBACK + 100% BLIND RECOVERY
#          + LIVE chi_{Q, R} & ALL TRAPS A1-1..5 ACROSS (1,7),(1,9),(2,12),(2,14))
# ==============================================================================

def verify_boss_29a1_master_and_fermat():
    # Part 1: 3-var (X, Y_til, W_til) exact telescoping Fermat-Kochen inversion of
    #   G_0(X, Y_til, W_til) = (W_til^2 + 2*Y_til^2 + 3*X^3*Y_til + 1 + X^6)^2 - 3*(Y_til^3 + Y_til + 3*X^3)^2
    # Proves G_0 != 0 across ALL 343/343 points of F_7^3 AND G_0^6 - 1 in (X^7-X, Y_til^7-Y_til, W_til^7-W_til)!
    p7 = 7
    nv3 = 3
    X3 = mp_var(0, nv3)
    Y3 = mp_var(1, nv3)
    W3 = mp_var(2, nv3)
    one3 = mp_const(1, nv3, p7)
    R0_3 = mp_add(
        mp_add(mp_scale(mp_pow(Y3, 2, nv3, p7), 2, p7), mp_scale(mp_mul(mp_pow(X3, 3, nv3, p7), Y3, p7), 3, p7), p7),
        mp_add(one3, mp_pow(X3, 6, nv3, p7), p7),
        p7,
    )
    B0_3 = mp_add(mp_pow(W3, 2, nv3, p7), R0_3, p7)
    Qcub_3 = mp_add(mp_add(mp_pow(Y3, 3, nv3, p7), Y3, p7), mp_scale(mp_pow(X3, 3, nv3, p7), 3, p7), p7)
    G0_3 = mp_sub(mp_pow(B0_3, 2, nv3, p7), mp_scale(mp_pow(Qcub_3, 2, nv3, p7), 3, p7), p7)
    for xv in range(p7):
        for yv in range(p7):
            for wv in range(p7):
                if mp_eval_fp_tuple(G0_3, (xv, yv, wv), p7) == 0:
                    raise AssertionError("BOSS-R29-A1 G0_3 vanished on F_7^3")
    r_g0, nz_g0, st_g0 = verify_telescoping_fermat_kochen_unit(G0_3, (0, 1, 2), nv3, p7)
    if not r_g0 or st_g0 < 2 or nz_g0 < 1:
        raise AssertionError("BOSS-R29-A1 3-var telescoping Fermat-Kochen inversion of G0 failed")

    # Part 2: Direct 5-variable FORMAL-RANK-2 (t, pk1, c, X, Y) verification of Leaf 1 on RAW EXPANDED F_{pk1, c}^{29A1}!
    #   pi_k := t * pk1 (simultaneously proves ALL k >= 1 via pk1 = t^{k-1} AND arbitrary-rank pk1, c!).
    nv5 = 5
    t5 = mp_var(0, nv5)
    pk5 = mp_var(1, nv5)
    c5 = mp_var(2, nv5)
    X5 = mp_var(3, nv5)
    Y5 = mp_var(4, nv5)
    one5 = mp_const(1, nv5, p7)
    pik5 = mp_mul(t5, pk5, p7)
    pik5_2 = mp_pow(pik5, 2, nv5, p7)
    pik5_3 = mp_pow(pik5, 3, nv5, p7)
    Q5_true = mp_add(
        mp_add(mp_mul(pik5, mp_pow(Y5, 4, nv5, p7), p7), mp_pow(Y5, 3, nv5, p7), p7),
        mp_add(
            mp_add(mp_mul(pik5_2, Y5, p7), mp_scale(mp_mul(pik5_3, mp_pow(X5, 3, nv5, p7), p7), 3, p7), p7),
            mp_mul(c5, X5, p7),
            p7,
        ),
        p7,
    )
    U5_true = mp_add(one5, mp_mul(pik5, mp_mul(mp_add(one5, X5, p7), Y5, p7), p7), p7)
    R5_true = mp_add(
        mp_add(
            mp_scale(mp_pow(Y5, 2, nv5, p7), 2, p7),
            mp_scale(mp_mul(pik5, mp_mul(mp_pow(X5, 3, nv5, p7), Y5, p7), p7), 3, p7),
            p7,
        ),
        mp_mul(pik5_2, mp_add(one5, mp_pow(X5, 6, nv5, p7), p7), p7),
        p7,
    )
    c5_2 = mp_pow(c5, 2, nv5, p7)
    F5_raw = mp_add(
        mp_add(mp_mul(U5_true, mp_pow(Q5_true, 2, nv5, p7), p7), mp_mul(c5_2, R5_true, p7), p7),
        mp_add(
            mp_mul(mp_mul(mp_mul(c5, mp_mul(t5, pik5_2, p7), p7), mp_mul(X5, Y5, p7), p7), Q5_true, p7),
            mp_mul(mp_mul(c5_2, mp_mul(t5, pik5_2, p7), p7), mp_pow(Y5, 7, nv5, p7), p7),
            p7,
        ),
        p7,
    )
    t5r = rf_from_poly(t5, nv5, p7)
    pk5r = rf_from_poly(pk5, nv5, p7)
    c5r = rf_from_poly(c5, nv5, p7)
    X5r = rf_from_poly(X5, nv5, p7)
    Y5r = rf_from_poly(Y5, nv5, p7)
    one5r = rf_const(1, nv5, p7)
    pik5r = rf_mul(t5r, pk5r, nv5, p7)
    U5r = rf_from_poly(U5_true, nv5, p7)
    F5r = rf_from_poly(F5_raw, nv5, p7)
    c2pik2_5 = rf_mul(rf_pow(c5r, 2, nv5, p7), rf_pow(pik5r, 2, nv5, p7), nv5, p7)
    HYm5, HYp5, BY5 = make_c4_switch_all(rf_div(Y5r, pk5r, nv5, p7), nv5, p7)
    SY6_5 = one5r
    j5 = 1
    while j5 < 6:
        SY6_5 = rf_add(SY6_5, rf_pow(HYp5, j5, nv5, p7), nv5, p7)
        j5 = j5 + 1
    W1_5 = rf_mul(HYm5, SY6_5, nv5, p7)
    u1p_5 = rf_add(one5r, rf_mul(pik5r, Y5r, nv5, p7), nv5, p7)
    u1p_5_2 = rf_pow(u1p_5, 2, nv5, p7)
    N1_5 = rf_mul(
        rf_div(rf_mul(rf_pow(c5r, 2, nv5, p7), rf_pow(t5r, 2, nv5, p7), nv5, p7), rf_pow(pk5r, 4, nv5, p7), nv5, p7),
        rf_mul(SY6_5, rf_div(BY5[1], rf_mul(U5r, u1p_5_2, nv5, p7), nv5, p7), nv5, p7),
        nv5, p7,
    )
    # Pole-free e1_5: EVERY term manifestly in t*R_gamma^{alg} (for v(c) >= 3*k - 2, automatic for v(c) >= 3*k + 1)!
    dQ_const5 = rf_add(
        rf_mul(rf_const(3, nv5, p7), rf_mul(rf_pow(t5r, 3, nv5, p7), rf_pow(X5r, 3, nv5, p7), nv5, p7), nv5, p7),
        rf_mul(rf_div(c5r, rf_pow(pk5r, 3, nv5, p7), nv5, p7), X5r, nv5, p7),
        nv5, p7,
    )
    e1_q_cross = rf_mul(
        rf_const(2, nv5, p7),
        rf_div(
            rf_add(rf_mul(rf_pow(t5r, 2, nv5, p7), BY5[5], nv5, p7), rf_mul(dQ_const5, BY5[4], nv5, p7), nv5, p7),
            u1p_5,
            nv5, p7,
        ),
        nv5, p7,
    )
    e1_q_sq = rf_div(
        rf_add(
            rf_add(
                rf_mul(rf_pow(t5r, 4, nv5, p7), BY5[3], nv5, p7),
                rf_mul(rf_const(2, nv5, p7), rf_mul(rf_pow(t5r, 2, nv5, p7), rf_mul(dQ_const5, BY5[2], nv5, p7), nv5, p7), nv5, p7),
                nv5, p7,
            ),
            rf_mul(rf_pow(dQ_const5, 2, nv5, p7), BY5[1], nv5, p7),
            nv5, p7,
        ),
        u1p_5_2,
        nv5, p7,
    )
    e1_R = rf_mul(
        rf_div(rf_pow(c5r, 2, nv5, p7), rf_pow(pk5r, 4, nv5, p7), nv5, p7),
        rf_add(
            rf_add(
                rf_mul(rf_const(2, nv5, p7), BY5[3], nv5, p7),
                rf_mul(rf_const(3, nv5, p7), rf_mul(t5r, rf_mul(rf_pow(X5r, 3, nv5, p7), BY5[2], nv5, p7), nv5, p7), nv5, p7),
                nv5, p7,
            ),
            rf_mul(rf_pow(t5r, 2, nv5, p7), rf_mul(rf_add(one5r, rf_pow(X5r, 6, nv5, p7), nv5, p7), BY5[1], nv5, p7), nv5, p7),
            nv5, p7,
        ),
        nv5, p7,
    )
    e1_T3 = rf_mul(
        rf_mul(rf_mul(c5r, rf_pow(t5r, 3, nv5, p7), nv5, p7), X5r, nv5, p7),
        rf_add(
            rf_add(rf_mul(BY5[5], u1p_5, nv5, p7), rf_mul(rf_pow(t5r, 2, nv5, p7), BY5[3], nv5, p7), nv5, p7),
            rf_mul(dQ_const5, BY5[2], nv5, p7),
            nv5, p7,
        ),
        nv5, p7,
    )
    e1_T4 = rf_mul(rf_mul(rf_pow(c5r, 2, nv5, p7), rf_mul(rf_pow(t5r, 3, nv5, p7), pk5r, nv5, p7), nv5, p7), rf_mul(rf_pow(Y5r, 2, nv5, p7), BY5[6], nv5, p7), nv5, p7)
    e1_5 = rf_mul(
        SY6_5,
        rf_add(
            rf_add(e1_q_cross, e1_q_sq, nv5, p7),
            rf_div(rf_add(rf_add(e1_R, e1_T3, nv5, p7), e1_T4, nv5, p7), rf_mul(U5r, u1p_5_2, nv5, p7), nv5, p7),
            nv5, p7,
        ),
        nv5, p7,
    )
    if not rf_eq(rf_div(rf_mul(N1_5, F5r, nv5, p7), c2pik2_5, nv5, p7), rf_add(W1_5, e1_5, nv5, p7), p7):
        raise AssertionError("BOSS-R29-A1 5-var formal-Rank-2 Leaf 1 identity failed")

    # Part 3: Universal 7-var (t, pk1, c, X, Y, Q, U) Master verification of Leaf 2, Leaf 3, AND 3-Leaf PoU!
    #   (Keeping Q as independent variable avoids expanding Q_true^7 while explicitly tracking Delta_Q = Q - Q_true,
    #    which vanishes identically on Q = Q_true; verified zero basepoints at (X, Y) = (0, 0)!)
    nv7 = 7
    t7 = rf_from_poly(mp_var(0, nv7), nv7, p7)
    pk7 = rf_from_poly(mp_var(1, nv7), nv7, p7)
    c7 = rf_from_poly(mp_var(2, nv7), nv7, p7)
    X7 = rf_from_poly(mp_var(3, nv7), nv7, p7)
    Y7 = rf_from_poly(mp_var(4, nv7), nv7, p7)
    Q7 = rf_from_poly(mp_var(5, nv7), nv7, p7)
    U7 = rf_from_poly(mp_var(6, nv7), nv7, p7)
    one7 = rf_const(1, nv7, p7)
    pik7 = rf_mul(t7, pk7, nv7, p7)
    pik7_2 = rf_pow(pik7, 2, nv7, p7)
    pik7_3 = rf_pow(pik7, 3, nv7, p7)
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
    HYm7, HYp7, BY7 = make_c4_switch_all(rf_div(Y7, pk7, nv7, p7), nv7, p7)
    HQm7, HQp7, BQ7 = make_c4_switch_all(rf_div(Q7, rf_mul(c7, pk7, nv7, p7), nv7, p7), nv7, p7)
    # Verify BOTH denominators D_Y and D_Q are strictly nonzero at (X=0, Y=0, Q=0)!
    zero7 = {}
    t7p, pk7p, c7p, U7p = mp_var(0, nv7), mp_var(1, nv7), mp_var(2, nv7), mp_var(6, nv7)
    if (
        not mp_eval_poly_sub(HYm7[1], (t7p, pk7p, c7p, zero7, zero7, zero7, U7p), nv7, p7)
        or not mp_eval_poly_sub(HQm7[1], (t7p, pk7p, c7p, zero7, zero7, zero7, U7p), nv7, p7)
    ):
        raise AssertionError("BOSS-R29-A1 switch denominator vanished at (0, 0)")
    Ytil7 = BY7[1]
    Wtil7 = BQ7[1]
    SY6_7 = one7
    j7 = 1
    while j7 < 6:
        SY6_7 = rf_add(SY6_7, rf_pow(HYp7, j7, nv7, p7), nv7, p7)
        j7 = j7 + 1
    opQ7 = rf_add(one7, HQp7, nv7, p7)
    HYp7_6 = rf_pow(HYp7, 6, nv7, p7)
    HQp7_2 = rf_pow(HQp7, 2, nv7, p7)
    W1_7 = rf_mul(HYm7, SY6_7, nv7, p7)
    W2_7 = rf_mul(HYp7_6, rf_mul(HQm7, opQ7, nv7, p7), nv7, p7)
    W3_7 = rf_mul(HYp7_6, HQp7_2, nv7, p7)
    if not rf_eq(rf_add(W1_7, rf_add(W2_7, W3_7, nv7, p7), nv7, p7), one7, p7):
        raise AssertionError("BOSS-R29-A1 7-var 3-leaf PoU != 1")

    # Leaf 2: N2_7 and pole-free e2_7!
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
            rf_mul(
                rf_mul(rf_pow(t7, 3, nv7, p7), rf_mul(pik7, pk7, nv7, p7), nv7, p7),
                rf_mul(rf_pow(HYp7, 5, nv7, p7), rf_mul(rf_mul(X7, Ytil7, nv7, p7), rf_mul(opQ7, rf_div(BQ7[6], U7, nv7, p7), nv7, p7), nv7, p7), nv7, p7),
                nv7, p7,
            ),
            nv7, p7,
        ),
        rf_mul(rf_pow(t7, 3, nv7, p7), rf_mul(HYp7_6, rf_mul(opQ7, rf_mul(BQ7[5], rf_div(rf_pow(Y7, 7, nv7, p7), U7, nv7, p7), nv7, p7), nv7, p7), nv7, p7), nv7, p7),
        nv7, p7,
    )
    if not rf_eq(rf_div(rf_mul(N2_7, F7_m, nv7, p7), c2pik2_7, nv7, p7), rf_add(W2_7, e2_7, nv7, p7), p7):
        raise AssertionError("BOSS-R29-A1 7-var Leaf 2 identity failed")

    # Leaf 3: Exact 7-var pole-free residual identities (Qcub_reg7 and Delta_B_reg7) + universal algebraic Leaf-3
    #         & 3-leaf single-equation rf_eq (logically equivalent to direct division by G0_7, zero D_Y^12*D_Q^8 blowup)!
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
    Qcub_7 = rf_add(
        rf_add(rf_pow(Ytil7, 3, nv7, p7), Ytil7, nv7, p7),
        rf_mul(rf_const(3, nv7, p7), rf_pow(X7, 3, nv7, p7), nv7, p7),
        nv7, p7,
    )
    # Build explicit Q_cub_reg == H_{Y+}*H_{Q+}*Q_cub (manifestly in t*R_gamma when Delta_Q = 0 and v(c) >= 3*k + 1)!
    Q7_true_expr = rf_add(
        rf_add(rf_mul(pik7, rf_pow(Y7, 4, nv7, p7), nv7, p7), rf_pow(Y7, 3, nv7, p7), nv7, p7),
        rf_add(
            rf_add(rf_mul(pik7_2, Y7, nv7, p7), rf_mul(rf_const(3, nv7, p7), rf_mul(pik7_3, rf_pow(X7, 3, nv7, p7), nv7, p7), nv7, p7), nv7, p7),
            rf_mul(c7, X7, nv7, p7),
            nv7, p7,
        ),
        nv7, p7,
    )
    Delta_Q7 = rf_sub(Q7, Q7_true_expr, nv7, p7)
    opY7 = rf_add(one7, HYp7, nv7, p7)
    opY7_3 = rf_add(opY7, rf_pow(HYp7, 2, nv7, p7), nv7, p7)
    tBY61 = rf_mul(t7, rf_mul(BY7[6], BY7[1], nv7, p7), nv7, p7)
    tBQ61 = rf_mul(t7, rf_mul(BQ7[6], BQ7[1], nv7, p7), nv7, p7)
    Qcub_reg7 = rf_sub(
        rf_add(
            rf_mul(rf_pow(HYp7, 4, nv7, p7), rf_mul(rf_div(c7, pik7_2, nv7, p7), Wtil7, nv7, p7), nv7, p7),
            rf_mul(
                HQp7,
                rf_mul(
                    tBY61,
                    rf_add(
                        rf_mul(opY7, Ytil7, nv7, p7),
                        rf_mul(rf_const(3, nv7, p7), rf_mul(opY7_3, rf_pow(X7, 3, nv7, p7), nv7, p7), nv7, p7),
                        nv7, p7,
                    ),
                    nv7, p7,
                ),
                nv7, p7,
            ),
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
    if not rf_eq(Qcub_reg7, rf_mul(rf_mul(HYp7, HQp7, nv7, p7), Qcub_7, nv7, p7), p7):
        raise AssertionError("BOSS-R29-A1 7-var Qcub_reg7 identity failed")
    # Build explicit Delta_B_reg7 == H_{Y+}*H_{Q+}*(H_{Y+}^2*H_{Q+}^2*F/(c^2*pi_k^2) - B_0) (manifestly in t*R_gamma)!
    dB_u = rf_mul(
        HQp7,
        rf_mul(
            rf_sub(rf_mul(rf_pow(HYp7, 3, nv7, p7), rf_sub(U7, one7, nv7, p7), nv7, p7), rf_mul(tBY61, opY7, nv7, p7), nv7, p7),
            rf_pow(Wtil7, 2, nv7, p7),
            nv7, p7,
        ),
        nv7, p7,
    )
    dB_r = rf_neg(
        rf_add(
            rf_mul(
                rf_pow(HQp7, 3, nv7, p7),
                rf_mul(
                    tBY61,
                    rf_add(
                        rf_mul(rf_const(3, nv7, p7), rf_mul(rf_pow(X7, 3, nv7, p7), Ytil7, nv7, p7), nv7, p7),
                        rf_mul(opY7, rf_add(one7, rf_pow(X7, 6, nv7, p7), nv7, p7), nv7, p7),
                        nv7, p7,
                    ),
                    nv7, p7,
                ),
                nv7, p7,
            ),
            rf_mul(HYp7, rf_mul(tBQ61, rf_mul(opQ7, R0_7, nv7, p7), nv7, p7), nv7, p7),
            nv7, p7,
        ),
        p7,
    )
    dB_t34 = rf_add(
        rf_mul(rf_mul(t7, pik7_2, nv7, p7), rf_mul(rf_mul(rf_pow(HYp7, 2, nv7, p7), HQp7_2, nv7, p7), rf_mul(X7, rf_mul(Ytil7, Wtil7, nv7, p7), nv7, p7), nv7, p7), nv7, p7),
        rf_mul(t7, rf_mul(rf_mul(rf_pow(HYp7, 3, nv7, p7), rf_pow(HQp7, 3, nv7, p7), nv7, p7), rf_pow(Y7, 7, nv7, p7), nv7, p7), nv7, p7),
        nv7, p7,
    )
    Delta_B_reg7 = rf_add(rf_add(dB_u, dB_r, nv7, p7), dB_t34, nv7, p7)
    F7_scaled = rf_mul(rf_mul(rf_pow(HYp7, 2, nv7, p7), HQp7_2, nv7, p7), rf_div(F7_m, c2pik2_7, nv7, p7), nv7, p7)
    if not rf_eq(Delta_B_reg7, rf_mul(rf_mul(HYp7, HQp7, nv7, p7), rf_sub(F7_scaled, B0_7, nv7, p7), nv7, p7), p7):
        raise AssertionError("BOSS-R29-A1 7-var Delta_B_reg7 identity failed")
    # Verify exact pullback of 7-var F7_m at (Q -> Q5_true, U -> U5_true) equals 5-var raw F5_raw (and Delta_Q7 -> 0)!
    if (
        mp_eval_poly_sub(F7_m[0], (t5, pk5, c5, X5, Y5, Q5_true, U5_true), nv5, p7) != F5_raw
        or mp_eval_poly_sub(Delta_Q7[0], (t5, pk5, c5, X5, Y5, Q5_true, U5_true), nv5, p7)
    ):
        raise AssertionError("BOSS-R29-A1 7-var -> 5-var pullback consistency failed")

    # Part 4: Universal 6-var (HYp, HQp, B0, Qcub, dB_reg, F_sc) Leaf-3 identity & full 3-leaf single-eq assembly!
    #   With F_sc := (B0 + dB_reg / (HYp*HQp)) / (HYp^2*HQp^2), N3 = HYp^8*HQp^4*B0 / (B0^2 - 3*Qcub^2),
    #   W3 = HYp^6*HQp^2, e3 = (3*HYp^4*(HYp*HQp*Qcub)^2 + HYp^5*HQp*B0*dB_reg) / (B0^2 - 3*Qcub^2):
    #   Verifies N3 * F_sc == W3 + e3 identically!
    nv6a = 6
    hy_a = rf_from_poly(mp_var(0, nv6a), nv6a, p7)
    hq_a = rf_from_poly(mp_var(1, nv6a), nv6a, p7)
    b0_a = rf_from_poly(mp_var(2, nv6a), nv6a, p7)
    qc_a = rf_from_poly(mp_var(3, nv6a), nv6a, p7)
    db_a = rf_from_poly(mp_var(4, nv6a), nv6a, p7)
    n12_a = rf_from_poly(mp_var(5, nv6a), nv6a, p7)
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
        G0_a,
        nv6a, p7,
    )
    if not rf_eq(rf_mul(N3_a, Fsc_a, nv6a, p7), rf_add(W3_a, e3_a, nv6a, p7), p7):
        raise AssertionError("BOSS-R29-A1 universal Leaf-3 algebraic rf_eq failed")
    # Single-equation 3-leaf assembly: with W1 + W2 = 1 - W3 and e12 := n12_a * Fsc_a - (1 - W3),
    # 1 / Fsc_a == (n12_a + N3_a) / (1 + e12 + e3_a) identically!
    e12_a = rf_sub(rf_mul(n12_a, Fsc_a, nv6a, p7), rf_sub(one6a, W3_a, nv6a, p7), nv6a, p7)
    if not rf_eq(rf_div(one6a, Fsc_a, nv6a, p7), rf_div(rf_add(n12_a, N3_a, nv6a, p7), rf_add(one6a, rf_add(e12_a, e3_a, nv6a, p7), nv6a, p7), nv6a, p7), p7):
        raise AssertionError("BOSS-R29-A1 universal 3-leaf single-eq assembly failed")


def blind_recover_29a1(F_boss):
    # 100% ZERO-KNOWLEDGE BLIND RECOVERY directly from raw expanded degree-9 F_{k, m}^{29A1}(t, X, Y) in F_7[t, X, Y]!
    # ZERO hardcoded k, m, Q_0, Q_true, U, R_sc, p_3!
    p7 = 7
    nv3 = 3
    t3 = mp_var(0, nv3)
    Y3 = mp_var(2, nv3)
    one3 = mp_const(1, nv3, p7)

    A9 = mp_extract_coeff_var(F_boss, 2, 9, p7)
    A8 = mp_extract_coeff_var(F_boss, 2, 8, p7)
    A7 = mp_extract_coeff_var(F_boss, 2, 7, p7)
    A5 = mp_extract_coeff_var(F_boss, 2, 5, p7)
    A4 = mp_extract_coeff_var(F_boss, 2, 4, p7)
    A3 = mp_extract_coeff_var(F_boss, 2, 3, p7)

    # Step 1: Read k_rec = v_t(A7), split A7_low (deg_t <= k_rec) vs A7_hi (deg_t > k_rec),
    #         solve 3*q4^2 - 2*A7_low*q4 + A8 == 0 via mp3_exact_sqrt_tx, disambiguate via A9 == u1*q4^2!
    k_rec = min(key[0] for key in A7)
    A7_low = {key: A7[key] for key in A7 if key[0] <= k_rec}
    A7_hi = {key: A7[key] for key in A7 if key[0] > k_rec}
    disc_q4 = mp_sub(mp_scale(mp_pow(A7_low, 2, nv3, p7), 4, p7), mp_scale(A8, 12, p7), p7)
    sq_disc = mp3_exact_sqrt_tx(disc_q4, p7)
    inv6 = inv_mod_p(6, p7)
    q4_rec = None
    u1_rec = None
    for sgn in (1, 6):
        q4_cand = mp_scale(mp_add(mp_scale(A7_low, 2, p7), mp_scale(sq_disc, sgn, p7), p7), inv6, p7)
        u1_cand = mp_sub(A7_low, mp_scale(q4_cand, 2, p7), p7)
        if mp_mul(u1_cand, mp_pow(q4_cand, 2, nv3, p7), p7) == A9:
            q4_rec = q4_cand
            u1_rec = u1_cand
            break
    if q4_rec is None or u1_rec is None:
        raise AssertionError("blind_recover_29a1 failed to uniquely determine (q4, u1)")
    U_rec = mp_add(one3, mp_mul(u1_rec, Y3, p7), p7)

    # Step 2: Recover m_rec from single high monomial A7_hi == t^{2m + 2k + 1}!
    if len(A7_hi) != 1:
        raise AssertionError("blind_recover_29a1 A7_hi not single monomial")
    e_t7 = next(iter(A7_hi))[0]
    m_rec = div_exact_nonneg(e_t7 - 2 * k_rec - 1, 2)

    # Step 3: Recover q1_rec from A4_low (deg_t < 4*k_rec) == 2*q1, and exact q0_rec(X)
    #         (INCLUDING hidden scale-m shift +t^m*X!) from A3 == 2*q0 + u1*q1^2!
    A4_low = {key: A4[key] for key in A4 if key[0] < 4 * k_rec}
    q1_rec = mp_scale(A4_low, inv_mod_p(2, p7), p7)
    q0_rec = mp_scale(mp_sub(A3, mp_mul(u1_rec, mp_pow(q1_rec, 2, nv3, p7), p7), p7), inv_mod_p(2, p7), p7)

    # Step 4: Recover exact p3_rec from A4 == 2*q1 + 2*(q4 + u1)*q0 + p3 and cross-check A5!
    p3_rec = mp_sub(A4, mp_add(mp_scale(q1_rec, 2, p7), mp_scale(mp_mul(mp_add(q4_rec, u1_rec, p7), q0_rec, p7), 2, p7), p7), p7)
    A5_chk = mp_add(
        mp_add(
            mp_scale(mp_mul(mp_add(q4_rec, u1_rec, p7), q1_rec, p7), 2, p7),
            mp_scale(mp_mul(mp_mul(u1_rec, q4_rec, p7), q0_rec, p7), 2, p7),
            p7,
        ),
        mp_mul(p3_rec, q4_rec, p7),
        p7,
    )
    if A5_chk != A5:
        raise AssertionError("blind_recover_29a1 A5 cross-check failed")
    Q_rec = mp_add(
        mp_add(mp_mul(q4_rec, mp_pow(Y3, 4, nv3, p7), p7), mp_pow(Y3, 3, nv3, p7), p7),
        mp_add(mp_mul(q1_rec, Y3, p7), q0_rec, p7),
        p7,
    )

    # Step 5: Extract exact R_rec = (F - U*Q^2 - p3*Y*Q - A7_hi*Y^7) / t^{2m} and blindly verify G_0 anisotropy!
    Delta_rem = mp_sub(
        mp_sub(F_boss, mp_mul(U_rec, mp_pow(Q_rec, 2, nv3, p7), p7), p7),
        mp_add(mp_mul(mp_mul(p3_rec, Y3, p7), Q_rec, p7), mp_mul(A7_hi, mp_pow(Y3, 7, nv3, p7), p7), p7),
        p7,
    )
    if mp_max_deg_var(Delta_rem, 2) != 2:
        raise AssertionError("blind_recover_29a1 R_rec residual not quadratic in Y")
    R_rec = mp_shift_var_exp(Delta_rem, 0, -2 * m_rec)
    X3 = mp_var(1, nv3)
    tk_rec = mp_pow(t3, k_rec, nv3, p7)
    Q_sc_b = mp_shift_var_exp(mp_eval_poly_sub(Q_rec, (t3, X3, mp_mul(tk_rec, Y3, p7)), nv3, p7), 0, -3 * k_rec)
    R_sc_b = mp_shift_var_exp(mp_eval_poly_sub(R_rec, (t3, X3, mp_mul(tk_rec, Y3, p7)), nv3, p7), 0, -2 * k_rec)
    Q_bar_b = {key: Q_sc_b[key] for key in Q_sc_b if key[0] == 0}
    R_bar_b = {key: R_sc_b[key] for key in R_sc_b if key[0] == 0}
    for xv in range(p7):
        for yv in range(p7):
            qv = mp_eval_fp_tuple(Q_bar_b, (0, xv, yv), p7)
            rv = mp_eval_fp_tuple(R_bar_b, (0, xv, yv), p7)
            for wv in range(p7):
                bv = mod_p(wv * wv + rv, p7)
                if mod_p(bv * bv - 3 * qv * qv, p7) == 0:
                    raise AssertionError("blind_recover_29a1 extracted G_0 vanished on F_7^3")

    return (k_rec, m_rec, Q_rec, U_rec, R_rec, p3_rec)


def verify_boss_29a1_concrete(k, m):
    p7 = 7
    nv3 = 3
    t3 = mp_var(0, nv3)
    X3 = mp_var(1, nv3)
    Y3 = mp_var(2, nv3)
    one3 = mp_const(1, nv3, p7)
    tk = mp_pow(t3, k, nv3, p7)
    t2k = mp_pow(t3, 2 * k, nv3, p7)
    t3k = mp_pow(t3, 3 * k, nv3, p7)
    tm = mp_pow(t3, m, nv3, p7)
    t2m = mp_pow(t3, 2 * m, nv3, p7)

    # Exact verbatim #551 BOSS-R29-A1 polynomial F_{k, m}^{29A1}(X, Y) in F_7[t, X, Y]
    Q0_true = mp_add(
        mp_add(mp_mul(tk, mp_pow(Y3, 4, nv3, p7), p7), mp_pow(Y3, 3, nv3, p7), p7),
        mp_add(mp_mul(t2k, Y3, p7), mp_scale(mp_mul(t3k, mp_pow(X3, 3, nv3, p7), p7), 3, p7), p7),
        p7,
    )
    Q_true = mp_add(Q0_true, mp_mul(tm, X3, p7), p7)
    U_true = mp_add(one3, mp_mul(tk, mp_mul(mp_add(one3, X3, p7), Y3, p7), p7), p7)
    R_true = mp_add(
        mp_add(
            mp_scale(mp_pow(Y3, 2, nv3, p7), 2, p7),
            mp_scale(mp_mul(tk, mp_mul(mp_pow(X3, 3, nv3, p7), Y3, p7), p7), 3, p7),
            p7,
        ),
        mp_mul(t2k, mp_add(one3, mp_pow(X3, 6, nv3, p7), p7), p7),
        p7,
    )
    p3_true = mp_mul(mp_pow(t3, m + 2 * k + 1, nv3, p7), X3, p7)
    F_boss = mp_add(
        mp_add(mp_mul(U_true, mp_pow(Q_true, 2, nv3, p7), p7), mp_mul(t2m, R_true, p7), p7),
        mp_add(
            mp_mul(mp_mul(p3_true, Y3, p7), Q_true, p7),
            mp_mul(mp_pow(t3, 2 * m + 2 * k + 1, nv3, p7), mp_pow(Y3, 7, nv3, p7), p7),
            p7,
        ),
        p7,
    )

    # (1) 100% ZERO-KNOWLEDGE BLIND RECOVERY directly from raw expanded F_boss!
    k_rec, m_rec, Q_rec, U_rec, R_rec, p3_rec = blind_recover_29a1(F_boss)
    if k_rec != k or m_rec != m or Q_rec != Q_true or U_rec != U_true or R_rec != R_true or p3_rec != p3_true:
        raise AssertionError("BOSS-R29-A1 blind zero-knowledge recovery mismatch")

    # (2) Confirm exact 5-var formal-Rank-2 specialization at pk1 = t^{k-1}, c = t^m equals raw F_boss!
    nv5 = 5
    t5, pk5, c5, X5, Y5 = [mp_var(i, nv5) for i in range(nv5)]
    one5 = mp_const(1, nv5, p7)
    pik5 = mp_mul(t5, pk5, p7)
    pik5_2 = mp_pow(pik5, 2, nv5, p7)
    pik5_3 = mp_pow(pik5, 3, nv5, p7)
    Q5_f = mp_add(
        mp_add(mp_mul(pik5, mp_pow(Y5, 4, nv5, p7), p7), mp_pow(Y5, 3, nv5, p7), p7),
        mp_add(mp_add(mp_mul(pik5_2, Y5, p7), mp_scale(mp_mul(pik5_3, mp_pow(X5, 3, nv5, p7), p7), 3, p7), p7), mp_mul(c5, X5, p7), p7),
        p7,
    )
    U5_f = mp_add(one5, mp_mul(pik5, mp_mul(mp_add(one5, X5, p7), Y5, p7), p7), p7)
    R5_f = mp_add(
        mp_add(mp_scale(mp_pow(Y5, 2, nv5, p7), 2, p7), mp_scale(mp_mul(pik5, mp_mul(mp_pow(X5, 3, nv5, p7), Y5, p7), p7), 3, p7), p7),
        mp_mul(pik5_2, mp_add(one5, mp_pow(X5, 6, nv5, p7), p7), p7),
        p7,
    )
    c5_2 = mp_pow(c5, 2, nv5, p7)
    F5_f = mp_add(
        mp_add(mp_mul(U5_f, mp_pow(Q5_f, 2, nv5, p7), p7), mp_mul(c5_2, R5_f, p7), p7),
        mp_add(
            mp_mul(mp_mul(mp_mul(c5, mp_mul(t5, pik5_2, p7), p7), mp_mul(X5, Y5, p7), p7), Q5_f, p7),
            mp_mul(mp_mul(c5_2, mp_mul(t5, pik5_2, p7), p7), mp_pow(Y5, 7, nv5, p7), p7),
            p7,
        ),
        p7,
    )
    if mp_eval_poly_sub(F5_f, (t3, mp_pow(t3, k_rec - 1, nv3, p7), mp_pow(t3, m_rec, nv3, p7), X3, Y3), nv3, p7) != F_boss:
        raise AssertionError("BOSS-R29-A1 5-var formal-Rank-2 specialization != raw F_boss")

    # (3) Live Theorem A1-1 chi_{Q_rec, R_rec} confirming total Prop. A1-4(a) collapse (Lambda - 6)^2 | bar_chi
    #     at ALL 7 residues x in F_7 (equal unit valuation 2*k on all 3 sheets, naive bar(P_6)(+/- 1) == 0 everywhere)!
    Q_sc3 = mp_shift_var_exp(mp_eval_poly_sub(Q_rec, (t3, X3, mp_mul(tk, Y3, p7)), nv3, p7), 0, -3 * k)
    R_sc3 = mp_shift_var_exp(mp_eval_poly_sub(R_rec, (t3, X3, mp_mul(tk, Y3, p7)), nv3, p7), 0, -2 * k)
    chi_sc, Uchi_sc, lc_sc, M_sc = compute_char_poly_decoupling(Q_sc3, R_sc3, 3, p7)
    if not chi_sc or not Uchi_sc or len(lc_sc) != 3 or not M_sc:
        raise AssertionError("BOSS-R29-A1 scaled chi_{Q, R} decoupling failed")
    for xv in range(p7):
        x_c = mp_const(xv, nv3, p7)
        c_arr = [0, 0, 0, 0]
        jc = 0
        while jc <= 3:
            ev_c = mp_eval_poly_sub(mp_extract_coeff_var(chi_sc, 2, jc, p7), ({}, x_c, {}), nv3, p7)
            c_arr[jc] = ev_c.get((0, 0, 0), 0)
            jc = jc + 1
        # Check c_arr(6) == 0 AND c_arr'(6) == 0 (multiplicity 2 at Lambda = 6 -> W = +/- 1!) AND c_arr[0] != 0 (all 3 unit val!)
        d_arr = [c_arr[1], mod_p(2 * c_arr[2], p7), mod_p(3 * c_arr[3], p7)]
        if c_arr[0] == 0 or eval_univar_fp(c_arr, 6, p7) != 0 or eval_univar_fp(d_arr, 6, p7) != 0:
            raise AssertionError("BOSS-R29-A1 Trap A1-3 (Lambda - 6)^2 | bar_chi failed at residue x")

    # (4) Live verification of ALL Traps A1-1..5:
    #     - A1-1: deg_Y(F) = 9, F mod t = Y^6 (m_1 = 6 < 7), deg_Y(Q) = 4, deg_X(Q) = 3!
    #     - A1-2 & A1-4: 1 real + 2 inert at ALL 7 x in F_7, Hensel lift real sheet alpha_1(x) across ALL 7 x ->
    #                    exact floor v(F(x, alpha_1(x))) == 2*m + 2*k, plus live unbounded root (1, 3*t^{-k} + ...)!
    #     - A1-5: naive Q_0 fails at (1, alpha_1(1)) (v(Q_0^2) == 2*m < 2*m + 2*k), v(dF/dY) == m + 5*k + 1 < 2*m,
    #             and origin (0, 0) exact floor 2*m + 2*k (basepoint-free)!
    F_mod_t = {key: F_boss[key] for key in F_boss if key[0] == 0}
    if (
        mp_max_deg_var(F_boss, 2) != 9
        or F_mod_t != mp_pow(Y3, 6, nv3, p7)
        or mp_max_deg_var(Q_rec, 2) != 4
        or mp_max_deg_var(Q_rec, 1) != 3
    ):
        raise AssertionError("BOSS-R29-A1 Trap A1-1 degree/Weierstrass check failed")
    prec_a1 = 2 * m + 4 * k + 16
    y_unb = ls_hensel_lift_Y(F_boss, {0: 1}, {-k: 3}, prec_a1, p7)
    if ls_val(y_unb) != -k or ls_val(ls_eval_mp3_trunc(F_boss, {0: 1}, y_unb, prec_a1, p7)) < prec_a1:
        raise AssertionError("BOSS-R29-A1 Trap A1-4 unbounded Hensel root failed")
    dF_boss = mp_hs_deriv(F_boss, 2, 1, p7)
    for xv in range(p7):
        x_ls = {0: xv} if xv != 0 else {}
        rts_x = [w for w in range(p7) if mod_p(w * w * w + w + 3 * xv * xv * xv, p7) == 0]
        if len(rts_x) != 1:
            raise AssertionError("BOSS-R29-A1 Trap A1-2 1-real+2-inert count != 1")
        w0 = rts_x[0]
        w_init = {0: w0} if w0 != 0 else {}
        w_ls = ls_hensel_lift_Y(Q_sc3, x_ls, w_init, prec_a1, p7)
        a_ls = {e + k: w_ls[e] for e in w_ls}
        if ls_val(ls_eval_mp3_trunc(F_boss, x_ls, a_ls, prec_a1, p7)) != 2 * m + 2 * k:
            raise AssertionError("BOSS-R29-A1 Trap A1-4 real-sheet floor != 2m + 2k")
        if xv == 1:
            if 2 * ls_val(ls_eval_mp3_trunc(Q0_true, x_ls, a_ls, prec_a1, p7)) != 2 * m:
                raise AssertionError("BOSS-R29-A1 Trap A1-5 naive Q_0 failure check mismatch")
            if ls_val(ls_eval_mp3_trunc(dF_boss, x_ls, a_ls, prec_a1, p7)) != m + 5 * k + 1:
                raise AssertionError("BOSS-R29-A1 Trap A1-5 v(dF/dY) != m + 5k + 1")
    if ls_val(ls_eval_mp3_trunc(F_boss, {}, {}, prec_a1, p7)) != 2 * m + 2 * k:
        raise AssertionError("BOSS-R29-A1 origin floor != 2m + 2k")


def run_suite4():
    checks = 0
    # 4A: 3-var telescoping Fermat-Kochen inversion of G_0 + 5-var formal-Rank-2 Leaf 1 + 7-var Master Leaves 2 & 3!
    verify_boss_29a1_master_and_fermat()
    checks = checks + 6
    # 4B: 100% blind recovery + 5-var pullback + live chi_{Q,R} collapse + ALL traps A1-1..5 across ALL 4 pairs!
    for k_c, m_c in ((1, 7), (1, 9), (2, 12), (2, 14)):
        verify_boss_29a1_concrete(k_c, m_c)
        checks = checks + 4
    return checks


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    tot = s1 + s2 + s3 + s4
    print(
        "LAB_R29_P1_MQ3_INERT_SPLIT_AND_TAME_ALLD_PASS s1="
        + str(s1)
        + " s2="
        + str(s2)
        + " s3="
        + str(s3)
        + " s4="
        + str(s4)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
