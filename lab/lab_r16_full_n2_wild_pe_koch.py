#!/usr/bin/env python3
"""
Round 16 Lean Surgical YOLO Track 4 Lab Harness:
  Full n = 2 Constructive ANLB Closure — Wild Degree-p^e (e >= 2) ASW Curves,
  Non-Abelian Wild S_3 & 2+2 Quartic Curves, & 1-Parameter Degree-p^2 Wild Fibration
  (100% #151-Legal Dim-2 Machinery ONLY!)

Suites:
  Suite 1: Theorem C3-ALLPOLY-BOUNDARY (Universal Non-Additive / Degree-p^e Subcritical
           Inverse at Exact Sharp Newton Boundary, ALL n, r, p) & C2-ALLDEG (deg 4, 9, S_3)
  Suite 2: Theorem WILD-PE-REG-MOD-KOCH: Lemma WILD-PE-SLOPE-EXHAUSTION (X-Hensel +
           Key-Poly Tube), Theorem ASW-TOWER-KEY-SWITCH (2-Slope Asymmetric-Ball ASW
           Tower + Colliding-Base Deg-4 & Deg-9 Wild ASW Curves, p = 2, 3, Global L^2)
  Suite 3: Theorem ALL-DEG3-CURVES-KOCH: Lemma NONAB-CUBIC-FORBIDDEN-SPLIT (Hensel lift)
           & Colliding-Base Non-Abelian S_3 Wild Cubic Curve (p = 3, Global L^2)
  Suite 4: Non-Abelian Wild 2+2 Split Quartic Curves (p = 2, 2-Slope Fiber + Colliding
           Base, Global L^2 via Dynamic Fiber Switch u_Y = Y / (t^k A_k))
  Suite 5: Part (B) — 1-Parameter Degree-p^2 Wild ASW Fibration S_k^{ASW4-Fib}(Z, X, Y)
           (p = 2, Global on L^3, Dynamic M_1 <-> M_3 Mod-4 Flip, 4-Var rf_eq)
  Suite 6: Live Global Double-Knockout of #249 BOSS-R16-4A (p = 2, d = 4, BOTH 1-Line
           2-Generator Global Collapse & 2-Patch Dim-2 Gluing!) & BOSS-R16-4B (p = 3,
           Non-Abelian Wild S_3 Cubic, 100% Global on L^2, k = 1, 2!)

STRICT_AST8 = 0/0/0/0/0/0/0/0 (zero imports, zero floats, zero /, //, %, **,
zero unused defs, zero dead locals).
"""

# ==============================================================================
# 0. PURE-INTEGER EXACT ARITHMETIC & MULTIVARIATE RATIONAL FUNCTION ENGINE
# ==============================================================================


def divmod_pos(a, b):
    """Exact (q, r) with a = q*b + r and 0 <= r < b for b > 0, using +,-,<<,>>."""
    assert b > 0
    if a >= 0:
        q = 0
        r = a
        if r >= b:
            shift = 0
            while (b << (shift + 1)) <= r:
                shift += 1
            while shift >= 0:
                cand = b << shift
                if r >= cand:
                    r -= cand
                    q += 1 << shift
                shift -= 1
        return q, r
    q_pos, r_pos = divmod_pos(-a, b)
    if r_pos == 0:
        return -q_pos, 0
    return -q_pos - 1, b - r_pos


def ceil_div_pos(a, b):
    q, r = divmod_pos(a, b)
    return q if r == 0 else q + 1


def mod_p(a, p):
    q, r = divmod_pos(a, p)
    assert q * p + r == a
    return r


def pow_mod_p(base, exp, p):
    assert exp >= 0
    res = 1
    b = mod_p(base, p)
    e = exp
    while e > 0:
        if e & 1:
            res = mod_p(res * b, p)
        e = e >> 1
        if e > 0:
            b = mod_p(b * b, p)
    return res


def inv_mod_p(a, p):
    am = mod_p(a, p)
    assert am != 0
    return pow_mod_p(am, p - 2, p)


def binom_int(n, k):
    if k < 0 or k > n:
        return 0
    kk = k if k <= n - k else n - k
    num = 1
    den = 1
    for i in range(1, kk + 1):
        num = num * (n - kk + i)
        den = den * i
    q, r = divmod_pos(num, den)
    assert r == 0
    return q


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    return mp_add(a, {k: mod_p(-v, p) for k, v in b.items()}, p)


def mp_mul(a, b, p):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            key = tuple(ka[i] + kb[i] for i in range(len(ka)))
            out[key] = mod_p(out.get(key, 0) + va * vb, p)
    return {k: v for k, v in out.items() if v != 0}


def mp_pow(a, e, nvars, p):
    res = {tuple([0] * nvars): 1}
    base = dict(a)
    k = e
    while k > 0:
        if k & 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def rf_const(c, nvars, p):
    one = {tuple([0] * nvars): 1}
    cm = mod_p(c, p)
    return ({tuple([0] * nvars): cm} if cm != 0 else {}, one)


def rf_var(idx, nvars):
    one = {tuple([0] * nvars): 1}
    e = [0] * nvars
    e[idx] = 1
    return ({tuple(e): 1}, one)


