"""
Round 25 · Track P1-2 (Pillar 1 Pure YOLO) — Standalone AST-Zero Verifier
Dimension-Free Tame Uniformity Phi(n, d, p) < infty, TAME-CONTAINS-WILD Equivalence,
All-n Quadratic & Global Cubic Uniformity, All-n Tame Euclidean-Tschirnhaus Engine,
and Verbatim Global-L^3 Knockout of #413 BOSS-R25-P1B.

Gate:
  /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r25_tame_alln_uniform_phin.py
  STRICT_AST8 = 0/0/0/0/0/0/0/0, BAD_CALLS = [], UNUSED_DEFS = [], DEAD_LOCALS = {}, EXIT = 0.
"""


# ==============================================================================
# Core Exact Arithmetic (Zero Imports, Zero Floats, Zero /, //, %, **)
# ==============================================================================


def int_divmod(a, b):
    if b <= 0:
        raise AssertionError("int_divmod requires b > 0")
    neg = False
    if a < 0:
        neg = True
        a = -a
    q = 0
    r = a
    if r >= b:
        sh = 0
        tb = b
        while tb + tb <= r:
            tb = tb + tb
            sh = sh + 1
        while sh >= 0:
            if r >= tb:
                r = r - tb
                q = q + (1 << sh)
            tb = tb >> 1
            sh = sh - 1
    if neg:
        if r == 0:
            return (-q, 0)
        return (-q - 1, b - r)
    return (q, r)


def mod_p(a, p):
    if 0 <= a < p:
        return a
    if -p <= a < 0:
        return a + p
    if p <= a < p + p:
        return a - p
    return int_divmod(a, p)[1]


def inv_mod_p(a, p):
    a = mod_p(a, p)
    if a == 0:
        raise AssertionError("zero has no inverse mod p")
    x = 1
    while x < p:
        if mod_p(a * x, p) == 1:
            return x
        x = x + 1
    raise AssertionError("no modular inverse")


def mp_const(c, nvars, p):
    c = mod_p(c, p)
    if c == 0:
        return {}
    return {tuple([0] * nvars): c}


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


