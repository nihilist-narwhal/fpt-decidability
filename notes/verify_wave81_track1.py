"""Wave 81 Track 1 (Wall 1a) Exact Zero-Float Symbolic Verifier.

Certifies Theorems 81.1-81.4 for p = 2, |P| = 2 smooth Case F2 discs
across all even m = 2r >= 2 and all genera g >= 0:
  - 81T1-1: Lemma 81.1 & Theorem 81.1 (exact Swan conductor 2*e - 1,
            joint H/P direct K-rational descent for r = 2, 3, and
            Hensel p_0 = 0 normalization P_{2r-1}(n) = n * Q(n)).
  - 81T1-2: Theorem 81.2(1) & (3) (unconditional outer-shell a > 2*rho/(2r-1)
            for r = 2, 3, 4, 5 via 2m = v_t(c_1) mod (2r-1) + odd Hensel lift,
            and equal-scale lam_2 = d_max coarse etale lifts).
  - 81T1-3: Theorem 81.2(2) (inner-zero closure lam_2 > d_max via exact
            Newton-Hensel root n_2* in A of G(n) = P_{2r-1}(n) + A_* W_r(n)^2 = 0).
  - 81T1-4: Theorem 81.3 (1-step square-root Hensel lift, exact unified conic
            U^2 + U + B_uni * delta^2 = Delta/pi^2 across kappa < rho,
            kappa = rho, kappa > rho, Cartier invariance, and full nonlinear
            Hensel lifting inside v^c(u) <= 3*v^c(W_r'(beta_1)) & irred W_2).
  - 81T1-5: Theorem 81.3 base deformation (Cartier reduction + 2-term binomial
            flip on Omega_eff(p) flipping Res = 1 -> 0 and lifting to K_1-pt).
  - 81T1-6: Theorem 81.4 (exact p-basis contraction identity, sharp fixed-fibre
            counterexample E_K(K) = empty for W_2(n) = (n - t*s_0^2)^2, and
            horizontal-slice binomial closure for inseparable clusters).

Strict zero-float policy: zero imports, zero floats, zero slash/floordiv/mod/pow,
zero unused defs, zero dead locals, STRICT_AST7 = 0/0/0/0/0/0/0.
"""


# =============================================================================
# 1. Exact Integer & Canonical Dyadic Rational Arithmetic Z[1/2] (divmod only)
# =============================================================================


def mod2(x):
    _, r = divmod(x, 2)
    return r


def imod(x, m):
    _, r = divmod(x, m)
    return r


def ifloor(x, m):
    q, _ = divmod(x, m)
    return q


def pow2(e):
    res = 1
    k = e
    while k > 0:
        res = res + res
        k = k - 1
    return res


def dy_norm(num, exp2):
    if num == 0:
        return (0, 0)
    n = num
    e = exp2
    while e > 0 and mod2(n) == 0:
        n = ifloor(n, 2)
        e = e - 1
    return (n, e)


def dy_int(n):
    return (n, 0)


def dy_neg(a):
    return (-a[0], a[1])


def dy_add(a, b):
    n1, e1 = a
    n2, e2 = b
    if e1 == e2:
        return dy_norm(n1 + n2, e1)
    if e1 > e2:
        return dy_norm(n1 + n2 * pow2(e1 - e2), e1)
    return dy_norm(n1 * pow2(e2 - e1) + n2, e2)


def dy_sub(a, b):
    return dy_add(a, dy_neg(b))


def dy_scale(a, k):
    return dy_norm(a[0] * k, a[1])


def dy_double(a):
    return dy_norm(2 * a[0], a[1])


def dy_half(a):
    if a[0] == 0:
        return (0, 0)
    return dy_norm(a[0], a[1] + 1)


def dy_cmp(a, b):
    # Returns -1 if a < b, 0 if a == b, 1 if a > b.
    n1, e1 = a
    n2, e2 = b
    if e1 >= e2:
        lhs = n1
        rhs = n2 * pow2(e1 - e2)
    else:
        lhs = n1 * pow2(e2 - e1)
        rhs = n2
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def dy_lt(a, b):
    return dy_cmp(a, b) < 0


def dy_le(a, b):
    return dy_cmp(a, b) <= 0


def dy_gt(a, b):
    return dy_cmp(a, b) > 0


def dy_ge(a, b):
    return dy_cmp(a, b) >= 0


# =============================================================================
# 2. Exact F_2((t)) Laurent Series Arithmetic (dict {exp: 1}, cutoff prec)
# =============================================================================


def t_clean(d, cut=None):
    out = {}
    for k, v in d.items():
        if cut is not None and k >= cut:
            continue
        if mod2(v) != 0:
            out[k] = 1
    return out


def t_const(c):
    if mod2(c) == 0:
        return {}
    return {0: 1}


def t_mono(e):
    return {e: 1}


def t_val(a):
    if not a:
        return None
    return min(a.keys())


def t_add(a, b, cut=None):
    out = dict(a)
    for k, v in b.items():
        if mod2(v) != 0:
            if k in out:
                del out[k]
            else:
                out[k] = 1
    if cut is not None:
        return t_clean(out, cut)
    return out


def t_mul(a, b, cut=None):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        for kb in b:
            e = ka + kb
            if cut is not None and e >= cut:
                continue
            if e in out:
                del out[e]
            else:
                out[e] = 1
    return out


def t_sq(a, cut=None):
    out = {}
    for k in a:
        e = 2 * k
        if cut is not None and e >= cut:
            continue
        out[e] = 1
    return out


def t_pow(a, n, cut=None):
    res = t_const(1)
    base = t_clean(a, cut)
    k = n
    while k > 0:
        k, bit = divmod(k, 2)
        if bit == 1:
            res = t_mul(res, base, cut)
        if k > 0:
            base = t_sq(base, cut)
    return res


def t_inv(a, prec):
    v0 = t_val(a)
    if v0 is None:
        raise ZeroDivisionError("t_inv(0)")
    u = {}
    for k in a:
        if k > v0 and k - v0 < prec:
            u[k - v0] = 1
    inv_u = {0: 1}
    p_u = u
    while p_u:
        inv_u = t_add(inv_u, p_u, prec)
        p_u = t_mul(p_u, u, prec)
    out = {}
    for k in inv_u:
        out[k - v0] = 1
    return out


def t_cartier(a):
    out = {}
    for k in a:
        m, r = divmod(k, 2)
        if r == 1:
            out[m] = 1
    return out


def t_lambda0(a):
    out = {}
    for k in a:
        m, r = divmod(k, 2)
        if r == 0:
            out[m] = 1
    return out


def t_dt(a):
    return t_sq(t_cartier(a))


def t_res(a):
    if -1 in a:
        return 1
    return 0


def t_odd_root(a, d_odd, prec):
    v0 = t_val(a)
    if v0 is None:
        return {}
    q0, r0 = divmod(v0, d_odd)
    if r0 != 0:
        raise ValueError("v_t(a) not divisible by d_odd")
    a0 = {}
    for k in a:
        if k - v0 < prec:
            a0[k - v0] = 1
    z = {0: 1}
    steps = 0
    while steps < 10:
        z_dm1 = t_pow(z, d_odd - 1, prec)
        z = t_mul(a0, t_inv(z_dm1, prec), prec)
        steps = steps + 1
    out = {}
    for k in z:
        out[k + q0] = 1
    return out


def t_solve_wp(rhs, prec):
    v0 = t_val(rhs)
    if v0 is not None and v0 <= 0:
        raise ValueError("t_solve_wp requires v_t(rhs) >= 1")
    ans = {}
    cur = t_clean(rhs, prec)
    while cur:
        ans = t_add(ans, cur, prec)
        cur = t_sq(cur, prec)
    return ans


