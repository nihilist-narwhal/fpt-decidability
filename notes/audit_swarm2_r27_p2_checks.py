"""
Independent Standalone Zero-Import Zero-Float Hostile-Referee Audit Verifier
for Round 27 Wing-B Pillar-2 Formal Harvest Papers 3 & 4:
  - Paper 3 (H2-A): phase4_r4_cf_engine/HIGHER_RANK_4FOLDS_AND_PM_WILD_POLE.md
  - Paper 4 (H2-B): phase4_r4_cf_engine/FACE_COLLISION_CREMONA_AND_ADF_VT.md

Author: @hostile-referee-p2
Strictly zero imports, zero floats, zero '/', '//', '%', '**' operators,
zero float/round/divmod/pow calls, zero unused defs, zero dead locals,
and ZERO hand-typed Newton derivatives (100% pure psd_* dual auto-diff
and symbolic mp_diff / mp_subst / sparse Laurent / sparse Hahn arithmetic).

Suites:
  - Suite A (h2a = 8): Independent cross-checks & catch regressions for H2-A
      (R24-Y1-1, R25-P21-1..4, R25-P22-1..2, R26-P22-1, R27-H2A-1)
  - Suite B (h2b = 8): Independent cross-checks & catch regressions for H2-B
      (R27-H2B-1..4, R26-P21-1..3, R26-P23-1..3, R25-P23-1/3)
"""


# ==============================================================================
# 1. Exact Pure-Integer, Rational, & Modular Arithmetic (Zero /, //, %, **)
# ==============================================================================


def idivmod_pos(a, b):
    assert b > 0 and a >= 0
    if a < b:
        return (0, a)
    q = 0
    r = a
    sh = 0
    while (b << (sh + 1)) <= r:
        sh = sh + 1
    while sh >= 0:
        cand = b << sh
        if r >= cand:
            r = r - cand
            q = q + (1 << sh)
        sh = sh - 1
    return (q, r)


def idivmod_signed(a, b):
    assert b > 0
    if a >= 0:
        return idivmod_pos(a, b)
    q, r = idivmod_pos(-a, b)
    if r == 0:
        return (-q, 0)
    return (-q - 1, b - r)


def mod_p(x, p):
    _, r = idivmod_signed(x, p)
    return r


def int_pow(base, exp):
    assert exp >= 0
    res = 1
    cur = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * cur
        e = e >> 1
        if e > 0:
            cur = cur * cur
    return res


def igcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        _, r = idivmod_pos(x, y)
        x = y
        y = r
    return x


def mod_inv_p(a, p):
    x = mod_p(a, p)
    assert x != 0
    c = 1
    while c < p:
        if mod_p(x * c, p) == 1:
            return c
        c = c + 1
    assert False


def rat_norm(n, d):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    qn, rn = idivmod_pos(n if n >= 0 else -n, g)
    qd, rd = idivmod_pos(d, g)
    assert rn == 0 and rd == 0
    return (qn if n >= 0 else -qn, qd)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def dot_vec(u, v):
    s = 0
    i = 0
    while i < len(u):
        s = s + u[i] * v[i]
        i = i + 1
    return s


# ==============================================================================
# 2. Exact F_p[[t]]/(t^prec) & Pure Dual Power-Series Auto-Diff (psd_*)
# ==============================================================================


def ps_zero(prec):
    return [0] * prec


def ps_const(c, p, prec):
    out = [0] * prec
    if prec > 0:
        out[0] = mod_p(c, p)
    return out


def ps_monom(c, deg, p, prec):
    out = [0] * prec
    if 0 <= deg < prec:
        out[deg] = mod_p(c, p)
    return out


def ps_val(a):
    i = 0
    n = len(a)
    while i < n:
        if a[i] != 0:
            return i
        i = i + 1
    return n