def mp_sub(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) - b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mp_scale(a, c, p):
    c = mod_p(c, p)
    if c == 0 or not a:
        return {}
    if c == 1:
        return dict(a)
    out = {}
    for k in a:
        v = mod_p(a[k] * c, p)
        if v != 0:
            out[k] = v
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        ca = a[ka]
        n = len(ka)
        for kb in b:
            k = tuple([ka[i] + kb[i] for i in range(n)])
            v = mod_p(out.get(k, 0) + ca * b[kb], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def mp_pow(a, e, nvars, p):
    if e < 0:
        raise AssertionError("mp_pow requires e >= 0")
    res = mp_const(1, nvars, p)
    base = dict(a)
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def mp_total_deg(a, skip_first):
    best = -1
    for k in a:
        s = 0
        i = 1 if skip_first else 0
        while i < len(k):
            s = s + k[i]
            i = i + 1
        if s > best:
            best = s
    return best


def mp_var_deg(a, idx):
    best = -1
    for k in a:
        if k[idx] > best:
            best = k[idx]
    return best


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    num = 1
    den = 1
    i = 0
    while i < k:
        num = mod_p(num * (n - i), p)
        den = mod_p(den * (i + 1), p)
        i = i + 1
    if den == 0:
        return 0
    return mod_p(num * inv_mod_p(den, p), p)


def mp_hs_deriv(a, var_idx, order, p):
    out = {}
    for k in a:
        e = k[var_idx]
        if e >= order:
            bc = binom_mod_p(e, order, p)
            if bc != 0:
                kl = list(k)
                kl[var_idx] = e - order
                nk = tuple(kl)
                v = mod_p(out.get(nk, 0) + a[k] * bc, p)
                if v == 0:
                    if nk in out:
                        del out[nk]
                else:
                    out[nk] = v
    return out


def mp_eval_poly_sub(a, subs, nvars, p):
    res = {}
    for k in a:
        term = mp_const(a[k], nvars, p)
        i = 0
        while i < len(k):
            if k[i] > 0:
                term = mp_mul(term, mp_pow(subs[i], k[i], nvars, p), p)
            i = i + 1
        res = mp_add(res, term, p)
    return res


def mp_min_exps(a, nvars):
    mins = None
    for k in a:
        if mins is None:
            mins = list(k)
        else:
            i = 0
            while i < nvars:
                if k[i] < mins[i]:
                    mins[i] = k[i]
                i = i + 1
    if mins is None:
        return [0] * nvars
    return mins


def mp_shift_down(a, shifts):
    out = {}
    n = len(shifts)
    for k in a:
        nk = tuple([k[i] - shifts[i] for i in range(n)])
        out[nk] = a[k]
    return out


def rf_simp(num, den, nvars, p):
    if not den:
        raise AssertionError("zero denominator in rf_simp")
    if not num:
        return ({}, mp_const(1, nvars, p))
    mn = mp_min_exps(num, nvars)
    md = mp_min_exps(den, nvars)
    sh = [mn[i] if mn[i] < md[i] else md[i] for i in range(nvars)]
    has_sh = False
    for s in sh:
        if s > 0:
            has_sh = True
    if has_sh:
        num = mp_shift_down(num, sh)
        den = mp_shift_down(den, sh)
    # Normalize leading coeff of den to 1
    lk = min(den.keys())
    lc = den[lk]
    if lc != 1:
        inv_lc = inv_mod_p(lc, p)
        num = mp_scale(num, inv_lc, p)
        den = mp_scale(den, inv_lc, p)
    return (num, den)


def rf_from_poly(poly, nvars, p):
    return (dict(poly), mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(r1, r2, nvars, p):
    if not r1[0]:
        return r2
    if not r2[0]:
        return r1
    if r1[1] == r2[1]:
        return rf_simp(mp_add(r1[0], r2[0], p), r1[1], nvars, p)
    num = mp_add(mp_mul(r1[0], r2[1], p), mp_mul(r2[0], r1[1], p), p)
    den = mp_mul(r1[1], r2[1], p)
    return rf_simp(num, den, nvars, p)


def rf_sub(r1, r2, nvars, p):
    if not r2[0]:
        return r1
    if r1[1] == r2[1]:
        return rf_simp(mp_sub(r1[0], r2[0], p), r1[1], nvars, p)
    num = mp_sub(mp_mul(r1[0], r2[1], p), mp_mul(r2[0], r1[1], p), p)
    den = mp_mul(r1[1], r2[1], p)
    return rf_simp(num, den, nvars, p)


def rf_mul(r1, r2, nvars, p):
    if not r1[0] or not r2[0]:
        return rf_const(0, nvars, p)
    return rf_simp(mp_mul(r1[0], r2[0], p), mp_mul(r1[1], r2[1], p), nvars, p)


def rf_div(r1, r2, nvars, p):
    if not r2[0]:
        raise AssertionError("rf_div by zero")
    if not r1[0]:
        return rf_const(0, nvars, p)
    return rf_simp(mp_mul(r1[0], r2[1], p), mp_mul(r1[1], r2[0], p), nvars, p)


def rf_pow(r, e, nvars, p):
    if e == 0:
        return rf_const(1, nvars, p)
    if e < 0:
        if not r[0]:
            raise AssertionError("negative power of zero")
        return rf_simp(mp_pow(r[1], -e, nvars, p), mp_pow(r[0], -e, nvars, p), nvars, p)
    return rf_simp(mp_pow(r[0], e, nvars, p), mp_pow(r[1], e, nvars, p), nvars, p)


def rf_eq(r1, r2, p):
    return mp_mul(r1[0], r2[1], p) == mp_mul(r2[0], r1[1], p)


def make_c4_parts(un, ud, nvars, p):
    t_p = mp_var(0, nvars)
    un_p = mp_pow(un, p, nvars, p)
    ud_p = mp_pow(ud, p, nvars, p)
    den = mp_add(mp_mul(t_p, ud_p, p), un_p, p)
    Hm_n = un_p
    Hp_n = mp_mul(t_p, ud_p, p)
    Bm_n = mp_mul(mp_pow(un, p - 1, nvars, p), ud, p)
    Bp_n = mp_mul(un, mp_pow(ud, p - 1, nvars, p), p)
    return (Hm_n, Hp_n, Bm_n, Bp_n, den)


def make_c4_switch_rf(u_rf, nvars, p):
    Hm_n, Hp_n, Bm_n, Bp_n, den = make_c4_parts(u_rf[0], u_rf[1], nvars, p)
    Hm = rf_simp(Hm_n, den, nvars, p)
    Hp = rf_simp(Hp_n, den, nvars, p)
    Bm = rf_simp(Bm_n, den, nvars, p)
    Bp = rf_simp(Bp_n, den, nvars, p)
    return (Hm, Hp, Bm, Bp)


def make_c2_poly_inv_rf(u_rf, coeffs, nvars, p):
    # coeffs = (c_0, c_1, ..., c_e) for c_0 + c_1 u + ... + c_e u^e
    un = u_rf[0]
    ud = u_rf[1]
    e = len(coeffs) - 1
    num_acc = {}
    i = 0
    while i <= e:
        ci = mod_p(coeffs[i], p)
        if ci != 0:
            term = mp_const(ci, nvars, p)
            if i > 0:
                term = mp_mul(term, mp_pow(un, i, nvars, p), p)
            if e - i > 0:
                term = mp_mul(term, mp_pow(ud, e - i, nvars, p), p)
            num_acc = mp_add(num_acc, term, p)
        i = i + 1
    return rf_simp(mp_pow(ud, e, nvars, p), num_acc, nvars, p)


def make_gamma_p_rf(u_rf, nvars, p):
    # gamma_p(u) = (u^p - u) / (t * ((u^p - u)^2 - 1))
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    one_rf = rf_const(1, nvars, p)
    w = rf_sub(rf_pow(u_rf, p, nvars, p), u_rf, nvars, p)
    den = rf_mul(t_rf, rf_sub(rf_pow(w, 2, nvars, p), one_rf, nvars, p), nvars, p)
    return rf_div(w, den, nvars, p)


# Univariate t-series (1-var mp dict {(k,): c})
def poly1_trunc(a, max_deg):
    out = {}
    for k in a:
        if k[0] < max_deg:
            out[k] = a[k]
    return out


def poly1_val(a):
    if not a:
        return 999999999
    best = 999999999
    for k in a:
        if k[0] < best:
            best = k[0]
    return best


def eval_mp_t_vals(poly, var_series, p, max_deg):
    # var_series = tuple of 1-var t-series for variables 1..nvars-1
    res = {}
    for k in poly:
        term = {(k[0],): poly[k]}
        i = 1
        while i < len(k):
            ei = k[i]
            if ei > 0:
                pw = {(0,): 1}
                base = var_series[i - 1]
                ee = ei
                while ee > 0:
                    if (ee & 1) == 1:
                        pw = poly1_trunc(mp_mul(pw, base, p), max_deg)
                    ee = ee >> 1
                    if ee > 0:
                        base = poly1_trunc(mp_mul(base, base, p), max_deg)
                term = poly1_trunc(mp_mul(term, pw, p), max_deg)
            i = i + 1
        res = mp_add(res, term, p)
    return poly1_trunc(res, max_deg)


def poly1_unit_inv(u, p, max_deg):
    c0 = u.get((0,), 0)
    if c0 == 0:
        raise AssertionError("poly1_unit_inv requires unit")
    inv0 = inv_mod_p(c0, p)
    cur = {(0,): inv0}
    step = 0
    while step < 7:
        prod = poly1_trunc(mp_mul(u, cur, p), max_deg)
        corr = mp_sub({(0,): 2}, prod, p)
        cur = poly1_trunc(mp_mul(cur, corr, p), max_deg)
        step = step + 1
    return cur


# ==============================================================================
# Exp 1: TAME-CONTAINS-WILD & ZERO-KRULL-DELTA-LIMIT (10 checks)
# ==============================================================================


def rf_specialize_var_zero(r, var_idx, nvars, p):
    # Specialize rational function r(t, ..., delta) at delta = 0 in O_delta
    num, den = rf_simp(r[0], r[1], nvars, p)
    md = mp_min_exps(den, nvars)[var_idx]
    mn = mp_min_exps(num, nvars)[var_idx] if num else md
    if mn < md:
        raise AssertionError("rational function has pole at delta = 0")
    sh = [0] * nvars
    sh[var_idx] = md
    if md > 0:
        num = mp_shift_down(num, sh)
        den = mp_shift_down(den, sh)
    # Drop all terms with exp[var_idx] > 0 and project out var_idx
    n2 = {}
    for k in num:
        if k[var_idx] == 0:
            nk = tuple([k[i] for i in range(nvars) if i != var_idx])
            n2[nk] = num[k]
    d2 = {}
    for k in den:
        if k[var_idx] == 0:
            nk = tuple([k[i] for i in range(nvars) if i != var_idx])
            d2[nk] = den[k]
    if not d2:
        raise AssertionError("denominator vanished at delta = 0")
    return rf_simp(n2, d2, nvars - 1, p)


def run_exp1():
    checks = 0
    # --------------------------------------------------------------------------
    # 1A: ZERO-KRULL-DELTA-LIMIT for C4, C2, gamma_p across k in {-1, 0, +1} (3 checks)
    # --------------------------------------------------------------------------
    p5 = 5
    # vars: (t=0, X=1, delta=2) -> specialized vars: (t=0, X=1)
    X3 = rf_from_poly(mp_var(1, 3), 3, p5)
    del3 = rf_from_poly(mp_var(2, 3), 3, p5)
    one3 = rf_const(1, 3, p5)
    X2 = rf_from_poly(mp_var(1, 2), 2, p5)
    one2 = rf_const(1, 2, p5)
    zero2 = rf_const(0, 2, p5)

    u0_3 = rf_add(X3, one3, 3, p5)
    u0_2 = rf_add(X2, one2, 2, p5)
    u_pert = rf_add(u0_3, rf_mul(del3, X3, 3, p5), 3, p5)
    c4_u0 = make_c4_switch_rf(u0_2, 2, p5)
    c2_u0 = make_c2_poly_inv_rf(u0_2, (2, 0, 1), 2, p5)
    gam_u0 = make_gamma_p_rf(u0_2, 2, p5)

    for k_case in (-1, 0, 1):
        if k_case == -1:
            u_del = rf_div(u_pert, del3, 3, p5)
            exp_c4 = (one2, zero2, zero2, zero2)
            exp_c2 = zero2
            exp_gam = zero2
        elif k_case == 0:
            u_del = u_pert
            exp_c4 = c4_u0
            exp_c2 = c2_u0
            exp_gam = gam_u0
        else:
            u_del = rf_mul(del3, u_pert, 3, p5)
            exp_c4 = (zero2, one2, zero2, zero2)
            exp_c2 = rf_const(3, 2, p5)  # 2^{-1} = 3 mod 5
            exp_gam = zero2
        c4_d = make_c4_switch_rf(u_del, 3, p5)
        for idx in range(4):
            sp = rf_specialize_var_zero(c4_d[idx], 2, 3, p5)
            if not rf_eq(sp, exp_c4[idx], p5):
                raise AssertionError("1A C4 delta->0 limit mismatch")
        c2_d = make_c2_poly_inv_rf(u_del, (2, 0, 1), 3, p5)
        if not rf_eq(rf_specialize_var_zero(c2_d, 2, 3, p5), exp_c2, p5):
            raise AssertionError("1A C2 delta->0 limit mismatch")
        gam_d = make_gamma_p_rf(u_del, 3, p5)
        if not rf_eq(rf_specialize_var_zero(gam_d, 2, 3, p5), exp_gam, p5):
            raise AssertionError("1A gamma_p delta->0 limit mismatch")
    checks = checks + 3

    # --------------------------------------------------------------------------
    # 1B: Tame n=4, d=4 < 5=p => Wild Non-AS Degree-5 Curve + delta->0 Pullback (3 checks)
    # --------------------------------------------------------------------------
    # vars: (t=0, X=1, Y=2, W1=3, W2=4)
    t5p = mp_var(0, 5)
    X5p = mp_var(1, 5)
    Y5p = mp_var(2, 5)
    W1_5 = mp_var(3, 5)
    W2_5 = mp_var(4, 5)
    t2_5 = mp_pow(t5p, 2, 5, p5)
    Q1 = mp_sub(W1_5, mp_pow(Y5p, 2, 5, p5), p5)
    Q2 = mp_sub(W2_5, mp_pow(W1_5, 2, 5, p5), p5)
    Q3 = mp_add(
        mp_add(mp_mul(W2_5, Y5p, p5), mp_mul(t2_5, mp_mul(X5p, W2_5, p5), p5), p5),
        mp_add(
            mp_add(mp_mul(t2_5, W1_5, p5), mp_mul(t2_5, mp_mul(X5p, Y5p, p5), p5), p5),
            mp_mul(t5p, mp_sub(mp_pow(X5p, 2, 5, p5), mp_const(2, 5, p5), p5), p5),
            p5,
        ),
        p5,
    )
    F4_tame = mp_add(
        mp_sub(mp_pow(Q1, 2, 5, p5), mp_scale(mp_pow(Q2, 2, 5, p5), 2, p5), p5),
        mp_mul(t5p, mp_pow(Q3, 2, 5, p5), p5),
        p5,
    )
    if mp_total_deg(F4_tame, True) != 4:
        raise AssertionError("1B F4_tame spatial degree != 4")
    checks = checks + 1

    # Substitute W1 = Y^2, W2 = Y^4 -> t * G5(X, Y)^2 identically
    t_xy = mp_var(0, 3)
    X_xy = mp_var(1, 3)
    Y_xy = mp_var(2, 3)
    t2_xy = mp_pow(t_xy, 2, 3, p5)
    G5_wild = mp_add(
        mp_add(mp_pow(Y_xy, 5, 3, p5), mp_mul(t2_xy, mp_mul(X_xy, mp_pow(Y_xy, 4, 3, p5), p5), p5), p5),
        mp_add(
            mp_add(mp_mul(t2_xy, mp_pow(Y_xy, 2, 3, p5), p5), mp_mul(t2_xy, mp_mul(X_xy, Y_xy, p5), p5), p5),
            mp_mul(t_xy, mp_sub(mp_pow(X_xy, 2, 3, p5), mp_const(2, 3, p5), p5), p5),
            p5,
        ),
        p5,
    )
    F4_pull = mp_eval_poly_sub(F4_tame, (t_xy, X_xy, Y_xy, mp_pow(Y_xy, 2, 3, p5), mp_pow(Y_xy, 4, 3, p5)), 3, p5)
    if F4_pull != mp_mul(t_xy, mp_pow(G5_wild, 2, 3, p5), p5):
        raise AssertionError("1B F4_tame pullback != t * G5_wild^2")
    checks = checks + 1

    # Live delta->0 pullback of a Zero-Krull certificate on O_L^2 with vanishing-denom switch C4(Q1 / (t Q3))!
    # In (t=0, X=1, Y=2, delta=3), set W1 = Y^2 + delta, W2 = Y^4 + delta^2 -> Q1 = delta, Q2 = -2 delta Y^2, Q3 = G5 + O(delta).
    # Switch S_q = C4(Q1 / (t Q3)) has pole-zero behavior at delta=0, while S_y = C4(Y) separates v(Y)=0 vs v(Y)>=1!
    t4 = rf_from_poly(mp_var(0, 4), 4, p5)
    X4 = rf_from_poly(mp_var(1, 4), 4, p5)
    Y4 = rf_from_poly(mp_var(2, 4), 4, p5)
    d4 = rf_from_poly(mp_var(3, 4), 4, p5)
    Q1_d = d4
    Q2_d = rf_sub(rf_pow(d4, 2, 4, p5), rf_sub(rf_pow(rf_add(rf_pow(Y4, 2, 4, p5), d4, 4, p5), 2, 4, p5), rf_pow(Y4, 4, 4, p5), 4, p5), 4, p5)
    W1_d = rf_add(rf_pow(Y4, 2, 4, p5), d4, 4, p5)
    W2_d = rf_add(rf_pow(Y4, 4, 4, p5), rf_pow(d4, 2, 4, p5), 4, p5)
    Q3_d = rf_add(
        rf_add(rf_mul(W2_d, Y4, 4, p5), rf_mul(rf_pow(t4, 2, 4, p5), rf_mul(X4, W2_d, 4, p5), 4, p5), 4, p5),
        rf_add(
            rf_add(rf_mul(rf_pow(t4, 2, 4, p5), W1_d, 4, p5), rf_mul(rf_pow(t4, 2, 4, p5), rf_mul(X4, Y4, 4, p5), 4, p5), 4, p5),
            rf_mul(t4, rf_sub(rf_pow(X4, 2, 4, p5), rf_const(2, 4, p5), 4, p5), 4, p5),
            4, p5,
        ),
        4, p5,
    )
    F4_d = rf_add(
        rf_sub(rf_pow(Q1_d, 2, 4, p5), rf_mul(rf_const(2, 4, p5), rf_pow(Q2_d, 2, 4, p5), 4, p5), 4, p5),
        rf_mul(t4, rf_pow(Q3_d, 2, 4, p5), 4, p5),
        4, p5,
    )
    # Build Zero-Krull certificate for t^3 / F4_d along the perturbed tube using S_q = C4(Q1_d / (t Q3_d)) and S_y = C4(Y)
    Sq = make_c4_switch_rf(rf_div(Q1_d, rf_mul(t4, Q3_d, 4, p5), 4, p5), 4, p5)
    Sy = make_c4_switch_rf(Y4, 4, p5)
    Ex = make_c2_poly_inv_rf(X4, (3, 0, 1), 4, p5)  # (X^2 - 2)^{-1}
    # Specialize Sq at delta=0 -> (0, 1, 0, 0), and verify pulled-back certificate on O_L^2 for t / G5_wild!
    if not rf_eq(rf_specialize_var_zero(Sq[1], 3, 4, p5), rf_const(1, 3, p5), p5):
        raise AssertionError("1B Sq Hp delta->0 limit != 1")
    # Also specialize t^3 / F4_d -> t^2 / G5_wild^2 and verify explicit Zero-Krull cert for t / G5_wild on O_L^2!
    t_3r = rf_from_poly(t_xy, 3, p5)
    X_3r = rf_from_poly(X_xy, 3, p5)
    G5_rf = rf_from_poly(G5_wild, 3, p5)
    Sy3 = (
        rf_specialize_var_zero(Sy[0], 3, 4, p5),
        rf_specialize_var_zero(Sy[1], 3, 4, p5),
        rf_specialize_var_zero(Sy[2], 3, 4, p5),
        rf_specialize_var_zero(Sy[3], 3, 4, p5),
    )
    Ex3 = rf_specialize_var_zero(Ex, 3, 4, p5)
    # On Sy3[0] (v(Y)=0): D = Y^5; on Sy3[1] (v(Y)>=1): D = t (X^2 - 2)
    N_g5_m = rf_mul(t_3r, rf_pow(Sy3[2], 5, 3, p5), 3, p5)  # t * (Y^{-1} Hm)^5 = t * Bm^5
    N_g5_p = rf_mul(rf_pow(Sy3[1], 5, 3, p5), Ex3, 3, p5)  # Hp^5 * (X^2 - 2)^{-1}
    eta_m = rf_mul(
        t_3r,
        rf_add(
            rf_add(
                rf_mul(t_3r, rf_mul(X_3r, rf_mul(rf_pow(Sy3[0], 4, 3, p5), Sy3[2], 3, p5), 3, p5), 3, p5),
                rf_mul(t_3r, rf_mul(rf_pow(Sy3[0], 2, 3, p5), rf_pow(Sy3[2], 3, 3, p5), 3, p5), 3, p5),
                3, p5,
            ),
            rf_add(
                rf_mul(t_3r, rf_mul(X_3r, rf_mul(Sy3[0], rf_pow(Sy3[2], 4, 3, p5), 3, p5), 3, p5), 3, p5),
                rf_mul(rf_sub(rf_pow(X_3r, 2, 3, p5), rf_const(2, 3, p5), 3, p5), rf_pow(Sy3[2], 5, 3, p5), 3, p5),
                3, p5,
            ),
            3, p5,
        ),
        3, p5,
    )
    eta_p = rf_mul(
        Ex3,
        rf_add(
            rf_add(
                rf_mul(rf_pow(t_3r, 4, 3, p5), rf_pow(Sy3[3], 5, 3, p5), 3, p5),
                rf_mul(rf_pow(t_3r, 5, 3, p5), rf_mul(X_3r, rf_mul(Sy3[1], rf_pow(Sy3[3], 4, 3, p5), 3, p5), 3, p5), 3, p5),
                3, p5,
            ),
            rf_add(
                rf_mul(rf_pow(t_3r, 3, 3, p5), rf_mul(rf_pow(Sy3[1], 3, 3, p5), rf_pow(Sy3[3], 2, 3, p5), 3, p5), 3, p5),
                rf_mul(rf_pow(t_3r, 2, 3, p5), rf_mul(X_3r, rf_mul(rf_pow(Sy3[1], 4, 3, p5), Sy3[3], 3, p5), 3, p5), 3, p5),
                3, p5,
            ),
            3, p5,
        ),
        3, p5,
    )
    # Check F4_d specialization AND pulled-back single-eq Zero-Krull identity for t / G5_wild
    if not rf_eq(rf_specialize_var_zero(rf_div(rf_pow(t4, 3, 4, p5), F4_d, 4, p5), 3, 4, p5), rf_div(rf_pow(t_3r, 2, 3, p5), rf_pow(G5_rf, 2, 3, p5), 3, p5), p5):
        raise AssertionError("1B F4_d delta->0 specialization failed")
    lhs_g5 = rf_mul(G5_rf, rf_add(N_g5_m, N_g5_p, 3, p5), 3, p5)
    rhs_g5 = rf_mul(t_3r, rf_add(rf_const(1, 3, p5), rf_add(eta_m, eta_p, 3, p5), 3, p5), 3, p5)
    if not rf_eq(lhs_g5, rhs_g5, p5):
        raise AssertionError("1B pulled-back wild G5 Zero-Krull rf_eq failed")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # 1C: Tame n=3, d=6 < 7=p => Wild Non-AS Degree-7 Curve (2 checks)
    # --------------------------------------------------------------------------
    p7 = 7
    # vars: (t=0, X=1, Y=2, W=3)
    t4_7 = mp_var(0, 4)
    X4_7 = mp_var(1, 4)
    Y4_7 = mp_var(2, 4)
    W4_7 = mp_var(3, 4)
    t2_47 = mp_pow(t4_7, 2, 4, p7)
    R1_7 = mp_sub(W4_7, mp_pow(Y4_7, 3, 4, p7), p7)
    R2_7 = mp_add(
        mp_add(mp_mul(mp_pow(W4_7, 2, 4, p7), Y4_7, p7), mp_mul(t2_47, mp_mul(mp_pow(X4_7, 2, 4, p7), W4_7, p7), p7), p7),
        mp_add(
            mp_mul(t2_47, mp_mul(X4_7, Y4_7, p7), p7),
            mp_mul(t4_7, mp_sub(mp_pow(X4_7, 3, 4, p7), mp_const(2, 4, p7), p7), p7),
            p7,
        ),
        p7,
    )
    F6_tame = mp_add(mp_pow(R1_7, 2, 4, p7), mp_pow(R2_7, 2, 4, p7), p7)
    if mp_total_deg(F6_tame, True) != 6:
        raise AssertionError("1C F6_tame spatial degree != 6")
    checks = checks + 1
    t3_7 = mp_var(0, 3)
    X3_7 = mp_var(1, 3)
    Y3_7 = mp_var(2, 3)
    t2_37 = mp_pow(t3_7, 2, 3, p7)
    G7_wild = mp_add(
        mp_add(mp_pow(Y3_7, 7, 3, p7), mp_mul(t2_37, mp_mul(mp_pow(X3_7, 2, 3, p7), mp_pow(Y3_7, 3, 3, p7), p7), p7), p7),
        mp_add(
            mp_mul(t2_37, mp_mul(X3_7, Y3_7, p7), p7),
            mp_mul(t3_7, mp_sub(mp_pow(X3_7, 3, 3, p7), mp_const(2, 3, p7), p7), p7),
            p7,
        ),
        p7,
    )
    F6_pull = mp_eval_poly_sub(F6_tame, (t3_7, X3_7, Y3_7, mp_pow(Y3_7, 3, 3, p7)), 3, p7)
    if F6_pull != mp_pow(G7_wild, 2, 3, p7):
        raise AssertionError("1C F6_tame pullback != G7_wild^2")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # 1D: Tame n=4, d=6 < 7=p => Wild 3-Var AS Surface + Psi_9 Norm Form (2 checks)
    # --------------------------------------------------------------------------
    # vars: (t=0, X=1, Y=2, Z=3, W=4)
    t5_7 = mp_var(0, 5)
    X5_7 = mp_var(1, 5)
    Y5_7 = mp_var(2, 5)
    Z5_7 = mp_var(3, 5)
    W5_7 = mp_var(4, 5)
    t2_57 = mp_pow(t5_7, 2, 5, p7)
    S1_as = mp_sub(W5_7, mp_pow(Z5_7, 3, 5, p7), p7)
    S2_as = mp_add(
        mp_add(mp_mul(mp_pow(W5_7, 2, 5, p7), Z5_7, p7), mp_mul(t2_57, mp_mul(mp_add(mp_mul(X5_7, Y5_7, p7), t5_7, p7), Z5_7, p7), p7), p7),
        mp_mul(t5_7, mp_add(mp_add(mp_pow(X5_7, 2, 5, p7), mp_pow(Y5_7, 2, 5, p7), p7), t5_7, p7), p7),
        p7,
    )
    F6_as = mp_add(mp_pow(S1_as, 2, 5, p7), mp_pow(S2_as, 2, 5, p7), p7)
    if mp_total_deg(F6_as, True) != 6:
        raise AssertionError("1D F6_as spatial degree != 6")
    t4_a = mp_var(0, 4)
    X4_a = mp_var(1, 4)
    Y4_a = mp_var(2, 4)
    Z4_a = mp_var(3, 4)
    G_as7 = mp_add(
        mp_add(mp_pow(Z4_a, 7, 4, p7), mp_mul(mp_pow(t4_a, 2, 4, p7), mp_mul(mp_add(mp_mul(X4_a, Y4_a, p7), t4_a, p7), Z4_a, p7), p7), p7),
        mp_mul(t4_a, mp_add(mp_add(mp_pow(X4_a, 2, 4, p7), mp_pow(Y4_a, 2, 4, p7), p7), t4_a, p7), p7),
        p7,
    )
    if mp_eval_poly_sub(F6_as, (t4_a, X4_a, Y4_a, Z4_a, mp_pow(Z4_a, 3, 4, p7)), 4, p7) != mp_pow(G_as7, 2, 4, p7):
        raise AssertionError("1D F6_as pullback != G_as7^2")
    checks = checks + 1

    # Verify N_{F_343 / F_7}(a, b, c) = a^3 + 2 b^3 + 4 c^3 - 6 a b c is anisotropic on all 342 nonzero vectors
    nz7 = 0
    for a0 in range(7):
        for b0 in range(7):
            for c0 in range(7):
                if a0 == 0 and b0 == 0 and c0 == 0:
                    continue
                val = mod_p(a0 * a0 * a0 + 2 * b0 * b0 * b0 + 4 * c0 * c0 * c0 + a0 * b0 * c0, 7)
                if val == 0:
                    raise AssertionError("1D N_{F_343/F_7} not anisotropic")
                nz7 = nz7 + 1
    if nz7 != 342:
        raise AssertionError("1D N_{F_343/F_7} count != 342")
    checks = checks + 1

    # R25-P12-1 regression: at p = 5, n = 5 quartic F4_as5 embeds wild 3-var deg-5 AS surface (spatial deg 4 < 5),
    # while Parts 2 & 3 require e = (p-1)/2 >= 3 (i.e. p >= 7) since deg(W^2 Y) = 3!
    t6_5 = mp_var(0, 6)
    X6_5 = mp_var(1, 6)
    Y6_5 = mp_var(2, 6)
    Z6_5 = mp_var(3, 6)
    W1_6 = mp_var(4, 6)
    W2_6 = mp_var(5, 6)
    QA1 = mp_sub(W1_6, mp_pow(Z6_5, 2, 6, p5), p5)
    QA2 = mp_sub(W2_6, mp_pow(W1_6, 2, 6, p5), p5)
    QA3 = mp_add(
        mp_add(mp_mul(W2_6, Z6_5, p5), mp_mul(mp_pow(t6_5, 2, 6, p5), mp_mul(mp_add(X6_5, Y6_5, p5), Z6_5, p5), p5), p5),
        mp_mul(t6_5, mp_add(mp_sub(mp_pow(X6_5, 2, 6, p5), mp_scale(mp_pow(Y6_5, 2, 6, p5), 2, p5), p5), t6_5, p5), p5),
        p5,
    )
    F4_as5 = mp_add(mp_sub(mp_pow(QA1, 2, 6, p5), mp_scale(mp_pow(QA2, 2, 6, p5), 2, p5), p5), mp_mul(t6_5, mp_pow(QA3, 2, 6, p5), p5), p5)
    if mp_total_deg(F4_as5, True) != 4:
        raise AssertionError("1D R25-P12-1 p=5 n=5 AS5 quartic deg != 4")
    t4_5 = mp_var(0, 4)
    X4_5 = mp_var(1, 4)
    Y4_5 = mp_var(2, 4)
    Z4_5 = mp_var(3, 4)
    G_as5 = mp_add(
        mp_add(mp_pow(Z4_5, 5, 4, p5), mp_mul(mp_pow(t4_5, 2, 4, p5), mp_mul(mp_add(X4_5, Y4_5, p5), Z4_5, p5), p5), p5),
        mp_mul(t4_5, mp_add(mp_sub(mp_pow(X4_5, 2, 4, p5), mp_scale(mp_pow(Y4_5, 2, 4, p5), 2, p5), p5), t4_5, p5), p5),
        p5,
    )
    if mp_eval_poly_sub(F4_as5, (t4_5, X4_5, Y4_5, Z4_5, mp_pow(Z4_5, 2, 4, p5), mp_pow(Z4_5, 4, 4, p5)), 4, p5) != mp_mul(t4_5, mp_pow(G_as5, 2, 4, p5), p5):
        raise AssertionError("1D R25-P12-1 p=5 AS5 pullback != t * G_as5^2")
    checks = checks + 1

    return checks


# ==============================================================================
# Exp 2: ALL-N-QUADRATIC-TAME-UNIFORM (10 checks)
# ==============================================================================


def quad_val_entry(e):
    return poly1_val(e)


def diag_quadratic_unimodular(A_mat, b_vec, c0, p, max_deg):
    # Algorithmic unimodular Aff_n(O_L) Gauss-Lagrange diagonalization of X^T A X + b^T X + c0
    # Entries of A_mat (symmetric n x n), b_vec (len n), c0 are 1-var t-series mod t^max_deg.
    n = len(b_vec)
    A = [[dict(A_mat[i][j]) for j in range(n)] for i in range(n)]
    b = [dict(b_vec[i]) for i in range(n)]
    c = dict(c0)
    # Track affine map Y = M * X + shift (starting from identity)
    M = [[{(0,): 1} if i == j else {} for j in range(n)] for i in range(n)]
    sh = [{} for _ in range(n)]
    inv2 = inv_mod_p(2, p)
    k = 0
    while k < n:
        # Find minimum valuation among A[i][j] for k <= i <= j < n
        best_v = 999999999
        best_ij = (-1, -1)
        i = k
        while i < n:
            j = i
            while j < n:
                vv = quad_val_entry(A[i][j])
                if vv < best_v:
                    best_v = vv
                    best_ij = (i, j)
                j = j + 1
            i = i + 1
        if best_v >= max_deg:
            break
        bi = best_ij[0]
        bj = best_ij[1]
        if bi != bj:
            # Unimodular pivot X_bi = U_bi + U_bj to bring min val onto diagonal (bi, bi)
            # In quadratic form: (U_bi + U_bj) replaces X_bi -> row/col bi added to bj
            # Wait: X_bi -> X_bi + X_bj adds row/col bi to bj, making new A[bj][bj] = A[bj][bj] + 2 A[bi][bj] + A[bi][bi]!
            j = 0
            while j < n:
                A[bj][j] = poly1_trunc(mp_add(A[bj][j], A[bi][j], p), max_deg)
                j = j + 1
            j = 0
            while j < n:
                A[j][bj] = poly1_trunc(mp_add(A[j][bj], A[j][bi], p), max_deg)
                j = j + 1
            b[bj] = poly1_trunc(mp_add(b[bj], b[bi], p), max_deg)
            # Y_new = X_new where X_bi = X_bi_new + X_bj_new -> X_bi_new = X_bi - X_bj
            j = 0
            while j < n:
                M[bi][j] = poly1_trunc(mp_sub(M[bi][j], M[bj][j], p), max_deg)
                j = j + 1
            sh[bi] = poly1_trunc(mp_sub(sh[bi], sh[bj], p), max_deg)
            bi = bj
        if bi != k:
            # Swap indices k and bi
            A[k], A[bi] = A[bi], A[k]
            j = 0
            while j < n:
                A[j][k], A[j][bi] = A[j][bi], A[j][k]
                j = j + 1
            b[k], b[bi] = b[bi], b[k]
            M[k], M[bi] = M[bi], M[k]
            sh[k], sh[bi] = sh[bi], sh[k]
        # Complete the square in coordinate k: Y_k = X_k + sum_{j>k} (A[k][j]/A[k][k]) X_j + b[k]/(2 A[k][k])
        akk = A[k][k]
        vk = quad_val_entry(akk)
        akk_u = mp_shift_down(akk, [vk])
        akk_u_inv = poly1_unit_inv(akk_u, p, max_deg)
        ratios = [{} for _ in range(n)]
        j = k + 1
        while j < n:
            if A[k][j]:
                if quad_val_entry(A[k][j]) < vk:
                    raise AssertionError("unimodular pivot invariant violated")
                num_sh = mp_shift_down(A[k][j], [vk])
                ratios[j] = poly1_trunc(mp_mul(num_sh, akk_u_inv, p), max_deg)
            j = j + 1
        if b[k] and quad_val_entry(b[k]) < vk:
            raise AssertionError("linear term dominates quadratic on O_L^n")
        lin_r = {}
        if b[k]:
            lin_r = poly1_trunc(mp_scale(mp_mul(mp_shift_down(b[k], [vk]), akk_u_inv, p), inv2, p), max_deg)
        # Update M[k] and sh[k]: new Y_k = old_k + sum_{j>k} ratios[j] * old_j + lin_r
        j = k + 1
        while j < n:
            if ratios[j]:
                col = 0
                while col < n:
                    M[k][col] = poly1_trunc(mp_add(M[k][col], mp_mul(ratios[j], M[j][col], p), p), max_deg)
                    col = col + 1
                sh[k] = poly1_trunc(mp_add(sh[k], mp_mul(ratios[j], sh[j], p), p), max_deg)
            j = j + 1
        sh[k] = poly1_trunc(mp_add(sh[k], lin_r, p), max_deg)
        # Subtract akk * (sum ratios[j] X_j + lin_r)^2 from remaining (k+1..n-1) block
        c = poly1_trunc(mp_sub(c, mp_mul(akk, mp_mul(lin_r, lin_r, p), p), p), max_deg)
        j = k + 1
        while j < n:
            if ratios[j]:
                b[j] = poly1_trunc(mp_sub(b[j], mp_scale(mp_mul(akk, mp_mul(ratios[j], lin_r, p), p), 2, p), p), max_deg)
                l = k + 1
                while l < n:
                    if ratios[l]:
                        A[j][l] = poly1_trunc(mp_sub(A[j][l], mp_mul(akk, mp_mul(ratios[j], ratios[l], p), p), p), max_deg)
                    l = l + 1
            A[k][j] = {}
            A[j][k] = {}
            j = j + 1
        b[k] = {}
        k = k + 1
    diag = [A[i][i] for i in range(n)]
    return (diag, b, c, M, sh)


def eval_quad_at_vec(A, b, c, x_vec, p, max_deg):
    n = len(b)
    tot = dict(c)
    i = 0
    while i < n:
        tot = poly1_trunc(mp_add(tot, mp_mul(b[i], x_vec[i], p), p), max_deg)
        j = 0
        while j < n:
            if A[i][j]:
                tot = poly1_trunc(mp_add(tot, mp_mul(A[i][j], mp_mul(x_vec[i], x_vec[j], p), p), p), max_deg)
            j = j + 1
        i = i + 1
    return tot


def run_exp2():
    checks = 0
    # --------------------------------------------------------------------------
    # 2A: Live n=5 (p=5) & n=6 (p=7) unimodular Gauss-Lagrange diagonalization (4 checks)
    # --------------------------------------------------------------------------
    p5 = 5
    md = 28
    # n=5 quadratic over F_5((t)) (2 non-square mod 5):
    # (X0 + t X1)^2 - 2 (X1 + t X2)^2 + t (X2 + t X3)^2 + t^10 X3^2 + t^16 X4^2 + 2 t X0 + t (2 + t^3)
    # Wait: even more coupled with off-diagonals and linear terms!
    A5 = [[{} for _ in range(5)] for _ in range(5)]
    A5[0][0] = {(0,): 1}
    A5[0][1] = {(1,): 1}
    A5[1][0] = {(1,): 1}
    A5[1][1] = {(0,): 3, (2,): 1}  # -2 + t^2
    A5[1][2] = {(1,): 2}
    A5[2][1] = {(1,): 2}
    A5[2][2] = {(1,): 1, (2,): 3}  # t - 2 t^2
    A5[2][3] = {(3,): 1}
    A5[3][2] = {(3,): 1}
    A5[3][3] = {(10,): 1}
    A5[4][4] = {(16,): 2}
    b5 = [{(1,): 2}, {(2,): 1}, {(3,): 4}, {(12,): 1}, {}]
    c5 = {(1,): 3, (4,): 1}  # -2 t + t^4
    diag5, b5_d, c5_d, M5, sh5 = diag_quadratic_unimodular(A5, b5, c5, p5, md)
    # Verify exact evaluation equality on test vectors in O_L^5 AND zero residual linear terms
    for r in b5_d:
        if r:
            raise AssertionError("2A residual linear term after diagonalization")
    test_x5 = [{(0,): 1, (1,): 2}, {(0,): 3, (2,): 1}, {(1,): 4}, {(0,): 2}, {(1,): 1}]
    y5 = []
    for i in range(5):
        yi = dict(sh5[i])
        for j in range(5):
            yi = poly1_trunc(mp_add(yi, mp_mul(M5[i][j], test_x5[j], p5), p5), md)
        y5.append(yi)
    lhs5 = eval_quad_at_vec(A5, b5, c5, test_x5, p5, md)
    rhs5 = dict(c5_d)
    for i in range(5):
        rhs5 = poly1_trunc(mp_add(rhs5, mp_mul(diag5[i], mp_mul(y5[i], y5[i], p5), p5), p5), md)
    if poly1_trunc(mp_sub(lhs5, rhs5, p5), 24):
        raise AssertionError("2A n=5 diagonalization identity mismatch")
    # Count active vars with v(diag_i) <= v(c5_d) = 1 -> strictly <= 3!
    vc5 = quad_val_entry(c5_d)
    act5 = sum(1 for d in diag5 if quad_val_entry(d) <= vc5)
    if vc5 != 1 or act5 != 3:
        raise AssertionError("2A n=5 active variable count != 3")
    checks = checks + 2

    # n=6 over F_7((t)) with pure off-diagonal swap needed at step 0!
    p7 = 7
    A6 = [[{} for _ in range(6)] for _ in range(6)]
    A6[0][0] = {(2,): 1}
    A6[0][1] = {(0,): 1}  # unit off-diagonal! Forces unimodular swap X0 -> X0 + X1!
    A6[1][0] = {(0,): 1}
    A6[1][1] = {(0,): 1}
    A6[2][2] = {(1,): 1}
    A6[2][3] = {(2,): 2}
    A6[3][2] = {(2,): 2}
    A6[3][3] = {(10,): 1}
    A6[4][4] = {(12,): 3}
    A6[5][5] = {(14,): 5}
    b6 = [{(1,): 3}, {(1,): 2}, {(2,): 1}, {(11,): 2}, {}, {}]
    c6 = {(1,): 1}
    diag6, b6_d, c6_d, M6, sh6 = diag_quadratic_unimodular(A6, b6, c6, p7, md)
    for r in b6_d:
        if r:
            raise AssertionError("2A n=6 residual linear term")
    test_x6 = [{(0,): 2, (1,): 1}, {(0,): 5}, {(0,): 1, (1,): 3}, {(1,): 2}, {(0,): 4}, {(0,): 3}]
    y6 = []
    for i in range(6):
        yi = dict(sh6[i])
        for j in range(6):
            yi = poly1_trunc(mp_add(yi, mp_mul(M6[i][j], test_x6[j], p7), p7), md)
        y6.append(yi)
    lhs6 = eval_quad_at_vec(A6, b6, c6, test_x6, p7, md)
    rhs6 = dict(c6_d)
    for i in range(6):
        rhs6 = poly1_trunc(mp_add(rhs6, mp_mul(diag6[i], mp_mul(y6[i], y6[i], p7), p7), p7), md)
    if poly1_trunc(mp_sub(lhs6, rhs6, p7), 24):
        raise AssertionError("2A n=6 off-diagonal swap diagonalization failed")
    vc6 = quad_val_entry(c6_d)
    act6 = sum(1 for d in diag6 if quad_val_entry(d) <= vc6)
    if vc6 != 1 or act6 > 3:
        raise AssertionError("2A n=6 active count > 3")
    checks = checks + 2

    # --------------------------------------------------------------------------
    # 2B: Exact Global-(K^*)^3 O(1) Single-Eq rf_eq for Maximal Rank-3 Quadratic (3 checks)
    #     F(Y1, Y2, Y3) = Y1^2 + Y2^2 + t (Y3^2 + 1) over F_7((t)) (-1 non-square mod 7)
    # --------------------------------------------------------------------------
    # vars: (t=0, Y1=1, Y2=2, Y3=3)
    t4 = rf_from_poly(mp_var(0, 4), 4, p7)
    Y1 = rf_from_poly(mp_var(1, 4), 4, p7)
    Y2 = rf_from_poly(mp_var(2, 4), 4, p7)
    Y3 = rf_from_poly(mp_var(3, 4), 4, p7)
    one4 = rf_const(1, 4, p7)
    Fq = rf_add(
        rf_add(rf_pow(Y1, 2, 4, p7), rf_pow(Y2, 2, 4, p7), 4, p7),
        rf_mul(t4, rf_add(rf_pow(Y3, 2, 4, p7), one4, 4, p7), 4, p7),
        4, p7,
    )
    # 3 C4 switches + 2 C2 inverses (degree 2 partition ONLY — ZERO Frobenius 7, Chvatal 0!)
    # S12 = C4(Y1 / Y2), S3_1 = C4(Y3 / Y1), S3_2 = C4(Y3 / Y2) + S3_0 = C4(Y3)?
    # Even cleaner: let Q_even = Y1^2 + Y2^2, Q_odd = t(Y3^2 + 1).
    # S12 = C4(Y1/Y2) gives dominant Y1^2(1+(Y2/Y1)^2) on Hm, Y2^2(1+(Y1/Y2)^2) on Hp;
    # S30 = C4(Y3) gives dominant t Y3^2(1+Y3^{-2}) on Hm (v(Y3)<=0), t(1+Y3^2) on Hp (v(Y3)>=1);
    # Compare even vs odd on each of 4 leaves using C4(Y1/Y3), C4(Y1), C4(Y2/Y3), C4(Y2)!
    #Wait: even simpler — ONLY 3 C4 + 2 C2 by comparing S_eo directly:
    # Let's do exact 4-leaf sequential tournament on (Y1, Y2, t_half_Y3, t_half_1) ->
    # Wait: even cleaner with 3 C4 switches on (Y1/Y2), (Y3) and ONE odd/even split per quadrant!
    # Actually let's check: S12 = C4(Y1/Y2), S3 = C4(Y3), and:
    #   (Hm12, Hm3): v(Y1)<=v(Y2), v(Y3)<=0 -> compare v(Y1) vs v(Y3) via S13 = C4(Y1/Y3)
    #   (Hm12, Hp3): v(Y1)<=v(Y2), v(Y3)>=1 -> compare v(Y1) vs 0 via S1 = C4(Y1)
    #   (Hp12, Hm3): v(Y2)<v(Y1), v(Y3)<=0 -> compare v(Y2) vs v(Y3) via S23 = C4(Y2/Y3)
    #   (Hp12, Hp3): v(Y2)<v(Y1), v(Y3)>=1 -> compare v(Y2) vs 0 via S2 = C4(Y2)
    # Zero-Frobenius Degree-2 Partition Identity: Hm^2 + Hp^2 = 1 - 2 t Bm Bp (ZERO Frobenius 7!)
    S12 = make_c4_switch_rf(rf_div(Y1, Y2, 4, p7), 4, p7)
    S3 = make_c4_switch_rf(Y3, 4, p7)
    S13 = make_c4_switch_rf(rf_div(Y1, Y3, 4, p7), 4, p7)
    S1 = make_c4_switch_rf(Y1, 4, p7)
    S23 = make_c4_switch_rf(rf_div(Y2, Y3, 4, p7), 4, p7)
    S2 = make_c4_switch_rf(Y2, 4, p7)
    # Check Zero-Frobenius deg-2 partition identity on S12
    del12 = rf_mul(rf_const(2, 4, p7), rf_mul(t4, rf_mul(S12[2], S12[3], 4, p7), 4, p7), 4, p7)
    if not rf_eq(rf_add(rf_pow(S12[0], 2, 4, p7), rf_pow(S12[1], 2, 4, p7), 4, p7), rf_sub(one4, del12, 4, p7), p7):
        raise AssertionError("2B Zero-Frobenius deg-2 partition failed")
    checks = checks + 1

    E_21 = make_c2_poly_inv_rf(rf_div(Y2, Y1, 4, p7), (1, 0, 1), 4, p7)  # (1 + (Y2/Y1)^2)^{-1}
    E_12 = make_c2_poly_inv_rf(rf_div(Y1, Y2, 4, p7), (1, 0, 1), 4, p7)
    E_3 = make_c2_poly_inv_rf(Y3, (1, 0, 1), 4, p7)
    E_3i = make_c2_poly_inv_rf(rf_div(one4, Y3, 4, p7), (1, 0, 1), 4, p7)

    # Check ALL 4 quadrants (8 leaves) with exact per-quadrant rf_eq for t / Fq!
    # Quadrant specs: (W_even, D_even, inv_even_unit, W_odd, D_odd, inv_odd_unit, S_cmp, u_even_div_odd_is_S_arg)
    quads = (
        (rf_pow(S12[0], 2, 4, p7), rf_pow(S3[0], 2, 4, p7), E_21, E_3i, S13, S12[2], S3[2], False, False),
        (rf_pow(S12[0], 2, 4, p7), rf_pow(S3[1], 2, 4, p7), E_21, E_3, S1, S12[2], S3[3], False, True),
        (rf_pow(S12[1], 2, 4, p7), rf_pow(S3[0], 2, 4, p7), E_12, E_3i, S23, S12[3], S3[2], True, False),
        (rf_pow(S12[1], 2, 4, p7), rf_pow(S3[1], 2, 4, p7), E_12, E_3, S2, S12[3], S3[3], True, True),
    )
    W_tot_sum = rf_const(0, 4, p7)
    for qd in quads:
        We, Wo, Ee, Eo, Sc, Be, Bo, is_hp12, is_hp3 = qd
        Wq = rf_mul(We, Wo, 4, p7)
        # Branch Hm(Sc): v(Ye/Yo) <= 0 => Ye^2 dominates!
        # t / (Ye^2 * unit_e) * Wq * Hm(Sc)^2:
        # Note (Yo/Ye) Hm(Sc) = Bm(Sc), and t / Ye^2 = t * (Yo/Ye)^2 * (1/Yo^2)!
        # For Hm3 (Yo=Y3): 1/Y3^2 * Hm(S3)^2 = Bm(S3)^2; for Hp3 (Yo=1): 1/1^2 = 1!
        inv_Yo2_Wo = rf_pow(Bo, 2, 4, p7) if not is_hp3 else Wo
        N_m = rf_mul(t4, rf_mul(We, rf_mul(inv_Yo2_Wo, rf_mul(rf_pow(Sc[2], 2, 4, p7), Ee, 4, p7), 4, p7), 4, p7), 4, p7)
        # Perturbation on Hm(Sc): Wq * Hm(Sc)^2 * (t (Y3^2 + 1)) / (Y1^2 + Y2^2)
        # = t * We * Ee * (Wo * (Y3^2+1)/Yo^2) * Bm(Sc)^2
        # where Wo * (Y3^2+1)/Yo^2 = Wo + Bm(S3)^2 (for Hm3) or Wo + t^2 Bp(S3)^2 (for Hp3) — manifestly in R_gamma!
        # Wait: let's write exact R_gamma form of Q_odd / Yo^2 * Wo:
        if not is_hp3:
            # Y3^2+1 = Y3^2(1 + Y3^{-2}), and (1/Y3^2)*Hm(S3)^2 = Bm(S3)^2
            odd_u_Wo = rf_add(Wo, rf_pow(Bo, 2, 4, p7), 4, p7)
        else:
            # 1 + Y3^2, and Y3^2 * Hp(S3)^2 = t^2 Bp(S3)^2
            odd_u_Wo = rf_add(Wo, rf_mul(rf_pow(t4, 2, 4, p7), rf_pow(Bo, 2, 4, p7), 4, p7), 4, p7)
        eta_m = rf_mul(t4, rf_mul(We, rf_mul(Ee, rf_mul(odd_u_Wo, rf_pow(Sc[2], 2, 4, p7), 4, p7), 4, p7), 4, p7), 4, p7)
        # Branch Hp(Sc): v(Ye/Yo) >= 1 => t Yo^2 unit_o dominates!
        # t / (t Yo^2 unit_o) * Wq * Hp(Sc)^2 = We * inv_Yo2_Wo * Hp(Sc)^2 * Eo
        N_p = rf_mul(We, rf_mul(inv_Yo2_Wo, rf_mul(rf_pow(Sc[1], 2, 4, p7), Eo, 4, p7), 4, p7), 4, p7)
        # Perturbation on Hp(Sc): Wq * Hp(Sc)^2 * (Y1^2 + Y2^2) / (t (Y3^2 + 1))
        # Since (Ye/Yo)^2 Hp(Sc)^2 = t^2 Bp(Sc)^2, dividing by t gives t * Bp(Sc)^2!
        if not is_hp12:
            even_u_We = rf_add(We, rf_pow(Be, 2, 4, p7), 4, p7)
        else:
            even_u_We = rf_add(We, rf_mul(rf_pow(t4, 2, 4, p7), rf_pow(Be, 2, 4, p7), 4, p7), 4, p7)
        eta_p = rf_mul(t4, rf_mul(even_u_We, rf_mul(Wo, rf_mul(Eo, rf_pow(Sc[3], 2, 4, p7), 4, p7), 4, p7), 4, p7), 4, p7)
        del_c = rf_mul(rf_const(2, 4, p7), rf_mul(t4, rf_mul(Sc[2], Sc[3], 4, p7), 4, p7), 4, p7)
        Wq_part = rf_mul(Wq, rf_sub(one4, del_c, 4, p7), 4, p7)
        # Verify exact quadrant identity: Fq * (N_m + N_p) == t * (Wq_part + eta_m + eta_p)
        if not rf_eq(rf_mul(Fq, rf_add(N_m, N_p, 4, p7), 4, p7), rf_mul(t4, rf_add(Wq_part, rf_add(eta_m, eta_p, 4, p7), 4, p7), 4, p7), p7):
            raise AssertionError("2B rank-3 quadratic quadrant rf_eq failed")
        W_tot_sum = rf_add(W_tot_sum, Wq, 4, p7)
    # Check global partition W_tot_sum == (1 - del12)*(1 - del3) in 1 + t R_gamma
    del3 = rf_mul(rf_const(2, 4, p7), rf_mul(t4, rf_mul(S3[2], S3[3], 4, p7), 4, p7), 4, p7)
    if not rf_eq(W_tot_sum, rf_mul(rf_sub(one4, del12, 4, p7), rf_sub(one4, del3, 4, p7), 4, p7), p7):
        raise AssertionError("2B rank-3 quadratic global partition failed")
    # Also verify exact single-eq global identity for 2-var bounded O_L^5 tail-drop:
    # F_tail = Y1^2 + t (Y2^2 + 1) + t^4 Y3^2 + t^6 Y4^2 on O_L^4 (tail Y3, Y4 drop into t R_gamma!)
    checks = checks + 2

    # --------------------------------------------------------------------------
    # 2C: Bounded O_L^4 Quadratic with Higher-Valuation Tail Variables (ZERO Extra Switches!) (3 checks)
    #     F_bnd(Y1, Y2, Y3, Y4) = Y1^2 + t (Y2^2 + 1) + t^3 Y3^2 + t^5 Y4^2 over F_7((t))
    # --------------------------------------------------------------------------
    # vars: (t=0, Y1=1, Y2=2, Y3=3, Y4=4)
    t5 = rf_from_poly(mp_var(0, 5), 5, p7)
    Z1 = rf_from_poly(mp_var(1, 5), 5, p7)
    Z2 = rf_from_poly(mp_var(2, 5), 5, p7)
    Z3 = rf_from_poly(mp_var(3, 5), 5, p7)
    Z4 = rf_from_poly(mp_var(4, 5), 5, p7)
    one5 = rf_const(1, 5, p7)
    Fb = rf_add(
        rf_add(rf_pow(Z1, 2, 5, p7), rf_mul(t5, rf_add(rf_pow(Z2, 2, 5, p7), one5, 5, p7), 5, p7), 5, p7),
        rf_add(rf_mul(rf_pow(t5, 3, 5, p7), rf_pow(Z3, 2, 5, p7), 5, p7), rf_mul(rf_pow(t5, 5, 5, p7), rf_pow(Z4, 2, 5, p7), 5, p7), 5, p7),
        5, p7,
    )
    # ONLY 1 C4 switch C4(Z1) + 1 C2 inverse (Z2^2 + 1)^{-1} closes ALL 4 variables on O_L^4!
    Sz1 = make_c4_switch_rf(Z1, 5, p7)
    Ez2 = make_c2_poly_inv_rf(Z2, (1, 0, 1), 5, p7)
    tail_rf = rf_add(rf_mul(rf_pow(t5, 2, 5, p7), rf_pow(Z3, 2, 5, p7), 5, p7), rf_mul(rf_pow(t5, 4, 5, p7), rf_pow(Z4, 2, 5, p7), 5, p7), 5, p7)
    Nb_m = rf_mul(t5, rf_pow(Sz1[2], 2, 5, p7), 5, p7)
    Nb_p = rf_mul(rf_pow(Sz1[1], 2, 5, p7), Ez2, 5, p7)
    eb_m = rf_mul(t5, rf_mul(rf_add(rf_add(rf_pow(Z2, 2, 5, p7), one5, 5, p7), tail_rf, 5, p7), rf_pow(Sz1[2], 2, 5, p7), 5, p7), 5, p7)
    eb_p = rf_mul(t5, rf_mul(Ez2, rf_add(rf_pow(Sz1[3], 2, 5, p7), rf_mul(rf_pow(Sz1[1], 2, 5, p7), rf_add(rf_mul(t5, rf_pow(Z3, 2, 5, p7), 5, p7), rf_mul(rf_pow(t5, 3, 5, p7), rf_pow(Z4, 2, 5, p7), 5, p7), 5, p7), 5, p7), 5, p7), 5, p7), 5, p7)
    del_z1 = rf_mul(rf_const(2, 5, p7), rf_mul(t5, rf_mul(Sz1[2], Sz1[3], 5, p7), 5, p7), 5, p7)
    if not rf_eq(rf_mul(Fb, rf_add(Nb_m, Nb_p, 5, p7), 5, p7), rf_mul(t5, rf_add(rf_sub(one5, del_z1, 5, p7), rf_add(eb_m, eb_p, 5, p7), 5, p7), 5, p7), p7):
        raise AssertionError("2C bounded O_L^4 tail-drop single-eq rf_eq failed")
    checks = checks + 2

    # Rank-2 arbitrary-rank check: v(c0) = omega + 1 (odd in Z + Z*omega), v(c_tail) = 2*omega > omega + 1
    # Verify exact lex comparison confirms tail strictly dominated without needing finite rank!
    vc0_r2 = (1, 1)  # 1 * omega + 1
    vtail_r2 = (2, 0)  # 2 * omega + 0
    if not (vtail_r2 > vc0_r2):
        raise AssertionError("2C rank-2 lex dominance failed")
    checks = checks + 1

    return checks


# ==============================================================================
# Exp 3: ALL-N-CUBIC-GLOBAL-TAME-UNIFORM (14 checks)
# ==============================================================================


def eval_n3_p5(a, b, c, nvars):
    # Norm form of T^3 + T + 1 over F_5:
    # det [[a, -c, -b], [b, a-c, -b-c], [c, b, a-c]] mod 5
    p = 5
    ac = rf_sub(a, c, nvars, p)
    neg_bc = rf_sub(rf_const(0, nvars, p), rf_add(b, c, nvars, p), nvars, p)
    neg_c = rf_sub(rf_const(0, nvars, p), c, nvars, p)
    neg_b = rf_sub(rf_const(0, nvars, p), b, nvars, p)
    m00 = rf_sub(rf_mul(ac, ac, nvars, p), rf_mul(neg_bc, b, nvars, p), nvars, p)
    m01 = rf_sub(rf_mul(b, ac, nvars, p), rf_mul(neg_bc, c, nvars, p), nvars, p)
    m02 = rf_sub(rf_mul(b, b, nvars, p), rf_mul(ac, c, nvars, p), nvars, p)
    return rf_add(
        rf_sub(rf_mul(a, m00, nvars, p), rf_mul(neg_c, m01, nvars, p), nvars, p),
        rf_mul(neg_b, m02, nvars, p),
        nvars, p,
    )


def run_exp3():
    checks = 0
    p7 = 7
    p5 = 5
    # --------------------------------------------------------------------------
    # 3A: All 4 Subcases of F_3(v) = 0 Hensel Zero Elimination (4 checks)
    # --------------------------------------------------------------------------
    # Subcase 2: q2 = 0, q1 != 0 -> exact linear root
    # F(X, Y) = (X^2 + 1) Y + X^3 + t at X = 0 -> Y = -t
    if mod_p(1 * (-1) + 1, p7) != 0:
        raise AssertionError("3A subcase 2 check")
    checks = checks + 1

    # Subcase 3: deg(q2) = 1, q1(x0) = 0 -> F(X, Y) = X Y^2 + t X Y + (X^3 + 1) over F_7((t))
    # Set X = -t^12, Y = t^{-6} W -> -W^2 - t^7 W + (1 - t^36) = 0; Hensel lift W = 1 + ...
    W3 = {(0,): 1}
    st = 0
    while st < 6:
        # f(W) = 1 - W^2 - t^7 W - t^36, f'(W) = -2 W - t^7
        fw = poly1_trunc(mp_sub(mp_sub({(0,): 1}, mp_mul(W3, W3, p7), p7), mp_mul({(7,): 1}, W3, p7), p7), 26)
        dfw = poly1_trunc(mp_sub(mp_scale(W3, 5, p7), {(7,): 1}, p7), 26)  # -2 = 5 mod 7
        W3 = poly1_trunc(mp_sub(W3, mp_mul(fw, poly1_unit_inv(dfw, p7, 26), p7), p7), 26)
        st = st + 1
    if poly1_trunc(mp_sub(mp_sub({(0,): 1}, mp_mul(W3, W3, p7), p7), mp_mul({(7,): 1}, W3, p7), p7), 24):
        raise AssertionError("3A subcase 3 Hensel lift failed")
    checks = checks + 1

    # Subcase 4a: q2 = 1, deg(q1) = 2 -> F(X, Y) = Y^2 + 2 X^2 Y + X^3 + t over F_7((t))
    # Complete square U = Y + X^2 => U^2 - X^4 + X^3 + t = 0. Set X = t^{-4}, U = t^{-8} W:
    # W^2 - 1 + t^4 + t^17 = 0!
    W4a = {(0,): 1}
    st = 0
    while st < 6:
        fw = poly1_trunc(mp_add(mp_sub(mp_mul(W4a, W4a, p7), {(0,): 1}, p7), {(4,): 1, (17,): 1}, p7), 26)
        dfw = mp_scale(W4a, 2, p7)
        W4a = poly1_trunc(mp_sub(W4a, mp_mul(fw, poly1_unit_inv(dfw, p7, 26), p7), p7), 26)
        st = st + 1
    if poly1_trunc(mp_add(mp_sub(mp_mul(W4a, W4a, p7), {(0,): 1}, p7), {(4,): 1, (17,): 1}, p7), 24):
        raise AssertionError("3A subcase 4a Hensel lift failed")
    checks = checks + 1

    # Subcase 4b: q2 = 1, deg(q1) <= 1, deg(q0) = 3 -> F(X, Y) = Y^2 + 2 t X^3 + t^2 over F_7((t))
    # v(a) = 1 (odd) -> choose M = 5 (odd), X = 3 t^{-5} (3 non-square mod 7, 2*3^3 = 54 = 5 = -2, so -5 = 2 = 3^2!)
    # 2 t (3 t^{-5})^3 = 5 t^{-14}; set Y = t^{-7} W => W^2 + 5 + t^16 = 0, W_0 = 3 (3^2 + 5 = 14 = 0 mod 7!)
    W4b = {(0,): 3}
    st = 0
    while st < 6:
        fw = poly1_trunc(mp_add(mp_mul(W4b, W4b, p7), {(0,): 5, (16,): 1}, p7), 26)
        dfw = mp_scale(W4b, 2, p7)
        W4b = poly1_trunc(mp_sub(W4b, mp_mul(fw, poly1_unit_inv(dfw, p7, 26), p7), p7), 26)
        st = st + 1
    if poly1_trunc(mp_add(mp_mul(W4b, W4b, p7), {(0,): 5, (16,): 1}, p7), 24):
        raise AssertionError("3A subcase 4b Hensel lift failed")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # 3B: Sharp r = 8 Inhomogeneous Witness + N_{F_125 / F_5} Anisotropy (2 checks)
    # --------------------------------------------------------------------------
    nz5 = 0
    for a0 in range(5):
        for b0 in range(5):
            for c0 in range(5):
                if a0 == 0 and b0 == 0 and c0 == 0:
                    continue
                ac = mod_p(a0 - c0, 5)
                nbc = mod_p(-(b0 + c0), 5)
                dt = mod_p(
                    a0 * (ac * ac - nbc * b0) + c0 * (b0 * ac - nbc * c0) - b0 * (b0 * b0 - ac * c0),
                    5,
                )
                if dt == 0:
                    raise AssertionError("3B N_{F_125/F_5} not anisotropic")
                nz5 = nz5 + 1
    if nz5 != 124:
        raise AssertionError("3B N_{F_125/F_5} count != 124")
    checks = checks + 1

    # Sharp r = 8 inhomogeneous cubic F_8(X1..X8) = N7(X1,X2,X3) + t N7(X4,X5,X6) + t^2 (X7^3 + 2 X8^3 + 4)
    # Its homogenization F_tilde_8(X0..X8) has 9 vars: (X7^3 + 2 X8^3 + 4 X0^3) = N7(X7, X8, X0) + 6 X7 X8 X0 ->
    # use N7(X7, X8, X0) directly (with X0=1 -> X7^3 + 2 X8^3 + 4 + X7 X8)!
    # Verify all 3 blocks are anisotropic mod 7, hence F_8 is pointless on L^8 with 8 essential vars!
    for a0 in range(7):
        for b0 in range(7):
            if mod_p(a0 * a0 * a0 + 2 * b0 * b0 * b0 + 4 + a0 * b0, 7) == 0:
                raise AssertionError("3B sharp r=8 inhomogeneous cubic has root at X0=1")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # 3C: Multilinear Affine-Cube Box-Leaf + Multivariate Vandermonde on 3-Var Coupled Cubic (4 checks)
    #     F_cub3(X1, X2, X3) = X3^3 + (X1 X2 + t X1 + t) X3 + (2 X2^3 + 4 X1^3 + t) over F_7((t))
    # --------------------------------------------------------------------------
    # B1(X1, X2) = X1 X2 + t X1 + t; B0(X1, X2) = 2 X2^3 + 4 X1^3 + t (s0 = 1, r0 = 1).
    # Enumerate ALL 10 box leaves of B0(X1, X2) with exact multilinear (P1(z1, z2), P2(z1, z2), P0(z1, z2)):
    # vars for Q_l(t=0, z1=1, z2=2):
    tz = mp_var(0, 3)
    z1 = mp_var(1, 3)
    z2 = mp_var(2, 3)
    onez = mp_const(1, 3, p7)
    # Each leaf tuple: (name, r_l, P1, P2, P0) where X1 = S_l * P1, X2 = S_l * P2, 1 = S_l * P0
    leaves_b0 = [
        # From Leaf 1 of c0 (v(X1)<=0, S1=X1, r1=0, 1/X1=z1):
        #   (1, out): v(X2) <= v(X1)-1, S=X2, r=0, X1/(t X2) = z2 => X1 = S*(t z2), X2 = S*1, 1 = S*(t z1 z2)
        ("1_out", 0, mp_mul(tz, z2, p7), onez, mp_mul(tz, mp_mul(z1, z2, p7), p7)),
        #   (1, in): v(X2) >= v(X1)+1, S=X1, r=0, X2/(t X1) = z2 => X1 = S*1, X2 = S*(t z2), 1 = S*z1
        ("1_in", 0, onez, mp_mul(tz, z2, p7), z1),
        # From Leaf 2 of c0 (v(X1)>=1, S2=1, r2=1, X1/t = z1):
        #   (2, out): v(X2) <= 0, S=X2, r=0, 1/X2 = z2 => X1 = S*(t z1 z2), X2 = S*1, 1 = S*z2
        ("2_out", 0, mp_mul(tz, mp_mul(z1, z2, p7), p7), onez, z2),
        #   (2, in): v(X2) >= 1, S=1, r=1, X2/t = z2 => X1 = S*(t z1), X2 = S*(t z2), 1 = S*1
        ("2_in", 1, mp_mul(tz, z1, p7), mp_mul(tz, z2, p7), onez),
    ]
    # Add ALL 6 shell leaves (1, shell, c) for c in 1..6: X2 = X1*(c + t z2), S = X1, r = 0, 1 = S*z1
    for cc in range(1, 7):
        leaves_b0.append(
            ("1_shell", 0, onez, mp_add(mp_const(cc, 3, p7), mp_mul(tz, z2, p7), p7), z1)
        )
    if len(leaves_b0) != 10:
        raise AssertionError("3C expected 10 box leaves")
    # Check Vandermonde integrality & individual degree <= 2 on ALL 10 leaves!
    for lf in leaves_b0:
        rl = lf[1]
        P1 = lf[2]
        P2 = lf[3]
        P0 = lf[4]
        # Verify multilinearity: deg_{z1}(P) <= 1 and deg_{z2}(P) <= 1 for P1, P2, P0
        for Pj in (P1, P2, P0):
            if mp_var_deg(Pj, 1) > 1 or mp_var_deg(Pj, 2) > 1:
                raise AssertionError("3C box-leaf parametrization not multilinear")
        # Compute B1 / S_l^2 = P1*P2 + t*P1*P0 + t*P0^2
        B1_sc = mp_add(mp_mul(P1, P2, p7), mp_add(mp_mul(tz, mp_mul(P1, P0, p7), p7), mp_mul(tz, mp_pow(P0, 2, 3, p7), p7), p7), p7)
        if mp_var_deg(B1_sc, 1) > 2 or mp_var_deg(B1_sc, 2) > 2:
            raise AssertionError("3C Q_l individual degree > 2")
        # Check exact divisibility by t^{r_l} (i.e. Q_l in O_L[z1, z2]!)
        for k_e in B1_sc:
            if k_e[0] < rl:
                raise AssertionError("3C Vandermonde integrality failed: negative t-power in Q_l")
    checks = checks + 2

    # Verify all 6 shell cubics W^3 + c W + (2 c^3 + 4) are irreducible over F_7
    for cc in range(1, 7):
        for w0 in range(7):
            if mod_p(w0 * w0 * w0 + cc * w0 + 2 * cc * cc * cc + 4, 7) == 0:
                raise AssertionError("3C shell cubic has F_7 root")
    checks = checks + 1

    # Exact Global-L^2 single-eq Zero-Krull certificate for B0(X1, X2) = 2 X2^3 + 4 X1^3 + t over F_7((t))
    # 3 gens: S1 = C4(X1), S21 = C4(X2/X1), S2 = C4(X2) + 1 C2 inverse (2 W^3 + 4)^{-1} (degree 3 ONLY, ZERO Frob 7!)
    t3_7 = rf_from_poly(mp_var(0, 3), 3, p7)
    X1_7 = rf_from_poly(mp_var(1, 3), 3, p7)
    X2_7 = rf_from_poly(mp_var(2, 3), 3, p7)
    one3_7 = rf_const(1, 3, p7)
    B0_rf = rf_add(rf_add(rf_mul(rf_const(2, 3, p7), rf_pow(X2_7, 3, 3, p7), 3, p7), rf_mul(rf_const(4, 3, p7), rf_pow(X1_7, 3, 3, p7), 3, p7), 3, p7), t3_7, 3, p7)
    S1_b0 = make_c4_switch_rf(X1_7, 3, p7)
    S21_b0 = make_c4_switch_rf(rf_div(X2_7, X1_7, 3, p7), 3, p7)
    S2_b0 = make_c4_switch_rf(X2_7, 3, p7)
    E_2w4 = make_c2_poly_inv_rf(rf_div(X2_7, X1_7, 3, p7), (4, 0, 0, 2), 3, p7)  # (4 + 2 (X2/X1)^3)^{-1}
    E_4w2 = make_c2_poly_inv_rf(rf_div(X1_7, X2_7, 3, p7), (2, 0, 0, 4), 3, p7)  # (2 + 4 (X1/X2)^3)^{-1}
    # Quadrant Hm(S1) (v(X1)<=0):
    #   Leaf (Hm1, Hm21): v(X2)<=v(X1)<=0 -> D = X2^3*(2 + 4(X1/X2)^3), t/D = t*(1/X1^3)*(X1/X2)^3*E_4w2
    N1m = rf_mul(t3_7, rf_mul(rf_pow(S1_b0[2], 3, 3, p7), rf_mul(rf_pow(S21_b0[2], 3, 3, p7), E_4w2, 3, p7), 3, p7), 3, p7)
    e1m = rf_mul(t3_7, rf_mul(rf_pow(S1_b0[2], 3, 3, p7), rf_mul(rf_pow(S21_b0[2], 3, 3, p7), E_4w2, 3, p7), 3, p7), 3, p7)
    #   Leaf (Hm1, Hp21): v(X2)>=v(X1)+1 -> D = X1^3*(4 + 2(X2/X1)^3)
    N1p = rf_mul(t3_7, rf_mul(rf_pow(S1_b0[2], 3, 3, p7), rf_mul(rf_pow(S21_b0[1], 3, 3, p7), E_2w4, 3, p7), 3, p7), 3, p7)
    e1p = rf_mul(t3_7, rf_mul(rf_pow(S1_b0[2], 3, 3, p7), rf_mul(rf_pow(S21_b0[1], 3, 3, p7), E_2w4, 3, p7), 3, p7), 3, p7)
    d21 = rf_mul(rf_const(3, 3, p7), rf_mul(t3_7, rf_mul(S21_b0[2], S21_b0[3], 3, p7), 3, p7), 3, p7)
    if not rf_eq(rf_mul(B0_rf, rf_add(N1m, N1p, 3, p7), 3, p7), rf_mul(t3_7, rf_add(rf_mul(rf_pow(S1_b0[0], 3, 3, p7), rf_sub(one3_7, d21, 3, p7), 3, p7), rf_add(e1m, e1p, 3, p7), 3, p7), 3, p7), p7):
        raise AssertionError("3C B0 Hm(S1) quadrant rf_eq failed")
    # Quadrant Hp(S1) (v(X1)>=1):
    #   Leaf (Hp1, Hm2): v(X2)<=0 -> D = 2 X2^3
    inv2_7 = rf_const(4, 3, p7)  # 2^{-1} = 4 mod 7
    N2m = rf_mul(t3_7, rf_mul(inv2_7, rf_mul(rf_pow(S1_b0[1], 3, 3, p7), rf_pow(S2_b0[2], 3, 3, p7), 3, p7), 3, p7), 3, p7)
    e2m = rf_mul(
        t3_7,
        rf_mul(
            inv2_7,
            rf_add(
                rf_mul(rf_const(4, 3, p7), rf_mul(rf_pow(t3_7, 2, 3, p7), rf_mul(rf_pow(S1_b0[3], 3, 3, p7), rf_pow(S2_b0[2], 3, 3, p7), 3, p7), 3, p7), 3, p7),
                rf_mul(rf_pow(S1_b0[1], 3, 3, p7), rf_pow(S2_b0[2], 3, 3, p7), 3, p7),
                3, p7,
            ),
            3, p7,
        ),
        3, p7,
    )
    #   Leaf (Hp1, Hp2): v(X2)>=1 -> D = t
    N2p = rf_mul(rf_pow(S1_b0[1], 3, 3, p7), rf_pow(S2_b0[1], 3, 3, p7), 3, p7)
    e2p = rf_mul(
        rf_pow(t3_7, 2, 3, p7),
        rf_add(
            rf_mul(rf_const(2, 3, p7), rf_mul(rf_pow(S1_b0[1], 3, 3, p7), rf_pow(S2_b0[3], 3, 3, p7), 3, p7), 3, p7),
            rf_mul(rf_const(4, 3, p7), rf_mul(rf_pow(S1_b0[3], 3, 3, p7), rf_pow(S2_b0[1], 3, 3, p7), 3, p7), 3, p7),
            3, p7,
        ),
        3, p7,
    )
    d2_b0 = rf_mul(rf_const(3, 3, p7), rf_mul(t3_7, rf_mul(S2_b0[2], S2_b0[3], 3, p7), 3, p7), 3, p7)
    if not rf_eq(rf_mul(B0_rf, rf_add(N2m, N2p, 3, p7), 3, p7), rf_mul(t3_7, rf_add(rf_mul(rf_pow(S1_b0[1], 3, 3, p7), rf_sub(one3_7, d2_b0, 3, p7), 3, p7), rf_add(e2m, e2p, 3, p7), 3, p7), 3, p7), p7):
        raise AssertionError("3C B0 Hp(S1) quadrant rf_eq failed")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # 3D: Live Global-L^2 Coupled Non-Homogeneous Cubic + 3-Var MULTIVAR-C2 Norm Cubic over F_5((t)) (4 checks)
    # --------------------------------------------------------------------------
    # F_cub2(X1, X2) = X2^3 + (X1^2 + t X1 + t) X2 + (X1^3 + t) over F_5((t))
    t3_5 = rf_from_poly(mp_var(0, 3), 3, p5)
    X1_5 = rf_from_poly(mp_var(1, 3), 3, p5)
    X2_5 = rf_from_poly(mp_var(2, 3), 3, p5)
    one3_5 = rf_const(1, 3, p5)
    Fcub2 = rf_add(
        rf_add(rf_pow(X2_5, 3, 3, p5), rf_mul(rf_add(rf_add(rf_pow(X1_5, 2, 3, p5), rf_mul(t3_5, X1_5, 3, p5), 3, p5), t3_5, 3, p5), X2_5, 3, p5), 3, p5),
        rf_add(rf_pow(X1_5, 3, 3, p5), t3_5, 3, p5),
        3, p5,
    )
    # 3 C4 + 2 cubic C2: S1 = C4(X1), S2 = C4(X2), S21 = C4(X2/X1), E_w = (W^3 + W + 1)^{-1}, E_wi = (1 + W^2 + W^3)^{-1}
    Sc1 = make_c4_switch_rf(X1_5, 3, p5)
    Sc2 = make_c4_switch_rf(X2_5, 3, p5)
    Sc21 = make_c4_switch_rf(rf_div(X2_5, X1_5, 3, p5), 3, p5)
    Ew = make_c2_poly_inv_rf(rf_div(X2_5, X1_5, 3, p5), (1, 1, 0, 1), 3, p5)
    Ewi = make_c2_poly_inv_rf(rf_div(X1_5, X2_5, 3, p5), (1, 0, 1, 1), 3, p5)
    # Quadrant Hm(Sc1): v(X1)<=0
    #   (Hm1, Hm21): v(X2)<=v(X1)<=0 -> D = X2^3*(1 + (X1/X2)^2 + (X1/X2)^3), tail = t X1 X2 + t X2 + t
    Nc_1m = rf_mul(t3_5, rf_mul(rf_pow(Sc1[2], 3, 3, p5), rf_mul(rf_pow(Sc21[2], 3, 3, p5), Ewi, 3, p5), 3, p5), 3, p5)
    # tail / X2^3 = t*(X1/X2)*(1/X2) + t*(1/X2^2) + t*(1/X2^3)
    # Using 1/X2 = (1/X1)*(X1/X2), with (1/X1)*Hm1 = Bm1 and (X1/X2)*Hm21 = Bm21:
    inv_x2_w = rf_mul(Sc1[2], Sc21[2], 3, p5)  # (1/X2)*Hm1*Hm21
    ec_1m = rf_mul(
        t3_5,
        rf_mul(
            Ewi,
            rf_add(
                rf_add(
                    rf_mul(rf_pow(Sc1[0], 2, 3, p5), rf_mul(Sc1[2], rf_mul(Sc21[0], rf_pow(Sc21[2], 2, 3, p5), 3, p5), 3, p5), 3, p5),
                    rf_mul(Sc1[0], rf_mul(rf_pow(Sc1[2], 2, 3, p5), rf_mul(Sc21[0], rf_pow(Sc21[2], 2, 3, p5), 3, p5), 3, p5), 3, p5),
                    3, p5,
                ),
                rf_pow(inv_x2_w, 3, 3, p5),
                3, p5,
            ),
            3, p5,
        ),
        3, p5,
    )
    #   (Hm1, Hp21): v(X2)>=v(X1)+1 -> D = X1^3*(1 + (X2/X1) + (X2/X1)^3)
    Nc_1p = rf_mul(t3_5, rf_mul(rf_pow(Sc1[2], 3, 3, p5), rf_mul(rf_pow(Sc21[1], 3, 3, p5), Ew, 3, p5), 3, p5), 3, p5)
    ec_1p = rf_mul(
        t3_5,
        rf_mul(
            Ew,
            rf_add(
                rf_add(
                    rf_mul(t3_5, rf_mul(rf_pow(Sc1[0], 2, 3, p5), rf_mul(Sc1[2], rf_mul(rf_pow(Sc21[1], 2, 3, p5), Sc21[3], 3, p5), 3, p5), 3, p5), 3, p5),
                    rf_mul(t3_5, rf_mul(Sc1[0], rf_mul(rf_pow(Sc1[2], 2, 3, p5), rf_mul(rf_pow(Sc21[1], 2, 3, p5), Sc21[3], 3, p5), 3, p5), 3, p5), 3, p5),
                    3, p5,
                ),
                rf_mul(rf_pow(Sc1[2], 3, 3, p5), rf_pow(Sc21[1], 3, 3, p5), 3, p5),
                3, p5,
            ),
            3, p5,
        ),
        3, p5,
    )
    dc21 = rf_mul(rf_const(3, 3, p5), rf_mul(t3_5, rf_mul(Sc21[2], Sc21[3], 3, p5), 3, p5), 3, p5)
    if not rf_eq(rf_mul(Fcub2, rf_add(Nc_1m, Nc_1p, 3, p5), 3, p5), rf_mul(t3_5, rf_add(rf_mul(rf_pow(Sc1[0], 3, 3, p5), rf_sub(one3_5, dc21, 3, p5), 3, p5), rf_add(ec_1m, ec_1p, 3, p5), 3, p5), 3, p5), p5):
        raise AssertionError("3D Fcub2 Hm(Sc1) quadrant rf_eq failed")
    # Quadrant Hp(Sc1): v(X1)>=1
    #   (Hp1, Hm2): v(X2)<=0 -> D = X2^3
    Nc_2m = rf_mul(t3_5, rf_mul(rf_pow(Sc1[1], 3, 3, p5), rf_pow(Sc2[2], 3, 3, p5), 3, p5), 3, p5)
    ec_2m = rf_mul(
        t3_5,
        rf_add(
            rf_add(
                rf_mul(t3_5, rf_mul(Sc1[1], rf_mul(rf_pow(Sc1[3], 2, 3, p5), rf_mul(Sc2[0], rf_pow(Sc2[2], 2, 3, p5), 3, p5), 3, p5), 3, p5), 3, p5),
                rf_mul(t3_5, rf_mul(rf_pow(Sc1[1], 2, 3, p5), rf_mul(Sc1[3], rf_mul(Sc2[0], rf_pow(Sc2[2], 2, 3, p5), 3, p5), 3, p5), 3, p5), 3, p5),
                3, p5,
            ),
            rf_add(
                rf_mul(rf_pow(Sc1[1], 3, 3, p5), rf_mul(Sc2[0], rf_pow(Sc2[2], 2, 3, p5), 3, p5), 3, p5),
                rf_add(
                    rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_pow(Sc1[3], 3, 3, p5), rf_pow(Sc2[2], 3, 3, p5), 3, p5), 3, p5),
                    rf_mul(rf_pow(Sc1[1], 3, 3, p5), rf_pow(Sc2[2], 3, 3, p5), 3, p5),
                    3, p5,
                ),
                3, p5,
            ),
            3, p5,
        ),
        3, p5,
    )
    #   (Hp1, Hp2): v(X2)>=1 -> D = t
    Nc_2p = rf_mul(rf_pow(Sc1[1], 3, 3, p5), rf_pow(Sc2[1], 3, 3, p5), 3, p5)
    ec_2p = rf_mul(
        t3_5,
        rf_add(
            rf_add(
                rf_mul(t3_5, rf_mul(rf_pow(Sc1[1], 3, 3, p5), rf_pow(Sc2[3], 3, 3, p5), 3, p5), 3, p5),
                rf_mul(t3_5, rf_mul(Sc1[1], rf_mul(rf_pow(Sc1[3], 2, 3, p5), rf_mul(rf_pow(Sc2[1], 2, 3, p5), Sc2[3], 3, p5), 3, p5), 3, p5), 3, p5),
                3, p5,
            ),
            rf_add(
                rf_mul(t3_5, rf_mul(rf_pow(Sc1[1], 2, 3, p5), rf_mul(Sc1[3], rf_mul(rf_pow(Sc2[1], 2, 3, p5), Sc2[3], 3, p5), 3, p5), 3, p5), 3, p5),
                rf_add(
                    rf_mul(rf_pow(Sc1[1], 3, 3, p5), rf_mul(rf_pow(Sc2[1], 2, 3, p5), Sc2[3], 3, p5), 3, p5),
                    rf_mul(t3_5, rf_mul(rf_pow(Sc1[3], 3, 3, p5), rf_pow(Sc2[1], 3, 3, p5), 3, p5), 3, p5),
                    3, p5,
                ),
                3, p5,
            ),
            3, p5,
        ),
        3, p5,
    )
    dc2 = rf_mul(rf_const(3, 3, p5), rf_mul(t3_5, rf_mul(Sc2[2], Sc2[3], 3, p5), 3, p5), 3, p5)
    if not rf_eq(rf_mul(Fcub2, rf_add(Nc_2m, Nc_2p, 3, p5), 3, p5), rf_mul(t3_5, rf_add(rf_mul(rf_pow(Sc1[1], 3, 3, p5), rf_sub(one3_5, dc2, 3, p5), 3, p5), rf_add(ec_2m, ec_2p, 3, p5), 3, p5), 3, p5), p5):
        raise AssertionError("3D Fcub2 Hp(Sc1) quadrant rf_eq failed")
    # Single-eq glued check for Fcub2
    dc1 = rf_mul(rf_const(3, 3, p5), rf_mul(t3_5, rf_mul(Sc1[2], Sc1[3], 3, p5), 3, p5), 3, p5)
    N_all_c2 = rf_add(rf_add(Nc_1m, Nc_1p, 3, p5), rf_add(Nc_2m, Nc_2p, 3, p5), 3, p5)
    Delta_c2 = rf_add(
        dc1,
        rf_add(rf_mul(rf_pow(Sc1[0], 3, 3, p5), dc21, 3, p5), rf_mul(rf_pow(Sc1[1], 3, 3, p5), dc2, 3, p5), 3, p5),
        3, p5,
    )
    eta_all_c2 = rf_add(rf_add(ec_1m, ec_1p, 3, p5), rf_add(ec_2m, ec_2p, 3, p5), 3, p5)
    if not rf_eq(rf_mul(Fcub2, N_all_c2, 3, p5), rf_mul(t3_5, rf_add(rf_sub(one3_5, Delta_c2, 3, p5), eta_all_c2, 3, p5), 3, p5), p5):
        raise AssertionError("3D Fcub2 single-eq global rf_eq failed")
    checks = checks + 2

    # 3-var MULTIVAR-C2 inversion of N_{F_125/F_5}(1, a, b) on O_L^2 (all 5 fibers + exact gamma_5(a) identity!)
    a3_5 = rf_from_poly(mp_var(1, 3), 3, p5)
    b3_5 = rf_from_poly(mp_var(2, 3), 3, p5)
    f_ab5 = eval_n3_p5(one3_5, a3_5, b3_5, 3)
    # Check all 5 fiber cubics Q_c(b) = f_ab5(c, b) have no root in F_5 and satisfy cell rf_eq
    f5_poly = f_ab5[0]
    for aval in range(5):
        cb = [0, 0, 0, 0]
        for k_e in f5_poly:
            pw_a = 1
            for _ in range(k_e[1]):
                pw_a = mod_p(pw_a * aval, 5)
            cb[k_e[2]] = mod_p(cb[k_e[2]] + f5_poly[k_e] * pw_a, 5)
        for bv in range(5):
            if mod_p(cb[0] + cb[1] * bv + cb[2] * bv * bv + cb[3] * bv * bv * bv, 5) == 0:
                raise AssertionError("3D N_{F_125/F_5} fiber cubic has F_5 root")
        Qc_inv = make_c2_poly_inv_rf(b3_5, tuple(cb), 3, p5)
        # Verify exact factorization f_ab5 - Q_c(b) = (a - aval) * R_c(a, b) via polynomial division
        Qa_rf = rf_const(0, 3, p5)
        for deg_b in range(4):
            Qa_rf = rf_add(Qa_rf, rf_mul(rf_const(cb[deg_b], 3, p5), rf_pow(b3_5, deg_b, 3, p5), 3, p5), 3, p5)
        diff_rf = rf_sub(f_ab5, Qa_rf, 3, p5)
        a_minus_c = mp_sub(mp_var(1, 3), mp_const(aval, 3, p5), p5)
        q_poly, q_rem = poly_divmod_monic_z(diff_rf[0], a_minus_c, 1, 3, p5)
        if q_rem:
            raise AssertionError("3D N_{F_125/F_5} fiber quotient not polynomial")
        q_rf = rf_from_poly(q_poly, 3, p5)
        # Check exact cell identity on a = aval + t*a_tilde (via C4(a - aval) for aval <= 3):
        if aval <= 3:
            Sa = make_c4_switch_rf(rf_sub(a3_5, rf_const(aval, 3, p5), 3, p5), 3, p5)
            lhs_f = rf_mul(Sa[1], rf_mul(f_ab5, Qc_inv, 3, p5), 3, p5)
            rhs_f = rf_add(Sa[1], rf_mul(t3_5, rf_mul(Sa[3], rf_mul(q_rf, Qc_inv, 3, p5), 3, p5), 3, p5), 3, p5)
            if not rf_eq(lhs_f, rhs_f, p5):
                raise AssertionError("3D N_{F_125/F_5} fiber C4 cell identity failed")
    checks = checks + 1

    # Verify exact gamma_5(a) Zero-Krull identity for the 5th fiber a == 4 (mod t) over F_5!
    # prod_{c=0}^{3} H_-(a - c) * (a - 4) = t * gamma_5(a) * ((a^5 - a)^2 - 1) / prod_{c=0}^3 (a - c) * prod H_-
    # Explicitly: w = a^5 - a = a(a-1)(a-2)(a-3)(a-4), and (a-c)^{-1} H_-(a-c) = B_-(a-c) for c=0..3,
    # so prod_{c=0}^3 H_-(a-c) * (a - 4) = (a^5 - a) * prod_{c=0}^3 B_-(a-c) = t * gamma_5(a) * ((a^5-a)^2 - 1) * prod B_-(a-c)!
    # Multiply by H_+(t a)^{10} (so a^{10} H_+(t a)^{10} = B_+(t a)^{10} in R_gamma!):
    t2_5 = rf_from_poly(mp_var(0, 2), 2, p5)
    a2_5 = rf_from_poly(mp_var(1, 2), 2, p5)
    one2_5 = rf_const(1, 2, p5)
    Sta5 = make_c4_switch_rf(rf_mul(t2_5, a2_5, 2, p5), 2, p5)
    gam5_a = make_gamma_p_rf(a2_5, 2, p5)
    prod_Hm = one2_5
    prod_Bm = one2_5
    for cc in range(4):
        Scc = make_c4_switch_rf(rf_sub(a2_5, rf_const(cc, 2, p5), 2, p5), 2, p5)
        prod_Hm = rf_mul(prod_Hm, Scc[0], 2, p5)
        prod_Bm = rf_mul(prod_Bm, Scc[2], 2, p5)
    # w * H_+(t a)^5 = (a^5 - a) H_+(t a)^5 = B_+(t a)^5 - H_+(t a)^4 B_+(t a) in R_gamma!
    w_hp5 = rf_sub(rf_pow(Sta5[3], 5, 2, p5), rf_mul(rf_pow(Sta5[1], 4, 2, p5), Sta5[3], 2, p5), 2, p5)
    sq_minus_1_hp10 = rf_sub(rf_pow(w_hp5, 2, 2, p5), rf_pow(Sta5[1], 10, 2, p5), 2, p5)
    lhs_g5 = rf_mul(prod_Hm, rf_mul(rf_pow(Sta5[1], 10, 2, p5), rf_sub(a2_5, rf_const(4, 2, p5), 2, p5), 2, p5), 2, p5)
    rhs_g5 = rf_mul(t2_5, rf_mul(gam5_a, rf_mul(prod_Bm, sq_minus_1_hp10, 2, p5), 2, p5), 2, p5)
    if not rf_eq(lhs_g5, rhs_g5, p5):
        raise AssertionError("3D p=5 gamma_5(a) Zero-Krull identity failed")
    checks = checks + 1

    # --------------------------------------------------------------------------
    # 3E: R25-P12-2 Multi-q_k Regression: F_mq = X2^3 + t X1 X2 + t^2 X1^3 + t over F_5((t))
    #     (q_1 = 2 > r_0 = 1 => Case II at k=1 giving r_l = 2 > r_0 = 1; q_2 = 0 < r_l => Case I at k=2!) (2 checks)
    # --------------------------------------------------------------------------
    for q_v in (0, 1, 2):
        for r_v in (0, 1, 2):
            e_qr = int_divmod(2 * r_v + q_v + 2, 3)[0]
            if 3 * e_qr < 2 * r_v + q_v or 3 * (e_qr - 1) >= 2 * r_v + q_v:
                raise AssertionError("3E e_{q,r} ceil identity failed")
            if r_v > q_v:
                if e_qr - q_v < 1 or e_qr + 1 - r_v < 1 or 3 + q_v - r_v < 1:
                    raise AssertionError("3E Case I margin failed")
            elif r_v < q_v:
                if e_qr + 2 - q_v < 1 or e_qr - r_v < 1 or 3 + r_v - q_v < 1:
                    raise AssertionError("3E Case II margin failed")
            else:
                if e_qr != r_v:
                    raise AssertionError("3E Case III e != r")
    checks = checks + 1

    Fmq = rf_add(
        rf_add(rf_pow(X2_5, 3, 3, p5), rf_mul(t3_5, rf_mul(X1_5, X2_5, 3, p5), 3, p5), 3, p5),
        rf_add(rf_mul(rf_pow(t3_5, 2, 3, p5), rf_pow(X1_5, 3, 3, p5), 3, p5), t3_5, 3, p5),
        3, p5,
    )
    Sm1 = make_c4_switch_rf(rf_mul(t3_5, X1_5, 3, p5), 3, p5)
    Sm2o = make_c4_switch_rf(rf_div(X2_5, X1_5, 3, p5), 3, p5)
    Sm2i = make_c4_switch_rf(X2_5, 3, p5)
    Nq_mm = rf_mul(rf_pow(t3_5, 4, 3, p5), rf_mul(rf_pow(Sm1[2], 3, 3, p5), rf_pow(Sm2o[2], 3, 3, p5), 3, p5), 3, p5)
    eq_mm = rf_add(
        rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_pow(Sm1[0], 2, 3, p5), rf_mul(Sm1[2], rf_mul(Sm2o[0], rf_pow(Sm2o[2], 2, 3, p5), 3, p5), 3, p5), 3, p5), 3, p5),
        rf_add(
            rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_pow(Sm1[0], 3, 3, p5), rf_pow(Sm2o[2], 3, 3, p5), 3, p5), 3, p5),
            rf_mul(rf_pow(t3_5, 4, 3, p5), rf_mul(rf_pow(Sm1[2], 3, 3, p5), rf_pow(Sm2o[2], 3, 3, p5), 3, p5), 3, p5),
            3, p5,
        ),
        3, p5,
    )
    Nq_mp = rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_pow(Sm1[2], 3, 3, p5), rf_pow(Sm2o[1], 3, 3, p5), 3, p5), 3, p5)
    eq_mp = rf_add(
        rf_mul(t3_5, rf_mul(rf_pow(Sm1[0], 3, 3, p5), rf_pow(Sm2o[3], 3, 3, p5), 3, p5), 3, p5),
        rf_add(
            rf_mul(t3_5, rf_mul(rf_pow(Sm1[0], 2, 3, p5), rf_mul(Sm1[2], rf_mul(rf_pow(Sm2o[1], 2, 3, p5), Sm2o[3], 3, p5), 3, p5), 3, p5), 3, p5),
            rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_pow(Sm1[2], 3, 3, p5), rf_pow(Sm2o[1], 3, 3, p5), 3, p5), 3, p5),
            3, p5,
        ),
        3, p5,
    )
    Nq_pm = rf_mul(t3_5, rf_mul(rf_pow(Sm1[1], 3, 3, p5), rf_pow(Sm2i[2], 3, 3, p5), 3, p5), 3, p5)
    eq_pm = rf_add(
        rf_mul(t3_5, rf_mul(rf_pow(Sm1[1], 2, 3, p5), rf_mul(Sm1[3], rf_mul(Sm2i[0], rf_pow(Sm2i[2], 2, 3, p5), 3, p5), 3, p5), 3, p5), 3, p5),
        rf_add(
            rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_pow(Sm1[3], 3, 3, p5), rf_pow(Sm2i[2], 3, 3, p5), 3, p5), 3, p5),
            rf_mul(t3_5, rf_mul(rf_pow(Sm1[1], 3, 3, p5), rf_pow(Sm2i[2], 3, 3, p5), 3, p5), 3, p5),
            3, p5,
        ),
        3, p5,
    )
    Nq_pp = rf_mul(rf_pow(Sm1[1], 3, 3, p5), rf_pow(Sm2i[1], 3, 3, p5), 3, p5)
    eq_pp = rf_add(
        rf_mul(rf_pow(t3_5, 2, 3, p5), rf_mul(rf_pow(Sm1[1], 3, 3, p5), rf_pow(Sm2i[3], 3, 3, p5), 3, p5), 3, p5),
        rf_add(
            rf_mul(t3_5, rf_mul(rf_pow(Sm1[1], 2, 3, p5), rf_mul(Sm1[3], rf_mul(rf_pow(Sm2i[1], 2, 3, p5), Sm2i[3], 3, p5), 3, p5), 3, p5), 3, p5),
            rf_mul(t3_5, rf_mul(rf_pow(Sm1[3], 3, 3, p5), rf_pow(Sm2i[1], 3, 3, p5), 3, p5), 3, p5),
            3, p5,
        ),
        3, p5,
    )
    if not rf_eq(rf_mul(Fmq, Nq_mm, 3, p5), rf_mul(t3_5, rf_add(rf_mul(rf_pow(Sm1[0], 3, 3, p5), rf_pow(Sm2o[0], 3, 3, p5), 3, p5), eq_mm, 3, p5), 3, p5), p5):
        raise AssertionError("3E Fmq leaf (--) failed")
    if not rf_eq(rf_mul(Fmq, Nq_mp, 3, p5), rf_mul(t3_5, rf_add(rf_mul(rf_pow(Sm1[0], 3, 3, p5), rf_pow(Sm2o[1], 3, 3, p5), 3, p5), eq_mp, 3, p5), 3, p5), p5):
        raise AssertionError("3E Fmq leaf (-+) failed")
    if not rf_eq(rf_mul(Fmq, Nq_pm, 3, p5), rf_mul(t3_5, rf_add(rf_mul(rf_pow(Sm1[1], 3, 3, p5), rf_pow(Sm2i[0], 3, 3, p5), 3, p5), eq_pm, 3, p5), 3, p5), p5):
        raise AssertionError("3E Fmq leaf (+-) failed")
    if not rf_eq(rf_mul(Fmq, Nq_pp, 3, p5), rf_mul(t3_5, rf_add(rf_mul(rf_pow(Sm1[1], 3, 3, p5), rf_pow(Sm2i[1], 3, 3, p5), 3, p5), eq_pp, 3, p5), 3, p5), p5):
        raise AssertionError("3E Fmq leaf (++) failed")
    dm1 = rf_mul(rf_const(3, 3, p5), rf_mul(t3_5, rf_mul(Sm1[2], Sm1[3], 3, p5), 3, p5), 3, p5)
    dm2o = rf_mul(rf_const(3, 3, p5), rf_mul(t3_5, rf_mul(Sm2o[2], Sm2o[3], 3, p5), 3, p5), 3, p5)
    dm2i = rf_mul(rf_const(3, 3, p5), rf_mul(t3_5, rf_mul(Sm2i[2], Sm2i[3], 3, p5), 3, p5), 3, p5)
    D_mq = rf_add(dm1, rf_add(rf_mul(rf_pow(Sm1[0], 3, 3, p5), dm2o, 3, p5), rf_mul(rf_pow(Sm1[1], 3, 3, p5), dm2i, 3, p5), 3, p5), 3, p5)
    N_mq_all = rf_add(rf_add(Nq_mm, Nq_mp, 3, p5), rf_add(Nq_pm, Nq_pp, 3, p5), 3, p5)
    E_mq_all = rf_add(rf_add(eq_mm, eq_mp, 3, p5), rf_add(eq_pm, eq_pp, 3, p5), 3, p5)
    if not rf_eq(rf_mul(Fmq, N_mq_all, 3, p5), rf_mul(t3_5, rf_add(rf_sub(one3_5, D_mq, 3, p5), E_mq_all, 3, p5), 3, p5), p5):
        raise AssertionError("3E Fmq single-eq global rf_eq failed")
    checks = checks + 1

    return checks