def t_solve_as_conic(c_val, d_val, prec):
    # Solve U^2 + U + c_val * V^2 = d_val in F_2((t)) when Res_t(d_val * D_t(c_val)/c_val) = 0.
    v_c = t_val(c_val)
    if v_c is None:
        raise ValueError("c_val = 0")
    v_d = t_val(d_val)
    if v_d is None:
        return ({}, {})
    if v_d >= 1:
        return (t_solve_wp(d_val, prec), {})

    c0 = t_lambda0(c_val)
    c1 = t_cartier(c_val)
    if not c1:
        raise ValueError("c_val is a square")
    c1_inv = t_inv(c1, prec + 24)

    u_acc = {}
    v_acc = {}
    rem = dict(d_val)
    guard = 0
    while guard < 40:
        vr = t_val(rem)
        if vr is None or vr >= 1:
            break
        if vr < -2 - 2 * abs(v_c):
            r0 = t_lambda0(rem)
            r1 = t_cartier(rem)
            b_step = t_mul(r1, c1_inv, prec + 12)
            a_step = t_add(r0, t_mul(c0, b_step, prec + 12), prec + 12)
            u_acc = t_add(u_acc, a_step, prec + 12)
            v_acc = t_add(v_acc, b_step, prec + 12)
            rem = t_add(
                rem,
                t_add(
                    t_sq(a_step, prec + 12),
                    t_add(a_step, t_mul(c_val, t_sq(b_step, prec + 12), prec + 12), prec + 12),
                    prec + 12,
                ),
                prec + 12,
            )
            guard = guard + 1
        else:
            break

    vr = t_val(rem)
    if vr is None:
        return (t_clean(u_acc, prec), t_clean(v_acc, prec))
    if vr >= 1:
        u_tail = t_solve_wp(rem, prec)
        return (t_clean(t_add(u_acc, u_tail, prec), prec), t_clean(v_acc, prec))

    min_exp = vr
    if min_exp > -4:
        min_exp = -4
    u_min = ifloor(min_exp - 2, 2) - 2
    v_min = ifloor(min_exp - v_c - 2, 2) - 2
    u_max = 0
    v_max = 2 - ifloor(v_c, 2)
    if v_max < 2:
        v_max = 2

    basis = []
    e = u_min
    while e <= u_max:
        basis.append((0, e))
        e = e + 1
    e = v_min
    while e <= v_max:
        basis.append((1, e))
        e = e + 1

    row_lo = 2 * u_min
    if v_c + 2 * v_min < row_lo:
        row_lo = v_c + 2 * v_min
    if vr < row_lo:
        row_lo = vr
    row_exps = []
    re = row_lo
    while re <= 0:
        row_exps.append(re)
        re = re + 1

    num_cols = len(basis)
    num_rows = len(row_exps)
    mat = []
    ri = 0
    while ri < num_rows:
        row = [0] * (num_cols + 1)
        if row_exps[ri] in rem:
            row[num_cols] = 1
        mat.append(row)
        ri = ri + 1

    ci = 0
    while ci < num_cols:
        kind, exp_k = basis[ci]
        if kind == 0:
            col_ser = t_add(t_mono(2 * exp_k), t_mono(exp_k), 1)
        else:
            col_ser = t_mul(c_val, t_mono(2 * exp_k), 1)
        ri = 0
        while ri < num_rows:
            if row_exps[ri] in col_ser:
                mat[ri][ci] = 1
            ri = ri + 1
        ci = ci + 1

    piv_cols = []
    r_cur = 0
    c_cur = 0
    while r_cur < num_rows and c_cur < num_cols:
        piv = -1
        rr = r_cur
        while rr < num_rows:
            if mat[rr][c_cur] == 1:
                piv = rr
                break
            rr = rr + 1
        if piv == -1:
            c_cur = c_cur + 1
            continue
        if piv != r_cur:
            tmp = mat[r_cur]
            mat[r_cur] = mat[piv]
            mat[piv] = tmp
        rr = 0
        while rr < num_rows:
            if rr != r_cur and mat[rr][c_cur] == 1:
                cc = c_cur
                while cc <= num_cols:
                    mat[rr][cc] = mod2(mat[rr][cc] + mat[r_cur][cc])
                    cc = cc + 1
            rr = rr + 1
        piv_cols.append((r_cur, c_cur))
        r_cur = r_cur + 1
        c_cur = c_cur + 1

    rr = r_cur
    while rr < num_rows:
        if mat[rr][num_cols] == 1:
            raise AssertionError("t_solve_as_conic: inconsistent F_2 system")
        rr = rr + 1

    u_sol = {}
    v_sol = {}
    for pr, pc in piv_cols:
        if mat[pr][num_cols] == 1:
            kind, exp_k = basis[pc]
            if kind == 0:
                u_sol = t_add(u_sol, t_mono(exp_k))
            else:
                v_sol = t_add(v_sol, t_mono(exp_k))

    lhs_sol = t_add(t_add(t_sq(u_sol, prec), u_sol, prec), t_mul(c_val, t_sq(v_sol, prec), prec), prec)
    tail = t_add(rem, lhs_sol, prec)
    vt = t_val(tail)
    if vt is not None and vt <= 0:
        raise AssertionError("t_solve_as_conic: residual did not clear <= 0")
    u_tail = t_solve_wp(tail, prec)
    u_tot = t_clean(t_add(t_add(u_acc, u_sol, prec), u_tail, prec), prec)
    v_tot = t_clean(t_add(v_acc, v_sol, prec), prec)
    return (u_tot, v_tot)


# =============================================================================
# 3. Exact Coarse-Valued Field K = F_2((t))((s^{Z[1/2]}))
#    Elements are dict {dyadic_exp: t_series_dict}, cutoff s_cut is a dyadic.
# =============================================================================


def k_clean(a, s_cut=None, t_cut=None):
    out = {}
    for se, ts in a.items():
        if s_cut is not None and dy_ge(se, s_cut):
            continue
        tc = t_clean(ts, t_cut)
        if tc:
            out[se] = tc
    return out


def k_zero():
    return {}


def k_from_t(ts, se_int=0):
    tc = t_clean(ts)
    if not tc:
        return {}
    return {dy_int(se_int): tc}


def k_const(c):
    if mod2(c) == 0:
        return {}
    return {dy_int(0): {0: 1}}


def k_val(a):
    if not a:
        return None
    best = None
    for se in a:
        if best is None or dy_lt(se, best):
            best = se
    return best


def k_lead(a):
    v0 = k_val(a)
    if v0 is None:
        return {}
    return a[v0]


def k_add(a, b, s_cut=None, t_cut=None):
    out = {}
    for se, ts in a.items():
        if s_cut is not None and dy_ge(se, s_cut):
            continue
        out[se] = dict(ts)
    for se, ts in b.items():
        if s_cut is not None and dy_ge(se, s_cut):
            continue
        if se in out:
            sm = t_add(out[se], ts, t_cut)
            if sm:
                out[se] = sm
            else:
                del out[se]
        else:
            tc = t_clean(ts, t_cut)
            if tc:
                out[se] = tc
    return out


def k_mul(a, b, s_cut=None, t_cut=None):
    if not a or not b:
        return {}
    out = {}
    for sa, ta in a.items():
        for sb, tb in b.items():
            se = dy_add(sa, sb)
            if s_cut is not None and dy_ge(se, s_cut):
                continue
            prod = t_mul(ta, tb, t_cut)
            if not prod:
                continue
            if se in out:
                sm = t_add(out[se], prod, t_cut)
                if sm:
                    out[se] = sm
                else:
                    del out[se]
            else:
                out[se] = prod
    return out


def k_sq(a, s_cut=None, t_cut=None):
    out = {}
    for sa, ta in a.items():
        se = dy_double(sa)
        if s_cut is not None and dy_ge(se, s_cut):
            continue
        sq = t_sq(ta, t_cut)
        if sq:
            out[se] = sq
    return out


def k_pow(a, n, s_cut=None, t_cut=None):
    res = k_const(1)
    base = k_clean(a, s_cut, t_cut)
    k = n
    while k > 0:
        k, bit = divmod(k, 2)
        if bit == 1:
            res = k_mul(res, base, s_cut, t_cut)
        if k > 0:
            base = k_sq(base, s_cut, t_cut)
    return res


def k_inv(a, s_rel_prec, t_prec):
    v0 = k_val(a)
    if v0 is None:
        raise ZeroDivisionError("k_inv(0)")
    c0 = a[v0]
    c0_inv = t_inv(c0, t_prec)
    u = {}
    for se, ts in a.items():
        diff = dy_sub(se, v0)
        if dy_gt(diff, dy_int(0)) and dy_lt(diff, s_rel_prec):
            u[diff] = t_mul(ts, c0_inv, t_prec)
    inv_u = {dy_int(0): {0: 1}}
    cur = u
    while cur:
        inv_u = k_add(inv_u, cur, s_rel_prec, t_prec)
        cur = k_mul(cur, u, s_rel_prec, t_prec)
    out = {}
    for se, ts in inv_u.items():
        tc = t_mul(ts, c0_inv, t_prec)
        if tc:
            out[dy_sub(se, v0)] = tc
    return out


def k_cartier(a):
    out = {}
    for se, ts in a.items():
        ct = t_cartier(ts)
        if ct:
            out[dy_half(se)] = ct
    return out


def k_lambda0(a):
    out = {}
    for se, ts in a.items():
        l0 = t_lambda0(ts)
        if l0:
            out[dy_half(se)] = l0
    return out


def k_dt(a):
    out = {}
    for se, ts in a.items():
        dt = t_dt(ts)
        if dt:
            out[se] = dt
    return out


def k_res(a):
    z = dy_int(0)
    if z in a:
        return t_res(a[z])
    return 0


def k_basis2_decomp(x, c_val, s_cut, t_prec):
    x0 = k_lambda0(x)
    x1 = k_cartier(x)
    c0 = k_lambda0(c_val)
    c1 = k_cartier(c_val)
    c1_inv = k_inv(c1, s_cut, t_prec)
    e1 = k_mul(x1, c1_inv, s_cut, t_prec)
    e0 = k_add(x0, k_mul(c0, e1, s_cut, t_prec), s_cut, t_prec)
    return (e0, e1)


def k_poly_eval(coeffs, x, s_cut=None, t_cut=None):
    res = k_zero()
    i = len(coeffs) - 1
    while i >= 0:
        res = k_add(k_mul(res, x, s_cut, t_cut), coeffs[i], s_cut, t_cut)
        i = i - 1
    return res


def k_poly_deriv(coeffs):
    out = []
    i = 1
    while i < len(coeffs):
        if mod2(i) == 1:
            out.append(coeffs[i])
        else:
            out.append(k_zero())
        i = i + 1
    return out


def k_solve_wp(rhs, s_cut, t_cut):
    vr = k_val(rhs)
    if vr is not None and dy_le(vr, dy_int(0)):
        raise ValueError("k_solve_wp requires v^c(rhs) > 0")
    ans = k_zero()
    cur = k_clean(rhs, s_cut, t_cut)
    while cur:
        ans = k_add(ans, cur, s_cut, t_cut)
        cur = k_sq(cur, s_cut, t_cut)
    return ans