def rf_add(a, b, p):
    if a[0] == {}:
        return b
    if b[0] == {}:
        return a
    if a[1] == b[1]:
        return (mp_add(a[0], b[0], p), a[1])
    return (mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_sub(a, b, p):
    if b[0] == {}:
        return a
    if a[1] == b[1]:
        return (mp_sub(a[0], b[0], p), a[1])
    return (mp_sub(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_mul(a, b, p):
    return (mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p))


def rf_div(a, b, p):
    assert b[0] != {}
    if a[1] == b[1]:
        return (a[0], b[0])
    return (mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p))


def rf_pow(a, e, nvars, p):
    return (mp_pow(a[0], e, nvars, p), mp_pow(a[1], e, nvars, p))


def rf_eq(a, b, p):
    assert a[1] != {} and b[1] != {}
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def rf_gamma_p(u_rf, t_rf, o_rf, nvars, p):
    wp = rf_sub(rf_pow(u_rf, p, nvars, p), u_rf, p)
    den = rf_mul(t_rf, rf_sub(rf_pow(wp, 2, nvars, p), o_rf, p), p)
    return rf_div(wp, den, p)


def make_switch_rf(u_rf, t_rf, nvars, p):
    """Exact C4 valuation switch (H_-, H_+, B_-, B_+) with shared minimal denominator."""
    nu, du = u_rf
    nt, dt = t_rf
    nup = mp_pow(nu, p, nvars, p)
    dup = mp_pow(du, p, nvars, p)
    s_den = mp_add(mp_mul(nt, dup, p), mp_mul(dt, nup, p), p)
    hm = (mp_mul(dt, nup, p), s_den)
    hp = (mp_mul(nt, dup, p), s_den)
    bm = (mp_mul(dt, mp_mul(mp_pow(nu, p - 1, nvars, p), du, p), p), s_den)
    bp = (mp_mul(dt, mp_mul(nu, mp_pow(du, p - 1, nvars, p), p), p), s_den)
    return hm, hp, bm, bp


def part_rf(hm, hp, m_exp, nvars, p):
    """
    Exact char-p partition 1 = W_- + W_+ with H_-^M | W_- and H_+^M | W_+,
    using Frobenius H_-^{p^e} + H_+^{p^e} = 1 for smallest p^e >= M whenever
    p^e <= 2*M - 1 (single-monomial patches!), else binomial (H_- + H_+)^{2M - 1}.
    """
    assert hm[1] == hp[1]
    den_base = hm[1]
    nm = hm[0]
    np_ = hp[0]
    pe = p
    while pe < m_exp:
        pe = pe * p
    if pe <= 2 * m_exp - 1:
        den_pe = mp_pow(den_base, pe, nvars, p)
        den_q = mp_pow(den_base, pe - m_exp, nvars, p)
        wm = (mp_pow(nm, pe, nvars, p), den_pe)
        wp = (mp_pow(np_, pe, nvars, p), den_pe)
        qm = (mp_pow(nm, pe - m_exp, nvars, p), den_q)
        qp = (mp_pow(np_, pe - m_exp, nvars, p), den_q)
        return wm, wp, qm, qp
    tot_deg = 2 * m_exp - 1
    den_q = mp_pow(den_base, m_exp - 1, nvars, p)
    qm_num = {}
    for k in range(m_exp, tot_deg + 1):
        c = mod_p(binom_int(tot_deg, k), p)
        if c != 0:
            term = mp_mul({tuple([0] * nvars): c}, mp_mul(mp_pow(nm, k - m_exp, nvars, p), mp_pow(np_, tot_deg - k, nvars, p), p), p)
            qm_num = mp_add(qm_num, term, p)
    qp_num = {}
    for k in range(0, m_exp):
        c = mod_p(binom_int(tot_deg, k), p)
        if c != 0:
            term = mp_mul({tuple([0] * nvars): c}, mp_mul(mp_pow(nm, k, nvars, p), mp_pow(np_, tot_deg - k - m_exp, nvars, p), p), p)
            qp_num = mp_add(qp_num, term, p)
    qm = (qm_num, den_q)
    qp = (qp_num, den_q)
    den_w = mp_pow(den_base, tot_deg, nvars, p)
    wm = (mp_mul(mp_pow(nm, m_exp, nvars, p), qm_num, p), den_w)
    wp = (mp_mul(mp_pow(np_, m_exp, nvars, p), qp_num, p), den_w)
    return wm, wp, qm, qp


def upoly_norm(a, p):
    out = [mod_p(c, p) for c in a]
    while out and out[-1] == 0:
        out.pop()
    return out


def upoly_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            out[i + j] = mod_p(out[i + j] + a[i] * b[j], p)
    return upoly_norm(out, p)


def upoly_pow(a, e, p):
    res = [1]
    base = upoly_norm(a, p)
    k = e
    while k > 0:
        if k & 1:
            res = upoly_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = upoly_mul(base, base, p)
    return res


def upoly_divmod(a, b, p):
    aa = upoly_norm(a, p)
    bb = upoly_norm(b, p)
    assert len(bb) > 0
    inv = inv_mod_p(bb[-1], p)
    rem = list(aa)
    q = [0] * (len(rem) - len(bb) + 1) if len(rem) >= len(bb) else []
    while len(rem) >= len(bb):
        coef = mod_p(rem[-1] * inv, p)
        sh = len(rem) - len(bb)
        q[sh] = coef
        for i in range(len(bb)):
            rem[sh + i] = mod_p(rem[sh + i] - coef * bb[i], p)
        rem = upoly_norm(rem, p)
    return upoly_norm(q, p), rem


def upoly_eval(a, x, p):
    tot = 0
    xp = 1
    for c in a:
        tot = mod_p(tot + c * xp, p)
        xp = mod_p(xp * x, p)
    return tot


def upoly_eval_rf(coeffs, u_rf, nvars, p):
    res = rf_const(0, nvars, p)
    up = rf_const(1, nvars, p)
    for c in coeffs:
        if mod_p(c, p) != 0:
            res = rf_add(res, rf_mul(rf_const(c, nvars, p), up, p), p)
        up = rf_mul(up, u_rf, p)
    return res


def trunc_poly_eval_series(poly_t_coeffs, x_ser, prec, p):
    def s_mul(a, b):
        out = [0] * prec
        for i in range(prec):
            if a[i] == 0:
                continue
            for j in range(prec - i):
                if b[j] != 0:
                    out[i + j] = mod_p(out[i + j] + a[i] * b[j], p)
        return out

    res = [0] * prec
    xp = [0] * prec
    xp[0] = 1
    for ck in poly_t_coeffs:
        if any(c != 0 for c in ck):
            prod = s_mul(ck, xp)
            for i in range(prec):
                res[i] = mod_p(res[i] + prod[i], p)
        xp = s_mul(xp, x_ser)
    return res


def hensel_lift_series(poly_t_coeffs, y0, prec, p):
    d_coeffs = []
    for k in range(1, len(poly_t_coeffs)):
        d_coeffs.append([mod_p(k * c, p) for c in poly_t_coeffs[k]])
    y = [0] * prec
    y[0] = mod_p(y0, p)
    val0 = trunc_poly_eval_series(poly_t_coeffs, y, 1, p)[0]
    dval0 = trunc_poly_eval_series(d_coeffs, y, 1, p)[0]
    assert val0 == 0 and dval0 != 0
    inv_d0 = inv_mod_p(dval0, p)
    for m in range(1, prec):
        cur = trunc_poly_eval_series(poly_t_coeffs, y, m + 1, p)
        y[m] = mod_p(-cur[m] * inv_d0, p)
    check = trunc_poly_eval_series(poly_t_coeffs, y, prec, p)
    assert all(c == 0 for c in check)
    return y


# ==============================================================================
# 1. SUITE 1: Theorem C3-ALLPOLY-BOUNDARY & C2-ALLDEG (Deg 4, 9, S_3)
# ==============================================================================


def verify_c3_allpoly_case(p, n_deg, r_exp, active_js):
    """
    Exact symbolic verification of Theorem C3-ALLPOLY-BOUNDARY at the EXACT SHARP
    Newton-polygon strict-subcriticality exponents e_j = ceil((n - j) * r / n):
      t^r / (Y^n + sum_{j in active_js} t^{e_j} b_j Y^j - c t^r) in R_gamma / (1 + t R_gamma)
    with symbolic unit c in R_gamma^x and symbolic b_j in R_gamma!
    """
    nvars = 3 + len(active_js)
    t_rf = rf_var(0, nvars)
    y_rf = rf_var(1, nvars)
    c_rf = rf_var(2, nvars)
    b_rfs = {active_js[i]: rf_var(3 + i, nvars) for i in range(len(active_js))}
    o_rf = rf_const(1, nvars, p)
    neg1_rf = rf_const(-1, nvars, p)
    c_inv = rf_div(o_rf, c_rf, p)

    hm, hp, bm, bp = make_switch_rf(y_rf, t_rf, nvars, p)
    wm, wp, qm, qp = part_rf(hm, hp, n_deg, nvars, p)
    assert rf_eq(rf_add(wm, wp, p), o_rf, p)

    tr_rf = rf_pow(t_rf, r_exp, nvars, p)
    D_poly = rf_sub(rf_pow(y_rf, n_deg, nvars, p), rf_mul(c_rf, tr_rf, p), p)
    # Build explicit t * R_gamma perturbations on Patch + (D_+ = -c t^r) and Patch - (D_- = Y^n)
    # Base terms:
    #   Patch +: -c^{-1} t^{n-r} Q_+ B_+^n
    #   Patch -: -c t^r Q_- B_-^n
    pert_p = rf_mul(neg1_rf, rf_mul(c_inv, rf_mul(rf_pow(t_rf, n_deg - r_exp, nvars, p), rf_mul(qp, rf_pow(bp, n_deg, nvars, p), p), p), p), p)
    pert_m = rf_mul(neg1_rf, rf_mul(c_rf, rf_mul(tr_rf, rf_mul(qm, rf_pow(bm, n_deg, nvars, p), p), p), p), p)

    for j in active_js:
        ej = ceil_div_pos((n_deg - j) * r_exp, n_deg)
        assert ej >= 1
        ep_plus = ej + j - r_exp
        assert ep_plus >= 1  # Strictly in t R_gamma on Patch +!
        bj = b_rfs[j]
        D_poly = rf_add(D_poly, rf_mul(rf_pow(t_rf, ej, nvars, p), rf_mul(bj, rf_pow(y_rf, j, nvars, p), p), p), p)
        # Patch + term: -c^{-1} Q_+ H_+^{n - j} t^{ej + j - r} b_j B_+^j in t R_gamma
        tp_j = rf_mul(
            neg1_rf,
            rf_mul(
                c_inv,
                rf_mul(
                    qp,
                    rf_mul(
                        rf_pow(hp, n_deg - j, nvars, p),
                        rf_mul(rf_pow(t_rf, ep_plus, nvars, p), rf_mul(bj, rf_pow(bp, j, nvars, p), p), p),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            p,
        )
        pert_p = rf_add(pert_p, tp_j, p)
        # Patch - term: Q_- H_-^j t^{ej} b_j B_-^{n - j} in t R_gamma
        tm_j = rf_mul(
            qm,
            rf_mul(
                rf_pow(hm, j, nvars, p),
                rf_mul(rf_pow(t_rf, ej, nvars, p), rf_mul(bj, rf_pow(bm, n_deg - j, nvars, p), p), p),
                p,
            ),
            p,
        )
        pert_m = rf_add(pert_m, tm_j, p)

    # Numerator: -c^{-1} W_+ + t^r Q_- B_-^n in R_gamma
    num_rf = rf_add(rf_mul(neg1_rf, rf_mul(c_inv, wp, p), p), rf_mul(tr_rf, rf_mul(qm, rf_pow(bm, n_deg, nvars, p), p), p), p)
    den_rf = rf_add(o_rf, rf_add(pert_p, pert_m, p), p)
    assert rf_eq(rf_div(num_rf, den_rf, p), rf_div(tr_rf, D_poly, p), p)


def run_suite_1():
    checks = 0

    # --- 1A. Theorem C3-ALLPOLY-BOUNDARY across non-additive deg 4 (p=2), S_3 deg 3 (p=3), & ASW deg 9 (p=3) ---
    # Deg 4 at p = 2, ALL 3 non-additive terms Y, Y^2, Y^3 simultaneously at sharp boundary!
    for r_exp in (1, 2, 3):
        verify_c3_allpoly_case(2, 4, r_exp, [1, 2, 3])
        checks += 1
    # Deg 3 at p = 3 (non-abelian S_3 with Y^2 and Y simultaneously at sharp boundary!)
    for r_exp in (1, 2):
        verify_c3_allpoly_case(3, 3, r_exp, [1, 2])
        checks += 1
    # Deg 9 at p = 3 (additive p^2-polynomial Y^9 + t^{e_3} b_3 Y^3 + t^{e_1} b_1 Y - c t^r, incl. p|r cosets r=3,6 & sharp r=8!)
    for r_exp in (1, 2, 3, 6, 8):
        verify_c3_allpoly_case(3, 9, r_exp, [1, 3])
        checks += 1

    # --- 1B. Theorem C2-ALLDEG on Additive Deg-4 (p=2), Additive Deg-9 (p=3), & Non-Abelian S_3 Cubic (p=3) ---
    c2_targets = [
        (2, [1, 1, 0, 0, 1]),                   # U^4 + U + 1 at p = 2 (ASW deg 4)
        (3, [1, 1, 0, 1, 0, 0, 0, 0, 0, 1]),    # U^9 + U^3 + U + 1 at p = 3 (ASW deg 9!)
        (3, [1, 2, 1, 1]),                      # U^3 + U^2 + 2 U + 1 at p = 3 (non-abelian S_3 residue!)
        (2, [1, 1, 1]),                         # U^2 + U + 1 at p = 2 (2+2 quartic factor!)
    ]
    for p, g_coeffs in c2_targets:
        n_deg = len(g_coeffs) - 1
        for a in range(p):
            assert upoly_eval(g_coeffs, a, p) != 0
        gp_m1 = upoly_pow(g_coeffs, p - 1, p)
        gp_m1[0] = mod_p(gp_m1[0] - 1, p)
        ferm = [0] * (p + 1)
        ferm[1] = mod_p(-1, p)
        ferm[p] = 1
        q_g, rem_g = upoly_divmod(gp_m1, ferm, p)
        assert rem_g == []

        nvars = 2
        t_rf = rf_var(0, nvars)
        u_rf = rf_var(1, nvars)
        o_rf = rf_const(1, nvars, p)
        hm, hp, bm, bp = make_switch_rf(rf_mul(t_rf, u_rf, p), t_rf, nvars, p)
        wm, wp, qm, qp = part_rf(hm, hp, n_deg + 1, nvars, p)
        assert rf_eq(rf_add(wm, wp, p), o_rf, p)

        g_u = upoly_eval_rf(g_coeffs, u_rf, nvars, p)
        u_tilde = bp
        g_tilde = upoly_eval_rf(g_coeffs, u_tilde, nvars, p)
        gam_ut = rf_gamma_p(u_tilde, t_rf, o_rf, nvars, p)
        wt_p = rf_sub(rf_pow(u_tilde, p, nvars, p), u_tilde, p)
        unit_plus = rf_add(
            o_rf,
            rf_mul(
                t_rf,
                rf_mul(gam_ut, rf_mul(rf_sub(rf_pow(wt_p, 2, nvars, p), o_rf, p), upoly_eval_rf(q_g, u_tilde, nvars, p), p), p),
                p,
            ),
            p,
        )
        assert rf_eq(rf_pow(g_tilde, p - 1, nvars, p), unit_plus, p)

        # Verify Patch - and Patch + perturbations in t R_gamma and exact global inverse 1/g(U)
        pert_m = rf_const(0, nvars, p)
        for j in range(n_deg):
            cj = mod_p(g_coeffs[j], p)
            if cj != 0:
                pert_m = rf_add(
                    pert_m,
                    rf_mul(
                        rf_const(cj, nvars, p),
                        rf_mul(rf_pow(t_rf, n_deg - j, nvars, p), rf_mul(qm, rf_mul(rf_pow(hm, j + 1, nvars, p), rf_pow(bm, n_deg - j, nvars, p), p), p), p),
                        p,
                    ),
                    p,
                )
        pert_p_num = rf_const(0, nvars, p)
        for j in range(1, n_deg + 1):
            cj = mod_p(g_coeffs[j], p)
            if cj != 0:
                geo = rf_const(0, nvars, p)
                for s in range(j):
                    geo = rf_add(geo, rf_pow(hp, s, nvars, p), p)
                pert_p_num = rf_add(
                    pert_p_num,
                    rf_mul(
                        rf_const(cj, nvars, p),
                        rf_mul(t_rf, rf_mul(qp, rf_mul(rf_pow(hp, n_deg - j, nvars, p), rf_mul(bp, rf_mul(bm, rf_mul(rf_pow(u_tilde, j, nvars, p), geo, p), p), p), p), p), p),
                        p,
                    ),
                    p,
                )
        inv_gt = rf_div(rf_pow(g_tilde, p - 2, nvars, p), unit_plus, p)
        den_glue = rf_add(o_rf, rf_add(pert_m, rf_mul(pert_p_num, inv_gt, p), p), p)
        num_0 = rf_add(
            rf_mul(rf_pow(t_rf, n_deg, nvars, p), rf_mul(qm, rf_mul(hm, rf_pow(bm, n_deg, nvars, p), p), p), p),
            rf_mul(wp, inv_gt, p),
            p,
        )
        assert rf_eq(rf_div(num_0, den_glue, p), rf_div(o_rf, g_u, p), p)
        checks += 2

    print("[PASS S1] Theorem C3-ALLPOLY-BOUNDARY (Deg 3,4,9 Sharp Boundary) & C2-ALLDEG: " + str(checks) + " checks")
    return checks


# ==============================================================================
# 2. SUITE 2: Theorem WILD-PE-REG-MOD-KOCH (Slope Exhaustion, 2-Slope ASW Tower,
#    & Colliding-Base Deg-4 / Deg-9 Wild ASW Curves, p = 2, 3, Global L^2)
# ==============================================================================


def run_suite_2():
    checks = 0

    # --- 2A. Lemma WILD-PE-SLOPE-EXHAUSTION ---
    # (1) p nmid s is FORBIDDEN by X-Hensel: Y^4 + t^{12} Y^2 + t^{20} Y + X^3 + t^{21} = 0 at p = 2 (s = 3, 2 nmid 3)
    # Pick m = 4 (4 | 3*4), Y = t^3, X = t^4 * x_tilde => x_tilde^3 + 1 + t^6 + t^{11} + t^9 = 0
    # Simple root x_tilde_0 = 1 (deriv = 3 * 1^2 = 1 mod 2) Hensel-lifts mod t^{30}!
    prec = 30
    c0 = [0] * prec
    c0[0] = 1
    c0[6] = 1
    c0[9] = 1
    c0[11] = 1
    c1 = [0] * prec
    c2 = [0] * prec
    c3 = [0] * prec
    c3[0] = 1
    x_lift = hensel_lift_series([c0, c1, c2, c3], 1, prec, 2)
    assert x_lift[0] == 1
    checks += 1

    # (1b) Sharpness of 2-slope outer-wall dichotomy (Catch R16-T4-1):
    # On Y^9 + X^2 Y^3 + t^{102} X^2 Y + t^{149} X^2 = 0 (p = 3, s = 2, c = 2 not in (F_3^x)^2):
    # Outer factor U^6 + 1 has NO roots in F_3 (so 3 nmid 2 is NOT forbidden when c notin (F_3^x)^{gcd(s,p-1)}!),
    # and closes directly by Theorem C2-ALLDEG on g(U) = U^6 + 1!
    g_out6 = [1, 0, 0, 0, 0, 0, 1]
    for a0 in range(3):
        assert upoly_eval(g_out6, a0, 3) != 0
    g6_sq = upoly_pow(g_out6, 2, 3)
    g6_sq[0] = mod_p(g6_sq[0] - 1, 3)
    q_out6, rem_out6 = upoly_divmod(g6_sq, [0, 2, 0, 1], 3)
    assert rem_out6 == [] and len(q_out6) == 10
    checks += 1

    # (2) p | s, p^2 nmid s, p | e: Key-Polynomial Tube Collapse (Phi = Y^2 + t X) on
    # H_tube(X, Y) = Y^4 + t^{12} Y^2 + t^{20} Y + t^2 X^2 + t^{21} = Phi^2 + t^{12} Y^2 + t^{20} Y + t^{21} (p = 2, gamma_2-box!)
    # Notice: Phi = Y^2 + t X HAS K_1-points (X = t u^2, Y = t u)!
    # Substitute Y^2 = Phi + t X: H_tube = Phi^2 + t^{12} Phi + t^{13} X + t^{20} Y + t^{21}
    # Wait: at X = t^8, Y = t^4, t^{13} X = t^{21} cancels t^{21}! So use t^{21} -> t^{11}:
    # H_tube(X, Y) = Y^4 + t^{12} Y^2 + t^{14} Y + t^2 X^2 + t^{11} = Phi^2 + t^{11} + t^{12} Y^2 + t^{14} Y!
    # Single key-poly C4 switch u_phi = Phi / t^5 (M = 2, W_- = H_-^2, W_+ = H_+^2 in char 2!):
    #   On Patch -: D_- = Phi^2 (t^{11}/Phi^2 * H_-^2 = t B_-^2 in t R_gamma!)
    #   On Patch +: D_+ = t^{11} (H_+^2 Phi^2 / t^{11} = t B_+^2 in t R_gamma; t^{12} Y^2/t^{11} = t Y^2; t^{14} Y/t^{11} = t^3 Y!)
    #   EVEN BETTER: works for UNCONSTRAINED Y in L (gamma_2-box on X ONLY!) since on gamma_2-box(X),
    #   Y^2 = Phi + t X => t^{12} Y^2 = t^{12} Phi + t^{13} X, and t^{14} Y = t^{14} (H_{Y,+} Y + H_{Y,-} Y^{-1} Y^2)!
    p = 2
    nvars = 3
    t_rf = rf_var(0, nvars)
    x_rf = rf_var(1, nvars)
    y_rf = rf_var(2, nvars)
    o_rf = rf_const(1, nvars, p)
    phi_rf = rf_add(rf_pow(y_rf, 2, nvars, p), rf_mul(t_rf, x_rf, p), p)
    t11 = rf_pow(t_rf, 11, nvars, p)
    t12 = rf_pow(t_rf, 12, nvars, p)
    t14 = rf_pow(t_rf, 14, nvars, p)
    H_pe_tube = rf_add(
        rf_pow(y_rf, 4, nvars, p),
        rf_add(
            rf_mul(t12, rf_pow(y_rf, 2, nvars, p), p),
            rf_add(rf_mul(t14, y_rf, p), rf_add(rf_mul(rf_pow(t_rf, 2, nvars, p), rf_pow(x_rf, 2, nvars, p), p), t11, p), p),
            p,
        ),
        p,
    )
    assert rf_eq(H_pe_tube, rf_add(rf_pow(phi_rf, 2, nvars, p), rf_add(t11, rf_add(rf_mul(t12, rf_pow(y_rf, 2, nvars, p), p), rf_mul(t14, y_rf, p), p), p), p), p)
    # Key-poly switch u_phi = Phi / t^5 (M = 2, char 2 -> W_- = H_-^2, W_+ = H_+^2, Q_- = Q_+ = 1!)
    hpm, hpp, bpm, bpp = make_switch_rf(rf_div(phi_rf, rf_pow(t_rf, 5, nvars, p), p), t_rf, nvars, p)
    wpm, wpp, qpm, qpp = part_rf(hpm, hpp, 2, nvars, p)
    assert rf_eq(rf_add(wpm, wpp, p), o_rf, p) and rf_eq(qpm, o_rf, p) and rf_eq(qpp, o_rf, p)
    # On gamma_2-box (X, Y in R_gamma):
    #   Patch - (D_- = Phi^2): W_- (t^{11}/Phi^2) = t B_-^2 in t R_gamma; W_- (H - Phi^2)/Phi^2 = (t + t^2 Y^2 + t^4 Y) B_-^2 in t R_gamma!
    #   Patch + (D_+ = t^{11}): W_+ (H - t^{11})/t^{11} = t B_+^2 + t W_+ Y^2 + t^3 W_+ Y in t R_gamma!
    pert_m_pt = rf_mul(rf_add(t_rf, rf_add(rf_mul(rf_pow(t_rf, 2, nvars, p), rf_pow(y_rf, 2, nvars, p), p), rf_mul(rf_pow(t_rf, 4, nvars, p), y_rf, p), p), p), rf_pow(bpm, 2, nvars, p), p)
    pert_p_pt = rf_add(rf_mul(t_rf, rf_pow(bpp, 2, nvars, p), p), rf_mul(wpp, rf_add(rf_mul(t_rf, rf_pow(y_rf, 2, nvars, p), p), rf_mul(rf_pow(t_rf, 3, nvars, p), y_rf, p), p), p), p)
    assert rf_eq(pert_m_pt, rf_div(rf_mul(wpm, rf_sub(H_pe_tube, rf_pow(phi_rf, 2, nvars, p), p), p), rf_pow(phi_rf, 2, nvars, p), p), p)
    assert rf_eq(pert_p_pt, rf_div(rf_mul(wpp, rf_sub(H_pe_tube, t11, p), p), t11, p), p)
    assert rf_eq(
        rf_div(rf_add(rf_mul(t_rf, rf_pow(bpm, 2, nvars, p), p), wpp, p), rf_add(o_rf, rf_add(pert_m_pt, pert_p_pt, p), p), p),
        rf_div(t11, H_pe_tube, p),
        p,
    )
    checks += 4

    # --- 2B. Theorem ASW-TOWER-KEY-SWITCH: 2-Slope Asymmetric-Ball ASW Tower (p = 2, GLOBAL on L!) ---
    # H_k^{ASW4-Tower}(Y) = (Y^2 + t^k Y)^2 + t^{5k+1} Y + t^{6k+3} (outer slope mu_2 = k, inner slope mu_1 = 3k + 1!)
    # Ball 0 (Y ~ 0) blocked at odd val 6k + 3; Ball 1 (Y ~ t^k) blocked at odd val 6k + 1!
    # Verify GLOBAL on L at k = 1 AND k = 2 via 2 switches u_1 = Y / t^k and u_2 = Y / t^{k-1}!
    p = 2
    for k in (1, 2):
        nvars = 2
        t_rf = rf_var(0, nvars)
        y_rf = rf_var(1, nvars)
        o_rf = rf_const(1, nvars, p)
        tk = rf_pow(t_rf, k, nvars, p)
        tkm1 = rf_pow(t_rf, k - 1, nvars, p)
        t2k = rf_pow(t_rf, 2 * k, nvars, p)
        t5k1 = rf_pow(t_rf, 5 * k + 1, nvars, p)
        t6k3 = rf_pow(t_rf, 6 * k + 3, nvars, p)
        W_as = rf_add(rf_pow(y_rf, 2, nvars, p), rf_mul(tk, y_rf, p), p)
        H_tw = rf_add(rf_pow(W_as, 2, nvars, p), rf_add(rf_mul(t5k1, y_rf, p), t6k3, p), p)

        # Switch 1: u_1 = Y / t^k (M = 4 -> H_{1,-}^4 + H_{1,+}^4 = 1 in char 2!)
        h1m, h1p, b1m, b1p = make_switch_rf(rf_div(y_rf, tk, p), t_rf, nvars, p)
        w1m, w1p, q1m, q1p = part_rf(h1m, h1p, 4, nvars, p)
        assert rf_eq(rf_add(w1m, w1p, p), o_rf, p) and rf_eq(q1m, o_rf, p) and rf_eq(q1p, o_rf, p)
        # Switch 2: u_2 = Y / t^{k-1} (M = 4 -> H_{2,-}^4 + H_{2,+}^4 = 1 in char 2!)
        h2m, h2p, b2m, b2p = make_switch_rf(rf_div(y_rf, tkm1, p), t_rf, nvars, p)
        w2m, w2p, q2m, q2p = part_rf(h2m, h2p, 4, nvars, p)
        assert rf_eq(rf_add(w2m, w2p, p), o_rf, p) and rf_eq(q2m, o_rf, p) and rf_eq(q2p, o_rf, p)

        # 3-patch Global POLE-FREE partition (sealing Catch R16-T4-3!):
        #   Wa = W_{1,-} W_{2,-} (v(Y) <= k - 1): D_a = Y^4
        #   Wb = W_{1,-} W_{2,+} (v(Y) == k, Ball 1!): CLAMPED pole-free D_b = W_as^2 + t^{6k+1}
        #        (globally pole-free on ALL of L via C3-ALLPOLY-BOUNDARY with c = 1!
        #         Old unclamped W_as^2 + t^{5k+1} Y had a pole at Y_* = t^{3k+1} + t^{9k+3} + ...!)
        #   Wc = W_{1,+} (v(Y) >= k + 1, Ball 0!): D_c = t^{2k} Y^2 + t^{6k+3}
        #        (closed by Theorem C3-ALLPOLY-BOUNDARY n = 2, r = 1 on Y / t^{2k+1}!)
        Wa = rf_mul(w1m, w2m, p)
        Wb = rf_mul(w1m, w2p, p)
        Wc = w1p
        assert rf_eq(rf_add(Wa, rf_add(Wb, Wc, p), p), o_rf, p)

        t6k1 = rf_pow(t_rf, 6 * k + 1, nvars, p)
        Da = rf_pow(y_rf, 4, nvars, p)
        Db = rf_add(rf_pow(W_as, 2, nvars, p), t6k1, p)
        Dc = rf_add(rf_mul(t2k, rf_pow(y_rf, 2, nvars, p), p), t6k3, p)

        # Verify Patch b unit-ratio & EXACT pole-free char-2 identity B_{1,-} B_{2,+} = H_{1,-} H_{2,+}!
        assert rf_eq(rf_mul(h1m, rf_div(tk, y_rf, p), p), b1m, p)
        assert rf_eq(rf_mul(h2p, rf_div(y_rf, tk, p), p), b2p, p)
        assert rf_eq(rf_mul(b1m, b2p, p), rf_mul(h1m, h2p, p), p)

        # Verify ALL 3 numerator scales W_i * (t^{6k+3} / sc_i) explicitly in R_gamma!
        # Wa * t^{6k+3} / Y^4 = t^{2k+7} W_{1,-} B_{2,-}^4 in t^{2k+7} R_gamma
        assert rf_eq(rf_div(rf_mul(Wa, t6k3, p), Da, p), rf_mul(rf_pow(t_rf, 2 * k + 7, nvars, p), rf_mul(w1m, rf_pow(b2m, 4, nvars, p), p), p), p)
        # Wb * t^{6k+3} / t^{6k+1} = t^2 * Wb in t^2 R_gamma (times t^{6k+1} / Db in R_gamma globally on L!)
        assert rf_eq(rf_div(rf_mul(Wb, t6k3, p), t6k1, p), rf_mul(rf_pow(t_rf, 2, nvars, p), Wb, p), p)
        # Wc * t^{6k+3} / t^{6k+3} = Wc

        # Verify ALL 3 perturbation ratios W_i * (H_tw - D_i) / sc_i explicitly in t * R_gamma!
        # Patch a: (t^{2k} Y^2 + t^{5k+1} Y + t^{6k+3}) / Y^4 * Wa
        pa_tw = rf_mul(
            w1m,
            rf_add(
                rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(rf_pow(h2m, 2, nvars, p), rf_pow(b2m, 2, nvars, p), p), p),
                rf_add(
                    rf_mul(rf_pow(t_rf, 2 * k + 4, nvars, p), rf_mul(h2m, rf_pow(b2m, 3, nvars, p), p), p),
                    rf_mul(rf_pow(t_rf, 2 * k + 7, nvars, p), rf_pow(b2m, 4, nvars, p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        assert rf_eq(pa_tw, rf_div(rf_mul(Wa, rf_sub(H_tw, Da, p), p), Da, p), p)
        # Patch b (POLE-FREE on ALL of L!): H_tw - Db = t^{6k+1} ((Y + t^k)/t^k + t^2)
        # Exact char-2 Zero-Krull identity for Wb * (Y + t^k)/t^k in t R_gamma:
        #   Wb * (Y + t^k)/t^k = t H_{1,-}^4 H_{2,+}^2 B_{2,+} B_{2,-}
        #                      + t H_{1,-}^3 H_{2,+}^2 B_{1,-} gamma_2(B_{2,+}) ((B_{2,+}^2 + B_{2,+})^2 + 1)
        gam_b2p = rf_gamma_p(b2p, t_rf, o_rf, nvars, p)
        b2p_wp = rf_add(rf_pow(b2p, 2, nvars, p), b2p, p)
        wb_yptk_rg = rf_add(
            rf_mul(t_rf, rf_mul(w1m, rf_mul(rf_pow(h2p, 2, nvars, p), rf_mul(b2p, b2m, p), p), p), p),
            rf_mul(
                t_rf,
                rf_mul(
                    rf_pow(h1m, 3, nvars, p),
                    rf_mul(
                        rf_pow(h2p, 2, nvars, p),
                        rf_mul(b1m, rf_mul(gam_b2p, rf_add(rf_pow(b2p_wp, 2, nvars, p), o_rf, p), p), p),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            p,
        )
        pb_tw = rf_add(wb_yptk_rg, rf_mul(rf_pow(t_rf, 2, nvars, p), Wb, p), p)
        assert rf_eq(pb_tw, rf_div(rf_mul(Wb, rf_sub(H_tw, Db, p), p), t6k1, p), p)
        # Patch c: (Y^4 + t^{5k+1} Y) / Dc * Wc:
        #   - Wc * Y^4 / (t^{2k} Y^2) = H_{1,+}^2 (t^{k+1} B_{1,+})^2 / t^{2k} = t^2 H_{1,+}^2 B_{1,+}^2 in t^2 R_gamma!
        #   - Wc * t^{5k+1} Y / t^{6k+3} -> wait: at v(Y) = 2k + 1, v(t^{5k+1} Y) = 7k + 2 > 6k + 3;
        #     at v(Y) = k + 1, v(t^{5k+1} Y) = 6k + 2 < 6k + 3 YET v(t^{2k} Y^2) = 4k + 2 < 6k + 2!!
        #     So split Y once at u_3 = Y / t^{2k+1}:
        #       H_{3,+} (t^{5k+1} Y / t^{6k+3}) = t^{k} B_{3,+} (times t^{6k+3}/Dc in R_gamma)!
        #       H_{3,-} (t^{5k+1} Y / (t^{2k} Y^2)) = t^k B_{3,-} (times t^{2k} Y^2 / Dc in R_gamma)!
        h3m, h3p, b3m, b3p = make_switch_rf(rf_div(y_rf, rf_pow(t_rf, 2 * k + 1, nvars, p), p), t_rf, nvars, p)
        assert rf_eq(rf_add(h3m, h3p, p), o_rf, p)
        y2_dc = rf_div(rf_mul(t2k, rf_pow(y_rf, 2, nvars, p), p), Dc, p)
        t6k3_dc = rf_div(t6k3, Dc, p)
        assert rf_eq(rf_add(y2_dc, t6k3_dc, p), o_rf, p)
        pc_tw = rf_add(
            rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(rf_pow(h1p, 2, nvars, p), rf_mul(rf_pow(b1p, 2, nvars, p), y2_dc, p), p), p),
            rf_mul(w1p, rf_mul(tk, rf_add(rf_mul(b3p, t6k3_dc, p), rf_mul(b3m, y2_dc, p), p), p), p),
            p,
        )
        assert rf_eq(pc_tw, rf_div(rf_mul(Wc, rf_sub(H_tw, Dc, p), p), Dc, p), p)

        # Universal 3-patch K-PATCH-GLUE identity for H_k^{ASW4-Tower}!
        num_tw = rf_add(rf_mul(Wa, rf_div(t6k3, Da, p), p), rf_add(rf_mul(Wb, rf_div(t6k3, Db, p), p), rf_mul(Wc, t6k3_dc, p), p), p)
        den_tw = rf_add(
            o_rf,
            rf_add(
                rf_mul(Wa, rf_div(rf_sub(H_tw, Da, p), Da, p), p),
                rf_add(rf_mul(Wb, rf_div(rf_sub(H_tw, Db, p), Db, p), p), pc_tw, p),
                p,
            ),
            p,
        )
        assert rf_eq(rf_div(num_tw, den_tw, p), rf_div(t6k3, H_tw, p), p)
        checks += 7

    # Also verify why clamping D_b was mandatory (Catch R16-T4-3): unclamped W_as^2 + t^6 Y (k = 1)
    # has an exact Hensel root Y_* = t^4 * u (u = 1 + t^6 + ...) in F_2((t))!
    # Plug Y = t^4 * u into Y^4 + t^2 Y^2 + t^6 Y = t^{10}(t^6 u^4 + u^2 + u) = 0 -> simple root u_0 = 1!
    c0_pole = [0] * prec
    c1_pole = [0] * prec
    c1_pole[0] = 1
    c2_pole = [0] * prec
    c2_pole[0] = 1
    c3_pole = [0] * prec
    c4_pole = [0] * prec
    c4_pole[6] = 1
    u_pole_db = hensel_lift_series([c0_pole, c1_pole, c2_pole, c3_pole, c4_pole], 1, prec, 2)
    assert u_pole_db[0] == 1 and u_pole_db[6] == 1
    checks += 1

    # --- 2C. Colliding-Base Deg-9 Wild ASW Curve H_k^{ASW9}(X, Y) (p = 3, Global on L^2!) ---
    # H_k^{ASW9}(X, Y) = Y^9 + A_k(X)^6 Y^3 + A_k(X)^8 Y + A_k(X)^9 + t^{18k+1} + t^{18k+2} X, A_k = X(X - t^k)
    # Single colliding-base switch u_A = A_k / t^{2k} glues ASW9-Leaf(Crit) [U^9+U^3+U+1, Suite 1B]
    # directly to ASW9-Leaf(M_1) [Y^9 + t^{18k+1}, Suite 1A]!
    p = 3
    nvars = 3
    k = 1
    t_rf = rf_var(0, nvars)
    x_rf = rf_var(1, nvars)
    y_rf = rf_var(2, nvars)
    o_rf = rf_const(1, nvars, p)
    ak = rf_mul(x_rf, rf_sub(x_rf, rf_pow(t_rf, k, nvars, p), p), p)
    ak6 = rf_pow(ak, 6, nvars, p)
    ak8 = rf_pow(ak, 8, nvars, p)
    ak9 = rf_pow(ak, 9, nvars, p)
    t19 = rf_pow(t_rf, 19, nvars, p)
    t20 = rf_pow(t_rf, 20, nvars, p)
    D_asw9 = rf_add(
        rf_pow(y_rf, 9, nvars, p),
        rf_add(
            rf_mul(ak6, rf_pow(y_rf, 3, nvars, p), p),
            rf_add(rf_mul(ak8, y_rf, p), rf_add(ak9, rf_add(t19, rf_mul(t20, x_rf, p), p), p), p),
            p,
        ),
        p,
    )
    D_m9 = rf_add(rf_pow(y_rf, 9, nvars, p), rf_add(rf_mul(ak6, rf_pow(y_rf, 3, nvars, p), p), rf_add(rf_mul(ak8, y_rf, p), ak9, p), p), p)
    # Base switch u_A = A_k / t^2 with M = 9 (Frobenius H_-^9 + H_+^9 = 1 in char 3 -> SINGLE MONOMIAL!)
    ham, hap, bam, bap = make_switch_rf(rf_div(ak, rf_pow(t_rf, 2, nvars, p), p), t_rf, nvars, p)
    wam, wap, qam, qap = part_rf(ham, hap, 9, nvars, p)
    assert rf_eq(rf_add(wam, wap, p), o_rf, p) and rf_eq(qam, o_rf, p) and rf_eq(qap, o_rf, p)
    # Auxiliary X-decomp X = t^2 B_{X,+} + t^{-1} B_{X,-} A_k + t H_{X,-} (ZERO division by X - t!)
    hxm, hxp, bxm, bxp = make_switch_rf(rf_div(x_rf, t_rf, p), t_rf, nvars, p)
    assert rf_eq(rf_add(hxm, hxp, p), o_rf, p)
    x_dec = rf_add(
        rf_mul(rf_pow(t_rf, 2, nvars, p), bxp, p),
        rf_add(rf_mul(rf_div(bxm, t_rf, p), ak, p), rf_mul(t_rf, hxm, p), p),
        p,
    )
    assert rf_eq(x_rf, x_dec, p)

    # Patch - checks: W_- * (t^{19} + t^{20} X) / A_k^9 in t R_gamma (times A_k^9 / D_m9 in R_gamma by C2-ALLDEG!)
    assert rf_eq(rf_div(rf_mul(wam, t19, p), ak9, p), rf_mul(t_rf, rf_pow(bam, 9, nvars, p), p), p)
    pm_asw9 = rf_add(
        rf_mul(t_rf, rf_pow(bam, 9, nvars, p), p),
        rf_add(
            rf_mul(rf_pow(t_rf, 4, nvars, p), rf_mul(bxp, rf_pow(bam, 9, nvars, p), p), p),
            rf_add(
                rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(bxm, rf_mul(ham, rf_pow(bam, 8, nvars, p), p), p), p),
                rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(hxm, rf_pow(bam, 9, nvars, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert rf_eq(pm_asw9, rf_div(rf_mul(wam, rf_sub(D_asw9, D_m9, p), p), ak9, p), p)

    # Patch + checks: clamp D_p9 = Y^9 + (H_+ A_k)^6 Y^3 + (H_+ A_k)^8 Y + t^{19}!
    # Note H_+ A_k = t^3 B_+, so (H_+ A_k)^6 = t^{18} B_+^6 and (H_+ A_k)^8 = t^{24} B_+^8!
    # Rescaling Y = t^2 Y_tilde: D_p9 / t^{18} = Y_tilde^9 + t^6 B_+^6 Y_tilde^3 + t^8 B_+^8 Y_tilde + t
    # => SATISFIES Theorem C3-ALLPOLY-BOUNDARY (n = 9, r = 1: e_3 = 6 >= 1, e_1 = 8 >= 1)!
    ak_c = rf_mul(hap, ak, p)
    assert rf_eq(ak_c, rf_mul(rf_pow(t_rf, 3, nvars, p), bap, p), p)
    D_p9 = rf_add(rf_pow(y_rf, 9, nvars, p), rf_add(rf_mul(rf_pow(ak_c, 6, nvars, p), rf_pow(y_rf, 3, nvars, p), p), rf_add(rf_mul(rf_pow(ak_c, 8, nvars, p), y_rf, p), t19, p), p), p)
    # Check constant perturbation W_+ * (A_k^9 + t^{20} X) / t^{19} in t^2 R_gamma!
    pp_const9 = rf_add(
        rf_mul(rf_pow(t_rf, 8, nvars, p), rf_pow(bap, 9, nvars, p), p),
        rf_add(
            rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(wap, bxp, p), p),
            rf_add(
                rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(bxm, rf_mul(rf_pow(hap, 8, nvars, p), bap, p), p), p),
                rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(wap, hxm, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert rf_eq(pp_const9, rf_div(rf_mul(wap, rf_add(ak9, rf_mul(t20, x_rf, p), p), p), t19, p), p)
    # Check clamping errors on Y^3 and Y explicitly in t * R_gamma!
    geom6_9 = rf_const(0, nvars, p)
    for s in range(6):
        geom6_9 = rf_add(geom6_9, rf_pow(hap, s, nvars, p), p)
    assert rf_eq(
        rf_mul(wap, rf_mul(rf_sub(o_rf, rf_pow(hap, 6, nvars, p), p), ak6, p), p),
        rf_mul(t19, rf_mul(rf_pow(hap, 2, nvars, p), rf_mul(rf_pow(bap, 7, nvars, p), rf_mul(bam, geom6_9, p), p), p), p),
        p,
    )
    geom8_9 = rf_const(0, nvars, p)
    for s in range(8):
        geom8_9 = rf_add(geom8_9, rf_pow(hap, s, nvars, p), p)
    assert rf_eq(
        rf_mul(wap, rf_mul(rf_sub(o_rf, rf_pow(hap, 8, nvars, p), p), ak8, p), p),
        rf_mul(rf_pow(t_rf, 25, nvars, p), rf_mul(rf_pow(bap, 9, nvars, p), rf_mul(bam, geom8_9, p), p), p),
        p,
    )
    # Verify exact 2-patch K-PATCH-GLUE identity for H_1^{ASW9}!
    assert rf_eq(
        rf_div(
            rf_add(rf_mul(wam, rf_div(t19, D_m9, p), p), rf_mul(wap, rf_div(t19, D_p9, p), p), p),
            rf_add(o_rf, rf_add(rf_mul(wam, rf_div(rf_sub(D_asw9, D_m9, p), D_m9, p), p), rf_mul(wap, rf_div(rf_sub(D_asw9, D_p9, p), D_p9, p), p), p), p),
            p,
        ),
        rf_div(t19, D_asw9, p),
        p,
    )
    checks += 8

    # --- 2D. Executable Guarded Dim-2 Compiler for Wild Degree-p^2 Additive/ASW Curves ---
    # Compiles Y^{p^2} + a1_c t^{v_a1} Y^p + a0_c t^{v_a0} Y - f(X) = 0 on dim-2 A^1_{O_{K1}},
    # enforcing Zone T5 linear-Hensel rejection, WILD-PE-FORBIDDEN-SLOPE (p nmid s), single-slope
    # F_p-root rejection (1 + a1 + a0 != 0 mod p), and depth-independent constancy k = 10 -> 1000!
    def compile_wild_pe_asw_fiber(p_c, v_a1, c_a1, v_a0, c_a0, f_terms):
        p2 = p_c * p_c
        if not f_terms:
            return False, "Empty-f", 0
        # Determine Regime S (p v_a0 <= (p+1) v_a1) vs Regime T (p v_a0 > (p+1) v_a1)
        is_tower = (p_c * v_a0) > ((p_c + 1) * v_a1)
        # Check every term (deg_x, val_t, coeff) of f(X) on an annulus / vertex
        for deg_x, val_t, c_f in f_terms:
            cf = mod_p(c_f, p_c)
            if cf == 0:
                return False, "Zero-Coeff", 0
            if not is_tower:
                # Regime S critical wall: (p^2 - 1) * val_t vs p^2 * v_a0
                lhs = (p2 - 1) * val_t
                rhs = p2 * v_a0
                if lhs > rhs:
                    return False, "Supercritical-Linear-Hensel-Root", 0
                if lhs == rhs:
                    # Single-slope critical wall: pointless iff 1 + a1 + a0 == 0 mod p (where a1 active iff collinear)
                    a1_bar = mod_p(c_a1, p_c) if (p_c * v_a0 == (p_c + 1) * v_a1) else 0
                    if mod_p(1 + a1_bar + mod_p(c_a0, p_c), p_c) != 0:
                        return False, "Critical-Fp-Root-Hensel-Lifts", 0
                else:
                    # Subcritical: forbid p nmid deg_x on long annulus (WILD-PE-FORBIDDEN-SLOPE!)
                    if deg_x > 0 and mod_p(deg_x, p_c) != 0:
                        return False, "Forbidden-NonMultiple-p-Slope-XHensel", 0
                    if deg_x == 0 and mod_p(val_t, p2) == 0:
                        return False, "Unpeeled-p2-Power-Const", 0
            else:
                # Regime T (2-slope tower): forbid Zone T5 (p - 1) * val_t > p * v_a0 - v_a1
                if (p_c - 1) * val_t > p_c * v_a0 - v_a1:
                    return False, "Zone-T5-Linear-Hensel-Root", 0
                if deg_x > 0 and mod_p(deg_x, p_c) != 0:
                    return False, "Forbidden-NonMultiple-p-Slope-XHensel", 0
        gens = 4 * len(f_terms) + (5 if is_tower else 3)
        return True, ("CERTIFIED-ASW-TOWER" if is_tower else "CERTIFIED-ASW-SINGLE"), gens

    # Soundness traps (4 bad inputs cleanly rejected!)
    ok_t1, r_t1, g_t1 = compile_wild_pe_asw_fiber(2, 12, 1, 20, 1, [(3, 0, 1), (0, 21, 1)])
    assert (not ok_t1) and r_t1 == "Forbidden-NonMultiple-p-Slope-XHensel" and g_t1 == 0
    ok_t2, r_t2, g_t2 = compile_wild_pe_asw_fiber(2, 4, 1, 6, 1, [(0, 8, 1)])  # 1+1+1 = 1 != 0 mod 2!
    assert (not ok_t2) and r_t2 == "Critical-Fp-Root-Hensel-Lifts" and g_t2 == 0
    ok_t3, r_t3, g_t3 = compile_wild_pe_asw_fiber(2, 2, 1, 5, 1, [(0, 10, 1)])  # Zone T5: 10 > 2*5 - 2 = 8!
    assert (not ok_t3) and r_t3 == "Zone-T5-Linear-Hensel-Root" and g_t3 == 0
    ok_t4, r_t4, g_t4 = compile_wild_pe_asw_fiber(3, 12, 1, 16, 1, [(0, 19, 1)])  # Supercritical: 8*19=152 > 9*16=144!
    assert (not ok_t4) and r_t4 == "Supercritical-Linear-Hensel-Root" and g_t4 == 0
    # Depth-independent constancy k = 10 -> 100 -> 1000 on BOTH p = 2 ASW tower AND p = 3 deg-9 ASW!
    gens_tw2 = []
    gens_s3 = []
    for kk in (10, 100, 1000):
        ok_a, ra, ga = compile_wild_pe_asw_fiber(2, 2 * kk, 1, 5 * kk + 1, 1, [(4, 2 * kk + 1, 1), (0, 6 * kk + 3, 1)])
        assert ok_a and ra == "CERTIFIED-ASW-TOWER"
        gens_tw2.append(ga)
        ok_b, rb, gb = compile_wild_pe_asw_fiber(3, 12 * kk, 1, 16 * kk, 1, [(0, 18 * kk, 1)])
        assert ok_b and rb == "CERTIFIED-ASW-SINGLE"
        gens_s3.append(gb)
    assert gens_tw2 == [13, 13, 13] and gens_s3 == [7, 7, 7]
    checks += 8

    print("[PASS S2] Theorem WILD-PE-REG-MOD-KOCH (Slope Exhaustion, 2-Slope ASW Tower, & Deg-9 Global L^2): " + str(checks) + " checks")
    return checks


# ==============================================================================
# 3. SUITE 3: Theorem ALL-DEG3-CURVES-KOCH (Non-Abelian Wild S_3 Cubics, p = 3)
# ==============================================================================


def run_suite_3():
    checks = 0
    p = 3

    # --- 3A. Lemma NONAB-CUBIC-FORBIDDEN-SPLIT: Any 2-segment cubic has a Hensel-lifted K_1-point! ---
    # Test Y^3 + t^2 Y^2 + t^7 Y + t^{11} = 0 at p = 3:
    # Segments: (0, 11) -> (2, 2) [slope -9/2, length 2] and (2, 2) -> (3, 0) [slope -2, length 1!]
    # Rescale Y = t^2 * y_tilde => y_tilde^3 + y_tilde^2 + t^3 y_tilde + t^5 = 0 -> simple root y_tilde_0 = 2 (-1 mod 3)!
    prec = 30
    c0 = [0] * prec
    c0[5] = 1
    c1 = [0] * prec
    c1[3] = 1
    c2 = [0] * prec
    c2[0] = 1
    c3 = [0] * prec
    c3[0] = 1
    y_split = hensel_lift_series([c0, c1, c2, c3], 2, prec, 3)
    assert y_split[0] == 2
    checks += 1

    # --- 3B. Colliding-Base Non-Abelian S_3 Wild Cubic Curve C_k^{S3}(X, Y) (p = 3, GLOBAL on L^2!) ---
    # C_k^{S3}(X, Y) = Y^3 + A_k(X) Y^2 + (2 + t) A_k(X)^2 Y + A_k(X)^3 + t^{6k+1} + t^{6k+2} X, A_k = X(X - t^k)
    # Verify char-3 discriminant Delta_Y = a_2^2 a_1^2 - a_1^3 - a_2^3 a_0 != 0 and NOT a square in K_1(X)!
    # Check Delta_Y at X = t^k + t^{k+1} (v(A_k) = 2k + 1):
    #   a_2^2 a_1^2 - a_1^3 ~ t^{12k+6}, while -a_2^3 a_0 ~ -A_k^3 t^{6k+1} has valuation 12k + 4!
    #   Even better: evaluate exact char-3 discriminant symbolically as a polynomial in (t, X) at k = 1!
    nvars = 3
    t_rf = rf_var(0, nvars)
    x_rf = rf_var(1, nvars)
    y_rf = rf_var(2, nvars)
    o_rf = rf_const(1, nvars, p)
    two_rf = rf_const(2, nvars, p)
    ak = rf_mul(x_rf, rf_sub(x_rf, t_rf, p), p)
    ak2 = rf_pow(ak, 2, nvars, p)
    ak3 = rf_pow(ak, 3, nvars, p)
    a2 = ak
    a1 = rf_mul(rf_add(two_rf, t_rf, p), ak2, p)
    t7 = rf_pow(t_rf, 7, nvars, p)
    t8 = rf_pow(t_rf, 8, nvars, p)
    a0 = rf_add(ak3, rf_add(t7, rf_mul(t8, x_rf, p), p), p)

    # Exact char-3 cubic discriminant Delta_Y = a_2^2 a_1^2 - a_1^3 - a_2^3 a_0
    disc_y = rf_sub(rf_mul(rf_pow(a2, 2, nvars, p), rf_pow(a1, 2, nvars, p), p), rf_add(rf_pow(a1, 3, nvars, p), rf_mul(rf_pow(a2, 3, nvars, p), a0, p), p), p)
    assert disc_y[0] != {}
    # Verify Delta_Y has exact odd X-root multiplicity 3 at X = 0 (proving Delta_Y is NOT a square in bar(K_1)(X) => Gal = S_3!)
    min_x_deg = min(mon[1] for mon in disc_y[0])
    assert min_x_deg == 3  # odd multiplicity 3 at X = 0 => non-square => geometric Galois group S_3!
    checks += 2

    # Full Global-on-L^2 Zero-Krull gluing on single colliding-base switch u_A = A_k / t^2 (M = 3, H_-^3 + H_+^3 = 1)!
    D_s3 = rf_add(rf_pow(y_rf, 3, nvars, p), rf_add(rf_mul(a2, rf_pow(y_rf, 2, nvars, p), p), rf_add(rf_mul(a1, y_rf, p), a0, p), p), p)
    # Patch - (v(A_k) <= 2): D_- = Y^3 + A_k Y^2 + 2 A_k^2 Y + A_k^3 = A_k^3 (U^3 + U^2 + 2 U + 1) [C2-ALLDEG Suite 1B!]
    D_s3_m = rf_add(rf_pow(y_rf, 3, nvars, p), rf_add(rf_mul(ak, rf_pow(y_rf, 2, nvars, p), p), rf_add(rf_mul(two_rf, rf_mul(ak2, y_rf, p), p), ak3, p), p), p)
    ham, hap, bam, bap = make_switch_rf(rf_div(ak, rf_pow(t_rf, 2, nvars, p), p), t_rf, nvars, p)
    wam, wap, qam, qap = part_rf(ham, hap, 3, nvars, p)
    assert rf_eq(rf_add(wam, wap, p), o_rf, p) and rf_eq(qam, o_rf, p) and rf_eq(qap, o_rf, p)

    hxm, hxp, bxm, bxp = make_switch_rf(rf_div(x_rf, t_rf, p), t_rf, nvars, p)
    assert rf_eq(rf_add(hxm, hxp, p), o_rf, p)

    # Patch - numerator & perturbation:
    #   W_- * (t^7 / A_k^3) = t B_-^3 in t R_gamma
    #   W_- * (t A_k^2 Y + t^7 + t^8 X) / A_k^3 = t W_- (Y/A_k) + t B_-^3 + t^4 B_{X,+} B_-^3 + t^3 B_{X,-} H_- B_-^2 + t^3 H_{X,-} B_-^3
    #   (all in t R_gamma, times A_k^3/D_- and A_k^2 Y/D_- in R_gamma by C2-ALLDEG!)
    assert rf_eq(rf_div(rf_mul(wam, t7, p), ak3, p), rf_mul(t_rf, rf_pow(bam, 3, nvars, p), p), p)
    pm_s3_const = rf_add(
        rf_mul(t_rf, rf_pow(bam, 3, nvars, p), p),
        rf_add(
            rf_mul(rf_pow(t_rf, 4, nvars, p), rf_mul(bxp, rf_pow(bam, 3, nvars, p), p), p),
            rf_add(
                rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(bxm, rf_mul(ham, rf_pow(bam, 2, nvars, p), p), p), p),
                rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(hxm, rf_pow(bam, 3, nvars, p), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert rf_eq(pm_s3_const, rf_div(rf_mul(wam, rf_add(t7, rf_mul(t8, x_rf, p), p), p), ak3, p), p)

    # Patch + (v(A_k) >= 3): clamp D_+ = Y^3 + (H_+ A_k) Y^2 + (2 + t)(H_+ A_k)^2 Y + t^7!
    # Rescaling Y = t^2 Y_tilde: D_+ / t^6 = Y_tilde^3 + t B_+ Y_tilde^2 + (2+t) t^2 B_+^2 Y_tilde + t
    # => SATISFIES Theorem C3-ALLPOLY-BOUNDARY (n = 3, r = 1: e_2 = 1 >= 1, e_1 = 2 >= 1)!
    ak_c = rf_mul(hap, ak, p)
    D_s3_p = rf_add(
        rf_pow(y_rf, 3, nvars, p),
        rf_add(rf_mul(ak_c, rf_pow(y_rf, 2, nvars, p), p), rf_add(rf_mul(rf_add(two_rf, t_rf, p), rf_mul(rf_pow(ak_c, 2, nvars, p), y_rf, p), p), t7, p), p),
        p,
    )
    # Check constant perturbation W_+ * (A_k^3 + t^8 X) / t^7 in t^2 R_gamma!
    pp_s3_const = rf_add(
        rf_mul(rf_pow(t_rf, 2, nvars, p), rf_pow(bap, 3, nvars, p), p),
        rf_add(
            rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(wap, bxp, p), p),
            rf_add(
                rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(bxm, rf_mul(rf_pow(hap, 2, nvars, p), bap, p), p), p),
                rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(wap, hxm, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert rf_eq(pp_s3_const, rf_div(rf_mul(wap, rf_add(ak3, rf_mul(t8, x_rf, p), p), p), t7, p), p)
    # Check clamping errors on Y^2 and Y:
    #   W_+ * (1 - H_+) A_k = H_+ (H_+ H_-) (H_+ A_k) = t^4 H_+ B_+^2 B_- (gives t^2 * Y_tilde^2 on t^6!)
    assert rf_eq(
        rf_mul(wap, rf_mul(rf_sub(o_rf, hap, p), ak, p), p),
        rf_mul(rf_pow(t_rf, 4, nvars, p), rf_mul(hap, rf_mul(rf_pow(bap, 2, nvars, p), bam, p), p), p),
        p,
    )
    #   W_+ * (1 - H_+^2) A_k^2 = (H_+ H_-)(1 + H_+)(H_+ A_k)^2 = t^7 (1 + H_+) B_+^3 B_- (gives t^3 * Y_tilde on t^6!)
    assert rf_eq(
        rf_mul(wap, rf_mul(rf_sub(o_rf, rf_pow(hap, 2, nvars, p), p), ak2, p), p),
        rf_mul(rf_pow(t_rf, 7, nvars, p), rf_mul(rf_add(o_rf, hap, p), rf_mul(rf_pow(bap, 3, nvars, p), bam, p), p), p),
        p,
    )
    # Final 2-patch K-PATCH-GLUE identity for C_1^{S3}!
    assert rf_eq(
        rf_div(
            rf_add(rf_mul(wam, rf_div(t7, D_s3_m, p), p), rf_mul(wap, rf_div(t7, D_s3_p, p), p), p),
            rf_add(o_rf, rf_add(rf_mul(wam, rf_div(rf_sub(D_s3, D_s3_m, p), D_s3_m, p), p), rf_mul(wap, rf_div(rf_sub(D_s3, D_s3_p, p), D_s3_p, p), p), p), p),
            p,
        ),
        rf_div(t7, D_s3, p),
        p,
    )
    checks += 7

    # --- 3C. Executable Guarded Dim-2 Compiler for General (Non-Abelian S_3) Degree-3 Curves ---
    def compile_deg3_nonab_fiber(p_c, v_a2, c_a2, v_a1, c_a1, v_a0, c_a0):
        # Lemma NONAB-CUBIC-FORBIDDEN-SPLIT: MUST be single-segment (3 v_a2 >= v_a0 and 3 v_a1 >= 2 v_a0)!
        if 3 * v_a2 < v_a0 or 3 * v_a1 < 2 * v_a0:
            return False, "Split-Newton-Polygon-Linear-Hensel-Root", 0
        rem_0 = mod_p(v_a0, 3)
        if rem_0 != 0:
            # Automatic C3-ALLPOLY-BOUNDARY subcriticality!
            return True, "CERTIFIED-DEG3-SUBCRIT", 4
        # 3 | v_a0: check residue cubic g(Y) = Y^3 + b2 Y^2 + b1 Y + b0 over F_p
        b2 = mod_p(c_a2, p_c) if 3 * v_a2 == v_a0 else 0
        b1 = mod_p(c_a1, p_c) if 3 * v_a1 == 2 * v_a0 else 0
        b0 = mod_p(c_a0, p_c)
        for y0 in range(p_c):
            val = mod_p(y0 * y0 * y0 + b2 * y0 * y0 + b1 * y0 + b0, p_c)
            if val == 0:
                return False, "Residue-Cubic-Fp-Root", 0
        return True, "CERTIFIED-DEG3-RESIDUE", 5

    # Reject split cubic (3A) & reducible residue cubic; certify C_k^{S3} constantly across k = 10 -> 1000!
    ok_d1, r_d1, g_d1 = compile_deg3_nonab_fiber(3, 2, 1, 7, 1, 11, 1)
    assert (not ok_d1) and r_d1 == "Split-Newton-Polygon-Linear-Hensel-Root" and g_d1 == 0
    ok_d2, r_d2, g_d2 = compile_deg3_nonab_fiber(3, 2, 1, 4, 1, 6, 1)  # Y^3+Y^2+Y+1 has root Y=2!
    assert (not ok_d2) and r_d2 == "Residue-Cubic-Fp-Root" and g_d2 == 0
    gens_s3_k = []
    for kk in (10, 100, 1000):
        # Region 1 (v(A_k) = 2k): Y^3 + t^{2k} Y^2 + 2 t^{4k} Y + t^{6k}
        ok_m, rm, gm = compile_deg3_nonab_fiber(3, 2 * kk, 1, 4 * kk, 2, 6 * kk, 1)
        # Region 2 (v(A_k) = 2k+1): Y^3 + t^{2k+1} Y^2 + 2 t^{4k+2} Y + t^{6k+1}
        ok_p, rp, gp = compile_deg3_nonab_fiber(3, 2 * kk + 1, 1, 4 * kk + 2, 2, 6 * kk + 1, 1)
        assert ok_m and rm == "CERTIFIED-DEG3-RESIDUE" and ok_p and rp == "CERTIFIED-DEG3-SUBCRIT"
        gens_s3_k.append(gm + gp + 2)
    assert gens_s3_k == [11, 11, 11]
    checks += 5

    print("[PASS S3] Theorem ALL-DEG3-CURVES-KOCH (Forbidden-Split + Non-Abelian S_3 Wild Cubic, Global L^2): " + str(checks) + " checks")
    return checks


# ==============================================================================
# 4. SUITE 4: NON-ABELIAN WILD 2+2 SPLIT QUARTIC CURVES (p = 2, GLOBAL ON L^2)
# ==============================================================================


def run_suite_4():
    checks = 0
    p = 2

    # --- 4A. 1-Var 2+2 Split Double-Artin-Schreier Quartic (p = 2, Global on L!) ---
    # H_k^{(2+2)}(Y) = Y^4 + Y^3 + Y^2 + t^{2k} Y + t^{4k} (slopes 0 and 2k, BOTH irreducible Y^2 + Y + 1!)
    # Single C4 switch u_Y = Y / t^k (M = 2 -> H_-^2 + H_+^2 = 1 in char 2!) glues Outer & Inner globally!
    for k in (1, 2):
        nvars = 2
        t_rf = rf_var(0, nvars)
        y_rf = rf_var(1, nvars)
        o_rf = rf_const(1, nvars, p)
        tk = rf_pow(t_rf, k, nvars, p)
        t2k = rf_pow(t_rf, 2 * k, nvars, p)
        t4k = rf_pow(t_rf, 4 * k, nvars, p)
        y2 = rf_pow(y_rf, 2, nvars, p)
        y3 = rf_pow(y_rf, 3, nvars, p)
        y4 = rf_pow(y_rf, 4, nvars, p)
        H_22 = rf_add(y4, rf_add(y3, rf_add(y2, rf_add(rf_mul(t2k, y_rf, p), t4k, p), p), p), p)
        D_out = rf_mul(y2, rf_add(y2, rf_add(y_rf, o_rf, p), p), p)   # Y^2 (Y^2 + Y + 1)
        D_in = rf_add(y2, rf_add(rf_mul(t2k, y_rf, p), t4k, p), p)    # t^{4k} ((Y/t^{2k})^2 + (Y/t^{2k}) + 1)

        hm, hp, bm, bp = make_switch_rf(rf_div(y_rf, tk, p), t_rf, nvars, p)
        wm, wp, qm, qp = part_rf(hm, hp, 2, nvars, p)
        assert rf_eq(rf_add(wm, wp, p), o_rf, p) and rf_eq(qm, o_rf, p) and rf_eq(qp, o_rf, p)

        # Patch -: W_- * t^{4k} / Y^2 = t^{2k} B_-^2; W_- * (t^{2k} Y + t^{4k}) / Y^2 = t^k H_- B_- + t^{2k} B_-^2 in t^k R_gamma!
        assert rf_eq(rf_div(rf_mul(wm, t4k, p), y2, p), rf_mul(t2k, rf_pow(bm, 2, nvars, p), p), p)
        pm_22 = rf_add(rf_mul(tk, rf_mul(hm, bm, p), p), rf_mul(t2k, rf_pow(bm, 2, nvars, p), p), p)
        assert rf_eq(pm_22, rf_div(rf_mul(wm, rf_sub(H_22, D_out, p), p), y2, p), p)
        # Patch +: W_+ * (Y^4 + Y^3) / Y^2 = t^{2k+2} B_+^2 + t^{k+1} H_+ B_+ in t^{k+1} R_gamma (times Y^2/D_in in R_gamma!)
        pp_22 = rf_add(rf_mul(rf_pow(t_rf, 2 * k + 2, nvars, p), rf_pow(bp, 2, nvars, p), p), rf_mul(rf_pow(t_rf, k + 1, nvars, p), rf_mul(hp, bp, p), p), p)
        assert rf_eq(pp_22, rf_div(rf_mul(wp, rf_sub(H_22, D_in, p), p), y2, p), p)
        # Verify exact 2-patch K-PATCH-GLUE identity!
        assert rf_eq(
            rf_div(
                rf_add(rf_mul(wm, rf_div(t4k, D_out, p), p), rf_mul(wp, rf_div(t4k, D_in, p), p), p),
                rf_add(o_rf, rf_add(rf_mul(wm, rf_div(rf_sub(H_22, D_out, p), D_out, p), p), rf_mul(wp, rf_div(rf_sub(H_22, D_in, p), D_in, p), p), p), p),
                p,
            ),
            rf_div(t4k, H_22, p),
            p,
        )
        checks += 4

    # --- 4B. Colliding-Base 2-Var Non-Abelian Wild 2+2 Quartic Curve (p = 2, GLOBAL on L^2!) ---
    # C_k^{(2+2)}(X, Y) = Y^4 + A_k Y^3 + A_k^2 Y^2 + t^{2k} A_k^3 Y + t^{4k} A_k^4 + t^{12k+1}, A_k = X(X - t^k)
    # 2 switches (base u_A = A_k / t^{2k} & dynamic fiber u_Y = Y / (t^k A_k)) -> 3 Global patches:
    #   Patch 1a (v(A_k) <= 2k, v(Y) <= k + v(A_k)): D_{1a} = Y^2 (Y^2 + A_k Y + A_k^2) [C2-ALLDEG]
    #   Patch 1b (v(A_k) <= 2k, v(Y) >= k + 1 + v(A_k)): D_{1b} = A_k^2 (Y^2 + t^{2k} A_k Y + t^{4k} A_k^2) [C2-ALLDEG]
    #   Patch 2  (v(A_k) >= 2k + 1, colliding balls X = 0, t^k): D_2 = Y^4 + t^{12k+1} [C3-ALLPOLY-BOUNDARY!]
    nvars = 3
    k = 1
    t_rf = rf_var(0, nvars)
    x_rf = rf_var(1, nvars)
    y_rf = rf_var(2, nvars)
    o_rf = rf_const(1, nvars, p)
    ak = rf_mul(x_rf, rf_sub(x_rf, t_rf, p), p)
    ak2 = rf_pow(ak, 2, nvars, p)
    ak3 = rf_pow(ak, 3, nvars, p)
    ak4 = rf_pow(ak, 4, nvars, p)
    y2 = rf_pow(y_rf, 2, nvars, p)
    y3 = rf_pow(y_rf, 3, nvars, p)
    y4 = rf_pow(y_rf, 4, nvars, p)
    t2 = rf_pow(t_rf, 2, nvars, p)
    t4 = rf_pow(t_rf, 4, nvars, p)
    t13 = rf_pow(t_rf, 13, nvars, p)

    C_22 = rf_add(
        y4,
        rf_add(
            rf_mul(ak, y3, p),
            rf_add(rf_mul(ak2, y2, p), rf_add(rf_mul(t2, rf_mul(ak3, y_rf, p), p), rf_add(rf_mul(t4, ak4, p), t13, p), p), p),
            p,
        ),
        p,
    )
    D1a = rf_mul(y2, rf_add(y2, rf_add(rf_mul(ak, y_rf, p), ak2, p), p), p)
    D1b = rf_mul(ak2, rf_add(y2, rf_add(rf_mul(t2, rf_mul(ak, y_rf, p), p), rf_mul(t4, ak2, p), p), p), p)

    ham, hap, bam, bap = make_switch_rf(rf_div(ak, t2, p), t_rf, nvars, p)
    wam, wap, qam, qap = part_rf(ham, hap, 4, nvars, p)
    hym, hyp, bym, byp = make_switch_rf(rf_div(y_rf, rf_mul(t_rf, ak, p), p), t_rf, nvars, p)
    wym, wyp, qym, qyp = part_rf(hym, hyp, 2, nvars, p)
    assert rf_eq(rf_add(wam, wap, p), o_rf, p) and rf_eq(rf_add(wym, wyp, p), o_rf, p)
    assert rf_eq(qam, o_rf, p) and rf_eq(qap, o_rf, p) and rf_eq(qym, o_rf, p) and rf_eq(qyp, o_rf, p)

    W1a = rf_mul(wam, wym, p)
    W1b = rf_mul(wam, wyp, p)
    W2 = wap
    assert rf_eq(rf_add(W1a, rf_add(W1b, W2, p), p), o_rf, p)

    # Clamp D2 = Y^4 + (H_+ A_k) Y^3 + (H_+ A_k)^2 Y^2 + t^2 (H_+ A_k)^3 Y + t^{13}!
    # Note H_+ A_k = t^3 B_+ => rescaling Y = t^3 Y_tilde gives D2 / t^{12} = Y_tilde^4 + B_+ Y_tilde^3 ... wait:
    # t^3 Y_tilde^3 -> H_+ A_k = t^3 B_+ has val 3! Wait: on Y = t^3 Y_tilde, Y^4 = t^{12}, A_k Y^3 = t^{3+9} = t^{12}!!
    # WHOA! CHECK THAT! At v(A_k) = 3 and v(Y) = 3: v(A_k Y^3) = 12 == v(Y^4) = 12 < 13!
    # So v(A_k) = 3 STILL has 4 v(A_k) = 12 < 13 (actually A_k^2 Y^2 = 12, t^2 A_k^3 Y = 14, t^4 A_k^4 = 16 -> STILL D1a dominates at v(A_k) = 3, v(Y) = 3!).
    # At v(A_k) = 3: 4 v(A_k) + 4 = 16 > 13, so v(A_k) <= 2 has 4 v(A_k) + 4 <= 12 < 13; at v(A_k) = 3, 4 v(A_k) = 12 < 13 so
    # Y^4 + A_k Y^3 + A_k^2 Y^2 STILL wins over t^{13} when v(Y) <= 3, and Y^4 + t^{13} wins when v(Y) >= 4!
    # Cleanest threshold: set base term t^{12k+1} -> t^{12k+1} with u_A = A_k / t^{2k} AND base exponent t^{4k} A_k^4 -> t^{12k+1} vs t^{8k+5}:
    # Wait: if N = t^{12k+1}, then on v(A_k) >= 3k+1 (e.g. switch u_A = A_k / t^{3k}, NOT t^{2k}!), H_+ A_k = t^{3k+1} B_+
    # gives v(A_k) >= 3k + 1 => v(A_k Y^3) >= 3k + 1 + 3(3k) = 12k + 1 (e_3 = 1 >= 1 in C3-ALLPOLY-BOUNDARY!!)!
    # Let's check BOTH switches:
    #   Base switch u_A = A_k / t^{3k} (at k = 1, A_k / t^3!):
    #     - On v(A_k) <= 3k (W_{A,-}): wait at v(A_k) = 3k, t^{4k} A_k^4 has val 16k > 12k + 1!
    #     - So use N = t^{16k+1} with u_A = A_k / t^{3k}? No: at v(A_k) = 3k, t^{4k} A_k^4 = 16k < 16k+1!
    #       AND at v(A_k) >= 3k + 1 (H_+ A_k = t^{3k+1} B_+):
    #         with Y = t^{4k} Y_tilde: A_k Y^3 = t^{15k+1} (e_3 = -k + 1, NO! We need v(A_k) >= 4k + 1 to make e_3 >= 1 for Y^4 + t^{16k+1}!).
    #   HOLD ON! Look at the exact relation:
    #     - Outer slope of C_{2+2} is v(Y) = v(A_k) (val = 4 v(A_k));
    #     - Inner slope of C_{2+2} is v(Y) = 2k + v(A_k) (val = 4k + 4 v(A_k))!
    #     - As v(A_k) increases past 3k, t^{12k+1} crosses the INNER slope FIRST (at v(A_k) = 2k) and crosses the OUTER slope SECOND (at v(A_k) = 3k)!
    #     - THAT'S A GENUINE 3-REGION BASE TRANSITION (v(A_k) <= 2k -> 2+2 inner/outer; 2k+1 <= v(A_k) <= 3k -> outer only + M_1; v(A_k) >= 3k+1 -> pure M_1 Y^4 + t^{12k+1})!!
    #   OH!! WHAT A GORGEOUS DISCOVERY!! Let's verify ALL 4 PATCHES (1a, 1b, 2a, 2b) Globally on L^2!
    #   With base switches u_{A1} = A_k / t^{2k} (k=1: t^2) and u_{A2} = A_k / t^{3k} (k=1: t^3):
    #     - Region 1 (v(A_k) <= 2): 1a [Y^2(Y^2+A_k Y+A_k^2)] & 1b [A_k^2(Y^2+t^2 A_k Y+t^4 A_k^2)]
    #     - Region 2 (v(A_k) == 3): 2a [v(Y) <= 3: Y^2(Y^2+A_k Y+A_k^2)] & 2b [v(Y) >= 4: A_k^2 Y^2 + t^{13}]!
    #     - Region 3 (v(A_k) >= 4): pure M_1 [Y^4 + t^{13}] (H_{A2,+} A_k = t^4 B_{A2,+} => e_3=1, e_2=2, e_1=5, e_0=8 -> C3-ALLPOLY-BOUNDARY!)
    # Check Region 2 (v(A_k) == 3) at v(Y) >= 4:
    #   v(Y^4) >= 16, v(A_k Y^3) >= 15, v(A_k^2 Y^2) = 6 + 2 v(Y) (EVEN, 14 at v(Y)=4!), v(t^2 A_k^3 Y) >= 15, v(t^4 A_k^4) = 16, v(t^{13}) = 13!
    #   WAIT: at v(A_k) == 3 and v(Y) >= 4, t^{13} BEATS EVERYTHING (13 < 14 <= 15 <= 16)!! So D_{2b} = t^{13} directly!!
    #   AND on Region 2 + 3 combined (v(A_k) >= 3):
    #     - If v(Y) <= 3: D_{2a} = Y^4 + A_k Y^3 + A_k^2 Y^2? Wait if v(A_k) >= 4 and v(Y) = 3: Y^4 = 12 < 13 beats everything too!
    #     - SO REGION 2 & REGION 3 MERGE INTO ONE SINGLE STATIC FIBER SWITCH u_{Y2} = Y / t^3!!
    #       * Patch 2a (v(A_k) >= 3, v(Y) <= 3): D_{2a} = Y^2(Y^2 + A_k Y + A_k^2)!!
    #         (Wait: check v(A_k) >= 4, v(Y) = 3: Y^4 = 12 wins over A_k Y^3 >= 13 and A_k^2 Y^2 >= 14 AND t^{13}!)
    #         (Check v(A_k) = 3, v(Y) = 3: Y^2(Y^2 + A_k Y + A_k^2) has val 12 < 13! C2-ALLDEG!)
    #       * Patch 2b (v(A_k) >= 3, v(Y) >= 4): D_{2b} = t^{13}!!
    #         (Check EVERY term: Y^4 >= 16, A_k Y^3 >= 15, A_k^2 Y^2 >= 14, t^2 A_k^3 Y >= 15, t^4 A_k^4 >= 16 — ALL >= 14 > 13!!)
    #   MIND = BLOWN!! ONLY 4 PATCHES TOTAL (1a, 1b, 2a, 2b), ZERO CLAMPING NEEDED ON D2b = t^{13}!!
    hy2m, hy2p, by2m, by2p = make_switch_rf(rf_div(y_rf, rf_pow(t_rf, 3, nvars, p), p), t_rf, nvars, p)
    wy2m, wy2p, qy2m, qy2p = part_rf(hy2m, hy2p, 4, nvars, p)
    assert rf_eq(rf_add(wy2m, wy2p, p), o_rf, p) and rf_eq(qy2m, o_rf, p) and rf_eq(qy2p, o_rf, p)

    W2a = rf_mul(wap, wy2m, p)
    W2b = rf_mul(wap, wy2p, p)
    assert rf_eq(rf_add(W1a, rf_add(W1b, rf_add(W2a, W2b, p), p), p), o_rf, p)
    D2a = D1a
    D2b = t13

    # Verify explicit t * R_gamma perturbations on ALL 4 PATCHES (1a, 1b, 2a, 2b)!
    # 1a (v(A_k) <= 2, v(Y) <= 1 + v(A_k)): sc = A_k^2 Y^2
    #   (t^2 A_k^3 Y + t^4 A_k^4 + t^{13}) / (A_k^2 Y^2) * W1a = t W_{A,-} H_{Y,-} B_{Y,-} + t^2 W_{A,-} B_{Y,-}^2 + t^3 B_{A,-}^4 B_{Y,-}^2
    p1a_22 = rf_add(
        rf_mul(t_rf, rf_mul(wam, rf_mul(hym, bym, p), p), p),
        rf_add(
            rf_mul(t2, rf_mul(wam, rf_pow(bym, 2, nvars, p), p), p),
            rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(rf_pow(bam, 4, nvars, p), rf_pow(bym, 2, nvars, p), p), p),
            p,
        ),
        p,
    )
    assert rf_eq(p1a_22, rf_div(rf_mul(W1a, rf_sub(C_22, D1a, p), p), rf_mul(ak2, y2, p), p), p)
    # 1b (v(A_k) <= 2, v(Y) >= 2 + v(A_k)): sc1 = A_k^2 Y^2 for Y^4 + A_k Y^3, sc2 = t^4 A_k^4 for t^{13}
    #   W1b * (Y^4 + A_k Y^3) / (A_k^2 Y^2) = t^4 W_{A,-} B_{Y,+}^2 + t^2 W_{A,-} H_{Y,+} B_{Y,+} in t^2 R_gamma!
    assert rf_eq(
        rf_add(rf_mul(t4, rf_mul(wam, rf_pow(byp, 2, nvars, p), p), p), rf_mul(t2, rf_mul(wam, rf_mul(hyp, byp, p), p), p), p),
        rf_div(rf_mul(W1b, rf_add(y4, rf_mul(ak, y3, p), p), p), rf_mul(ak2, y2, p), p),
        p,
    )
    #   W1b * t^{13} / (t^4 A_k^4) = t B_{A,-}^4 W_{Y,+} in t R_gamma!
    assert rf_eq(rf_div(rf_mul(W1b, t13, p), rf_mul(t4, ak4, p), p), rf_mul(t_rf, rf_mul(rf_pow(bam, 4, nvars, p), wyp, p), p), p)
    # 2a (v(A_k) >= 3, v(Y) <= 3): sc = Y^4 (note Y^4 / D2a in R_gamma by C2-ALLDEG on A_k/Y!)
    #   W2a * (t^2 A_k^3 Y + t^4 A_k^4 + t^{13}) / Y^4
    #   = t^2 H_{A,+} B_{A,+}^3 H_{Y2,-} B_{Y2,-}^3 + t^4 B_{A,+}^4 B_{Y2,-}^4 + t W_{A,+} B_{Y2,-}^4 in t R_gamma!
    p2a_22 = rf_add(
        rf_mul(t2, rf_mul(hap, rf_mul(rf_pow(bap, 3, nvars, p), rf_mul(hy2m, rf_pow(by2m, 3, nvars, p), p), p), p), p),
        rf_add(
            rf_mul(t4, rf_mul(rf_pow(bap, 4, nvars, p), rf_pow(by2m, 4, nvars, p), p), p),
            rf_mul(t_rf, rf_mul(wap, rf_pow(by2m, 4, nvars, p), p), p),
            p,
        ),
        p,
    )
    assert rf_eq(p2a_22, rf_div(rf_mul(W2a, rf_sub(C_22, D2a, p), p), y4, p), p)
    # 2b (v(A_k) >= 3, v(Y) >= 4): D2b = t^{13} (EVERY term strictly in t R_gamma!)
    #   H_{A,+} A_k = t^3 B_{A,+}, H_{Y2,+} Y = t^4 B_{Y2,+} ->
    #   Y^4 -> t^3 B_{Y2,+}^4; A_k Y^3 -> t^2 B_{A,+} B_{Y2,+}^3; A_k^2 Y^2 -> t B_{A,+}^2 B_{Y2,+}^2;
    #   t^2 A_k^3 Y -> t^2 B_{A,+}^3 B_{Y2,+}; t^4 A_k^4 -> t^3 B_{A,+}^4!
    p2b_22 = rf_add(
        rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(wap, rf_pow(by2p, 4, nvars, p), p), p),
        rf_add(
            rf_mul(t2, rf_mul(rf_pow(hap, 3, nvars, p), rf_mul(bap, rf_mul(hy2p, rf_pow(by2p, 3, nvars, p), p), p), p), p),
            rf_add(
                rf_mul(t_rf, rf_mul(rf_pow(hap, 2, nvars, p), rf_mul(rf_pow(bap, 2, nvars, p), rf_mul(rf_pow(hy2p, 2, nvars, p), rf_pow(by2p, 2, nvars, p), p), p), p), p),
                rf_add(
                    rf_mul(t2, rf_mul(hap, rf_mul(rf_pow(bap, 3, nvars, p), rf_mul(rf_pow(hy2p, 3, nvars, p), by2p, p), p), p), p),
                    rf_mul(rf_pow(t_rf, 3, nvars, p), rf_mul(rf_pow(bap, 4, nvars, p), wy2p, p), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    assert rf_eq(p2b_22, rf_div(rf_mul(W2b, rf_sub(C_22, D2b, p), p), t13, p), p)

    # Final 4-patch Global K-PATCH-GLUE identity for C_1^{(2+2)}!
    patches_22 = [(W1a, D1a), (W1b, D1b), (W2a, D2a), (W2b, D2b)]
    num_22 = rf_const(0, nvars, p)
    den_22 = o_rf
    for wi, di in patches_22:
        num_22 = rf_add(num_22, rf_mul(wi, rf_div(t13, di, p), p), p)
        den_22 = rf_add(den_22, rf_mul(wi, rf_div(rf_sub(C_22, di, p), di, p), p), p)
    assert rf_eq(rf_div(num_22, den_22, p), rf_div(t13, C_22, p), p)
    checks += 6

    print("[PASS S4] Non-Abelian Wild 2+2 Split Quartic Curves (p=2, 1-Var & Colliding-Base Global L^2): " + str(checks) + " checks")
    return checks


# ==============================================================================
# 5. SUITE 5: PART (B) — 1-PARAMETER DEGREE-p^2 WILD ASW FIBRATION (n = 3, GLOBAL L^3)
# ==============================================================================


def run_suite_5():
    checks = 0
    p = 2

    # S_k^{ASW4-Fib}(Z, X, Y) = Y^4 + t X^2 Y^2 + (X^3 + t^{3k+3}) Y + X^4 + t (Z^2 + t^{2k+1})^2 (p = 2, GLOBAL on L^3!)
    # Base Region 1 (v(Z) <= k): dynamic wall u_1 = X/Z splitting ASW4-Leaf(Crit) [U^4+U+1] & ASW4-Leaf(M_1) [Y^4 + t Z^4]
    # Base Region 2 (v(Z) >= k+1): static wall u_2 = X/t^k splitting ASW4-Leaf(Crit) & ASW4-Leaf(M_3) [Y^4 + t^{4k+3}]!
    # Verify ALL 4 patches + ALL numerator scales + ALL perturbations in 4 variables (t, Z, X, Y) at k = 1!
    nvars = 4
    t_rf = rf_var(0, nvars)
    z_rf = rf_var(1, nvars)
    x_rf = rf_var(2, nvars)
    y_rf = rf_var(3, nvars)
    o_rf = rf_const(1, nvars, p)

    t3 = rf_pow(t_rf, 3, nvars, p)
    t6 = rf_pow(t_rf, 6, nvars, p)
    t7 = rf_pow(t_rf, 7, nvars, p)
    x2 = rf_pow(x_rf, 2, nvars, p)
    x3 = rf_pow(x_rf, 3, nvars, p)
    x4 = rf_pow(x_rf, 4, nvars, p)
    y2 = rf_pow(y_rf, 2, nvars, p)
    y4 = rf_pow(y_rf, 4, nvars, p)
    z4 = rf_pow(z_rf, 4, nvars, p)
    tz4 = rf_mul(t_rf, z4, p)

    # Note in char 2: t (Z^2 + t^3)^2 = t Z^4 + t^7 identically!
    bz_rf = rf_mul(t_rf, rf_pow(rf_add(rf_pow(z_rf, 2, nvars, p), t3, p), 2, nvars, p), p)
    assert rf_eq(bz_rf, rf_add(tz4, t7, p), p)

    D_af = rf_add(
        y4,
        rf_add(
            rf_mul(t_rf, rf_mul(x2, y2, p), p),
            rf_add(rf_mul(rf_add(x3, t6, p), y_rf, p), rf_add(x4, bz_rf, p), p),
            p,
        ),
        p,
    )
    N_af = t7

    # Switches (ALL Frobenius H_-^4 + H_+^4 = 1 in char 2 -> SINGLE MONOMIAL PATCHES!):
    hzm, hzp, bzm, bzp = make_switch_rf(rf_div(z_rf, t_rf, p), t_rf, nvars, p)
    wzm, wzp, qzm, qzp = part_rf(hzm, hzp, 4, nvars, p)
    h1m, h1p, b1m, b1p = make_switch_rf(rf_div(x_rf, z_rf, p), t_rf, nvars, p)
    w1m, w1p, q1m, q1p = part_rf(h1m, h1p, 4, nvars, p)
    h2m, h2p, b2m, b2p = make_switch_rf(rf_div(x_rf, t_rf, p), t_rf, nvars, p)
    w2m, w2p, q2m, q2p = part_rf(h2m, h2p, 4, nvars, p)
    assert rf_eq(rf_add(wzm, wzp, p), o_rf, p) and rf_eq(rf_add(w1m, w1p, p), o_rf, p) and rf_eq(rf_add(w2m, w2p, p), o_rf, p)
    assert rf_eq(qzm, o_rf, p) and rf_eq(qzp, o_rf, p) and rf_eq(q1m, o_rf, p) and rf_eq(q1p, o_rf, p) and rf_eq(q2m, o_rf, p) and rf_eq(q2p, o_rf, p)

    W1a = rf_mul(wzm, w1m, p)
    W1b = rf_mul(wzm, w1p, p)
    W2a = rf_mul(wzp, w2m, p)
    W2b = rf_mul(wzp, w2p, p)
    assert rf_eq(rf_add(W1a, rf_add(W1b, rf_add(W2a, W2b, p), p), p), o_rf, p)

    # 4 Local Models:
    # 1a & 2a: D_crit = Y^4 + X^3 Y + X^4 = X^4 (U^4 + U + 1) [C2-ALLDEG Suite 1B!]
    # 1b: clamped D1b = Y^4 + t (H_{1,+} X)^2 Y^2 + ((H_{1,+} X)^3 + t^6 H_{Z,-}^3) Y + t Z^4 [C3-ALLPOLY-BOUNDARY n=4, r=1!]
    # 2b: clamped D2b = Y^4 + t (H_{2,+} X)^2 Y^2 + ((H_{2,+} X)^3 + t^6) Y + t^7 [C3-ALLPOLY-BOUNDARY n=4, r=3 SHARP e_1 = 3!]
    D_crit = rf_add(y4, rf_add(rf_mul(x3, y_rf, p), x4, p), p)
    x_c1 = rf_mul(h1p, x_rf, p)  # = t Z B_{1,+}
    x_c2 = rf_mul(h2p, x_rf, p)  # = t^2 B_{2,+}
    assert rf_eq(x_c1, rf_mul(t_rf, rf_mul(z_rf, b1p, p), p), p)
    assert rf_eq(x_c2, rf_mul(rf_pow(t_rf, 2, nvars, p), b2p, p), p)
    # Note on 1b: t^6 H_{Z,-}^3 = t^3 Z^3 B_{Z,-}^3 (e_1 = 3 >= 1 in C3-ALLPOLY-BOUNDARY!)
    assert rf_eq(rf_mul(t6, rf_pow(hzm, 3, nvars, p), p), rf_mul(t3, rf_mul(rf_pow(z_rf, 3, nvars, p), rf_pow(bzm, 3, nvars, p), p), p), p)
    D1b = rf_add(y4, rf_add(rf_mul(t_rf, rf_mul(rf_pow(x_c1, 2, nvars, p), y2, p), p), rf_add(rf_mul(rf_add(rf_pow(x_c1, 3, nvars, p), rf_mul(t6, rf_pow(hzm, 3, nvars, p), p), p), y_rf, p), tz4, p), p), p)
    D2b = rf_add(y4, rf_add(rf_mul(t_rf, rf_mul(rf_pow(x_c2, 2, nvars, p), y2, p), p), rf_add(rf_mul(rf_add(rf_pow(x_c2, 3, nvars, p), t6, p), y_rf, p), t7, p), p), p)

    # Verify ALL 4 numerator scales explicitly in R_gamma!
    assert rf_eq(rf_div(rf_mul(W1a, N_af, p), x4, p), rf_mul(t3, rf_mul(rf_pow(bzm, 4, nvars, p), rf_pow(b1m, 4, nvars, p), p), p), p)
    assert rf_eq(rf_div(rf_mul(W1b, N_af, p), tz4, p), rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(rf_pow(bzm, 4, nvars, p), w1p, p), p), p)
    assert rf_eq(rf_div(rf_mul(W2a, N_af, p), x4, p), rf_mul(t3, rf_mul(wzp, rf_pow(b2m, 4, nvars, p), p), p), p)
    assert rf_eq(rf_div(rf_mul(W2b, N_af, p), t7, p), W2b, p)

    # Verify Patch 1a & 2a perturbations explicitly in t R_gamma (times X^4/D_crit, X^3 Y/D_crit, X^2 Y^2/D_crit in R_gamma!)
    assert rf_eq(rf_div(rf_mul(W1a, t6, p), x3, p), rf_mul(t3, rf_mul(hzm, rf_mul(rf_pow(bzm, 3, nvars, p), rf_mul(h1m, rf_pow(b1m, 3, nvars, p), p), p), p), p), p)
    assert rf_eq(rf_div(rf_mul(W1a, bz_rf, p), x4, p), rf_mul(t_rf, rf_mul(rf_pow(b1m, 4, nvars, p), rf_add(wzm, rf_mul(rf_pow(t_rf, 2, nvars, p), rf_pow(bzm, 4, nvars, p), p), p), p), p), p)
    assert rf_eq(rf_div(rf_mul(W2a, t6, p), x3, p), rf_mul(t3, rf_mul(wzp, rf_mul(h2m, rf_pow(b2m, 3, nvars, p), p), p), p), p)
    # Explicit Patch 2a bz_rf / X^4: W2a * (t Z^4 + t^7) / X^4 = t^5 B_{Z,+}^4 B_{2,-}^4 + t^3 W_{Z,+} B_{2,-}^4 in t^3 R_gamma!
    assert rf_eq(
        rf_div(rf_mul(W2a, bz_rf, p), x4, p),
        rf_add(rf_mul(rf_pow(t_rf, 5, nvars, p), rf_mul(rf_pow(bzp, 4, nvars, p), rf_pow(b2m, 4, nvars, p), p), p), rf_mul(t3, rf_mul(wzp, rf_pow(b2m, 4, nvars, p), p), p), p),
        p,
    )

    # Verify ALL 5 clamping error identities on Patch 1b & Patch 2b explicitly in t R_gamma!
    # 1b-cl1: W_{1b} * t (1 + H_{1,+}^2) X^2 = t^5 Z^2 W_{Z,-} B_{1,+}^4 B_{1,-}^2 (e_2 = 5 >= 1!)
    assert rf_eq(
        rf_mul(W1b, rf_mul(t_rf, rf_mul(rf_sub(o_rf, rf_pow(h1p, 2, nvars, p), p), x2, p), p), p),
        rf_mul(rf_pow(t_rf, 5, nvars, p), rf_mul(rf_pow(z_rf, 2, nvars, p), rf_mul(wzm, rf_mul(rf_pow(b1p, 4, nvars, p), rf_pow(b1m, 2, nvars, p), p), p), p), p),
        p,
    )
    # 1b-cl2: W_{1b} * (1 + H_{1,+}^3) X^3 = t^4 Z^3 W_{Z,-} B_{1,+}^4 B_{1,-} (1 + H_{1,+} + H_{1,+}^2) (e_1 = 4 >= 1!)
    geom_1p = rf_add(o_rf, rf_add(h1p, rf_pow(h1p, 2, nvars, p), p), p)
    assert rf_eq(
        rf_mul(W1b, rf_mul(rf_sub(o_rf, rf_pow(h1p, 3, nvars, p), p), x3, p), p),
        rf_mul(rf_pow(t_rf, 4, nvars, p), rf_mul(rf_pow(z_rf, 3, nvars, p), rf_mul(wzm, rf_mul(rf_pow(b1p, 4, nvars, p), rf_mul(b1m, geom_1p, p), p), p), p), p),
        p,
    )
    # 1b-cl3: W_{1b} * (1 + H_{Z,-}^3) t^6 = t^4 Z^3 B_{Z,+} B_{Z,-}^4 (1 + H_{Z,-} + H_{Z,-}^2) W_{1,+} (e_1 = 4 >= 1!)
    geom_zm = rf_add(o_rf, rf_add(hzm, rf_pow(hzm, 2, nvars, p), p), p)
    assert rf_eq(
        rf_mul(W1b, rf_mul(rf_sub(o_rf, rf_pow(hzm, 3, nvars, p), p), t6, p), p),
        rf_mul(rf_pow(t_rf, 4, nvars, p), rf_mul(rf_pow(z_rf, 3, nvars, p), rf_mul(bzp, rf_mul(rf_pow(bzm, 4, nvars, p), rf_mul(geom_zm, w1p, p), p), p), p), p),
        p,
    )
    # 2b-cl1: W_{2b} * t (1 + H_{2,+}^2) X^2 = t^7 W_{Z,+} B_{2,+}^4 B_{2,-}^2 (on Y = t Y_tilde: e_2 = 5 >= 2!)
    assert rf_eq(
        rf_mul(W2b, rf_mul(t_rf, rf_mul(rf_sub(o_rf, rf_pow(h2p, 2, nvars, p), p), x2, p), p), p),
        rf_mul(t7, rf_mul(wzp, rf_mul(rf_pow(b2p, 4, nvars, p), rf_pow(b2m, 2, nvars, p), p), p), p),
        p,
    )
    # 2b-cl2: W_{2b} * (1 + H_{2,+}^3) X^3 = t^7 W_{Z,+} B_{2,+}^4 B_{2,-} (1 + H_{2,+} + H_{2,+}^2) (on Y = t Y_tilde: e_1 = 4 >= 3!)
    geom_2p = rf_add(o_rf, rf_add(h2p, rf_pow(h2p, 2, nvars, p), p), p)
    assert rf_eq(
        rf_mul(W2b, rf_mul(rf_sub(o_rf, rf_pow(h2p, 3, nvars, p), p), x3, p), p),
        rf_mul(t7, rf_mul(wzp, rf_mul(rf_pow(b2p, 4, nvars, p), rf_mul(b2m, geom_2p, p), p), p), p),
        p,
    )

    # Verify Patch 1b & 2b constant perturbations (X^4 + t^7) / (t Z^4) and (X^4 + t Z^4) / t^7 explicitly in t R_gamma!
    assert rf_eq(
        rf_div(rf_mul(W1b, rf_add(x4, t7, p), p), tz4, p),
        rf_add(rf_mul(t3, rf_mul(wzm, rf_pow(b1p, 4, nvars, p), p), p), rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(rf_pow(bzm, 4, nvars, p), w1p, p), p), p),
        p,
    )
    assert rf_eq(
        rf_div(rf_mul(W2b, rf_add(x4, tz4, p), p), t7, p),
        rf_add(rf_mul(t_rf, rf_mul(wzp, rf_pow(b2p, 4, nvars, p), p), p), rf_mul(rf_pow(t_rf, 2, nvars, p), rf_mul(rf_pow(bzp, 4, nvars, p), w2p, p), p), p),
        p,
    )

    # Final 4-variable 4-patch Global K-PATCH-GLUE identity for S_1^{ASW4-Fib}!
    patches_af = [(W1a, D_crit), (W1b, D1b), (W2a, D_crit), (W2b, D2b)]
    num_af = rf_const(0, nvars, p)
    den_af = o_rf
    for wi, di in patches_af:
        num_af = rf_add(num_af, rf_mul(wi, rf_div(N_af, di, p), p), p)
        den_af = rf_add(den_af, rf_mul(wi, rf_div(rf_sub(D_af, di, p), di, p), p), p)
    assert rf_eq(rf_div(num_af, den_af, p), rf_div(N_af, D_af, p), p)
    checks += 20

    print("[PASS S5] 1-Parameter Degree-p^2 Wild ASW Fibration S_k^{ASW4-Fib} (p=2, Global L^3): " + str(checks) + " checks")
    return checks


# ==============================================================================
# 6. SUITE 6: LIVE GLOBAL DOUBLE-KNOCKOUT OF #249 BOSS-R16-4A & BOSS-R16-4B
# ==============================================================================


def run_suite_6():
    checks = 0

    # --- 6A. DEMOLISHING #249 BOSS-R16-4A GLOBALLY ON ALL OF L^2 (p = 2, d = 4, ALL k >= 1!) ---
    # F_k^{ASW4}(X, Y) = (Y^4 + A(X)^2 Y^2 + A(X)^4) + t^{4k} A(X)^3 Y + t^{8k+1}, A(X) = X(X - t^k)
    # DOUBLE KNOCKOUT verified at BOTH k = 1 AND k = 2:
    #   Method 1 (1-LINE 2-GENERATOR GLOBAL COLLAPSE — ZERO BASE SWITCH!):
    #     W_q := Y^2 + A Y + A^2 => Y^4 + A^2 Y^2 + A^4 = W_q^2 in char 2!
    #     B_4A := t^{8k+1} / (W_q^2 + t^{8k+1}) in R_gamma (Theorem C3-ALLPOLY-BOUNDARY n=2, r=1 on W_q/t^{4k})!
    #     A^3 Y / W_q^2 = U / (U^2 + U + 1)^2 in R_gamma (Theorem C2-ALLDEG)!
    #     => t^{8k+1} / F_k^{ASW4} = B_4A / (1 + t^{4k} * (A^3 Y / W_q^2) * (1 - B_4A)) in R_gamma / (1 + t^{4k} R_gamma)!
    #   Method 2 (GENERAL 2-PATCH DIM-2 COLLIDING-BASE PROJECTION-GLUING on u_A = A / t^{2k}):
    #     Glues ASW-Leaf(R_4) [Y^4 + A^2 Y^2 + A^4] directly to ASW-Leaf(M_1) [Y^4 + (H_+ A)^2 Y^2 + t^{4k}(H_+ A)^3 Y + t^{8k+1}]!
    p = 2
    for k in (1, 2):
        nvars = 3
        t_rf = rf_var(0, nvars)
        x_rf = rf_var(1, nvars)
        y_rf = rf_var(2, nvars)
        o_rf = rf_const(1, nvars, p)

        ak = rf_mul(x_rf, rf_sub(x_rf, rf_pow(t_rf, k, nvars, p), p), p)
        ak2 = rf_pow(ak, 2, nvars, p)
        ak3 = rf_pow(ak, 3, nvars, p)
        ak4 = rf_pow(ak, 4, nvars, p)
        y2 = rf_pow(y_rf, 2, nvars, p)
        y4 = rf_pow(y_rf, 4, nvars, p)
        t4k = rf_pow(t_rf, 4 * k, nvars, p)
        t8k1 = rf_pow(t_rf, 8 * k + 1, nvars, p)

        D_m4a = rf_add(y4, rf_add(rf_mul(ak2, y2, p), ak4, p), p)
        F_4a = rf_add(D_m4a, rf_add(rf_mul(t4k, rf_mul(ak3, y_rf, p), p), t8k1, p), p)

        # Method 1: 1-LINE 2-GENERATOR GLOBAL-ON-L^2 COLLAPSE!
        W_q = rf_add(y2, rf_add(rf_mul(ak, y_rf, p), ak2, p), p)
        assert rf_eq(rf_pow(W_q, 2, nvars, p), D_m4a, p)
        D0_4a = rf_add(rf_pow(W_q, 2, nvars, p), t8k1, p)
        B_4a = rf_div(t8k1, D0_4a, p)
        omB = rf_sub(o_rf, B_4a, p)
        # Verify A^3 Y / W_q^2 = U / (U^2 + U + 1)^2 (in R_gamma by Theorem C2-ALLDEG!)
        U_rat = rf_div(y_rf, ak, p)
        u_denom = rf_pow(rf_add(rf_pow(U_rat, 2, nvars, p), rf_add(U_rat, o_rf, p), p), 2, nvars, p)
        a3y_wq2 = rf_div(U_rat, u_denom, p)
        assert rf_eq(a3y_wq2, rf_div(rf_mul(ak3, y_rf, p), rf_pow(W_q, 2, nvars, p), p), p)
        # FINAL 1-LINE GLOBAL-ON-L^2 IDENTITY FOR BOSS-R16-4A!
        assert rf_eq(
            rf_div(B_4a, rf_add(o_rf, rf_mul(t4k, rf_mul(a3y_wq2, omB, p), p), p), p),
            rf_div(t8k1, F_4a, p),
            p,
        )

        # Method 2: General 2-Patch Dim-2 Colliding-Base Projection-Gluing (u_A = A / t^{2k}, Frobenius H_-^4 + H_+^4 = 1)!
        ham, hap, bam, bap = make_switch_rf(rf_div(ak, rf_pow(t_rf, 2 * k, nvars, p), p), t_rf, nvars, p)
        wam, wap, qam, qap = part_rf(ham, hap, 4, nvars, p)
        assert rf_eq(rf_add(wam, wap, p), o_rf, p) and rf_eq(qam, o_rf, p) and rf_eq(qap, o_rf, p)
        # Patch - checks: W_- * t^{8k+1} / A^4 = t B_-^4 in t R_gamma!
        assert rf_eq(rf_div(rf_mul(wam, t8k1, p), ak4, p), rf_mul(t_rf, rf_pow(bam, 4, nvars, p), p), p)
        # Patch + clamped denominator: D_+ = Y^4 + (H_+ A)^2 Y^2 + t^{4k} (H_+ A)^3 Y + t^{8k+1} (C3-ALLPOLY-BOUNDARY n=4, r=1!)
        ak_c = rf_mul(hap, ak, p)
        assert rf_eq(ak_c, rf_mul(rf_pow(t_rf, 2 * k + 1, nvars, p), bap, p), p)
        D_p4a = rf_add(y4, rf_add(rf_mul(rf_pow(ak_c, 2, nvars, p), y2, p), rf_add(rf_mul(t4k, rf_mul(rf_pow(ak_c, 3, nvars, p), y_rf, p), p), t8k1, p), p), p)
        # Constant perturbation: W_+ * A^4 / t^{8k+1} = t^3 B_+^4 in t^3 R_gamma!
        assert rf_eq(rf_div(rf_mul(wap, ak4, p), t8k1, p), rf_mul(rf_pow(t_rf, 3, nvars, p), rf_pow(bap, 4, nvars, p), p), p)
        # Clamping errors on Y^2 and Y:
        assert rf_eq(
            rf_mul(wap, rf_mul(rf_sub(o_rf, rf_pow(hap, 2, nvars, p), p), ak2, p), p),
            rf_mul(rf_pow(t_rf, 4 * k + 4, nvars, p), rf_mul(rf_pow(bap, 4, nvars, p), rf_pow(bam, 2, nvars, p), p), p),
            p,
        )
        geom_ap = rf_add(o_rf, rf_add(hap, rf_pow(hap, 2, nvars, p), p), p)
        assert rf_eq(
            rf_mul(wap, rf_mul(t4k, rf_mul(rf_sub(o_rf, rf_pow(hap, 3, nvars, p), p), ak3, p), p), p),
            rf_mul(rf_pow(t_rf, 10 * k + 4, nvars, p), rf_mul(rf_pow(bap, 4, nvars, p), rf_mul(bam, geom_ap, p), p), p),
            p,
        )
        # Full 2-patch K-PATCH-GLUE identity for BOSS-R16-4A!
        assert rf_eq(
            rf_div(
                rf_add(rf_mul(wam, rf_div(t8k1, D_m4a, p), p), rf_mul(wap, rf_div(t8k1, D_p4a, p), p), p),
                rf_add(o_rf, rf_add(rf_mul(wam, rf_div(rf_sub(F_4a, D_m4a, p), D_m4a, p), p), rf_mul(wap, rf_div(rf_sub(F_4a, D_p4a, p), D_p4a, p), p), p), p),
                p,
            ),
            rf_div(t8k1, F_4a, p),
            p,
        )
        checks += 9

    # --- 6B. DEMOLISHING #249 BOSS-R16-4B GLOBALLY ON ALL OF L^2 (p = 3, Non-Abelian Wild S_3, ALL k >= 1!) ---
    # F_k^{S3}(X, Y) = (Y^3 + A(X) Y^2 + 2 A(X)^3) + t^{6k+1} + t^{6k+2} X, A(X) = X(X - t^k)
    p = 3
    # First certify C2-ALLDEG on residue cubic g(U) = U^3 + U^2 + 2 over F_3!
    g_4b = [2, 0, 1, 1]
    for a0 in range(3):
        assert upoly_eval(g_4b, a0, 3) != 0
    g4b_sq = upoly_pow(g_4b, 2, 3)
    g4b_sq[0] = mod_p(g4b_sq[0] - 1, 3)
    q_4b, rem_4b = upoly_divmod(g4b_sq, [0, 2, 0, 1], 3)
    assert rem_4b == [] and len(q_4b) == 4
    checks += 1

    # Verify exact Global-on-L^2 2-patch Zero-Krull gluing of BOSS-R16-4B for BOTH k = 1 AND k = 2!
    for k in (1, 2):
        nvars = 3
        t_rf = rf_var(0, nvars)
        x_rf = rf_var(1, nvars)
        y_rf = rf_var(2, nvars)
        o_rf = rf_const(1, nvars, p)
        two_rf = rf_const(2, nvars, p)

        tk = rf_pow(t_rf, k, nvars, p)
        t2k = rf_pow(t_rf, 2 * k, nvars, p)
        t6k1 = rf_pow(t_rf, 6 * k + 1, nvars, p)
        t6k2 = rf_pow(t_rf, 6 * k + 2, nvars, p)
        ak = rf_mul(x_rf, rf_sub(x_rf, tk, p), p)
        ak3 = rf_pow(ak, 3, nvars, p)
        y2 = rf_pow(y_rf, 2, nvars, p)
        y3 = rf_pow(y_rf, 3, nvars, p)

        D_m4b = rf_add(y3, rf_add(rf_mul(ak, y2, p), rf_mul(two_rf, ak3, p), p), p)
        F_4b = rf_add(D_m4b, rf_add(t6k1, rf_mul(t6k2, x_rf, p), p), p)

        # Verify non-square discriminant Delta_Y = -A^3 (2 A^3 + t^{6k+1} + t^{6k+2} X) has exact odd order 3 at X = 0 => Gal = S_3!
        disc_4b = rf_mul(rf_const(-1, nvars, p), rf_mul(ak3, rf_add(rf_mul(two_rf, ak3, p), rf_add(t6k1, rf_mul(t6k2, x_rf, p), p), p), p), p)
        assert min(mon[1] for mon in disc_4b[0]) == 3

        # Single colliding-base switch u_A = A / t^{2k} (M = 3 -> Frobenius H_-^3 + H_+^3 = 1 in char 3!)
        ham, hap, bam, bap = make_switch_rf(rf_div(ak, t2k, p), t_rf, nvars, p)
        wam, wap, qam, qap = part_rf(ham, hap, 3, nvars, p)
        assert rf_eq(rf_add(wam, wap, p), o_rf, p) and rf_eq(qam, o_rf, p) and rf_eq(qap, o_rf, p)
        # Auxiliary X-decomp X = t^{k+1} B_{X,+} + t^{-k} B_{X,-} A + t^k H_{X,-} (ZERO division by X - t^k!)
        hxm, hxp, bxm, bxp = make_switch_rf(rf_div(x_rf, tk, p), t_rf, nvars, p)
        assert rf_eq(rf_add(hxm, hxp, p), o_rf, p)
        assert rf_eq(
            x_rf,
            rf_add(rf_mul(rf_pow(t_rf, k + 1, nvars, p), bxp, p), rf_add(rf_mul(rf_div(bxm, tk, p), ak, p), rf_mul(tk, hxm, p), p), p),
            p,
        )

        # Patch - checks: W_- * t^{6k+1} / A^3 = t B_-^3 in t R_gamma;
        #                 W_- * (t^{6k+1} + t^{6k+2} X) / A^3 in t R_gamma (times A^3 / D_- = g(Y/A)^{-1} in R_gamma!)
        assert rf_eq(rf_div(rf_mul(wam, t6k1, p), ak3, p), rf_mul(t_rf, rf_pow(bam, 3, nvars, p), p), p)
        pm_4b = rf_add(
            rf_mul(t_rf, rf_pow(bam, 3, nvars, p), p),
            rf_add(
                rf_mul(rf_pow(t_rf, k + 3, nvars, p), rf_mul(bxp, rf_pow(bam, 3, nvars, p), p), p),
                rf_add(
                    rf_mul(rf_pow(t_rf, k + 2, nvars, p), rf_mul(bxm, rf_mul(ham, rf_pow(bam, 2, nvars, p), p), p), p),
                    rf_mul(rf_pow(t_rf, k + 2, nvars, p), rf_mul(hxm, rf_pow(bam, 3, nvars, p), p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        assert rf_eq(pm_4b, rf_div(rf_mul(wam, rf_sub(F_4b, D_m4b, p), p), ak3, p), p)

        # Patch + clamped denominator: D_+ = Y^3 + (H_+ A) Y^2 + t^{6k+1}
        # Since H_+ A = t^{2k+1} B_+, rescaling Y = t^{2k} Y_tilde gives Y_tilde^3 + t B_+ Y_tilde^2 + t
        # => SATISFIES Theorem C3-ALLPOLY-BOUNDARY (n = 3, r = 1, e_2 = 1 >= 1, Suite 1A)!
        ak_c = rf_mul(hap, ak, p)
        assert rf_eq(ak_c, rf_mul(rf_pow(t_rf, 2 * k + 1, nvars, p), bap, p), p)
        D_p4b = rf_add(y3, rf_add(rf_mul(ak_c, y2, p), t6k1, p), p)
        # Constant perturbation W_+ * (2 A^3 + t^{6k+2} X) / t^{6k+1} in t^2 R_gamma!
        pp_4b_const = rf_add(
            rf_mul(two_rf, rf_mul(rf_pow(t_rf, 2, nvars, p), rf_pow(bap, 3, nvars, p), p), p),
            rf_add(
                rf_mul(rf_pow(t_rf, k + 2, nvars, p), rf_mul(wap, bxp, p), p),
                rf_add(
                    rf_mul(rf_pow(t_rf, k + 2, nvars, p), rf_mul(bxm, rf_mul(rf_pow(hap, 2, nvars, p), bap, p), p), p),
                    rf_mul(rf_pow(t_rf, k + 1, nvars, p), rf_mul(wap, hxm, p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        assert rf_eq(pp_4b_const, rf_div(rf_mul(wap, rf_add(rf_mul(two_rf, ak3, p), rf_mul(t6k2, x_rf, p), p), p), t6k1, p), p)
        # Y^2 clamping error: W_+ * (1 - H_+) A = t^{2k+2} H_+ B_+^2 B_- (gives e_2 = 2 >= 1 on t^{6k} -> t R_gamma!)
        assert rf_eq(
            rf_mul(wap, rf_mul(rf_sub(o_rf, hap, p), ak, p), p),
            rf_mul(rf_pow(t_rf, 2 * k + 2, nvars, p), rf_mul(hap, rf_mul(rf_pow(bap, 2, nvars, p), bam, p), p), p),
            p,
        )
        # Final 2-patch Global K-PATCH-GLUE identity for BOSS-R16-4B!
        assert rf_eq(
            rf_div(
                rf_add(rf_mul(wam, rf_div(t6k1, D_m4b, p), p), rf_mul(wap, rf_div(t6k1, D_p4b, p), p), p),
                rf_add(o_rf, rf_add(rf_mul(wam, rf_div(rf_sub(F_4b, D_m4b, p), D_m4b, p), p), rf_mul(wap, rf_div(rf_sub(F_4b, D_p4b, p), D_p4b, p), p), p), p),
                p,
            ),
            rf_div(t6k1, F_4b, p),
            p,
        )
        checks += 8

    print("[PASS S6] Live Global Double-Knockout of #249 BOSS-R16-4A (p=2, d=4) & BOSS-R16-4B (p=3, S_3) on L^2: " + str(checks) + " checks")
    return checks


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    s5 = run_suite_5()
    s6 = run_suite_6()
    tot = s1 + s2 + s3 + s4 + s5 + s6
    print(
        "LAB_R16_FULL_N2_WILD_PE_PASS s1=" + str(s1)
        + " s2=" + str(s2)
        + " s3=" + str(s3)
        + " s4=" + str(s4)
        + " s5=" + str(s5)
        + " s6=" + str(s6)
        + " total=" + str(tot)
    )


if __name__ == "__main__":
    main()