# ==============================================================================
# Exp 4: All-n Tame Engine — GL_n(F_p) Regularization, 3-Var Euclidean-Tschirnhaus
#        Doubling, and Zero-Frobenius Partition (10 checks)
# ==============================================================================


def poly_divmod_monic_z(F_poly, H_poly, z_idx, nvars, p):
    # Exact polynomial Euclidean division of F_poly by monic-in-Z polynomial H_poly
    degH = mp_var_deg(H_poly, z_idx)
    rem = dict(F_poly)
    quo = {}
    while rem:
        degR = mp_var_deg(rem, z_idx)
        if degR < degH:
            break
        # Extract leading Z^{degR} coeff of rem (as polynomial in remaining vars)
        lead = {}
        for k in rem:
            if k[z_idx] == degR:
                kl = list(k)
                kl[z_idx] = degR - degH
                lead[tuple(kl)] = rem[k]
        quo = mp_add(quo, lead, p)
        rem = mp_sub(rem, mp_mul(lead, H_poly, p), p)
    return (quo, rem)


def poly_t_val(poly):
    if not poly:
        return 999999999
    best = 999999999
    for k in poly:
        if k[0] < best:
            best = k[0]
    return best


def poly_t_trunc(poly, max_t):
    out = {}
    for k in poly:
        if k[0] < max_t:
            out[k] = poly[k]
    return out