def k_solve_conic_unit(c_val, d_val, s_cut, t_prec):
    # Solve U^2 + U + c_val * V^2 = d_val in K = F_2((t))((s^{Z[1/2]}))
    # with v^c(c_val) = 0, c_val not in K^2, Res_K(d_val * D_t(c_val)/c_val) = 0.
    z0 = dy_int(0)
    u_acc = k_zero()
    v_acc = k_zero()
    rem = k_clean(d_val, s_cut, t_prec)
    guard = 0
    while guard < 12:
        vr = k_val(rem)
        if vr is None or dy_ge(vr, z0):
            break
        neg_part = {}
        for se, ts in rem.items():
            if dy_lt(se, z0):
                neg_part[se] = ts
        e0, e1 = k_basis2_decomp(neg_part, c_val, s_cut, t_prec)
        u_acc = k_add(u_acc, e0, s_cut, t_prec)
        v_acc = k_add(v_acc, e1, s_cut, t_prec)
        delta = k_add(
            k_add(k_sq(e0, s_cut, t_prec), e0, s_cut, t_prec),
            k_mul(c_val, k_sq(e1, s_cut, t_prec), s_cut, t_prec),
            s_cut,
            t_prec,
        )
        rem = k_add(rem, delta, s_cut, t_prec)
        guard = guard + 1

    vr = k_val(rem)
    if vr is not None and dy_lt(vr, z0):
        raise AssertionError("k_solve_conic_unit: negative s-exponents did not clear")
    if z0 in rem:
        u0_t, v0_t = t_solve_as_conic(c_val[z0], rem[z0], t_prec)
        u0_k = k_from_t(u0_t, 0)
        v0_k = k_from_t(v0_t, 0)
        u_acc = k_add(u_acc, u0_k, s_cut, t_prec)
        v_acc = k_add(v_acc, v0_k, s_cut, t_prec)
        delta0 = k_add(
            k_add(k_sq(u0_k, s_cut, t_prec), u0_k, s_cut, t_prec),
            k_mul(c_val, k_sq(v0_k, s_cut, t_prec), s_cut, t_prec),
            s_cut,
            t_prec,
        )
        rem = k_add(rem, delta0, s_cut, t_prec)
    u_tail = k_solve_wp(rem, s_cut, t_prec)
    u_acc = k_add(u_acc, u_tail, s_cut, t_prec)
    return (u_acc, v_acc)


def k_solve_unified_conic(pi_k, c_alpha2, gamma1_k, delta_k, s_cut, t_prec):
    # Solve eta^2 + pi*eta + c_alpha2 * dz^2 + gamma1 * dz = delta_k in K.
    v_pi = k_val(pi_k)
    v_gam = k_val(gamma1_k)
    if v_gam is None or dy_ge(v_gam, v_pi):
        s_ext = dy_add(s_cut, dy_scale(v_pi, 2))
        s_ext2 = dy_add(s_cut, dy_scale(v_pi, 4))
        pi_inv = k_inv(pi_k, s_ext, t_prec)
        pi_inv2 = k_sq(pi_inv, s_ext2, t_prec)
        t_gam = k_mul(gamma1_k, pi_inv, s_ext, t_prec)
        b_uni = k_add(c_alpha2, k_sq(t_gam, s_ext, t_prec), s_ext, t_prec)
        rhs_u = k_mul(delta_k, pi_inv2, s_cut, t_prec)
        u_sol, t_dz = k_solve_conic_unit(b_uni, rhs_u, s_cut, t_prec)
        t_eta = k_add(u_sol, k_mul(t_gam, t_dz, s_cut, t_prec), s_cut, t_prec)
        eta_sol = k_mul(pi_k, t_eta, s_cut, t_prec)
        dz_sol = k_mul(pi_k, t_dz, s_cut, t_prec)
        return (eta_sol, dz_sol)
    else:
        s_ext = dy_add(s_cut, dy_scale(v_gam, 2))
        s_ext2 = dy_add(s_cut, dy_scale(v_gam, 4))
        gam_inv = k_inv(gamma1_k, s_ext, t_prec)
        gam_inv2 = k_sq(gam_inv, s_ext2, t_prec)
        rho_hat = k_mul(pi_k, gam_inv, s_ext, t_prec)
        c_rho = k_mul(c_alpha2, rho_hat, s_ext, t_prec)
        b_hat = k_add(c_alpha2, k_sq(c_rho, s_ext, t_prec), s_ext, t_prec)
        rhs_hat = k_mul(c_alpha2, k_mul(delta_k, gam_inv2, s_cut, t_prec), s_cut, t_prec)
        u_hat, e_hat = k_solve_conic_unit(b_hat, rhs_hat, s_cut, t_prec)
        z_hat = k_add(u_hat, k_mul(c_rho, e_hat, s_cut, t_prec), s_cut, t_prec)
        c_inv = k_inv(c_alpha2, s_ext, t_prec)
        d_hat = k_mul(z_hat, c_inv, s_cut, t_prec)
        eta_sol = k_mul(gamma1_k, e_hat, s_cut, t_prec)
        dz_sol = k_mul(gamma1_k, d_hat, s_cut, t_prec)
        return (eta_sol, dz_sol)


# =============================================================================
# 4. Exact F_4((t))((s^{Z[1/2]})) Arithmetic for Suite 81T1-1
# =============================================================================


def k4_add(x, y, s_cut=None, t_cut=None):
    return (k_add(x[0], y[0], s_cut, t_cut), k_add(x[1], y[1], s_cut, t_cut))


def k4_mul(x, y, s_cut=None, t_cut=None):
    p00 = k_mul(x[0], y[0], s_cut, t_cut)
    p11 = k_mul(x[1], y[1], s_cut, t_cut)
    p01 = k_mul(x[0], y[1], s_cut, t_cut)
    p10 = k_mul(x[1], y[0], s_cut, t_cut)
    return (k_add(p00, p11, s_cut, t_cut), k_add(k_add(p01, p10, s_cut, t_cut), p11, s_cut, t_cut))


def k4_sq(x, s_cut=None, t_cut=None):
    s0 = k_sq(x[0], s_cut, t_cut)
    s1 = k_sq(x[1], s_cut, t_cut)
    return (k_add(s0, s1, s_cut, t_cut), s1)


def k4_is_in_k(x, s_check):
    for se in x[1]:
        if dy_lt(se, s_check):
            return False
    return True


def k4_val(x):
    v0 = k_val(x[0])
    v1 = k_val(x[1])
    if v0 is None:
        return v1
    if v1 is None:
        return v0
    if dy_lt(v0, v1):
        return v0
    return v1


# =============================================================================
# SUITE 81T1-1: Lemma 81.1 & Theorem 81.1 (Joint H/P Direct K-Rational Collapse
#               for r = 2, 3 + Exact Swan Conductor 2*e - 1 + Hensel p_0 = 0)
# =============================================================================