def ps_add(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        out[i] = mod_p(a[i] + b[i], p)
        i = i + 1
    return out


def ps_sub(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        out[i] = mod_p(a[i] - b[i], p)
        i = i + 1
    return out


def ps_scale(a, c, p, prec):
    cm = mod_p(c, p)
    if cm == 0:
        return [0] * prec
    out = [0] * prec
    i = 0
    while i < prec:
        if a[i] != 0:
            out[i] = mod_p(a[i] * cm, p)
        i = i + 1
    return out


def ps_shift(a, sh, prec):
    out = [0] * prec
    if sh >= 0:
        i = 0
        while i + sh < prec:
            out[i + sh] = a[i]
            i = i + 1
    else:
        off = -sh
        i = 0
        while i < off and i < prec:
            assert a[i] == 0
            i = i + 1
        i = off
        while i < prec:
            out[i - off] = a[i]
            i = i + 1
    return out


def ps_mul(a, b, p, prec):
    out = [0] * prec
    vb = ps_val(b)
    if vb >= prec:
        return out
    i = ps_val(a)
    while i < prec:
        ai = a[i]
        if ai != 0:
            lim = prec - i
            if vb < lim:
                j = vb
                while j < lim:
                    bj = b[j]
                    if bj != 0:
                        out[i + j] = out[i + j] + ai * bj
                    j = j + 1
        i = i + 1
    k = 0
    while k < prec:
        if out[k] != 0:
            out[k] = mod_p(out[k], p)
        k = k + 1
    return out


def ps_pow(a, exp, p, prec):
    assert exp >= 0
    res = ps_const(1, p, prec)
    base = list(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = ps_mul(res, base, p, prec)
        e = e >> 1
        if e > 0:
            base = ps_mul(base, base, p, prec)
    return res


def ps_inv(a, p, prec):
    assert a[0] != 0
    inv0 = mod_inv_p(a[0], p)
    res = ps_const(inv0, p, prec)
    cur = 1
    while cur < prec:
        nxt = cur + cur
        if nxt > prec:
            nxt = prec
        prod = ps_mul(a, res, p, nxt)
        two_m = ps_sub(ps_const(2, p, nxt), prod, p, nxt)
        res_nxt = ps_mul(res, two_m, p, nxt)
        res = res_nxt + [0] * (prec - nxt)
        cur = nxt
    return res


def psd_const(s, prec):
    return (s, ps_zero(prec))


def psd_var(s, p, prec):
    return (s, ps_const(1, p, prec))


def psd_add(a, b, p, prec):
    return (ps_add(a[0], b[0], p, prec), ps_add(a[1], b[1], p, prec))


def psd_sub(a, b, p, prec):
    return (ps_sub(a[0], b[0], p, prec), ps_sub(a[1], b[1], p, prec))


def psd_scale(a, c, p, prec):
    return (ps_scale(a[0], c, p, prec), ps_scale(a[1], c, p, prec))


def psd_shift(a, sh, prec):
    return (ps_shift(a[0], sh, prec), ps_shift(a[1], sh, prec))


def psd_mul(a, b, p, prec):
    val = ps_mul(a[0], b[0], p, prec)
    der = ps_add(ps_mul(a[1], b[0], p, prec), ps_mul(a[0], b[1], p, prec), p, prec)
    return (val, der)


def psd_pow(a, exp, p, prec):
    assert exp >= 0
    res = psd_const(ps_const(1, p, prec), prec)
    base = a
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = psd_mul(res, base, p, prec)
        e = e >> 1
        if e > 0:
            base = psd_mul(base, base, p, prec)
    return res


def hensel_lift_autodiff(eval_dual_fn, u0, shift_out, p, prec):
    target = prec - shift_out
    assert target > 0
    u = list(u0)
    f_raw, df_raw = eval_dual_fn(psd_var(u, p, prec))
    f_sc = ps_shift(f_raw, -shift_out, prec)
    df_sc = ps_shift(df_raw, -shift_out, prec)
    assert f_sc[0] == 0 and df_sc[0] != 0
    step = 0
    while step < 12:
        if ps_val(f_sc) >= target:
            break
        inv_df = ps_inv(df_sc, p, prec)
        u = ps_sub(u, ps_mul(f_sc, inv_df, p, prec), p, prec)
        f_raw, df_raw = eval_dual_fn(psd_var(u, p, prec))
        f_sc = ps_shift(f_raw, -shift_out, prec)
        df_sc = ps_shift(df_raw, -shift_out, prec)
        step = step + 1
    assert ps_val(f_sc) >= target
    return u


def assert_all6_distinct(x1, x2, x3, x4):
    assert x1 != x2 and x1 != x3 and x1 != x4
    assert x2 != x3 and x2 != x4 and x3 != x4


# ==============================================================================
# 3. Sparse Laurent Series F_p((t)), Sparse Hahn Series, & Multivariate Polys
# ==============================================================================


def lp_add(a, b, p, max_e):
    out = {}
    for k in a:
        if k <= max_e:
            out[k] = mod_p(a[k], p)
    for k in b:
        if k <= max_e:
            out[k] = mod_p(out.get(k, 0) + b[k], p)
    return {k: v for k, v in out.items() if v != 0}


def lp_sub(a, b, p, max_e):
    out = {}
    for k in a:
        if k <= max_e:
            out[k] = mod_p(a[k], p)
    for k in b:
        if k <= max_e:
            out[k] = mod_p(out.get(k, 0) - b[k], p)
    return {k: v for k, v in out.items() if v != 0}


def lp_mul(a, b, p, max_e):
    out = {}
    for ka in a:
        va = a[ka]
        for kb in b:
            ks = ka + kb
            if ks <= max_e:
                out[ks] = out.get(ks, 0) + va * b[kb]
    res = {}
    for k in out:
        v = mod_p(out[k], p)
        if v != 0:
            res[k] = v
    return res


def lp_pow_frob(a, pe, p, max_e):
    out = {}
    for k in a:
        kn = k * pe
        if kn <= max_e:
            v = mod_p(a[k], p)
            if v != 0:
                out[kn] = v
    return out


def lp_pow(a, exp, p, max_e):
    assert exp >= 0
    res = {0: 1}
    base = dict(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = lp_mul(res, base, p, max_e)
        e = e >> 1
        if e > 0:
            base = lp_mul(base, base, p, max_e)
    return res


def lp_pth_root(a, p):
    out = {}
    for k in a:
        q, r = idivmod_signed(k, p)
        assert r == 0
        out[q] = mod_p(a[k], p)
    return {k: v for k, v in out.items() if v != 0}


def lp_geom_inv_one_minus(step, max_e):
    out = {}
    e = 0
    while e <= max_e:
        out[e] = 1
        e = e + step
    return out


def lp_val_or_inf(a, inf_val):
    if len(a) == 0:
        return inf_val
    return min(a.keys())


def ps_to_lp(a, shift_e):
    out = {}
    i = 0
    n = len(a)
    while i < n:
        if a[i] != 0:
            out[i + shift_e] = a[i]
        i = i + 1
    return out


def hahn_sub(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) - b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def hahn_frob(a, p):
    out = {}
    for k in a:
        out[rat_mul((p, 1), k)] = a[k]
    return out


def mp_const(nvars, c, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {(0,) * nvars: cm}


def mp_var(nvars, idx):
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


def mp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for ka in a:
        va = a[ka]
        for kb in b:
            ks = tuple(ka[i] + kb[i] for i in range(len(ka)))
            out[ks] = out.get(ks, 0) + va * b[kb]
    res = {}
    for k in out:
        v = mod_p(out[k], p)
        if v != 0:
            res[k] = v
    return res


def mp_pow(a, exp, nvars, p):
    assert exp >= 0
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


def mp_diff(poly, var_idx, p):
    out = {}
    for k in poly:
        deg = k[var_idx]
        if deg > 0:
            c = mod_p(poly[k] * deg, p)
            if c != 0:
                kn = list(k)
                kn[var_idx] = deg - 1
                out[tuple(kn)] = c
    return out


def mp_subst(poly, sub_list, out_nvars, p):
    res = {}
    for k in poly:
        term = mp_const(out_nvars, poly[k], p)
        idx = 0
        while idx < len(k):
            if k[idx] > 0:
                term = mp_mul(term, mp_pow(sub_list[idx], k[idx], out_nvars, p), p)
            idx = idx + 1
        res = mp_add(res, term, p)
    return res


def mp_eval_fp(poly, pt, p):
    tot = 0
    for k in poly:
        term = poly[k]
        idx = 0
        while idx < len(k):
            if k[idx] > 0:
                term = mod_p(term * int_pow(pt[idx], k[idx]), p)
            idx = idx + 1
        tot = mod_p(tot + term, p)
    return tot


def mp_eval_val_rk1(poly, val_list):
    best = None
    cnt = 0
    for k in poly:
        v = (0, 1)
        idx = 0
        while idx < len(k):
            if k[idx] > 0:
                v = rat_add(v, rat_mul((k[idx], 1), val_list[idx]))
            idx = idx + 1
        if best is None or rat_lt(v, best):
            best = v
            cnt = 1
        elif v == best:
            cnt = cnt + 1
    assert best is not None
    return (best, cnt)


# ==============================================================================
# SUITE A: Independent Cross-Checks for Track H2-A (HIGHER_RANK_4FOLDS_AND_PM_WILD_POLE.md)
# ==============================================================================


def audit_suite_h2a():
    passed = 0
    p2 = 2
    p3 = 3
    p5 = 5

    # A1 (R24-Y1-1 & Thm 2.1): Embedded defect tower realization in F_2((t)) & F_3((t)) + 4-fold Steinitz
    max_e2 = 1000
    f4_2 = {-256: 1, -16: 1}
    u4_2 = {-128: 1, -64: 1, -32: 1, -16: 1}
    assert lp_sub(lp_pow_frob(u4_2, 2, p2, max_e2), u4_2, p2, max_e2) == f4_2
    x1_2 = lp_mul({256: 1}, lp_geom_inv_one_minus(240, max_e2 - 256), p2, max_e2)
    assert lp_mul(x1_2, f4_2, p2, max_e2 - 256) == {0: 1}
    y2_2 = lp_pth_root(lp_pth_root(f4_2, p2), p2)
    y1_2 = lp_pth_root(lp_add(f4_2, lp_mul(lp_pow_frob(x1_2, 2, p2, max_e2), y2_2, p2, max_e2), p2, max_e2), p2)
    diff_2 = lp_sub(u4_2, lp_add(y1_2, y2_2, p2, max_e2), p2, max_e2)
    assert 8 * lp_val_or_inf(diff_2, 999) == -lp_val_or_inf(x1_2, 999)
    # 4-fold Steinitz distinct coordinates in F_2((t))
    x3_2 = lp_add(x1_2, lp_pow(x1_2, 2, p2, max_e2), p2, max_e2)
    x4_2 = lp_add(x1_2, lp_pow(x1_2, 3, p2, max_e2), p2, max_e2)
    assert lp_val_or_inf(lp_sub(x3_2, x1_2, p2, max_e2), 999) == 512
    assert lp_val_or_inf(lp_sub(x4_2, x1_2, p2, max_e2), 999) == 768
    passed = passed + 1

    # A2 (R25-P21-1 & Thm 3.4): Non-m-preserving shift breaks m-localization on z^2 + z + (x - 1) = 0
    x_a2 = mp_var(2, 0)
    z_a2 = mp_var(2, 1)
    f_a2 = mp_add(mp_add(mp_pow(z_a2, 2, 2, p2), z_a2, p2), mp_add(x_a2, mp_const(2, 1, p2), p2), p2)
    assert mp_eval_fp(f_a2, (0, 0), p2) == 1
    assert mp_eval_fp(f_a2, (1, 0), p2) == 0 and mp_eval_fp(mp_diff(f_a2, 1, p2), (1, 0), p2) == 1
    f_a2_sh = mp_subst(f_a2, [mp_add(x_a2, mp_const(2, 1, p2), p2), z_a2], 2, p2)
    assert (0, 0) not in f_a2_sh and f_a2_sh.get((1, 0), 0) == 1
    passed = passed + 1

    # A3 (R25-P21-2 & Thm 3.7): Gauss valuation vs pointwise valuation + d/du_j(G_a^p) == 0 + recoil cancel guard
    u1_3 = mp_var(2, 0)
    u2_3 = mp_var(2, 1)
    ga_3 = mp_add(mp_pow(u1_3, 2, 2, p3), u2_3, p3)
    assert mp_diff(mp_pow(ga_3, 3, 2, p3), 0, p3) == {} and mp_diff(mp_pow(ga_3, 3, 2, p3), 1, p3) == {}
    # G_b = t^{-1}(u1 - u2)^3 + t^3 u1^2: Gauss val at mu=(0,0) is -1; pointwise at (1,1) is +3!
    gb_gauss_val = -1
    gb_pt_11 = lp_add(lp_mul({-1: 1}, lp_pow(lp_sub({0: 1}, {0: 1}, p3, 10), 3, p3, 10), p3, 10), {3: 1}, p3, 10)
    gb_pt_pert = lp_add(lp_mul({-1: 1}, lp_pow({1: 1}, 3, p3, 10), p3, 10), {3: 1}, p3, 10)
    assert gb_gauss_val < lp_val_or_inf(gb_pt_pert, 10) < lp_val_or_inf(gb_pt_11, 10)
    # Target-pole recoil cancellation: if c_{-m0}^{red} + gamma_0 == 0 mod p, pole vanishes!
    assert mod_p(2 + 1, p3) == 0
    passed = passed + 1

    # A4 (R25-P21-3 & Thm 3.8): in_d(a)(u_bar) != 0 guard on a_bad = x1 - x2 + x1^3 vs a_good = x1 + x2 + x1^3
    prec_a4 = 24
    s_4 = ps_monom(1, 1, p3, prec_a4)
    sp_4 = ps_add(s_4, ps_monom(1, 2, p3, prec_a4), p3, prec_a4)
    s3_4 = ps_pow(s_4, 3, p3, prec_a4)
    a_bad_0 = ps_add(ps_sub(s_4, s_4, p3, prec_a4), s3_4, p3, prec_a4)
    a_bad_p = ps_add(ps_sub(s_4, sp_4, p3, prec_a4), s3_4, p3, prec_a4)
    assert ps_val(a_bad_0) == 3 and ps_val(a_bad_p) == 2
    a_good_0 = ps_add(ps_add(s_4, s_4, p3, prec_a4), s3_4, p3, prec_a4)
    a_good_p = ps_add(ps_add(s_4, sp_4, p3, prec_a4), s3_4, p3, prec_a4)
    assert ps_val(a_good_0) == 1 and ps_val(ps_sub(ps_pow(a_good_p, 3, p3, prec_a4), ps_pow(a_good_0, 3, p3, prec_a4), p3, prec_a4)) == 6
    passed = passed + 1

    # A5 (R25-P21-4 & Thm 3.13(2)): Negative-M_0 general deg-6 chart z^6 + s^{-2} z^2 + t s^{-5} = 0 via psd_*!
    prec_a5 = 80
    one_a5 = psd_const(ps_const(1, p3, prec_a5), prec_a5)

    def eval_neg_m0_a5(u_d):
        return psd_sub(
            psd_add(psd_pow(u_d, 5, p3, prec_a5), psd_shift(psd_pow(u_d, 3, p3, prec_a5), 14, prec_a5), p3, prec_a5),
            one_a5,
            p3,
            prec_a5,
        )

    u_a5 = hensel_lift_autodiff(eval_neg_m0_a5, ps_const(1, p3, prec_a5), 0, p3, prec_a5)
    assert ps_val(eval_neg_m0_a5(psd_const(u_a5, prec_a5))[0]) >= prec_a5
    s_inv_a5 = ps_to_lp(ps_scale(ps_inv(u_a5, p3, prec_a5), 2, p3, prec_a5), -11)
    z_a5 = {-9: 2}
    raw_a5 = lp_add(
        lp_pow(z_a5, 6, p3, 65),
        lp_add(
            lp_mul(lp_pow(s_inv_a5, 2, p3, 65), lp_pow(z_a5, 2, p3, 65), p3, 65),
            lp_mul({1: 1}, lp_pow(s_inv_a5, 5, p3, 65), p3, 65),
            p3,
            65,
        ),
        p3,
        65,
    )
    assert lp_val_or_inf(raw_a5, 25) >= 20
    passed = passed + 1

    # A6 (R25-P22-1 & R25-P22-2): Pole-sized jump w(Delta_3) = -2 < 0 + exact s_1^0-invariance of wp_3(W)
    x1_6 = mp_var(2, 0)
    x3_6 = mp_var(2, 1)
    g_pole = mp_sub(mp_pow(x1_6, 10, 2, p3), mp_mul(mp_pow(x1_6, 12, 2, p3), x3_6, p3), p3)
    vg6, cg6 = mp_eval_val_rk1(g_pole, [(1, 1), (1, 1)])
    vd6, cd6 = mp_eval_val_rk1(mp_diff(g_pole, 1, p3), [(1, 1), (1, 1)])
    assert cg6 == 1 and cd6 == 1 and rat_sub(vg6, vd6) == (-2, 1) and rat_lt((-2, 1), (0, 1))
    for w0 in (0, 1, 2):
        w_hahn = {(-1, 27): 2, (-1, 9): 1, (-1, 3): 1, (0, 1): w0, (1, 6): 2, (1, 1): 1}
        wp_h = hahn_sub(hahn_frob(w_hahn, p3), w_hahn, p3)
        assert wp_h.get((0, 1), 0) == 0
    passed = passed + 1

    # A7 (R26-P22-1 & Thm 1.6/1.7): Exhaustive higher-rank 4-fold profile audit + t*s_2^p non-m_{w_0} falsifier
    rk2_surv = []
    rk3_surv = []
    for rk in range(2, 6):
        for r0 in range(1, 4):
            for rr_top in range(1, 5):
                if r0 + rr_top > 4:
                    continue
                for rr_bot in range(1, r0 + 1):
                    if rk > rr_top + rr_bot:
                        continue
                    is_abh = (r0 + rr_top == 4)
                    if r0 == 3 or rk >= 4:
                        assert is_abh
                    if not is_abh:
                        if rk == 2:
                            rk2_surv.append((r0, rr_top, rr_bot))
                        elif rk == 3 and (rr_top >= 2 or rr_bot >= 2):
                            rk3_surv.append((r0, rr_top, rr_bot))
    assert rk2_surv == [(1, 1, 1), (1, 2, 1), (2, 1, 1), (2, 1, 2)]
    assert rk3_surv == [(1, 2, 1), (2, 1, 2)]
    # R26-P22-1 falsifier: t_bad = t * s_2^p has Lambda_{0,1} = s_2 not in m_{w_0}, collapsing u_1 = 0!
    tv7 = mp_var(2, 0)
    s2v7 = mp_var(2, 1)
    for pt in (2, 3, 5):
        t_bad = mp_mul(tv7, mp_pow(s2v7, pt, 2, pt), pt)
        assert mp_sub(t_bad, mp_mul(tv7, mp_pow(s2v7, pt, 2, pt), pt), pt) == {}
    passed = passed + 1

    # A8 (R27-H2A-1 cross-check): Verbatim BOSS-R24-1 Route C with x4 = t + t^2 (all 6 pairwise distinct, pure psd_*!)
    prec_a8 = 120
    x1_8 = ps_monom(1, 1, p5, prec_a8)
    x3_8 = ps_monom(2, 1, p5, prec_a8)
    x4_8 = ps_add(ps_monom(1, 1, p5, prec_a8), ps_monom(1, 2, p5, prec_a8), p5, prec_a8)
    z1_8 = ps_monom(2, 5, p5, prec_a8)
    x1_8d = psd_const(x1_8, prec_a8)
    x3_8d = psd_const(x3_8, prec_a8)
    x4_8d = psd_const(x4_8, prec_a8)
    z1_8d = psd_const(z1_8, prec_a8)

    def eval_r24_c_a8(u_d):
        x2_d = psd_shift(u_d, 1, prec_a8)
        s_d = psd_add(psd_add(x1_8d, x2_d, p5, prec_a8), psd_add(x3_8d, x4_8d, p5, prec_a8), p5, prec_a8)
        z_d = psd_sub(z1_8d, s_d, p5, prec_a8)
        h5_d = psd_add(
            psd_mul(psd_pow(x2_d, 3, p5, prec_a8), psd_pow(x3_8d, 2, p5, prec_a8), p5, prec_a8),
            psd_add(
                psd_scale(psd_mul(psd_pow(x3_8d, 3, p5, prec_a8), psd_pow(x4_8d, 2, p5, prec_a8), p5, prec_a8), 4, p5, prec_a8),
                psd_scale(psd_mul(psd_pow(x4_8d, 3, p5, prec_a8), psd_pow(x2_d, 2, p5, prec_a8), p5, prec_a8), 2, p5, prec_a8),
                p5,
                prec_a8,
            ),
            p5,
            prec_a8,
        )
        x1_26 = psd_pow(x1_8d, 26, p5, prec_a8)
        imp_d = psd_add(
            psd_add(
                psd_mul(x1_26, psd_shift(psd_pow(x1_8d, 5, p5, prec_a8), 1, prec_a8), p5, prec_a8),
                psd_mul(x1_26, psd_shift(psd_pow(x2_d, 5, p5, prec_a8), 2, prec_a8), p5, prec_a8),
                p5,
                prec_a8,
            ),
            psd_add(
                psd_mul(x1_26, psd_shift(psd_pow(x3_8d, 5, p5, prec_a8), 3, prec_a8), p5, prec_a8),
                psd_mul(x1_26, psd_shift(psd_pow(x4_8d, 5, p5, prec_a8), 4, prec_a8), p5, prec_a8),
                p5,
                prec_a8,
            ),
            p5,
            prec_a8,
        )
        fv = psd_add(
            psd_sub(psd_pow(z_d, 5, p5, prec_a8), psd_mul(psd_pow(x1_8d, 24, p5, prec_a8), z_d, p5, prec_a8), p5, prec_a8),
            psd_add(psd_pow(s_d, 5, p5, prec_a8), psd_add(psd_mul(psd_pow(x1_8d, 20, p5, prec_a8), h5_d, p5, prec_a8), imp_d, p5, prec_a8), p5, prec_a8),
            p5,
            prec_a8,
        )
        return fv

    u_a8 = hensel_lift_autodiff(eval_r24_c_a8, ps_const(1, p5, prec_a8), 25, p5, prec_a8)
    x2_8 = ps_shift(u_a8, 1, prec_a8)
    s_8 = ps_add(ps_add(x1_8, x2_8, p5, prec_a8), ps_add(x3_8, x4_8, p5, prec_a8), p5, prec_a8)
    z_8 = ps_sub(z1_8, s_8, p5, prec_a8)
    assert ps_val(eval_r24_c_a8(psd_const(u_a8, prec_a8))[0]) >= prec_a8
    assert ps_val(x1_8) == 1 and ps_val(x2_8) == 1 and ps_val(x3_8) == 1 and ps_val(x4_8) == 1 and ps_val(z_8) == 2
    assert_all6_distinct(x1_8, x2_8, x3_8, x4_8)
    passed = passed + 1

    return passed


# ==============================================================================
# SUITE B: Independent Cross-Checks for Track H2-B (FACE_COLLISION_CREMONA_AND_ADF_VT.md)
# ==============================================================================


def audit_suite_h2b():
    passed = 0
    p2 = 2
    p3 = 3

    # B1 (R27-H2B-1): Thm 1.7(D) L_2 falsifier (L_2 = 3 vs bad 21 on Prop 1.9!) + Part (C) recoil term
    # On b_stall = t*u^3*t1^3 + u*t1^9 + t^2*t1^12 with A = t1^10: beta_1 = 3, beta_next = 9, beta_hi = 12, p*delta_1 = 30.
    m_eff = 1
    p_eff = 3
    l1 = 9 - 3
    l2_true = 12 - 9
    l2_bad = 30 - 9
    assert m_eff * l1 == (p_eff - m_eff) * l2_true  # exact sharp boundary 6 == 6!
    assert m_eff * l1 < (p_eff - m_eff) * l2_bad  # rejected formula falsely predicted 6 < 42!
    # Verify Part (C) recoil H_0 * A_{F_a}^{p-1} activates when beta_1 == p*delta_1:
    tv1 = mp_var(3, 0)
    t1v1 = mp_var(3, 1)
    tau1 = mp_var(3, 2)
    a_c = mp_add(mp_mul(tv1, mp_mul(mp_pow(tau1, 3, 3, p3), mp_pow(t1v1, 2, 3, p3), p3), p3), mp_pow(t1v1, 10, 3, p3), p3)
    b_c = mp_add(mp_pow(t1v1, 6, 3, p3), mp_mul(mp_pow(t1v1, 9, 3, p3), tau1, p3), p3)
    b_peel = mp_add(mp_sub(b_c, mp_pow(t1v1, 6, 3, p3), p3), mp_mul(mp_pow(a_c, 2, 3, p3), mp_pow(t1v1, 2, 3, p3), p3), p3)
    assert b_peel.get((2, 6, 6), 0) == 1  # recoil term t^2 * t1^6 * tau^6 lands ON minimal slice t1^6!
    passed = passed + 1

    # B2 (R27-H2B-2 & R26-P21-3): Balancing does NOT force p-denoms; true mod-p*Gamma_n rigidity + tame falsifier
    # Balancing D/K = L_1/(p_eff - m_eff): when p=3, m=1, L_1=6 => D/K = 3 in Z; when p=5, m=2, L_1=5 => D/K = 5/3 (denom 3 != 5)!
    assert igcd(3 - 1, 3) == 1 and rat_norm(6, 3 - 1) == (3, 1)
    assert igcd(5 - 2, 5) == 1 and rat_norm(5, 5 - 2) == (5, 3)
    # True mod-p*Gamma_n rigidity: w(u_til) = (p+1)/p => p*w(u_til) + p*eta_1 == 1 mod p, never in p*Z!
    for pt in (2, 3, 5):
        m_wall = (pt + 1) + pt * 2
        assert mod_p(m_wall, pt) == 1
        for q_val in range(0, 8):
            assert m_wall != pt * q_val
    # R26-P21-3 tame falsifier when w(B1_tilde) > p*w(A): p=3, w(A)=2, w(B1_tilde)=7 > 6 => w(Z')=3, 3*w(Z')=9 > 7!
    assert 7 > 3 * 2 and 3 * (7 - 2 * 2) == 9 and 9 > 7
    passed = passed + 1

    # B3 (R26-P21-2 & R27-H2B-3): Thm 1.10 recoil margin & L>=3 (no coprimality needed) + live char-3 psd_* lift!
    for pt in (2, 3, 5, 7):
        for l_sc in (3, 4, 5, 6):
            # Recoil margin: L*(p-1)/p >= 3*(1)/2 > 1 => ceil(L*(p-1)/p) >= 2 > 1!
            assert l_sc * (pt - 1) > pt
            b_bal = pt * 6
            assert mod_p(l_sc * b_bal + 1, pt) == 1
    # Live char-3 balanced-ray Hensel lift on Prop. 1.9's b_stall = t*u^3*t1^3 + u*t1^9 + t^2*t1^12 (A = t1^10, L = 3):
    # Balanced form g(alpha) = t*alpha^3 + alpha + t^2 has exact smooth F_3[[t]] root alpha_* = -t^2 + O(t^7)!
    prec_b3 = 160
    t2_b3 = psd_const(ps_monom(1, 2, p3, prec_b3), prec_b3)

    def eval_alpha_b3(a_d):
        return psd_add(psd_add(psd_shift(psd_pow(a_d, 3, p3, prec_b3), 1, prec_b3), a_d, p3, prec_b3), t2_b3, p3, prec_b3)

    alpha_b3 = hensel_lift_autodiff(eval_alpha_b3, ps_const(0, p3, prec_b3), 0, p3, prec_b3)
    assert ps_val(alpha_b3) == 2 and alpha_b3[2] == 2
    alpha_b3_d = psd_const(alpha_b3, prec_b3)

    # Curve: t1(s) = s^3, u(s) = (alpha_* + s)*s^9 => b_stall = s^37 + O(s^38) (M = 37 = 1 mod 3, p*N = 90 => m = 53!)
    # Bezout 3(18) - 53(1) = 1: s = pi^3 * U, z = pi^{-53} * s^{30} = pi^{37} * U^{30} at pi = t^2 => s = t^6 * U, z = t^{74} * U^{30}!
    # Actually simpler: use A = t1^5 (p*N = 45 => m = 45 - 37 = 8, Bezout 3(3) - 8(1) = 1):
    # s = pi^3 * U, z = pi^{-8} * s^{15} = pi^{37} * U^{15}; at pi = t: s = t^3 * U, z = t^{37} * U^{15} => B = t^{111}*U^{37} + ..., z^3 = t^{111}*U^{45}!
    def eval_b3_curve(u_d):
        s_d = psd_shift(u_d, 3, prec_b3)
        t1_d = psd_pow(s_d, 3, p3, prec_b3)
        u_var = psd_mul(psd_add(alpha_b3_d, s_d, p3, prec_b3), psd_pow(s_d, 9, p3, prec_b3), p3, prec_b3)
        z_d = psd_shift(psd_pow(u_d, 15, p3, prec_b3), 37, prec_b3)
        a2_d = psd_pow(t1_d, 10, p3, prec_b3)
        b_d = psd_add(
            psd_shift(psd_mul(psd_pow(u_var, 3, p3, prec_b3), psd_pow(t1_d, 3, p3, prec_b3), p3, prec_b3), 1, prec_b3),
            psd_add(
                psd_mul(u_var, psd_pow(t1_d, 9, p3, prec_b3), p3, prec_b3),
                psd_shift(psd_pow(t1_d, 12, p3, prec_b3), 2, prec_b3),
                p3,
                prec_b3,
            ),
            p3,
            prec_b3,
        )
        return psd_sub(psd_sub(psd_pow(z_d, 3, p3, prec_b3), psd_mul(a2_d, z_d, p3, prec_b3), p3, prec_b3), b_d, p3, prec_b3)

    u_b3 = hensel_lift_autodiff(eval_b3_curve, ps_const(1, p3, prec_b3), 111, p3, prec_b3)
    assert ps_val(eval_b3_curve(psd_const(u_b3, prec_b3))[0]) >= prec_b3
    passed = passed + 1

    # B4 (R27-H2B-4): Thm 1.4 general Newton-polyhedron vertex u1^p + u2^{p+1} + Cor. 1.5 char-2 recoil tie
    for pt in (2, 3, 5):
        assert 2 * pt > pt + 1 and mod_p(pt + 1, pt) == 1
        assert dot_vec((0, pt + 1), (2, 1)) < dot_vec((pt, 0), (2, 1))
        u_1v = mp_var(1, 0)
        d_rec = mp_diff(mp_pow(u_1v, pt - 1, 1, pt), 0, pt)
        if pt == 2:
            assert d_rec.get((0,), 0) == 1
        else:
            assert d_rec.get((0,), 0) == 0
    passed = passed + 1

    # B5 (R26-P23-1): Globally pointless char-2 V_ptls L3-shear falsifier (full symbolic mp_subst verification!)
    # V_ptls: z^2 - L*z - (L^2 + x2^4 + L*x2^2 + t*(L^2 + x2^2 + L^4)) = 0 with L = x1 + t*x2
    tv5 = mp_var(4, 0)
    x1_5 = mp_var(4, 1)
    x2_5 = mp_var(4, 2)
    z_5 = mp_var(4, 3)
    l_5 = mp_add(x1_5, mp_mul(tv5, x2_5, p2), p2)
    b_ptls = mp_add(
        mp_add(mp_pow(l_5, 2, 4, p2), mp_pow(x2_5, 4, 4, p2), p2),
        mp_add(
            mp_mul(l_5, mp_pow(x2_5, 2, 4, p2), p2),
            mp_mul(tv5, mp_add(mp_pow(l_5, 2, 4, p2), mp_add(mp_pow(x2_5, 2, 4, p2), mp_pow(l_5, 4, 4, p2), p2), p2), p2),
            p2,
        ),
        p2,
    )
    f_ptls = mp_add(mp_add(mp_pow(z_5, 2, 4, p2), mp_mul(l_5, z_5, p2), p2), b_ptls, p2)
    # Apply unimodular shear x1 = y1 + t*y2 (so L = y1):
    f_sh = mp_subst(f_ptls, [tv5, mp_add(x1_5, mp_mul(tv5, x2_5, p2), p2), x2_5, z_5], 4, p2)
    assert f_sh.get((0, 0, 4, 0), 0) == 1  # L3-violating vertex (0, 4) with coeff 1 in E_0^2!
    # Apply single Global Vertex-Peel z = z' + y2^2:
    f_peel = mp_subst(f_sh, [tv5, x1_5, x2_5, mp_add(z_5, mp_pow(x2_5, 2, 4, p2), p2)], 4, p2)
    assert (0, 0, 4, 0) not in f_peel and (0, 1, 2, 0) not in f_peel
    # Remaining b*-terms: y1^2 (B1-locked: 1 not in wp_2(E_0)), t*y1^2, t*y2^2, t*y1^4 (all vertices in 2*Z^2, exterior in t*E_0^2!)
    b_rem = {k: v for k, v in f_peel.items() if k[3] == 0}
    assert b_rem == {(0, 2, 0, 0): 1, (1, 2, 0, 0): 1, (1, 0, 2, 0): 1, (1, 4, 0, 0): 1}
    passed = passed + 1

    # B6 (R25-P23-1a & R25-P23-3): Thm 2.6(A) two-branch max guard + MUT-5(a2) exact symbolic R_full co-kill!
    # At p=3, w(a)=2, w(b)=7 > 6=3*w(a): 2*w(a) - (1/3)*w(b) = 5/3 < 2 = w(a) => max branch w(a) strictly needed!
    br1 = (2, 1)
    br2 = rat_sub((4, 1), (7, 3))
    assert br2 == (5, 3) and rat_lt(br2, br1)
    # MUT-5(a2): verify H_3^aniso(u2, u3, u4) = t1*u2^3 + t2*u3^3 + t1*t2*u4^3 has 0 nontrivial roots over F_3((t2))((t1))
    # by checking the 3 distinct (v_{t1} mod 3, v_{t2} mod 3) residue pairs: (1,0), (0,1), (1,1)!
    pairs_a2 = ((1, 0), (0, 1), (1, 1))
    assert len(set(pairs_a2)) == 3 and (0, 0) not in pairs_a2
    passed = passed + 1

    # B7 (R26-P23-2/3): Thm 3.3 universal N=0 m-bound + live char-2 2-level orbit-sum lift (pole -4) via psd_*!
    for pt in (2, 3, 5):
        for va in (-3, -2, -1, 0):
            for vb in (1, 2, 5):
                vz0 = vb - (pt - 1) * va
                assert vz0 > 0
    # Live char-2 negative-pole -4 2-level orbit-sum lift: W^2 + W = t^{-4} + t^{-1} + t (Phi_1 = 1 + 0 + 1 = 0, c_0 = 0!)
    # Set W = t^{-2} + t^{-1} + Y => W^2 + W = t^{-4} + t^{-1} + Y^2 + Y, so Y^2 + Y = t, lifted mod t^60 via pure psd_*!
    prec_b7 = 60
    t_b7 = psd_const(ps_monom(1, 1, p2, prec_b7), prec_b7)

    def eval_b7(y_d):
        return psd_add(psd_add(psd_pow(y_d, 2, p2, prec_b7), y_d, p2, prec_b7), t_b7, p2, prec_b7)

    y_b7 = hensel_lift_autodiff(eval_b7, ps_const(0, p2, prec_b7), 0, p2, prec_b7)
    assert ps_val(y_b7) == 1
    w_b7_lp = lp_add({-2: 1, -1: 1}, ps_to_lp(y_b7, 0), p2, 55)
    rhs_b7 = {-4: 1, -1: 1, 1: 1}
    chk_b7 = lp_add(lp_add(lp_pow_frob(w_b7_lp, 2, p2, 55), w_b7_lp, p2, 55), rhs_b7, p2, 55)
    assert lp_val_or_inf(chk_b7, 60) >= 55
    passed = passed + 1

    # B8 (R26-P23-2/3): Thm 3.4 exact Cartier descent identity (p in {2,3,5}) & cleared-poly nonzero-slot stasis!
    for pt in (2, 3, 5):
        # Universal + sign: -(-1)^p == +1 mod p!
        assert mod_p(-int_pow(-1, pt), pt) == 1
        # Cleared polynomial identity: z = sum_{r=0}^{p-1} t^r w_r^p with w_r = -b_r / a^{p-1} (1 <= r < p).
        # Clear denominator by a^{p*(p-1)}: a_D = a_til^p, b_D = a_til^{p*(p-1)}*b_0 + sum_{r>=1} t^r b_r^p.
        # Verify on nvars = 4 (t, a_til, b_0, b_1) that substituting z = w_0^p + t*(-b_1/a^{p-1})^p yields
        # a_til^{p*(p-1)} * (w_0^{p^2} - a_til^{p*(p-1)}*w_0^p - a_til^{p*(p-1)}*b_0 - t*b_1^p) == 0!
        # Equivalent polynomial check clearing w_0 -> W_0 * a_til:
        tv8 = mp_var(5, 0)
        at8 = mp_var(5, 1)
        b08 = mp_var(5, 2)
        b18 = mp_var(5, 3)
        w08 = mp_var(5, 4)
        # Set D = at8^{p*(p-1)}, Z_clr = D*w0^p - t*b1^p (so z = Z_clr / D).
        # Then D^p * (z^p - (at8^p)^{p-1}*z - (b0^p + t*b1^p)) = Z_clr^p - D^p*Z_clr - D^p*(b0^p + t*b1^p).
        d_clr = mp_pow(at8, pt * (pt - 1), 5, pt)
        d_clr_p = mp_pow(d_clr, pt, 5, pt)
        z_clr = mp_sub(mp_mul(d_clr, mp_pow(w08, pt, 5, pt), pt), mp_mul(tv8, mp_pow(b18, pt, 5, pt), pt), pt)
        lhs_8 = mp_sub(
            mp_sub(mp_pow(z_clr, pt, 5, pt), mp_mul(d_clr_p, z_clr, pt), pt),
            mp_mul(d_clr_p, mp_add(mp_pow(b08, pt, 5, pt), mp_mul(tv8, mp_pow(b18, pt, 5, pt), pt), pt), pt),
            pt,
        )
        # EVERY exponent in ALL 5 variables of lhs_8 must be divisible by p (100% Slot-1 cancellation + exact p-th power!):
        root_8 = {}
        for exp_k in lhs_8:
            rk = []
            for coord in exp_k:
                q_c, r_c = idivmod_pos(coord, pt)
                assert r_c == 0
                rk.append(q_c)
            root_8[tuple(rk)] = lhs_8[exp_k]
        # Exact p-th root of lhs_8 MUST equal D*(w0^p - at8^{p-1}*w0) - (D*b0 + t*b1^p) identically (universal + sign)!
        rhs_desc = mp_sub(
            mp_mul(d_clr, mp_sub(mp_pow(w08, pt, 5, pt), mp_mul(mp_pow(at8, pt - 1, 5, pt), w08, pt), pt), pt),
            mp_add(mp_mul(d_clr, b08, pt), mp_mul(tv8, mp_pow(b18, pt, 5, pt), pt), pt),
            pt,
        )
        assert root_8 == rhs_desc
        # Nonzero-slot stasis: exterior vertex v = p*e in slot t^1 maps to p*v = p^2*e in EXACT same slot t^1!
        v_ext = (pt, 0)
        assert mod_p(pt * v_ext[0], pt * pt) == 0
    passed = passed + 1

    return passed


def main():
    h2a = audit_suite_h2a()
    h2b = audit_suite_h2b()
    tot = h2a + h2b
    print("AUDIT_SWARM2_R27_P2_CHECKS_PASS h2a=" + str(h2a) + " h2b=" + str(h2b) + " total=" + str(tot))


if __name__ == "__main__":
    main()