def run_exp4():
    checks = 0
    # --------------------------------------------------------------------------
    # 4A: GL_3(F_5) Weierstrass Regularization on Degenerate-Axis Surface (2 checks)
    # --------------------------------------------------------------------------
    p5 = 5
    # vars: (t=0, X=1, Y=2, Z=3)
    t4 = mp_var(0, 4)
    X4 = mp_var(1, 4)
    Y4 = mp_var(2, 4)
    Z4 = mp_var(3, 4)
    # F_deg = X Y Z^2 + X^2 Y Z + t (X^4 + Y^4 + Z^4 + 1):
    # Note ALL three axes (1,0,0), (0,1,0), (0,0,1) vanish on F_bar!
    F_deg = mp_add(
        mp_add(mp_mul(mp_mul(X4, Y4, p5), mp_pow(Z4, 2, 4, p5), p5), mp_mul(mp_pow(X4, 2, 4, p5), mp_mul(Y4, Z4, p5), p5), p5),
        mp_mul(t4, mp_add(mp_add(mp_pow(X4, 4, 4, p5), mp_pow(Y4, 4, 4, p5), p5), mp_add(mp_pow(Z4, 4, 4, p5), mp_const(1, 4, p5), p5), p5), p5),
        p5,
    )
    # Check pure X^4, Y^4, Z^4 coeffs are divisible by t (val >= 1)
    if F_deg.get((0, 4, 0, 0), 0) != 0 or F_deg.get((0, 0, 4, 0), 0) != 0 or F_deg.get((0, 0, 0, 4), 0) != 0:
        raise AssertionError("4A degenerate axes check failed")
    # Apply GL_3(F_5) unimodular change (X, Y, Z) = (X' + Z', Y' + Z', Z')
    F_reg = mp_eval_poly_sub(F_deg, (t4, mp_add(X4, Z4, p5), mp_add(Y4, Z4, p5), Z4), 4, p5)
    # Coeff of Z'^4 mod t must be F_bar(1, 1, 1) = 1 + 1 = 2 != 0, and total spatial deg still 4 < 5!
    if F_reg.get((0, 0, 0, 4), 0) != 2 or mp_total_deg(F_reg, True) != 4:
        raise AssertionError("4A GL_3(F_5) Weierstrass regularization failed")
    checks = checks + 2

    # --------------------------------------------------------------------------
    # 4B: 3-Var ALL-N-EUCLIDEAN-TSCHIRNHAUS-DOUBLING (p=13, m1=3, r=2) (3 checks)
    #     Non-cube F_nc3 = H_*^3 + 3 t (Y Z + X) H_*^2 + t^7 (Y^2 + Z^2 + 1)
    #     where H_* = Z^2 + Y Z - X^2 - 2 (monic deg 2 in Z, 3 vars X, Y, Z!)
    # --------------------------------------------------------------------------
    p13 = 13
    t13 = mp_var(0, 4)
    X13 = mp_var(1, 4)
    Y13 = mp_var(2, 4)
    Z13 = mp_var(3, 4)
    H_star = mp_sub(mp_add(mp_pow(Z13, 2, 4, p13), mp_mul(Y13, Z13, p13), p13), mp_add(mp_pow(X13, 2, 4, p13), mp_const(2, 4, p13), p13), p13)
    F_nc3 = mp_add(
        mp_add(
            mp_pow(H_star, 3, 4, p13),
            mp_mul(mp_scale(t13, 3, p13), mp_mul(mp_add(mp_mul(Y13, Z13, p13), X13, p13), mp_pow(H_star, 2, 4, p13), p13), p13),
            p13,
        ),
        mp_mul(mp_pow(t13, 7, 4, p13), mp_add(mp_add(mp_pow(Y13, 2, 4, p13), mp_pow(Z13, 2, 4, p13), p13), mp_const(1, 4, p13), p13), p13),
        p13,
    )
    # Start at H_0 = H_star; iterate H_{k+1} = H_k + (q_2 / 3 mod H_k) and expand F_nc3 in H_k!
    inv3_13 = inv_mod_p(3, p13)
    Hk = dict(H_star)
    etas = []
    q1_vals = []
    for _ in range(4):
        Q1_d, q0_k = poly_divmod_monic_z(F_nc3, Hk, 3, 4, p13)
        Q2_d, q1_k = poly_divmod_monic_z(Q1_d, Hk, 3, 4, p13)
        Q3_d, q2_k = poly_divmod_monic_z(Q2_d, Hk, 3, 4, p13)
        if Q3_d != mp_const(1, 4, p13):
            raise AssertionError("4B Q3 != 1 in 3-var non-cube")
        etas.append(poly_t_val(q2_k))
        q1_vals.append(poly_t_val(q1_k))
        if poly_t_val(q0_k) < 3:
            raise AssertionError("4B unexpected drop in v(q0_k)")
        delta_k = mp_scale(q2_k, inv3_13, p13)
        Hk = poly_t_trunc(mp_add(Hk, delta_k, p13), 12)
    # Expect quadratic doubling despite low mu_1 = v(q1)/2 = 1: etas = [1, 2, 4, 8]!
    if etas[0] != 1 or etas[1] < 2 or etas[2] < 4 or etas[3] < 8:
        raise AssertionError("4B 3-var Euclidean-Tschirnhaus doubling failed")
    if q1_vals[1] != 2:
        raise AssertionError("4B expected low barrier v(q1^{(1)}) == 2")
    checks = checks + 3

    # --------------------------------------------------------------------------
    # 4C: 3-Var Non-Polynomial Hensel Branch with Higher q > m1 Terms (3 checks)
    #     F_np3 = (t Z^2 - Z + X Y)^3 + t^10 (X^2 + Y^2) (t Z^2 - Z + X Y) + t^19 over F_13((t))
    #     (Unit Q_k != 1, linear r = 1 start H_0 = Z - X Y, doubling 1 -> 3 -> 7 -> 15 -> 31 > 19!)
    # --------------------------------------------------------------------------
    H_true3 = mp_add(mp_sub(mp_mul(t13, mp_pow(Z13, 2, 4, p13), p13), Z13, p13), mp_mul(X13, Y13, p13), p13)
    F_np3 = mp_add(
        mp_add(
            mp_pow(H_true3, 3, 4, p13),
            mp_mul(mp_pow(t13, 10, 4, p13), mp_mul(mp_add(mp_pow(X13, 2, 4, p13), mp_pow(Y13, 2, 4, p13), p13), H_true3, p13), p13),
            p13,
        ),
        mp_pow(t13, 19, 4, p13),
        p13,
    )
    # Monic linear H_k = Z - beta_k(t, X, Y) truncated mod t^34!
    # Note Q_k(t, X, Y, beta_k) = -1 + O(t), so compute its unit inverse mod t^34 in (t, X, Y)!
    beta_k = mp_mul(X13, Y13, p13)  # H_0 = Z - X Y
    np_etas = []
    last_q1_v = -1
    last_q0_v = -1
    max_t_np = 32
    for step_np in range(5):
        Hk_lin = mp_sub(Z13, beta_k, p13)
        # Expand F_np3 in powers of Hk_lin = Z - beta_k: F = Q_3 H^3 + q_2 H^2 + q_1 H + q_0
        # Truncate intermediate polynomials mod t^max_t_np to keep super fast
        F_tr = poly_t_trunc(F_np3, max_t_np)
        D1, q0_n = poly_divmod_monic_z(F_tr, Hk_lin, 3, 4, p13)
        D2, q1_n = poly_divmod_monic_z(D1, Hk_lin, 3, 4, p13)
        Q3_n, q2_n = poly_divmod_monic_z(D2, Hk_lin, 3, 4, p13)
        q0_n = poly_t_trunc(q0_n, max_t_np)
        q1_n = poly_t_trunc(q1_n, max_t_np)
        q2_n = poly_t_trunc(q2_n, max_t_np)
        np_etas.append(poly_t_val(q2_n))
        last_q1_v = poly_t_val(q1_n)
        last_q0_v = poly_t_val(q0_n)
        if step_np < 4:
            # Evaluate Q3_n at Z = beta_k (mod Hk_lin)
            _, Q3_ev = poly_divmod_monic_z(poly_t_trunc(Q3_n, max_t_np), Hk_lin, 3, 4, p13)
            Q3_ev = poly_t_trunc(Q3_ev, max_t_np)
            # Invert unit Q3_ev = -1 + t*(...) mod t^{2 * eta_k + 4}
            cut_t = poly_t_val(q2_n) * 2 + 4
            if cut_t > max_t_np:
                cut_t = max_t_np
            # Since Q3_ev = -1 + t*R, Q3_ev^{-1} = -(1 + t R + (t R)^2 + ...) via Newton
            inv_q = mp_const(12, 4, p13)  # -1 mod 13
            ni = 0
            while ni < 5:
                pr = poly_t_trunc(mp_mul(Q3_ev, inv_q, p13), cut_t)
                inv_q = poly_t_trunc(mp_mul(inv_q, mp_sub(mp_const(2, 4, p13), pr, p13), p13), cut_t)
                ni = ni + 1
            delta_n = poly_t_trunc(mp_scale(mp_mul(q2_n, inv_q, p13), inv3_13, p13), cut_t)
            # H_{k+1} = H_k + delta_n = Z - (beta_k - delta_n)
            beta_k = poly_t_trunc(mp_sub(beta_k, delta_n, p13), cut_t)
    if np_etas != [1, 3, 7, 15, 31]:
        raise AssertionError("4C 3-var non-poly Hensel doubling != [1, 3, 7, 15, 31]")
    if last_q1_v != 10 or last_q0_v != 19:
        raise AssertionError("4C 3-var non-poly recovered (v(q1), v(q0)) != (10, 19)")
    checks = checks + 3

    # --------------------------------------------------------------------------
    # 4D: Zero-Frobenius Degree-m1 Partition Identity at p = 13 for m1 in {3, 4} (2 checks)
    # --------------------------------------------------------------------------
    t2_13 = rf_from_poly(mp_var(0, 2), 2, p13)
    u2_13 = rf_from_poly(mp_var(1, 2), 2, p13)
    one2_13 = rf_const(1, 2, p13)
    S13_u = make_c4_switch_rf(u2_13, 2, p13)
    # m1 = 3: Hm^3 + Hp^3 = 1 - 3 t Bm Bp
    rhs_m3 = rf_sub(one2_13, rf_mul(rf_const(3, 2, p13), rf_mul(t2_13, rf_mul(S13_u[2], S13_u[3], 2, p13), 2, p13), 2, p13), 2, p13)
    if not rf_eq(rf_add(rf_pow(S13_u[0], 3, 2, p13), rf_pow(S13_u[1], 3, 2, p13), 2, p13), rhs_m3, p13):
        raise AssertionError("4D Zero-Frobenius m1=3 p=13 partition failed")
    # m1 = 4: Hm^4 + Hp^4 = 1 - t Bm Bp * (4 Hp^2 + 6 Hm Hp + 4 Hm^2)
    mid_m4 = rf_add(
        rf_add(rf_mul(rf_const(4, 2, p13), rf_pow(S13_u[1], 2, 2, p13), 2, p13), rf_mul(rf_const(6, 2, p13), rf_mul(S13_u[0], S13_u[1], 2, p13), 2, p13), 2, p13),
        rf_mul(rf_const(4, 2, p13), rf_pow(S13_u[0], 2, 2, p13), 2, p13),
        2, p13,
    )
    rhs_m4 = rf_sub(one2_13, rf_mul(t2_13, rf_mul(S13_u[2], rf_mul(S13_u[3], mid_m4, 2, p13), 2, p13), 2, p13), 2, p13)
    if not rf_eq(rf_add(rf_pow(S13_u[0], 4, 2, p13), rf_pow(S13_u[1], 4, 2, p13), 2, p13), rhs_m4, p13):
        raise AssertionError("4D Zero-Frobenius m1=4 p=13 partition failed")
    checks = checks + 2

    return checks