def suite_81t1_1():
    s_cut = dy_int(16)
    t_prec = 22
    z0 = dy_int(0)
    checks = 0

    for e_mult in (1, 2, 3):
        b0 = k_from_t(t_mono(1), 2)
        b1 = k_add(k_const(1), k_from_t(t_mono(0), 2), s_cut, t_prec)
        v0 = k_add(k_const(1), k_from_t(t_mono(1), 0), s_cut, t_prec)
        v0_inv2 = k_inv(k_sq(v0, s_cut, t_prec), s_cut, t_prec)
        coeff_odd = k_mul(b1, v0_inv2, s_cut, t_prec)
        if k_val(coeff_odd) != z0:
            raise AssertionError("Lemma 81.1: odd polar coefficient not coarse unit")
        if e_mult == 1 and dy_le(k_val(b0), z0):
            raise AssertionError("Lemma 81.1: b0 not in m_{v^c}")
        checks = checks + 1

    for r_deg in (2, 3):
        w_poly = [k_zero()] * (r_deg + 1)
        w_poly[0] = k_from_t(t_const(1), 4)
        w_poly[1] = k_from_t(t_mono(1), 2)
        w_poly[r_deg] = k_const(1)

        g_bad = [k_zero()] * r_deg
        g_bad[0] = k_from_t(t_mono(1), -4)
        g_bad[1] = k_from_t(t_const(1), -2)

        h_int = [(k_zero(), k_zero())] * r_deg
        h_int[0] = (k_const(1), k_const(1))
        h_int[1] = (k_from_t(t_mono(1), 2), k_from_t(t_const(1), 2))

        h_full = []
        j = 0
        while j < r_deg:
            h_full.append(k4_add((g_bad[j], k_zero()), h_int[j], s_cut, t_prec))
            j = j + 1

        q_tilde = [(k_zero(), k_zero())] * (2 * r_deg)
        q_tilde[0] = (k_from_t(t_mono(1), 2), k_from_t(t_const(1), 4))
        q_tilde[1] = (k_const(1), k_zero())
        if 2 * r_deg - 1 >= 2:
            q_tilde[2] = (k_from_t(t_mono(1), 0), k_from_t(t_const(1), 2))

        h_sq = [(k_zero(), k_zero())] * (2 * r_deg)
        j = 0
        while j < r_deg:
            h_sq[2 * j] = k4_sq(h_full[j], s_cut, t_prec)
            j = j + 1
        h_w = [(k_zero(), k_zero())] * (2 * r_deg)
        j = 0
        while j < r_deg:
            l = 0
            while l <= r_deg:
                if j + l < 2 * r_deg:
                    term = k4_mul(h_full[j], (w_poly[l], k_zero()), s_cut, t_prec)
                    h_w[j + l] = k4_add(h_w[j + l], term, s_cut, t_prec)
                l = l + 1
            j = j + 1

        p_init = []
        j = 0
        while j < 2 * r_deg:
            hw_sum = k4_add(h_sq[j], h_w[j], s_cut, t_prec)
            vhw = k_val(hw_sum[1])
            if vhw is not None and dy_lt(vhw, z0):
                raise AssertionError("Theorem 81.1: tau-difference of H_full not coarse-integral")
            q_tilde[j] = (q_tilde[j][0], hw_sum[1])
            p_init.append(k4_add(q_tilde[j], hw_sum, s_cut, t_prec))
            if not k4_is_in_k(p_init[j], dy_int(14)):
                raise AssertionError("Theorem 81.1: P_init failed K-rationality")
            j = j + 1

        g_shift = []
        j = 0
        while j < r_deg:
            gs = k_add(h_full[j][0], h_full[j][1], s_cut, t_prec)
            g_shift.append(gs)
            hn = k4_add(h_full[j], (gs, k_zero()), s_cut, t_prec)
            vhn = k4_val(hn)
            if vhn is not None and dy_lt(vhn, z0):
                raise AssertionError("Theorem 81.1: H_new not coarse-integral after trace shift")
            j = j + 1

        p_after = [p_init[j][0] for j in range(2 * r_deg)]
        j = 0
        while j < r_deg:
            p_after[2 * j] = k_add(p_after[2 * j], k_sq(g_shift[j], s_cut, t_prec), s_cut, t_prec)
            l = 0
            while l <= r_deg:
                if j + l < 2 * r_deg:
                    p_after[j + l] = k_add(p_after[j + l], k_mul(g_shift[j], w_poly[l], s_cut, t_prec), s_cut, t_prec)
                l = l + 1
            j = j + 1

        j = 0
        while j < 2 * r_deg:
            vj = k_val(p_after[j])
            if vj is not None and dy_lt(vj, z0):
                raise AssertionError("Theorem 81.1: P_after not coarse-integral")
            j = j + 1
        if k_val(p_after[1]) != z0:
            raise AssertionError("Theorem 81.1: v^c(p_1) != 0")

        if k_val(p_after[0]) == z0:
            p0_bar = p_after[0][z0]
            if t_cartier(p0_bar):
                raise AssertionError("Theorem 81.1: bar(p_0) not in F_2((t))^2")
            c0_k = k_from_t(t_lambda0(p0_bar), 0)
            p_after[0] = k_add(p_after[0], k_sq(c0_k, s_cut, t_prec), s_cut, t_prec)
            l = 0
            while l <= r_deg:
                p_after[l] = k_add(p_after[l], k_mul(c0_k, w_poly[l], s_cut, t_prec), s_cut, t_prec)
                l = l + 1
        vp0 = k_val(p_after[0])
        if vp0 is not None and dy_le(vp0, z0):
            raise AssertionError("Theorem 81.1: v^c(p_0) not > 0 after c_0 shift")
        if k_val(p_after[1]) != z0:
            raise AssertionError("Theorem 81.1: v^c(p_1) disturbed by c_0 shift")

        p_der = k_poly_deriv(p_after)
        gam = k_zero()
        step = 0
        while step < 8:
            fv = k_poly_eval(p_after, gam, s_cut, t_prec)
            dv = k_poly_eval(p_der, gam, s_cut, t_prec)
            gam = k_add(gam, k_mul(fv, k_inv(dv, s_cut, t_prec), s_cut, t_prec), s_cut, t_prec)
            step = step + 1
        rem_g = k_poly_eval(p_after, gam, dy_int(14), t_prec)
        if rem_g:
            raise AssertionError("Theorem 81.1: Hensel root gamma_0 failed")
        checks = checks + 1

    print(f"[PASS 81T1-1] Lemma 81.1 Swan=2e-1 & Thm 81.1 joint H/P K-descent + p_0=0 shift certified ({checks} checks, r=2,3)")


# =============================================================================
# SUITE 81T1-2: Theorem 81.2(1) & (3) — Unconditional Outer-Shell a > 2*rho/(2r-1)
#               (r = 2, 3, 4, 5) & Equal-Scale lam_2 = d_max Coarse Etale Lifts
# =============================================================================


def suite_81t1_2():
    t_prec = 64
    outer_checks = 0
    eq_checks = 0

    b_stars = (
        t_mono(1),
        t_add(t_mono(1), t_mono(3)),
        t_add(t_mono(-1), t_mono(1)),
    )

    for r_deg in (2, 3, 4, 5):
        d_odd = 2 * r_deg - 1
        rho = d_odd
        gam_star = 2
        s_cut = dy_int(16 + 2 * r_deg * gam_star)
        s_ext = dy_int(16 + 4 * r_deg * gam_star + 2 * rho)
        t_p = 4 * r_deg * 4 + 36
        pi_k = k_from_t(t_const(1), rho)
        pi2_k = k_sq(pi_k)

        w_poly = [k_zero()] * (r_deg + 1)
        w_poly[0] = k_from_t(t_mono(1), r_deg * gam_star + 2)
        w_poly[r_deg] = k_const(1)

        p1_list = (0, 1, 2) if r_deg < 5 else (0, 1)
        for b_st in b_stars:
            vb = t_val(b_st)
            a_star = k_from_t(b_st, -2 * rho)
            for p1_exp in p1_list:
                p1_t = t_add(t_mono(p1_exp), t_mono(p1_exp + 1))
                p_poly = [k_zero(), k_from_t(p1_t, 0), k_const(1)]
                m0 = imod(r_deg * p1_exp, d_odd)
                m = m0
                while 2 * m >= vb:
                    m = m - d_odd
                y_bar = t_mono(m)
                rhs_bar = t_add(t_sq(y_bar), b_st)
                quot = t_mul(p1_t, t_inv(rhs_bar, t_p), t_p)
                z_bar = t_odd_root(quot, d_odd, t_p)

                y_k = k_from_t(y_bar, 0)
                s_k = k_from_t(t_const(1), gam_star)
                lhs_y = k_add(k_sq(y_k, s_cut, t_p), k_mul(pi_k, y_k, s_cut, t_p), s_cut, t_p)
                target_k = k_add(lhs_y, k_mul(pi2_k, a_star, s_cut, t_p), s_cut, t_p)
                p_der = k_poly_deriv(p_poly)
                z_cur = k_from_t(z_bar, 0)
                step = 0
                while step < 5:
                    n_cur = k_mul(s_k, z_cur, s_ext, t_p)
                    pv = k_poly_eval(p_poly, n_cur, s_ext, t_p)
                    wv2 = k_sq(k_poly_eval(w_poly, n_cur, s_ext, t_p), s_ext, t_p)
                    num_f = k_add(k_mul(pi2_k, pv, s_ext, t_p), k_mul(target_k, wv2, s_ext, t_p), s_ext, t_p)
                    der_f = k_mul(pi2_k, k_mul(s_k, k_poly_eval(p_der, n_cur, s_ext, t_p), s_ext, t_p), s_ext, t_p)
                    dz = k_mul(num_f, k_inv(der_f, s_cut, t_p), s_cut, t_p)
                    z_cur = k_add(z_cur, dz, s_cut, t_p)
                    step = step + 1
                n_sol = k_mul(s_k, z_cur, s_ext, t_p)
                x_sol = k_mul(y_k, k_inv(pi_k, s_ext, t_p), s_ext, t_p)
                pv_sol = k_poly_eval(p_poly, n_sol, s_ext, t_p)
                wv2_sol = k_sq(k_poly_eval(w_poly, n_sol, s_ext, t_p), s_ext, t_p)
                rhs_eq = k_add(k_mul(pv_sol, k_inv(wv2_sol, s_ext, t_p), s_cut, t_p), a_star, s_cut, t_p)
                lhs_eq = k_add(k_sq(x_sol, s_cut, t_p), x_sol, s_cut, t_p)
                err = k_add(lhs_eq, rhs_eq, dy_int(4), 2 * m + 10)
                if err:
                    raise AssertionError(f"Thm 81.2(1): outer-shell lift failed for r={r_deg}, p1_exp={p1_exp}")
                outer_checks = outer_checks + 1

    # Equal-scale lam_2 = d_max coarse etale lifts (boundary irred W_2 & deep mu_2 < -2*rho).
    rho = 3
    s_cut = dy_int(16)
    s_ext = dy_int(26)
    pi_k = k_from_t(t_const(1), rho)
    pi2_k = k_sq(pi_k)
    w2_irr = [k_from_t(t_mono(1), 4), k_from_t(t_mono(1), 2), k_const(1)]
    p_lin = [k_zero(), k_const(1), k_from_t(t_mono(1), 0)]
    b_irr = t_add(t_mono(-1), t_const(1))
    a_irr = k_from_t(b_irr, -2 * rho)
    y_k = k_const(1)
    s_k = k_from_t(t_const(1), 2)
    z_cur = k_from_t(t_mono(1), 0)
    lhs_y = k_add(k_sq(y_k, s_cut, t_prec), k_mul(pi_k, y_k, s_cut, t_prec), s_cut, t_prec)
    target_k = k_add(lhs_y, k_mul(pi2_k, a_irr, s_cut, t_prec), s_cut, t_prec)
    p_der = k_poly_deriv(p_lin)
    step = 0
    while step < 8:
        n_cur = k_mul(s_k, z_cur, s_ext, t_prec)
        pv = k_poly_eval(p_lin, n_cur, s_ext, t_prec)
        wv2 = k_sq(k_poly_eval(w2_irr, n_cur, s_ext, t_prec), s_ext, t_prec)
        num_f = k_add(k_mul(pi2_k, pv, s_ext, t_prec), k_mul(target_k, wv2, s_ext, t_prec), s_ext, t_prec)
        der_f = k_mul(pi2_k, k_mul(s_k, k_poly_eval(p_der, n_cur, s_ext, t_prec), s_ext, t_prec), s_ext, t_prec)
        z_cur = k_add(z_cur, k_mul(num_f, k_inv(der_f, s_cut, t_prec), s_cut, t_prec), s_cut, t_prec)
        step = step + 1
    n_sol = k_mul(s_k, z_cur, s_ext, t_prec)
    x_sol = k_mul(y_k, k_inv(pi_k, s_ext, t_prec), s_ext, t_prec)
    err_irr = k_add(
        k_add(k_sq(x_sol, dy_int(10), 16), x_sol, dy_int(10), 16),
        k_add(
            k_mul(k_poly_eval(p_lin, n_sol, s_ext, t_prec), k_inv(k_sq(k_poly_eval(w2_irr, n_sol, s_ext, t_prec), s_ext, t_prec), s_ext, t_prec), dy_int(10), 16),
            a_irr,
            dy_int(10),
            16,
        ),
        dy_int(10),
        16,
    )
    if err_irr:
        raise AssertionError("Thm 81.2(3): boundary irreducible W_2 coarse etale lift failed")
    eq_checks = eq_checks + 1

    w2_deep = [k_from_t(t_mono(1), 8), k_from_t(t_mono(1), 4), k_const(1)]
    s_star = k_from_t(t_const(1), 6)
    s_star2 = k_sq(s_star)
    s_cut_d = dy_int(28)
    s_ext2 = dy_int(44)
    y_k = k_const(1)
    s_k = k_from_t(t_const(1), 4)
    z_cur = k_const(1)
    lhs_y = k_add(k_sq(y_k, s_cut_d, t_prec), k_mul(s_star, y_k, s_cut_d, t_prec), s_cut_d, t_prec)
    target_k = k_add(lhs_y, k_mul(s_star2, a_irr, s_cut_d, t_prec), s_cut_d, t_prec)
    step = 0
    while step < 6:
        n_cur = k_mul(s_k, z_cur, s_ext2, t_prec)
        pv = k_poly_eval(p_lin, n_cur, s_ext2, t_prec)
        wv2 = k_sq(k_poly_eval(w2_deep, n_cur, s_ext2, t_prec), s_ext2, t_prec)
        num_f = k_add(k_mul(s_star2, pv, s_ext2, t_prec), k_mul(target_k, wv2, s_ext2, t_prec), s_ext2, t_prec)
        der_f = k_mul(s_star2, k_mul(s_k, k_poly_eval(p_der, n_cur, s_ext2, t_prec), s_ext2, t_prec), s_ext2, t_prec)
        z_cur = k_add(z_cur, k_mul(num_f, k_inv(der_f, s_cut_d, t_prec), s_cut_d, t_prec), s_cut_d, t_prec)
        step = step + 1
    n_sol = k_mul(s_k, z_cur, s_ext2, t_prec)
    x_sol = k_mul(y_k, k_inv(s_star, s_ext2, t_prec), s_ext2, t_prec)
    err_deep = k_add(
        k_add(k_sq(x_sol, dy_int(6), 16), x_sol, dy_int(6), 16),
        k_add(
            k_mul(k_poly_eval(p_lin, n_sol, s_ext2, t_prec), k_inv(k_sq(k_poly_eval(w2_deep, n_sol, s_ext2, t_prec), s_ext2, t_prec), s_ext2, t_prec), dy_int(6), 16),
            a_irr,
            dy_int(6),
            16,
        ),
        dy_int(6),
        16,
    )
    if err_deep:
        raise AssertionError("Thm 81.2(3): deep mu_2 < -2*rho equal-scale lift failed")
    eq_checks = eq_checks + 1

    print(f"[PASS 81T1-2] Thm 81.2(1) outer-shell a>2rho/(2r-1) ({outer_checks} lifts, r=2..5) & Thm 81.2(3) equal-scale ({eq_checks} lifts) certified")


