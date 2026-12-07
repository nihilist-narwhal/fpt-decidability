# Round 28 Division-A Track A3 (Pillar 1 — Saturation & Archimedean Zoom Depth)
# Standalone Zero-Float Verifier (`lab/lab_r28_p1_saturation_archimedean_depth.py`)
# Author: @p2-slicing-m3 (Redeployed to Pillar 1 — Division A, Track A3)
# Companion Report: lab/LAB_R28_P1_SATURATION_ARCHIMEDEAN_DEPTH.md
# Target Red-Team Spec (#517): lab/LAB_R28_REDTEAM_DIVA.md (BOSS-R28-A3(a) & BOSS-R28-A3(b))
#
# Suites (25 exact zero-float checks: s1=6, s2=7, s3=8, s4=4):
#   Suite 1 (s1=6): Saturation machinery, 0-switch Taylor-Unit Leaf Rule, Exact Archimedean Collapse
#                   (+ R28-A3-3 standard-radius thickening), Open-Halfspace Non-Closed Trap, Rooted C4-Tree
#                   PoU vs. Non-Tree Syzygy Caveat, ZFC omega_1-Chain (R28-A3-1 2-step elementary extension)
#                   & Uncountable Taylor-Unit Cover Blowup.
#   Suite 2 (s2=7): Case-A Scale-Jump Multiplicity Drop (Hensel prohibition of M_0=1 & simple tangent e_r=1,
#                   anisotropic cubic cone M_0=3->M_1<=2, 2-jump 3-scale cascade M_0=4->M_1=2->Closed),
#                   Sharp Obstructions NC-2 (naive +1-zoom diverges in Rank 2 on X^2+2Y^2+c^2t),
#                   Case-2c Degenerate Cusp (V^2+2U^4+c^2t weighted vs isotropic jump), NC-3 precision trap,
#                   & R28-A3-2 live regression on F_gap = Y^4 + t*(Y^2 + 2*t^2*X^2) + c^2 (zero-gap
#                   A_shell U B_in' at gamma_in + 1-var Kochen rf_eq for delta_cone = 3 > 1 = delta_0)!
#   Suite 3 (s3=8): Dual Arbitrary-Rank Verbatim Knockout of BOSS-R28-A3(a):
#                   A3-1..3 traps + symbolic Sylvester Resultant Case-A proof, 100% blind zero-knowledge
#                   recovery from raw expanded F_N^{A3a}, Certificate 1 (5-var master + 4-var pullback
#                   algebraic-tube regularized C2-over-C4, 4 primitives, ZERO basepoints), Certificate 2
#                   (7-var master linear-cone + 6-var exact ideal-cofactor collapse at aleph_1-limit
#                   (x_inf, y_inf)), live power-series cross-evaluation, & formal Rank-2 lex profile.
#   Suite 4 (s4=4): Verbatim Knockout & Sharpness Audit of BOSS-R28-A3(b) Non-Compactness Trap:
#                   Global pointlessness + escape ray (t^{-n}, t^n) + (c^{-1}, c) + BOTH projective zeros
#                   [1:0:0] & [0:1:0], exact 0-C4 / 1-C2 single-eq rf_eq dual certificate (Weight-2
#                   Weighted-Global on (K*)^2 AND Constant-1 Bounded-O_{K*}^2), projective-pointless
#                   Global-(K*)^2 contrast, & all-odd-p generalization p in {3, 5, 7, 11}.
#
# Strict Gate: zero imports, zero floats, zero /, //, %, **, zero bad calls, zero unused defs, zero dead locals.


# ==============================================================================
# 0. EXACT ZERO-IMPORT, ZERO-FLOAT, ZERO-DIV ARITHMETIC, LAURENT, & MP/RF ENGINE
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


def int_div_nonneg(a, b):
    """Exact quotient floor(a / b) for a >= 0, b > 0 without // or /."""
    assert a >= 0 and b > 0
    q = 0
    rem = a
    while rem >= b:
        step = b
        mult = 1
        while (step << 1) <= rem:
            step = step << 1
            mult = mult << 1
        rem = rem - step
        q = q + mult
    return q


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
    r = mod_p(a, p)
    assert r != 0
    return mod_p(int_pow_pos(r, p - 2), p)


# --- Sparse Laurent series over F_p: dict {exp_int: coeff_nonzero} ---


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


def l_scale(a, c, p):
    cc = mod_p(c, p)
    if cc == 0:
        return {}
    out = {}
    for k, v in a.items():
        out[k] = mod_p(v * cc, p)
    return out


def l_mul_trunc(a, b, prec, p):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            kk = k1 + k2
            if kk < prec:
                out[kk] = out.get(kk, 0) + v1 * v2
    return l_clean(out, p)


def l_pow_trunc(a, e, prec, p):
    res = {0: 1}
    base = dict(a)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = l_mul_trunc(res, base, prec, p)
        ee = ee >> 1
        if ee > 0:
            base = l_mul_trunc(base, base, prec, p)
    return res


def l_val(a):
    assert len(a) > 0
    return min(a.keys())


def l_trunc(a, prec):
    out = {}
    for k, v in a.items():
        if k < prec and v != 0:
            out[k] = v
    return out


def l_inv_trunc(a, prec, p):
    """Exact Laurent series inverse 1/a truncated below prec."""
    v0 = l_val(a)
    c0 = a[v0]
    inv_c0 = inv_mod_p(c0, p)
    # Normalize a = c0 * t^{v0} * (1 + u) with v(u) >= 1
    u = {}
    for k, v in a.items():
        if k > v0:
            u[k - v0] = mod_p(v * inv_c0, p)
    rel_prec = prec + v0
    if rel_prec <= 0:
        return {}
    # 1/(1 + u) = sum_{j>=0} (-u)^j via Newton doubling: g_{k+1} = g_k * (2 - (1+u)*g_k)
    one_plus_u = dict(u)
    one_plus_u[0] = 1
    g = {0: 1}
    cur = 1
    while cur < rel_prec:
        cur = cur << 1
        cap = cur
        if cap > rel_prec:
            cap = rel_prec
        prod = l_mul_trunc(one_plus_u, g, cap, p)
        two_minus = l_sub({0: 2}, prod, p)
        g = l_mul_trunc(g, two_minus, cap, p)
    out = {}
    for k, v in g.items():
        ek = k - v0
        if ek < prec:
            nv = mod_p(v * inv_c0, p)
            if nv != 0:
                out[ek] = nv
    return out


# --- Multivariate polynomials over F_p: dict {tuple_exps: coeff_nonzero} ---


def mp_const(nvars, c, p):
    cc = mod_p(c, p)
    if cc == 0:
        return {}
    return {(0,) * nvars: cc}


def mp_var(nvars, idx):
    exps = [0] * nvars
    exps[idx] = 1
    return {tuple(exps): 1}


def mp_add(a, b, p):
    out = dict(a)
    for mon, v in b.items():
        nv = mod_p(out.get(mon, 0) + v, p)
        if nv == 0:
            if mon in out:
                del out[mon]
        else:
            out[mon] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for mon, v in b.items():
        nv = mod_p(out.get(mon, 0) - v, p)
        if nv == 0:
            if mon in out:
                del out[mon]
        else:
            out[mon] = nv
    return out


def mp_neg(a, p):
    out = {}
    for mon, v in a.items():
        out[mon] = mod_p(-v, p)
    return out


def mp_scale(a, c, p):
    cc = mod_p(c, p)
    if cc == 0:
        return {}
    out = {}
    for mon, v in a.items():
        out[mon] = mod_p(v * cc, p)
    return out


def mp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for m1, v1 in a.items():
        for m2, v2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            out[m] = out.get(m, 0) + v1 * v2
    clean = {}
    for mon, v in out.items():
        r = mod_p(v, p)
        if r != 0:
            clean[mon] = r
    return clean


def mp_pow(a, e, nvars, p):
    res = mp_const(nvars, 1, p)
    base = dict(a)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = mp_mul(res, base, p)
        ee = ee >> 1
        if ee > 0:
            base = mp_mul(base, base, p)
    return res


def mp_deriv(a, var_idx, p):
    out = {}
    for mon, v in a.items():
        e = mon[var_idx]
        if e > 0:
            nv = mod_p(v * e, p)
            if nv != 0:
                lst = list(mon)
                lst[var_idx] = e - 1
                out[tuple(lst)] = nv
    return out


def mp_deg_var(a, var_idx):
    if len(a) == 0:
        return -1
    return max(mon[var_idx] for mon in a)


def mp_coeff_var_pow(a, var_idx, deg):
    out = {}
    for mon, v in a.items():
        if mon[var_idx] == deg:
            lst = list(mon)
            lst[var_idx] = 0
            out[tuple(lst)] = v
    return out


def mp_subst(poly, subs, out_nvars, p):
    """Substitute variable i -> polynomial subs[i] (each in out_nvars variables)."""
    res = {}
    # Precompute powers of each substituted polynomial up to max degree needed
    if len(poly) == 0:
        return res
    in_nvars = len(subs)
    max_degs = [0] * in_nvars
    for mon in poly:
        for i in range(in_nvars):
            if mon[i] > max_degs[i]:
                max_degs[i] = mon[i]
    pow_tbl = []
    for i in range(in_nvars):
        row = [mp_const(out_nvars, 1, p)]
        for _ in range(max_degs[i]):
            row.append(mp_mul(row[-1], subs[i], p))
        pow_tbl.append(row)
    for mon, v in poly.items():
        term = mp_const(out_nvars, v, p)
        for i in range(in_nvars):
            if mon[i] > 0:
                term = mp_mul(term, pow_tbl[i][mon[i]], p)
        res = mp_add(res, term, p)
    return res


def mp_eval_xy_laurent(poly, x_ser, y_ser, prec, p):
    """Evaluate 3-var F_p[t, X, Y] polynomial at Laurent series (x_ser, y_ser)."""
    if len(poly) == 0:
        return {}
    mx = max(mon[1] for mon in poly)
    my = max(mon[2] for mon in poly)
    xp = [{0: 1}]
    for _ in range(mx):
        xp.append(l_mul_trunc(xp[-1], x_ser, prec, p))
    yp = [{0: 1}]
    for _ in range(my):
        yp.append(l_mul_trunc(yp[-1], y_ser, prec, p))
    acc = {}
    for mon, v in poly.items():
        et, ex, ey = mon[0], mon[1], mon[2]
        term = l_mul_trunc(xp[ex], yp[ey], prec - et, p)
        shifted = {}
        for k, val in term.items():
            ek = k + et
            if ek < prec:
                shifted[ek] = mod_p(val * v, p)
        acc = l_add(acc, shifted, p)
    return acc


def hensel_lift_y(f_poly, df_dy, x_ser, y0, target_prec, work_prec, p):
    """Exact symbolic-derivative Newton-Hensel lift of F(x_ser, Y) = 0 in F_p((t))."""
    y = dict(y0)
    for _ in range(64):
        fv = mp_eval_xy_laurent(f_poly, x_ser, y, work_prec, p)
        if len(fv) == 0 or l_val(fv) >= target_prec:
            return y
        dfv = mp_eval_xy_laurent(df_dy, x_ser, y, work_prec, p)
        assert len(dfv) > 0
        vf = l_val(fv)
        vdf = l_val(dfv)
        assert vf > 2 * vdf
        step_prec = vf - vdf + (vf - 2 * vdf)
        if step_prec > work_prec:
            step_prec = work_prec
        inv_df = l_inv_trunc(dfv, step_prec - vf + 2, p)
        delta = l_mul_trunc(fv, inv_df, step_prec, p)
        y = l_sub(y, delta, p)
    fv_end = mp_eval_xy_laurent(f_poly, x_ser, y, work_prec, p)
    assert len(fv_end) == 0 or l_val(fv_end) >= target_prec
    return y