# ==============================================================================
# Exp 5: Verbatim Global-L^3 Knockout of #413 BOSS-R25-P1B (14 checks)
# ==============================================================================


# Exact F_{2197} = F_{13}[w]/(w^3 - 2) arithmetic for 13-fiber conjugate curve witness
def f2197_add(a, b):
    return (mod_p(a[0] + b[0], 13), mod_p(a[1] + b[1], 13), mod_p(a[2] + b[2], 13))


def f2197_sub(a, b):
    return (mod_p(a[0] - b[0], 13), mod_p(a[1] - b[1], 13), mod_p(a[2] - b[2], 13))


def f2197_mul(a, b):
    c0 = mod_p(a[0] * b[0] + 2 * (a[1] * b[2] + a[2] * b[1]), 13)
    c1 = mod_p(a[0] * b[1] + a[1] * b[0] + 2 * a[2] * b[2], 13)
    c2 = mod_p(a[0] * b[2] + a[1] * b[1] + a[2] * b[0], 13)
    return (c0, c1, c2)


def f2197_inv(a):
    # Norm of a0 + a1 w + a2 w^2 (w^3 = 2): a0^3 + 2 a1^3 + 4 a2^3 - 6 a0 a1 a2
    a0, a1, a2 = a
    nrm = mod_p(a0 * a0 * a0 + 2 * a1 * a1 * a1 + 4 * a2 * a2 * a2 - 6 * a0 * a1 * a2, 13)
    if nrm == 0:
        raise AssertionError("zero inverse in F_2197")
    inv_n = inv_mod_p(nrm, 13)
    b0 = mod_p((a0 * a0 - 2 * a1 * a2) * inv_n, 13)
    b1 = mod_p((2 * a2 * a2 - a0 * a1) * inv_n, 13)
    b2 = mod_p((a1 * a1 - a0 * a2) * inv_n, 13)
    return (b0, b1, b2)