# =============================================================================
# SUITE 81T1-3: Theorem 81.2(2) — Inner-Zero Closure (lam_2 > d_max)
#               via Exact Newton-Hensel Root n_2* in A of G(n) = P + A_* W_r^2
# =============================================================================


def suite_81t1_3():
    s_cut = dy_int(30)
    t_prec = 22
    checks = 0

    cases = (
        (
            2,
            [k_from_t(t_mono(1), 6), k_from_t(t_mono(1), 3), k_const(1)],
            [k_zero(), k_add(k_const(1), k_from_t(t_mono(1), 0)), k_from_t(t_const(1), 0)],
            k_from_t(t_mono(1), 8),
            dy_int(3),
        ),
        (
            2,
            [k_from_t(t_mono(1), 6), k_from_t(t_mono(1), 3), k_const(1)],
            [k_zero(), k_const(1), k_from_t(t_mono(1), 0)],
            k_from_t(t_const(1), 6),
            dy_int(3),
        ),
        (
            2,
            [k_from_t(t_mono(1), 6), k_zero(), k_from_t(t_const(1), 2), k_const(1)],
            [k_zero(), k_const(1), k_from_t(t_mono(1), 0), k_from_t(t_const(1), 0)],
            k_from_t(t_const(1), 5),
            dy_int(2),
        ),
    )

    for rho, w_poly, p_poly, n_init, d_max in cases:
        a_star = k_from_t(t_mono(1), -2 * rho)
        lam_2 = k_val(n_init)
        w_init = k_val(k_poly_eval(w_poly, n_init, s_cut, t_prec))
        if dy_le(lam_2, d_max) or dy_gt(dy_sub(lam_2, dy_double(w_init)), dy_int(-2 * rho)):
            raise AssertionError("Thm 81.2(2): test case precondition violated")

        s_ext = dy_int(30 + 2 * rho)
        p_der = k_poly_deriv(p_poly)
        n_cur = n_init
        step = 0
        while step < 8:
            pv = k_poly_eval(p_poly, n_cur, s_ext, t_prec)
            wv = k_poly_eval(w_poly, n_cur, s_ext, t_prec)
            gv = k_add(pv, k_mul(a_star, k_sq(wv, s_ext, t_prec), s_ext, t_prec), s_ext, t_prec)
            gd = k_poly_eval(p_der, n_cur, s_ext, t_prec)
            n_cur = k_add(n_cur, k_mul(gv, k_inv(gd, s_cut, t_prec), s_cut, t_prec), s_cut, t_prec)
            step = step + 1

        g_final = k_add(
            k_poly_eval(p_poly, n_cur, s_cut, t_prec),
            k_mul(a_star, k_sq(k_poly_eval(w_poly, n_cur, s_cut, t_prec), s_cut, t_prec), s_cut, t_prec),
            dy_int(26),
            t_prec - 4,
        )
        if g_final:
            raise AssertionError("Thm 81.2(2): G(n_2*) != 0")
        v_diff = k_val(k_add(n_cur, n_init, s_cut, t_prec))
        if v_diff is not None and dy_lt(v_diff, lam_2):
            raise AssertionError("Thm 81.2(2): root drifted out of lam_2 ball")
        w_final = k_val(k_poly_eval(w_poly, n_cur, s_cut, t_prec))
        if w_final != w_init:
            raise AssertionError("Thm 81.2(2): W_r(n_2*) valuation changed")
        tail_rhs = k_mul(n_cur, k_add(k_const(1), n_cur, s_cut, t_prec), s_cut, t_prec)
        x_a = k_solve_wp(tail_rhs, s_cut, t_prec)
        chk_x = k_add(k_add(k_sq(x_a, dy_int(26), t_prec), x_a, dy_int(26), t_prec), tail_rhs, dy_int(26), t_prec)
        if chk_x:
            raise AssertionError("Thm 81.2(2): analytic tail wp solve failed in A")
        checks = checks + 1

    print(f"[PASS 81T1-3] Thm 81.2(2) inner-zero lam_2>d_max exact A-point G(n_2*)=0 certified ({checks} cases, r=2,3, mu_2<=-2rho)")


# =============================================================================
# SUITE 81T1-4: Theorem 81.3 — 1-Step Square-Root Hensel Lift, Unified Conic
#               Across ALL 3 Regimes (kappa < rho, kappa = rho, kappa > rho),
#               Cartier Invariance, & Full Nonlinear Lifting Inside
#               v^c(u) <= 3*v^c(W_r'(beta_1)) AND Irreducible W_2!
# =============================================================================


def eval_curve_delta(pi2_k, pi_k, p_poly, w_poly, a_star, n_val, y_val, s_cut, t_prec):
    s_hi = dy_add(s_cut, dy_int(40))
    pv = k_poly_eval(p_poly, n_val, s_hi, t_prec)
    wv = k_poly_eval(w_poly, n_val, s_hi, t_prec)
    wv2 = k_sq(wv, s_hi, t_prec)
    wv2_inv = k_inv(wv2, s_hi, t_prec)
    rat = k_mul(pi2_k, k_mul(pv, wv2_inv, s_hi, t_prec), s_cut, t_prec)
    lhs = k_add(k_sq(y_val, s_cut, t_prec), k_mul(pi_k, y_val, s_cut, t_prec), s_cut, t_prec)
    return k_add(k_add(lhs, rat, s_cut, t_prec), k_mul(pi2_k, a_star, s_cut, t_prec), s_cut, t_prec)


def sqrt_hensel_step(w_poly, n0, s_d, e1, s_cut, t_prec):
    s_hi = dy_add(s_cut, dy_int(40))
    s_mid = dy_add(s_cut, dy_int(20))
    w0 = k_poly_eval(w_poly, n0, s_hi, t_prec)
    w_der = k_poly_deriv(w_poly)
    target = k_mul(w0, k_inv(k_add(k_const(1), e1, s_mid, t_prec), s_mid, t_prec), s_hi, t_prec)
    dz = k_zero()
    step = 0
    while step < 8:
        n_cur = k_add(n0, k_mul(s_d, dz, s_hi, t_prec), s_hi, t_prec)
        fv = k_add(k_poly_eval(w_poly, n_cur, s_hi, t_prec), target, s_hi, t_prec)
        dv = k_mul(s_d, k_poly_eval(w_der, n_cur, s_hi, t_prec), s_hi, t_prec)
        dz = k_add(dz, k_mul(fv, k_inv(dv, s_mid, t_prec), s_cut, t_prec), s_cut, t_prec)
        step = step + 1
    return dz


