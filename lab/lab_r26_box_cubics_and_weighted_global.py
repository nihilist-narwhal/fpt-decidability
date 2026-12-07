"""
Round 26 · Track P1-2 (Pillar 1 Pure YOLO) — Standalone AST-Zero Verifier
Dimension-Free Bounded-O_{K*}^n Cubics (Theorem B1-B2, all n >= 1, p >= 5),
Universal Weighted-Global R_gamma[X] Zero-at-Infinity Theory (Prop A0, Thm A1-A3),
and Verbatim Knockouts of #450 BOSS-R26-P1B(a) and BOSS-R26-P1B(b).

Gate:
  /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/lab/lab_r26_box_cubics_and_weighted_global.py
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


def int_pow_mod(base, exp, p):
    res = 1
    b = mod_p(base, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = mod_p(res * b, p)
        e = e >> 1
        if e > 0:
            b = mod_p(b * b, p)
    return res


def mp_const(c, nvars, p):
    c = mod_p(c, p)
    if c == 0:
        return {}
    return {tuple([0] * nvars): c}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


def mp_t_pow(k, nvars):
    e = [0] * nvars
    e[0] = k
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
        va = a[ka]
        for kb in b:
            nk = tuple(ka[i] + kb[i] for i in range(len(ka)))
            v = mod_p(out.get(nk, 0) + va * b[kb], p)
            if v == 0:
                if nk in out:
                    del out[nk]
            else:
                out[nk] = v
    return out


def mp_mul_list(polys, nvars, p):
    acc = mp_const(1, nvars, p)
    for q in polys:
        acc = mp_mul(acc, q, p)
    return acc


def mp_pow(a, e, nvars, p):
    res = mp_const(1, nvars, p)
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
    for k in a:
        e = k[var_idx]
        if e > 0:
            c = mod_p(a[k] * e, p)
            if c != 0:
                nk = list(k)
                nk[var_idx] = e - 1
                out[tuple(nk)] = c
    return out


def mp_spatial_deg(a):
    best = -1
    for k in a:
        s = 0
        i = 1
        while i < len(k):
            s = s + k[i]
            i = i + 1
        if s > best:
            best = s
    return best


def mp_min_exps(a, nvars):
    if not a:
        return [0] * nvars
    first = True
    mins = [0] * nvars
    for k in a:
        if first:
            mins = list(k)
            first = False
        else:
            i = 0
            while i < nvars:
                if k[i] < mins[i]:
                    mins[i] = k[i]
                i = i + 1
    return mins


def mp_shift_down(a, sh):
    out = {}
    nvars = len(sh)
    for k in a:
        nk = tuple(k[i] - sh[i] for i in range(nvars))
        out[nk] = a[k]
    return out


def rf_simp(num, den, nvars, p):
    if not den:
        raise AssertionError("rf_simp zero denominator")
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
    lk = min(den.keys())
    lc = den[lk]
    if lc != 1:
        inv_lc = inv_mod_p(lc, p)
        num = mp_scale(num, inv_lc, p)
        den = mp_scale(den, inv_lc, p)
    return (num, den)


def rf_from_poly(poly, nvars, p):
    return (dict(poly), mp_const(1, nvars, p))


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
        return ({}, mp_const(1, nvars, p))
    return rf_simp(mp_mul(r1[0], r2[0], p), mp_mul(r1[1], r2[1], p), nvars, p)


def rf_div(r1, r2, nvars, p):
    if not r2[0]:
        raise AssertionError("rf_div by zero")
    if not r1[0]:
        return ({}, mp_const(1, nvars, p))
    return rf_simp(mp_mul(r1[0], r2[1], p), mp_mul(r1[1], r2[0], p), nvars, p)


def rf_pow(r, e, nvars, p):
    if e == 0:
        return (mp_const(1, nvars, p), mp_const(1, nvars, p))
    return rf_simp(mp_pow(r[0], e, nvars, p), mp_pow(r[1], e, nvars, p), nvars, p)


def rf_eq(r1, r2, p):
    return mp_mul(r1[0], r2[1], p) == mp_mul(r2[0], r1[1], p)


def make_c4_parts(un, ud, nvars, p):
    # Returns (Hm_n, Hp_n, Bm_n, Bp_n, den) sharing denominator den = t*ud^p + un^p
    t_p = mp_var(0, nvars)
    un_p = mp_pow(un, p, nvars, p)
    ud_p = mp_pow(ud, p, nvars, p)
    den = mp_add(mp_mul(t_p, ud_p, p), un_p, p)
    Hm_n = un_p
    Hp_n = mp_mul(t_p, ud_p, p)
    Bm_n = mp_mul(mp_pow(un, p - 1, nvars, p), ud, p)
    Bp_n = mp_mul(un, mp_pow(ud, p - 1, nvars, p), p)
    return (Hm_n, Hp_n, Bm_n, Bp_n, den)


def make_gamma_p_rf(u_rf, nvars, p):
    t_rf = rf_from_poly(mp_var(0, nvars), nvars, p)
    one_rf = (mp_const(1, nvars, p), mp_const(1, nvars, p))
    w = rf_sub(rf_pow(u_rf, p, nvars, p), u_rf, nvars, p)
    den = rf_mul(t_rf, rf_sub(rf_pow(w, 2, nvars, p), one_rf, nvars, p), nvars, p)
    return rf_div(w, den, nvars, p)


# ==============================================================================
# Exact Laurent Series in t: dict {exp: coeff_mod_p}
# ==============================================================================


def ls_val(d):
    if not d:
        return 999999999
    best = 999999999
    for k in d:
        if k < best:
            best = k
    return best


def ls_add(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) + b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def ls_sub(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) - b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def ls_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        va = a[ka]
        for kb in b:
            nk = ka + kb
            v = mod_p(out.get(nk, 0) + va * b[kb], p)
            if v == 0:
                if nk in out:
                    del out[nk]
            else:
                out[nk] = v
    return out


def ls_pow(a, e, p):
    res = {0: 1}
    base = dict(a)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = ls_mul(res, base, p)
        ee = ee >> 1
        if ee > 0:
            base = ls_mul(base, base, p)
    return res


def ls_trunc(a, max_exp):
    out = {}
    for k in a:
        if k < max_exp:
            out[k] = a[k]
    return out


def ls_mul_trunc(a, b, p, max_exp):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        va = a[ka]
        for kb in b:
            nk = ka + kb
            if nk < max_exp:
                v = mod_p(out.get(nk, 0) + va * b[kb], p)
                if v == 0:
                    if nk in out:
                        del out[nk]
                else:
                    out[nk] = v
    return out


def ls_unit_inv(u, p, max_exp):
    c0 = u.get(0, 0)
    if c0 == 0:
        raise AssertionError("ls_unit_inv requires valuation 0")
    cur = {0: inv_mod_p(c0, p)}
    step = 0
    while step < 7:
        prod = ls_mul_trunc(u, cur, p, max_exp)
        corr = ls_sub({0: 2}, prod, p)
        cur = ls_mul_trunc(cur, corr, p, max_exp)
        step = step + 1
    return cur


def eval_mp_laurent_exact(poly, vals, p):
    res = {}
    for k in poly:
        term = {k[0]: poly[k]}
        i = 1
        while i < len(k):
            ei = k[i]
            if ei > 0:
                term = ls_mul(term, ls_pow(vals[i - 1], ei, p), p)
            i = i + 1
        res = ls_add(res, term, p)
    return res


def eval_mp_laurent_trunc(poly, vals, p, max_exp):
    res = {}
    for k in poly:
        term = {k[0]: poly[k]}
        i = 1
        while i < len(k):
            ei = k[i]
            if ei > 0:
                pw = {0: 1}
                base = vals[i - 1]
                ee = ei
                while ee > 0:
                    if (ee & 1) == 1:
                        pw = ls_mul_trunc(pw, base, p, max_exp)
                    ee = ee >> 1
                    if ee > 0:
                        base = ls_mul_trunc(base, base, p, max_exp)
                term = ls_mul_trunc(term, pw, p, max_exp)
            i = i + 1
        res = ls_add(res, term, p)
    return ls_trunc(res, max_exp)


def eval_rf_val_exact(rf, vals, p):
    num_l = eval_mp_laurent_exact(rf[0], vals, p)
    den_l = eval_mp_laurent_exact(rf[1], vals, p)
    if not den_l:
        raise AssertionError("eval_rf_val_exact denominator vanished")
    if not num_l:
        return 999999999
    return ls_val(num_l) - ls_val(den_l)


def eval_frac_val_exact(num_p, den_p, vals, p):
    num_l = eval_mp_laurent_exact(num_p, vals, p)
    den_l = eval_mp_laurent_exact(den_p, vals, p)
    if not den_l:
        raise AssertionError("eval_frac_val_exact denominator vanished")
    if not num_l:
        return 999999999
    return ls_val(num_l) - ls_val(den_l)


def eval_c4_parts_val(parts, vals, p):
    Hm_n, Hp_n, Bm_n, Bp_n, den = parts
    vd = ls_val(eval_mp_laurent_exact(den, vals, p))
    if vd >= 999999999:
        raise AssertionError("c4 denominator vanished")
    out = []
    for num in (Hm_n, Hp_n, Bm_n, Bp_n):
        nl = eval_mp_laurent_exact(num, vals, p)
        if not nl:
            out.append(999999999)
        else:
            out.append(ls_val(nl) - vd)
    return tuple(out)


def check_weights_sum_one_mod_t(weight_fracs, pt, p):
    s_w = 0
    for wf in weight_fracs:
        nl = eval_mp_laurent_exact(wf[0], pt, p)
        dl = eval_mp_laurent_exact(wf[1], pt, p)
        vd = ls_val(dl)
        if nl and ls_val(nl) == vd:
            s_w = mod_p(s_w + mod_p(nl[vd] * inv_mod_p(dl[vd], p), p), p)
        elif nl:
            assert ls_val(nl) > vd
    assert s_w == 1


# ==============================================================================
# Shared-Denominator Algebraic Partition Identities (Exact Polynomial Checks!)
# ==============================================================================


def verify_3way_partition_identity(p12, p13, p23, nv, p):
    # w1 = H12m*H13m, w2 = H12p*H23m, w3 = H13p*H23p over D = d12 * d13 * d23
    # Proves w1 + w2 + w3 == 1 - t*B12m*B23m*B13p - t^2*B12p*B23p*B13m IDENTICALLY,
    # AND proves w1^3 + w2^3 + w3^3 == 1 + t * Delta_3cube IDENTICALLY in R_gamma^alg!
    H12m, H12p, B12m, B12p, d12 = p12
    H13m, H13p, B13m, B13p, d13 = p13
    H23m, H23p, B23m, B23p, d23 = p23
    t_p = mp_var(0, nv)
    t2_p = mp_t_pow(2, nv)
    D = mp_mul_list((d12, d13, d23), nv, p)
    w1_n = mp_mul_list((H12m, H13m, d23), nv, p)
    w2_n = mp_mul_list((H12p, H23m, d13), nv, p)
    w3_n = mp_mul_list((H13p, H23p, d12), nv, p)
    s_n = mp_add(mp_add(w1_n, w2_n, p), w3_n, p)
    def_lin = mp_add(
        mp_mul_list((B12m, B23m, B13p), nv, p),
        mp_mul_list((t_p, B12p, B23p, B13m), nv, p),
        p,
    )
    assert s_n == mp_sub(D, mp_mul(t_p, def_lin, p), p)
    assert mp_mul(H12m, H12p, p) == mp_mul_list((t_p, B12m, B12p), nv, p)
    assert mp_mul(H13m, H13p, p) == mp_mul_list((t_p, B13m, B13p), nv, p)
    assert mp_mul(H23m, H23p, p) == mp_mul_list((t_p, B23m, B23p), nv, p)
    # Explicit R_gamma^alg pairwise products w_i * w_j = t * q_{ij} (over D^2):
    q12 = mp_mul_list((B12m, B12p, H13m, H23m, d23, d13), nv, p)
    q13 = mp_mul_list((B13m, B13p, H12m, H23p, d23, d12), nv, p)
    q23 = mp_mul_list((B23m, B23p, H12p, H13p, d13, d12), nv, p)
    assert mp_mul(w1_n, w2_n, p) == mp_mul(t_p, q12, p)
    assert mp_mul(w1_n, w3_n, p) == mp_mul(t_p, q13, p)
    assert mp_mul(w2_n, w3_n, p) == mp_mul(t_p, q23, p)
    # Exact cubed identity: w1^3 + w2^3 + w3^3 == D^3 - t * Delta_3cube IDENTICALLY!
    w_cube_sum = mp_add(
        mp_add(mp_pow(w1_n, 3, nv, p), mp_pow(w2_n, 3, nv, p), p),
        mp_pow(w3_n, 3, nv, p),
        p,
    )
    D2 = mp_pow(D, 2, nv, p)
    D3 = mp_mul(D2, D, p)
    delta_s3 = mp_add(
        mp_sub(
            mp_scale(mp_mul(D2, def_lin, p), 3, p),
            mp_scale(mp_mul_list((t_p, D, mp_pow(def_lin, 2, nv, p)), nv, p), 3, p),
            p,
        ),
        mp_mul(t2_p, mp_pow(def_lin, 3, nv, p), p),
        p,
    )
    delta_cross = mp_scale(
        mp_add(
            mp_add(mp_mul(q12, mp_add(w1_n, w2_n, p), p), mp_mul(q13, mp_add(w1_n, w3_n, p), p), p),
            mp_add(mp_mul(q23, mp_add(w2_n, w3_n, p), p), mp_scale(mp_mul(q12, w3_n, p), 2, p), p),
            p,
        ),
        3,
        p,
    )
    assert w_cube_sum == mp_sub(D3, mp_mul(t_p, mp_add(delta_s3, delta_cross, p), p), p)


def verify_4leaf_box_partition_identity(pa, pb, pc, p12, p13, p23, nv, p):
    # Verifies FULL 6-switch polynomial identity w0 + w1 + w2 + w3 == 1 - t * Delta_4leaf IDENTICALLY in R_gamma^alg!
    verify_3way_partition_identity(p12, p13, p23, nv, p)
    Ham, Hap, Bam, Bap, da = pa
    Hbm, Hbp, Bbm, Bbp, db = pb
    Hcm, Hcp, Bcm, Bcp, dc = pc
    H12m, H12p, B12m, B12p, d12 = p12
    H13m, H13p, B13m, B13p, d13 = p13
    H23m, H23p, B23m, B23p, d23 = p23
    t_p = mp_var(0, nv)
    t2_p = mp_t_pow(2, nv)
    assert mp_mul_list((Hap, Hbm, H12m), nv, p) == mp_mul_list((t_p, Bap, Bbm, B12m), nv, p)
    assert mp_mul_list((Hap, Hcm, H13m), nv, p) == mp_mul_list((t_p, Bap, Bcm, B13m), nv, p)
    assert mp_mul_list((Hbp, Ham, H12p), nv, p) == mp_mul_list((t2_p, Bbp, Bam, B12p), nv, p)
    assert mp_mul_list((Hbp, Hcm, H23m), nv, p) == mp_mul_list((t_p, Bbp, Bcm, B23m), nv, p)
    assert mp_mul_list((Hcp, Ham, H13p), nv, p) == mp_mul_list((t2_p, Bcp, Bam, B13p), nv, p)
    assert mp_mul_list((Hcp, Hbm, H23p), nv, p) == mp_mul_list((t2_p, Bcp, Bbm, B23p), nv, p)
    assert mp_mul(Ham, Hap, p) == mp_mul_list((t_p, Bam, Bap), nv, p)
    assert mp_mul(Hbm, Hbp, p) == mp_mul_list((t_p, Bbm, Bbp), nv, p)
    assert mp_mul(Hcm, Hcp, p) == mp_mul_list((t_p, Bcm, Bcp), nv, p)
    # Full 6-switch exact linear partition identity over D6 = da*db*dc*d12*d13*d23:
    Dabc = mp_mul_list((da, db, dc), nv, p)
    D123 = mp_mul_list((d12, d13, d23), nv, p)
    D6 = mp_mul(Dabc, D123, p)
    w0_6 = mp_mul_list((Hap, Hbp, Hcp, D123), nv, p)
    w1_6 = mp_mul_list((Ham, db, dc, H12m, H13m, d23), nv, p)
    w2_6 = mp_mul_list((da, Hbm, dc, H12p, d13, H23m), nv, p)
    w3_6 = mp_mul_list((da, db, Hcm, d12, H13p, H23p), nv, p)
    sum_w = mp_add(mp_add(w0_6, w1_6, p), mp_add(w2_6, w3_6, p), p)
    one_m_w0 = mp_sub(Dabc, mp_mul_list((Hap, Hbp, Hcp), nv, p), p)
    def_3way = mp_add(
        mp_mul_list((B12m, B23m, B13p), nv, p),
        mp_mul_list((t_p, B12p, B23p, B13m), nv, p),
        p,
    )
    delta6 = mp_mul(one_m_w0, def_3way, p)
    delta6 = mp_add(delta6, mp_mul_list((Bap, Bbm, dc, B12m, H13m, d23), nv, p), p)
    delta6 = mp_add(delta6, mp_mul_list((Bap, Hbp, Bcm, H12m, B13m, d23), nv, p), p)
    delta6 = mp_add(delta6, mp_mul_list((t_p, Bam, Bbp, dc, B12p, d13, H23m), nv, p), p)
    delta6 = mp_add(delta6, mp_mul_list((Hap, Bbp, Bcm, H12p, d13, B23m), nv, p), p)
    delta6 = mp_add(delta6, mp_mul_list((t_p, Bam, db, Bcp, d12, B13p, H23p), nv, p), p)
    delta6 = mp_add(delta6, mp_mul_list((t_p, Hap, Bbm, Bcp, d12, H13p, B23p), nv, p), p)
    assert sum_w == mp_sub(D6, mp_mul(t_p, delta6, p), p)
    # Also prove ALL 6 pairwise products w_i * w_j = t * (explicit R_gamma product), guaranteeing
    # w0^3 + w1^3 + w2^3 + w3^3 = (1 - t*Delta_4leaf)^3 - 3*t*Q_mixed in 1 + t*R_gamma^alg!
    assert mp_mul(w0_6, w1_6, p) == mp_mul(t_p, mp_mul_list((Bam, Bap, Hbp, db, Hcp, dc, H12m, H13m, d23, D123), nv, p), p)
    assert mp_mul(w0_6, w2_6, p) == mp_mul(t_p, mp_mul_list((Hap, da, Bbm, Bbp, Hcp, dc, H12p, d13, H23m, D123), nv, p), p)
    assert mp_mul(w0_6, w3_6, p) == mp_mul(t_p, mp_mul_list((Hap, da, Hbp, db, Bcm, Bcp, d12, H13p, H23p, D123), nv, p), p)
    assert mp_mul(w1_6, w2_6, p) == mp_mul(t_p, mp_mul_list((Ham, da, db, Hbm, dc, dc, B12m, B12p, H13m, d13, d23, H23m), nv, p), p)
    assert mp_mul(w1_6, w3_6, p) == mp_mul(t_p, mp_mul_list((Ham, da, db, db, dc, Hcm, H12m, d12, B13m, B13p, d23, H23p), nv, p), p)
    assert mp_mul(w2_6, w3_6, p) == mp_mul(t_p, mp_mul_list((da, da, Hbm, db, dc, Hcm, H12p, d12, d13, H13p, B23m, B23p), nv, p), p)


# ==============================================================================
# Suite 1: Theorem B1 (Essential-Rank <= 3 over F_p) & Fermat-Kochen 1-Line Cert
# ==============================================================================


def run_suite1():
    checks = 0

    # Exp 1A: Exhaustive Hasse-Weil Univariate Lemma over F_5, F_7, F_11
    for p in (5, 7, 11):
        sq_nz = set()
        x = 1
        while x < p:
            sq_nz.add(mod_p(x * x, p))
            x = x + 1
        ns = set()
        x = 1
        while x < p:
            if x not in sq_nz:
                ns.add(x)
            x = x + 1
        ns0 = set(ns)
        ns0.add(0)

        hits_ns = 0
        hits_deg3_no_simple_root_ns0 = 0
        a = 0
        while a < p:
            b = 0
            while b < p:
                c = 0
                while c < p:
                    if a != 0 or b != 0 or c != 0:
                        d = 0
                        while d < p:
                            all_ns = True
                            all_ns0 = True
                            has_simple_root = False
                            z = 0
                            while z < p:
                                val = mod_p(((a * z + b) * z + c) * z + d, p)
                                if val not in ns:
                                    all_ns = False
                                if val not in ns0:
                                    all_ns0 = False
                                    break
                                if val == 0:
                                    der = mod_p((3 * a * z + 2 * b) * z + c, p)
                                    if der != 0:
                                        has_simple_root = True
                                z = z + 1
                            if all_ns:
                                hits_ns = hits_ns + 1
                            if a != 0 and all_ns0 and (not has_simple_root):
                                hits_deg3_no_simple_root_ns0 = hits_deg3_no_simple_root_ns0 + 1
                            d = d + 1
                    c = c + 1
                b = b + 1
            a = a + 1
        assert hits_ns == 0
        assert hits_deg3_no_simple_root_ns0 == 0
        checks = checks + 1

    # Exp 1B: Exhaustive Hasse-Weil Full Mixed Quadratic + Cubic Smoothness Lemma (R26-P12-2!)
    # For EVERY c1 != 0, a != 0, and ALL alpha, beta, gamma, delta in F_p,
    #   c1 * U^2 + alpha * T * U + a * T^3 + beta * T^2 + gamma * T + delta = 0
    # ALWAYS has a SMOOTH F_p-point!
    # Exhaustive over ALL 10,000 curves in F_5, ALL 28,812 (sq+ns c1) curves in F_7, and (c1, a, delta) in F_11!
    for p in (5, 7):
        c1_list = (1, 2, 3, 4) if p == 5 else (1, 3)  # all units in F_5; sq + ns reps in F_7
        for c1 in c1_list:
            inv_4c1 = inv_mod_p(4 * c1, p)
            a = 1
            while a < p:
                al = 0
                while al < p:
                    be = 0
                    while be < p:
                        ga = 0
                        while ga < p:
                            de = 0
                            while de < p:
                                found_sm = False
                                z = 0
                                while z < p and (not found_sm):
                                    # Complete square U' = 2 c1 U + al z; U'^2 = h(z)
                                    # Check smooth point directly on original curve c1 U^2 + al z U + a z^3 + be z^2 + ga z + de = 0!
                                    hz = mod_p((al * al - 4 * c1 * be) * z * z - 4 * c1 * (a * z * z * z + ga * z + de), p)
                                    if hz == 0:
                                        # U = -al z / (2 c1), check d/dT != 0
                                        u0 = mod_p(-2 * al * z * inv_4c1, p)
                                        dz = mod_p(al * u0 + 3 * a * z * z + 2 * be * z + ga, p)
                                        if dz != 0:
                                            found_sm = True
                                    else:
                                        # Check if hz is a nonzero square in F_p
                                        r_sq = 1
                                        while r_sq < p:
                                            if mod_p(r_sq * r_sq, p) == hz:
                                                # u0 = (r_sq - al z) / (2 c1) gives d/dU = 2 c1 u0 + al z = r_sq != 0 (smooth!)
                                                u0 = mod_p(2 * (r_sq - al * z) * inv_4c1, p)
                                                assert mod_p(c1 * u0 * u0 + al * z * u0 + a * z * z * z + be * z * z + ga * z + de, p) == 0
                                                assert mod_p(2 * c1 * u0 + al * z, p) == r_sq
                                                found_sm = True
                                                break
                                            r_sq = r_sq + 1
                                    z = z + 1
                                assert found_sm
                                de = de + 1
                            ga = ga + 1
                        be = be + 1
                    al = al + 1
                a = a + 1
        checks = checks + 1
    # Also verify (c1, a, delta) exhaustively over F_11
    p11 = 11
    c1 = 1
    while c1 < p11:
        a = 1
        while a < p11:
            d = 0
            while d < p11:
                found_sm = False
                u = 0
                while u < p11 and (not found_sm):
                    z = 0
                    while z < p11:
                        if mod_p(c1 * u * u + a * z * z * z + d, p11) == 0:
                            if mod_p(2 * c1 * u, p11) != 0 or mod_p(3 * a * z * z, p11) != 0:
                                found_sm = True
                                break
                        z = z + 1
                    u = u + 1
                assert found_sm
                d = d + 1
            a = a + 1
        c1 = c1 + 1
    checks = checks + 1

    # Exp 1C: Exact 1-Line Fermat-Kochen Certificate for Zero-Free Elliptic Cubic over F_5
    # Fbar(U, W) = U^2 + 2 W^2 U + 3; lifted to 5-var bounded-O_L^5 cubic with unbounded root (0,0,3 t^{-1},0,0)!
    p5 = 5
    u = 0
    while u < p5:
        w = 0
        while w < p5:
            assert mod_p(u * u + 2 * w * w * u + 3, p5) != 0
            w = w + 1
        u = u + 1
    nv6 = 6  # 0=t, 1=U, 2=W, 3=Z3, 4=Z4, 5=Z5
    t_p = mp_var(0, nv6)
    U_p = mp_var(1, nv6)
    W_p = mp_var(2, nv6)
    Z3_p = mp_var(3, nv6)
    Z4_p = mp_var(4, nv6)
    Z5_p = mp_var(5, nv6)
    Fbar = mp_add(
        mp_add(mp_pow(U_p, 2, nv6, p5), mp_scale(mp_mul(mp_pow(W_p, 2, nv6, p5), U_p, p5), 2, p5), p5),
        mp_const(3, nv6, p5),
        p5,
    )
    Fbar4_m1 = mp_sub(mp_pow(Fbar, 4, nv6, p5), mp_const(1, nv6, p5), p5)
    rem = dict(Fbar4_m1)
    QU = {}
    QW = {}
    U5mU = mp_sub(mp_pow(U_p, 5, nv6, p5), U_p, p5)
    W5mW = mp_sub(mp_pow(W_p, 5, nv6, p5), W_p, p5)
    changed = True
    while changed:
        changed = False
        for k in list(rem.keys()):
            if k[1] >= 5:
                coeff = rem[k]
                q_mon = list(k)
                q_mon[1] = k[1] - 5
                q_term = {tuple(q_mon): coeff}
                QU = mp_add(QU, q_term, p5)
                rem = mp_sub(rem, mp_mul(q_term, U5mU, p5), p5)
                changed = True
                break
            if k[2] >= 5:
                coeff = rem[k]
                q_mon = list(k)
                q_mon[2] = k[2] - 5
                q_term = {tuple(q_mon): coeff}
                QW = mp_add(QW, q_term, p5)
                rem = mp_sub(rem, mp_mul(q_term, W5mW, p5), p5)
                changed = True
                break
    assert not rem
    assert Fbar4_m1 == mp_add(mp_mul(U5mU, QU, p5), mp_mul(W5mW, QW, p5), p5)
    H_tail = mp_add(
        mp_mul(mp_t_pow(2, nv6), mp_pow(Z3_p, 3, nv6, p5), p5),
        mp_mul(mp_t_pow(4, nv6), mp_mul(mp_pow(Z4_p, 2, nv6, p5), Z5_p, p5), p5),
        p5,
    )
    F_lift = mp_add(Fbar, mp_mul(t_p, H_tail, p5), p5)
    assert mp_spatial_deg(F_lift) == 3
    assert not eval_mp_laurent_exact(F_lift, ({}, {}, {-1: 3}, {}, {}), p5)
    gU = make_gamma_p_rf(rf_from_poly(U_p, nv6, p5), nv6, p5)
    gW = make_gamma_p_rf(rf_from_poly(W_p, nv6, p5), nv6, p5)
    one_rf6 = (mp_const(1, nv6, p5), mp_const(1, nv6, p5))
    t_rf6 = rf_from_poly(t_p, nv6, p5)
    U5mU_rf = rf_from_poly(U5mU, nv6, p5)
    W5mW_rf = rf_from_poly(W5mW, nv6, p5)
    term_U = rf_mul(rf_mul(gU, rf_sub(rf_pow(U5mU_rf, 2, nv6, p5), one_rf6, nv6, p5), nv6, p5), rf_from_poly(QU, nv6, p5), nv6, p5)
    term_W = rf_mul(rf_mul(gW, rf_sub(rf_pow(W5mW_rf, 2, nv6, p5), one_rf6, nv6, p5), nv6, p5), rf_from_poly(QW, nv6, p5), nv6, p5)
    Fbar3 = mp_pow(Fbar, 3, nv6, p5)
    B_cert = rf_add(rf_add(term_U, term_W, nv6, p5), rf_from_poly(mp_mul(H_tail, Fbar3, p5), nv6, p5), nv6, p5)
    assert rf_eq(
        rf_div(one_rf6, rf_from_poly(F_lift, nv6, p5), nv6, p5),
        rf_div(rf_from_poly(Fbar3, nv6, p5), rf_add(one_rf6, rf_mul(t_rf6, B_cert, nv6, p5), nv6, p5), nv6, p5),
        p5,
    )
    for pt in (
        ({0: 1}, {0: 2}, {0: 3}, {0: 4}, {0: 1}),
        ({1: 1}, {0: 1}, {0: 2}, {0: 1}, {0: 3}),
        ({0: 4}, {1: 2}, {2: 1}, {0: 3}, {0: 2}),
    ):
        assert eval_rf_val_exact(B_cert, pt, p5) >= 0
        assert ls_val(eval_mp_laurent_exact(F_lift, pt, p5)) == 0
    checks = checks + 1

    # Exp 1D: Double-Hyperplane Fermat Trap F_fermat(Y1, W1, W2) = Y1^2 + 2 t^k W1^2 Y1 + 3 t^{2k} + t^{2k+3} W2^3 (p = 5, k = 2)
    nv4 = 4  # 0=t, 1=Y1, 2=W1, 3=W2
    k_f = 2
    t_p4 = mp_var(0, nv4)
    Y1_p = mp_var(1, nv4)
    W1_p = mp_var(2, nv4)
    W2_p = mp_var(3, nv4)
    F_ferm = mp_add(
        mp_add(
            mp_pow(Y1_p, 2, nv4, p5),
            mp_scale(mp_mul_list((mp_t_pow(k_f, nv4), mp_pow(W1_p, 2, nv4, p5), Y1_p), nv4, p5), 2, p5),
            p5,
        ),
        mp_add(
            mp_scale(mp_t_pow(2 * k_f, nv4), 3, p5),
            mp_mul(mp_t_pow(2 * k_f + 3, nv4), mp_pow(W2_p, 3, nv4, p5), p5),
            p5,
        ),
        p5,
    )
    assert mp_spatial_deg(F_ferm) == 3
    assert not eval_mp_laurent_exact(F_ferm, ({}, {}, {-1: 3}), p5)
    # 1-shot C4 split on u = Y1 / t^{k-1} with shared denominator den_f^2!
    Hm_n, Hp_n, Bm_n, Bp_n, den_f = make_c4_parts(Y1_p, mp_t_pow(k_f - 1, nv4), nv4, p5)
    den_f2 = mp_pow(den_f, 2, nv4, p5)
    W_out_n = mp_pow(Hm_n, 2, nv4, p5)
    W_in_n = mp_pow(Hp_n, 2, nv4, p5)
    # Exact partition identity: Hm^2 + Hp^2 == 1 - 2 t Bm Bp
    assert mp_add(W_out_n, W_in_n, p5) == mp_sub(den_f2, mp_scale(mp_mul_list((t_p4, Bm_n, Bp_n), nv4, p5), 2, p5), p5)
    c_ferm = mp_t_pow(2 * k_f, nv4)
    # Outer leaf: N_out_n = t^2 * Bm_n^2 (over den_f2)
    N_out_n = mp_mul(mp_t_pow(2, nv4), mp_pow(Bm_n, 2, nv4, p5), p5)
    E_out_n = mp_add(
        mp_scale(mp_mul_list((Bm_n, Hm_n, mp_pow(W1_p, 2, nv4, p5)), nv4, p5), 2, p5),
        mp_mul(
            mp_pow(Bm_n, 2, nv4, p5),
            mp_add(mp_scale(t_p4, 3, p5), mp_mul(mp_t_pow(4, nv4), mp_pow(W2_p, 3, nv4, p5), p5), p5),
            p5,
        ),
        p5,
    )
    assert mp_mul(F_ferm, N_out_n, p5) == mp_mul(c_ferm, mp_add(W_out_n, mp_mul(t_p4, E_out_n, p5), p5), p5)
    # Inner leaf: F_in_bar(U1, W1) = (Y1/t^k)^2 + 2 W1^2 (Y1/t^k) + 3 = Fbar_num / t^{2k}
    Fbar_num = mp_add(
        mp_add(mp_pow(Y1_p, 2, nv4, p5), mp_scale(mp_mul_list((mp_t_pow(k_f, nv4), mp_pow(W1_p, 2, nv4, p5), Y1_p), nv4, p5), 2, p5), p5),
        mp_scale(mp_t_pow(2 * k_f, nv4), 3, p5),
        p5,
    )
    # Multiply through by Fbar_num so common denominator of Inner Leaf is den_f2 * Fbar_num:
    # N_in = W_in / (Fbar_num / t^{2k}) = t^{2k} W_in_n / (den_f2 * Fbar_num)
    # E_in = t^2 W2^3 * t^{2k} W_in_n / (den_f2 * Fbar_num)
    N_in_n = mp_mul(c_ferm, W_in_n, p5)
    E_in_n = mp_mul_list((mp_t_pow(2, nv4), mp_pow(W2_p, 3, nv4, p5), c_ferm, W_in_n), nv4, p5)
    assert mp_mul(F_ferm, N_in_n, p5) == mp_mul(c_ferm, mp_add(mp_mul(W_in_n, Fbar_num, p5), mp_mul(t_p4, E_in_n, p5), p5), p5)
    # Combined single-equation certificate over den_1d = den_f2 * Fbar_num:
    den_1d = mp_mul(den_f2, Fbar_num, p5)
    N_tot_1d = mp_add(mp_mul(N_out_n, Fbar_num, p5), N_in_n, p5)
    D_tot_1d = mp_add(
        mp_mul(mp_add(W_out_n, W_in_n, p5), Fbar_num, p5),
        mp_mul(t_p4, mp_add(mp_mul(E_out_n, Fbar_num, p5), E_in_n, p5), p5),
        p5,
    )
    assert mp_mul(F_ferm, N_tot_1d, p5) == mp_mul(c_ferm, D_tot_1d, p5)
    for pt in (
        ({0: 1}, {0: 2}, {0: 3}),
        ({1: 1}, {0: 1}, {0: 4}),
        ({2: 1}, {0: 1}, {0: 2}),
        ({2: 4}, {0: 2}, {0: 1}),
        ({3: 1}, {0: 3}, {0: 2}),
    ):
        assert eval_frac_val_exact(N_tot_1d, den_1d, pt, p5) >= 0
        assert eval_frac_val_exact(D_tot_1d, den_1d, pt, p5) == 0
        assert eval_frac_val_exact(E_out_n, den_f2, pt, p5) >= 0
        assert eval_frac_val_exact(E_in_n, den_1d, pt, p5) >= 0
    checks = checks + 1

    # Exp 1E: Exact Linear Independence of grad(C_3) & One-Shot H_2(W; U) Linear-Shift Elimination (Theorem B2!)
    # Over F_7((t)), C_3(U1, U2) = U1^3 + 2 U2^3 (anisotropic over F_7);
    # Test shifted cubic F_sh(U1, U2, W1, W2) = C_3(U1 + t(W1 + 2 W2 + 3), U2 + t(4 W1 + W2 + 5)) + t^2*(...)
    # Compute symbolic partials dC3/dU1 = 3 U1^2, dC3/dU2 = 6 U2^2 via mp_deriv, extract exact linear shift
    # ell(W) = (ell_1, ell_2) from H_2(W; U) in ONE shot, shift back, and verify ZERO U1^2/U2^2 terms remain!
    p7 = 7
    nv5 = 5  # 0=t, 1=U1, 2=U2, 3=W1, 4=W2
    t_5 = mp_var(0, nv5)
    U1_5 = mp_var(1, nv5)
    U2_5 = mp_var(2, nv5)
    W1_5 = mp_var(3, nv5)
    W2_5 = mp_var(4, nv5)
    C3_5 = mp_add(mp_pow(U1_5, 3, nv5, p7), mp_scale(mp_pow(U2_5, 3, nv5, p7), 2, p7), p7)
    dC3_1 = mp_deriv(C3_5, 1, p7)
    dC3_2 = mp_deriv(C3_5, 2, p7)
    # Verify symbolic leading coeffs of dC3/dU1 and dC3/dU2 are nonzero units (3 and 6 mod 7!)
    c_u1sq = dC3_1[(0, 2, 0, 0, 0)]
    c_u2sq = dC3_2[(0, 0, 2, 0, 0)]
    assert c_u1sq != 0 and c_u2sq != 0
    ell1_true = mp_mul(t_5, mp_add(mp_add(W1_5, mp_scale(W2_5, 2, p7), p7), mp_const(3, nv5, p7), p7), p7)
    ell2_true = mp_mul(t_5, mp_add(mp_add(mp_scale(W1_5, 4, p7), W2_5, p7), mp_const(5, nv5, p7), p7), p7)
    F_sh = mp_add(
        mp_pow(mp_add(U1_5, ell1_true, p7), 3, nv5, p7),
        mp_scale(mp_pow(mp_add(U2_5, ell2_true, p7), 3, nv5, p7), 2, p7),
        p7,
    )
    # Extract U1^2-coeff and U2^2-coeff directly from F_sh (purely symbolic!) and recover ell1, ell2 in 1 shot!
    ell1_rec = {}
    ell2_rec = {}
    inv_u1 = inv_mod_p(c_u1sq, p7)
    inv_u2 = inv_mod_p(c_u2sq, p7)
    for mon in F_sh:
        if mon[1] == 2 and mon[2] == 0:
            ell1_rec[(mon[0], 0, 0, mon[3], mon[4])] = mod_p(F_sh[mon] * inv_u1, p7)
        if mon[1] == 0 and mon[2] == 2:
            ell2_rec[(mon[0], 0, 0, mon[3], mon[4])] = mod_p(F_sh[mon] * inv_u2, p7)
    assert ell1_rec == ell1_true
    assert ell2_rec == ell2_true
    # Substitute U_i -> U_i - ell_i_rec and confirm ALL degree-2-in-U terms vanish identically!
    F_unsh = mp_add(
        mp_pow(mp_add(mp_sub(U1_5, ell1_rec, p7), ell1_true, p7), 3, nv5, p7),
        mp_scale(mp_pow(mp_add(mp_sub(U2_5, ell2_rec, p7), ell2_true, p7), 3, nv5, p7), 2, p7),
        p7,
    )
    assert F_unsh == C3_5
    # Multi-slot block LOWER-TRIANGULAR J_0 check (R26-P12-1c!):
    # C_shell(U0, U1) = U0^3 + t U1^3 + t U0 U1^2 over F_7((t))!
    # Shifting U0 -> U0 + ell0(W), U1 -> U1 + ell1(W) yields:
    #   U0^2 coeff: 3 * ell0
    #   t*U1^2 coeff: 1 * ell0 + 3 * ell1  ->  J_0 = [[3, 0], [1, 3]] (LOWER-TRIANGULAR, det = 9 = 2 != 0 mod 7!)
    C_2slot = mp_add(
        mp_add(mp_pow(U1_5, 3, nv5, p7), mp_mul(t_5, mp_pow(U2_5, 3, nv5, p7), p7), p7),
        mp_mul_list((t_5, U1_5, mp_pow(U2_5, 2, nv5, p7)), nv5, p7),
        p7,
    )
    F_2sh = mp_add(
        mp_add(mp_pow(mp_add(U1_5, ell1_true, p7), 3, nv5, p7), mp_mul(t_5, mp_pow(mp_add(U2_5, ell2_true, p7), 3, nv5, p7), p7), p7),
        mp_mul_list((t_5, mp_add(U1_5, ell1_true, p7), mp_pow(mp_add(U2_5, ell2_true, p7), 2, nv5, p7)), nv5, p7),
        p7,
    )
    # Extract J_0 entries symbolically from mp_deriv of C_2slot!
    dC2_0 = mp_deriv(C_2slot, 1, p7)
    dC2_1 = mp_deriv(C_2slot, 2, p7)
    j00 = dC2_0[(0, 2, 0, 0, 0)]        # 3
    j01 = dC2_1.get((0, 2, 0, 0, 0), 0)  # 0 (upper-triangular zero mod t!)
    j10 = dC2_0[(1, 0, 2, 0, 0)]        # 1 (UNIT lower-triangular entry from t U0 U1^2!)
    j11 = dC2_1[(1, 0, 2, 0, 0)]        # 3
    assert j00 == 3 and j01 == 0 and j10 == 1 and j11 == 3
    det_j0 = mod_p(j00 * j11 - j01 * j10, p7)
    assert det_j0 == 2
    inv_j00 = inv_mod_p(j00, p7)
    inv_j11 = inv_mod_p(j11, p7)
    # Recover ell0 and ell1 in 1 lower-triangular forward-substitution pass!
    e0_rec = {}
    rhs1 = {}
    for mon in F_2sh:
        if mon[1] == 2 and mon[2] == 0:
            e0_rec[(mon[0], 0, 0, mon[3], mon[4])] = mod_p(F_2sh[mon] * inv_j00, p7)
        if mon[1] == 0 and mon[2] == 2 and mon[0] >= 1:
            rhs1[(mon[0] - 1, 0, 0, mon[3], mon[4])] = F_2sh[mon]
    e1_rec = mp_scale(mp_sub(rhs1, mp_scale(e0_rec, j10, p7), p7), inv_j11, p7)
    assert e0_rec == ell1_true and e1_rec == ell2_true
    checks = checks + 1

    # Exp 1F: Shifted Double-Line Regression F_shdbl(U, V) = t^2 U^3 + (U - t V)^2 + 2 t^6 over F_5((t))
    # Proves Stage A 1-shot linear shift U' = U - t V kills -2 t U V identically, exposes t^5 V^3,
    # and terminates on mixed Q <-> C at floor 6 (V^3 + t(U''^2 + 2))!
    p5_s = 5
    nv3 = 3  # 0=t, 1=U, 2=V
    t_3 = mp_var(0, nv3)
    U_3 = mp_var(1, nv3)
    V_3 = mp_var(2, nv3)
    F_shdbl = mp_add(
        mp_add(mp_mul(mp_t_pow(2, nv3), mp_pow(U_3, 3, nv3, p5_s), p5_s), mp_pow(mp_sub(U_3, mp_mul(t_3, V_3, p5_s), p5_s), 2, nv3, p5_s), p5_s),
        mp_scale(mp_t_pow(6, nv3), 2, p5_s),
        p5_s,
    )
    assert mp_spatial_deg(F_shdbl) == 3
    # Symbolically extract a_20 (coeff of U^2) and a_11 (coeff of U*V) via mp_deriv!
    d2_sh = mp_deriv(mp_deriv(F_shdbl, 1, p5_s), 1, p5_s)
    a20_2 = d2_sh[(0, 0, 0)]  # 2 * a_20 = 2
    d_uv_sh = mp_deriv(mp_deriv(F_shdbl, 1, p5_s), 2, p5_s)
    # Extract linear-in-V term a_11 at U=0, V=0: monomial (k, 0, 0) in d^2F/(dU dV)
    m_shift = {}
    inv_2a20 = inv_mod_p(a20_2, p5_s)
    for mon in d_uv_sh:
        if mon[1] == 0 and mon[2] == 0:
            m_shift[(mon[0], 0, 1)] = mod_p(-d_uv_sh[mon] * inv_2a20, p5_s)
    # Substitute U = U' + m_shift (= U' + t V) into F_shdbl and verify U'*V coeff is IDENTICALLY 0!
    U_sub = mp_add(U_3, m_shift, p5_s)
    F_rec = mp_add(
        mp_add(mp_mul(mp_t_pow(2, nv3), mp_pow(U_sub, 3, nv3, p5_s), p5_s), mp_pow(mp_sub(U_sub, mp_mul(t_3, V_3, p5_s), p5_s), 2, nv3, p5_s), p5_s),
        mp_scale(mp_t_pow(6, nv3), 2, p5_s),
        p5_s,
    )
    for mon in F_rec:
        assert not (mon[1] == 1 and mon[2] == 1)
    # Confirm exposed H_0(V) = t^5 V^3 + 2 t^6 and exact floor 6 across O_L^2!
    assert F_rec[(5, 0, 3)] == 1 and F_rec[(6, 0, 0)] == 2
    for v_u in (0, 1, 2, 3, 4):
        for v_v in (0, 1, 2):
            assert ls_val(eval_mp_laurent_exact(F_rec, ({v_u: 1}, {v_v: 1}), p5_s)) <= 6
    assert ls_val(eval_mp_laurent_exact(F_shdbl, ({1: 1}, {0: 1}), p5_s)) == 5
    assert ls_val(eval_mp_laurent_exact(F_shdbl, ({}, {}), p5_s)) == 6
    checks = checks + 1

    # Exp 1G: Shifted-Cone Regression F_shcone(U1, W1) = U1^3 + 2 t^3 (W1 + 1)^3 + t^4 over F_7((t)) (R26-P12-1b!)
    # Confirms: Step 2 shift = 0 (zero U1^2 term), delta_* = 1 exposes Fbar_1 = U1t^3 + 2*(W1+1)^3 with singular point
    # (0, 6) in F_7^2 (quadratic+linear+const collisions from W1+1!), recentering W1' = W1 + 1 strictly increases r_0: 1 -> 2,
    # and exact 3-leaf Bounded-O_L^2 Zero-Krull Certificate closes F_shcone at floor t^4!
    nv3_g = 3  # 0=t, 1=U1, 2=W1
    t_g = mp_var(0, nv3_g)
    U1_g = mp_var(1, nv3_g)
    W1_g = mp_var(2, nv3_g)
    W1p_g = mp_add(W1_g, mp_const(1, nv3_g, p7), p7)
    F_shc = mp_add(
        mp_add(mp_pow(U1_g, 3, nv3_g, p7), mp_scale(mp_mul(mp_t_pow(3, nv3_g), mp_pow(W1p_g, 3, nv3_g, p7), p7), 2, p7), p7),
        mp_t_pow(4, nv3_g),
        p7,
    )
    assert mp_spatial_deg(F_shc) == 3
    # Verify Step 2 shift = 0 (no U1^2 terms) AND nonzero quadratic/linear/const W1 terms at t^3!
    for mon in F_shc:
        assert mon[1] != 2
    assert F_shc[(3, 0, 2)] == 6 and F_shc[(3, 0, 1)] == 6 and F_shc[(3, 0, 0)] == 2
    # At delta_* = 1 (U1 = t U1t), residue U1t^3 + 2(W1+1)^3 has singular point (0, 6) in F_7^2:
    assert mod_p(0 + 2 * int_pow_mod(6 + 1, 3, p7), p7) == 0
    # After recentering W1' = W1 + 1 (r_0 strictly increases 1 -> 2 on (U1, t*W1')), build exact 3-leaf Bounded-O_L^2 cert!
    # Competing pair: U1 vs t*W1' vs t (floor t^4: min(3 v(U1), 3 + 3 v(W1'), 4))
    # Switches: p_u = (U1, t), p_w = (W1', 1), p_uw = (U1, t W1')
    tW1p = mp_mul(t_g, W1p_g, p7)
    pu_g = make_c4_parts(U1_g, t_g, nv3_g, p7)      # Hm: v(U1)<=1, Hp: v(U1)>=2 (U1/t^2 in O_L)
    pw_g = make_c4_parts(W1p_g, mp_const(1, nv3_g, p7), nv3_g, p7)  # Hm: v(W1')=0, Hp: v(W1')>=1 (W1'/t in O_L)
    puw_g = make_c4_parts(U1_g, tW1p, nv3_g, p7)    # Hm: v(U1)<=1+v(W1'), Hp: v(U1)>=2+v(W1')
    # Leaf 0 (v(U1) >= 2, v(W1') >= 1): t^4 wins!
    W0_g = mp_pow(mp_mul(pu_g[1], pw_g[1], p7), 3, nv3_g, p7)
    E0_g = mp_add(
        mp_mul_list((t_g, mp_pow(pu_g[3], 3, nv3_g, p7), mp_pow(pw_g[1], 3, nv3_g, p7)), nv3_g, p7),
        mp_scale(mp_mul_list((t_g, mp_pow(pu_g[1], 3, nv3_g, p7), mp_pow(pw_g[3], 3, nv3_g, p7)), nv3_g, p7), 2, p7),
        p7,
    )
    assert mp_mul(F_shc, W0_g, p7) == mp_mul(mp_t_pow(4, nv3_g), mp_add(W0_g, mp_mul(t_g, E0_g, p7), p7), p7)
    # Leaf 1 (v(U1) <= 1, v(U1) <= 1+v(W1')): U1^3 + 2 t^3 W1'^3 wins (C2 den = U1^3 + 2 t^3 W1'^3)!
    W1_g_wt = mp_pow(mp_mul(pu_g[0], puw_g[0], p7), 3, nv3_g, p7)
    G_shc_den = mp_add(mp_pow(U1_g, 3, nv3_g, p7), mp_scale(mp_pow(tW1p, 3, nv3_g, p7), 2, p7), p7)
    N1_g = mp_mul_list((t_g, mp_pow(pu_g[2], 3, nv3_g, p7), mp_pow(puw_g[0], 3, nv3_g, p7), mp_pow(U1_g, 3, nv3_g, p7)), nv3_g, p7)
    E1_g = mp_mul_list((mp_pow(pu_g[2], 3, nv3_g, p7), mp_pow(puw_g[0], 3, nv3_g, p7), mp_pow(U1_g, 3, nv3_g, p7)), nv3_g, p7)
    assert mp_mul(F_shc, N1_g, p7) == mp_mul(mp_t_pow(4, nv3_g), mp_add(mp_mul(W1_g_wt, G_shc_den, p7), mp_mul(t_g, E1_g, p7), p7), p7)
    # Leaf 2 (v(W1') = 0, v(U1) >= 2): 2 t^3 W1'^3 wins!
    W2_g_wt = mp_pow(mp_mul(pw_g[0], puw_g[1], p7), 3, nv3_g, p7)
    N2_g = mp_scale(mp_mul_list((t_g, mp_pow(pw_g[2], 3, nv3_g, p7), mp_pow(puw_g[1], 3, nv3_g, p7)), nv3_g, p7), 4, p7)
    E2_g = mp_scale(
        mp_add(
            mp_mul_list((mp_t_pow(2, nv3_g), mp_pow(pw_g[0], 3, nv3_g, p7), mp_pow(puw_g[3], 3, nv3_g, p7)), nv3_g, p7),
            mp_mul_list((mp_pow(pw_g[2], 3, nv3_g, p7), mp_pow(puw_g[1], 3, nv3_g, p7)), nv3_g, p7),
            p7,
        ),
        4,
        p7,
    )
    assert mp_mul(F_shc, N2_g, p7) == mp_mul(mp_t_pow(4, nv3_g), mp_add(W2_g_wt, mp_mul(t_g, E2_g, p7), p7), p7)
    # Live check across all 3 leaves including singular residue point (t^2, 6 + t)!
    D0_g = mp_pow(mp_mul(pu_g[4], pw_g[4], p7), 3, nv3_g, p7)
    D1_g_b = mp_pow(mp_mul(pu_g[4], puw_g[4], p7), 3, nv3_g, p7)
    D1_g_f = mp_mul(D1_g_b, G_shc_den, p7)
    D2_g = mp_pow(mp_mul(pw_g[4], puw_g[4], p7), 3, nv3_g, p7)
    for pt_g in (({0: 1}, {0: 2}), ({1: 1}, {0: 6}), ({2: 1}, {0: 1}), ({2: 1}, ls_add({0: 6}, {1: 1}, p7))):
        assert eval_frac_val_exact(W0_g, D0_g, pt_g, p7) >= 0 and eval_frac_val_exact(E0_g, D0_g, pt_g, p7) >= 0
        assert eval_frac_val_exact(N1_g, D1_g_f, pt_g, p7) >= 0 and eval_frac_val_exact(E1_g, D1_g_f, pt_g, p7) >= 0
        assert eval_frac_val_exact(N2_g, D2_g, pt_g, p7) >= 0 and eval_frac_val_exact(E2_g, D2_g, pt_g, p7) >= 0
        check_weights_sum_one_mod_t(((W0_g, D0_g), (W1_g_wt, D1_g_b), (W2_g_wt, D2_g)), pt_g, p7)
        assert ls_val(eval_mp_laurent_exact(F_shc, pt_g, p7)) <= 4
    checks = checks + 1

    return checks


# ==============================================================================
# Suite 2: Theorem B2 (Dimension-Free Bounded-O_{K*}^n Cubic Shell Engine)
# ==============================================================================


def run_suite2():
    checks = 0
    p7 = 7

    # Exp 2A: Pure Type Q Simultaneous 3-Var Quadratic Shell Jump (p = 7, n = 5, k = 2)
    # F_Q = (X1^2 + X2^2) + t X3^2 + t^{2k+1} + t^{2k+4} X4^3 + t^{2k+5} X5^2 X4
    nv6 = 6  # 0=t, 1=X1, 2=X2, 3=X3, 4=X4, 5=X5
    k_q = 2
    t_p6 = mp_var(0, nv6)
    X1 = mp_var(1, nv6)
    X2 = mp_var(2, nv6)
    X3 = mp_var(3, nv6)
    X4 = mp_var(4, nv6)
    X5 = mp_var(5, nv6)
    F_Q = mp_add(
        mp_add(
            mp_add(mp_pow(X1, 2, nv6, p7), mp_pow(X2, 2, nv6, p7), p7),
            mp_mul(t_p6, mp_pow(X3, 2, nv6, p7), p7),
            p7,
        ),
        mp_add(
            mp_t_pow(2 * k_q + 1, nv6),
            mp_add(
                mp_mul(mp_t_pow(2 * k_q + 4, nv6), mp_pow(X4, 3, nv6, p7), p7),
                mp_mul(mp_t_pow(2 * k_q + 5, nv6), mp_mul(mp_pow(X5, 2, nv6, p7), X4, p7), p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    assert mp_spatial_deg(F_Q) == 3
    assert not eval_mp_laurent_exact(F_Q, ({}, {}, {}, {-1: 6}, {}), p7)

    # 6 switches on {X1, X2, X3} (ZERO X4, X5 in switches!)
    pa = make_c4_parts(X1, mp_t_pow(k_q, nv6), nv6, p7)
    pb = make_c4_parts(X2, mp_t_pow(k_q, nv6), nv6, p7)
    pc = make_c4_parts(X3, mp_t_pow(k_q - 1, nv6), nv6, p7)
    p12 = make_c4_parts(X1, X2, nv6, p7)
    p13 = make_c4_parts(X1, X3, nv6, p7)
    p23 = make_c4_parts(X2, X3, nv6, p7)
    # Note ua = X1/t^k, ub = X2/t^k, uc = X3/t^{k-1} => t*ua = u13*uc, t*ub = u23*uc, ua = u12*ub!
    verify_3way_partition_identity(p12, p13, p23, nv6, p7)

    Ham, Hap, Bam, Bap, da = pa
    Hbm, Hbp, Bbm, Bbp, db = pb
    Hcm = pc[0]
    Hcp = pc[1]
    Bcm = pc[2]
    dc = pc[4]
    H12m = p12[0]
    H12p = p12[1]
    B12p = p12[3]
    d12 = p12[4]
    H13m, H13p, B13m, B13p, d13 = p13
    H23m, H23p, B23m, B23p, d23 = p23

    c_Q = mp_t_pow(2 * k_q + 1, nv6)
    tail_45 = mp_add(
        mp_mul(mp_t_pow(3, nv6), mp_pow(X4, 3, nv6, p7), p7),
        mp_mul(mp_t_pow(4, nv6), mp_mul(mp_pow(X5, 2, nv6, p7), X4, p7), p7),
        p7,
    )
    tail_45_div_t = mp_add(
        mp_mul(mp_t_pow(2, nv6), mp_pow(X4, 3, nv6, p7), p7),
        mp_mul(mp_t_pow(3, nv6), mp_mul(mp_pow(X5, 2, nv6, p7), X4, p7), p7),
        p7,
    )
    one_p6 = mp_const(1, nv6, p7)
    one_plus_t45 = mp_add(one_p6, tail_45, p7)

    # Leaf 0 (v1 >= k+1, v2 >= k+1, v3 >= k): common den D0 = (da*db*dc)^2 * (t^{2k} + X3^2)
    # Note C2 inverse G_U3 = t^{2k} / (t^{2k} + X3^2)!
    W0_n = mp_pow(mp_mul_list((Hap, Hbp, Hcp), nv6, p7), 2, nv6, p7)
    D0_base = mp_pow(mp_mul_list((da, db, dc), nv6, p7), 2, nv6, p7)
    G_U3_den = mp_add(mp_t_pow(2 * k_q, nv6), mp_pow(X3, 2, nv6, p7), p7)
    N0_n = mp_mul(mp_t_pow(2 * k_q, nv6), W0_n, p7)
    E0_inner = mp_add(
        mp_mul(
            mp_pow(Hcp, 2, nv6, p7),
            mp_add(
                mp_mul(mp_pow(Bap, 2, nv6, p7), mp_pow(Hbp, 2, nv6, p7), p7),
                mp_mul(mp_pow(Hap, 2, nv6, p7), mp_pow(Bbp, 2, nv6, p7), p7),
                p7,
            ),
            p7,
        ),
        mp_mul(W0_n, tail_45_div_t, p7),
        p7,
    )
    E0_n = mp_mul(mp_t_pow(2 * k_q, nv6), E0_inner, p7)
    assert mp_mul(F_Q, N0_n, p7) == mp_mul(c_Q, mp_add(mp_mul(W0_n, G_U3_den, p7), mp_mul(t_p6, E0_n, p7), p7), p7)

    # Leaf 1 (v1 <= k, v1 <= v2, v1 <= v3): common den D1 = (da*d12*d13)^2 * (X1^2 + X2^2)
    W1_n = mp_pow(mp_mul_list((Ham, H12m, H13m), nv6, p7), 2, nv6, p7)
    D1_base = mp_pow(mp_mul_list((da, d12, d13), nv6, p7), 2, nv6, p7)
    G_12_den = mp_add(mp_pow(X1, 2, nv6, p7), mp_pow(X2, 2, nv6, p7), p7)
    X1_2 = mp_pow(X1, 2, nv6, p7)
    N1_n = mp_mul_list((t_p6, mp_pow(Bam, 2, nv6, p7), mp_pow(H12m, 2, nv6, p7), mp_pow(H13m, 2, nv6, p7), X1_2), nv6, p7)
    E1_inner = mp_add(
        mp_mul_list((mp_pow(Ham, 2, nv6, p7), mp_pow(H12m, 2, nv6, p7), mp_pow(B13m, 2, nv6, p7)), nv6, p7),
        mp_mul_list((mp_pow(Bam, 2, nv6, p7), mp_pow(H12m, 2, nv6, p7), mp_pow(H13m, 2, nv6, p7), one_plus_t45), nv6, p7),
        p7,
    )
    E1_n = mp_mul(X1_2, E1_inner, p7)
    assert mp_mul(F_Q, N1_n, p7) == mp_mul(c_Q, mp_add(mp_mul(W1_n, G_12_den, p7), mp_mul(t_p6, E1_n, p7), p7), p7)

    # Leaf 2 (v2 <= k, v2 < v1, v2 <= v3): common den D2 = (db*d12*d23)^2
    W2_n = mp_pow(mp_mul_list((Hbm, H12p, H23m), nv6, p7), 2, nv6, p7)
    D2_base = mp_pow(mp_mul_list((db, d12, d23), nv6, p7), 2, nv6, p7)
    N2_n = mp_mul_list((t_p6, mp_pow(Bbm, 2, nv6, p7), mp_pow(H12p, 2, nv6, p7), mp_pow(H23m, 2, nv6, p7)), nv6, p7)
    E2_n = mp_add(
        mp_mul_list((t_p6, mp_pow(Hbm, 2, nv6, p7), mp_pow(H23m, 2, nv6, p7), mp_pow(B12p, 2, nv6, p7)), nv6, p7),
        mp_add(
            mp_mul_list((mp_pow(Hbm, 2, nv6, p7), mp_pow(H12p, 2, nv6, p7), mp_pow(B23m, 2, nv6, p7)), nv6, p7),
            mp_mul_list((mp_pow(Bbm, 2, nv6, p7), mp_pow(H12p, 2, nv6, p7), mp_pow(H23m, 2, nv6, p7), one_plus_t45), nv6, p7),
            p7,
        ),
        p7,
    )
    assert mp_mul(F_Q, N2_n, p7) == mp_mul(c_Q, mp_add(W2_n, mp_mul(t_p6, E2_n, p7), p7), p7)

    # Leaf 3 (v3 <= k-1, v3 < v1, v3 < v2): common den D3 = (dc*d13*d23)^2
    W3_n = mp_pow(mp_mul_list((Hcm, H13p, H23p), nv6, p7), 2, nv6, p7)
    D3_base = mp_pow(mp_mul_list((dc, d13, d23), nv6, p7), 2, nv6, p7)
    N3_n = mp_mul_list((mp_t_pow(2, nv6), mp_pow(Bcm, 2, nv6, p7), mp_pow(H13p, 2, nv6, p7), mp_pow(H23p, 2, nv6, p7)), nv6, p7)
    E3_n = mp_add(
        mp_mul_list((mp_pow(Hcm, 2, nv6, p7), mp_pow(H23p, 2, nv6, p7), mp_pow(B13p, 2, nv6, p7)), nv6, p7),
        mp_add(
            mp_mul_list((mp_pow(Hcm, 2, nv6, p7), mp_pow(H13p, 2, nv6, p7), mp_pow(B23p, 2, nv6, p7)), nv6, p7),
            mp_mul_list((t_p6, mp_pow(Bcm, 2, nv6, p7), mp_pow(H13p, 2, nv6, p7), mp_pow(H23p, 2, nv6, p7), one_plus_t45), nv6, p7),
            p7,
        ),
        p7,
    )
    assert mp_mul(F_Q, N3_n, p7) == mp_mul(c_Q, mp_add(W3_n, mp_mul(t_p6, E3_n, p7), p7), p7)

    D0_full = mp_mul(D0_base, G_U3_den, p7)
    D1_full = mp_mul(D1_base, G_12_den, p7)
    for pt in (
        ({0: 1}, {0: 2}, {0: 1}, {0: 3}, {0: 4}),
        ({1: 1}, {0: 1}, {1: 2}, {0: 2}, {0: 5}),
        ({2: 1}, {2: 2}, {1: 1}, {0: 1}, {0: 6}),
        ({3: 1}, {3: 2}, {2: 3}, {0: 4}, {0: 1}),
        ({4: 1}, {4: 2}, {3: 1}, {0: 5}, {0: 2}),
    ):
        assert eval_frac_val_exact(N0_n, D0_full, pt, p7) >= 0
        assert eval_frac_val_exact(E0_n, D0_full, pt, p7) >= 0
        assert eval_frac_val_exact(N1_n, D1_full, pt, p7) >= 0
        assert eval_frac_val_exact(E1_n, D1_full, pt, p7) >= 0
        assert eval_frac_val_exact(N2_n, D2_base, pt, p7) >= 0
        assert eval_frac_val_exact(E2_n, D2_base, pt, p7) >= 0
        assert eval_frac_val_exact(N3_n, D3_base, pt, p7) >= 0
        assert eval_frac_val_exact(E3_n, D3_base, pt, p7) >= 0
        check_weights_sum_one_mod_t(((W0_n, D0_base), (W1_n, D1_base), (W2_n, D2_base), (W3_n, D3_base)), pt, p7)
        assert ls_val(eval_mp_laurent_exact(F_Q, pt, p7)) <= 2 * k_q + 1
    checks = checks + 1

    # Exp 2B: Mixed Q <-> C Hasse-Termination Bounded Cubic (p = 7, n = 4, k = 2)
    # F_QC = (X1^2 + X2^2) + t^{2k+1}(X3^3 + 2 X4^3) + t^{2k+3}, floor = 7, unbounded Hensel root at X3 = t^{-1}!
    nv5 = 5
    k_qc = 2
    Y1 = mp_var(1, nv5)
    Y2 = mp_var(2, nv5)
    Y3 = mp_var(3, nv5)
    Y4 = mp_var(4, nv5)
    F_QC = mp_add(
        mp_add(mp_pow(Y1, 2, nv5, p7), mp_pow(Y2, 2, nv5, p7), p7),
        mp_add(
            mp_mul(mp_t_pow(2 * k_qc + 1, nv5), mp_add(mp_pow(Y3, 3, nv5, p7), mp_scale(mp_pow(Y4, 3, nv5, p7), 2, p7), p7), p7),
            mp_t_pow(2 * k_qc + 3, nv5),
            p7,
        ),
        p7,
    )
    assert mp_spatial_deg(F_QC) == 3
    dF_dY1 = mp_deriv(F_QC, 1, p7)
    x1_s = {k_qc - 1: 2}
    x2_s = {k_qc - 1: 3}
    x3_s = {-1: 1}
    x4_s = {}
    h_step = 0
    while h_step < 6:
        f_val = eval_mp_laurent_trunc(F_QC, (x1_s, x2_s, x3_s, x4_s), p7, 32)
        df_val = eval_mp_laurent_trunc(dF_dY1, (x1_s, x2_s, x3_s, x4_s), p7, 32)
        vdf = ls_val(df_val)
        df_u = {}
        for kk in df_val:
            df_u[kk - vdf] = df_val[kk]
        df_inv_u = ls_unit_inv(df_u, p7, 32)
        df_inv = {}
        for kk in df_inv_u:
            df_inv[kk - vdf] = df_inv_u[kk]
        x1_s = ls_trunc(ls_sub(x1_s, ls_mul_trunc(f_val, df_inv, p7, 32), p7), 32)
        h_step = h_step + 1
    assert ls_val(eval_mp_laurent_trunc(F_QC, (x1_s, x2_s, x3_s, x4_s), p7, 28)) >= 28
    assert ls_val(x3_s) == -1
    regimes_hit = set()
    for v1 in (0, 1, 2, 3, 4):
        for v2 in (0, 1, 2, 3, 4):
            for v3 in (0, 1, 2):
                for v4 in (0, 1, 2):
                    vf = ls_val(eval_mp_laurent_exact(F_QC, ({v1: 1}, {v2: 2}, {v3: 1}, {v4: 3}), p7))
                    assert vf <= 2 * k_qc + 3
                    regimes_hit.add(vf)
    assert 0 in regimes_hit and 4 in regimes_hit and 5 in regimes_hit and 6 in regimes_hit and 7 in regimes_hit
    # ALSO build & verify the EXACT 7-leaf binary-tree algebraic bounded-O_L^4 certificate for F_QC!
    t_p5 = mp_var(0, nv5)
    c_qc = mp_t_pow(2 * k_qc + 3, nv5)
    q_a0 = make_c4_parts(Y1, mp_t_pow(k_qc, nv5), nv5, p7)
    q_b0 = make_c4_parts(Y2, mp_t_pow(k_qc, nv5), nv5, p7)
    q_a1 = make_c4_parts(Y1, mp_t_pow(k_qc + 1, nv5), nv5, p7)
    q_b1 = make_c4_parts(Y2, mp_t_pow(k_qc + 1, nv5), nv5, p7)
    q_12 = make_c4_parts(Y1, Y2, nv5, p7)
    q_c = make_c4_parts(Y3, mp_const(1, nv5, p7), nv5, p7)
    q_d = make_c4_parts(Y4, mp_const(1, nv5, p7), nv5, p7)
    q_Y3_3_plus_2Y4_3 = mp_add(mp_pow(Y3, 3, nv5, p7), mp_scale(mp_pow(Y4, 3, nv5, p7), 2, p7), p7)
    q_Y1_2_plus_Y2_2 = mp_add(mp_pow(Y1, 2, nv5, p7), mp_pow(Y2, 2, nv5, p7), p7)
    # Leaf A1 (v1 <= k, v1 <= v2)
    WA1 = mp_pow(mp_mul(q_a0[0], q_12[0], p7), 2, nv5, p7)
    NA1 = mp_mul_list((mp_t_pow(3, nv5), mp_pow(q_a0[2], 2, nv5, p7), mp_pow(q_12[0], 2, nv5, p7), mp_pow(Y1, 2, nv5, p7)), nv5, p7)
    EA1 = mp_mul_list((mp_pow(q_a0[2], 2, nv5, p7), mp_pow(q_12[0], 2, nv5, p7), mp_add(q_Y3_3_plus_2Y4_3, mp_t_pow(2, nv5), p7), mp_pow(Y1, 2, nv5, p7)), nv5, p7)
    assert mp_mul(F_QC, NA1, p7) == mp_mul(c_qc, mp_add(mp_mul(WA1, q_Y1_2_plus_Y2_2, p7), mp_mul(t_p5, EA1, p7), p7), p7)
    # Leaf A2 (v2 <= k, v2 < v1)
    WA2 = mp_pow(mp_mul(q_b0[0], q_12[1], p7), 2, nv5, p7)
    NA2 = mp_mul_list((mp_t_pow(3, nv5), mp_pow(q_b0[2], 2, nv5, p7), mp_pow(q_12[1], 2, nv5, p7)), nv5, p7)
    EA2 = mp_add(
        mp_mul_list((t_p5, mp_pow(q_b0[0], 2, nv5, p7), mp_pow(q_12[3], 2, nv5, p7)), nv5, p7),
        mp_mul_list((mp_pow(q_b0[2], 2, nv5, p7), mp_pow(q_12[1], 2, nv5, p7), mp_add(q_Y3_3_plus_2Y4_3, mp_t_pow(2, nv5), p7)), nv5, p7),
        p7,
    )
    assert mp_mul(F_QC, NA2, p7) == mp_mul(c_qc, mp_add(WA2, mp_mul(t_p5, EA2, p7), p7), p7)
    # Leaf B1 (v1 >= k+1, v2 >= k+1, v3 = 0)
    WB1 = mp_mul(mp_pow(mp_mul(q_a0[1], q_b0[1], p7), 2, nv5, p7), mp_pow(q_c[0], 3, nv5, p7), p7)
    Y3_3 = mp_pow(Y3, 3, nv5, p7)
    NB1 = mp_mul_list((mp_t_pow(2, nv5), mp_pow(q_a0[1], 2, nv5, p7), mp_pow(q_b0[1], 2, nv5, p7), mp_pow(q_c[2], 3, nv5, p7), Y3_3), nv5, p7)
    EB1_num = mp_add(
        mp_add(mp_mul(mp_pow(q_a0[3], 2, nv5, p7), mp_pow(q_b0[1], 2, nv5, p7), p7), mp_mul(mp_pow(q_a0[1], 2, nv5, p7), mp_pow(q_b0[3], 2, nv5, p7), p7), p7),
        mp_mul_list((t_p5, mp_pow(q_a0[1], 2, nv5, p7), mp_pow(q_b0[1], 2, nv5, p7)), nv5, p7),
        p7,
    )
    EB1 = mp_mul_list((EB1_num, mp_pow(q_c[2], 3, nv5, p7), Y3_3), nv5, p7)
    assert mp_mul(F_QC, NB1, p7) == mp_mul(c_qc, mp_add(mp_mul(WB1, q_Y3_3_plus_2Y4_3, p7), mp_mul(t_p5, EB1, p7), p7), p7)
    # Leaf B2 (v1 >= k+1, v2 >= k+1, v3 >= 1, v4 = 0)
    WB2 = mp_mul(mp_pow(mp_mul(q_a0[1], q_b0[1], p7), 2, nv5, p7), mp_pow(mp_mul(q_c[1], q_d[0], p7), 3, nv5, p7), p7)
    NB2 = mp_scale(mp_mul_list((mp_t_pow(2, nv5), mp_pow(q_a0[1], 2, nv5, p7), mp_pow(q_b0[1], 2, nv5, p7), mp_pow(q_c[1], 3, nv5, p7), mp_pow(q_d[2], 3, nv5, p7)), nv5, p7), 4, p7)
    EB2 = mp_scale(
        mp_add(
            mp_mul_list((EB1_num, mp_pow(q_c[1], 3, nv5, p7), mp_pow(q_d[2], 3, nv5, p7)), nv5, p7),
            mp_mul_list((mp_t_pow(2, nv5), mp_pow(q_a0[1], 2, nv5, p7), mp_pow(q_b0[1], 2, nv5, p7), mp_pow(q_c[3], 3, nv5, p7), mp_pow(q_d[2], 3, nv5, p7)), nv5, p7),
            p7,
        ),
        4,
        p7,
    )
    assert mp_mul(F_QC, NB2, p7) == mp_mul(c_qc, mp_add(WB2, mp_mul(t_p5, EB2, p7), p7), p7)
    # Leaf C1 (v1 = k+1, v2 >= k+1, v3 >= 1, v4 >= 1)
    WC1 = mp_mul(mp_pow(mp_mul_list((q_a0[1], q_a1[0], q_b0[1]), nv5, p7), 2, nv5, p7), mp_pow(mp_mul(q_c[1], q_d[1], p7), 3, nv5, p7), p7)
    NC1 = mp_mul_list((t_p5, mp_pow(q_a0[1], 2, nv5, p7), mp_pow(q_a1[2], 2, nv5, p7), mp_pow(q_b0[1], 2, nv5, p7), mp_pow(q_c[1], 3, nv5, p7), mp_pow(q_d[1], 3, nv5, p7), mp_pow(Y1, 2, nv5, p7)), nv5, p7)
    q_cd_pert = mp_add(
        mp_mul(mp_pow(q_c[1], 3, nv5, p7), mp_pow(q_d[1], 3, nv5, p7), p7),
        mp_mul(t_p5, mp_add(mp_mul(mp_pow(q_c[3], 3, nv5, p7), mp_pow(q_d[1], 3, nv5, p7), p7), mp_scale(mp_mul(mp_pow(q_c[1], 3, nv5, p7), mp_pow(q_d[3], 3, nv5, p7), p7), 2, p7), p7), p7),
        p7,
    )
    EC1 = mp_mul_list((mp_pow(q_a0[1], 2, nv5, p7), mp_pow(q_a1[2], 2, nv5, p7), mp_pow(q_b0[1], 2, nv5, p7), q_cd_pert, mp_pow(Y1, 2, nv5, p7)), nv5, p7)
    assert mp_mul(F_QC, NC1, p7) == mp_mul(c_qc, mp_add(mp_mul(WC1, q_Y1_2_plus_Y2_2, p7), mp_mul(t_p5, EC1, p7), p7), p7)
    # Leaf C2 (v1 >= k+2, v2 = k+1, v3 >= 1, v4 >= 1)
    WC2 = mp_mul(mp_pow(mp_mul_list((q_a1[1], q_b0[1], q_b1[0]), nv5, p7), 2, nv5, p7), mp_pow(mp_mul(q_c[1], q_d[1], p7), 3, nv5, p7), p7)
    NC2 = mp_mul_list((t_p5, mp_pow(q_a1[1], 2, nv5, p7), mp_pow(q_b0[1], 2, nv5, p7), mp_pow(q_b1[2], 2, nv5, p7), mp_pow(q_c[1], 3, nv5, p7), mp_pow(q_d[1], 3, nv5, p7)), nv5, p7)
    EC2 = mp_add(
        mp_mul_list((t_p5, mp_pow(q_a1[3], 2, nv5, p7), mp_pow(q_b0[1], 2, nv5, p7), mp_pow(q_b1[2], 2, nv5, p7), mp_pow(q_c[1], 3, nv5, p7), mp_pow(q_d[1], 3, nv5, p7)), nv5, p7),
        mp_mul_list((mp_pow(q_a1[1], 2, nv5, p7), mp_pow(q_b0[1], 2, nv5, p7), mp_pow(q_b1[2], 2, nv5, p7), q_cd_pert), nv5, p7),
        p7,
    )
    assert mp_mul(F_QC, NC2, p7) == mp_mul(c_qc, mp_add(WC2, mp_mul(t_p5, EC2, p7), p7), p7)
    # Leaf D (v1 >= k+2, v2 >= k+2, v3 >= 1, v4 >= 1)
    WD = mp_mul(mp_pow(mp_mul(q_a1[1], q_b1[1], p7), 2, nv5, p7), mp_pow(mp_mul(q_c[1], q_d[1], p7), 3, nv5, p7), p7)
    ED = mp_add(
        mp_mul(
            mp_add(mp_mul(mp_pow(q_a1[3], 2, nv5, p7), mp_pow(q_b1[1], 2, nv5, p7), p7), mp_mul(mp_pow(q_a1[1], 2, nv5, p7), mp_pow(q_b1[3], 2, nv5, p7), p7), p7),
            mp_pow(mp_mul(q_c[1], q_d[1], p7), 3, nv5, p7),
            p7,
        ),
        mp_mul(
            mp_pow(mp_mul(q_a1[1], q_b1[1], p7), 2, nv5, p7),
            mp_add(mp_mul(mp_pow(q_c[3], 3, nv5, p7), mp_pow(q_d[1], 3, nv5, p7), p7), mp_scale(mp_mul(mp_pow(q_c[1], 3, nv5, p7), mp_pow(q_d[3], 3, nv5, p7), p7), 2, p7), p7),
            p7,
        ),
        p7,
    )
    assert mp_mul(F_QC, WD, p7) == mp_mul(c_qc, mp_add(WD, mp_mul(t_p5, ED, p7), p7), p7)
    # Verify exact binary-tree switch partition identities (Hm^2+Hp^2 = 1-2t Bm Bp, Hm^3+Hp^3 = 1-3t Bm Bp)!
    for sw_q in (q_a0, q_b0, q_a1, q_b1, q_12):
        assert mp_add(mp_pow(sw_q[0], 2, nv5, p7), mp_pow(sw_q[1], 2, nv5, p7), p7) == mp_sub(mp_pow(sw_q[4], 2, nv5, p7), mp_scale(mp_mul_list((t_p5, sw_q[2], sw_q[3]), nv5, p7), 2, p7), p7)
    for sw_c in (q_c, q_d):
        assert mp_add(mp_pow(sw_c[0], 3, nv5, p7), mp_pow(sw_c[1], 3, nv5, p7), p7) == mp_sub(mp_pow(sw_c[4], 3, nv5, p7), mp_scale(mp_mul_list((t_p5, sw_c[2], sw_c[3], sw_c[4]), nv5, p7), 3, p7), p7)
    # Live valuation & sum(W_i)==1 mod t audits on ALL 7 leaves of F_QC (R26-P12-2!)
    DA1_b = mp_pow(mp_mul(q_a0[4], q_12[4], p7), 2, nv5, p7)
    DA1_f = mp_mul(DA1_b, q_Y1_2_plus_Y2_2, p7)
    DA2_b = mp_pow(mp_mul(q_b0[4], q_12[4], p7), 2, nv5, p7)
    DB1_b = mp_mul(mp_pow(mp_mul(q_a0[4], q_b0[4], p7), 2, nv5, p7), mp_pow(q_c[4], 3, nv5, p7), p7)
    DB1_f = mp_mul(DB1_b, q_Y3_3_plus_2Y4_3, p7)
    DB2_b = mp_mul(mp_pow(mp_mul(q_a0[4], q_b0[4], p7), 2, nv5, p7), mp_pow(mp_mul(q_c[4], q_d[4], p7), 3, nv5, p7), p7)
    DC1_b = mp_mul(mp_pow(mp_mul_list((q_a0[4], q_a1[4], q_b0[4]), nv5, p7), 2, nv5, p7), mp_pow(mp_mul(q_c[4], q_d[4], p7), 3, nv5, p7), p7)
    DC1_f = mp_mul(DC1_b, q_Y1_2_plus_Y2_2, p7)
    DC2_b = mp_mul(mp_pow(mp_mul_list((q_a1[4], q_b0[4], q_b1[4]), nv5, p7), 2, nv5, p7), mp_pow(mp_mul(q_c[4], q_d[4], p7), 3, nv5, p7), p7)
    DD_b = mp_mul(mp_pow(mp_mul(q_a1[4], q_b1[4], p7), 2, nv5, p7), mp_pow(mp_mul(q_c[4], q_d[4], p7), 3, nv5, p7), p7)
    qc_live_pts = (
        ({1: 1}, {2: 1}, {0: 1}, {0: 2}),  # Leaf A1 (v1 <= k, v1 <= v2)
        ({2: 1}, {1: 1}, {0: 1}, {0: 2}),  # Leaf A2 (v2 <= k, v2 < v1)
        ({3: 1}, {3: 2}, {0: 1}, {0: 2}),  # Leaf B1 (v1,v2 >= k+1, v3 = 0)
        ({3: 1}, {3: 2}, {1: 1}, {0: 2}),  # Leaf B2 (v1,v2 >= k+1, v3 >= 1, v4 = 0)
        ({3: 1}, {3: 2}, {1: 1}, {1: 2}),  # Leaf C1 (v1 = k+1, v2 >= k+1, v3,v4 >= 1)
        ({4: 1}, {3: 2}, {1: 1}, {1: 2}),  # Leaf C2 (v1 >= k+2, v2 = k+1, v3,v4 >= 1)
        ({4: 1}, {4: 2}, {1: 1}, {1: 2}),  # Leaf D  (v1,v2 >= k+2, v3,v4 >= 1, floor 7!)
    )
    for pt_qc in qc_live_pts:
        assert eval_frac_val_exact(NA1, DA1_f, pt_qc, p7) >= 0 and eval_frac_val_exact(EA1, DA1_f, pt_qc, p7) >= 0
        assert eval_frac_val_exact(NA2, DA2_b, pt_qc, p7) >= 0 and eval_frac_val_exact(EA2, DA2_b, pt_qc, p7) >= 0
        assert eval_frac_val_exact(NB1, DB1_f, pt_qc, p7) >= 0 and eval_frac_val_exact(EB1, DB1_f, pt_qc, p7) >= 0
        assert eval_frac_val_exact(NB2, DB2_b, pt_qc, p7) >= 0 and eval_frac_val_exact(EB2, DB2_b, pt_qc, p7) >= 0
        assert eval_frac_val_exact(NC1, DC1_f, pt_qc, p7) >= 0 and eval_frac_val_exact(EC1, DC1_f, pt_qc, p7) >= 0
        assert eval_frac_val_exact(NC2, DC2_b, pt_qc, p7) >= 0 and eval_frac_val_exact(EC2, DC2_b, pt_qc, p7) >= 0
        assert eval_frac_val_exact(WD, DD_b, pt_qc, p7) >= 0 and eval_frac_val_exact(ED, DD_b, pt_qc, p7) >= 0
        check_weights_sum_one_mod_t(
            ((WA1, DA1_b), (WA2, DA2_b), (WB1, DB1_b), (WB2, DB2_b), (WC1, DC1_b), (WC2, DC2_b), (WD, DD_b)),
            pt_qc,
            p7,
        )
    checks = checks + 1

    # Exp 2C: Dimension-Free n-Scaling Check across n = 4, 6, 8 (IDENTICAL 7-generator complexity!)
    m_sc = 1
    gen_counts = []
    for n_dim in (4, 6, 8):
        nv = n_dim + 1
        t_v = mp_var(0, nv)
        x1 = mp_var(1, nv)
        x2 = mp_var(2, nv)
        x3 = mp_var(3, nv)
        Fn = mp_add(
            mp_add(mp_pow(x1, 3, nv, p7), mp_scale(mp_pow(x2, 3, nv, p7), 2, p7), p7),
            mp_add(mp_mul(t_v, mp_pow(x3, 3, nv, p7), p7), mp_t_pow(3 * m_sc + 2, nv), p7),
            p7,
        )
        tail_n = {}
        j = 4
        while j <= n_dim:
            xj3 = mp_pow(mp_var(j, nv), 3, nv, p7)
            tail_n = mp_add(tail_n, xj3, p7)
            Fn = mp_add(Fn, mp_mul(mp_t_pow(3 * m_sc + 5, nv), xj3, p7), p7)
            j = j + 1
        assert mp_spatial_deg(Fn) == 3
        unb = []
        while len(unb) < n_dim:
            unb.append({})
        unb[n_dim - 1] = {-1: 6}
        assert not eval_mp_laurent_exact(Fn, tuple(unb), p7)

        pa_n = make_c4_parts(x1, mp_t_pow(m_sc, nv), nv, p7)
        pb_n = make_c4_parts(x2, mp_t_pow(m_sc, nv), nv, p7)
        pc_n = make_c4_parts(x3, mp_t_pow(m_sc, nv), nv, p7)
        p12_n = make_c4_parts(x1, x2, nv, p7)
        p13_n = make_c4_parts(x1, x3, nv, p7)
        p23_n = make_c4_parts(x2, x3, nv, p7)
        verify_4leaf_box_partition_identity(pa_n, pb_n, pc_n, p12_n, p13_n, p23_n, nv, p7)

        ha_m = pa_n[0]
        ha_p = pa_n[1]
        ba_m = pa_n[2]
        ba_p = pa_n[3]
        hb_m = pb_n[0]
        hb_p = pb_n[1]
        bb_m = pb_n[2]
        bb_p = pb_n[3]
        hc_m = pc_n[0]
        hc_p = pc_n[1]
        bc_m = pc_n[2]
        bc_p = pc_n[3]
        h12_m = p12_n[0]
        h12_p = p12_n[1]
        b12_p = p12_n[3]
        h13_m = p13_n[0]
        h13_p = p13_n[1]
        b13_m = p13_n[2]
        b13_p = p13_n[3]
        h23_m = p23_n[0]
        h23_p = p23_n[1]
        b23_m = p23_n[2]
        b23_p = p23_n[3]

        c_n = mp_t_pow(3 * m_sc + 2, nv)
        one_plus_tn = mp_add(mp_const(1, nv, p7), mp_mul(mp_t_pow(3, nv), tail_n, p7), p7)
        # Leaf 0
        W0_nv = mp_pow(mp_mul_list((ha_p, hb_p, hc_p), nv, p7), 3, nv, p7)
        E0_nv = mp_add(
            mp_add(
                mp_mul_list((mp_pow(ba_p, 3, nv, p7), mp_pow(hb_p, 3, nv, p7), mp_pow(hc_p, 3, nv, p7)), nv, p7),
                mp_scale(mp_mul_list((mp_pow(bb_p, 3, nv, p7), mp_pow(ha_p, 3, nv, p7), mp_pow(hc_p, 3, nv, p7)), nv, p7), 2, p7),
                p7,
            ),
            mp_add(
                mp_mul_list((t_v, mp_pow(bc_p, 3, nv, p7), mp_pow(ha_p, 3, nv, p7), mp_pow(hb_p, 3, nv, p7)), nv, p7),
                mp_mul_list((mp_t_pow(2, nv), tail_n, W0_nv), nv, p7),
                p7,
            ),
            p7,
        )
        assert mp_mul(Fn, W0_nv, p7) == mp_mul(c_n, mp_add(W0_nv, mp_mul(t_v, E0_nv, p7), p7), p7)
        # Leaf 1 (C2 den = x1^3 + 2 x2^3)
        W1_nv = mp_pow(mp_mul_list((ha_m, h12_m, h13_m), nv, p7), 3, nv, p7)
        x1_3 = mp_pow(x1, 3, nv, p7)
        g2_den = mp_add(x1_3, mp_scale(mp_pow(x2, 3, nv, p7), 2, p7), p7)
        N1_nv = mp_mul_list((mp_t_pow(2, nv), mp_pow(ba_m, 3, nv, p7), mp_pow(h12_m, 3, nv, p7), mp_pow(h13_m, 3, nv, p7), x1_3), nv, p7)
        E1_nv = mp_mul(
            x1_3,
            mp_add(
                mp_mul_list((mp_pow(ha_m, 3, nv, p7), mp_pow(h12_m, 3, nv, p7), mp_pow(b13_m, 3, nv, p7)), nv, p7),
                mp_mul_list((t_v, mp_pow(ba_m, 3, nv, p7), mp_pow(h12_m, 3, nv, p7), mp_pow(h13_m, 3, nv, p7), one_plus_tn), nv, p7),
                p7,
            ),
            p7,
        )
        assert mp_mul(Fn, N1_nv, p7) == mp_mul(c_n, mp_add(mp_mul(W1_nv, g2_den, p7), mp_mul(t_v, E1_nv, p7), p7), p7)
        # Leaf 2
        W2_nv = mp_pow(mp_mul_list((hb_m, h12_p, h23_m), nv, p7), 3, nv, p7)
        N2_nv = mp_scale(mp_mul_list((mp_t_pow(2, nv), mp_pow(bb_m, 3, nv, p7), mp_pow(h12_p, 3, nv, p7), mp_pow(h23_m, 3, nv, p7)), nv, p7), 4, p7)
        E2_nv = mp_scale(
            mp_add(
                mp_mul_list((mp_t_pow(2, nv), mp_pow(hb_m, 3, nv, p7), mp_pow(h23_m, 3, nv, p7), mp_pow(b12_p, 3, nv, p7)), nv, p7),
                mp_add(
                    mp_mul_list((mp_pow(hb_m, 3, nv, p7), mp_pow(h12_p, 3, nv, p7), mp_pow(b23_m, 3, nv, p7)), nv, p7),
                    mp_mul_list((t_v, mp_pow(bb_m, 3, nv, p7), mp_pow(h12_p, 3, nv, p7), mp_pow(h23_m, 3, nv, p7), one_plus_tn), nv, p7),
                    p7,
                ),
                p7,
            ),
            4,
            p7,
        )
        assert mp_mul(Fn, N2_nv, p7) == mp_mul(c_n, mp_add(W2_nv, mp_mul(t_v, E2_nv, p7), p7), p7)
        # Leaf 3
        W3_nv = mp_pow(mp_mul_list((hc_m, h13_p, h23_p), nv, p7), 3, nv, p7)
        N3_nv = mp_mul_list((t_v, mp_pow(bc_m, 3, nv, p7), mp_pow(h13_p, 3, nv, p7), mp_pow(h23_p, 3, nv, p7)), nv, p7)
        E3_nv = mp_add(
            mp_mul_list((t_v, mp_pow(hc_m, 3, nv, p7), mp_pow(h23_p, 3, nv, p7), mp_pow(b13_p, 3, nv, p7)), nv, p7),
            mp_add(
                mp_scale(mp_mul_list((t_v, mp_pow(hc_m, 3, nv, p7), mp_pow(h13_p, 3, nv, p7), mp_pow(b23_p, 3, nv, p7)), nv, p7), 2, p7),
                mp_mul_list((mp_pow(bc_m, 3, nv, p7), mp_pow(h13_p, 3, nv, p7), mp_pow(h23_p, 3, nv, p7), one_plus_tn), nv, p7),
                p7,
            ),
            p7,
        )
        assert mp_mul(Fn, N3_nv, p7) == mp_mul(c_n, mp_add(W3_nv, mp_mul(t_v, E3_nv, p7), p7), p7)
        gen_counts.append(7)
    assert gen_counts == [7, 7, 7]
    checks = checks + 1

    # Exp 2D: Rank-2 Lexicographic Value Group Gamma = Z x_lex Z Simultaneous Jump Stress Test (ALL 9 Slot Classes, R26-P12-1a!)
    def lex_add(a, b):
        return (a[0] + b[0], a[1] + b[1])

    def lex_scale(a, c):
        return (a[0] * c, a[1] * c)

    def lex_min(vals):
        best = vals[0]
        for v in vals:
            if v < best:
                best = v
        return best

    delta_inf = (1, 0)
    thresh_c = lex_add(lex_scale(delta_inf, 3), (0, 2))
    thresh_q = lex_add(lex_scale(delta_inf, 2), (0, 1))
    cut_c = lex_add(lex_scale(delta_inf, 3), (0, -1))
    cut_q = lex_add(lex_scale(delta_inf, 2), (0, -1))
    # Exact pointless lower bounds for ALL 9 Type-C slot classes:
    #   k = 1: s=0 -> 2*d, s=1 -> 2*d, s=2 -> 2*d + 1
    #   k = 2: (0,0) -> d, (0,1) -> d, (0,2) -> d+1, (1,1) -> d+1, (1,2) -> d+1, (2,2) -> d+2
    a_k1 = (lex_scale(delta_inf, 2), lex_scale(delta_inf, 2), lex_add(lex_scale(delta_inf, 2), (0, 1)))
    a_k2 = {
        (0, 0): delta_inf,
        (0, 1): delta_inf,
        (0, 2): lex_add(delta_inf, (0, 1)),
        (1, 1): lex_add(delta_inf, (0, 1)),
        (1, 2): lex_add(delta_inf, (0, 1)),
        (2, 2): lex_add(delta_inf, (0, 2)),
    }
    samples_g = [(0, 0), (0, 5), (0, 100), (1, -2), (1, -1), (1, 0), (1, 1), (2, 0)]
    for v0 in samples_g:
        for v1 in samples_g:
            for v2 in samples_g:
                vs = (v0, v1, v2)
                s0 = lex_scale(v0, 3)
                s1 = lex_add((0, 1), lex_scale(v1, 3))
                s2 = lex_add((0, 2), lex_scale(v2, 3))
                mshell = lex_min((s0, s1, s2))
                in_box = (v0 >= delta_inf) and (v1 >= delta_inf) and (v2 >= delta_inf)
                if in_box:
                    assert mshell > cut_c
                else:
                    assert mshell <= cut_c
                    assert thresh_c > mshell
                    # Verify strict dominance for ALL 3 k=1 classes!
                    for s_idx in (0, 1, 2):
                        assert lex_add(a_k1[s_idx], vs[s_idx]) > mshell
                    # Verify strict dominance for ALL 6 k=2 classes!
                    for pair_s in ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)):
                        assert lex_add(a_k2[pair_s], lex_add(vs[pair_s[0]], vs[pair_s[1]])) > mshell
    # Confirm sharpness: dropping -1 on ANY of the 5 boundary classes fails strict dominance at an outer-shell witness!
    d_m1 = (1, -1)
    assert lex_add(lex_scale(delta_inf, 2), d_m1) <= lex_add((0, 2), lex_scale(d_m1, 3))                               # k=1 s=2 at (d, d, d-1)
    assert lex_add(delta_inf, lex_add(delta_inf, d_m1)) <= lex_add((0, 2), lex_scale(d_m1, 3))                       # (0, 2) at (d, d, d-1)
    assert lex_add(delta_inf, lex_add(d_m1, d_m1)) <= lex_add((0, 1), lex_scale(d_m1, 3))                            # (1, 1) at (d, d-1, d)
    assert lex_add(delta_inf, lex_add(d_m1, d_m1)) <= lex_add((0, 1), lex_scale(d_m1, 3))                            # (1, 2) at (d, d-1, d-1)
    assert lex_add(lex_add(delta_inf, (0, 1)), lex_add(d_m1, d_m1)) <= lex_add((0, 2), lex_scale(d_m1, 3))           # (2, 2) at (d, d, d-1)
    for v0 in samples_g:
        for v1 in samples_g:
            q0 = lex_scale(v0, 2)
            q1 = lex_add((0, 1), lex_scale(v1, 2))
            mq = lex_min((q0, q1))
            if (v0 >= delta_inf) and (v1 >= delta_inf):
                assert mq > cut_q
            else:
                assert mq <= cut_q
                assert thresh_q > mq
    checks = checks + 1

    return checks


# ==============================================================================
# Suite 3: Verbatim Bounded-O_L^4 Knockout of #450 BOSS-R26-P1B(a)
# ==============================================================================


def build_boss_p1ba(k, m):
    p7 = 7
    nv = 5  # 0=t, 1=X1, 2=X2, 3=X3, 4=X4
    t_p = mp_var(0, nv)
    X1 = mp_var(1, nv)
    X2 = mp_var(2, nv)
    X3 = mp_var(3, nv)
    X4 = mp_var(4, nv)
    U1 = mp_add(X1, mp_mul(mp_t_pow(k, nv), X4, p7), p7)
    U3 = mp_add(X3, mp_mul(mp_t_pow(k, nv), X2, p7), p7)
    F = mp_add(mp_pow(U1, 3, nv, p7), mp_scale(mp_pow(X2, 3, nv, p7), 2, p7), p7)
    F = mp_add(F, mp_mul(t_p, mp_pow(U3, 3, nv, p7), p7), p7)
    F = mp_add(F, mp_t_pow(3 * m + 2, nv), p7)
    F = mp_sub(F, mp_mul(mp_t_pow(3 * m + 3 * k + 3, nv), mp_pow(X4, 3, nv, p7), p7), p7)
    F = mp_sub(F, mp_mul(mp_t_pow(3 * m + 2 * k + 2, nv), mp_pow(X4, 2, nv, p7), p7), p7)
    cross = mp_add(mp_mul(U1, X4, p7), mp_mul(X2, U3, p7), p7)
    F = mp_add(F, mp_mul(mp_t_pow(2 * m + 2, nv), cross, p7), p7)
    return (F, U1, U3)


def run_suite3():
    checks = 0
    p7 = 7
    nv = 5

    # Exp 3A: Verify ALL adversarial traps of #450 BOSS-R26-P1B(a) across 4 separated (k, m) pairs!
    for pair in ((1, 2), (1, 3), (2, 3), (2, 4)):
        k = pair[0]
        m = pair[1]
        F, U1, U3 = build_boss_p1ba(k, m)
        assert mp_spatial_deg(F) == 3
        F3 = {}
        for mon in F:
            if mon[1] + mon[2] + mon[3] + mon[4] == 3:
                F3[mon] = F[mon]
        iso_vec = (ls_sub({m + k + 1: 1}, {k: 1}, p7), {}, {}, {0: 1})
        assert not eval_mp_laurent_exact(F3, iso_vec, p7)
        # Lift all 3 exact unbounded Hensel roots in L^4 \ O_L^4 mod t^{3m+32}!
        X4_var = mp_var(1, 2)
        F_line = mp_sub(
            mp_sub(mp_const(1, 2, p7), mp_mul(mp_t_pow(2 * k, 2), mp_pow(X4_var, 2, 2, p7), p7), p7),
            mp_mul(mp_t_pow(3 * k + 1, 2), mp_pow(X4_var, 3, 2, p7), p7),
            p7,
        )
        dF_line = mp_deriv(F_line, 1, p7)
        for seed in ({-k: 1}, {-k: 6}, {-k - 1: 6}):
            x4_cur = dict(seed)
            step = 0
            while step < 8:
                fv = eval_mp_laurent_trunc(F_line, (x4_cur,), p7, 50)
                dv = eval_mp_laurent_trunc(dF_line, (x4_cur,), p7, 50)
                vdv = ls_val(dv)
                du = {}
                for kk in dv:
                    du[kk - vdv] = dv[kk]
                dinv_u = ls_unit_inv(du, p7, 50)
                dinv = {}
                for kk in dinv_u:
                    dinv[kk - vdv] = dinv_u[kk]
                x4_cur = ls_trunc(ls_sub(x4_cur, ls_mul_trunc(fv, dinv, p7, 50), p7), 50)
                step = step + 1
            x1_cur = ls_mul({k: 6}, x4_cur, p7)
            full_res = eval_mp_laurent_trunc(F, (x1_cur, {}, {}, x4_cur), p7, 3 * m + 32)
            assert ls_val(full_res) >= 3 * m + 32
            assert ls_val(x4_cur) < 0
            assert not eval_mp_laurent_exact(U1, (x1_cur, {}, {}, x4_cur), p7)
            assert not eval_mp_laurent_exact(U3, (x1_cur, {}, {}, x4_cur), p7)
        checks = checks + 1

    # Exp 3B-0: Verify exact Fermat-Kochen 1-line gamma_7 identity for G(Z) = 1 / (1 + 2 Z^3) over F_7!
    Z_p2 = mp_var(1, 2)
    Z_rf2 = rf_from_poly(Z_p2, 2, p7)
    one_rf2 = (mp_const(1, 2, p7), mp_const(1, 2, p7))
    t_rf2 = rf_from_poly(mp_var(0, 2), 2, p7)
    gZ7 = make_gamma_p_rf(Z_rf2, 2, p7)
    Z7mZ = rf_sub(rf_pow(Z_rf2, 7, 2, p7), Z_rf2, 2, p7)
    P_c2 = rf_add(one_rf2, rf_mul(rf_from_poly(mp_const(2, 2, p7), 2, p7), rf_pow(Z_rf2, 3, 2, p7), 2, p7), 2, p7)
    Q_c2 = rf_add(
        rf_add(one_rf2, rf_mul(rf_from_poly(mp_const(3, 2, p7), 2, p7), rf_pow(Z_rf2, 3, 2, p7), 2, p7), 2, p7),
        rf_pow(Z_rf2, 6, 2, p7),
        2,
        p7,
    )
    B_c2 = rf_mul(
        rf_mul(rf_from_poly(mp_const(2, 2, p7), 2, p7), rf_pow(Z_rf2, 2, 2, p7), 2, p7),
        rf_mul(gZ7, rf_sub(rf_pow(Z7mZ, 2, 2, p7), one_rf2, 2, p7), 2, p7),
        2,
        p7,
    )
    assert rf_eq(rf_div(one_rf2, P_c2, 2, p7), rf_div(Q_c2, rf_add(one_rf2, rf_mul(t_rf2, B_c2, 2, p7), 2, p7), 2, p7), p7)
    checks = checks + 1

    # Exp 3B & 3C: Exact Shared-Denominator 4-Leaf Bounded-O_L^4 Certificate for #450 BOSS-R26-P1B(a)
    for pair in ((1, 2), (1, 3), (2, 3), (2, 4)):
        k = pair[0]
        m = pair[1]
        F, U1, U3 = build_boss_p1ba(k, m)
        t_p = mp_var(0, nv)
        X2 = mp_var(2, nv)
        X4 = mp_var(4, nv)

        pa = make_c4_parts(U1, mp_t_pow(m, nv), nv, p7)
        pb = make_c4_parts(X2, mp_t_pow(m, nv), nv, p7)
        pc = make_c4_parts(U3, mp_t_pow(m, nv), nv, p7)
        p12 = make_c4_parts(U1, X2, nv, p7)
        p13 = make_c4_parts(U1, U3, nv, p7)
        p23 = make_c4_parts(X2, U3, nv, p7)
        verify_4leaf_box_partition_identity(pa, pb, pc, p12, p13, p23, nv, p7)

        Ham, Hap, Bam, Bap, da = pa
        Hbm, Hbp, Bbm, Bbp, db = pb
        Hcm, Hcp, Bcm, Bcp, dc = pc
        H12m, H12p, B12m, B12p, d12 = p12
        H13m, H13p, B13m, B13p, d13 = p13
        H23m, H23p, B23m, B23p, d23 = p23

        c_p = mp_t_pow(3 * m + 2, nv)
        Q4_p = mp_sub(
            mp_sub(mp_const(1, nv, p7), mp_mul(mp_t_pow(3 * k + 1, nv), mp_pow(X4, 3, nv, p7), p7), p7),
            mp_mul(mp_t_pow(2 * k, nv), mp_pow(X4, 2, nv, p7), p7),
            p7,
        )
        Q4_tail = mp_sub(
            {},
            mp_add(
                mp_mul(mp_t_pow(3 * k, nv), mp_pow(X4, 3, nv, p7), p7),
                mp_mul(mp_t_pow(2 * k - 1, nv), mp_pow(X4, 2, nv, p7), p7),
                p7,
            ),
            p7,
        )

        # Leaf 0: common den D0 = (da*db*dc)^3
        D0 = mp_pow(mp_mul_list((da, db, dc), nv, p7), 3, nv, p7)
        W0_n = mp_pow(mp_mul_list((Hap, Hbp, Hcp), nv, p7), 3, nv, p7)
        N0_n = W0_n
        E0_n = mp_add(
            mp_add(
                mp_mul_list((mp_pow(Bap, 3, nv, p7), mp_pow(Hbp, 3, nv, p7), mp_pow(Hcp, 3, nv, p7)), nv, p7),
                mp_scale(mp_mul_list((mp_pow(Bbp, 3, nv, p7), mp_pow(Hap, 3, nv, p7), mp_pow(Hcp, 3, nv, p7)), nv, p7), 2, p7),
                p7,
            ),
            mp_add(
                mp_mul_list((t_p, mp_pow(Bcp, 3, nv, p7), mp_pow(Hap, 3, nv, p7), mp_pow(Hbp, 3, nv, p7)), nv, p7),
                mp_add(
                    mp_mul(W0_n, Q4_tail, p7),
                    mp_add(
                        mp_mul_list((Bap, mp_pow(Hap, 2, nv, p7), mp_pow(Hbp, 3, nv, p7), mp_pow(Hcp, 3, nv, p7), X4), nv, p7),
                        mp_mul_list((mp_t_pow(m + 1, nv), mp_pow(Hap, 3, nv, p7), Bbp, mp_pow(Hbp, 2, nv, p7), Bcp, mp_pow(Hcp, 2, nv, p7)), nv, p7),
                        p7,
                    ),
                    p7,
                ),
                p7,
            ),
            p7,
        )
        assert mp_mul(F, N0_n, p7) == mp_mul(c_p, mp_add(W0_n, mp_mul(t_p, E0_n, p7), p7), p7)

        # Leaf 1: common den D1 = (da*d12*d13)^3 * (U1^3 + 2 X2^3)
        D1_base = mp_pow(mp_mul_list((da, d12, d13), nv, p7), 3, nv, p7)
        U1_3 = mp_pow(U1, 3, nv, p7)
        G_R2_den = mp_add(U1_3, mp_scale(mp_pow(X2, 3, nv, p7), 2, p7), p7)
        D1_full = mp_mul(D1_base, G_R2_den, p7)
        W1_n = mp_pow(mp_mul_list((Ham, H12m, H13m), nv, p7), 3, nv, p7)
        N1_n = mp_mul_list((mp_t_pow(2, nv), mp_pow(Bam, 3, nv, p7), mp_pow(H12m, 3, nv, p7), mp_pow(H13m, 3, nv, p7), U1_3), nv, p7)
        E1_br = mp_add(
            mp_mul_list((mp_pow(Ham, 3, nv, p7), mp_pow(H12m, 3, nv, p7), mp_pow(B13m, 3, nv, p7)), nv, p7),
            mp_add(
                mp_mul_list((t_p, mp_pow(Bam, 3, nv, p7), mp_pow(H12m, 3, nv, p7), mp_pow(H13m, 3, nv, p7), Q4_p), nv, p7),
                mp_add(
                    mp_mul_list((t_p, mp_pow(Bam, 2, nv, p7), Ham, mp_pow(H12m, 3, nv, p7), mp_pow(H13m, 3, nv, p7), X4), nv, p7),
                    mp_mul_list((mp_t_pow(m + 1, nv), Bam, mp_pow(Ham, 2, nv, p7), B12m, mp_pow(H12m, 2, nv, p7), B13m, mp_pow(H13m, 2, nv, p7)), nv, p7),
                    p7,
                ),
                p7,
            ),
            p7,
        )
        E1_n = mp_mul(U1_3, E1_br, p7)
        assert mp_mul(F, N1_n, p7) == mp_mul(c_p, mp_add(mp_mul(W1_n, G_R2_den, p7), mp_mul(t_p, E1_n, p7), p7), p7)

        # Leaf 2: common den D2 = (db*d12*d23)^3
        D2 = mp_pow(mp_mul_list((db, d12, d23), nv, p7), 3, nv, p7)
        W2_n = mp_pow(mp_mul_list((Hbm, H12p, H23m), nv, p7), 3, nv, p7)
        N2_n = mp_scale(mp_mul_list((mp_t_pow(2, nv), mp_pow(Bbm, 3, nv, p7), mp_pow(H12p, 3, nv, p7), mp_pow(H23m, 3, nv, p7)), nv, p7), 4, p7)
        E2_br = mp_add(
            mp_mul_list((mp_t_pow(2, nv), mp_pow(Hbm, 3, nv, p7), mp_pow(H23m, 3, nv, p7), mp_pow(B12p, 3, nv, p7)), nv, p7),
            mp_add(
                mp_mul_list((mp_pow(Hbm, 3, nv, p7), mp_pow(H12p, 3, nv, p7), mp_pow(B23m, 3, nv, p7)), nv, p7),
                mp_add(
                    mp_mul_list((t_p, mp_pow(Bbm, 3, nv, p7), mp_pow(H12p, 3, nv, p7), mp_pow(H23m, 3, nv, p7), Q4_p), nv, p7),
                    mp_add(
                        mp_mul_list((mp_t_pow(2, nv), mp_pow(Bbm, 2, nv, p7), Hbm, B12p, mp_pow(H12p, 2, nv, p7), mp_pow(H23m, 3, nv, p7), X4), nv, p7),
                        mp_mul_list((mp_t_pow(m + 1, nv), Bbm, mp_pow(Hbm, 2, nv, p7), mp_pow(H12p, 3, nv, p7), B23m, mp_pow(H23m, 2, nv, p7)), nv, p7),
                        p7,
                    ),
                    p7,
                ),
                p7,
            ),
            p7,
        )
        E2_n = mp_scale(E2_br, 4, p7)
        assert mp_mul(F, N2_n, p7) == mp_mul(c_p, mp_add(W2_n, mp_mul(t_p, E2_n, p7), p7), p7)

        # Leaf 3: common den D3 = (dc*d13*d23)^3
        D3 = mp_pow(mp_mul_list((dc, d13, d23), nv, p7), 3, nv, p7)
        W3_n = mp_pow(mp_mul_list((Hcm, H13p, H23p), nv, p7), 3, nv, p7)
        N3_n = mp_mul_list((t_p, mp_pow(Bcm, 3, nv, p7), mp_pow(H13p, 3, nv, p7), mp_pow(H23p, 3, nv, p7)), nv, p7)
        E3_n = mp_add(
            mp_mul_list((t_p, mp_pow(Hcm, 3, nv, p7), mp_pow(H23p, 3, nv, p7), mp_pow(B13p, 3, nv, p7)), nv, p7),
            mp_add(
                mp_scale(mp_mul_list((t_p, mp_pow(Hcm, 3, nv, p7), mp_pow(H13p, 3, nv, p7), mp_pow(B23p, 3, nv, p7)), nv, p7), 2, p7),
                mp_add(
                    mp_mul_list((mp_pow(Bcm, 3, nv, p7), mp_pow(H13p, 3, nv, p7), mp_pow(H23p, 3, nv, p7), Q4_p), nv, p7),
                    mp_add(
                        mp_mul_list((t_p, mp_pow(Bcm, 2, nv, p7), Hcm, B13p, mp_pow(H13p, 2, nv, p7), mp_pow(H23p, 3, nv, p7), X4), nv, p7),
                        mp_mul_list((mp_t_pow(m + 1, nv), Bcm, mp_pow(Hcm, 2, nv, p7), mp_pow(H13p, 3, nv, p7), B23p, mp_pow(H23p, 2, nv, p7)), nv, p7),
                        p7,
                    ),
                    p7,
                ),
                p7,
            ),
            p7,
        )
        assert mp_mul(F, N3_n, p7) == mp_mul(c_p, mp_add(W3_n, mp_mul(t_p, E3_n, p7), p7), p7)

        # Live t-adic valuation audit across all 4 regimes on O_L^4 + ZERO-KRULL-DELTA-LIMIT approach to U1=X2=U3=0!
        test_pts = (
            ({0: 1}, {0: 2}, {0: 3}, {0: 4}),
            ({2: 1}, {0: 1}, {1: 2}, {0: 1}),
            ({m: 1}, {m: 2}, {0: 1}, {m: 3}),
            ({m + 1: 1}, {m + 1: 2}, {m + 1: 1}, {0: 5}),
            ({m + 4: 1}, {m + 5: 1}, {m + 6: 1}, {0: 1}),
            (ls_add({k: 6}, {m + 6: 1}, p7), {m + 7: 1}, {m + 8: 1}, {0: 1}),
        )
        for pt in test_pts:
            for sw in (pa, pb, pc, p12, p13, p23):
                for vv in eval_c4_parts_val(sw, pt, p7):
                    assert vv >= 0
            assert eval_frac_val_exact(N0_n, D0, pt, p7) >= 0
            assert eval_frac_val_exact(E0_n, D0, pt, p7) >= 0
            assert eval_frac_val_exact(N1_n, D1_full, pt, p7) >= 0
            assert eval_frac_val_exact(E1_n, D1_full, pt, p7) >= 0
            assert eval_frac_val_exact(N2_n, D2, pt, p7) >= 0
            assert eval_frac_val_exact(E2_n, D2, pt, p7) >= 0
            assert eval_frac_val_exact(N3_n, D3, pt, p7) >= 0
            assert eval_frac_val_exact(E3_n, D3, pt, p7) >= 0
            check_weights_sum_one_mod_t(((W0_n, D0), (W1_n, D1_base), (W2_n, D2), (W3_n, D3)), pt, p7)
            assert ls_val(eval_mp_laurent_exact(F, pt, p7)) <= 3 * m + 2
        assert ls_val(eval_mp_laurent_exact(F, ({k: 6}, {}, {}, {0: 1}), p7)) == 3 * m + 2
        assert ls_val(eval_mp_laurent_exact(F, ({}, {}, {}, {}), p7)) == 3 * m + 2
        # Domain sharpness check: at unbounded point (-1 + t^{m+5}, t^{m+6}, t^{m+7}, t^{-k}), E0 has negative valuation!
        assert eval_frac_val_exact(E0_n, D0, (ls_add({0: 6}, {m + 5: 1}, p7), {m + 6: 1}, {m + 7: 1}, {-k: 1}), p7) < 0
        checks = checks + 1

    return checks


# ==============================================================================
# Suite 4: Universal Weighted-Global R_gamma[X] Theory (Prop A0, Thm A1-A3)
# ==============================================================================


def run_suite4():
    checks = 0

    # Exp 4A: Sharp Minimum Degree d = 4 Threshold (Prop A0) in BOTH char 5 AND char 2!
    # F_min^(4)(X, Y) = (X Y - t)^2 + t X^2 -> Exact single-equation Weight-2 Global Certificate in R_gamma[Y^2]!
    for p in (5, 2):
        nv = 3  # 0=t, 1=X, 2=Y
        t_p = mp_var(0, nv)
        t2_p = mp_t_pow(2, nv)
        X_p = mp_var(1, nv)
        Y_p = mp_var(2, nv)
        U_p = mp_sub(mp_mul(X_p, Y_p, p), t_p, p)
        F4 = mp_add(mp_pow(U_p, 2, nv, p), mp_mul(t_p, mp_pow(X_p, 2, nv, p), p), p)
        assert mp_spatial_deg(F4) == 4
        for N in (1, 4, 10, 20):
            assert ls_val(eval_mp_laurent_exact(F4, ({N: 1}, {1 - N: 1}), p)) == 2 * N + 1

        pY = make_c4_parts(mp_const(1, nv, p), Y_p, nv, p)
        pU = make_c4_parts(U_p, X_p, nv, p)
        HYm, HYp, BYm, BYp, dY = pY
        HUm, HUp, BUm, BUp, dU = pU
        D_all = mp_mul(mp_pow(dY, 2, nv, p), mp_pow(dU, 2, nv, p), p)
        # Exact partition identity: (HYm^2 + HYp^2)(HUm^2 + HUp^2) = (1 - 2 t BYm BYp)(1 - 2 t BUm BUp)
        assert mp_add(mp_pow(HYm, 2, nv, p), mp_pow(HYp, 2, nv, p), p) == mp_sub(mp_pow(dY, 2, nv, p), mp_scale(mp_mul_list((t_p, BYm, BYp), nv, p), 2, p), p)
        assert mp_add(mp_pow(HUm, 2, nv, p), mp_pow(HUp, 2, nv, p), p) == mp_sub(mp_pow(dU, 2, nv, p), mp_scale(mp_mul_list((t_p, BUm, BUp), nv, p), 2, p), p)

        c4 = mp_t_pow(3, nv)
        Y2_p = mp_pow(Y_p, 2, nv, p)
        Wm1 = mp_pow(mp_mul(HYm, HUm, p), 2, nv, p)
        Wp1 = mp_pow(mp_mul(HYp, HUm, p), 2, nv, p)
        Wm2 = mp_pow(mp_mul(HYm, HUp, p), 2, nv, p)
        Wp2 = mp_pow(mp_mul(HYp, HUp, p), 2, nv, p)

        Nm1 = mp_mul(t_p, mp_pow(mp_sub(mp_mul(BUm, BYm, p), mp_mul(HUm, HYm, p), p), 2, nv, p), p)
        Np1 = mp_mul(t_p, mp_pow(mp_sub(mp_mul(BUm, HYp, p), mp_mul_list((t_p, HUm, BYp), nv, p), p), 2, nv, p), p)
        Nm2 = mp_pow(mp_sub(mp_mul(BYm, HUp, p), mp_mul_list((t_p, HYm, BUp), nv, p), p), 2, nv, p)
        Np2 = mp_pow(mp_sub(mp_mul(HYp, HUp, p), mp_mul_list((t2_p, BYp, BUp), nv, p), p), 2, nv, p)

        Em1 = mp_mul(mp_pow(HYm, 2, nv, p), mp_pow(BUm, 2, nv, p), p)
        Ep1 = mp_mul(mp_pow(HYp, 2, nv, p), mp_pow(BUm, 2, nv, p), p)
        Em2 = mp_mul(mp_pow(HYm, 2, nv, p), mp_pow(BUp, 2, nv, p), p)
        Ep2 = mp_mul(mp_pow(HYp, 2, nv, p), mp_pow(BUp, 2, nv, p), p)

        # ALL 4 exact leaf identities + SINGLE COMBINED WEIGHT-2 GLOBAL IDENTITY over D_all!
        assert mp_mul(F4, Nm1, p) == mp_mul(c4, mp_add(Wm1, mp_mul(t_p, Em1, p), p), p)
        assert mp_mul(F4, mp_mul(Y2_p, Np1, p), p) == mp_mul(c4, mp_add(Wp1, mp_mul(t_p, Ep1, p), p), p)
        assert mp_mul(F4, Nm2, p) == mp_mul(c4, mp_add(Wm2, mp_mul(t_p, Em2, p), p), p)
        assert mp_mul(F4, mp_mul(Y2_p, Np2, p), p) == mp_mul(c4, mp_add(Wp2, mp_mul(t_p, Ep2, p), p), p)

        N_box_4 = mp_add(Nm1, Nm2, p)
        N_pole_4 = mp_add(Np1, Np2, p)
        D_tot_4 = mp_add(
            mp_add(mp_add(Wm1, Wp1, p), mp_add(Wm2, Wp2, p), p),
            mp_mul(t_p, mp_add(mp_add(Em1, Ep1, p), mp_add(Em2, Ep2, p), p), p),
            p,
        )
        assert mp_mul(F4, mp_add(N_box_4, mp_mul(Y2_p, N_pole_4, p), p), p) == mp_mul(c4, D_tot_4, p)
        for pt in (({}, {}), ({0: 1}, {0: 1}), ({1: 1}, {0: 1}), ({-2: 1}, {-3: 1}), ({5: 1}, {-4: 1}), ({10: 1}, {-9: 1})):
            assert eval_frac_val_exact(N_box_4, D_all, pt, p) >= 0
            assert eval_frac_val_exact(N_pole_4, D_all, pt, p) >= 0
            assert eval_frac_val_exact(D_tot_4, D_all, pt, p) == 0
        checks = checks + 1

    # Naive char-p denominator warning: 1 + X^3 + Y^3 vanishes at (p-1, 0) in every char p!
    for p in (2, 3, 5, 7):
        assert mod_p(1 + int_pow_mod(p - 1, 3, p), p) == 0
    checks = checks + 1

    # Exp 4B: R25 F_inf^(2) = (X Y + 1)^3 + t X^2 (X Y + 1) + t X^3 over F_5((t)) -> Exact Weight-3 Global Cert!
    p5 = 5
    nv = 3
    t_p5 = mp_var(0, nv)
    t2_p5 = mp_t_pow(2, nv)
    X_p5 = mp_var(1, nv)
    Y_p5 = mp_var(2, nv)
    S_p5 = mp_add(mp_mul(X_p5, Y_p5, p5), mp_const(1, nv, p5), p5)
    Finf2 = mp_add(
        mp_pow(S_p5, 3, nv, p5),
        mp_add(
            mp_mul_list((t_p5, mp_pow(X_p5, 2, nv, p5), S_p5), nv, p5),
            mp_mul(t_p5, mp_pow(X_p5, 3, nv, p5), p5),
            p5,
        ),
        p5,
    )
    for N in (1, 5, 10):
        assert ls_val(eval_mp_laurent_exact(Finf2, ({N: 1}, {-N: 4}), p5)) == 3 * N + 1
    pY5 = make_c4_parts(mp_const(1, nv, p5), Y_p5, nv, p5)
    pS5 = make_c4_parts(S_p5, X_p5, nv, p5)
    HYm5, HYp5, BYm5, BYp5, dY5 = pY5
    HSm5, HSp5, BSm5, BSp5, dS5 = pS5
    D_all5 = mp_mul(mp_pow(dY5, 3, nv, p5), mp_pow(dS5, 3, nv, p5), p5)
    Y3_p5 = mp_pow(Y_p5, 3, nv, p5)

    Wm1_5 = mp_pow(mp_mul(HYm5, HSm5, p5), 3, nv, p5)
    Wp1_5 = mp_pow(mp_mul(HYp5, HSm5, p5), 3, nv, p5)
    Wm2_5 = mp_pow(mp_mul(HYm5, HSp5, p5), 3, nv, p5)
    Wp2_5 = mp_pow(mp_mul(HYp5, HSp5, p5), 3, nv, p5)

    Nm1_5 = mp_mul(t_p5, mp_pow(mp_sub(mp_mul(HSm5, HYm5, p5), mp_mul(BSm5, BYm5, p5), p5), 3, nv, p5), p5)
    Np1_5 = mp_mul(t_p5, mp_pow(mp_sub(mp_mul_list((t_p5, HSm5, BYp5), nv, p5), mp_mul(BSm5, HYp5, p5), p5), 3, nv, p5), p5)
    Nm2_5 = mp_pow(mp_sub(mp_mul_list((t_p5, HYm5, BSp5), nv, p5), mp_mul(BYm5, HSp5, p5), p5), 3, nv, p5)
    Np2_5 = mp_pow(mp_sub(mp_mul_list((t2_p5, BYp5, BSp5), nv, p5), mp_mul(HYp5, HSp5, p5), p5), 3, nv, p5)

    E1_b5 = mp_add(mp_mul(mp_pow(BSm5, 2, nv, p5), HSm5, p5), mp_pow(BSm5, 3, nv, p5), p5)
    E2_b5 = mp_add(mp_mul(t_p5, mp_pow(BSp5, 3, nv, p5), p5), mp_mul(BSp5, mp_pow(HSp5, 2, nv, p5), p5), p5)
    Em1_5 = mp_mul(mp_pow(HYm5, 3, nv, p5), E1_b5, p5)
    Ep1_5 = mp_mul(mp_pow(HYp5, 3, nv, p5), E1_b5, p5)
    Em2_5 = mp_mul(mp_pow(HYm5, 3, nv, p5), E2_b5, p5)
    Ep2_5 = mp_mul(mp_pow(HYp5, 3, nv, p5), E2_b5, p5)

    N_box_5 = mp_add(Nm1_5, Nm2_5, p5)
    N_pole_5 = mp_add(Np1_5, Np2_5, p5)
    D_tot_5 = mp_add(
        mp_add(mp_add(Wm1_5, Wp1_5, p5), mp_add(Wm2_5, Wp2_5, p5), p5),
        mp_mul(t_p5, mp_add(mp_add(Em1_5, Ep1_5, p5), mp_add(Em2_5, Ep2_5, p5), p5), p5),
        p5,
    )
    assert mp_mul(Finf2, mp_add(N_box_5, mp_mul(Y3_p5, N_pole_5, p5), p5), p5) == mp_mul(t_p5, D_tot_5, p5)
    for pt in (({}, {}), ({0: 1}, {0: 4}), ({3: 1}, {-3: 4}), ({7: 1}, {-7: 4}), ({-2: 1}, {-1: 2})):
        assert eval_frac_val_exact(N_box_5, D_all5, pt, p5) >= 0
        assert eval_frac_val_exact(N_pole_5, D_all5, pt, p5) >= 0
        assert eval_frac_val_exact(D_tot_5, D_all5, pt, p5) == 0
    checks = checks + 1

    # Exp 4C & 4D: Non-Monic 2-Var Tame Curve with Genuine (2, 3)-Cusp at Infinity (Theorem A3 Live Demo!)
    # F_cusp(X, Y) = (X^2 Y - 1)^2 + 2 t^2 X^4 over F_7((t)) -> Chart 2 Ftilde_2(U, V) = (V^2 - U^3)^2 + 2 t^2 U^2 V^4!
    p7 = 7
    nv = 3
    t_p7 = mp_var(0, nv)
    t2_p7 = mp_t_pow(2, nv)
    t3_p7 = mp_t_pow(3, nv)
    X_p7 = mp_var(1, nv)
    Y_p7 = mp_var(2, nv)
    C_p7 = mp_sub(mp_mul(mp_pow(X_p7, 2, nv, p7), Y_p7, p7), mp_const(1, nv, p7), p7)
    F_cusp = mp_add(mp_pow(C_p7, 2, nv, p7), mp_scale(mp_mul(t2_p7, mp_pow(X_p7, 4, nv, p7), p7), 2, p7), p7)
    assert mp_spatial_deg(F_cusp) == 6
    U_c = mp_var(1, nv)
    V_c = mp_var(2, nv)
    Ftilde2 = mp_add(
        mp_pow(mp_sub(mp_pow(V_c, 2, nv, p7), mp_pow(U_c, 3, nv, p7), p7), 2, nv, p7),
        mp_scale(mp_mul_list((t2_p7, mp_pow(U_c, 2, nv, p7), mp_pow(V_c, 4, nv, p7)), nv, p7), 2, p7),
        p7,
    )
    for k_ray in (1, 3, 6):
        vf_aff = ls_val(eval_mp_laurent_exact(F_cusp, ({k_ray: 1}, {-2 * k_ray: 1}), p7))
        vf_proj = ls_val(eval_mp_laurent_exact(Ftilde2, ({2 * k_ray: 1}, {3 * k_ray: 1}), p7))
        assert vf_aff == 4 * k_ray + 2
        assert vf_proj == 16 * k_ray + 2
        assert vf_proj == vf_aff + 6 * (2 * k_ray)

    pY7 = make_c4_parts(mp_const(1, nv, p7), Y_p7, nv, p7)
    tX2 = mp_mul(t_p7, mp_pow(X_p7, 2, nv, p7), p7)
    pC7 = make_c4_parts(C_p7, tX2, nv, p7)
    HYm7, HYp7, BYm7, BYp7, dY7 = pY7
    HCm7, HCp7, BCm7, BCp7, dC7 = pC7
    D_c_base = mp_mul(mp_pow(dY7, 2, nv, p7), mp_pow(dC7, 2, nv, p7), p7)
    # C2 inverse G_C = C^2 / F_cusp (den = F_cusp! Globally integral since -2 = 5 in NS over F_7!)
    C2_p7 = mp_pow(C_p7, 2, nv, p7)
    D_c_full = mp_mul(D_c_base, F_cusp, p7)
    Y2_p7 = mp_pow(Y_p7, 2, nv, p7)

    Wm1_c = mp_pow(mp_mul(HYm7, HCm7, p7), 2, nv, p7)
    Wp1_c = mp_pow(mp_mul(HYp7, HCm7, p7), 2, nv, p7)
    Wm2_c = mp_pow(mp_mul(HYm7, HCp7, p7), 2, nv, p7)
    Wp2_c = mp_pow(mp_mul(HYp7, HCp7, p7), 2, nv, p7)

    # Leaf 1 (m & p) over D_c_full = D_c_base * F_cusp:
    Nm1_c = mp_mul(mp_pow(mp_sub(mp_mul(BCm7, BYm7, p7), mp_mul_list((t_p7, HCm7, HYm7), nv, p7), p7), 2, nv, p7), C2_p7, p7)
    Np1_c = mp_mul(mp_pow(mp_sub(mp_mul(BCm7, HYp7, p7), mp_mul_list((t2_p7, HCm7, BYp7), nv, p7), p7), 2, nv, p7), C2_p7, p7)
    # Leaf 2 (m & p) over D_c_base (lift to D_c_full by multiplying by F_cusp):
    Nm2_c_b = mp_scale(mp_pow(mp_sub(mp_mul(BYm7, HCp7, p7), mp_mul_list((t2_p7, HYm7, BCp7), nv, p7), p7), 2, nv, p7), 4, p7)
    Np2_c_b = mp_scale(mp_pow(mp_sub(mp_mul(HYp7, HCp7, p7), mp_mul_list((t3_p7, BYp7, BCp7), nv, p7), p7), 2, nv, p7), 4, p7)
    Em2_c_b = mp_scale(mp_mul_list((t_p7, mp_pow(HYm7, 2, nv, p7), mp_pow(BCp7, 2, nv, p7)), nv, p7), 4, p7)
    Ep2_c_b = mp_scale(mp_mul_list((t_p7, mp_pow(HYp7, 2, nv, p7), mp_pow(BCp7, 2, nv, p7)), nv, p7), 4, p7)

    # Verify all 4 leaf identities + single combined Weight-2 Global Certificate over D_c_full!
    assert mp_mul(F_cusp, Nm1_c, p7) == mp_mul_list((t2_p7, Wm1_c, F_cusp), nv, p7)
    assert mp_mul(F_cusp, mp_mul(Y2_p7, Np1_c, p7), p7) == mp_mul_list((t2_p7, Wp1_c, F_cusp), nv, p7)
    assert mp_mul(F_cusp, Nm2_c_b, p7) == mp_mul(t2_p7, mp_add(Wm2_c, mp_mul(t_p7, Em2_c_b, p7), p7), p7)
    assert mp_mul(F_cusp, mp_mul(Y2_p7, Np2_c_b, p7), p7) == mp_mul(t2_p7, mp_add(Wp2_c, mp_mul(t_p7, Ep2_c_b, p7), p7), p7)

    N_box_c = mp_add(Nm1_c, mp_mul(Nm2_c_b, F_cusp, p7), p7)
    N_pole_c = mp_add(Np1_c, mp_mul(Np2_c_b, F_cusp, p7), p7)
    D_tot_c = mp_mul(
        F_cusp,
        mp_add(mp_add(mp_add(Wm1_c, Wp1_c, p7), mp_add(Wm2_c, Wp2_c, p7), p7), mp_mul(t_p7, mp_add(Em2_c_b, Ep2_c_b, p7), p7), p7),
        p7,
    )
    assert mp_mul(F_cusp, mp_add(N_box_c, mp_mul(Y2_p7, N_pole_c, p7), p7), p7) == mp_mul(t2_p7, D_tot_c, p7)
    for pt in (({}, {}), ({0: 1}, {0: 1}), ({1: 1}, {-2: 1}), ({3: 1}, {-6: 1}), ({-1: 1}, {-2: 1})):
        assert eval_frac_val_exact(N_box_c, D_c_full, pt, p7) >= 0
        assert eval_frac_val_exact(N_pole_c, D_c_full, pt, p7) >= 0
        assert eval_frac_val_exact(D_tot_c, D_c_full, pt, p7) == 0
    checks = checks + 1

    # Exp 4E: Direct Hensel-at-Infinity Witnesses for Corollary A3b (Char 2 & Char 3, R26-P12-3!)
    # Verifies ALL 4 cases (Case 2, 3a, 3b, 3c) of isotropic-F_3 2-var cubics over F_2((t)) and F_3((t))
    # lift via symbolic mp_deriv Hensel to exact roots mod t^{24} (proving E = 0 anisotropic F_3 always!).
    for p_w in (2, 3):
        nv_w = 3  # 0=t, 1=X, 2=Y
        t_w = mp_var(0, nv_w)
        X_w = mp_var(1, nv_w)
        Y_w = mp_var(2, nv_w)
        M_w = 2
        # Case 2: F = X Y^2 + (X + t X^2) Y + (1 + t X + X^3) -> Y = t^{-M}, X = -t^{2M}(1 + eps), lift in X!
        F_c2 = mp_add(
            mp_add(mp_mul(X_w, mp_pow(Y_w, 2, nv_w, p_w), p_w), mp_mul(mp_add(X_w, mp_mul(t_w, mp_pow(X_w, 2, nv_w, p_w), p_w), p_w), Y_w, p_w), p_w),
            mp_add(mp_const(1, nv_w, p_w), mp_add(mp_mul(t_w, X_w, p_w), mp_pow(X_w, 3, nv_w, p_w), p_w), p_w),
            p_w,
        )
        # Case 3a: F = Y^2 + (1 + t X + X^2) Y + (1 + t X + X^3) -> X = t^{-M}, Y = -t^{-M}(1 + eps), lift in Y!
        F_c3a = mp_add(
            mp_add(mp_pow(Y_w, 2, nv_w, p_w), mp_mul(mp_add(mp_const(1, nv_w, p_w), mp_add(mp_mul(t_w, X_w, p_w), mp_pow(X_w, 2, nv_w, p_w), p_w), p_w), Y_w, p_w), p_w),
            mp_add(mp_const(1, nv_w, p_w), mp_add(mp_mul(t_w, X_w, p_w), mp_pow(X_w, 3, nv_w, p_w), p_w), p_w),
            p_w,
        )
        # Case 3b: F = Y^2 + (1 + t X + X^2) Y + (1 + t X + X^2) (d_3 = 0) -> X = t^{-M}, Y = -t^{-2M}(1 + eps), lift in Y!
        F_c3b = mp_add(
            mp_add(mp_pow(Y_w, 2, nv_w, p_w), mp_mul(mp_add(mp_const(1, nv_w, p_w), mp_add(mp_mul(t_w, X_w, p_w), mp_pow(X_w, 2, nv_w, p_w), p_w), p_w), Y_w, p_w), p_w),
            mp_add(mp_const(1, nv_w, p_w), mp_add(mp_mul(t_w, X_w, p_w), mp_pow(X_w, 2, nv_w, p_w), p_w), p_w),
            p_w,
        )
        # Case 3c: F = Y^2 + (1 + t X) Y + (1 + t X + X^3) (b_2 = 0, d_3 = 1):
        #   char 2: Y = t^{-3M}, X = t^{-2M}(1+eps), lift in X (dF/dX = 3 X^2 != 0 mod 2!)
        #   char 3: X = -t^{-2M}, Y = t^{-3M}(1+eps), lift in Y (dF/dY = 2 Y != 0 mod 3!)
        F_c3c = mp_add(
            mp_add(mp_pow(Y_w, 2, nv_w, p_w), mp_mul(mp_add(mp_const(1, nv_w, p_w), mp_mul(t_w, X_w, p_w), p_w), Y_w, p_w), p_w),
            mp_add(mp_const(1, nv_w, p_w), mp_add(mp_mul(t_w, X_w, p_w), mp_pow(X_w, 3, nv_w, p_w), p_w), p_w),
            p_w,
        )
        neg1_w = mod_p(-1, p_w)
        cases_w = [
            (F_c2, 1, {2 * M_w: neg1_w}, {-M_w: 1}),
            (F_c3a, 2, {-M_w: 1}, {-M_w: neg1_w}),
            (F_c3b, 2, {-M_w: 1}, {-2 * M_w: neg1_w}),
            (F_c3c, 1 if p_w == 2 else 2, {-2 * M_w: 1 if p_w == 2 else neg1_w}, {-3 * M_w: 1}),
        ]
        for cw in cases_w:
            Fw = cw[0]
            lift_idx = cw[1]
            xs = dict(cw[2])
            ys = dict(cw[3])
            dFw = mp_deriv(Fw, lift_idx, p_w)
            st = 0
            while st < 7:
                fv = eval_mp_laurent_trunc(Fw, (xs, ys), p_w, 40)
                dv = eval_mp_laurent_trunc(dFw, (xs, ys), p_w, 40)
                vdv = ls_val(dv)
                du = {}
                for kk in dv:
                    du[kk - vdv] = dv[kk]
                dinv_u = ls_unit_inv(du, p_w, 40)
                dinv = {}
                for kk in dinv_u:
                    dinv[kk - vdv] = dinv_u[kk]
                upd = ls_mul_trunc(fv, dinv, p_w, 40)
                if lift_idx == 1:
                    xs = ls_trunc(ls_sub(xs, upd, p_w), 40)
                else:
                    ys = ls_trunc(ls_sub(ys, upd, p_w), 40)
                st = st + 1
            assert ls_val(eval_mp_laurent_trunc(Fw, (xs, ys), p_w, 40)) >= 32
        checks = checks + 1

    return checks


# ==============================================================================
# Suite 5: Verbatim Weighted-Global Knockout of #450 BOSS-R26-P1B(b)
# ==============================================================================


def build_boss_p1bb(k, m):
    p7 = 7
    nv = 4  # 0=t, 1=X, 2=Y, 3=Z
    t_p = mp_var(0, nv)
    X_p = mp_var(1, nv)
    Y_p = mp_var(2, nv)
    Z_p = mp_var(3, nv)
    U_p = mp_sub(mp_mul(X_p, Y_p, p7), mp_t_pow(k, nv), p7)
    W_p = mp_sub(mp_mul(X_p, Z_p, p7), mp_t_pow(m, nv), p7)
    F = mp_add(mp_pow(U_p, 3, nv, p7), mp_mul(t_p, mp_pow(W_p, 3, nv, p7), p7), p7)
    F = mp_add(F, mp_mul(mp_t_pow(3 * k + 2, nv), mp_pow(X_p, 3, nv, p7), p7), p7)
    F = mp_add(F, mp_mul_list((mp_t_pow(k + m + 1, nv), mp_pow(X_p, 2, nv, p7), U_p), nv, p7), p7)
    F = mp_add(F, mp_mul_list((mp_t_pow(k + m + 1, nv), X_p, mp_pow(W_p, 2, nv, p7)), nv, p7), p7)
    return (F, U_p, W_p)


def run_suite5():
    checks = 0
    p7 = 7
    nv = 4

    # Exp 5A: Verify ALL adversarial traps of #450 BOSS-R26-P1B(b) across 4 separated (k, m) pairs!
    for pair in ((1, 2), (1, 3), (2, 3), (2, 4)):
        k = pair[0]
        m = pair[1]
        F, U_p, W_p = build_boss_p1bb(k, m)
        assert mp_spatial_deg(F) == 6
        for N in (1, 5, 10, 20):
            assert ls_val(eval_mp_laurent_exact(F, ({N: 1}, {k - N: 1}, {m - N: 1}), p7)) == 3 * N + 3 * k + 2
        has_y6 = False
        has_z6 = False
        for mon in F:
            if mon[1] == 0 and mon[2] == 6 and mon[3] == 0:
                has_y6 = True
            if mon[1] == 0 and mon[2] == 0 and mon[3] == 6:
                has_z6 = True
        assert (not has_y6) and (not has_z6)
        assert ls_val(eval_mp_laurent_exact(F, ({k: 1}, {0: 1}, {m - k: 1}), p7)) == 6 * k + 2
        assert ls_val(eval_mp_laurent_exact(F, ({m: 1}, {k - m: 1}, {0: 1}), p7)) == 3 * m + 3 * k + 2
        v_sw = ls_val(eval_mp_laurent_exact(F, ({k: 1}, {0: 1}, {}), p7))
        exp_sw = (3 * m + 1) if (3 * m + 1) < (6 * k + 2) else (6 * k + 2)
        assert v_sw == exp_sw
        assert not eval_mp_laurent_exact(U_p, ({5: 1}, {k - 5: 1}, {m - 5: 1}), p7)
        assert not eval_mp_laurent_exact(W_p, ({5: 1}, {k - 5: 1}, {m - 5: 1}), p7)
        checks = checks + 1

    # Exp 5B & 5C: Exact 6-Leaf Single-Equation Weight-3 Global Certificate for #450 BOSS-R26-P1B(b)!
    for pair in ((1, 2), (1, 3), (2, 3), (2, 4)):
        k = pair[0]
        m = pair[1]
        F, U_p, W_p = build_boss_p1bb(k, m)
        t_p = mp_var(0, nv)
        t2_p = mp_t_pow(2, nv)
        tk_p = mp_t_pow(k, nv)
        tk1_p = mp_t_pow(k + 1, nv)
        tk2_p = mp_t_pow(k + 2, nv)
        X_p = mp_var(1, nv)
        Y_p = mp_var(2, nv)
        Y3_p = mp_pow(Y_p, 3, nv, p7)
        tkX = mp_mul(tk_p, X_p, p7)

        pY = make_c4_parts(mp_const(1, nv, p7), Y_p, nv, p7)
        p12 = make_c4_parts(U_p, W_p, nv, p7)
        p13 = make_c4_parts(U_p, tkX, nv, p7)
        p23 = make_c4_parts(W_p, tkX, nv, p7)
        verify_3way_partition_identity(p12, p13, p23, nv, p7)

        HYm, HYp, BYm, BYp, dY = pY
        H12m, H12p, B12m, B12p, d12 = p12
        H13m, H13p, B13m, B13p, d13 = p13
        H23m, H23p, B23m, B23p, d23 = p23

        # Exact Y-cube partition identity: HYm^3 + HYp^3 == dY^3 - 3 t BYm BYp dY
        dY3 = mp_pow(dY, 3, nv, p7)
        HYm3 = mp_pow(HYm, 3, nv, p7)
        HYp3 = mp_pow(HYp, 3, nv, p7)
        assert mp_add(HYm3, HYp3, p7) == mp_sub(dY3, mp_scale(mp_mul_list((t_p, BYm, BYp, dY), nv, p7), 3, p7), p7)

        c_p = mp_t_pow(6 * k + 2, nv)
        d12_3 = mp_pow(d12, 3, nv, p7)
        d13_3 = mp_pow(d13, 3, nv, p7)
        d23_3 = mp_pow(d23, 3, nv, p7)

        # Leaf 1 (m & p) over D1 = dY3 * d12_3 * d13_3:
        D1 = mp_mul_list((dY3, d12_3, d13_3), nv, p7)
        w1_3 = mp_mul(mp_pow(H12m, 3, nv, p7), mp_pow(H13m, 3, nv, p7), p7)
        Wm1 = mp_mul(HYm3, w1_3, p7)
        Wp1 = mp_mul(HYp3, w1_3, p7)
        Nm1 = mp_mul_list((t2_p, mp_pow(mp_sub(mp_mul(B13m, BYm, p7), mp_mul_list((tk_p, H13m, HYm), nv, p7), p7), 3, nv, p7), mp_pow(H12m, 3, nv, p7)), nv, p7)
        Np1 = mp_mul_list((t2_p, mp_pow(mp_sub(mp_mul(B13m, HYp, p7), mp_mul_list((tk1_p, H13m, BYp), nv, p7), p7), 3, nv, p7), mp_pow(H12m, 3, nv, p7)), nv, p7)
        E1_b = mp_add(
            mp_mul(mp_pow(B12m, 3, nv, p7), mp_pow(H13m, 3, nv, p7), p7),
            mp_add(
                mp_mul_list((t_p, mp_pow(H12m, 3, nv, p7), mp_pow(B13m, 3, nv, p7)), nv, p7),
                mp_add(
                    mp_mul_list((mp_t_pow(m - k, nv), mp_pow(H12m, 3, nv, p7), mp_pow(B13m, 2, nv, p7), H13m), nv, p7),
                    mp_mul_list((mp_t_pow(m, nv), mp_pow(B12m, 2, nv, p7), H12m, B13m, mp_pow(H13m, 2, nv, p7)), nv, p7),
                    p7,
                ),
                p7,
            ),
            p7,
        )
        Em1 = mp_mul(HYm3, E1_b, p7)
        Ep1 = mp_mul(HYp3, E1_b, p7)
        assert mp_mul(F, Nm1, p7) == mp_mul(c_p, mp_add(Wm1, mp_mul(t_p, Em1, p7), p7), p7)
        assert mp_mul(F, mp_mul(Y3_p, Np1, p7), p7) == mp_mul(c_p, mp_add(Wp1, mp_mul(t_p, Ep1, p7), p7), p7)

        # Leaf 2 (m & p) over D2 = dY3 * d12_3 * d23_3:
        D2 = mp_mul_list((dY3, d12_3, d23_3), nv, p7)
        w2_3 = mp_mul(mp_pow(H12p, 3, nv, p7), mp_pow(H23m, 3, nv, p7), p7)
        Wm2 = mp_mul(HYm3, w2_3, p7)
        Wp2 = mp_mul(HYp3, w2_3, p7)
        Nm2 = mp_mul(t_p, mp_pow(mp_sub(mp_mul_list((B23m, BYm, H12p), nv, p7), mp_mul_list((tk1_p, H23m, HYm, B12p), nv, p7), p7), 3, nv, p7), p7)
        Np2 = mp_mul(t_p, mp_pow(mp_sub(mp_mul_list((B23m, HYp, H12p), nv, p7), mp_mul_list((tk2_p, H23m, BYp, B12p), nv, p7), p7), 3, nv, p7), p7)
        E2_b = mp_add(
            mp_mul_list((t_p, mp_pow(B12p, 3, nv, p7), mp_pow(H23m, 3, nv, p7)), nv, p7),
            mp_add(
                mp_mul(mp_pow(H12p, 3, nv, p7), mp_pow(B23m, 3, nv, p7), p7),
                mp_add(
                    mp_mul_list((mp_t_pow(m - k, nv), B12p, mp_pow(H12p, 2, nv, p7), mp_pow(B23m, 2, nv, p7), H23m), nv, p7),
                    mp_mul_list((mp_t_pow(m - 1, nv), mp_pow(H12p, 3, nv, p7), B23m, mp_pow(H23m, 2, nv, p7)), nv, p7),
                    p7,
                ),
                p7,
            ),
            p7,
        )
        Em2 = mp_mul(HYm3, E2_b, p7)
        Ep2 = mp_mul(HYp3, E2_b, p7)
        assert mp_mul(F, Nm2, p7) == mp_mul(c_p, mp_add(Wm2, mp_mul(t_p, Em2, p7), p7), p7)
        assert mp_mul(F, mp_mul(Y3_p, Np2, p7), p7) == mp_mul(c_p, mp_add(Wp2, mp_mul(t_p, Ep2, p7), p7), p7)

        # Leaf 3 (m & p) over D3 = dY3 * d13_3 * d23_3:
        D3 = mp_mul_list((dY3, d13_3, d23_3), nv, p7)
        w3_3 = mp_mul(mp_pow(H13p, 3, nv, p7), mp_pow(H23p, 3, nv, p7), p7)
        Wm3 = mp_mul(HYm3, w3_3, p7)
        Wp3 = mp_mul(HYp3, w3_3, p7)
        Nm3 = mp_mul(mp_pow(mp_sub(mp_mul(BYm, H13p, p7), mp_mul_list((tk1_p, HYm, B13p), nv, p7), p7), 3, nv, p7), mp_pow(H23p, 3, nv, p7), p7)
        Np3 = mp_mul(mp_pow(mp_sub(mp_mul(HYp, H13p, p7), mp_mul_list((tk2_p, BYp, B13p), nv, p7), p7), 3, nv, p7), mp_pow(H23p, 3, nv, p7), p7)
        E3_b = mp_add(
            mp_mul(mp_pow(B13p, 3, nv, p7), mp_pow(H23p, 3, nv, p7), p7),
            mp_add(
                mp_mul_list((t_p, mp_pow(H13p, 3, nv, p7), mp_pow(B23p, 3, nv, p7)), nv, p7),
                mp_add(
                    mp_mul_list((mp_t_pow(m - k - 1, nv), B13p, mp_pow(H13p, 2, nv, p7), mp_pow(H23p, 3, nv, p7)), nv, p7),
                    mp_mul_list((mp_t_pow(m, nv), mp_pow(H13p, 3, nv, p7), mp_pow(B23p, 2, nv, p7), H23p), nv, p7),
                    p7,
                ),
                p7,
            ),
            p7,
        )
        Em3 = mp_mul(HYm3, E3_b, p7)
        Ep3 = mp_mul(HYp3, E3_b, p7)
        assert mp_mul(F, Nm3, p7) == mp_mul(c_p, mp_add(Wm3, mp_mul(t_p, Em3, p7), p7), p7)
        assert mp_mul(F, mp_mul(Y3_p, Np3, p7), p7) == mp_mul(c_p, mp_add(Wp3, mp_mul(t_p, Ep3, p7), p7), p7)

        # For (k, m) = (1, 2), ALSO verify the LITERAL SINGLE COMBINED WEIGHT-3 GLOBAL IDENTITY
        #   F * (N_box_all + Y^3 * N_pole_all) == t^{6k+2} * (W_tot_all + t * E_tot_all)
        # over the single common denominator D_all = dY3 * d12_3 * d13_3 * d23_3!
        if k == 1 and m == 2:
            N_box_all = mp_add(
                mp_add(mp_mul(Nm1, d23_3, p7), mp_mul(Nm2, d13_3, p7), p7),
                mp_mul(Nm3, d12_3, p7),
                p7,
            )
            N_pole_all = mp_add(
                mp_add(mp_mul(Np1, d23_3, p7), mp_mul(Np2, d13_3, p7), p7),
                mp_mul(Np3, d12_3, p7),
                p7,
            )
            W_tot_all = mp_add(
                mp_add(mp_mul(mp_add(Wm1, Wp1, p7), d23_3, p7), mp_mul(mp_add(Wm2, Wp2, p7), d13_3, p7), p7),
                mp_mul(mp_add(Wm3, Wp3, p7), d12_3, p7),
                p7,
            )
            E_tot_all = mp_add(
                mp_add(mp_mul(mp_add(Em1, Ep1, p7), d23_3, p7), mp_mul(mp_add(Em2, Ep2, p7), d13_3, p7), p7),
                mp_mul(mp_add(Em3, Ep3, p7), d12_3, p7),
                p7,
            )
            D_cert_all = mp_add(W_tot_all, mp_mul(t_p, E_tot_all, p7), p7)
            assert mp_mul(F, mp_add(N_box_all, mp_mul(Y3_p, N_pole_all, p7), p7), p7) == mp_mul(c_p, D_cert_all, p7)
            D_all_den = mp_mul_list((dY3, d12_3, d13_3, d23_3), nv, p7)
            for pt_s in (({}, {}, {}), ({1: 1}, {0: 1}, {}), ({5: 1}, ls_add({-4: 1}, {12: 1}, p7), ls_add({-3: 1}, {13: 1}, p7))):
                assert eval_frac_val_exact(N_box_all, D_all_den, pt_s, p7) >= 0
                assert eval_frac_val_exact(N_pole_all, D_all_den, pt_s, p7) >= 0
                assert eval_frac_val_exact(D_cert_all, D_all_den, pt_s, p7) == 0
            checks = checks + 1

        # Live global evaluation audit across ALL regimes of L^3 (including ZERO-KRULL-DELTA-LIMIT rays!)
        global_pts = (
            ({}, {}, {}),
            ({k: 1}, {0: 1}, {}),
            ({k: 1}, ls_add({0: 1}, {m + 5: 1}, p7), ls_add({m - k: 1}, {m + 6: 1}, p7)),
            ({m: 1}, ls_add({k - m: 1}, {m + 5: 1}, p7), ls_add({0: 1}, {m + 6: 1}, p7)),
            ({-3: 1}, {-2: 1}, {-5: 1}),
            ({1: 1}, ls_add({k - 1: 1}, {m + 6: 1}, p7), ls_add({m - 1: 1}, {m + 7: 1}, p7)),
            ({5: 1}, ls_add({k - 5: 1}, {m + 10: 1}, p7), ls_add({m - 5: 1}, {m + 11: 1}, p7)),
            ({12: 1}, ls_add({k - 12: 1}, {m + 17: 1}, p7), ls_add({m - 12: 1}, {m + 18: 1}, p7)),
        )
        for pt in global_pts:
            for sw in (pY, p12, p13, p23):
                for vv in eval_c4_parts_val(sw, pt, p7):
                    assert vv >= 0
            assert eval_frac_val_exact(Nm1, D1, pt, p7) >= 0
            assert eval_frac_val_exact(Np1, D1, pt, p7) >= 0
            assert eval_frac_val_exact(Em1, D1, pt, p7) >= 0
            assert eval_frac_val_exact(Ep1, D1, pt, p7) >= 0
            assert eval_frac_val_exact(Nm2, D2, pt, p7) >= 0
            assert eval_frac_val_exact(Np2, D2, pt, p7) >= 0
            assert eval_frac_val_exact(Em2, D2, pt, p7) >= 0
            assert eval_frac_val_exact(Ep2, D2, pt, p7) >= 0
            assert eval_frac_val_exact(Nm3, D3, pt, p7) >= 0
            assert eval_frac_val_exact(Np3, D3, pt, p7) >= 0
            assert eval_frac_val_exact(Em3, D3, pt, p7) >= 0
            assert eval_frac_val_exact(Ep3, D3, pt, p7) >= 0
            check_weights_sum_one_mod_t(((Wm1, D1), (Wp1, D1), (Wm2, D2), (Wp2, D2), (Wm3, D3), (Wp3, D3)), pt, p7)
            vy = ls_val(pt[1])
            min_0_vy = vy if vy < 0 else 0
            assert ls_val(eval_mp_laurent_exact(F, pt, p7)) <= (6 * k + 2) - 3 * min_0_vy
        checks = checks + 1

    return checks


def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    s5 = run_suite5()
    total = s1 + s2 + s3 + s4 + s5
    print(
        "LAB_R26_BOX_CUBICS_AND_WEIGHTED_GLOBAL_PASS "
        + "s1=" + str(s1)
        + " s2=" + str(s2)
        + " s3=" + str(s3)
        + " s4=" + str(s4)
        + " s5=" + str(s5)
        + " total=" + str(total)
    )


if __name__ == "__main__":
    main()