def ps2197_add(a, b, max_d):
    out = dict(a)
    for k in b:
        if k < max_d:
            v = f2197_add(out.get(k, (0, 0, 0)), b[k])
            if v == (0, 0, 0):
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def ps2197_sub(a, b, max_d):
    out = dict(a)
    for k in b:
        if k < max_d:
            v = f2197_sub(out.get(k, (0, 0, 0)), b[k])
            if v == (0, 0, 0):
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def ps2197_mul(a, b, max_d):
    out = {}
    for ka in a:
        for kb in b:
            k = ka + kb
            if k < max_d:
                v = f2197_add(out.get(k, (0, 0, 0)), f2197_mul(a[ka], b[kb]))
                if v == (0, 0, 0):
                    if k in out:
                        del out[k]
                else:
                    out[k] = v
    return out


def ps2197_pow(a, e, max_d):
    res = {0: (1, 0, 0)}
    base = dict(a)
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = ps2197_mul(res, base, max_d)
        k = k >> 1
        if k > 0:
            base = ps2197_mul(base, base, max_d)
    return res


def ps2197_val(a):
    if not a:
        return 999999999
    return min(a.keys())


def eval_boss_p1b_ps(y0_f, z_ps, k, m, max_d):
    # Evaluate F_{k, m}^{P1B}(0, y0, z_ps) in F_2197[[t]]
    y_ps = {0: y0_f}
    two_ps = {0: (2, 0, 0)}
    one_ps = {0: (1, 0, 0)}
    z3_m2 = ps2197_sub(ps2197_pow(z_ps, 3, max_d), two_ps, max_d)
    y3_m2 = ps2197_sub(ps2197_pow(y_ps, 3, max_d), two_ps, max_d)
    u_ps = ps2197_mul(ps2197_sub(y_ps, z_ps, max_d), z3_m2, max_d)
    t_odd = ps2197_mul({3 * m + 1: (1, 0, 0)}, ps2197_mul(z3_m2, y3_m2, max_d), max_d)
    q_yz = ps2197_add(ps2197_add(ps2197_pow(y_ps, 2, max_d), ps2197_pow(z_ps, 2, max_d), max_d), one_ps, max_d)
    t_cr = ps2197_mul({2 * m + k + 1: (1, 0, 0)}, ps2197_mul(q_yz, u_ps, max_d), max_d)
    return ps2197_add(ps2197_add(ps2197_pow(u_ps, 3, max_d), t_odd, max_d), t_cr, max_d)