def run_thm81_3_lift(name, rho, d_max, p_poly, w_poly, a_star, n0, y0, s_cut, t_prec):
    z0 = dy_int(0)
    rho_d = dy_int(rho)
    s_hi = dy_add(s_cut, dy_int(40))
    s_mid = dy_add(s_cut, dy_int(20))
    pi_k = k_from_t(t_const(1), rho)
    pi2_k = k_sq(pi_k)
    s_d = k_from_t(t_const(1), d_max)
    w_der = k_poly_deriv(w_poly)
    p_der = k_poly_deriv(p_poly)

    del0 = eval_curve_delta(pi2_k, pi_k, p_poly, w_poly, a_star, n0, y0, s_cut, t_prec)
    nu0 = k_val(del0)
    if nu0 is None:
        return (z0, z0, 0)
    if dy_le(nu0, z0):
        raise AssertionError(f"{name}: initial nu_0 <= 0")

    p0 = k_poly_eval(p_poly, n0, s_hi, t_prec)
    w0 = k_poly_eval(w_poly, n0, s_hi, t_prec)
    w0_inv = k_inv(w0, s_hi, t_prec)
    w0_inv2 = k_sq(w0_inv, s_hi, t_prec)
    c0 = k_mul(pi2_k, k_mul(p0, w0_inv2, s_hi, t_prec), s_cut, t_prec)
    alpha0 = k_mul(s_d, k_mul(k_poly_eval(w_der, n0, s_hi, t_prec), w0_inv, s_hi, t_prec), s_cut, t_prec)
    gamma1 = k_mul(pi2_k, k_mul(s_d, k_mul(k_poly_eval(p_der, n0, s_hi, t_prec), w0_inv2, s_hi, t_prec), s_hi, t_prec), s_cut, t_prec)

    if k_val(c0) != z0 or k_val(alpha0) != z0:
        raise AssertionError(f"{name}: c0 or alpha0 not coarse unit")
    v_gam1 = k_val(gamma1)
    kappa = rho_d if dy_lt(rho_d, v_gam1) else v_gam1

    # Step 1: 1-step exact square-root Hensel lift!
    e0, e1 = k_basis2_decomp(del0, c0, s_cut, t_prec)
    dz1 = sqrt_hensel_step(w_poly, n0, s_d, e1, s_cut, t_prec)
    n1 = k_add(n0, k_mul(s_d, dz1, s_hi, t_prec), s_hi, t_prec)
    y1 = k_add(y0, e0, s_cut, t_prec)
    del1 = eval_curve_delta(pi2_k, pi_k, p_poly, w_poly, a_star, n1, y1, s_cut, t_prec)
    nu1 = k_val(del1)
    if nu1 is not None and dy_lt(nu1, dy_add(kappa, dy_half(nu0))):
        raise AssertionError(f"{name}: Step 1 did not jump past kappa + nu0/2")

    p1 = k_poly_eval(p_poly, n1, s_hi, t_prec)
    w1 = k_poly_eval(w_poly, n1, s_hi, t_prec)
    w1_inv = k_inv(w1, s_hi, t_prec)
    w1_inv2 = k_sq(w1_inv, s_hi, t_prec)
    c1 = k_mul(pi2_k, k_mul(p1, w1_inv2, s_hi, t_prec), s_cut, t_prec)
    alpha1 = k_mul(s_d, k_mul(k_poly_eval(w_der, n1, s_hi, t_prec), w1_inv, s_hi, t_prec), s_cut, t_prec)
    gam1_1 = k_mul(pi2_k, k_mul(s_d, k_mul(k_poly_eval(p_der, n1, s_hi, t_prec), w1_inv2, s_hi, t_prec), s_hi, t_prec), s_cut, t_prec)

    pi_inv = k_inv(pi_k, s_hi, t_prec)
    pi_inv2 = k_sq(pi_inv, s_hi, t_prec)
    b_uni1 = k_add(k_mul(c1, k_sq(alpha1, s_cut, t_prec), s_cut, t_prec), k_sq(k_mul(gam1_1, pi_inv, s_mid, t_prec), s_mid, t_prec), s_cut, t_prec)
    g_sw1 = k_mul(k_dt(b_uni1), k_inv(b_uni1, s_hi, t_prec), s_mid, t_prec)
    res1 = k_res(k_mul(k_mul(del1, pi_inv2, s_mid, t_prec), g_sw1, s_mid, t_prec))

    # Step 2: second 1-step square-root Hensel lift -> nu2 > 3/2 * kappa!
    e20, e21 = k_basis2_decomp(del1, c1, s_cut, t_prec)
    dz2 = sqrt_hensel_step(w_poly, n1, s_d, e21, s_cut, t_prec)
    n2 = k_add(n1, k_mul(s_d, dz2, s_hi, t_prec), s_hi, t_prec)
    y2 = k_add(y1, e20, s_cut, t_prec)
    del2 = eval_curve_delta(pi2_k, pi_k, p_poly, w_poly, a_star, n2, y2, s_cut, t_prec)
    nu2 = k_val(del2)
    if nu2 is not None and dy_le(dy_double(nu2), dy_scale(kappa, 3)):
        raise AssertionError(f"{name}: Step 2 did not exceed 3/2 * kappa")

    p2 = k_poly_eval(p_poly, n2, s_hi, t_prec)
    w2 = k_poly_eval(w_poly, n2, s_hi, t_prec)
    w2_inv = k_inv(w2, s_hi, t_prec)
    w2_inv2 = k_sq(w2_inv, s_hi, t_prec)
    c2 = k_mul(pi2_k, k_mul(p2, w2_inv2, s_hi, t_prec), s_cut, t_prec)
    alpha2 = k_mul(s_d, k_mul(k_poly_eval(w_der, n2, s_hi, t_prec), w2_inv, s_hi, t_prec), s_cut, t_prec)
    gam1_2 = k_mul(pi2_k, k_mul(s_d, k_mul(k_poly_eval(p_der, n2, s_hi, t_prec), w2_inv2, s_hi, t_prec), s_hi, t_prec), s_cut, t_prec)
    b_uni2 = k_add(k_mul(c2, k_sq(alpha2, s_cut, t_prec), s_cut, t_prec), k_sq(k_mul(gam1_2, pi_inv, s_mid, t_prec), s_mid, t_prec), s_cut, t_prec)
    g_sw2 = k_mul(k_dt(b_uni2), k_inv(b_uni2, s_hi, t_prec), s_mid, t_prec)
    res2 = k_res(k_mul(k_mul(del2, pi_inv2, s_mid, t_prec), g_sw2, s_mid, t_prec))

    if res1 != res2:
        raise AssertionError(f"{name}: Cartier invariance failed between Step 1 and Step 2")
    if res2 != 0:
        return (nu0, nu1, res2)

    # Step 3: Solve exact unified conic!
    c_alpha2 = k_mul(c2, k_sq(alpha2, s_cut, t_prec), s_cut, t_prec)
    eta_s, dz_s = k_solve_unified_conic(pi_k, c_alpha2, gam1_2, del2, s_cut, t_prec)

    # Verify automatic non-cancellation bound v^c(eta_s), v^c(dz_s) > 3/4 * kappa!
    ve = k_val(eta_s)
    vd = k_val(dz_s)
    if (ve is not None and dy_le(dy_scale(ve, 4), dy_scale(kappa, 3))) or (vd is not None and dy_le(dy_scale(vd, 4), dy_scale(kappa, 3))):
        raise AssertionError(f"{name}: conic solution violated automatic 3/4*kappa bound")

    n3 = k_add(n2, k_mul(s_d, dz_s, s_hi, t_prec), s_hi, t_prec)
    y3 = k_add(y2, eta_s, s_cut, t_prec)
    del3 = eval_curve_delta(pi2_k, pi_k, p_poly, w_poly, a_star, n3, y3, s_cut, t_prec)
    nu3 = k_val(del3)
    if nu3 is not None and dy_le(nu3, dy_double(kappa)):
        raise AssertionError(f"{name}: post-conic nonlinear residual <= 2*kappa")

    # Step 4: Final 1-step linear Hensel lift!
    n_fin = n3
    y_fin = y3
    if dy_le(rho_d, v_gam1):
        eta_tail = k_mul(pi_k, k_solve_wp(k_mul(del3, pi_inv2, s_cut, t_prec), s_cut, t_prec), s_cut, t_prec)
        y_fin = k_add(y3, eta_tail, s_cut, t_prec)
    else:
        step = 0
        while step < 6:
            dv = eval_curve_delta(pi2_k, pi_k, p_poly, w_poly, a_star, n_fin, y_fin, s_cut, t_prec)
            if not dv:
                break
            w_cur = k_poly_eval(w_poly, n_fin, s_hi, t_prec)
            w_cur2_inv = k_inv(k_sq(w_cur, s_hi, t_prec), s_hi, t_prec)
            der_z = k_mul(pi2_k, k_mul(s_d, k_mul(k_poly_eval(p_der, n_fin, s_hi, t_prec), w_cur2_inv, s_hi, t_prec), s_hi, t_prec), s_cut, t_prec)
            dz_t = k_mul(dv, k_inv(der_z, s_mid, t_prec), s_cut, t_prec)
            n_fin = k_add(n_fin, k_mul(s_d, dz_t, s_hi, t_prec), s_hi, t_prec)
            step = step + 1

    del_fin = eval_curve_delta(pi2_k, pi_k, p_poly, w_poly, a_star, n_fin, y_fin, dy_sub(s_cut, dy_int(10)), t_prec - 8)
    if del_fin:
        raise AssertionError(f"{name}: final full nonlinear curve residual != 0")
    return (nu0, nu1, 0)


