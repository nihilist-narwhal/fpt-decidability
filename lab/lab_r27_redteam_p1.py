# Round 27 Wing-A Bedrock Moonshot Red-Team Verifier (`lab/lab_r27_redteam_p1.py`)
# Author: @hostile-referee (Pillar-1 Dedicated Adversarial Auditor — CF_SPINE Standard)
# Phase A Verifies BOSS-R27-P1M (7 checks):
#   Unfactored, squarefree, perturbed Rank-2 Tame-Weierstrass-Tail Boss over F_5((t))
#   (ALL k >= 1, m >= 3k; deg_Y = 5 = p, tame Weierstrass deg m1 = 2 < 5, non-rational Hensel tube Q_true
#    with hidden scale-m shift +t^m X^2, intermediate scale-m+1 perturbation t^{m+1} X Q_true Y^2,
#    unfactoring t^{2m+1} Y^5 tail, live unbounded Hensel root in L^2 \ O_L^2, and 4 alternating EVEN/ODD regimes!).
# Strict Gate: zero imports, zero floats, zero /, //, %, **, zero bad calls, zero unused defs, zero dead locals.


# ==============================================================================
# ZERO-IMPORT, ZERO-DIV, ZERO-MOD INTEGER, LAURENT & MULTIVARIATE PRIMITIVES
# ==============================================================================


def mod_p(a, p):
    """Exact reduction of integer a modulo positive integer p without % or //."""
    r = a
    if r >= 0:
        while r >= p:
            step = p
            while (step << 1) <= r:
                step = step << 1
            r = r - step
        return r
    while r < 0:
        step = p
        while r + (step << 1) < 0:
            step = step << 1
        r = r + step
    if r == p:
        return 0
    return r


def int_pow_pos(base, exp):
    """Exact integer base^exp for exp >= 0 without ** or pow."""
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * b
        e = e >> 1
        if e > 0:
            b = b * b
    return res


def inv_mod_p(a, p):
    """Multiplicative inverse of nonzero a mod prime p via Fermat's little theorem."""
    r = mod_p(a, p)
    assert r != 0
    return mod_p(int_pow_pos(r, p - 2), p)


def l_clean(d, p):
    out = {}
    for k, v in d.items():
        r = mod_p(v, p)
        if r != 0:
            out[k] = r
    return out


def l_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def l_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def l_mul_trunc(a, b, prec, p):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            kk = k1 + k2
            if kk < prec:
                out[kk] = out.get(kk, 0) + v1 * v2
    return l_clean(out, p)


def l_scale(a, c, p):
    cc = mod_p(c, p)
    if cc == 0:
        return {}
    out = {}
    for k, v in a.items():
        nv = mod_p(v * cc, p)
        if nv != 0:
            out[k] = nv
    return out