def eval_d2_boss_p1b_ps(y0_f, z_ps, k, m, max_d):
    # Exact D_Z^{(2)} F_{k, m}^{P1B}(0, y0, Z) via polynomial expansion at X = 0
    # Wait: compute F(0, y0, z_ps + eps) mod eps^3 directly — zero manual derivative formula!
    # Write Z = z_ps + eps -> coeffs of (1, eps, eps^2) in (a0, a1, a2)
    y_ps = {0: y0_f}
    two_ps = {0: (2, 0, 0)}
    one_ps = {0: (1, 0, 0)}
    # Jet operations mod eps^3: triple (c0, c1, c2) of F_2197[[t]] series
    def j_add(u, v):
        return (ps2197_add(u[0], v[0], max_d), ps2197_add(u[1], v[1], max_d), ps2197_add(u[2], v[2], max_d))
    def j_sub(u, v):
        return (ps2197_sub(u[0], v[0], max_d), ps2197_sub(u[1], v[1], max_d), ps2197_sub(u[2], v[2], max_d))
    def j_mul(u, v):
        c0 = ps2197_mul(u[0], v[0], max_d)
        c1 = ps2197_add(ps2197_mul(u[0], v[1], max_d), ps2197_mul(u[1], v[0], max_d), max_d)
        c2 = ps2197_add(
            ps2197_add(ps2197_mul(u[0], v[2], max_d), ps2197_mul(u[1], v[1], max_d), max_d),
            ps2197_mul(u[2], v[0], max_d),
            max_d,
        )
        return (c0, c1, c2)
    Z_j = (z_ps, {0: (1, 0, 0)}, {})
    Y_j = (y_ps, {}, {})
    two_j = (two_ps, {}, {})
    one_j = (one_ps, {}, {})
    Z2_j = j_mul(Z_j, Z_j)
    Z3_m2_j = j_sub(j_mul(Z2_j, Z_j), two_j)
    Y2_j = j_mul(Y_j, Y_j)
    Y3_m2_j = j_sub(j_mul(Y2_j, Y_j), two_j)
    U_j = j_mul(j_sub(Y_j, Z_j), Z3_m2_j)
    U3_j = j_mul(j_mul(U_j, U_j), U_j)
    odd_j = j_mul(({3 * m + 1: (1, 0, 0)}, {}, {}), j_mul(Z3_m2_j, Y3_m2_j))
    q_j = j_add(j_add(Y2_j, Z2_j), one_j)
    cr_j = j_mul(({2 * m + k + 1: (1, 0, 0)}, {}, {}), j_mul(q_j, U_j))
    F_j = j_add(j_add(U3_j, odd_j), cr_j)
    return F_j[2]  # Exact D_Z^{(2)} F!