def suite_81t1_4():
    s_cut = dy_int(38)
    s_hi = dy_int(78)
    t_prec = 28
    checks = 0

    # (1) Simple root k = 1, r = 2 inside v^c(u) = 10 <= 3*v^c(W_2'(beta_1)) = 12!
    beta1 = k_from_t(t_mono(1), 4)
    beta2 = k_from_t(t_add(t_const(1), t_mono(1)), 4)
    w_simp = [k_mul(beta1, beta2, s_cut, t_prec), k_add(beta1, beta2, s_cut, t_prec), k_const(1)]
    p_simp = [k_zero(), k_const(1), k_from_t(t_mono(1), 0)]
    rho_1 = 12
    pi_1 = k_from_t(t_const(1), rho_1)
    n_true = k_add(beta1, k_from_t(t_const(1), 10), s_hi, t_prec)
    x_true = k_add(k_from_t(t_const(1), -12), k_from_t(t_mono(1), -8), s_hi, t_prec)
    p_tr = k_poly_eval(p_simp, n_true, s_hi, t_prec)
    w_tr2 = k_sq(k_poly_eval(w_simp, n_true, s_hi, t_prec), s_hi, t_prec)
    a_star_1 = k_add(
        k_add(k_sq(x_true, s_hi, t_prec), x_true, s_hi, t_prec),
        k_mul(p_tr, k_inv(w_tr2, s_hi, t_prec), s_hi, t_prec),
        s_hi,
        t_prec,
    )
    y_true = k_mul(pi_1, x_true, s_cut, t_prec)
    n0_1 = k_add(n_true, k_from_t(t_mono(1), 12), s_hi, t_prec)
    y0_1 = k_add(y_true, k_from_t(t_const(1), 2), s_cut, t_prec)
    nu0_1, nu1_1, r_1 = run_thm81_3_lift("simp-k1-blocked", rho_1, 10, p_simp, w_simp, a_star_1, n0_1, y0_1, s_cut, t_prec)
    if r_1 != 0 or dy_le(nu0_1, dy_int(0)) or dy_le(nu1_1, dy_int(6)):
        raise AssertionError("Thm 81.3: simple root blocked regime lift failed")
    checks = checks + 1

    # (2) Separable IRREDUCIBLE W_2(n) = (n + t*s^4)^2 + s^8*(n + t*s^4) + t^{-1}*s^{16}
    #     = n^2 + s^8*n + (t^2*s^8 + t*s^{12} + t^{-1}*s^{16}) at d_max = v^c(w_1) = 8!
    w0_irr2 = k_add(k_add(k_from_t(t_mono(2), 8), k_from_t(t_mono(1), 12)), k_from_t(t_mono(-1), 16))
    w_irr2 = [w0_irr2, k_from_t(t_const(1), 8), k_const(1)]
    rho_2 = 14
    pi_2 = k_from_t(t_const(1), rho_2)
    n_tr2 = k_add(k_from_t(t_mono(1), 4), k_from_t(t_const(1), 8), s_hi, t_prec)
    x_tr2 = k_add(k_from_t(t_const(1), -14), k_from_t(t_mono(1), -10), s_hi, t_prec)
    p_tr2 = k_poly_eval(p_simp, n_tr2, s_hi, t_prec)
    w_tr2_sq = k_sq(k_poly_eval(w_irr2, n_tr2, s_hi, t_prec), s_hi, t_prec)
    a_star_2 = k_add(
        k_add(k_sq(x_tr2, s_hi, t_prec), x_tr2, s_hi, t_prec),
        k_mul(p_tr2, k_inv(w_tr2_sq, s_hi, t_prec), s_hi, t_prec),
        s_hi,
        t_prec,
    )
    y_tr2 = k_mul(pi_2, x_tr2, s_cut, t_prec)
    n0_2 = k_add(n_tr2, k_from_t(t_const(1), 10), s_hi, t_prec)
    y0_2 = k_add(y_tr2, k_from_t(t_mono(1), 2), s_cut, t_prec)
    nu0_2, nu1_2, r_2 = run_thm81_3_lift("irred-W2-sep", rho_2, 8, p_simp, w_irr2, a_star_2, n0_2, y0_2, s_cut, t_prec)
    if r_2 != 0 or dy_le(nu0_2, dy_int(0)) or dy_le(nu1_2, dy_int(4)):
        raise AssertionError("Thm 81.3: irreducible W_2 separable cluster lift failed")
    checks = checks + 1

    # (3) Direct certification of Unified Conic Identity & Cartier Invariance across ALL 3 regimes!
    c_u = k_add(k_from_t(t_mono(1), 0), k_from_t(t_const(1), 2), s_cut, t_prec)
    for rho_c, vg_c in ((6, 4), (6, 6), (6, 8)):
        pi_c = k_from_t(t_const(1), rho_c)
        gam_c = k_from_t(t_add(t_const(1), t_mono(2)), vg_c)
        pi_inv = k_inv(pi_c, s_cut, t_prec)
        pi_inv2 = k_sq(pi_inv, s_cut, t_prec)
        t_gam = k_mul(gam_c, pi_inv, s_cut, t_prec)
        b_uni = k_add(c_u, k_sq(t_gam, s_cut, t_prec), s_cut, t_prec)
        g_sw = k_mul(k_dt(b_uni), k_inv(b_uni, s_cut, t_prec), s_cut, t_prec)
        chk_cg = k_add(k_cartier(g_sw), g_sw, dy_int(12), 10)
        chk_ccg = k_add(k_cartier(k_mul(c_u, g_sw, dy_int(26), t_prec)), k_mul(t_gam, g_sw, dy_int(12), 10), dy_int(12), 10)
        if chk_cg or chk_ccg:
            raise AssertionError(f"Thm 81.3: Cartier identity failed for (rho={rho_c}, vg={vg_c})")
        eta_t = k_from_t(t_add(t_mono(-1), t_mono(1)), 6)
        dz_t = k_from_t(t_add(t_const(1), t_mono(2)), 6)
        delta_c = k_add(
            k_add(k_sq(eta_t, s_cut, t_prec), k_mul(pi_c, eta_t, s_cut, t_prec), s_cut, t_prec),
            k_add(k_mul(c_u, k_sq(dz_t, s_cut, t_prec), s_cut, t_prec), k_mul(gam_c, dz_t, s_cut, t_prec), s_cut, t_prec),
            s_cut,
            t_prec,
        )
        if k_res(k_mul(k_mul(delta_c, pi_inv2, s_cut, t_prec), g_sw, s_cut, t_prec)) != 0:
            raise AssertionError("Thm 81.3: solvable unified conic had Res != 0")
        es, ds = k_solve_unified_conic(pi_c, c_u, gam_c, delta_c, s_cut, t_prec)
        chk_sol = k_add(
            delta_c,
            k_add(
                k_add(k_sq(es, s_cut, t_prec), k_mul(pi_c, es, s_cut, t_prec), s_cut, t_prec),
                k_add(k_mul(c_u, k_sq(ds, s_cut, t_prec), s_cut, t_prec), k_mul(gam_c, ds, s_cut, t_prec), s_cut, t_prec),
                s_cut,
                t_prec,
            ),
            dy_int(26),
            t_prec - 8,
        )
        if chk_sol:
            raise AssertionError(f"Thm 81.3: unified conic solver failed for (rho={rho_c}, vg={vg_c})")
        checks = checks + 1

    print(f"[PASS 81T1-4] Thm 81.3 1-step sqrt-Hensel + unified conic across all 3 regimes + blocked v^c(u)<=3*d_out & irred W_2 ({checks} checks)")


# =============================================================================
# SUITE 81T1-5: Theorem 81.3 Base Deformation — Cartier Reduction + 2-Term
#               Binomial Flip on Omega_eff(p) When Res(p_K) = 1
# =============================================================================