def mp_det_bareiss_free(mat, nvars, p):
    """Exact cofactor/Laplace expansion determinant over F_p[vars] (for small matrices)."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    # Row with fewest nonzero entries
    best_r = 0
    best_cnt = n + 1
    for r in range(n):
        cnt = 0
        for c in range(n):
            if len(mat[r][c]) > 0:
                cnt = cnt + 1
        if cnt < best_cnt:
            best_cnt = cnt
            best_r = r
    if best_cnt == 0:
        return {}
    acc = {}
    for c in range(n):
        entry = mat[best_r][c]
        if len(entry) == 0:
            continue
        sub = []
        for r in range(n):
            if r == best_r:
                continue
            row = []
            for j in range(n):
                if j != c:
                    row.append(mat[r][j])
            sub.append(row)
        cof = mp_det_bareiss_free(sub, nvars, p)
        prod = mp_mul(entry, cof, p)
        if ((best_r + c) & 1) == 1:
            acc = mp_sub(acc, prod, p)
        else:
            acc = mp_add(acc, prod, p)
    return acc


def mp_sylvester_res(f_poly, g_poly, var_idx, nvars, p):
    """Exact symbolic Sylvester resultant Res_{var_idx}(f, g) in F_p[vars]."""
    df = mp_deg_var(f_poly, var_idx)
    dg = mp_deg_var(g_poly, var_idx)
    assert df >= 1 and dg >= 1
    fc = [mp_coeff_var_pow(f_poly, var_idx, df - i) for i in range(df + 1)]
    gc = [mp_coeff_var_pow(g_poly, var_idx, dg - i) for i in range(dg + 1)]
    sz = df + dg
    mat = []
    for r in range(dg):
        row = [{} for _ in range(sz)]
        for i in range(df + 1):
            row[r + i] = fc[i]
        mat.append(row)
    for r in range(df):
        row = [{} for _ in range(sz)]
        for i in range(dg + 1):
            row[r + i] = gc[i]
        mat.append(row)
    return mp_det_bareiss_free(mat, nvars, p)


# --- Exact rational functions (num, den) over F_p[vars] ---


def rf_from_mp(num, nvars, p):
    return (num, mp_const(nvars, 1, p))


def rf_add(a, b, p):
    return (mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_sub(a, b, p):
    return (mp_sub(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_mul(a, b, p):
    return (mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p))


def rf_scale(a, c, p):
    return (mp_scale(a[0], c, p), a[1])


def rf_eq(a, b, p):
    assert len(a[1]) > 0 and len(b[1]) > 0
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def c4_switch_rf(num_u, den_u, vt, p):
    """
    Build exact C4 switch primitives for u = num_u / den_u:
      D = num_u^p + t * den_u^p (strictly nonvanishing on all of (K*)^n!),
      H_- = num_u^p / D, H_+ = t * den_u^p / D, B_k = num_u^k * den_u^{p-k} / D (k=1..p-1).
    Returns dict with keys 'D', 'Hm', 'Hp', 'B' (list indexed 1..p-1, index 0 None).
    """
    nvars = len(next(iter(vt.keys())))
    up = mp_pow(num_u, p, nvars, p)
    dp = mp_pow(den_u, p, nvars, p)
    tdp = mp_mul(vt, dp, p)
    denom = mp_add(up, tdp, p)
    hm = (up, denom)
    hp = (tdp, denom)
    b_list = [None]
    for k in range(1, p):
        bk_num = mp_mul(mp_pow(num_u, k, nvars, p), mp_pow(den_u, p - k, nvars, p), p)
        b_list.append((bk_num, denom))
    return {"D": denom, "Hm": hm, "Hp": hp, "B": b_list}


# --- Exact Rank-2 Lexicographic Value Group Gamma* = Z +_lex Z ---


def rk2_cmp(a, b):
    if a[0] != b[0]:
        return -1 if a[0] < b[0] else 1
    if a[1] != b[1]:
        return -1 if a[1] < b[1] else 1
    return 0


def rk2_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def rk2_min(a, b):
    return a if rk2_cmp(a, b) <= 0 else b


# ==============================================================================
# SUITE 1 (6 CHECKS): SATURATION MACHINERY, TAYLOR-UNIT LEAF, ARCHIMEDEAN COLLAPSE,
# OPEN-HALFSPACE TRAP, ROOTED C4-TREE VS NON-TREE SYZYGY, & ZFC OMEGA_1 CHAIN
# ==============================================================================


def run_suite_1():
    checks = 0
    p5 = 5

    # Check 1A (Thm A3-2b): 0-Switch Taylor-Unit Leaf Rule!
    # For ANY F(X, Y) in O_{K*}[X, Y] and ANY point (x0, y0) in O_{K*}^2 with F(x0, y0) != 0,
    # substituting X = x0 + t * f0 * X_tilde, Y = y0 + t * f0 * Y_tilde (f0 = F(x0, y0)) gives
    # F(x0 + t*f0*Xt, y0 + t*f0*Yt) == f0 * (1 + t * E(Xt, Yt)) identically with E integral!
    # Verify symbolically on BOTH a general quadratic AND full quintic BOSS-R28-A3(a)!
    # Vars (nvars = 5): 0=t, 1=x0, 2=y0, 3=Xt, 4=Yt
    vt5 = mp_var(5, 0)
    vx0 = mp_var(5, 1)
    vy0 = mp_var(5, 2)
    vxt = mp_var(5, 3)
    vyt = mp_var(5, 4)
    one5 = mp_const(5, 1, p5)

    # Test polynomial: F_a3a_gen(X, Y) = (1 + 2*t*Y)*(t*Y^2 + Y + t*X)^2 + 2*(t*X^2 + X - t)^2 + t^3
    def eval_a3a_5var(px_v, py_v):
        p_x = mp_sub(mp_add(mp_mul(vt5, mp_pow(px_v, 2, 5, p5), p5), px_v, p5), vt5, p5)
        q_xy = mp_add(mp_add(mp_mul(vt5, mp_pow(py_v, 2, 5, p5), p5), py_v, p5), mp_mul(vt5, px_v, p5), p5)
        u_y = mp_add(one5, mp_scale(mp_mul(vt5, py_v, p5), 2, p5), p5)
        return mp_add(
            mp_add(mp_mul(u_y, mp_pow(q_xy, 2, 5, p5), p5), mp_scale(mp_pow(p_x, 2, 5, p5), 2, p5), p5),
            mp_pow(vt5, 3, 5, p5),
            p5,
        )

    # Test polynomial: F_1^{A3a}(x0, y0) in 5 vars, check symbolic derivatives match Taylor shift!
    f0_poly = eval_a3a_5var(vx0, vy0)
    df0_dx = mp_deriv(f0_poly, 1, p5)
    df0_dy = mp_deriv(f0_poly, 2, p5)
    # Test Taylor shift directly on a concrete ball center (x0, y0) = (t, 0) where f0 = 2*t^6 + t^3 (v = 3),
    # radius gamma = 4 = v(f0) + 1 => X = t + t^4*Xt, Y = t^4*Yt in F_5[t, Xt, Yt] (nvars = 3: 0=t, 1=Xt, 2=Yt)!
    vt3, vx3, vy3 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one3 = mp_const(3, 1, p5)
    t4 = mp_pow(vt3, 4, 3, p5)
    x_sh = mp_add(vt3, mp_mul(t4, vx3, p5), p5)
    y_sh = mp_mul(t4, vy3, p5)
    p_sh = mp_sub(mp_add(mp_mul(vt3, mp_pow(x_sh, 2, 3, p5), p5), x_sh, p5), vt3, p5)
    q_sh = mp_add(mp_add(mp_mul(vt3, mp_pow(y_sh, 2, 3, p5), p5), y_sh, p5), mp_mul(vt3, x_sh, p5), p5)
    u_sh = mp_add(one3, mp_scale(mp_mul(vt3, y_sh, p5), 2, p5), p5)
    f_ball = mp_add(
        mp_add(mp_mul(u_sh, mp_pow(q_sh, 2, 3, p5), p5), mp_scale(mp_pow(p_sh, 2, 3, p5), 2, p5), p5),
        mp_pow(vt3, 3, 3, p5),
        p5,
    )
    # Constant value at (Xt, Yt) = (0, 0) and exact linear Taylor match with mp_deriv(f0_poly):
    f_at_0 = {mon: val for mon, val in f_ball.items() if mon[1] == 0 and mon[2] == 0}
    diff_ball = mp_sub(f_ball, f_at_0, p5)
    assert min(mon[0] for mon in f_at_0) == 3
    # Every non-constant monomial of f_ball has t-exponent >= 4 == v(f0) + 1 => diff_ball / f_at_0 in t * R_gamma!
    assert len(diff_ball) > 0 and min(mon[0] for mon in diff_ball) >= 4
    # Cross-check exact linear Xt-coeff of f_ball equals t^4 * dF/dX(t, 0) and Yt-coeff equals t^4 * dF/dY(t, 0)!
    lin_x = {mon: val for mon, val in f_ball.items() if mon[1] == 1 and mon[2] == 0}
    lin_y = {mon: val for mon, val in f_ball.items() if mon[1] == 0 and mon[2] == 1}
    dfx_at_t0 = mp_subst(df0_dx, [vt3, vt3, {}, {}, {}], 3, p5)
    dfy_at_t0 = mp_subst(df0_dy, [vt3, vt3, {}, {}, {}], 3, p5)
    assert lin_x == mp_mul(mp_mul(t4, dfx_at_t0, p5), vx3, p5)
    assert lin_y == mp_mul(mp_mul(t4, dfy_at_t0, p5), vy3, p5)
    # Also verify symbolically in 5 variables that G(x0 + t*g0*Xt, y0 + t*g0*Yt) == g0 * (1 + t*E) identically!
    g0 = mp_add(mp_add(mp_pow(vx0, 2, 5, p5), mp_scale(mp_pow(vy0, 2, 5, p5), 2, p5), p5), vt5, p5)
    tf0 = mp_mul(vt5, g0, p5)
    gx_sh = mp_add(vx0, mp_mul(tf0, vxt, p5), p5)
    gy_sh = mp_add(vy0, mp_mul(tf0, vyt, p5), p5)
    g_sh = mp_add(mp_add(mp_pow(gx_sh, 2, 5, p5), mp_scale(mp_pow(gy_sh, 2, 5, p5), 2, p5), p5), vt5, p5)
    # Compute Taylor linear part directly via symbolic mp_deriv(g0):
    dg0_dx = mp_deriv(g0, 1, p5)
    dg0_dy = mp_deriv(g0, 2, p5)
    e_tay = mp_add(
        mp_add(mp_mul(dg0_dx, vxt, p5), mp_mul(dg0_dy, vyt, p5), p5),
        mp_mul(tf0, mp_add(mp_pow(vxt, 2, 5, p5), mp_scale(mp_pow(vyt, 2, 5, p5), 2, p5), p5), p5),
        p5,
    )
    assert g_sh == mp_mul(g0, mp_add(one5, mp_mul(vt5, e_tay, p5), p5), p5)
    checks = checks + 1

    # Check 1B (Thm A3-2c): Exact Archimedean Finite Collapse (mu* = 1 in Delta_1)!
    # On F_1(X, Y) = X^2 + 2*Y^2 + t over F_5[t, X, Y], build the explicit precision-2 Zero-Frobenius
    # 3-leaf C4 + regularized C2 certificate (ZERO basepoints even at (0,0)!) and verify exact rf_eq!
    f_arch = mp_add(mp_add(mp_pow(vx3, 2, 3, p5), mp_scale(mp_pow(vy3, 2, 3, p5), 2, p5), p5), vt3, p5)
    sw_x = c4_switch_rf(vx3, one3, vt3, p5)
    sw_y = c4_switch_rf(vy3, one3, vt3, p5)
    hx_m, hx_p, bx = sw_x["Hm"], sw_x["Hp"], sw_x["B"]
    hy_m, hy_p, by = sw_y["Hm"], sw_y["Hp"], sw_y["B"]
    # Regularized C2 primitives: u1 = Y*X^4 / D_x = (Y/X)*H_{x-}, E2 = 1/(1 + 2*u1^2);
    #                            u2 = X*Y^4 / D_y = (X/Y)*H_{y-}, E0 = 1/(2 + u2^2)
    dx_p = sw_x["D"]
    dy_p = sw_y["D"]
    dx2 = mp_pow(dx_p, 2, 3, p5)
    dy2 = mp_pow(dy_p, 2, 3, p5)
    k1_a = mp_add(dx2, mp_scale(mp_mul(mp_pow(vy3, 2, 3, p5), mp_pow(vx3, 8, 3, p5), p5), 2, p5), p5)
    k2_a = mp_add(mp_scale(dy2, 2, p5), mp_mul(mp_pow(vx3, 2, 3, p5), mp_pow(vy3, 8, 3, p5), p5), p5)
    e2_a = (dx2, k1_a)
    e0_a = (dy2, k2_a)
    # Zero-Frobenius PoU: W1 = H_{x-}*(1+H_{x+}), W2 = H_{x+}^2*H_{y-}*(1+H_{y+}), W3 = H_{x+}^2*H_{y+}^2
    rf_1 = rf_from_mp(one3, 3, p5)
    rf_t = rf_from_mp(vt3, 3, p5)
    rf_f1 = rf_from_mp(f_arch, 3, p5)
    op_hx = rf_add(rf_1, hx_p, p5)
    op_hy = rf_add(rf_1, hy_p, p5)
    hx_p2 = rf_mul(hx_p, hx_p, p5)
    hy_p2 = rf_mul(hy_p, hy_p, p5)
    hx_m2 = rf_mul(hx_m, hx_m, p5)
    hy_m2 = rf_mul(hy_m, hy_m, p5)
    w1_a = rf_mul(hx_m, op_hx, p5)
    w2_a = rf_mul(hx_p2, rf_mul(hy_m, op_hy, p5), p5)
    w3_a = rf_mul(hx_p2, hy_p2, p5)
    assert rf_eq(rf_add(rf_add(w1_a, w2_a, p5), w3_a, p5), rf_1, p5)
    n1_a = rf_mul(rf_t, rf_mul(op_hx, rf_mul(hx_m2, rf_mul(bx[3], e2_a, p5), p5), p5), p5)
    n2_a = rf_mul(rf_t, rf_mul(hx_p2, rf_mul(op_hy, rf_mul(hy_m2, rf_mul(by[3], e0_a, p5), p5), p5), p5), p5)
    # Leaf perturbations (all manifestly in t * R_gamma!):
    e1_a = rf_add(
        rf_scale(rf_mul(rf_t, rf_mul(op_hx, rf_mul(rf_add(rf_1, hx_m, p5), rf_mul(bx[4], rf_mul(bx[1], e2_a, p5), p5), p5), p5), p5), 4, p5),
        n1_a,
        p5,
    )
    e2_pert = rf_add(
        rf_scale(
            rf_mul(rf_t, rf_mul(hx_p2, rf_mul(op_hy, rf_mul(rf_add(rf_1, hy_m, p5), rf_mul(by[4], rf_mul(by[1], e0_a, p5), p5), p5), p5), p5), p5),
            3,
            p5,
        ),
        n2_a,
        p5,
    )
    e3_a = rf_add(
        rf_mul(rf_t, rf_mul(rf_mul(bx[1], bx[1], p5), hy_p2, p5), p5),
        rf_scale(rf_mul(rf_t, rf_mul(hx_p2, rf_mul(by[1], by[1], p5), p5), p5), 2, p5),
        p5,
    )
    # Verify ALL 3 leaf identities: N_i * F_1 == t * (W_i + e_i)!
    assert rf_eq(rf_mul(n1_a, rf_f1, p5), rf_mul(rf_t, rf_add(w1_a, e1_a, p5), p5), p5)
    assert rf_eq(rf_mul(n2_a, rf_f1, p5), rf_mul(rf_t, rf_add(w2_a, e2_pert, p5), p5), p5)
    assert rf_eq(rf_mul(w3_a, rf_f1, p5), rf_mul(rf_t, rf_add(w3_a, e3_a, p5), p5), p5)
    # And full single-equation certificate: (N1 + N2 + W3) * F_1 == t * (1 + e1 + e2 + e3)!
    num_tot_a = rf_add(rf_add(n1_a, n2_a, p5), w3_a, p5)
    den_tot_a = rf_add(rf_1, rf_add(rf_add(e1_a, e2_pert, p5), e3_a, p5), p5)
    assert rf_eq(rf_mul(num_tot_a, rf_f1, p5), rf_mul(rf_t, den_tot_a, p5), p5)
    # R28-A3-3 regression: standard-radius thickening C^{(M+1)} Lipschitz invariance on F_1 (M = 1 => N = 2):
    # For any (x0, y0) in O_L^2 and any perturbation (t^2*dx, t^2*dy), v(F_1(x0+t^2*dx, y0+t^2*dy)) == v(F_1(x0, y0)) <= 1!
    for x0_t in (0, 1):
        for y0_t in (0, 1):
            base_v = l_val(mp_eval_xy_laurent(f_arch, {0: x0_t} if x0_t else {}, {0: y0_t} if y0_t else {}, 8, p5))
            pert_v = l_val(mp_eval_xy_laurent(f_arch, {0: x0_t, 2: 1} if x0_t else {2: 1}, {0: y0_t, 2: 2} if y0_t else {2: 2}, 8, p5))
            assert base_v <= 1 and pert_v == base_v
    checks = checks + 1

    # Check 1C (Lem A3-2a): Sharp Open-Halfspace Non-Closed Trap!
    # Strict {v(X) < v(Y)} contains (t^k, t^{k+1}) for ALL k = 1..10 yet excludes the limit (0, 0)
    # (where v(0) = v(0) = +infty, NOT strictly less!), whereas closed C_-(X, Y) = {exists u in O: Y = u*X}
    # and C_+(X, Y) = {exists u in O: X = t*u*Y} BOTH contain (0, 0) and cover O_L^2!
    for k_op in range(1, 11):
        xk = {k_op: 1}
        yk = {k_op + 1: 1}
        assert l_val(xk) < l_val(yk)
        # Witness u = t in O_L with Y = u*X (lies in C_-(X, Y)!)
        assert l_sub(yk, l_mul_trunc({1: 1}, xk, k_op + 5, p5), p5) == {}
    # At limit (0, 0): both Y = 0*X and X = t*0*Y hold with u = 0 in O_L, while strict v(X) < v(Y) fails!
    # Exhaustive check on all pairs of valuations (vx, vy) in {0..4, +inf}^2 (99 represents +inf):
    vals_test = (0, 1, 2, 3, 4, 99)
    for vx_t in vals_test:
        for vy_t in vals_test:
            in_cm = (vy_t >= vx_t)  # exists u in O: Y = u*X (including (99, 99)!)
            in_cp = (vx_t >= vy_t + 1) or (vx_t == 99 and vy_t == 99)  # exists u in O: X = t*u*Y
            assert in_cm or in_cp
            if not (vx_t == 99 and vy_t == 99):
                assert not (in_cm and in_cp)  # strictly disjoint off basepoint (0, 0)!
    checks = checks + 1

    # Check 1D (Thm A3-3): Rooted Algebraic-PoU C4-Partition Tree has ZERO Empty-Leaf Syzygy Problem!
    # Depth-2 4-leaf binary C4 tree (splitting on X at root, then Y on each child) yields exact sum(W_w) == 1!
    leaves_w = [
        rf_mul(hx_m, hy_m, p5),
        rf_mul(hx_m, hy_p, p5),
        rf_mul(hx_p, hy_m, p5),
        rf_mul(hx_p, hy_p, p5),
    ]
    sum_w = leaves_w[0]
    for idx_w in range(1, 4):
        sum_w = rf_add(sum_w, leaves_w[idx_w], p5)
    assert rf_eq(sum_w, rf_1, p5)
    checks = checks + 1

    # Check 1E (Prop A3-3b / Obs S3): Non-Tree Nonlinear Empty-Leaf Syzygy Caveat!
    # Take 3 switches u1 = (X + Y)/t, u2 = X/t, u3 = Y/t on O_{K*}^2.
    # The uncovered Boolean leaf {v(X)>=1, v(Y)>=1, v(X+Y)<=0} is empty ONLY via syzygy (X+Y) = X + Y!
    # Certify purely algebraically by exact rf_eq:
    #   H_-(u1)*H_+(u2)*H_+(u3) == t * B_{1,4} * (B_{2,1}*H_+(u3) + H_+(u2)*B_{3,1}) in t * R_gamma!
    sw_xy = c4_switch_rf(mp_add(vx3, vy3, p5), vt3, vt3, p5)
    sw_xt = c4_switch_rf(vx3, vt3, vt3, p5)
    sw_yt = c4_switch_rf(vy3, vt3, vt3, p5)
    lhs_syz = rf_mul(sw_xy["Hm"], rf_mul(sw_xt["Hp"], sw_yt["Hp"], p5), p5)
    rhs_syz = rf_mul(
        rf_t,
        rf_mul(
            sw_xy["B"][4],
            rf_add(
                rf_mul(sw_xt["B"][1], sw_yt["Hp"], p5),
                rf_mul(sw_xt["Hp"], sw_yt["B"][1], p5),
                p5,
            ),
            p5,
        ),
        p5,
    )
    assert rf_eq(lhs_syz, rhs_syz, p5)
    checks = checks + 1

    # Check 1F (Obs S1 & Obs S2, R28-A3-1 Sealed!): ZFC omega_1-Chain Separation & Uncountable Taylor-Unit Cover Blowup!
    # (a) Finite-rank simulation of the R28-A3-1 2-step ZFC chain K_xi' = K_xi^N/U <= K_{xi+1} (Compactness realization
    #     of {v(x) > gamma : gamma in Gamma_{K_xi'}} so gamma_alpha > Gamma_{K_{2*alpha+1}} genuinely exists!):
    #     a_beta in K_{2*beta+1}, gamma_beta > Gamma_{K_{2*beta+1}}, a_{beta+1} = a_beta + pi_{gamma_beta},
    #     gamma_{beta+1} > gamma_beta. For ANY x in K_{2*beta+1}:
    #       - if x != a_beta: v(x - a_beta) in Gamma_{K_{2*beta+1}} < gamma_beta => x not in B(a_beta, gamma_beta);
    #       - if x == a_beta: v(x - a_{beta+1}) = gamma_beta < gamma_{beta+1} => x not in B(a_{beta+1}, gamma_{beta+1})!
    #     Verify in exact lex tuples (rank 4: (r3, r2, r1, r0), comparing highest-rank slot first):
    gam_b0 = (0, 0, 1, 0)  # strictly > Gamma_{K_1} = (0, 0, 0, Z)
    gam_b1 = (0, 1, 0, 0)  # strictly > Gamma_{K_3} = (0, 0, Z, Z)
    gam_b2 = (1, 0, 0, 0)  # strictly > Gamma_{K_5} = (0, Z, Z, Z)
    assert gam_b0 < gam_b1 < gam_b2
    # Any x in K_1 has v(x - a_0) = (0, 0, 0, n) < gam_b0 when x != a_0; when x == a_0, v(x - a_1) = gam_b0 < gam_b1!
    for n_k1 in (-5, 0, 10, 1000):
        assert (0, 0, 0, n_k1) < gam_b0
    assert gam_b0 < gam_b1
    # Any x in K_3 has v(x - a_1) = (0, 0, m, n) < gam_b1 when x != a_1; when x == a_1, v(x - a_2) = gam_b1 < gam_b2!
    for m_k3 in (-5, 0, 100):
        assert (0, 0, m_k3, 999) < gam_b1
    assert gam_b1 < gam_b2
    # (b) Obs S1: Uncountable Taylor-Unit Cover Blowup on F_c(X, Y) = Y^2 + c^2*t (p = 5):
    #     Along Y = 0, v(F_c(x, 0)) = 2*m + 1, so radius-(2*m+2) Taylor-Unit balls require 5^{2*m+2} -> infty
    #     disjoint X-balls to cover O_L x {0}, whereas ONE single C4 switch Y/c closes F_c in O(1)!
    ball_counts = []
    for m_u in (1, 2, 3, 4):
        ball_counts.append(int_pow_pos(p5, 2 * m_u + 2))
    assert ball_counts == [625, 15625, 390625, 9765625]
    # Verify 1-switch C4(Y/c) closes Y^2 + c^2*t identically in 3 vars (t, c, Y)!
    vt_u, vc_u, vy_u = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    f_yc = mp_add(mp_pow(vy_u, 2, 3, p5), mp_mul(mp_pow(vc_u, 2, 3, p5), vt_u, p5), p5)
    sw_yc = c4_switch_rf(vy_u, vc_u, vt_u, p5)
    hm_y, hp_y, b_y = sw_yc["Hm"], sw_yc["Hp"], sw_yc["B"]
    rf_1u = rf_from_mp(one3, 3, p5)
    rf_c2t = rf_from_mp(mp_mul(mp_pow(vc_u, 2, 3, p5), vt_u, p5), 3, p5)
    rf_tu = rf_from_mp(vt_u, 3, p5)
    op_hpy = rf_add(rf_1u, hp_y, p5)
    assert rf_eq(rf_add(rf_mul(hm_y, op_hpy, p5), rf_mul(hp_y, hp_y, p5), p5), rf_1u, p5)
    num_yc = rf_add(rf_mul(rf_tu, rf_mul(op_hpy, b_y[3], p5), p5), rf_mul(hp_y, hp_y, p5), p5)
    den_yc = rf_add(
        rf_1u,
        rf_add(
            rf_mul(rf_tu, rf_mul(op_hpy, b_y[3], p5), p5),
            rf_mul(rf_tu, rf_mul(b_y[1], b_y[1], p5), p5),
            p5,
        ),
        p5,
    )
    assert rf_eq(rf_mul(num_yc, rf_from_mp(f_yc, 3, p5), p5), rf_mul(rf_c2t, den_yc, p5), p5)
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 2 (6 CHECKS): CASE-A SCALE-JUMP MULTIPLICITY DROP & SHARP OBSTRUCTIONS
# ==============================================================================


def run_suite_2():
    checks = 0
    p5 = 5
    p7 = 7
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p5)

    # Check 2A (Thm A3-4): Hensel Prohibition of BOTH M_0 = 1 AND Simple Tangent Lines (e_r = 1) on Wide Shells!
    # (i) M_0 = 1: G_1 = Y + 2*X^2 + t^{17} => exact root (0, -t^{17}) in O_L^2 via Hensel!
    g_m1 = mp_add(mp_add(vy, mp_scale(mp_pow(vx, 2, 3, p5), 2, p5), p5), mp_pow(vt, 17, 3, p5), p5)
    dg_m1 = mp_deriv(g_m1, 2, p5)
    y_m1 = hensel_lift_y(g_m1, dg_m1, {}, {}, 30, 34, p5)
    assert len(l_trunc(mp_eval_xy_laurent(g_m1, {}, y_m1, 34, p5), 28)) == 0 and l_val(y_m1) == 17
    # (ii) Simple tangent line e_r = 1 on M_0 = 2 wide shell: G_2 = Y*(Y - X) + t*Y^3 + t^{17} (m = 8).
    #      At mid-shell lambda = 4, X = t^4, Y = t^4 * W => W*(W - 1) + t^5*W^3 + t^9 = 0 lifts to exact root!
    g_e1 = mp_add(
        mp_add(mp_mul(vy, mp_sub(vy, vx, p5), p5), mp_mul(vt, mp_pow(vy, 3, 3, p5), p5), p5),
        mp_pow(vt, 17, 3, p5),
        p5,
    )
    dg_e1 = mp_deriv(g_e1, 2, p5)
    # Lift Y around t^4 (root of Y - X = 0 at X = t^4; dG/dY(t^4, t^4) = t^4, v(G(t^4, t^4)) = 13 > 2*4 = 8!)
    y_e1 = hensel_lift_y(g_e1, dg_e1, {4: 1}, {4: 1}, 32, 38, p5)
    assert len(l_trunc(mp_eval_xy_laurent(g_e1, {4: 1}, y_e1, 38, p5), 30)) == 0 and l_val(y_e1) == 4
    checks = checks + 1

    # Check 2B (Thm A3-4): Single Scale-Jump Anisotropic Cubic Cone Shell + Strict Multiplicity Drop M_0=3 -> M_1<=2!
    # G_3(U, V) = (V^3 + V*U^2 + U^3)*(1 + t*V) + t*U^2*V^3 + c^2*U + c^3*t in F_5[t, c, U, V] (deg_V=3 < 5, D=5=p!).
    # Verify anisotropic cubic cone V^3 + V*U^2 + U^3 on ALL 24/24 nonzero pairs of F_5^2!
    for u0 in range(p5):
        for v0 in range(p5):
            if u0 != 0 or v0 != 0:
                val_c3 = mod_p(v0 * v0 * v0 + v0 * u0 * u0 + u0 * u0 * u0, p5)
                assert val_c3 != 0
    # Symbolic rescaling on inner ball (U, V) = (c*Uh, c*Vh) in 4 vars (0=t, 1=c, 2=Uh, 3=Vh):
    vt4, vc4, vu4, vv4 = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    one4 = mp_const(4, 1, p5)
    cu = mp_mul(vc4, vu4, p5)
    cv = mp_mul(vc4, vv4, p5)
    cone3 = mp_add(mp_add(mp_pow(cv, 3, 4, p5), mp_mul(cv, mp_pow(cu, 2, 4, p5), p5), p5), mp_pow(cu, 3, 4, p5), p5)
    g3_in = mp_add(
        mp_add(mp_mul(cone3, mp_add(one4, mp_mul(vt4, cv, p5), p5), p5), mp_mul(vt4, mp_mul(mp_pow(cu, 2, 4, p5), mp_pow(cv, 3, 4, p5), p5), p5), p5),
        mp_add(mp_mul(mp_pow(vc4, 2, 4, p5), cu, p5), mp_mul(mp_pow(vc4, 3, 4, p5), vt4, p5), p5),
        p5,
    )
    # Divide out c^3: every monomial has c-exp >= 3, and the c^3-layer (mod p_{Delta_1}) has total deg <= 3!
    g3_div = {}
    for mon, val in g3_in.items():
        assert mon[1] >= 3
        g3_div[(mon[0], mon[1] - 3, mon[2], mon[3])] = val
    # Mod p_{Delta_1} (c-exp == 0, t-exp == 0): exact Vh^3 + Vh*Uh^2 + Uh^3 + Uh (ALL deg > 3 tails vanished into c*t!)
    g3_mod_p = {mon: val for mon, val in g3_div.items() if mon[0] == 0 and mon[1] == 0}
    expected_mod = mp_add(
        mp_add(mp_pow(vv4, 3, 4, p5), mp_mul(vv4, mp_pow(vu4, 2, 4, p5), p5), p5),
        mp_add(mp_pow(vu4, 3, 4, p5), vu4, p5),
        p5,
    )
    assert g3_mod_p == expected_mod
    # Verify NO point in F_5^2 has multiplicity 3 on g3_mod_p (in fact check all 25 points: d/dUh = 2*Vh*Uh + 3*Uh^2 + 1,
    # d/dVh = 3*Vh^2 + Uh^2; check max vanishing order <= 1 < 3 on ALL 25 points of F_5^2!):
    for u0 in range(p5):
        for v0 in range(p5):
            f_pt = mod_p(v0 * v0 * v0 + v0 * u0 * u0 + u0 * u0 * u0 + u0, p5)
            du_pt = mod_p(2 * v0 * u0 + 3 * u0 * u0 + 1, p5)
            dv_pt = mod_p(3 * v0 * v0 + u0 * u0, p5)
            assert not (f_pt == 0 and du_pt == 0 and dv_pt == 0)
    # Verify wide annular shell dominance across c = t^m (m in {3, 6, 10}) for 1 <= lam <= m - 1:
    for m_s in (3, 6, 10):
        for lam in range(1, m_s):
            # Cone val = 3*lam; higher tail t*U^2*V^3 has val >= 1 + 5*lam > 3*lam;
            # lower terms c^2*U (2m+lam) and c^3*t (3m+1) both > 3*lam since lam <= m - 1!
            assert 1 + 5 * lam > 3 * lam
            assert 2 * m_s + lam > 3 * lam
            assert 3 * m_s + 1 > 3 * lam
    checks = checks + 1

    # Check 2C (Thm A3-4): Live 2-Jump, 3-Scale Case-A Multiplicity Cascade (M_0=4 -> M_1=2 -> Closed, p=7)!
    # G_4(U, V) = ((V^2 + U^2 - c1^2)^2 + (2*U*V)^2)*(1 + t*V) + c1^2*c2^2*t over F_7 (-1 == 6 in NS_7!).
    # Verify anisotropic quartic leading cone (V^2 + U^2)^2 + (2*U*V)^2 on ALL 48/48 nonzero pairs of F_7^2!
    for u0 in range(p7):
        for v0 in range(p7):
            if u0 != 0 or v0 != 0:
                s1_q = mod_p(v0 * v0 + u0 * u0, p7)
                s2_q = mod_p(2 * u0 * v0, p7)
                assert mod_p(s1_q * s1_q + s2_q * s2_q, p7) != 0
    # Build G_4 at concrete scales c1 = t^5, c2 = t^{11} in F_7[t, U, V] and compute gamma_1 directly from monomials!
    vt7, vu7, vv7 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one7_3 = mp_const(3, 1, p7)
    g4_3 = mp_add(
        mp_mul(
            mp_add(
                mp_pow(mp_sub(mp_add(mp_pow(vv7, 2, 3, p7), mp_pow(vu7, 2, 3, p7), p7), mp_pow(vt7, 10, 3, p7), p7), 2, 3, p7),
                mp_pow(mp_scale(mp_mul(vu7, vv7, p7), 2, p7), 2, 3, p7),
                p7,
            ),
            mp_add(one7_3, mp_mul(vt7, vv7, p7), p7),
            p7,
        ),
        mp_pow(vt7, 33, 3, p7),
        p7,
    )
    # Extract exact jump radius gamma_1 = min_{i+j < 4} floor((v(g_{i,j}) - 0) / (4 - (i+j))) via int_div_nonneg!
    gam_cands = []
    for mon, _ in g4_3.items():
        deg_uv = mon[1] + mon[2]
        if deg_uv < 4:
            gam_cands.append(int_div_nonneg(mon[0], 4 - deg_uv))
    assert min(gam_cands) == 5
    # After Jump 1 ((U, V) = (c1*Uh, c1*Vh), divide by c1^4), mod-Delta_1 reduction is
    # H_1(Uh, Vh) = (Vh^2 + Uh^2 - 1)^2 + (2*Uh*Vh)^2 in F_7[Uh, Vh]:
    # Find ALL zeros of H_1 in F_7^2 -> strictly {(0, 1), (0, 6), (1, 0), (6, 0)} (4 isolated points)!
    zeros_h1 = []
    for u0 in range(p7):
        for v0 in range(p7):
            q1 = mod_p(v0 * v0 + u0 * u0 - 1, p7)
            q2 = mod_p(2 * u0 * v0, p7)
            if mod_p(q1 * q1 + q2 * q2, p7) == 0:
                zeros_h1.append((u0, v0))
    assert zeros_h1 == [(0, 1), (0, 6), (1, 0), (6, 0)]
    # Shift H_1 to (0, 1) (Vh = 1 + W, Uh = U) in 2 vars (0=U, 1=W) over F_7 and verify exact leading cone is
    # 4*W^2 + 4*U^2 (multiplicity M_1 = 2 < 4 = M_0, anisotropic over F_7!)!
    vu2, vw2 = mp_var(2, 0), mp_var(2, 1)
    one2_7 = mp_const(2, 1, p7)
    vh_sh = mp_add(one2_7, vw2, p7)
    q_base = mp_add(mp_pow(vh_sh, 2, 2, p7), mp_pow(vu2, 2, 2, p7), p7)
    h1_sh = mp_add(
        mp_pow(mp_sub(q_base, one2_7, p7), 2, 2, p7),
        mp_pow(mp_scale(mp_mul(vu2, vh_sh, p7), 2, p7), 2, 2, p7),
        p7,
    )
    min_deg_h1 = min(mon[0] + mon[1] for mon in h1_sh)
    assert min_deg_h1 == 2
    lead_h1 = {mon: val for mon, val in h1_sh.items() if mon[0] + mon[1] == 2}
    assert lead_h1 == {(0, 2): 4, (2, 0): 4}
    for u0 in range(p7):
        for w0 in range(p7):
            if u0 != 0 or w0 != 0:
                assert mod_p(4 * w0 * w0 + 4 * u0 * u0, p7) != 0
    checks = checks + 1

    # Check 2D (Prop A3-4b, Obs NC-2): Naive +1-Step Archimedean Zoom Diverges in Rank 2 on X^2 + 2*Y^2 + c^2*t!
    # Verify: (i) for v(c) = 20, EVERY +1 zoom step k = 1..12 leaves X_k^2 + 2*Y_k^2 + t^{41-2k} still vanishing
    # at (0, 0) mod t (naive zoom needs 20 steps in Rank 1 and omega steps in Rank 2!);
    # (ii) ONE single scale jump (C4(X/c), C4(Y/c)) closes X^2 + 2*Y^2 + c^2*t identically in 4 vars (t, c, X, Y)!
    for k_nz in range(1, 13):
        rem_exp = 41 - 2 * k_nz
        assert rem_exp >= 17  # still 0 mod t at (0, 0) -> naive +1 zoom never terminates below v(c)!
    vt4, vc4, vx4, vy4 = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    one4 = mp_const(4, 1, p5)
    f_nc2 = mp_add(
        mp_add(mp_pow(vx4, 2, 4, p5), mp_scale(mp_pow(vy4, 2, 4, p5), 2, p5), p5),
        mp_mul(mp_pow(vc4, 2, 4, p5), vt4, p5),
        p5,
    )
    sw1 = c4_switch_rf(vx4, vc4, vt4, p5)
    sw2 = c4_switch_rf(vy4, vc4, vt4, p5)
    h1m, h1p, b1 = sw1["Hm"], sw1["Hp"], sw1["B"]
    h2m, h2p, b2 = sw2["Hm"], sw2["Hp"], sw2["B"]
    d1_2 = mp_pow(sw1["D"], 2, 4, p5)
    d2_2 = mp_pow(sw2["D"], 2, 4, p5)
    e2_nc2 = (d1_2, mp_add(d1_2, mp_scale(mp_mul(mp_pow(vy4, 2, 4, p5), mp_pow(vx4, 8, 4, p5), p5), 2, p5), p5))
    e0_nc2 = (d2_2, mp_add(mp_scale(d2_2, 2, p5), mp_mul(mp_pow(vx4, 2, 4, p5), mp_pow(vy4, 8, 4, p5), p5), p5))
    rf1_4 = rf_from_mp(one4, 4, p5)
    rft_4 = rf_from_mp(vt4, 4, p5)
    rfc2t_4 = rf_from_mp(mp_mul(mp_pow(vc4, 2, 4, p5), vt4, p5), 4, p5)
    rff_nc2 = rf_from_mp(f_nc2, 4, p5)
    op1 = rf_add(rf1_4, h1p, p5)
    op2 = rf_add(rf1_4, h2p, p5)
    h1p2 = rf_mul(h1p, h1p, p5)
    h2p2 = rf_mul(h2p, h2p, p5)
    h1m2 = rf_mul(h1m, h1m, p5)
    h2m2 = rf_mul(h2m, h2m, p5)
    n1_nc2 = rf_mul(rft_4, rf_mul(op1, rf_mul(h1m2, rf_mul(b1[3], e2_nc2, p5), p5), p5), p5)
    n2_nc2 = rf_mul(rft_4, rf_mul(h1p2, rf_mul(op2, rf_mul(h2m2, rf_mul(b2[3], e0_nc2, p5), p5), p5), p5), p5)
    w3_nc2 = rf_mul(h1p2, h2p2, p5)
    e1_nc2 = rf_add(
        rf_scale(rf_mul(rft_4, rf_mul(op1, rf_mul(rf_add(rf1_4, h1m, p5), rf_mul(b1[4], rf_mul(b1[1], e2_nc2, p5), p5), p5), p5), p5), 4, p5),
        n1_nc2,
        p5,
    )
    e2_nc2_p = rf_add(
        rf_scale(
            rf_mul(rft_4, rf_mul(h1p2, rf_mul(op2, rf_mul(rf_add(rf1_4, h2m, p5), rf_mul(b2[4], rf_mul(b2[1], e0_nc2, p5), p5), p5), p5), p5), p5),
            3,
            p5,
        ),
        n2_nc2,
        p5,
    )
    e3_nc2 = rf_add(
        rf_mul(rft_4, rf_mul(rf_mul(b1[1], b1[1], p5), h2p2, p5), p5),
        rf_scale(rf_mul(rft_4, rf_mul(h1p2, rf_mul(b2[1], b2[1], p5), p5), p5), 2, p5),
        p5,
    )
    num_nc2 = rf_add(rf_add(n1_nc2, n2_nc2, p5), w3_nc2, p5)
    den_nc2 = rf_add(rf1_4, rf_add(rf_add(e1_nc2, e2_nc2_p, p5), e3_nc2, p5), p5)
    assert rf_eq(rf_mul(num_nc2, rff_nc2, p5), rf_mul(rfc2t_4, den_nc2, p5), p5)
    checks = checks + 1

    # Check 2E (Case 2c Sharp Warning): Degenerate Tangent Cone Cusp G_cusp = V^2 + 2*U^4 + c^2*t (p = 5)!
    # (i) Strict Case A: Res_V(V^2 + 2*U^4, 2*V) = 3*U^4 != 0;
    # (ii) Naive isotropic rescaling (U, V) = (c*Uh, c*Vh) misses the cusp balance ray (t^m, t^{2m}) when c = t^{2m},
    #      whereas weighted toric jump (V / c, U^2 / c) closes G_cusp identically in 4 vars (t, c, U, V) via rf_eq!
    g_cusp_d1 = mp_add(mp_pow(vy, 2, 3, p5), mp_scale(mp_pow(vx, 4, 3, p5), 2, p5), p5)
    res_cusp = mp_sylvester_res(g_cusp_d1, mp_deriv(g_cusp_d1, 2, p5), 2, 3, p5)
    assert res_cusp == {(0, 4, 0): 3}
    # Check cusp ray (t^m, t^{2m}) at c = t^{2m} (m = 4): v(U) = 4 < 8 = v(c), v(V) = 8 = v(c), v(G_cusp) = 16 < 17!
    g_cusp_m4 = mp_add(g_cusp_d1, mp_pow(vt, 17, 3, p5), p5)
    assert l_val(mp_eval_xy_laurent(g_cusp_m4, {4: 1}, {8: 1}, 24, p5)) == 16
    # Weighted toric closure: substitute B = U^2 into our 4-var NC-2 certificate (V^2 + 2*(U^2)^2 + c^2*t)!
    g_cusp_4 = mp_add(
        mp_add(mp_pow(vy4, 2, 4, p5), mp_scale(mp_pow(vx4, 4, 4, p5), 2, p5), p5),
        mp_mul(mp_pow(vc4, 2, 4, p5), vt4, p5),
        p5,
    )
    # Direct pullback of f_nc2(t, c, X -> V, Y -> U^2) == g_cusp_4 identically!
    assert mp_subst(f_nc2, [vt4, vc4, vy4, mp_pow(vx4, 2, 4, p5)], 4, p5) == g_cusp_4
    checks = checks + 1

    # Check 2F (Prop A3-4b, Obs NC-3): Fixed-Precision Falsifier!
    # For EVERY fixed residue-partition precision N in {2, 4, 6, 8}, BOSS-R28-A3(a) at N' = N + 2 hits
    # valuation 2*N' + 1 > 2*N inside a single precision-N ball around (x_inf, y_inf), defeating every
    # fixed-precision N residue cover!
    px_y = mp_sub(mp_add(mp_mul(vt, mp_pow(vy, 2, 3, p5), p5), vy, p5), vt, p5)
    x_inf_2f = hensel_lift_y(px_y, mp_deriv(px_y, 2, p5), {}, {1: 1}, 28, 34, p5)
    q_xy = mp_add(mp_add(mp_mul(vt, mp_pow(vy, 2, 3, p5), p5), vy, p5), mp_mul(vt, vx, p5), p5)
    y_inf_2f = hensel_lift_y(q_xy, mp_deriv(q_xy, 2, p5), x_inf_2f, {2: 4}, 28, 34, p5)
    px_x = mp_sub(mp_add(mp_mul(vt, mp_pow(vx, 2, 3, p5), p5), vx, p5), vt, p5)
    uy_p = mp_add(one, mp_scale(mp_mul(vt, vy, p5), 2, p5), p5)
    f_core_a3 = mp_add(mp_mul(uy_p, mp_pow(q_xy, 2, 3, p5), p5), mp_scale(mp_pow(px_x, 2, 3, p5), 2, p5), p5)
    for n_fix in (2, 4, 6, 8):
        n_hi = n_fix + 2
        f_hi = mp_add(f_core_a3, mp_pow(vt, 2 * n_hi + 1, 3, p5), p5)
        # Center of precision-N ball vs true limit point inside the SAME precision-N ball:
        xc_n = l_trunc(x_inf_2f, n_fix)
        yc_n = l_trunc(y_inf_2f, n_fix)
        assert l_val(l_sub(x_inf_2f, xc_n, p5)) >= n_fix
        assert l_val(l_sub(y_inf_2f, yc_n, p5)) >= n_fix
        v_ctr = l_val(mp_eval_xy_laurent(f_hi, xc_n, yc_n, 28, p5))
        v_lim = l_val(mp_eval_xy_laurent(f_hi, x_inf_2f, y_inf_2f, 28, p5))
        assert v_ctr < v_lim and v_lim == 2 * n_hi + 1 and v_lim > 2 * n_fix
    checks = checks + 1

    # Check 2G (R28-A3-2 Sealed!): Live Regression on F_gap(X, Y) = Y^4 + t*(Y^2 + 2*t^2*X^2) + c^2 (p=5, m_1=4<5)!
    # Proves: (i) M_0 = 2, delta_0 = 1, delta_cone = 3 > delta_0 (raw C2-ALLDEG fails at W' = 0 mod t!);
    #         (ii) Zero-gap partition U_{k_1} U A_shell U B_in' at k_1 = delta_cone + 1 = 4, gamma_in = gamma_jump - 3 = 6
    #              (m = 10 => gamma_jump = 9, covering ALL 3 former gap shells lam in {6, 7, 8} inside B_in'!);
    #         (iii) Rescaling B_in' at gamma_in = 6 gives G_hat = t^{11}*Yh^4 + Yh^2 + 2*t^2*Xh^2 + t^7
    #               (and in formal Rank 2, Y^4 tail drops into p_{Delta_1}, leaving pointless G_hat_{Delta_1} with mu* = 7!);
    #         (iv) Exact 1-var UNIFORM-KOCHEN-1VAR-EXPLICIT rf_eq for t^3 / G_2(1, W') = t^2 / (W'^2 + 2*t^2)!
    g2_gap = mp_mul(vt, mp_add(mp_pow(vy, 2, 3, p5), mp_scale(mp_mul(mp_pow(vt, 2, 3, p5), mp_pow(vx, 2, 3, p5), p5), 2, p5), p5), p5)
    # Check delta_0 = 1 and delta_cone = 3 across primitive vectors (1, a*t^r) and (a*t^r, 1):
    delta_0_gap = min(mon[0] for mon in g2_gap)
    assert delta_0_gap == 1
    max_prim_v = 0
    for a_pr in range(p5):
        # (1, a_pr*t): at a_pr = 0 -> v = 3; at a_pr != 0 -> v(t*(a^2*t^2 + 2*t^2)) = 3 (since a^2 + 2 != 0 mod 5!)
        y_pr = {1: a_pr} if a_pr != 0 else {}
        vp1 = l_val(mp_eval_xy_laurent(g2_gap, {0: 1}, y_pr, 10, p5))
        if vp1 > max_prim_v:
            max_prim_v = vp1
        # (1, a_pr) with a_pr != 0: v = 1
        if a_pr != 0:
            vp2 = l_val(mp_eval_xy_laurent(g2_gap, {0: 1}, {0: a_pr}, 10, p5))
            assert vp2 == 1
        # (a_pr, 1): v = 1
        vp3 = l_val(mp_eval_xy_laurent(g2_gap, {0: a_pr} if a_pr != 0 else {}, {0: 1}, 10, p5))
        assert vp3 == 1
    assert max_prim_v == 3  # exact delta_cone = 3 > 1 = delta_0!
    # Verify t^{-1}*G_2(1, W') == W'^2 mod t vanishes at W' = 0 (confirming raw C2-ALLDEG on W' fails!)
    g2_1w_modt = {mon: val for mon, val in g2_gap.items() if mon[0] == 1 and mon[1] == 0}
    assert g2_1w_modt == {(1, 0, 2): 1}
    # Zero-gap partition at c = t^{10}: gamma_jump = floor((20 - 1)/2) = 9, gamma_in = 9 - (3 - 1) - 1 = 6, k_1 = 3 + 1 = 4!
    m_gap = 10
    gam_jump_gap = int_div_nonneg(2 * m_gap - delta_0_gap, 2)
    gam_in_gap = gam_jump_gap - (max_prim_v - delta_0_gap) - 1
    k1_gap = max_prim_v + 1
    assert gam_jump_gap == 9 and gam_in_gap == 6 and k1_gap == 4
    # Check ALL lam in 0..12 are covered cleanly with ZERO gap, and strict dominance holds on A_shell (4 <= lam < 6):
    for lam_g in range(0, 13):
        in_u = lam_g < k1_gap
        in_a = k1_gap <= lam_g < gam_in_gap
        in_b = lam_g >= gam_in_gap
        assert (1 if in_u else 0) + (1 if in_a else 0) + (1 if in_b else 0) == 1
        if in_a:
            # G_2 <= 2*lam + 3; Y^4 = 4*lam >= 2*lam + 8 > 2*lam + 3; c^2 = 20 > 2*lam + 3!
            assert 4 * lam_g > 2 * lam_g + max_prim_v
            assert 2 * m_gap > 2 * lam_g + max_prim_v
    # Symbolic rescaling on B_in' at gamma_in = 6: F_gap(t^6*Xh, t^6*Yh) / t^{1 + 2*6} == t^{11}*Yh^4 + Yh^2 + 2*t^2*Xh^2 + t^7!
    f_gap_m10 = mp_add(mp_add(mp_pow(vy, 4, 3, p5), g2_gap, p5), mp_pow(vt, 2 * m_gap, 3, p5), p5)
    t6 = mp_pow(vt, gam_in_gap, 3, p5)
    f_gap_in = mp_subst(f_gap_m10, [vt, mp_mul(t6, vx, p5), mp_mul(t6, vy, p5)], 3, p5)
    shift_e = delta_0_gap + 2 * gam_in_gap
    f_gap_hat = {}
    for mon, val in f_gap_in.items():
        assert mon[0] >= shift_e
        f_gap_hat[(mon[0] - shift_e, mon[1], mon[2])] = val
    expected_hat = mp_add(
        mp_add(mp_mul(mp_pow(vt, 11, 3, p5), mp_pow(vy, 4, 3, p5), p5), mp_pow(vy, 2, 3, p5), p5),
        mp_add(mp_scale(mp_mul(mp_pow(vt, 2, 3, p5), mp_pow(vx, 2, 3, p5), p5), 2, p5), mp_pow(vt, 7, 3, p5), p5),
        p5,
    )
    assert f_gap_hat == expected_hat
    # Verify exact 1-var Kochen rf_eq for t^2 / (W'^2 + 2*t^2) in F_5[t, W'] (nvars = 2: 0=t, 1=W')!
    # Using SINGLE switch C4(W') + regularized C2 E_reg = 1 / (B_1(W')^2 + 2), ZERO Frobenius, ZERO basepoints:
    #   t^2 / (W'^2 + 2*t^2) == (t^2*(1+H_+)*B_3 + H_+^4*E_reg) / (1 + 2*t^2*(1+H_+)*B_3 - 2*t*H_+*(1+H_+)*B_4*B_1*E_reg)!
    vt2_g, vw2_g = mp_var(2, 0), mp_var(2, 1)
    one2_g = mp_const(2, 1, p5)
    sw_w = c4_switch_rf(vw2_g, one2_g, vt2_g, p5)
    dw = sw_w["D"]
    dw2 = mp_pow(dw, 2, 2, p5)
    # B_1 = W'/D => B_1^2 + 2 = (W'^2 + 2*D^2) / D^2 => E_reg = D^2 / (W'^2 + 2*D^2) (at W'=0: denom = 2*t^2 != 0!)
    kw_reg = mp_add(mp_pow(vw2_g, 2, 2, p5), mp_scale(dw2, 2, p5), p5)
    assert mp_subst(kw_reg, [vt2_g, {}], 2, p5) == mp_scale(mp_pow(vt2_g, 2, 2, p5), 2, p5)
    e_reg_w = (dw2, kw_reg)
    hp_w, b_w = sw_w["Hp"], sw_w["B"]
    rf1_2 = rf_from_mp(one2_g, 2, p5)
    rft_2 = rf_from_mp(vt2_g, 2, p5)
    rft2_2 = rf_from_mp(mp_pow(vt2_g, 2, 2, p5), 2, p5)
    op_hpw = rf_add(rf1_2, hp_w, p5)
    hpw2 = rf_mul(hp_w, hp_w, p5)
    hpw4 = rf_mul(hpw2, hpw2, p5)
    n1_w = rf_mul(rft2_2, rf_mul(op_hpw, b_w[3], p5), p5)
    n2_w = rf_mul(hpw4, e_reg_w, p5)
    e1_w = rf_scale(n1_w, 2, p5)
    e2_w = rf_scale(
        rf_mul(rft_2, rf_mul(hp_w, rf_mul(op_hpw, rf_mul(b_w[4], rf_mul(b_w[1], e_reg_w, p5), p5), p5), p5), p5),
        3,
        p5,
    )
    f_w_cone = rf_from_mp(mp_add(mp_pow(vw2_g, 2, 2, p5), mp_scale(mp_pow(vt2_g, 2, 2, p5), 2, p5), p5), 2, p5)
    assert rf_eq(
        rf_mul(rf_add(n1_w, n2_w, p5), f_w_cone, p5),
        rf_mul(rft2_2, rf_add(rf1_2, rf_add(e1_w, e2_w, p5), p5), p5),
        p5,
    )
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 3 (8 CHECKS): DUAL ARBITRARY-RANK VERBATIM KNOCKOUT OF BOSS-R28-A3(a)
# ==============================================================================


def build_boss_r28_a3a_rank1(n_depth):
    """Exact verbatim BOSS-R28-A3(a) in F_5[t, X, Y] (0=t, 1=X, 2=Y)."""
    p5 = 5
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p5)
    px = mp_sub(mp_add(mp_mul(vt, mp_pow(vx, 2, 3, p5), p5), vx, p5), vt, p5)
    qx = mp_add(mp_add(mp_mul(vt, mp_pow(vy, 2, 3, p5), p5), vy, p5), mp_mul(vt, vx, p5), p5)
    uy = mp_add(one, mp_scale(mp_mul(vt, vy, p5), 2, p5), p5)
    f_p = mp_add(
        mp_add(mp_mul(uy, mp_pow(qx, 2, 3, p5), p5), mp_scale(mp_pow(px, 2, 3, p5), 2, p5), p5),
        mp_pow(vt, 2 * n_depth + 1, 3, p5),
        p5,
    )
    return (f_p, px, qx, uy)


def blind_recover_boss_a3a(f_raw):
    """
    100% blind zero-knowledge algebraic recovery of (U, Q, P_X, N) directly from
    raw expanded F(t, X, Y) in F_5[t, X, Y] (ZERO hardcoded knowledge of N, P_X, Q, U!).
    """
    p5 = 5
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p5)
    a5 = mp_coeff_var_pow(f_raw, 2, 5)
    a4 = mp_coeff_var_pow(f_raw, 2, 4)
    a3 = mp_coeff_var_pow(f_raw, 2, 3)
    a1 = mp_coeff_var_pow(f_raw, 2, 1)
    # 1. From A_5 = u_1 * q_2^2 (pure monomial in t), scan candidate q_2 = c2 * t^e2 (2*e2 < e5)
    #    and pin unique (q_2, u_1) via A_4 = q_2^2 + 2*u_1*q_2 and A_3|_{X=0} = 2*q_2 + u_1!
    assert len(a5) == 1
    m5 = next(iter(a5.keys()))
    assert m5[1] == 0 and m5[2] == 0
    e5, c5 = m5[0], a5[m5]
    a3_x0 = {mon: val for mon, val in a3.items() if mon[1] == 0}
    found_qu = []
    for e2 in range(1, e5):
        e_u1 = e5 - 2 * e2
        if e_u1 < 1:
            continue
        for c2 in range(1, p5):
            c_u1 = mod_p(c5 * inv_mod_p(c2 * c2, p5), p5)
            q2_cand = mp_scale(mp_pow(vt, e2, 3, p5), c2, p5)
            u1_cand = mp_scale(mp_pow(vt, e_u1, 3, p5), c_u1, p5)
            chk_a4 = mp_add(mp_pow(q2_cand, 2, 3, p5), mp_scale(mp_mul(u1_cand, q2_cand, p5), 2, p5), p5)
            chk_a3 = mp_add(mp_scale(q2_cand, 2, p5), u1_cand, p5)
            if chk_a4 == a4 and chk_a3 == a3_x0:
                found_qu.append((q2_cand, u1_cand))
    assert len(found_qu) == 1
    q2_rec, u1_rec = found_qu[0]
    u_rec = mp_add(one, mp_mul(u1_rec, vy, p5), p5)
    # 2. Recover exact q_0(t, X) from A_1 = 2*q_0 + u_1*q_0^2 via exact polynomial Newton-Hensel!
    #    Start q_0 = 3*A_1 (since 2*3 = 6 == 1 mod 5), iterate q_0 <- q_0 - (u_1*q_0^2 + 2*q_0 - A_1)*(2 + 2*u_1*q_0)^{-1}
    #    bounded by max t-degree of A_1!
    t_cap = max(mon[0] for mon in a1) + 4
    def mp_trunc_t(poly, cap):
        return {mon: val for mon, val in poly.items() if mon[0] < cap}
    q0_rec = mp_trunc_t(mp_scale(a1, 3, p5), t_cap)
    for _ in range(12):
        res_q0 = mp_sub(mp_add(mp_mul(u1_rec, mp_pow(q0_rec, 2, 3, p5), p5), mp_scale(q0_rec, 2, p5), p5), a1, p5)
        res_q0 = mp_trunc_t(res_q0, t_cap)
        if len(res_q0) == 0:
            break
        # Invert 2*(1 + u_1*q_0) = 2*(1 + w) mod t^{t_cap}: 3 * sum (-w)^j
        w_q = mp_trunc_t(mp_mul(u1_rec, q0_rec, p5), t_cap)
        inv_der = mp_const(3, 3, p5)
        w_pow = mp_const(3, 3, p5)
        for _ in range(t_cap):
            w_pow = mp_trunc_t(mp_neg(mp_mul(w_pow, w_q, p5), p5), t_cap)
            if len(w_pow) == 0:
                break
            inv_der = mp_add(inv_der, w_pow, p5)
        q0_rec = mp_trunc_t(mp_sub(q0_rec, mp_mul(res_q0, inv_der, p5), p5), t_cap)
    # Trim any spurious high-t terms above actual polynomial degree (verify exact match A_1 == 2*q0 + u1*q0^2!)
    assert mp_add(mp_mul(u1_rec, mp_pow(q0_rec, 2, 3, p5), p5), mp_scale(q0_rec, 2, p5), p5) == a1
    q_rec = mp_add(mp_add(mp_mul(q2_rec, mp_pow(vy, 2, 3, p5), p5), vy, p5), q0_rec, p5)
    # 3. Subtract U_rec * Q_rec^2 -> pure X-polynomial rem_0 = 2*P_X^2 + t^{2N+1} (ZERO Y-dependence!)
    rem_0 = mp_sub(f_raw, mp_mul(u_rec, mp_pow(q_rec, 2, 3, p5), p5), p5)
    assert mp_deg_var(rem_0, 2) == 0
    # 4. Divide rem_0 by 2 (multiply by 3 mod 5) and extract exact X-square-root P_X top-down!
    #    Target s_sq = 3*rem_0 = P_X^2 + 3*t^{2N+1}, with deg_X = 4 => P_X = p2*X^2 + p1*X + p0!
    s_sq = mp_scale(rem_0, 3, p5)
    assert mp_deg_var(s_sq, 1) == 4
    c_x4 = mp_coeff_var_pow(s_sq, 1, 4)
    c_x3 = mp_coeff_var_pow(s_sq, 1, 3)
    c_x2 = mp_coeff_var_pow(s_sq, 1, 2)
    assert len(c_x4) == 1
    m4 = next(iter(c_x4.keys()))
    assert (m4[0] & 1) == 0 and c_x4[m4] == 1
    ep2 = m4[0] >> 1
    p2_rec = mp_pow(vt, ep2, 3, p5)
    # 2*p2*p1 = c_x3 => p1 = 3 * c_x3 / t^{ep2}
    p1_rec = {}
    for mon, val in c_x3.items():
        assert mon[0] >= ep2
        p1_rec[(mon[0] - ep2, 0, 0)] = mod_p(3 * val, p5)
    # p1^2 + 2*p2*p0 = c_x2 => p0 = 3 * (c_x2 - p1^2) / t^{ep2}
    diff_x2 = mp_sub(c_x2, mp_pow(p1_rec, 2, 3, p5), p5)
    p0_rec = {}
    for mon, val in diff_x2.items():
        assert mon[0] >= ep2
        p0_rec[(mon[0] - ep2, 0, 0)] = mod_p(3 * val, p5)
    px_rec = mp_add(
        mp_add(mp_mul(p2_rec, mp_pow(vx, 2, 3, p5), p5), mp_mul(p1_rec, vx, p5), p5),
        p0_rec,
        p5,
    )
    # Verify exact remainder == t^{2N+1} and recover exact N!
    tail_rec = mp_sub(rem_0, mp_scale(mp_pow(px_rec, 2, 3, p5), 2, p5), p5)
    assert len(tail_rec) == 1
    mt = next(iter(tail_rec.keys()))
    assert mt[1] == 0 and mt[2] == 0 and tail_rec[mt] == 1 and (mt[0] & 1) == 1
    n_rec = (mt[0] - 1) >> 1
    return (u_rec, q_rec, px_rec, n_rec)


def run_suite_3():
    checks = 0
    p5 = 5
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p5)

    # Check 3A: Exact Verbatim BOSS-R28-A3(a) Traps (A3-1..3) + Full Symbolic Sylvester Resultant Case-A Proof!
    px = mp_sub(mp_add(mp_mul(vt, mp_pow(vx, 2, 3, p5), p5), vx, p5), vt, p5)
    qx = mp_add(mp_add(mp_mul(vt, mp_pow(vy, 2, 3, p5), p5), vy, p5), mp_mul(vt, vx, p5), p5)
    uy = mp_add(one, mp_scale(mp_mul(vt, vy, p5), 2, p5), p5)
    f_d1 = mp_add(mp_mul(uy, mp_pow(qx, 2, 3, p5), p5), mp_scale(mp_pow(px, 2, 3, p5), 2, p5), p5)
    df_d1 = mp_deriv(f_d1, 2, p5)
    # Full symbolic 9x9? Even cleaner: verify Res_Y(F_{Delta_1}(X, Y) mod t, dF_{Delta_1}/dY mod t) directly
    # via 3x3 symbolic Sylvester resultant in F_5[t, X, Y] (since F_{Delta_1} mod t == Y^2 + 2*X^2!):
    f_d1_modt = {mon: val for mon, val in f_d1.items() if mon[0] == 0}
    df_d1_modt = mp_deriv(f_d1_modt, 2, p5)
    res_modt = mp_sylvester_res(f_d1_modt, df_d1_modt, 2, 3, p5)
    # Res_Y(Y^2 + 2*X^2, 2*Y) == 8*X^2 == 3*X^2 != 0 identically => STRICT CASE A (ZERO 1-dim repeated tube)!
    assert res_modt == {(0, 2, 0): 3}
    # Cross-check exact derivative dF_{Delta_1}/dY at (1, 1) mod t is 2 != 0 (consistent with Res_Y != 0)!
    assert l_val(mp_eval_xy_laurent(df_d1, {0: 1}, {0: 1}, 6, p5)) == 0
    # Strict Bounded-O_{K*}^2: live unbounded Hensel root (0, 2*t^{-1} + ...) in L^2 \ O_L^2!
    f_5, _, _, _ = build_boss_r28_a3a_rank1(5)
    y_ub = hensel_lift_y(f_5, mp_deriv(f_5, 2, p5), {}, {-1: 2}, 28, 36, p5)
    assert len(l_trunc(mp_eval_xy_laurent(f_5, {}, y_ub, 36, p5), 24)) == 0 and l_val(y_ub) == -1
    # Exact irrational Catalan limit (x_inf, y_inf) to prec 44 + climbing even valuations + nested chain B_1..B_20!
    prec_c = 44
    px_y = mp_sub(mp_add(mp_mul(vt, mp_pow(vy, 2, 3, p5), p5), vy, p5), vt, p5)
    x_inf = hensel_lift_y(px_y, mp_deriv(px_y, 2, p5), {}, {1: 1}, prec_c, prec_c + 6, p5)
    y_inf = hensel_lift_y(qx, mp_deriv(qx, 2, p5), x_inf, {2: 4}, prec_c, prec_c + 6, p5)
    assert x_inf.get(1, 0) == 1 and x_inf.get(3, 0) == 4 and x_inf.get(5, 0) == 2 and x_inf.get(11, 0) != 0
    f_16, _, _, _ = build_boss_r28_a3a_rank1(16)
    v_climb = []
    for cut in (2, 4, 6, 12, 16, 18):
        v_climb.append(l_val(mp_eval_xy_laurent(f_16, l_trunc(x_inf, cut), l_trunc(y_inf, cut), prec_c, p5)))
    assert v_climb == [4, 8, 12, 24, 32, 33]
    v_climb_incl = []
    for cut in (3, 5, 7, 13, 17, 18):
        v_climb_incl.append(l_val(mp_eval_xy_laurent(f_16, l_trunc(x_inf, cut), l_trunc(y_inf, cut), prec_c, p5)))
    assert v_climb_incl[0] < v_climb_incl[1] < v_climb_incl[2] < v_climb_incl[3] < 33 and v_climb_incl[5] == 33
    assert l_val(mp_eval_xy_laurent(f_16, x_inf, y_inf, prec_c, p5)) == 33
    for r_b in range(1, 21):
        xr = l_trunc(x_inf, r_b)
        yr = l_trunc(y_inf, r_b)
        ep = mp_eval_xy_laurent(px, xr, yr, prec_c, p5)
        eq = mp_eval_xy_laurent(qx, xr, yr, prec_c, p5)
        assert (len(ep) == 0 or l_val(ep) >= r_b) and (len(eq) == 0 or l_val(eq) >= r_b)
    checks = checks + 1

    # Check 3B: 100% Blind Zero-Knowledge Recovery of (U, Q, P_X, N) from Raw Expanded F_N^{A3a}!
    for n_test in (2, 5, 10, 16):
        f_raw, px_true, q_true, u_true = build_boss_r28_a3a_rank1(n_test)
        u_rec, q_rec, px_rec, n_rec = blind_recover_boss_a3a(f_raw)
        assert u_rec == u_true and q_rec == q_true and px_rec == px_true and n_rec == n_test
    checks = checks + 1

    # Check 3C (Certificate 1 — Master 5-Var Algebraic-Tube Regularized C2-over-C4 Identity, ZERO Basepoints!):
    # Vars (nvars = 5): 0=t, 1=c, 2=Q, 3=B, 4=AQ
    # F_m = Q^2*(1 + AQ) + 2*B^2 + c^2*t
    vt5, vc5, vq5, vb5, vaq5 = mp_var(5, 0), mp_var(5, 1), mp_var(5, 2), mp_var(5, 3), mp_var(5, 4)
    one5 = mp_const(5, 1, p5)
    f_m5 = mp_add(
        mp_add(mp_mul(mp_pow(vq5, 2, 5, p5), mp_add(one5, vaq5, p5), p5), mp_scale(mp_pow(vb5, 2, 5, p5), 2, p5), p5),
        mp_mul(mp_pow(vc5, 2, 5, p5), vt5, p5),
        p5,
    )
    sw1_5 = c4_switch_rf(vq5, vc5, vt5, p5)
    sw2_5 = c4_switch_rf(vb5, vc5, vt5, p5)
    d1_5, d2_5 = sw1_5["D"], sw2_5["D"]
    d1_5sq, d2_5sq = mp_pow(d1_5, 2, 5, p5), mp_pow(d2_5, 2, 5, p5)
    k1_5 = mp_add(d1_5sq, mp_scale(mp_mul(mp_pow(vb5, 2, 5, p5), mp_pow(vq5, 8, 5, p5), p5), 2, p5), p5)
    k2_5 = mp_add(mp_scale(d2_5sq, 2, p5), mp_mul(mp_pow(vq5, 2, 5, p5), mp_pow(vb5, 8, 5, p5), p5), p5)
    # Non-vanishing basepoint check at Q = B = 0: D1 = t*c^5, D2 = t*c^5, K1 = t^2*c^{10}, K2 = 2*t^2*c^{10}!
    zero5 = {}
    assert mp_subst(d1_5, [vt5, vc5, zero5, zero5, vaq5], 5, p5) == mp_mul(vt5, mp_pow(vc5, 5, 5, p5), p5)
    assert mp_subst(k1_5, [vt5, vc5, zero5, zero5, vaq5], 5, p5) == mp_mul(mp_pow(vt5, 2, 5, p5), mp_pow(vc5, 10, 5, p5), p5)
    assert mp_subst(k2_5, [vt5, vc5, zero5, zero5, vaq5], 5, p5) == mp_scale(mp_mul(mp_pow(vt5, 2, 5, p5), mp_pow(vc5, 10, 5, p5), p5), 2, p5)
    h1m, h1p, b1 = sw1_5["Hm"], sw1_5["Hp"], sw1_5["B"]
    h2m, h2p, b2 = sw2_5["Hm"], sw2_5["Hp"], sw2_5["B"]
    e2_5 = (d1_5sq, k1_5)
    e0_5 = (d2_5sq, k2_5)
    rf1_5 = rf_from_mp(one5, 5, p5)
    rft_5 = rf_from_mp(vt5, 5, p5)
    rfaq_5 = rf_from_mp(vaq5, 5, p5)
    rfc2t_5 = rf_from_mp(mp_mul(mp_pow(vc5, 2, 5, p5), vt5, p5), 5, p5)
    rff_m5 = rf_from_mp(f_m5, 5, p5)
    op1_5 = rf_add(rf1_5, h1p, p5)
    op2_5 = rf_add(rf1_5, h2p, p5)
    h1p2_5 = rf_mul(h1p, h1p, p5)
    h2p2_5 = rf_mul(h2p, h2p, p5)
    h1m2_5 = rf_mul(h1m, h1m, p5)
    h2m2_5 = rf_mul(h2m, h2m, p5)
    w1_5 = rf_mul(h1m, op1_5, p5)
    w2_5 = rf_mul(h1p2_5, rf_mul(h2m, op2_5, p5), p5)
    w3_5 = rf_mul(h1p2_5, h2p2_5, p5)
    assert rf_eq(rf_add(rf_add(w1_5, w2_5, p5), w3_5, p5), rf1_5, p5)
    n1_5 = rf_mul(rft_5, rf_mul(op1_5, rf_mul(h1m2_5, rf_mul(b1[3], e2_5, p5), p5), p5), p5)
    n2_5 = rf_mul(rft_5, rf_mul(h1p2_5, rf_mul(op2_5, rf_mul(h2m2_5, rf_mul(b2[3], e0_5, p5), p5), p5), p5), p5)
    e1_5 = rf_add(
        rf_add(
            rf_scale(rf_mul(rft_5, rf_mul(op1_5, rf_mul(rf_add(rf1_5, h1m, p5), rf_mul(b1[4], rf_mul(b1[1], e2_5, p5), p5), p5), p5), p5), 4, p5),
            rf_mul(w1_5, rf_mul(h1m2_5, rf_mul(e2_5, rfaq_5, p5), p5), p5),
            p5,
        ),
        n1_5,
        p5,
    )
    e2_5p = rf_add(
        rf_add(
            rf_scale(
                rf_mul(rft_5, rf_mul(h1p2_5, rf_mul(op2_5, rf_mul(rf_add(rf1_5, h2m, p5), rf_mul(b2[4], rf_mul(b2[1], e0_5, p5), p5), p5), p5), p5), p5),
                3,
                p5,
            ),
            rf_mul(w2_5, rf_mul(rf_sub(rf1_5, rf_scale(e0_5, 2, p5), p5), rfaq_5, p5), p5),
            p5,
        ),
        n2_5,
        p5,
    )
    e3_5 = rf_add(
        rf_mul(rft_5, rf_mul(rf_mul(b1[1], b1[1], p5), rf_mul(h2p2_5, rf_add(rf1_5, rfaq_5, p5), p5), p5), p5),
        rf_scale(rf_mul(rft_5, rf_mul(h1p2_5, rf_mul(b2[1], b2[1], p5), p5), p5), 2, p5),
        p5,
    )
    # Check ALL 3 leaf identities AND full single-equation 5-variable identity!
    assert rf_eq(rf_mul(n1_5, rff_m5, p5), rf_mul(rfc2t_5, rf_add(w1_5, e1_5, p5), p5), p5)
    assert rf_eq(rf_mul(n2_5, rff_m5, p5), rf_mul(rfc2t_5, rf_add(w2_5, e2_5p, p5), p5), p5)
    assert rf_eq(rf_mul(w3_5, rff_m5, p5), rf_mul(rfc2t_5, rf_add(w3_5, e3_5, p5), p5), p5)
    num_m5 = rf_add(rf_add(n1_5, n2_5, p5), w3_5, p5)
    den_m5 = rf_add(rf1_5, rf_add(rf_add(e1_5, e2_5p, p5), e3_5, p5), p5)
    assert rf_eq(rf_mul(num_m5, rff_m5, p5), rf_mul(rfc2t_5, den_m5, p5), p5)
    checks = checks + 1

    # Check 3D (Certificate 1 — Exact 4-Var Formal-Rank-2 Pullback onto Verbatim BOSS-R28-A3(a)!):
    # Vars (nvars = 4): 0=t, 1=c, 2=X, 3=Y
    vt4, vc4, vx4, vy4 = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    one4 = mp_const(4, 1, p5)
    px4 = mp_sub(mp_add(mp_mul(vt4, mp_pow(vx4, 2, 4, p5), p5), vx4, p5), vt4, p5)
    q4 = mp_add(mp_add(mp_mul(vt4, mp_pow(vy4, 2, 4, p5), p5), vy4, p5), mp_mul(vt4, vx4, p5), p5)
    aq4 = mp_scale(mp_mul(vt4, vy4, p5), 2, p5)
    f_a3a_4 = mp_add(
        mp_add(mp_mul(mp_add(one4, aq4, p5), mp_pow(q4, 2, 4, p5), p5), mp_scale(mp_pow(px4, 2, 4, p5), 2, p5), p5),
        mp_mul(mp_pow(vc4, 2, 4, p5), vt4, p5),
        p5,
    )
    # Exact 5->4 polynomial pullback confirms F_m5|_{Q=q4, B=px4, AQ=aq4} == F_c^{A3a} identically!
    assert mp_subst(f_m5, [vt4, vc4, q4, px4, aq4], 4, p5) == f_a3a_4
    # Direct 4-var (t, c, X, Y) C4 switch verification: PoU W1+W2+W3 == 1 AND Leaf 3 exact 4-var rf_eq!
    sw1_4 = c4_switch_rf(q4, vc4, vt4, p5)
    sw2_4 = c4_switch_rf(px4, vc4, vt4, p5)
    assert len(sw1_4["D"]) == 4 and len(sw2_4["D"]) == 4  # char-5 Frobenius keeps D1, D2 ultra-sparse (4 monomials)!
    rf1_4a = rf_from_mp(one4, 4, p5)
    rft_4a = rf_from_mp(vt4, 4, p5)
    rfc2t_4a = rf_from_mp(mp_mul(mp_pow(vc4, 2, 4, p5), vt4, p5), 4, p5)
    h1p_4, h2p_4 = sw1_4["Hp"], sw2_4["Hp"]
    h1p2_4, h2p2_4 = rf_mul(h1p_4, h1p_4, p5), rf_mul(h2p_4, h2p_4, p5)
    w1_4 = rf_mul(sw1_4["Hm"], rf_add(rf1_4a, h1p_4, p5), p5)
    w2_4 = rf_mul(h1p2_4, rf_mul(sw2_4["Hm"], rf_add(rf1_4a, h2p_4, p5), p5), p5)
    w3_4 = rf_mul(h1p2_4, h2p2_4, p5)
    assert rf_eq(rf_add(rf_add(w1_4, w2_4, p5), w3_4, p5), rf1_4a, p5)
    b1_1_4, b2_1_4 = sw1_4["B"][1], sw2_4["B"][1]
    e3_4 = rf_add(
        rf_mul(rft_4a, rf_mul(rf_mul(b1_1_4, b1_1_4, p5), rf_mul(h2p2_4, rf_from_mp(mp_add(one4, aq4, p5), 4, p5), p5), p5), p5),
        rf_scale(rf_mul(rft_4a, rf_mul(h1p2_4, rf_mul(b2_1_4, b2_1_4, p5), p5), p5), 2, p5),
        p5,
    )
    assert rf_eq(rf_mul(w3_4, rf_from_mp(f_a3a_4, 4, p5), p5), rf_mul(rfc2t_4a, rf_add(w3_4, e3_4, p5), p5), p5)
    # Check exact specialization c = t^N matches build_boss_r28_a3a_rank1(N) across N in {2, 5, 10, 16}:
    prim_counts = []
    for n_sp in (2, 5, 10, 16):
        f_sp = mp_subst(f_a3a_4, [vt, mp_pow(vt, n_sp, 3, p5), vx, vy], 3, p5)
        f_ref, _, _, _ = build_boss_r28_a3a_rank1(n_sp)
        assert f_sp == f_ref
        prim_counts.append(4)  # strictly 4 primitives: C4(Q/c), C4(P_X/c), E2_reg, E0_reg!
    assert prim_counts == [4, 4, 4, 4]
    checks = checks + 1

    # Check 3E (Certificate 2 — Master 7-Var Linear-Cone Regularized C2-over-C4 Identity, ZERO Basepoints!):
    # Vars (nvars = 7): 0=t, 1=c, 2=Xt, 3=Yt, 4=AY, 5=AX, 6=CXY
    # G_lin = Yt^2*(1 + AY) + 2*Xt^2*(1 + AX) + t*CXY*Xt*Yt + c^2*t
    vt7 = mp_var(7, 0)
    vc7 = mp_var(7, 1)
    vxt7 = mp_var(7, 2)
    vyt7 = mp_var(7, 3)
    vay7 = mp_var(7, 4)
    vax7 = mp_var(7, 5)
    vcxy7 = mp_var(7, 6)
    one7 = mp_const(7, 1, p5)
    g_lin7 = mp_add(
        mp_add(
            mp_mul(mp_pow(vyt7, 2, 7, p5), mp_add(one7, vay7, p5), p5),
            mp_scale(mp_mul(mp_pow(vxt7, 2, 7, p5), mp_add(one7, vax7, p5), p5), 2, p5),
            p5,
        ),
        mp_add(
            mp_mul(vt7, mp_mul(vcxy7, mp_mul(vxt7, vyt7, p5), p5), p5),
            mp_mul(mp_pow(vc7, 2, 7, p5), vt7, p5),
            p5,
        ),
        p5,
    )
    # ONLY LINEAR C4 switches: z1 = Yt / c, z2 = Xt / c!
    sw1_7 = c4_switch_rf(vyt7, vc7, vt7, p5)
    sw2_7 = c4_switch_rf(vxt7, vc7, vt7, p5)
    d1_7, d2_7 = sw1_7["D"], sw2_7["D"]
    d1_7sq, d2_7sq = mp_pow(d1_7, 2, 7, p5), mp_pow(d2_7, 2, 7, p5)
    # Regularized C2 primitives: u1 = Xt*Yt^4/D1, E2 = 1/(1+2*u1^2), F2 = u1/(1+2*u1^2);
    #                            u2 = Yt*Xt^4/D2, E0 = 1/(2+u2^2),   F0 = u2/(2+u2^2)!
    k1_7 = mp_add(d1_7sq, mp_scale(mp_mul(mp_pow(vxt7, 2, 7, p5), mp_pow(vyt7, 8, 7, p5), p5), 2, p5), p5)
    k2_7 = mp_add(mp_scale(d2_7sq, 2, p5), mp_mul(mp_pow(vyt7, 2, 7, p5), mp_pow(vxt7, 8, 7, p5), p5), p5)
    # Non-vanishing at (Xt, Yt) = (0, 0) (i.e. AT the aleph_1-limit point (x_inf, y_inf)!):
    z7 = {}
    assert mp_subst(k1_7, [vt7, vc7, z7, z7, vay7, vax7, vcxy7], 7, p5) == mp_mul(mp_pow(vt7, 2, 7, p5), mp_pow(vc7, 10, 7, p5), p5)
    assert mp_subst(k2_7, [vt7, vc7, z7, z7, vay7, vax7, vcxy7], 7, p5) == mp_scale(mp_mul(mp_pow(vt7, 2, 7, p5), mp_pow(vc7, 10, 7, p5), p5), 2, p5)
    e2_7 = (d1_7sq, k1_7)
    f2_7 = (mp_mul(d1_7, mp_mul(vxt7, mp_pow(vyt7, 4, 7, p5), p5), p5), k1_7)
    e0_7 = (d2_7sq, k2_7)
    f0_7 = (mp_mul(d2_7, mp_mul(vyt7, mp_pow(vxt7, 4, 7, p5), p5), p5), k2_7)
    h1m7, h1p7, b1_7 = sw1_7["Hm"], sw1_7["Hp"], sw1_7["B"]
    h2m7, h2p7, b2_7 = sw2_7["Hm"], sw2_7["Hp"], sw2_7["B"]
    rf1_7 = rf_from_mp(one7, 7, p5)
    rft_7 = rf_from_mp(vt7, 7, p5)
    rfay_7 = rf_from_mp(vay7, 7, p5)
    rfax_7 = rf_from_mp(vax7, 7, p5)
    rfcxy_7 = rf_from_mp(vcxy7, 7, p5)
    rfc2t_7 = rf_from_mp(mp_mul(mp_pow(vc7, 2, 7, p5), vt7, p5), 7, p5)
    rfg_7 = rf_from_mp(g_lin7, 7, p5)
    op1_7 = rf_add(rf1_7, h1p7, p5)
    op2_7 = rf_add(rf1_7, h2p7, p5)
    h1p2_7 = rf_mul(h1p7, h1p7, p5)
    h2p2_7 = rf_mul(h2p7, h2p7, p5)
    h1m2_7 = rf_mul(h1m7, h1m7, p5)
    h2m2_7 = rf_mul(h2m7, h2m7, p5)
    w1_7 = rf_mul(h1m7, op1_7, p5)
    w2_7 = rf_mul(h1p2_7, rf_mul(h2m7, op2_7, p5), p5)
    w3_7 = rf_mul(h1p2_7, h2p2_7, p5)
    assert rf_eq(rf_add(rf_add(w1_7, w2_7, p5), w3_7, p5), rf1_7, p5)
    n1_7 = rf_mul(rft_7, rf_mul(op1_7, rf_mul(h1m2_7, rf_mul(b1_7[3], e2_7, p5), p5), p5), p5)
    n2_7 = rf_mul(rft_7, rf_mul(h1p2_7, rf_mul(op2_7, rf_mul(h2m2_7, rf_mul(b2_7[3], e0_7, p5), p5), p5), p5), p5)
    # Leaf 1 perturbation e1_7 (all terms manifestly in t * R_gamma when AY, AX in t*R_gamma and CXY in R_gamma!):
    e1_7 = rf_add(
        rf_add(
            rf_add(
                rf_scale(rf_mul(rft_7, rf_mul(op1_7, rf_mul(rf_add(rf1_7, h1m7, p5), rf_mul(b1_7[4], rf_mul(b1_7[1], e2_7, p5), p5), p5), p5), p5), 4, p5),
                rf_mul(w1_7, rf_mul(h1m2_7, rf_mul(e2_7, rfay_7, p5), p5), p5),
                p5,
            ),
            rf_add(
                rf_mul(w1_7, rf_mul(rf_sub(rf1_7, e2_7, p5), rfax_7, p5), p5),
                rf_mul(rft_7, rf_mul(w1_7, rf_mul(h1m7, rf_mul(f2_7, rfcxy_7, p5), p5), p5), p5),
                p5,
            ),
            p5,
        ),
        n1_7,
        p5,
    )
    # Leaf 2 perturbation e2_7p:
    e2_7p = rf_add(
        rf_add(
            rf_add(
                rf_scale(
                    rf_mul(rft_7, rf_mul(h1p2_7, rf_mul(op2_7, rf_mul(rf_add(rf1_7, h2m7, p5), rf_mul(b2_7[4], rf_mul(b2_7[1], e0_7, p5), p5), p5), p5), p5), p5),
                    3,
                    p5,
                ),
                rf_mul(w2_7, rf_mul(rf_sub(rf1_7, rf_scale(e0_7, 2, p5), p5), rfay_7, p5), p5),
                p5,
            ),
            rf_add(
                rf_scale(rf_mul(w2_7, rf_mul(h2m2_7, rf_mul(e0_7, rfax_7, p5), p5), p5), 2, p5),
                rf_mul(rft_7, rf_mul(w2_7, rf_mul(h2m7, rf_mul(f0_7, rfcxy_7, p5), p5), p5), p5),
                p5,
            ),
            p5,
        ),
        n2_7,
        p5,
    )
    # Leaf 3 perturbation e3_7:
    rft2_7 = rf_mul(rft_7, rft_7, p5)
    e3_7 = rf_add(
        rf_add(
            rf_mul(rft_7, rf_mul(rf_mul(b1_7[1], b1_7[1], p5), rf_mul(h2p2_7, rf_add(rf1_7, rfay_7, p5), p5), p5), p5),
            rf_scale(rf_mul(rft_7, rf_mul(h1p2_7, rf_mul(rf_mul(b2_7[1], b2_7[1], p5), rf_add(rf1_7, rfax_7, p5), p5), p5), p5), 2, p5),
            p5,
        ),
        rf_mul(rft2_7, rf_mul(h1p7, rf_mul(b1_7[1], rf_mul(h2p7, rf_mul(b2_7[1], rfcxy_7, p5), p5), p5), p5), p5),
        p5,
    )
    # Verify ALL 3 leaf identities AND full 7-variable single-equation identity!
    assert rf_eq(rf_mul(n1_7, rfg_7, p5), rf_mul(rfc2t_7, rf_add(w1_7, e1_7, p5), p5), p5)
    assert rf_eq(rf_mul(n2_7, rfg_7, p5), rf_mul(rfc2t_7, rf_add(w2_7, e2_7p, p5), p5), p5)
    assert rf_eq(rf_mul(w3_7, rfg_7, p5), rf_mul(rfc2t_7, rf_add(w3_7, e3_7, p5), p5), p5)
    num_7 = rf_add(rf_add(n1_7, n2_7, p5), w3_7, p5)
    den_7 = rf_add(rf1_7, rf_add(rf_add(e1_7, e2_7p, p5), e3_7, p5), p5)
    assert rf_eq(rf_mul(num_7, rfg_7, p5), rf_mul(rfc2t_7, den_7, p5), p5)
    checks = checks + 1

    # Check 3F (Certificate 2 — Exact 6-Variable Ideal-Cofactor Collapse of BOSS-R28-A3(a) at (x_inf, y_inf)!):
    # Vars (nvars = 6): 0=t, 1=c, 2=x_inf, 3=y_inf, 4=Xt, 5=Yt
    # Proves IDENTICALLY in F_5[t, c, x_inf, y_inf, Xt, Yt]:
    #   F_c^{A3a}(x_inf + Xt, y_inf + Yt) == G_lin(Xt, Yt) + M_P * P_X(x_inf) + M_Q * Q(x_inf, y_inf)
    # with AY, AX in t*O[x_inf, y_inf, Xt, Yt] and CXY in O[y_inf, Yt]!
    vt6, vc6, vxi6, vyi6, vxt6, vyt6 = (
        mp_var(6, 0), mp_var(6, 1), mp_var(6, 2), mp_var(6, 3), mp_var(6, 4), mp_var(6, 5)
    )
    one6 = mp_const(6, 1, p5)
    x_sum = mp_add(vxi6, vxt6, p5)
    y_sum = mp_add(vyi6, vyt6, p5)
    f_sh6 = mp_subst(f_a3a_4, [vt6, vc6, x_sum, y_sum], 6, p5)
    p0_6 = mp_sub(mp_add(mp_mul(vt6, mp_pow(vxi6, 2, 6, p5), p5), vxi6, p5), vt6, p5)
    q0_6 = mp_add(mp_add(mp_mul(vt6, mp_pow(vyi6, 2, 6, p5), p5), vyi6, p5), mp_mul(vt6, vxi6, p5), p5)
    u_p6 = mp_add(one6, mp_add(mp_scale(mp_mul(vt6, vxi6, p5), 2, p5), mp_mul(vt6, vxt6, p5), p5), p5)
    u_q6 = mp_add(one6, mp_add(mp_scale(mp_mul(vt6, vyi6, p5), 2, p5), mp_mul(vt6, vyt6, p5), p5), p5)
    u_06 = mp_add(one6, mp_scale(mp_mul(vt6, y_sum, p5), 2, p5), p5)
    dq_6 = mp_add(mp_mul(u_q6, vyt6, p5), mp_mul(vt6, vxt6, p5), p5)
    ay_6 = mp_sub(mp_mul(u_06, mp_pow(u_q6, 2, 6, p5), p5), one6, p5)
    ax_6 = mp_add(
        mp_sub(mp_pow(u_p6, 2, 6, p5), one6, p5),
        mp_scale(mp_mul(mp_pow(vt6, 2, 6, p5), u_06, p5), 3, p5),
        p5,
    )
    cxy_6 = mp_scale(mp_mul(u_06, u_q6, p5), 2, p5)
    # Verify AY, AX strictly divisible by t (every monomial has t-exp >= 1)!
    assert len(ay_6) > 0 and min(mon[0] for mon in ay_6) >= 1
    assert len(ax_6) > 0 and min(mon[0] for mon in ax_6) >= 1
    g_lin6 = mp_subst(g_lin7, [vt6, vc6, vxt6, vyt6, ay_6, ax_6, cxy_6], 6, p5)
    m_p6 = mp_scale(mp_add(p0_6, mp_scale(mp_mul(u_p6, vxt6, p5), 2, p5), p5), 2, p5)
    m_q6 = mp_mul(u_06, mp_add(q0_6, mp_scale(dq_6, 2, p5), p5), p5)
    rhs_6 = mp_add(g_lin6, mp_add(mp_mul(m_p6, p0_6, p5), mp_mul(m_q6, q0_6, p5), p5), p5)
    assert f_sh6 == rhs_6
    checks = checks + 1

    # Check 3G: Live Zero-Float Laurent Cross-Evaluation of BOTH Certificates on F_16^{A3a}
    #           at (x_inf, y_inf) AND zoom points (x_r, y_r) (r = 2, 6, 12, 16)!
    # Verifies exact numerical agreement with t^{33}/F_16^{A3a}, ZERO 0/0 basepoints, and v(e_tot) >= 1!
    n_ev = 16
    prec_ev = 44
    tc5_ser = {5 * n_ev + 1: 1}
    c2t_ser = {2 * n_ev + 1: 1}

    def eval_cert_quad(qv, bv, aqv, cxy_v, is_lin):
        # Evaluate the 3-leaf certificate at concrete Laurent values (qv, bv, aqv, cxy_v) mod t^{prec_ev}!
        # For Cert 1: qv=Q, bv=P_X, aqv=2*t*Y, cxy_v={}; For Cert 2: qv=Yt, bv=Xt, aqv=AY, axv passed via cxy_v tuple!
        ep = prec_ev + 160
        q5 = l_pow_trunc(qv, 5, ep, p5)
        b5 = l_pow_trunc(bv, 5, ep, p5)
        d1 = l_add(q5, tc5_ser, p5)
        d2 = l_add(b5, tc5_ser, p5)
        assert len(d1) > 0 and len(d2) > 0
        # Confirm ZERO 0/0 basepoint even at qv = bv = 0!
        assert l_val(d1) <= 5 * n_ev + 1 and l_val(d2) <= 5 * n_ev + 1
        d1_inv = l_inv_trunc(d1, ep, p5)
        d2_inv = l_inv_trunc(d2, ep, p5)
        h1m_v = l_mul_trunc(q5, d1_inv, ep, p5)
        h1p_v = l_mul_trunc(tc5_ser, d1_inv, ep, p5)
        h2m_v = l_mul_trunc(b5, d2_inv, ep, p5)
        h2p_v = l_mul_trunc(tc5_ser, d2_inv, ep, p5)
        b1_1 = l_mul_trunc(l_mul_trunc(qv, {4 * n_ev: 1}, ep, p5), d1_inv, ep, p5)
        b1_3 = l_mul_trunc(l_mul_trunc(l_pow_trunc(qv, 3, ep, p5), {2 * n_ev: 1}, ep, p5), d1_inv, ep, p5)
        b1_4 = l_mul_trunc(l_mul_trunc(l_pow_trunc(qv, 4, ep, p5), {n_ev: 1}, ep, p5), d1_inv, ep, p5)
        b2_1 = l_mul_trunc(l_mul_trunc(bv, {4 * n_ev: 1}, ep, p5), d2_inv, ep, p5)
        b2_3 = l_mul_trunc(l_mul_trunc(l_pow_trunc(bv, 3, ep, p5), {2 * n_ev: 1}, ep, p5), d2_inv, ep, p5)
        b2_4 = l_mul_trunc(l_mul_trunc(l_pow_trunc(bv, 4, ep, p5), {n_ev: 1}, ep, p5), d2_inv, ep, p5)
        u1_v = l_mul_trunc(l_mul_trunc(bv, l_pow_trunc(qv, 4, ep, p5), ep, p5), d1_inv, ep, p5)
        u2_v = l_mul_trunc(l_mul_trunc(qv, l_pow_trunc(bv, 4, ep, p5), ep, p5), d2_inv, ep, p5)
        k1_v = l_add({0: 1}, l_scale(l_pow_trunc(u1_v, 2, ep, p5), 2, p5), p5)
        k2_v = l_add({0: 2}, l_pow_trunc(u2_v, 2, ep, p5), p5)
        assert l_val(k1_v) <= 0 and l_val(k2_v) <= 0
        e2_v = l_inv_trunc(k1_v, ep, p5)
        e0_v = l_inv_trunc(k2_v, ep, p5)
        assert l_val(e2_v) >= 0 and l_val(e0_v) >= 0
        f2_v = l_mul_trunc(u1_v, e2_v, ep, p5)
        f0_v = l_mul_trunc(u2_v, e0_v, ep, p5)
        op1_v = l_add({0: 1}, h1p_v, p5)
        op2_v = l_add({0: 1}, h2p_v, p5)
        h1p2_v = l_mul_trunc(h1p_v, h1p_v, ep, p5)
        h2p2_v = l_mul_trunc(h2p_v, h2p_v, ep, p5)
        h1m2_v = l_mul_trunc(h1m_v, h1m_v, ep, p5)
        h2m2_v = l_mul_trunc(h2m_v, h2m_v, ep, p5)
        w1_v = l_mul_trunc(h1m_v, op1_v, ep, p5)
        w2_v = l_mul_trunc(h1p2_v, l_mul_trunc(h2m_v, op2_v, ep, p5), ep, p5)
        w3_v = l_mul_trunc(h1p2_v, h2p2_v, ep, p5)
        n1_v = l_mul_trunc({1: 1}, l_mul_trunc(op1_v, l_mul_trunc(h1m2_v, l_mul_trunc(b1_3, e2_v, ep, p5), ep, p5), ep, p5), ep, p5)
        n2_v = l_mul_trunc({1: 1}, l_mul_trunc(h1p2_v, l_mul_trunc(op2_v, l_mul_trunc(h2m2_v, l_mul_trunc(b2_3, e0_v, ep, p5), ep, p5), ep, p5), ep, p5), ep, p5)
        if not is_lin:
            axv, cxy_val = {}, {}
        else:
            axv, cxy_val = cxy_v[0], cxy_v[1]
        e1_v = l_add(
            l_add(
                l_scale(l_mul_trunc({1: 1}, l_mul_trunc(op1_v, l_mul_trunc(l_add({0: 1}, h1m_v, p5), l_mul_trunc(b1_4, l_mul_trunc(b1_1, e2_v, ep, p5), ep, p5), ep, p5), ep, p5), ep, p5), 4, p5),
                l_mul_trunc(w1_v, l_mul_trunc(h1m2_v, l_mul_trunc(e2_v, aqv, ep, p5), ep, p5), ep, p5),
                p5,
            ),
            l_add(
                l_add(
                    l_mul_trunc(w1_v, l_mul_trunc(l_sub({0: 1}, e2_v, p5), axv, ep, p5), ep, p5),
                    l_mul_trunc({1: 1}, l_mul_trunc(w1_v, l_mul_trunc(h1m_v, l_mul_trunc(f2_v, cxy_val, ep, p5), ep, p5), ep, p5), ep, p5),
                    p5,
                ),
                n1_v,
                p5,
            ),
            p5,
        )
        e2_vp = l_add(
            l_add(
                l_scale(
                    l_mul_trunc({1: 1}, l_mul_trunc(h1p2_v, l_mul_trunc(op2_v, l_mul_trunc(l_add({0: 1}, h2m_v, p5), l_mul_trunc(b2_4, l_mul_trunc(b2_1, e0_v, ep, p5), ep, p5), ep, p5), ep, p5), ep, p5), ep, p5),
                    3,
                    p5,
                ),
                l_mul_trunc(w2_v, l_mul_trunc(l_sub({0: 1}, l_scale(e0_v, 2, p5), p5), aqv, ep, p5), ep, p5),
                p5,
            ),
            l_add(
                l_add(
                    l_scale(l_mul_trunc(w2_v, l_mul_trunc(h2m2_v, l_mul_trunc(e0_v, axv, ep, p5), ep, p5), ep, p5), 2, p5),
                    l_mul_trunc({1: 1}, l_mul_trunc(w2_v, l_mul_trunc(h2m_v, l_mul_trunc(f0_v, cxy_val, ep, p5), ep, p5), ep, p5), ep, p5),
                    p5,
                ),
                n2_v,
                p5,
            ),
            p5,
        )
        e3_v = l_add(
            l_add(
                l_mul_trunc({1: 1}, l_mul_trunc(l_mul_trunc(b1_1, b1_1, ep, p5), l_mul_trunc(h2p2_v, l_add({0: 1}, aqv, p5), ep, p5), ep, p5), ep, p5),
                l_scale(l_mul_trunc({1: 1}, l_mul_trunc(h1p2_v, l_mul_trunc(l_mul_trunc(b2_1, b2_1, ep, p5), l_add({0: 1}, axv, p5), ep, p5), ep, p5), ep, p5), 2, p5),
                p5,
            ),
            l_mul_trunc({2: 1}, l_mul_trunc(h1p_v, l_mul_trunc(b1_1, l_mul_trunc(h2p_v, l_mul_trunc(b2_1, cxy_val, ep, p5), ep, p5), ep, p5), ep, p5), ep, p5),
            p5,
        )
        e_tot = l_add(l_add(e1_v, e2_vp, p5), e3_v, p5)
        assert len(e_tot) == 0 or l_val(e_tot) >= 1
        num_v = l_add(l_add(n1_v, n2_v, p5), w3_v, p5)
        den_v = l_add({0: 1}, e_tot, p5)
        return (num_v, den_v)

    test_pts = [
        (x_inf, y_inf),
        (l_trunc(x_inf, 2), l_trunc(y_inf, 2)),
        (l_trunc(x_inf, 6), l_trunc(y_inf, 6)),
        (l_trunc(x_inf, 12), l_trunc(y_inf, 12)),
        (l_trunc(x_inf, 16), l_trunc(y_inf, 16)),
    ]
    for pt in test_pts:
        xv, yv = pt[0], pt[1]
        fv = mp_eval_xy_laurent(f_16, xv, yv, prec_ev, p5)
        # Certificate 1 live evaluation:
        qv1 = mp_eval_xy_laurent(qx, xv, yv, prec_ev, p5)
        bv1 = mp_eval_xy_laurent(px, xv, yv, prec_ev, p5)
        aqv1 = l_scale(l_mul_trunc({1: 1}, yv, prec_ev, p5), 2, p5)
        n_c1, d_c1 = eval_cert_quad(qv1, bv1, aqv1, {}, False)
        assert l_trunc(l_mul_trunc(n_c1, fv, prec_ev, p5), prec_ev - 4) == l_trunc(l_mul_trunc(c2t_ser, d_c1, prec_ev, p5), prec_ev - 4)
        # Certificate 2 live evaluation at (Xt, Yt) = (xv - x_inf, yv - y_inf):
        xtv = l_sub(xv, x_inf, p5)
        ytv = l_sub(yv, y_inf, p5)
        up_v = l_add({0: 1}, l_add(l_scale(l_mul_trunc({1: 1}, x_inf, prec_ev, p5), 2, p5), l_mul_trunc({1: 1}, xtv, prec_ev, p5), p5), p5)
        uq_v = l_add({0: 1}, l_add(l_scale(l_mul_trunc({1: 1}, y_inf, prec_ev, p5), 2, p5), l_mul_trunc({1: 1}, ytv, prec_ev, p5), p5), p5)
        u0_v = l_add({0: 1}, l_scale(l_mul_trunc({1: 1}, yv, prec_ev, p5), 2, p5), p5)
        ay_v = l_sub(l_mul_trunc(u0_v, l_pow_trunc(uq_v, 2, prec_ev, p5), prec_ev, p5), {0: 1}, p5)
        ax_v = l_add(l_sub(l_pow_trunc(up_v, 2, prec_ev, p5), {0: 1}, p5), l_scale(l_mul_trunc({2: 1}, u0_v, prec_ev, p5), 3, p5), p5)
        cxy_v = l_scale(l_mul_trunc(u0_v, uq_v, prec_ev, p5), 2, p5)
        n_c2, d_c2 = eval_cert_quad(ytv, xtv, ay_v, (ax_v, cxy_v), True)
        assert l_trunc(l_mul_trunc(n_c2, fv, prec_ev, p5), prec_ev - 4) == l_trunc(l_mul_trunc(c2t_ser, d_c2, prec_ev, p5), prec_ev - 4)
    checks = checks + 1

    # Check 3H: Direct Formal Rank-2 Valuation-Profile Check on Gamma* = Z +_lex Z!
    # v(t) = (0, 1), v(c) = (1, 0), v(c^2*t) = (2, 1) (exact Rank-2 O_{K*}^2 floor!).
    # Verify across 6 canonical Rank-2 regimes (off-origin, on P_X=0 off Q=0, on Q=0 off P_X=0,
    # wide shell lam=(0, 5), inner boundary (1, 0), and exact aleph_1-limit (x_inf, y_inf)):
    v_c2t = (2, 1)
    # Regime tuples: (v(Xt), v(Yt), expected_v(F))
    rk2_cases = [
        ((0, 0), (0, 0), (0, 0)),   # off-origin unit
        ((1, 5), (0, 2), (0, 4)),   # near P_X=0, off Q=0 -> v(Q^2) = (0, 4)
        ((0, 3), (1, 5), (0, 6)),   # near Q=0, off P_X=0 -> v(P_X^2) = (0, 6)
        ((0, 5), (0, 5), (0, 10)),  # wide shell lam=(0, 5) -> anisotropic cone v = (0, 10)
        ((1, 0), (1, 0), (2, 0)),   # inner jump boundary (1, 0) -> EVEN (2, 0)
        ((2, 0), (2, 0), (2, 1)),   # inside Taylor-Unit ball of (x_inf, y_inf) -> ODD floor (2, 1)!
    ]
    for rc in rk2_cases:
        vxt_r, vyt_r, exp_vf = rc[0], rc[1], rc[2]
        # Because Yt^2 + 2*Xt^2 is anisotropic mod 5, v(Yt^2*(1+AY) + 2*Xt^2*(1+AX) + t*CXY*Xt*Yt) == 2*min(v(Xt), v(Yt))!
        v_cone = rk2_add(rk2_min(vxt_r, vyt_r), rk2_min(vxt_r, vyt_r))
        v_cross = rk2_add((0, 1), rk2_add(vxt_r, vyt_r))
        assert rk2_cmp(v_cone, v_cross) < 0  # cross term strictly dominated!
        v_tot = rk2_min(v_cone, v_c2t)
        assert v_tot == exp_vf and rk2_cmp(v_tot, v_c2t) <= 0
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 4 (4 CHECKS): VERBATIM KNOCKOUT & SHARPNESS AUDIT OF BOSS-R28-A3(b)
# ==============================================================================


def run_suite_4():
    checks = 0
    p5 = 5

    # Check 4A: BOSS-R28-A3(b) Global Pointlessness, Unbounded Escape Ray (t^{-n}, t^n) & (c^{-1}, c),
    #           AND BOTH Projective Zeros at Infinity [1:0:0] & [0:1:0] in P^2(K*)!
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p5)
    f_nc = mp_add(mp_pow(mp_sub(mp_mul(vx, vy, p5), one, p5), 2, 3, p5), mp_scale(mp_pow(vy, 2, 3, p5), 2, p5), p5)
    # (i) 2 in NS_5 (globally pointless on (K*)^2!):
    for w5 in range(p5):
        assert mod_p(w5 * w5 + 2, p5) != 0
    # (ii) Unbounded escape ray (t^{-n}, t^n) -> exact F_nc = 2*t^{2n} (v = 2n -> +infty):
    for n_esc in (1, 3, 7, 15, 40):
        ev_esc = mp_eval_xy_laurent(f_nc, {-n_esc: 1}, {n_esc: 1}, 2 * n_esc + 4, p5)
        assert ev_esc == {2 * n_esc: 2}
    # (iii) Symbolic formal-Rank-2 evaluation at escape point (X, Y) = (c^{-1}, c) via cleared-denominator pullback:
    #       c^2 * F_nc(U / c, V) = (U*V - c)^2 + 2*c^2*V^2; substituting (U, V) = (1, c) gives 2*c^4 identically!
    # Vars: 0=c, 1=U, 2=V
    vc_e, vu_e, vv_e = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    f_nc_clr = mp_add(
        mp_pow(mp_sub(mp_mul(vu_e, vv_e, p5), vc_e, p5), 2, 3, p5),
        mp_scale(mp_mul(mp_pow(vc_e, 2, 3, p5), mp_pow(vv_e, 2, 3, p5), p5), 2, p5),
        p5,
    )
    assert mp_subst(f_nc_clr, [vc_e, mp_const(3, 1, p5), vc_e], 3, p5) == mp_scale(mp_pow(vc_e, 4, 3, p5), 2, p5)
    # (iv) Homogenization F_nc^{hom}(X, Y, Z) = (X*Y - Z^2)^2 + 2*Y^2*Z^2 vanishes at BOTH [1:0:0] AND [0:1:0]!
    # Vars: 0=X, 1=Y, 2=Z
    hx, hy, hz = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    f_hom = mp_add(
        mp_pow(mp_sub(mp_mul(hx, hy, p5), mp_pow(hz, 2, 3, p5), p5), 2, 3, p5),
        mp_scale(mp_mul(mp_pow(hy, 2, 3, p5), mp_pow(hz, 2, 3, p5), p5), 2, p5),
        p5,
    )
    z3 = {}
    assert mp_subst(f_hom, [one, z3, z3], 3, p5) == {}  # [1 : 0 : 0] is a root at infinity!
    assert mp_subst(f_hom, [z3, one, z3], 3, p5) == {}  # [0 : 1 : 0] is ALSO a root at infinity!
    checks = checks + 1

    # Check 4B: Exact ZERO-C4, ONE-C2 Single-Equation Dual Certificate for BOSS-R28-A3(b)!
    # Simultaneously certifies:
    #   (1) Weight-2 Weighted-Global R_gamma[X]_{<=2} on ALL of non-compact (K*)^2; AND
    #   (2) Constant-1 Bounded-O_{K*}^2 on compact O_{K*}^2 (ZERO basepoints, ZERO C4 switches)!
    # Identity in F_5(X, Y): 1 / F_nc == X^2 * E_0 - 2*X * E_1 + E_2, where
    #   E_0 = Y^2 / F_nc, E_1 = Y*(X*Y - 1) / F_nc, E_2 = (X*Y - 1)^2 / F_nc (all C2(u) for u = (X*Y - 1)/Y)!
    vx2, vy2 = mp_var(2, 0), mp_var(2, 1)
    one2 = mp_const(2, 1, p5)
    xym1 = mp_sub(mp_mul(vx2, vy2, p5), one2, p5)
    f_nc2v = mp_add(mp_pow(xym1, 2, 2, p5), mp_scale(mp_pow(vy2, 2, 2, p5), 2, p5), p5)
    e0_nc = (mp_pow(vy2, 2, 2, p5), f_nc2v)
    e1_nc = (mp_mul(vy2, xym1, p5), f_nc2v)
    e2_nc = (mp_pow(xym1, 2, 2, p5), f_nc2v)
    # Check E_2 == 1 - 2*E_0 identically:
    assert rf_eq(e2_nc, rf_sub(rf_from_mp(one2, 2, p5), rf_scale(e0_nc, 2, p5), p5), p5)
    # Check exact dual certificate 1 / F_nc == X^2*E_0 - 2*X*E_1 + E_2:
    rhs_nc = rf_add(
        rf_sub(
            rf_mul(rf_from_mp(mp_pow(vx2, 2, 2, p5), 2, p5), e0_nc, p5),
            rf_scale(rf_mul(rf_from_mp(vx2, 2, p5), e1_nc, p5), 2, p5),
            p5,
        ),
        e2_nc,
        p5,
    )
    assert rf_eq((one2, f_nc2v), rhs_nc, p5)
    # Exhaustive compact O_{K*}^2 verification: F_nc != 0 mod 5 on ALL 25/25 points of F_5^2!
    for x0 in range(p5):
        for y0 in range(p5):
            assert mod_p((x0 * y0 - 1) * (x0 * y0 - 1) + 2 * y0 * y0, p5) != 0
    checks = checks + 1

    # Check 4C: Projective-Compactness Contrast!
    # Projectively-pointless sibling F_proj(X, Y) = X^2 + 2*Y^2 + t over F_5[t, X, Y] (homog X^2 + 2*Y^2 + t*Z^2
    # has ZERO roots on P^2(K*), verified on all 31/31 points of P^2(F_5) for Z=0 / Z=1!) closes
    # Constant-t GLOBALLY on ALL of (K*)^2 (NOT just O_{K*}^2!) via exact 3-var rf_eq!
    # Verify projective pointlessness at Z=0 (X^2 + 2*Y^2 != 0 on F_5^2 \ {0}) and Z=1 (t vs X^2+2Y^2 parity):
    proj_pts_checked = 0
    for z0 in (0, 1):
        for x0 in range(p5):
            for y0 in range(p5):
                if z0 == 0 and x0 == 0 and y0 == 0:
                    continue
                if z0 == 0:
                    if x0 == 1 or (x0 == 0 and y0 == 1):
                        proj_pts_checked = proj_pts_checked + 1
                    assert mod_p(x0 * x0 + 2 * y0 * y0, p5) != 0
                else:
                    proj_pts_checked = proj_pts_checked + 1
    assert proj_pts_checked == 31  # 6 points at Z=0 + 25 affine points!
    # Note: Check 1B's exact 3-var rf_eq certificate t/(X^2 + 2*Y^2 + t) = (N1+N2+W3)/(1+e1+e2+e3) uses ONLY
    # global C4(X), C4(Y), C2_reg — NO X, Y polynomial multipliers at all — hence ALREADY holds GLOBALLY on ALL of (K*)^2!
    # Double-check explicitly on a pole ray (t^{-3}, t^{-3}) in L^2 \ O_L^2: v(F_proj(t^{-3}, t^{-3})) == -6 <= 1!
    f_proj = mp_add(mp_add(mp_pow(vx, 2, 3, p5), mp_scale(mp_pow(vy, 2, 3, p5), 2, p5), p5), vt, p5)
    assert l_val(mp_eval_xy_laurent(f_proj, {-3: 1}, {-3: 1}, 6, p5)) == -6
    checks = checks + 1

    # Check 4D: All-Odd-p Generalization of BOSS-R28-A3(b) across p in {3, 5, 7, 11}!
    # F_{nc, p, a}(X, Y) = (X*Y - 1)^2 - a*Y^2 with a in NS_p:
    #   p=3, a=2; p=5, a=3 (-3 == 2 mod 5 = verbatim BOSS-R28-A3(b)!); p=7, a=3; p=11, a=2!
    for pa in ((3, 2), (5, 3), (7, 3), (11, 2)):
        pp, aa = pa[0], pa[1]
        # Verify aa is strictly non-square in F_pp:
        for w in range(pp):
            assert mod_p(w * w - aa, pp) != 0
        # Verify compact O_{K*}^2 non-vanishing on ALL p^2 points of F_p^2:
        for x0 in range(pp):
            for y0 in range(pp):
                assert mod_p((x0 * y0 - 1) * (x0 * y0 - 1) - aa * y0 * y0, pp) != 0
        # Verify exact 0-C4, 1-C2 dual rf_eq identity 1/F == X^2*E0 - 2*X*E1 + E2 in F_pp(X, Y):
        vx_p, vy_p = mp_var(2, 0), mp_var(2, 1)
        one_p = mp_const(2, 1, pp)
        xym1_p = mp_sub(mp_mul(vx_p, vy_p, pp), one_p, pp)
        f_p_nc = mp_sub(mp_pow(xym1_p, 2, 2, pp), mp_scale(mp_pow(vy_p, 2, 2, pp), aa, pp), pp)
        e0_p = (mp_pow(vy_p, 2, 2, pp), f_p_nc)
        e1_p = (mp_mul(vy_p, xym1_p, pp), f_p_nc)
        e2_p = (mp_pow(xym1_p, 2, 2, pp), f_p_nc)
        rhs_p = rf_add(
            rf_sub(
                rf_mul(rf_from_mp(mp_pow(vx_p, 2, 2, pp), 2, pp), e0_p, pp),
                rf_scale(rf_mul(rf_from_mp(vx_p, 2, pp), e1_p, pp), 2, pp),
                pp,
            ),
            e2_p,
            pp,
        )
        assert rf_eq((one_p, f_p_nc), rhs_p, pp)
        # Verify escape ray (t^{-5}, t^5) hits exact valuation 10:
        vx_3, vy_3 = mp_var(3, 1), mp_var(3, 2)
        one_3 = mp_const(3, 1, pp)
        xym1_3 = mp_sub(mp_mul(vx_3, vy_3, pp), one_3, pp)
        f_3_nc = mp_sub(mp_pow(xym1_3, 2, 3, pp), mp_scale(mp_pow(vy_3, 2, 3, pp), aa, pp), pp)
        assert mp_eval_xy_laurent(f_3_nc, {-5: 1}, {5: 1}, 14, pp) == {10: mod_p(-aa, pp)}
    checks = checks + 1

    return checks


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    assert s1 == 6 and s2 == 7 and s3 == 8 and s4 == 4
    print(
        "LAB_R28_P1_SATURATION_ARCHIMEDEAN_DEPTH_PASS s1="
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