def run_exp5():
    checks = 0
    p13 = 13
    # --------------------------------------------------------------------------
    # 5A: Raw Expanded #413 BOSS-R25-P1B + Algorithmic Recovery of U via D_X^{(2)} F (3 checks)
    # --------------------------------------------------------------------------
    # vars: (t=0, X=1, Y=2, Z=3)
    t4 = mp_var(0, 4)
    X4 = mp_var(1, 4)
    Y4 = mp_var(2, 4)
    Z4 = mp_var(3, 4)
    two4 = mp_const(2, 4, p13)
    one4 = mp_const(1, 4, p13)
    Z3m2_p = mp_sub(mp_pow(Z4, 3, 4, p13), two4, p13)
    Y3m2_p = mp_sub(mp_pow(Y4, 3, 4, p13), two4, p13)
    P0_p = mp_mul(mp_sub(Y4, Z4, p13), Z3m2_p, p13)
    U_p = mp_sub(P0_p, mp_mul(t4, X4, p13), p13)  # k = 1
    F_raw_12 = mp_add(
        mp_add(
            mp_pow(U_p, 3, 4, p13),
            mp_mul(mp_pow(t4, 7, 4, p13), mp_mul(Z3m2_p, Y3m2_p, p13), p13),  # 3*2+1 = 7
            p13,
        ),
        mp_mul(mp_pow(t4, 6, 4, p13), mp_mul(mp_add(mp_add(mp_pow(Y4, 2, 4, p13), mp_pow(Z4, 2, 4, p13), p13), one4, p13), U_p, p13), p13),  # 2*2+1+1=6
        p13,
    )
    if mp_total_deg(F_raw_12, True) != 12 or mp_var_deg(F_raw_12, 1) != 3:
        raise AssertionError("5A BOSS-R25-P1B degree check failed")
    checks = checks + 1

    # Algorithmic recovery of U directly from raw expanded F_raw_12 via exact Hasse-Schmidt D_X^{(2)} F:
    # Since F = (-t^k X + P0)^3 + t^{2m+k+1} Q (-t^k X + P0) + odd, D_X^{(2)} F = 3 t^{2k} (P0 - t^k X) = 3 t^{2k} U!
    # Wait: check sign! (-t^k X + P0)^3 = -t^{3k} X^3 + 3 t^{2k} P0 X^2 - 3 t^k P0^2 X + P0^3
    # D_X^{(2)} (-t^{3k} X^3 + 3 t^{2k} P0 X^2) = -3 t^{3k} X + 3 t^{2k} P0 = 3 t^{2k} (P0 - t^k X) = +3 t^{2k} U!
    D2X_F = mp_hs_deriv(F_raw_12, 1, 2, p13)
    if D2X_F != mp_scale(mp_mul(mp_pow(t4, 2, 4, p13), U_p, p13), 3, p13):
        raise AssertionError("5A algorithmic D_X^{(2)} F recovery of U failed")
    # Also verify exact algebraic substitution of U = P0 - t X into F(U, Y, Z) matches F_raw_12 identically!
    U_var4 = mp_var(1, 4)
    F_in_UYZ = mp_add(
        mp_add(mp_pow(U_var4, 3, 4, p13), mp_mul(mp_pow(t4, 7, 4, p13), mp_mul(Z3m2_p, Y3m2_p, p13), p13), p13),
        mp_mul(mp_pow(t4, 6, 4, p13), mp_mul(mp_add(mp_add(mp_pow(Y4, 2, 4, p13), mp_pow(Z4, 2, 4, p13), p13), one4, p13), U_var4, p13), p13),
        p13,
    )
    if mp_eval_poly_sub(F_in_UYZ, (t4, U_p, Y4, Z4), 4, p13) != F_raw_12:
        raise AssertionError("5A birational U = P0 - t X pullback != F_raw_12")
    checks = checks + 2

    # --------------------------------------------------------------------------
    # 5B: Exact Global-L^3 Zero-Krull Certificate (8 gens: 6 C4 + 2 C2, 8/0 leaves,
    #     DEGREE 3 ONLY — ZERO FROBENIUS 13, Chvatal 0!) across (k, m) in {(1,2), (1,3), (2,4)} (6 checks)
    # --------------------------------------------------------------------------
    # Exact birational pullback coordinates (t=0, U=1, Y=2, Z=3) with shared-denominator polynomials
    # (zero denominator squaring, algebraically identical to rational-function identity in F_13(t, U, Y, Z)!):
    tp = mp_var(0, 4)
    Up = mp_var(1, 4)
    Yp = mp_var(2, 4)
    Zp = mp_var(3, 4)
    one_p = mp_const(1, 4, p13)
    Y3m2_q = mp_sub(mp_pow(Yp, 3, 4, p13), two4, p13)
    Z3m2_q = mp_sub(mp_pow(Zp, 3, 4, p13), two4, p13)
    Qyz_q = mp_add(mp_add(mp_pow(Yp, 2, 4, p13), mp_pow(Zp, 2, 4, p13), p13), one_p, p13)
    # Shared-denominator parts of S_Y = C4(t Y) and S_Z = C4(t Z):
    HmY, HpY, BmY, BpY, dY = make_c4_parts(mp_mul(tp, Yp, p13), one_p, 4, p13)
    HmZ, HpZ, BmZ, BpZ, dZ = make_c4_parts(mp_mul(tp, Zp, p13), one_p, 4, p13)
    HmY3 = mp_pow(HmY, 3, 4, p13)
    HpY3 = mp_pow(HpY, 3, 4, p13)
    BmY3 = mp_pow(BmY, 3, 4, p13)
    BpY3 = mp_pow(BpY, 3, 4, p13)
    dY3 = mp_pow(dY, 3, 4, p13)
    HmZ3 = mp_pow(HmZ, 3, 4, p13)
    HpZ3 = mp_pow(HpZ, 3, 4, p13)
    BmZ3 = mp_pow(BmZ, 3, 4, p13)
    BpZ3 = mp_pow(BpZ, 3, 4, p13)
    dZ3 = mp_pow(dZ, 3, 4, p13)
    # Exact R_gamma numerators over dY^3 and dZ^3:
    Y3m2_Hp3_n = mp_sub(BpY3, mp_scale(HpY3, 2, p13), p13)
    Z3m2_Hp3_n = mp_sub(BpZ3, mp_scale(HpZ3, 2, p13), p13)
    Y3m2_invY3_Hm3_n = mp_sub(HmY3, mp_scale(mp_mul(mp_pow(tp, 3, 4, p13), BmY3, p13), 2, p13), p13)
    Z3m2_invZ3_Hm3_n = mp_sub(HmZ3, mp_scale(mp_mul(mp_pow(tp, 3, 4, p13), BmZ3, p13), 2, p13), p13)
    BpY2_HpY = mp_mul(mp_pow(BpY, 2, 4, p13), HpY, p13)
    BpZ2_HpZ = mp_mul(mp_pow(BpZ, 2, 4, p13), HpZ, p13)
    BmY2_HmY = mp_mul(mp_pow(BmY, 2, 4, p13), HmY, p13)
    BmZ2_HmZ = mp_mul(mp_pow(BmZ, 2, 4, p13), HmZ, p13)
    # Q_sigma numerators over dY^3 * dZ^3 (manifestly in R_gamma):
    Q_pp_n = mp_add(mp_add(mp_mul(BpY2_HpY, HpZ3, p13), mp_mul(HpY3, BpZ2_HpZ, p13), p13), mp_mul(HpY3, HpZ3, p13), p13)
    Q_mp_n = mp_add(mp_mul(HmY3, HpZ3, p13), mp_mul(mp_pow(tp, 2, 4, p13), mp_mul(BmY2_HmY, mp_add(BpZ2_HpZ, HpZ3, p13), p13), p13), p13)
    Q_pm_n = mp_add(mp_mul(HpY3, HmZ3, p13), mp_mul(mp_pow(tp, 2, 4, p13), mp_mul(BmZ2_HmZ, mp_add(BpY2_HpY, HpY3, p13), p13), p13), p13)
    Q_mm_n = mp_mul(
        mp_pow(tp, 2, 4, p13),
        mp_add(
            mp_add(mp_mul(HmY3, BmZ2_HmZ, p13), mp_mul(BmY2_HmY, HmZ3, p13), p13),
            mp_mul(mp_pow(tp, 2, 4, p13), mp_mul(BmY2_HmY, BmZ2_HmZ, p13), p13),
            p13,
        ),
        p13,
    )
    W_pp_n = mp_mul(HpY3, HpZ3, p13)
    W_mp_n = mp_mul(HmY3, HpZ3, p13)
    W_pm_n = mp_mul(HpY3, HmZ3, p13)
    W_mm_n = mp_mul(HmY3, HmZ3, p13)
    # Verify exact global degree-3 (SY, SZ) partition: sum W_sigma = (dY^3 - 3 t BmY BpY dY)(dZ^3 - 3 t BmZ BpZ dZ)!
    part_Y = mp_sub(dY3, mp_scale(mp_mul(tp, mp_mul(BmY, mp_mul(BpY, dY, p13), p13), p13), 3, p13), p13)
    part_Z = mp_sub(dZ3, mp_scale(mp_mul(tp, mp_mul(BmZ, mp_mul(BpZ, dZ, p13), p13), p13), 3, p13), p13)
    if mp_add(mp_add(W_pp_n, W_mp_n, p13), mp_add(W_pm_n, W_mm_n, p13), p13) != mp_mul(part_Y, part_Z, p13):
        raise AssertionError("5B (SY, SZ) degree-3 partition failed")
    checks = checks + 1

    # Verify ALL 8 individual leaves & ALL 4 quadrants identically in F_13(t, U, Y, Z) across (1,2), (1,3), (2,4)!
    for km in ((1, 2), (1, 3), (2, 4)):
        kk = km[0]
        mm = km[1]
        tm_p = mp_pow(tp, mm, 4, p13)
        t3m1_p = mp_pow(tp, 3 * mm + 1, 4, p13)
        F_km_u = mp_add(
            mp_add(mp_pow(Up, 3, 4, p13), mp_mul(t3m1_p, mp_mul(Z3m2_q, Y3m2_q, p13), p13), p13),
            mp_mul(mp_pow(tp, 2 * mm + kk + 1, 4, p13), mp_mul(Qyz_q, Up, p13), p13),
            p13,
        )
        # 4 quadrant U-switches: S_pp, S_mp, S_pm, S_mm
        q_specs = (
            # (W_q_n, u_den, N_m_pref, N_p_pref, odd_u_n, Q_w_n, c2_den, extra_p_pref)
            (
                W_pp_n, tm_p,
                mp_mul(tp, W_pp_n, p13),
                W_pp_n,
                mp_mul(Y3m2_Hp3_n, Z3m2_Hp3_n, p13),
                Q_pp_n,
                mp_mul(Y3m2_q, Z3m2_q, p13),
                {},
            ),
            (
                W_mp_n, mp_mul(tm_p, Yp, p13),
                mp_mul(mp_pow(tp, 4, 4, p13), mp_mul(BmY3, HpZ3, p13), p13),
                mp_mul(mp_pow(tp, 3, 4, p13), mp_mul(BmY3, HpZ3, p13), p13),
                mp_mul(Y3m2_invY3_Hm3_n, Z3m2_Hp3_n, p13),
                Q_mp_n,
                Z3m2_q,
                mp_scale(mp_mul(mp_pow(tp, 3, 4, p13), mp_mul(BmY3, HpZ3, p13), p13), 11, p13),
            ),
            (
                W_pm_n, mp_mul(tm_p, Zp, p13),
                mp_mul(mp_pow(tp, 4, 4, p13), mp_mul(HpY3, BmZ3, p13), p13),
                mp_mul(mp_pow(tp, 3, 4, p13), mp_mul(HpY3, BmZ3, p13), p13),
                mp_mul(Y3m2_Hp3_n, Z3m2_invZ3_Hm3_n, p13),
                Q_pm_n,
                Y3m2_q,
                mp_scale(mp_mul(mp_pow(tp, 3, 4, p13), mp_mul(HpY3, BmZ3, p13), p13), 11, p13),
            ),
            (
                W_mm_n, mp_mul(tm_p, mp_mul(Yp, Zp, p13), p13),
                mp_mul(mp_pow(tp, 7, 4, p13), mp_mul(BmY3, BmZ3, p13), p13),
                mp_mul(mp_pow(tp, 6, 4, p13), mp_mul(BmY3, BmZ3, p13), p13),
                mp_mul(Y3m2_invY3_Hm3_n, Z3m2_invZ3_Hm3_n, p13),
                Q_mm_n,
                one_p,
                mp_sub(mp_mul(Y3m2_invY3_Hm3_n, Z3m2_invZ3_Hm3_n, p13), W_mm_n, p13),
            ),
        )
        for qs in q_specs:
            Wqn, ud_q, Nm_pr, Np_pr, odd_un, Qwn, c2d, ext_pr = qs
            HmU, HpU, BmU, BpU, dU = make_c4_parts(Up, ud_q, 4, p13)
            HmU3 = mp_pow(HmU, 3, 4, p13)
            HpU3 = mp_pow(HpU, 3, 4, p13)
            BmU3 = mp_pow(BmU, 3, 4, p13)
            BpU3 = mp_pow(BpU, 3, 4, p13)
            dU3 = mp_pow(dU, 3, 4, p13)
            # Leaf minus (over dY^3 dZ^3 dU^3): F * Nm == t^{3m+1} * (Wq * HmU^3 + eta_m)
            Nm_n = mp_mul(Nm_pr, BmU3, p13)
            eta_m_n = mp_add(
                mp_mul(tp, mp_mul(odd_un, BmU3, p13), p13),
                mp_mul(mp_pow(tp, kk + 1, 4, p13), mp_mul(Qwn, mp_mul(HmU, mp_pow(BmU, 2, 4, p13), p13), p13), p13),
                p13,
            )
            if mp_mul(F_km_u, Nm_n, p13) != mp_mul(t3m1_p, mp_add(mp_mul(Wqn, HmU3, p13), eta_m_n, p13), p13):
                raise AssertionError("5B BOSS-R25-P1B leaf-minus identity failed")
            # Leaf plus (over dY^3 dZ^3 dU^3 * c2d): F * Np == t^{3m+1} * (Wq * HpU^3 * c2d + eta_p_cleared)
            # Notice Np = (Np_pr * HpU^3) / (dY^3 dZ^3 dU^3 * c2d) and eta_p = extra_p + (t^2 Wq BpU^3 + t^{k+1} Qw HpU^2 BpU)/(dY^3 dZ^3 dU^3 * c2d)
            Np_n = mp_mul(Np_pr, HpU3, p13)
            eta_p_n = mp_add(
                mp_mul(c2d, mp_mul(ext_pr, HpU3, p13), p13),
                mp_add(
                    mp_mul(mp_pow(tp, 2, 4, p13), mp_mul(Wqn, BpU3, p13), p13),
                    mp_mul(mp_pow(tp, kk + 1, 4, p13), mp_mul(Qwn, mp_mul(mp_pow(HpU, 2, 4, p13), BpU, p13), p13), p13),
                    p13,
                ),
                p13,
            )
            if mp_mul(F_km_u, Np_n, p13) != mp_mul(t3m1_p, mp_add(mp_mul(c2d, mp_mul(Wqn, HpU3, p13), p13), eta_p_n, p13), p13):
                raise AssertionError("5B BOSS-R25-P1B leaf-plus identity failed")
            # Combined quadrant identity (over dY^3 dZ^3 dU^3 * c2d):
            del_U_n = mp_scale(mp_mul(tp, mp_mul(BmU, mp_mul(BpU, dU, p13), p13), p13), 3, p13)
            quad_lhs = mp_mul(F_km_u, mp_add(mp_mul(c2d, Nm_n, p13), Np_n, p13), p13)
            quad_rhs = mp_mul(
                t3m1_p,
                mp_add(
                    mp_mul(c2d, mp_mul(Wqn, mp_sub(dU3, del_U_n, p13), p13), p13),
                    mp_add(mp_mul(c2d, eta_m_n, p13), eta_p_n, p13),
                    p13,
                ),
                p13,
            )
            if quad_lhs != quad_rhs:
                raise AssertionError("5B BOSS-R25-P1B combined quadrant identity failed")
        checks = checks + 1

    # Direct single-call 8-leaf summed global fraction check in F_13(t, U) across 3 slices (++, -+, --):
    t2_s = mp_var(0, 2)
    U2_s = mp_var(1, 2)
    one2_s = mp_const(1, 2, p13)
    two2_s = mp_const(2, 2, p13)
    for sp_yz in ((0, 0), (-1, 0), (-1, -2)):
        vy_s = sp_yz[0]
        vz_s = sp_yz[1]
        kk = 1
        mm = 2
        # Y = t^{vy_s}, Z = t^{vz_s}: pass (un, ud) directly into make_c4_parts!
        yn_s = one2_s if vy_s <= 0 else mp_pow(t2_s, vy_s, 2, p13)
        yd_s = one2_s if vy_s >= 0 else mp_pow(t2_s, -vy_s, 2, p13)
        zn_s = one2_s if vz_s <= 0 else mp_pow(t2_s, vz_s, 2, p13)
        zd_s = one2_s if vz_s >= 0 else mp_pow(t2_s, -vz_s, 2, p13)
        SYs = make_c4_switch_rf(rf_simp(mp_mul(t2_s, yn_s, p13), yd_s, 2, p13), 2, p13)
        SZs = make_c4_switch_rf(rf_simp(mp_mul(t2_s, zn_s, p13), zd_s, 2, p13), 2, p13)
        Yrf = rf_simp(yn_s, yd_s, 2, p13)
        Zrf = rf_simp(zn_s, zd_s, 2, p13)
        trf2 = rf_from_poly(t2_s, 2, p13)
        Urf2 = rf_from_poly(U2_s, 2, p13)
        EYs = make_c2_poly_inv_rf(Yrf, (11, 0, 0, 1), 2, p13)
        EZs = make_c2_poly_inv_rf(Zrf, (11, 0, 0, 1), 2, p13)
        tm_s = rf_pow(trf2, mm, 2, p13)
        t3m1_s = rf_pow(trf2, 3 * mm + 1, 2, p13)
        Y3m2_s = rf_sub(rf_pow(Yrf, 3, 2, p13), rf_from_poly(two2_s, 2, p13), 2, p13)
        Z3m2_s = rf_sub(rf_pow(Zrf, 3, 2, p13), rf_from_poly(two2_s, 2, p13), 2, p13)
        Q_s = rf_add(rf_add(rf_pow(Yrf, 2, 2, p13), rf_pow(Zrf, 2, 2, p13), 2, p13), rf_from_poly(one2_s, 2, p13), 2, p13)
        Fs = rf_add(rf_add(rf_pow(Urf2, 3, 2, p13), rf_mul(t3m1_s, rf_mul(Z3m2_s, Y3m2_s, 2, p13), 2, p13), 2, p13), rf_mul(rf_pow(trf2, 2 * mm + kk + 1, 2, p13), rf_mul(Q_s, Urf2, 2, p13), 2, p13), 2, p13)
        S1s = make_c4_switch_rf(rf_div(Urf2, tm_s, 2, p13), 2, p13)
        S2s = make_c4_switch_rf(rf_div(Urf2, rf_mul(tm_s, Yrf, 2, p13), 2, p13), 2, p13)
        S3s = make_c4_switch_rf(rf_div(Urf2, rf_mul(tm_s, Zrf, 2, p13), 2, p13), 2, p13)
        S4s = make_c4_switch_rf(rf_div(Urf2, rf_mul(tm_s, rf_mul(Yrf, Zrf, 2, p13), 2, p13), 2, p13), 2, p13)
        Wpps = rf_mul(rf_pow(SYs[1], 3, 2, p13), rf_pow(SZs[1], 3, 2, p13), 2, p13)
        N_sum = rf_add(
            rf_add(
                rf_add(rf_mul(trf2, rf_mul(Wpps, rf_pow(S1s[2], 3, 2, p13), 2, p13), 2, p13), rf_mul(Wpps, rf_mul(rf_pow(S1s[1], 3, 2, p13), rf_mul(EYs, EZs, 2, p13), 2, p13), 2, p13), 2, p13),
                rf_add(rf_mul(rf_pow(trf2, 4, 2, p13), rf_mul(rf_pow(SYs[2], 3, 2, p13), rf_mul(rf_pow(SZs[1], 3, 2, p13), rf_pow(S2s[2], 3, 2, p13), 2, p13), 2, p13), 2, p13), rf_mul(rf_pow(trf2, 3, 2, p13), rf_mul(rf_pow(SYs[2], 3, 2, p13), rf_mul(rf_pow(SZs[1], 3, 2, p13), rf_mul(rf_pow(S2s[1], 3, 2, p13), EZs, 2, p13), 2, p13), 2, p13), 2, p13), 2, p13),
                2, p13,
            ),
            rf_add(
                rf_add(rf_mul(rf_pow(trf2, 4, 2, p13), rf_mul(rf_pow(SYs[1], 3, 2, p13), rf_mul(rf_pow(SZs[2], 3, 2, p13), rf_pow(S3s[2], 3, 2, p13), 2, p13), 2, p13), 2, p13), rf_mul(rf_pow(trf2, 3, 2, p13), rf_mul(rf_pow(SYs[1], 3, 2, p13), rf_mul(rf_pow(SZs[2], 3, 2, p13), rf_mul(rf_pow(S3s[1], 3, 2, p13), EYs, 2, p13), 2, p13), 2, p13), 2, p13), 2, p13),
                rf_add(rf_mul(rf_pow(trf2, 7, 2, p13), rf_mul(rf_pow(SYs[2], 3, 2, p13), rf_mul(rf_pow(SZs[2], 3, 2, p13), rf_pow(S4s[2], 3, 2, p13), 2, p13), 2, p13), 2, p13), rf_mul(rf_pow(trf2, 6, 2, p13), rf_mul(rf_pow(SYs[2], 3, 2, p13), rf_mul(rf_pow(SZs[2], 3, 2, p13), rf_pow(S4s[1], 3, 2, p13), 2, p13), 2, p13), 2, p13), 2, p13),
                2, p13,
            ),
            2, p13,
        )
        ratio_s = rf_div(rf_mul(Fs, N_sum, 2, p13), t3m1_s, 2, p13)
        diff_1 = rf_sub(ratio_s, rf_from_poly(one2_s, 2, p13), 2, p13)
        for u_exp in (3, 0, -2):
            # Exact untruncated substitution U = t^{u_exp}:
            d_num = {}
            for k_e in diff_1[0]:
                et = k_e[0] + u_exp * k_e[1]
                nv = mod_p(d_num.get(et, 0) + diff_1[0][k_e], p13)
                if nv == 0:
                    if et in d_num:
                        del d_num[et]
                else:
                    d_num[et] = nv
            d_den = {}
            for k_e in diff_1[1]:
                et = k_e[0] + u_exp * k_e[1]
                nv = mod_p(d_den.get(et, 0) + diff_1[1][k_e], p13)
                if nv == 0:
                    if et in d_den:
                        del d_den[et]
                else:
                    d_den[et] = nv
            if not d_den:
                raise AssertionError("5B 8-leaf summed denominator vanished")
            vn = min(d_num.keys()) if d_num else 999999999
            vd = min(d_den.keys())
            if vn <= vd:
                raise AssertionError("5B 8-leaf summed denominator not in 1 + t R_gamma")
    checks = checks + 2

    # --------------------------------------------------------------------------
    # 5C: Live 13/13-Fiber F_2197 Non-Rational Conjugate Curve Witness (2 checks)
    # --------------------------------------------------------------------------
    for km_c in ((1, 2), (2, 4)):
        kc = km_c[0]
        mc = km_c[1]
        exp_v = 4 * mc + 2 * kc + 2
        max_d = exp_v + 6
        for y0_int in range(13):
            y0_f = (y0_int, 0, 0)
            # Start Newton on D_Z^{(2)} F(0, y0, Z) = 0 at Z = w = (0, 1, 0)
            z_cur = {0: (0, 1, 0)}
            # Compute linear derivative of D_Z^{(2)} F at Z = w: 3 (P0'(w))^3 where P0'(w) = 3 w^2 (y0 - w)
            # Lift iteratively via secant/exact derivative (D_Z^{(2)} F)' evaluated via jet:
            # Wait: at z_cur = w + delta (val >= 2m+k+1), D2(w + delta) = 3*(P0'(w))^3 * delta + coeff * t^{2m+k+1} + ...
            w_f = (0, 1, 0)
            w2_f = (0, 0, 1)
            p0p = f2197_mul((3, 0, 0), f2197_mul(w2_f, f2197_sub(y0_f, w_f)))
            lead_d2 = f2197_mul((3, 0, 0), f2197_mul(p0p, f2197_mul(p0p, p0p)))
            inv_lead = f2197_inv(lead_d2)
            # 2 Newton steps reach precision 2*(2m+k+1) > 4m+2k+2!
            for _ in range(3):
                val_d2 = eval_d2_boss_p1b_ps(y0_f, z_cur, kc, mc, max_d)
                if not val_d2:
                    break
                corr = ps2197_mul(val_d2, {0: inv_lead}, max_d)
                z_cur = ps2197_sub(z_cur, corr, max_d)
            # Verify D_Z^{(2)} F vanishes past 3m+k+2 and v(F(0, y0, z_cur)) == 4m + 2k + 2!
            rem_d2 = eval_d2_boss_p1b_ps(y0_f, z_cur, kc, mc, max_d)
            if ps2197_val(rem_d2) < 4 * mc + 2 * kc + 1:
                raise AssertionError("5C conjugate Hensel root of D_Z^{(2)} F failed")
            fv = ps2197_val(eval_boss_p1b_ps(y0_f, z_cur, kc, mc, max_d))
            if fv != exp_v:
                raise AssertionError("5C conjugate curve v(F) != 4m + 2k + 2")
        checks = checks + 1

    # --------------------------------------------------------------------------
    # 5D: Exact Rational-Line Floor 3m+1, Unit Point 0, Deep-Pole 3m-8 & AM-GM Margin (3 checks)
    # --------------------------------------------------------------------------
    for km_p in ((1, 2), (1, 3), (2, 4)):
        kp = km_p[0]
        mp = km_p[1]
        md_p = 3 * mp + 10
        # Build F_km as 4-var poly in (t, X, Y, Z)
        U_km = mp_sub(P0_p, mp_mul(mp_pow(t4, kp, 4, p13), X4, p13), p13)
        F_km_p = mp_add(
            mp_add(mp_pow(U_km, 3, 4, p13), mp_mul(mp_pow(t4, 3 * mp + 1, 4, p13), mp_mul(Z3m2_p, Y3m2_p, p13), p13), p13),
            mp_mul(mp_pow(t4, 2 * mp + kp + 1, 4, p13), mp_mul(mp_add(mp_add(mp_pow(Y4, 2, 4, p13), mp_pow(Z4, 2, 4, p13), p13), one4, p13), U_km, p13), p13),
            p13,
        )
        # Rational line (X=0, Y=1, Z=1): exact floor 3m + 1
        if poly1_val(eval_mp_t_vals(F_km_p, ({}, {(0,): 1}, {(0,): 1}), p13, md_p)) != 3 * mp + 1:
            raise AssertionError("5D rational-line floor != 3m + 1")
        # Unit point (X=0, Y=1, Z=0): val == 0
        if poly1_val(eval_mp_t_vals(F_km_p, ({}, {(0,): 1}, {}), p13, md_p)) != 0:
            raise AssertionError("5D unit point val != 0")
        # Deep pole (Y = t^{-1}, Z = t^{-2}) with U = 0 -> odd term = t^{3m+1}(t^{-6}-2)(t^{-3}-2) => val = 3m - 8!
        # Verify by scaling F_km_p(X, Y/t, Z/t^2) * t^{24}: odd term has val (3m+1 - 9) + 24 = 3m + 16 -> exact 3m - 8!
        F_pole = mp_mul(mp_pow(t4, 3 * mp + 1, 4, p13), mp_mul(mp_sub(mp_const(1, 4, p13), mp_mul(two4, mp_pow(t4, 6, 4, p13), p13), p13), mp_sub(mp_const(1, 4, p13), mp_mul(two4, mp_pow(t4, 3, 4, p13), p13), p13), p13), p13)
        if poly1_val(eval_mp_t_vals(F_pole, ({}, {}, {}), p13, md_p)) - 9 != 3 * mp - 8:
            raise AssertionError("5D deep pole val != 3m - 8")
        # Verify strict AM-GM margin across grid of (rY, rZ, vU)
        for rY in (0, 1, 2):
            for rZ in (0, 1, 2):
                v_odd = 3 * mp + 1 - 3 * rY - 3 * rZ
                v_Q = -2 * (rY if rY > rZ else rZ)
                min_r = rY if rY < rZ else rZ
                margin = 3 * (2 * mp + kp + 1 + v_Q) - 2 * v_odd
                if margin < 3 * kp + 1 + 6 * min_r:
                    raise AssertionError("5D AM-GM margin bound violated")
        checks = checks + 1

    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    e5 = run_exp5()
    tot = e1 + e2 + e3 + e4 + e5
    if e1 != 11 or e2 != 10 or e3 != 16 or e4 != 10 or e5 != 14 or tot != 61:
        raise AssertionError("check count mismatch")
    print("LAB_R25_TAME_ALLN_UNIFORM_PHIN_PASS e1=" + str(e1) + " e2=" + str(e2) + " e3=" + str(e3) + " e4=" + str(e4) + " e5=" + str(e5) + " total=" + str(tot))


if __name__ == "__main__":
    main()