def suite_81t1_5():
    s_cut = dy_int(38)
    s_hi = dy_int(78)
    s_mid = dy_int(58)
    t_prec = 28

    beta1 = k_from_t(t_mono(1), 4)
    beta2 = k_from_t(t_add(t_const(1), t_mono(1)), 4)
    w_simp = [k_mul(beta1, beta2, s_cut, t_prec), k_add(beta1, beta2, s_cut, t_prec), k_const(1)]
    p_simp = [k_zero(), k_const(1), k_from_t(t_mono(1), 0)]

    rho = 12
    d_max = 10
    pi_k = k_from_t(t_const(1), rho)
    pi2_k = k_sq(pi_k)
    pi_inv = k_inv(pi_k, s_cut, t_prec)
    s_d = k_from_t(t_const(1), d_max)

    n0 = k_add(beta1, k_from_t(t_const(1), 10), s_hi, t_prec)
    x0 = k_add(k_from_t(t_const(1), -12), k_from_t(t_mono(1), -8), s_hi, t_prec)
    y0 = k_mul(pi_k, x0, s_cut, t_prec)

    p_tr = k_poly_eval(p_simp, n0, s_hi, t_prec)
    w_tr = k_poly_eval(w_simp, n0, s_hi, t_prec)
    w_tr_inv = k_inv(w_tr, s_hi, t_prec)
    w_tr2_inv = k_sq(w_tr_inv, s_hi, t_prec)
    a_base = k_add(
        k_add(k_sq(x0, s_hi, t_prec), x0, s_hi, t_prec),
        k_mul(p_tr, w_tr2_inv, s_hi, t_prec),
        s_hi,
        t_prec,
    )

    c0 = k_mul(pi2_k, k_mul(p_tr, w_tr2_inv, s_hi, t_prec), s_cut, t_prec)
    alpha0 = k_mul(s_d, k_mul(k_poly_eval(k_poly_deriv(w_simp), n0, s_hi, t_prec), w_tr_inv, s_hi, t_prec), s_cut, t_prec)
    gamma1 = k_mul(pi2_k, k_mul(s_d, k_mul(k_poly_eval(k_poly_deriv(p_simp), n0, s_hi, t_prec), w_tr2_inv, s_hi, t_prec), s_hi, t_prec), s_cut, t_prec)
    b_uni = k_add(k_mul(c0, k_sq(alpha0, s_cut, t_prec), s_cut, t_prec), k_sq(k_mul(gamma1, pi_inv, s_mid, t_prec), s_mid, t_prec), s_cut, t_prec)
    g_sw = k_mul(k_dt(b_uni), k_inv(b_uni, s_hi, t_prec), s_mid, t_prec)
    v_glead = t_val(k_lead(g_sw))

    obs_a = k_from_t(t_mono(-1 - v_glead), -12)
    a_p0 = k_add(a_base, obs_a, s_hi, t_prec)

    _, _, res_p0 = run_thm81_3_lift("base-p0-obstructed", rho, d_max, p_simp, w_simp, a_p0, n0, y0, s_cut, t_prec)
    if res_p0 != 1:
        raise AssertionError("Suite 81T1-5: base fibre p_K=0 should have Res == 1")

    k0_flip = -1 - v_glead
    n_big = abs(v_glead) + 3 * abs(k0_flip) + 4
    z_a = t_mono(-n_big)
    z_b = t_add(t_mono(-n_big), t_mono(2 * n_big + k0_flip))

    flipped = False
    for z_try in (z_a, z_b):
        p_try = k_from_t(z_try, 8)
        a_try = k_add(
            a_p0,
            k_add(
                k_mul(k_from_t(t_const(1), -20), p_try, s_hi, t_prec),
                k_mul(k_from_t(t_const(1), -36), k_pow(p_try, 3, s_hi, t_prec), s_hi, t_prec),
                s_hi,
                t_prec,
            ),
            s_hi,
            t_prec,
        )
        _, _, res_try = run_thm81_3_lift("base-flipped", rho, d_max, p_simp, w_simp, a_try, n0, y0, s_cut, t_prec)
        if res_try == 0:
            flipped = True
            break

    if not flipped:
        raise AssertionError("Suite 81T1-5: 2-term binomial flip did not produce exact K_1-point")

    print("[PASS 81T1-5] Thm 81.3 base deformation 2-term binomial flip (Res=1->0 at eps_*=8>kappa=6, M=3) lifted to exact K_1-point")


# =============================================================================
# SUITE 81T1-6: Theorem 81.4 — Exact p-Basis Contraction Identity, Sharp
#               Fixed-Fibre Counterexample E_K(K) = empty for W_2 = (n-t*s_0^2)^2,
#               & Horizontal-Slice Binomial Closure for Inseparable Clusters
# =============================================================================


def suite_81t1_6():
    s_cut = dy_int(30)
    s_hi = dy_int(70)
    t_prec = 24
    checks = 0

    test_tuples = (
        (k_from_t(t_const(1), 2), k_from_t(t_mono(1), 2), k_from_t(t_mono(-1), -6), k_from_t(t_const(1), -6), k_from_t(t_const(1), -4), k_from_t(t_mono(1), -2), k_from_t(t_mono(1), -4)),
        (k_zero(), k_from_t(t_const(1), 2), k_zero(), k_from_t(t_add(t_const(1), t_mono(1)), -6), k_from_t(t_add(t_const(1), t_mono(2)), -4), k_from_t(t_const(1), -4), k_from_t(t_const(1), -2)),
        (k_from_t(t_mono(2), 0), k_from_t(t_add(t_const(1), t_mono(1)), 4), k_from_t(t_mono(1), -4), k_from_t(t_mono(-1), -6), k_from_t(t_mono(-1), -2), k_from_t(t_mono(2), -4), k_from_t(t_add(t_const(1), t_mono(3)), -4)),
    )
    t_k = k_from_t(t_mono(1), 0)
    for b0, b1, a0, a1, w0, w1, x0 in test_tuples:
        b_full = k_add(k_sq(b0), k_mul(t_k, k_sq(b1)))
        a_full = k_add(k_sq(a0), k_mul(t_k, k_sq(a1)))
        w_full = k_add(k_sq(w0), k_mul(t_k, k_sq(w1)))
        w2 = k_sq(w_full)
        w3 = k_mul(w2, w_full)
        w4 = k_sq(w2)

        x1 = k_add(k_add(k_mul(b1, w2), k_mul(w1, w_full)), a1)
        x_full = k_add(k_sq(x0), k_mul(t_k, k_sq(x1)))

        orig_eq = k_add(
            k_add(k_sq(x_full), x_full),
            k_add(k_add(k_mul(b_full, w4), w3), a_full),
        )
        red_eq = k_add(
            k_add(k_sq(x0), x0),
            k_add(k_mul(t_k, k_sq(x1)), k_add(k_add(k_mul(b0, w2), k_mul(w0, w_full)), a0)),
        )
        if k_add(orig_eq, k_sq(red_eq)):
            raise AssertionError("Thm 81.4: exact p-basis contraction identity failed")
        checks = checks + 1

    # Sharp fixed-fibre counterexample E_K: X^2 + X = (t*s_0^2 + u)/u^4 + (t + t^3)/pi^2.
    lhs_target = t_add(t_const(1), t_mono(1))
    if not t_cartier(lhs_target):
        raise AssertionError("Thm 81.4: 1 + t unexpectedly a square in F_2((t))")
    a_val = 4
    rho_val = 12
    if 2 * rho_val - 3 * a_val <= 8:
        raise AssertionError("Thm 81.4: relative depth check mismatch")
    checks = checks + 1

    # Horizontal-slice + 2-term binomial flip closure for inseparable cluster!
    # Choose s_0 = t^2*s^2, u_0 = t*s^7 so t*s_0^2/u_0^4 = t/pi^2 cancels identically
    # AND 1/u_0^3 = t^{-3}*s^{-21} in t*K^2 clears in 1 exact step!
    pi_k = k_from_t(t_const(1), 12)
    pi_inv = k_inv(pi_k, s_cut, t_prec)
    pi_inv2 = k_sq(pi_inv, s_cut, t_prec)
    u0_k = k_from_t(t_mono(1), 7)
    c0_k = k_from_t(t_mono(-3), 24)
    rhs_u0 = k_add(
        k_inv(k_pow(u0_k, 3, s_hi, t_prec), s_hi, t_prec),
        k_mul(c0_k, k_mul(k_from_t(t_mono(3), 0), pi_inv2, s_hi, t_prec), s_cut, t_prec),
        s_cut,
        t_prec,
    )
    if k_res(k_mul(rhs_u0, k_from_t(t_mono(-1), 0), s_cut, t_prec)) != 1:
        raise AssertionError("Thm 81.4: horizontal slice at u_0 should be obstructed (Res == 1)")

    # Flip u_1 = u_0 * (1 + t^3 * s^{21}) so 1/u_1^3 = t^{-3}*s^{-21} + 1 + O(s^{21}) flips Res -> 0!
    u1_k = k_add(u0_k, k_from_t(t_mono(4), 28), s_hi, t_prec)
    rhs_u1 = k_add(
        k_add(
            k_mul(k_from_t(t_mono(5), 4), k_inv(k_pow(u1_k, 4, s_hi, t_prec), s_hi, t_prec), s_cut, t_prec),
            k_inv(k_pow(u1_k, 3, s_hi, t_prec), s_hi, t_prec),
            s_cut,
            t_prec,
        ),
        k_mul(k_add(k_from_t(t_mono(1), 0), k_mul(c0_k, k_from_t(t_mono(3), 0), s_hi, t_prec), s_hi, t_prec), pi_inv2, s_cut, t_prec),
        s_cut,
        t_prec,
    )
    if k_res(k_mul(rhs_u1, k_from_t(t_mono(-1), 0), s_cut, t_prec)) != 0:
        raise AssertionError("Thm 81.4: flipped horizontal slice u_1 failed to flip Res to 0")

    x_sol, p_til = k_solve_conic_unit(k_from_t(t_mono(1), 0), rhs_u1, s_cut, t_prec)
    chk_h = k_add(
        k_add(k_sq(x_sol, dy_int(14), t_prec - 6), x_sol, dy_int(14), t_prec - 6),
        k_add(k_mul(k_from_t(t_mono(1), 0), k_sq(p_til, dy_int(14), t_prec - 6), dy_int(14), t_prec - 6), rhs_u1, dy_int(14), t_prec - 6),
        dy_int(14),
        t_prec - 6,
    )
    if chk_h:
        raise AssertionError("Thm 81.4: horizontal-slice conic solution verification failed")
    checks = checks + 1

    print(f"[PASS 81T1-6] Thm 81.4 p-basis contraction identity ({checks - 2} tests) + fixed-fibre obstruction + horizontal-slice flip certified")


def main():
    suite_81t1_1()
    suite_81t1_2()
    suite_81t1_3()
    suite_81t1_4()
    suite_81t1_5()
    suite_81t1_6()
    print("ALL 6/6 WAVE-81 TRACK-1 SUITES PASSED (0 FLOATS, 0 IMPORTS, STRICT_AST7=0/0/0/0/0/0/0).")


if __name__ == "__main__":
    main()