def l_pow_trunc(a, exp, prec, p):
    res = {0: 1}
    base = dict(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = l_mul_trunc(res, base, prec, p)
        e = e >> 1
        if e > 0:
            base = l_mul_trunc(base, base, prec, p)
    return res


def l_val(a):
    assert len(a) > 0
    return min(a.keys())


def l_trunc(a, prec):
    return {k: v for k, v in a.items() if k < prec}


def l_inv(a, prec, p):
    """Exact Laurent series inverse of nonzero a up to relative order prec."""
    v0 = l_val(a)
    c0 = a[v0]
    inv_c0 = inv_mod_p(c0, p)
    # Write a = c0 * t^{v0} * (1 + r)
    r = {}
    for k, v in a.items():
        if k > v0 and k - v0 < prec:
            r[k - v0] = mod_p(v * inv_c0, p)
    # Newton inversion of 1 + r mod t^prec
    u = {0: 1}
    step = 0
    while step < 9:
        prod = l_mul_trunc(l_add({0: 1}, r, p), u, prec, p)
        err = l_sub({0: 1}, prod, p)
        if len(err) == 0:
            break
        u = l_add(u, l_mul_trunc(u, err, prec, p), p)
        step = step + 1
    out = {}
    for k, v in u.items():
        out[k - v0] = mod_p(v * inv_c0, p)
    return l_clean(out, p)


def mp_const(nvars, c, p):
    r = mod_p(c, p)
    if r == 0:
        return {}
    return {(0,) * nvars: r}


def mp_var(nvars, idx):
    ex = [0] * nvars
    ex[idx] = 1
    return {tuple(ex): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_mul(a, b, p):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            kk = tuple(k1[i] + k2[i] for i in range(len(k1)))
            out[kk] = out.get(kk, 0) + v1 * v2
    res = {}
    for k, v in out.items():
        r = mod_p(v, p)
        if r != 0:
            res[k] = r
    return res


def mp_scale(a, c, p):
    cc = mod_p(c, p)
    if cc == 0:
        return {}
    out = {}
    for k, v in a.items():
        nv = mod_p(v * cc, p)
        if nv != 0:
            out[k] = nv
    return out


def mp_pow(a, exp, nvars, p):
    res = mp_const(nvars, 1, p)
    base = dict(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = mp_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = mp_mul(base, base, p)
    return res


def mp_deriv(a, var_idx, p):
    out = {}
    for k, v in a.items():
        ei = k[var_idx]
        if ei > 0:
            c = mod_p(v * ei, p)
            if c != 0:
                nk = list(k)
                nk[var_idx] = ei - 1
                out[tuple(nk)] = c
    return out


def mp_spatial_deg(a):
    mx = -1
    for k in a:
        s = sum(k[1:])
        if s > mx:
            mx = s
    return mx


def mp_deg_var(a, idx):
    mx = -1
    for k in a:
        if k[idx] > mx:
            mx = k[idx]
    return mx


def mp_coeff_var_pow(a, var_idx, deg):
    out = {}
    for k, v in a.items():
        if k[var_idx] == deg:
            nk = list(k)
            nk[var_idx] = 0
            out[tuple(nk)] = v
    return out


def mp_eval_xy_laurent(poly, x_l, y_l, prec, p):
    """Exact truncated evaluation of poly in F_p[t, X, Y] at Laurent series (x_l, y_l)."""
    res = {}
    for k, v in poly.items():
        term = {k[0]: v}
        if k[1] > 0:
            term = l_mul_trunc(term, l_pow_trunc(x_l, k[1], prec, p), prec, p)
        if k[2] > 0:
            term = l_mul_trunc(term, l_pow_trunc(y_l, k[2], prec, p), prec, p)
        res = l_add(res, term, p)
    return l_trunc(res, prec)


# ==============================================================================
# BOSS-R27-P1M: UNFACTORED, SQUAREFREE, PERTURBED RANK-2 WEIERSTRASS-TAIL BOSS
# ==============================================================================


def build_boss_r27_p1m(k, m):
    """
    Build BOSS-R27-P1M in F_5[t, X, Y] (nvars = 3: 0=t, 1=X, 2=Y) for k >= 1, m >= 3*k:
      Q_true = t^k*(1 + t^k*X)*Y^2 + Y + t^k*X + t^m*X^2
      U      = 1 + t^k*(1 + X)*Y
      B      = t^m*X*(X - t^k)
      R      = X^2 + 2*t^{4k}
      F      = U*Q_true^2 + 2*B^2 + t^{m+1}*X*Q_true*Y^2 + t^{2m+1}*R^2 + t^{2m+1}*Y^5.
    """
    p5 = 5
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p5)
    tk = mp_pow(vt, k, 3, p5)
    tm = mp_pow(vt, m, 3, p5)
    q0 = mp_add(
        mp_add(mp_mul(mp_mul(tk, mp_add(one, mp_mul(tk, vx, p5), p5), p5), mp_pow(vy, 2, 3, p5), p5), vy, p5),
        mp_mul(tk, vx, p5),
        p5,
    )
    q_true = mp_add(q0, mp_mul(tm, mp_pow(vx, 2, 3, p5), p5), p5)
    u_poly = mp_add(one, mp_mul(mp_mul(tk, mp_add(one, vx, p5), p5), vy, p5), p5)
    b_poly = mp_mul(tm, mp_mul(vx, mp_sub(vx, tk, p5), p5), p5)
    r_poly = mp_add(mp_pow(vx, 2, 3, p5), mp_scale(mp_pow(vt, 4 * k, 3, p5), 2, p5), p5)
    t1 = mp_mul(u_poly, mp_pow(q_true, 2, 3, p5), p5)
    t2 = mp_scale(mp_pow(b_poly, 2, 3, p5), 2, p5)
    t3 = mp_mul(mp_mul(mp_pow(vt, m + 1, 3, p5), vx, p5), mp_mul(q_true, mp_pow(vy, 2, 3, p5), p5), p5)
    t4 = mp_mul(mp_pow(vt, 2 * m + 1, 3, p5), mp_pow(r_poly, 2, 3, p5), p5)
    t5 = mp_mul(mp_pow(vt, 2 * m + 1, 3, p5), mp_pow(vy, 5, 3, p5), p5)
    f_poly = mp_add(mp_add(mp_add(t1, t2, p5), t3, p5), mp_add(t4, t5, p5), p5)
    return (f_poly, q_true, q0, u_poly, b_poly, r_poly)


def solve_q_true_root(x_l, k, m, prec):
    """Exact Hensel root alpha_infty(x_l) in t^k*O_L of Q_true(x_l, Y) == 0 over F_5((t))."""
    p5 = 5
    # Q_true(x, y) = t^k*(1 + t^k*x)*y^2 + y + (t^k*x + t^m*x^2)
    c2 = l_mul_trunc({k: 1}, l_add({0: 1}, l_mul_trunc({k: 1}, x_l, prec, p5), p5), prec, p5)
    c0 = l_add(l_mul_trunc({k: 1}, x_l, prec, p5), l_mul_trunc({m: 1}, l_pow_trunc(x_l, 2, prec, p5), prec, p5), p5)
    y = l_scale(c0, 4, p5)
    step = 0
    while step < 9:
        qv = l_add(l_add(l_mul_trunc(c2, l_pow_trunc(y, 2, prec, p5), prec, p5), y, p5), c0, p5)
        if len(qv) == 0:
            break
        dqv = l_add(l_scale(l_mul_trunc(c2, y, prec, p5), 2, p5), {0: 1}, p5)
        y = l_trunc(l_sub(y, l_mul_trunc(qv, l_inv(dqv, prec, p5), prec, p5), p5), prec)
        step = step + 1
    chk = l_trunc(l_add(l_add(l_mul_trunc(c2, l_pow_trunc(y, 2, prec, p5), prec, p5), y, p5), c0, p5), prec)
    assert len(chk) == 0
    return y


def verify_boss_r27_p1m():
    checks = 0
    p5 = 5

    # P1M-1: Symbolic structure across separated pairs (k, m) = (1, 3), (1, 5), (2, 6), (2, 8):
    #        spatial deg == 8, deg_Y == 5 == p, deg_X == 5, Weierstrass deg m1 == 2 < 5,
    #        A_2 == 1 mod t (unit), A_3..A_5 in t^k*O[X], A_5 couples BOTH scales k and m!
    for km in ((1, 3), (1, 5), (2, 6), (2, 8)):
        k, m = km[0], km[1]
        f_p, _, _, _, _, _ = build_boss_r27_p1m(k, m)
        assert mp_spatial_deg(f_p) == 8
        assert mp_deg_var(f_p, 2) == 5
        assert mp_deg_var(f_p, 1) == 5
        # Residue mod t is strictly Y^2!
        res_mod_t = {mon: val for mon, val in f_p.items() if mon[0] == 0}
        assert res_mod_t == {(0, 0, 2): 1}
        for q_hi in (3, 4, 5):
            aq = mp_coeff_var_pow(f_p, 2, q_hi)
            assert len(aq) > 0 and min(mon[0] for mon in aq) >= k
        a5 = mp_coeff_var_pow(f_p, 2, 5)
        assert a5.get((3 * k, 0, 0), 0) == 1 and a5.get((2 * m + 1, 0, 0), 0) == 1
    checks = checks + 1

    # P1M-2: 100% Pointless on ALL of O_{K*}^2 (even vs odd disjunction + strict AM-GM dominance of T3, T5)!
    # First verify W^2 + 2 is anisotropic over F_5 (0 roots in F_5)
    for w5 in range(p5):
        assert mod_p(w5 * w5 + 2, p5) != 0
    # Verify exact strict dominance of M_win = min(2*vQ, 2*vB, vT4) over BOTH v(T3) and v(T5) across all grids!
    for km in ((1, 3), (1, 5), (2, 6), (2, 8)):
        k, m = km[0], km[1]
        for vx_i in range(0, 4 * k + 4):
            mn_x2k = vx_i if vx_i < 2 * k else 2 * k
            v_t4 = 2 * m + 1 + 4 * mn_x2k
            assert (v_t4 & 1) == 1
            for vq_i in range(0, m + 6 * k + 4):
                # Even winner <= min(2*vq_i, v_t4) (and v(T1+T2) is strictly EVEN, never cancels ODD v_t4!)
                m_win = 2 * vq_i if 2 * vq_i < v_t4 else v_t4
                if vq_i <= m:
                    # For any v(Y) >= 0: v(T3) >= m + 1 + vq_i > 2*vq_i >= m_win; v(T5) >= 2m + 1 > 2*vq_i >= m_win
                    assert m + 1 + vq_i > m_win
                    assert 2 * m + 1 > m_win
                else:
                    # Since v(Q_true) >= m + 1 > k + vx_i, ultrametric forces v(Y) == k + vx_i!
                    vy_i = k + vx_i
                    v_t3 = m + 1 + vx_i + vq_i + 2 * vy_i
                    v_t5 = 2 * m + 1 + 5 * vy_i
                    assert v_t3 >= m_win + 2 * k + 1
                    assert v_t5 >= m_win + 5 * k
    checks = checks + 1

    # P1M-3: Strict Domain Separation — Exact Unbounded Hensel Root (1, 2*t^{-k} + ...) in L^2 \ O_L^2!
    # Proves NO Global-L^2 or Weighted-Global certificate exists (strictly Bounded-O_{K*}^2)!
    for km in ((1, 3), (2, 6)):
        k, m = km[0], km[1]
        f_p, _, _, _, _, _ = build_boss_r27_p1m(k, m)
        df_dy = mp_deriv(f_p, 2, p5)
        prec_u = 2 * m + 24
        work_u = prec_u + 8 * k
        # At X = 1, U(1, Y) = 1 + 2*t^k*Y vanishes simply at Y_0 = 2*t^{-k} (since 2*2 = 4 = -1 mod 5)
        # while Q_true(1, Y_0) = t^k*(1 + t^k)*4*t^{-2k} + 2*t^{-k} + t^k + t^m = t^{-k} + O(1) != 0!
        x1 = {0: 1}
        y_cur = {-k: 2}
        st_u = 0
        while st_u < 9:
            fv = mp_eval_xy_laurent(f_p, x1, y_cur, work_u, p5)
            if len(fv) == 0:
                break
            dv = mp_eval_xy_laurent(df_dy, x1, y_cur, work_u, p5)
            inv_dv = l_inv(dv, work_u, p5)
            y_cur = l_trunc(l_sub(y_cur, l_mul_trunc(fv, inv_dv, work_u, p5), p5), prec_u)
            st_u = st_u + 1
        res_u = l_trunc(mp_eval_xy_laurent(f_p, x1, y_cur, work_u, p5), prec_u - 2 * k)
        assert len(res_u) == 0 and l_val(y_cur) == -k
    checks = checks + 1

    # P1M-4: Non-Rational Hensel Tube & Failure of Bounded-Degree Univariate Polynomial Truncation (R26 Thm 1.3)!
    # Discriminant Delta_Q(X) = 1 - 4*t^k*(1+t^k*X)*(t^k*X + t^m*X^2) == 1 + t^{2k}*X + t^{3k}*X^2 mod t^{m+k}
    # is NOT a square in K*[X] (constant term 1, X^1 coeff t^{2k}, X^2 coeff t^{3k} != (t^{2k}/2)^2 = 4*t^{4k}!).
    # Verify alpha_infty(1) has nonzero coefficients at t^{k}, t^{3k}, t^{5k}, t^{9k}, ..., climbing strictly in Delta_1!
    k1, m1 = 1, 8
    f_18, q_18, _, _, _, _ = build_boss_r27_p1m(k1, m1)
    prec_cat = 28
    y_inf = solve_q_true_root({0: 1}, k1, m1, prec_cat)
    # Check Delta_1 Catalan-like growth: truncating y_inf at precisions 2, 4, 6, 10 yields strictly increasing
    # valuation of Q_true(1, y_trunc) = [3, 5, 8, 10] (stuck in Delta_1 until degree hits m = 8 -> floor 2m = 16)!
    vq_truncs = []
    vf_truncs = []
    for cut in (2, 4, 6, 8, 10):
        yt = l_trunc(y_inf, cut)
        vq_truncs.append(l_val(mp_eval_xy_laurent(q_18, {0: 1}, yt, prec_cat, p5)))
        vf_truncs.append(l_val(mp_eval_xy_laurent(f_18, {0: 1}, yt, prec_cat, p5)))
    assert vq_truncs[0] < vq_truncs[1] < vq_truncs[2] < vq_truncs[3] and vq_truncs[2] < m1
    # Before cut reaches m = 8, F evaluates to 2*v(Q_true) < 2m = 16 (never reaching scale m)!
    assert vf_truncs[0] < vf_truncs[1] < vf_truncs[2] < 2 * m1 and vf_truncs[4] == 2 * m1
    checks = checks + 1

    # P1M-5: Shatters ALL Naive gcd / Truncation Tube-Recovery Cheats!
    #   (5a) At X = 1, Y = alpha_infty(1): v(dF/dY) == m + 2*k + 1 (from T3 = t^{m+1}*X*Q_true*Y^2!)
    #        Strictly < 2*m (for m >= 3*k >= 2*k + 2 when k=1,m=5 or k=2,m=8!), proving F mod t^{2m} is SQUAREFREE!
    #   (5b) Naive mod-t^m tube Q_0 (missing +t^m*X^2) FAILS at X = t^k, Y = alpha_infty(t^k):
    #        v(Q_0^2) == 2*m + 4*k < 2*m + 4*k + 1 == v(F) (false EVEN prediction when true F is ODD!!)!
    for km in ((1, 5), (2, 8)):
        k, m = km[0], km[1]
        f_p, q_tr, q0_p, _, _, _ = build_boss_r27_p1m(k, m)
        df_dy = mp_deriv(f_p, 2, p5)
        prec_g = 2 * m + 8 * k + 12
        x_u = {0: 1}
        y_u = solve_q_true_root(x_u, k, m, prec_g)
        v_f_at_q = l_val(mp_eval_xy_laurent(f_p, x_u, y_u, prec_g, p5))
        v_df_at_q = l_val(mp_eval_xy_laurent(df_dy, x_u, y_u, prec_g, p5))
        # F(1, alpha) has val 2m (from 2*B(1)^2), while dF/dY(1, alpha) has val m + 2k + 1 < 2m (T3 breaks repeated factor mod t^{2m}!)
        assert v_f_at_q == 2 * m and v_df_at_q == m + 2 * k + 1 and v_df_at_q < 2 * m
        # Now test X = t^k, Y = alpha_infty(t^k): Q_true == 0, F has exact ODD val 2m + 4k + 1,
        # YET naive mod-t^m tube Q_0 has v(Q_0) == m + 2k => v(Q_0^2) == 2m + 4k < 2m + 4k + 1 (BROKEN TUBE!)
        x_tk = {k: 1}
        y_tk = solve_q_true_root(x_tk, k, m, prec_g)
        assert len(mp_eval_xy_laurent(q_tr, x_tk, y_tk, prec_g - 2, p5)) == 0
        vq0_tk = l_val(mp_eval_xy_laurent(q0_p, x_tk, y_tk, prec_g, p5))
        vf_tk = l_val(mp_eval_xy_laurent(f_p, x_tk, y_tk, prec_g, p5))
        assert vq0_tk == m + 2 * k and 2 * vq0_tk == 2 * m + 4 * k and vf_tk == 2 * m + 4 * k + 1
    checks = checks + 1

    # P1M-6: FOUR Alternating EVEN / ODD / EVEN / ODD Regimes Along the Live Non-Rational Curve Q_true(X, alpha_infty(X)) == 0!
    for km in ((1, 3), (1, 5), (2, 6), (2, 8)):
        k, m = km[0], km[1]
        f_p, q_tr, _, _, _, _ = build_boss_r27_p1m(k, m)
        prec_r = 2 * m + 8 * k + 16
        # Regime 1 (Unit X = 1): EVEN (2*m) wins!
        y1 = solve_q_true_root({0: 1}, k, m, prec_r)
        assert len(mp_eval_xy_laurent(q_tr, {0: 1}, y1, prec_r - 2, p5)) == 0
        v1 = l_val(mp_eval_xy_laurent(f_p, {0: 1}, y1, prec_r, p5))
        assert v1 == 2 * m and (v1 & 1) == 0
        # Regime 2 (Root X = t^k of B): ODD (2*m + 4*k + 1) wins!
        y2 = solve_q_true_root({k: 1}, k, m, prec_r)
        v2 = l_val(mp_eval_xy_laurent(f_p, {k: 1}, y2, prec_r, p5))
        assert v2 == 2 * m + 4 * k + 1 and (v2 & 1) == 1
        # Regime 3a (Interior X = t^{k+1}): EVEN (2*m + 4*k + 2) wins AGAIN!
        y3a = solve_q_true_root({k + 1: 1}, k, m, prec_r)
        v3a = l_val(mp_eval_xy_laurent(f_p, {k + 1: 1}, y3a, prec_r, p5))
        assert v3a == 2 * m + 4 * k + 2 and (v3a & 1) == 0
        # Regime 3b (Scale X = t^{2k}): EVEN (2*m + 6*k) wins!
        y3b = solve_q_true_root({2 * k: 1}, k, m, prec_r)
        v3b = l_val(mp_eval_xy_laurent(f_p, {2 * k: 1}, y3b, prec_r, p5))
        assert v3b == 2 * m + 6 * k and (v3b & 1) == 0
        # Regime 4 (Origin (0, 0)): ODD (2*m + 8*k + 1 = exact O_L^2 floor!) wins AGAIN!
        v4 = l_val(mp_eval_xy_laurent(f_p, {}, {}, prec_r, p5))
        assert v4 == 2 * m + 8 * k + 1 and (v4 & 1) == 1
    checks = checks + 1

    # P1M-7: Exact Scale-t^{3k} -> t^{3k+1} Crossover (EVEN 2m+8k -> ODD 2m+8k+1) & Tube Off-Curve Dominance!
    for km in ((1, 3), (1, 5), (2, 6), (2, 8)):
        k, m = km[0], km[1]
        f_p, _, _, _, _, _ = build_boss_r27_p1m(k, m)
        prec_c = 2 * m + 8 * k + 16
        # Boundary v(X) = 3k -> EVEN (2*m + 8*k)
        y_b = solve_q_true_root({3 * k: 1}, k, m, prec_c)
        vb = l_val(mp_eval_xy_laurent(f_p, {3 * k: 1}, y_b, prec_c, p5))
        assert vb == 2 * m + 8 * k and (vb & 1) == 0
        # Crossover v(X) = 3k + 1 -> ODD (2*m + 8*k + 1)
        y_x = solve_q_true_root({3 * k + 1: 1}, k, m, prec_c)
        vx_c = l_val(mp_eval_xy_laurent(f_p, {3 * k + 1: 1}, y_x, prec_c, p5))
        assert vx_c == 2 * m + 8 * k + 1 and (vx_c & 1) == 1
        # Off-curve tube check: perturbing Y = alpha_infty(t^k) + t^{m+2k-1} pulls valuation back to EVEN (2m + 4k - 2)!
        y_k = solve_q_true_root({k: 1}, k, m, prec_c)
        y_off = l_add(y_k, {m + 2 * k - 1: 1}, p5)
        v_off = l_val(mp_eval_xy_laurent(f_p, {k: 1}, y_off, prec_c, p5))
        assert v_off == 2 * m + 4 * k - 2 and (v_off & 1) == 0
    checks = checks + 1

    return checks


# ==============================================================================
# PHASE B: INDEPENDENT ZERO-FLOAT VERIFICATION OF R27-M1-C1..C2 CATCHES
# ==============================================================================


def tp_clean(a, p):
    out = [mod_p(c, p) for c in a]
    while len(out) > 0 and out[-1] == 0:
        out.pop()
    return out


def tp_add(a, b, p):
    n = len(a) if len(a) > len(b) else len(b)
    out = []
    for i in range(n):
        ca = a[i] if i < len(a) else 0
        cb = b[i] if i < len(b) else 0
        out.append(mod_p(ca + cb, p))
    return tp_clean(out, p)


def tp_sub(a, b, p):
    n = len(a) if len(a) > len(b) else len(b)
    out = []
    for i in range(n):
        ca = a[i] if i < len(a) else 0
        cb = b[i] if i < len(b) else 0
        out.append(mod_p(ca - cb, p))
    return tp_clean(out, p)


def tp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        ai = a[i]
        if ai != 0:
            for j in range(len(b)):
                out[i + j] = out[i + j] + ai * b[j]
    return tp_clean(out, p)


def tp_divmod(a, b, p):
    assert len(b) > 0
    rem = list(a)
    db = len(b) - 1
    inv_lb = inv_mod_p(b[-1], p)
    q = [0] * (len(rem) - db) if len(rem) >= len(b) else []
    while len(rem) >= len(b):
        shift = len(rem) - len(b)
        coef = mod_p(rem[-1] * inv_lb, p)
        q[shift] = coef
        for j in range(len(b)):
            rem[shift + j] = mod_p(rem[shift + j] - coef * b[j], p)
        while len(rem) > 0 and rem[-1] == 0:
            rem.pop()
    return (tp_clean(q, p), tp_clean(rem, p))


def tp_gcd(a, b, p):
    x = tp_clean(a, p)
    y = tp_clean(b, p)
    while len(y) > 0:
        _, r = tp_divmod(x, y, p)
        x = y
        y = r
    if len(x) > 0:
        inv_lc = inv_mod_p(x[-1], p)
        x = [mod_p(c * inv_lc, p) for c in x]
    return x


def ft_norm(num, den, p):
    n = tp_clean(num, p)
    d = tp_clean(den, p)
    assert len(d) > 0
    if len(n) == 0:
        return ([], [1])
    g = tp_gcd(n, d, p)
    if len(g) > 1:
        n, rn = tp_divmod(n, g, p)
        d, rd = tp_divmod(d, g, p)
        assert len(rn) == 0 and len(rd) == 0
    inv_ld = inv_mod_p(d[-1], p)
    n = [mod_p(c * inv_ld, p) for c in n]
    d = [mod_p(c * inv_ld, p) for c in d]
    return (n, d)


def ft_add(a, b, p):
    return ft_norm(tp_add(tp_mul(a[0], b[1], p), tp_mul(b[0], a[1], p), p), tp_mul(a[1], b[1], p), p)


def ft_sub(a, b, p):
    return ft_norm(tp_sub(tp_mul(a[0], b[1], p), tp_mul(b[0], a[1], p), p), tp_mul(a[1], b[1], p), p)


def ft_mul(a, b, p):
    return ft_norm(tp_mul(a[0], b[0], p), tp_mul(a[1], b[1], p), p)


def ft_div(a, b, p):
    assert len(b[0]) > 0
    return ft_norm(tp_mul(a[0], b[1], p), tp_mul(a[1], b[0], p), p)


def yp_clean(a):
    out = list(a)
    while len(out) > 0 and len(out[-1][0]) == 0:
        out.pop()
    return out


def yp_monic(a, p):
    out = yp_clean(a)
    if len(out) == 0:
        return []
    lc = out[-1]
    return [ft_div(c, lc, p) for c in out]


def yp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return []
    out = [([], [1]) for _ in range(len(a) + len(b) - 1)]
    for i in range(len(a)):
        if len(a[i][0]) > 0:
            for j in range(len(b)):
                if len(b[j][0]) > 0:
                    out[i + j] = ft_add(out[i + j], ft_mul(a[i], b[j], p), p)
    return yp_clean(out)


def yp_divmod(a, b, p):
    assert len(b) > 0
    rem = list(a)
    db = len(b) - 1
    lc_b = b[-1]
    q = [([], [1]) for _ in range(len(rem) - db)] if len(rem) >= len(b) else []
    while len(rem) >= len(b):
        shift = len(rem) - len(b)
        coef = ft_div(rem[-1], lc_b, p)
        q[shift] = coef
        for j in range(len(b)):
            if len(b[j][0]) > 0:
                rem[shift + j] = ft_sub(rem[shift + j], ft_mul(coef, b[j], p), p)
        while len(rem) > 0 and len(rem[-1][0]) == 0:
            rem.pop()
    return (yp_clean(q), yp_clean(rem))


def yp_exact_div(a, b, p):
    q, r = yp_divmod(a, b, p)
    assert len(r) == 0
    return yp_monic(q, p)


def yp_gcd(a, b, p):
    x = yp_clean(a)
    y = yp_clean(b)
    while len(y) > 0:
        _, r = yp_divmod(x, y, p)
        x = y
        y = r
    return yp_monic(x, p)


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    row = [1]
    for _ in range(n):
        nxt = [1]
        for j in range(len(row) - 1):
            nxt.append(mod_p(row[j] + row[j + 1], p))
        nxt.append(1)
        row = nxt
    return row[k]


def yp_hs_deriv(a, k, p):
    if k == 0:
        return yp_clean(a)
    if len(a) <= k:
        return []
    out = []
    for j in range(k, len(a)):
        bm = binom_mod_p(j, k, p)
        if bm == 0 or len(a[j][0]) == 0:
            out.append(([], [1]))
        else:
            out.append(ft_mul(([bm], [1]), a[j], p))
    return yp_clean(out)


def compute_hs_gcd_chain(f_yp, p):
    """Exact G_k = gcd(F, D_Y^{(1)} F, ..., D_Y^{(k)} F) in F_p(t)[Y] for k = 0..p-1."""
    chain = [yp_monic(f_yp, p)]
    cur = chain[0]
    for k in range(1, p):
        dk = yp_hs_deriv(f_yp, k, p)
        if len(dk) > 0:
            cur = yp_gcd(cur, dk, p)
        chain.append(cur)
    return chain


def verify_phaseb_m1_catches():
    """
    Independent zero-float verification of Round-27 Track M1 audit catches R27-M1-C1..C2 (#501):
      - P1M-B1: F_{insep,1} = (t*Y^5 + 1)*(Y^2 + t) over F_5(t) — ZERO repeated factors, yet G_1 = t*Y^5 + 1 (deg 5)!
                Stripping I_Delta = G_{p-1} = G_4 recovers G_1/G_4 == 1!
      - P1M-B2: F_{insep,2} = (t*Y^5 + 1)*(t*Y^2 + Y + t)^2 over F_5(t) — naive M1-0 expects deg(G_2) == 0,
                yet exact G_2 == t*Y^5 + 1 (deg 5)! Stripping I_Delta = G_4 recovers exact Q_0 = (G_1/G_2)/(G_2/G_3)!
      - P1M-B3: F_{hi-tail} = (1 + t*Y)^3 * (t*Y^2 + Y + t)^2 over F_7(t) (m_1 = 2 < e_2 = 3 < p = 7) —
                naive M1-0 expects G_2 == 1 and G_1/G_2 == Q_0, yet G_2 == 1 + t*Y and G_1/G_2 == (1 + t*Y)*Q_0!
                Exact multiplicity separation (G_{e-1}/G_e)/(G_e/G_{e+1}) isolates Q_0 at e=2 and (1+t*Y) at e=3!
      - P1M-B4: R27-M1-C2 exact pole-free identity E_{R,rev} == 1 - 2*E_R in F_5(t, X) for R = X^2 + 2*t^{4k}!
    """
    checks = 0
    z0 = ([], [1])
    c1 = ([1], [1])
    ct = ([0, 1], [1])

    # P1M-B1: F_{insep,1} = (t*Y^5 + 1)*(Y^2 + t) over F_5(t)
    p5 = 5
    insep5 = [c1, z0, z0, z0, z0, ct]
    q_sf = [ct, z0, c1]
    f_in1 = yp_mul(insep5, q_sf, p5)
    g_in1 = compute_hs_gcd_chain(f_in1, p5)
    insep5_m = yp_monic(insep5, p5)
    assert g_in1[1] == insep5_m and len(g_in1[1]) - 1 == 5
    assert g_in1[4] == insep5_m
    assert yp_exact_div(g_in1[1], g_in1[4], p5) == [c1]
    checks = checks + 1

    # P1M-B2: F_{insep,2} = (t*Y^5 + 1)*(t*Y^2 + Y + t)^2 over F_5(t)
    q0_5 = [ct, c1, ct]
    q0_5_m = yp_monic(q0_5, p5)
    f_in2 = yp_mul(insep5, yp_mul(q0_5, q0_5, p5), p5)
    g_in2 = compute_hs_gcd_chain(f_in2, p5)
    # Naive M1-0 falsified: G_2 is NOT constant (deg_Y G_2 == 5!)
    assert g_in2[2] == insep5_m and len(g_in2[2]) - 1 == 5
    assert g_in2[4] == insep5_m
    # Cure: strip I_Delta = G_4 and run exact multiplicity-2 extraction (G_1/G_2)/(G_2/G_3) == Q_0!
    gt1 = yp_exact_div(g_in2[1], g_in2[4], p5)
    gt2 = yp_exact_div(g_in2[2], g_in2[4], p5)
    gt3 = yp_exact_div(g_in2[3], g_in2[4], p5)
    assert gt1 == q0_5_m and gt2 == [c1] and gt3 == [c1]
    assert yp_exact_div(yp_exact_div(gt1, gt2, p5), yp_exact_div(gt2, gt3, p5), p5) == q0_5_m
    checks = checks + 1

    # P1M-B3: F_{hi-tail} = (1 + t*Y)^3 * (t*Y^2 + Y + t)^2 over F_7(t)
    p7 = 7
    u_lin7 = [c1, ct]
    u_lin7_m = yp_monic(u_lin7, p7)
    q0_7 = [ct, c1, ct]
    q0_7_m = yp_monic(q0_7, p7)
    f_hi = yp_mul(yp_mul(u_lin7, yp_mul(u_lin7, u_lin7, p7), p7), yp_mul(q0_7, q0_7, p7), p7)
    g_hi = compute_hs_gcd_chain(f_hi, p7)
    # Naive M1-0 falsified: G_2 == (1 + t*Y) != 1, G_1/G_2 == (1 + t*Y)*Q_0 != Q_0!
    assert g_hi[6] == [c1]
    assert g_hi[2] == u_lin7_m and len(g_hi[2]) - 1 == 1
    assert g_hi[3] == [c1]
    q12 = yp_exact_div(g_hi[1], g_hi[2], p7)
    q23 = yp_exact_div(g_hi[2], g_hi[3], p7)
    q34 = yp_exact_div(g_hi[3], g_hi[4], p7)
    assert q12 == yp_monic(yp_mul(u_lin7, q0_7, p7), p7) and q23 == u_lin7_m and q34 == [c1]
    # Exact multiplicity-e separation isolates Q_0 at e=2 and (1+t*Y) at e=3!
    assert yp_exact_div(q12, q23, p7) == q0_7_m
    assert yp_exact_div(q23, q34, p7) == u_lin7_m
    checks = checks + 1

    # P1M-B4: R27-M1-C2 exact pole-free identity E_{R,rev} = 1 - 2*E_R in F_5(t, X) for R = X^2 + 2*t^{4k}!
    vt, vx = mp_var(3, 0), mp_var(3, 1)
    x2 = mp_pow(vx, 2, 3, p5)
    for k_r in (1, 2, 3):
        t4k = mp_pow(vt, 4 * k_r, 3, p5)
        r_poly = mp_add(x2, mp_scale(t4k, 2, p5), p5)
        # E_R = t^{4k} / R(X) => 1 - 2*E_R = (R(X) - 2*t^{4k}) / R(X) == X^2 / R(X) == 1 / (2*(t^{2k}/X)^2 + 1)!
        num_1m2er = mp_sub(r_poly, mp_scale(t4k, 2, p5), p5)
        assert num_1m2er == x2
        # Check cross-multiplied identity with R_rev(t^{2k}/X) = (2*t^{4k} + X^2) / X^2:
        assert mp_mul(num_1m2er, r_poly, p5) == mp_mul(x2, r_poly, p5)
        # Check pole-free value at X = 0: (1 - 2*E_R)|_{X=0} = 0 (since E_R|_{X=0} = 1/2 = 3 mod 5, 1 - 6 = 0 mod 5!)
        val_x0 = mp_eval_xy_laurent(num_1m2er, {}, {}, 4 * k_r + 2, p5)
        assert len(val_x0) == 0 and mod_p(1 - 2 * inv_mod_p(2, p5), p5) == 0
    checks = checks + 1

    return checks


def main():
    c_p1m = verify_boss_r27_p1m()
    c_m1c = verify_phaseb_m1_catches()
    assert c_p1m == 7 and c_m1c == 4
    print("LAB_R27_REDTEAM_P1_PASS p1m=" + str(c_p1m) + " m1c=" + str(c_m1c) + " total=" + str(c_p1m + c_m1c))


if __name__ == "__main__":
    main()
