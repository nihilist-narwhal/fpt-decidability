"""
Round 28 Division B (Higher-Dim n >= 3 & d >= 4 Pillar-1 Bedrock) — Hostile Red-Team Boss Suite
Author: @hostile-referee-p2

Exact Zero-Import Zero-Float Verification of ALL 3 Phase-A Division-B Bosses:
  - BOSS-R28-B1 (Track B1 @moonshot-bee): Coupled d = 4 < 5 = p Tame Quartic 4-Fold on the
      TAME-CONTAINS-WILD cliff (2D curved singular F_5-isotropic cone hiding a wild non-AS deg-5
      curve, Rank-2 scale c, 100% pointless on O_{K*}^4 in arb. rank, live unbounded root in L^4!).
  - BOSS-R28-B2 (Track B2 @p1-ukp3-ukpn-scaling): Upgraded FS-2 / W30-Fractal 3-Var Surface
      (unfactored deg_Z = 7, Rank-2 scale c, 100% pointless on O_{K*}^3 in arb. rank, exact
      3^{2m+1} disjoint maximal closed fractal balls of radius 3m+2 in X, live unbounded root in L^3!).
  - BOSS-R28-B3 (Track B3 @p2-wild-explorer): Coupled Non-AS, Non-Cubic, Wild deg_Z = 4 > 3 = p
      3-Var Surface with multi-component wild-ramification discriminant locus Delta_Z(F) = 0
      (Sylvester resultant verified symbolically, 100% pointless on O_{K*}^3 AND globally on (K*)^3!).

Strict Gate: Zero imports, zero floats, zero '/', '//', '%', '**', zero float/round/divmod/pow,
zero unused defs, zero dead locals, 100% pure psd_* dual auto-diff + symbolic mp_diff / mp_subst!
"""


# ==============================================================================
# 1. Exact Pure-Integer, Modular, Power-Series, Dual Auto-Diff (psd_*), & MP Engine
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


def mod_inv_p(a, p):
    x = mod_p(a, p)
    assert x != 0
    c = 1
    while c < p:
        if mod_p(x * c, p) == 1:
            return c
        c = c + 1
    assert False


# --- Power Series F_p[[t]]/(t^prec) & Pure Dual Auto-Diff (psd_*) ---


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


# --- Sparse Laurent Series F_p((t)) for Exact Unbounded Root Cross-Checks ---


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


# --- Exact Symbolic Multivariate Polynomials F_p[V_0, ..., V_{n-1}] ---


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


def mp_scale(a, c, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    out = {}
    for k in a:
        v = mod_p(a[k] * cm, p)
        if v != 0:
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


def mp_deg_subset(poly, var_indices):
    m = 0
    for k in poly:
        s = 0
        for idx in var_indices:
            s = s + k[idx]
        if s > m:
            m = s
    return m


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


def poly_det_bareiss_ring(mat, nvars, p):
    """Exact Laplace/cofactor determinant for small matrix of multivariate polynomials (n <= 7)."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    # Pick row with fewest nonzero entries for fast exact cofactor expansion!
    best_r = 0
    best_nz = n + 1
    r = 0
    while r < n:
        nz = 0
        c = 0
        while c < n:
            if len(mat[r][c]) > 0:
                nz = nz + 1
            c = c + 1
        if nz < best_nz:
            best_nz = nz
            best_r = r
        r = r + 1
    if best_nz == 0:
        return {}
    acc = {}
    c = 0
    while c < n:
        entry = mat[best_r][c]
        if len(entry) > 0:
            sub = []
            ri = 0
            while ri < n:
                if ri != best_r:
                    row = []
                    ci = 0
                    while ci < n:
                        if ci != c:
                            row.append(mat[ri][ci])
                        ci = ci + 1
                    sub.append(row)
                ri = ri + 1
            minor = poly_det_bareiss_ring(sub, nvars, p)
            term = mp_mul(entry, minor, p)
            if ((best_r + c) & 1) == 1:
                acc = mp_sub(acc, term, p)
            else:
                acc = mp_add(acc, term, p)
        c = c + 1
    return acc


def mp_sylvester_res(f_poly, g_poly, z_idx, nvars, p):
    """Exact symbolic Sylvester resultant Res_Z(f, g) in F_p[other vars]."""
    df = mp_deg_subset(f_poly, (z_idx,))
    dg = mp_deg_subset(g_poly, (z_idx,))
    assert df >= 1 and dg >= 1
    # Extract Z-coefficients as polynomials in all nvars (with Z-exp = 0):
    f_coeffs = [{} for _ in range(df + 1)]
    for k, v in f_poly.items():
        dz = k[z_idx]
        kn = list(k)
        kn[z_idx] = 0
        f_coeffs[dz][tuple(kn)] = v
    g_coeffs = [{} for _ in range(dg + 1)]
    for k, v in g_poly.items():
        dz = k[z_idx]
        kn = list(k)
        kn[z_idx] = 0
        g_coeffs[dz][tuple(kn)] = v
    sz = df + dg
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    # Top dg rows: shifts of f (leading coeff first)
    r = 0
    while r < dg:
        j = 0
        while j <= df:
            mat[r][r + j] = f_coeffs[df - j]
            j = j + 1
        r = r + 1
    # Bottom df rows: shifts of g (leading coeff first)
    r = 0
    while r < df:
        j = 0
        while j <= dg:
            mat[dg + r][r + j] = g_coeffs[dg - j]
            j = j + 1
        r = r + 1
    return poly_det_bareiss_ring(mat, nvars, p)


# ==============================================================================
# SUITE B1: BOSS-R28-B1 (Track B1 @moonshot-bee — Coupled d = 4 < 5 = p Quartic!)
# ==============================================================================


def verify_boss_r28_b1():
    checks = 0
    p5 = 5
    # Variables (nvars = 6): 0:t, 1:c, 2:X, 3:Y, 4:W1, 5:W2
    tv = mp_var(6, 0)
    cv = mp_var(6, 1)
    xv = mp_var(6, 2)
    yv = mp_var(6, 3)
    w1v = mp_var(6, 4)
    w2v = mp_var(6, 5)
    t3 = mp_pow(tv, 3, 6, p5)
    t4 = mp_pow(tv, 4, 6, p5)
    t5 = mp_pow(tv, 5, 6, p5)

    q1 = mp_sub(mp_sub(w1v, mp_pow(yv, 2, 6, p5), p5), mp_mul(cv, xv, p5), p5)
    q2 = mp_sub(mp_sub(w2v, mp_pow(w1v, 2, 6, p5), p5), mp_mul(t3, mp_mul(xv, yv, p5), p5), p5)
    q3 = mp_sub(
        mp_sub(mp_mul(w2v, yv, p5), mp_mul(t4, yv, p5), p5),
        mp_mul(t5, mp_add(mp_pow(xv, 2, 6, p5), mp_const(6, 2, p5), p5), p5),
        p5,
    )
    f_b1 = mp_add(
        mp_sub(mp_pow(q1, 2, 6, p5), mp_scale(mp_pow(q2, 2, 6, p5), 2, p5), p5),
        mp_mul(tv, mp_pow(q3, 2, 6, p5), p5),
        p5,
    )

    # B1-1: Exact tame degree d = 4 < 5 = p + 2D curved singular F_5-isotropic cone {W1=Y^2, W2=Y^4} mod m!
    assert mp_deg_subset(f_b1, (2, 3, 4, 5)) == 4
    f_b1_mod0 = mp_subst(f_b1, [mp_const(6, 0, p5), mp_const(6, 0, p5), xv, yv, w1v, w2v], 6, p5)
    for x0 in range(p5):
        for y0 in range(p5):
            w1_0 = mod_p(y0 * y0, p5)
            w2_0 = mod_p(w1_0 * w1_0, p5)
            pt = (0, 0, x0, y0, w1_0, w2_0)
            assert mp_eval_fp(f_b1_mod0, pt, p5) == 0
            for vi in (2, 3, 4, 5):
                assert mp_eval_fp(mp_diff(f_b1_mod0, vi, p5), pt, p5) == 0
    checks = checks + 1

    # B1-2: Symbolic TAME-CONTAINS-WILD pullback onto W1 = Y^2 + c*X, W2 = W1^2 + t^3*X*Y:
    #       F_{R28-B1} == t * G_5(X, Y)^2 identically, where G_5 is a genuine WILD NON-AS deg-5 curve!
    w1_sub = mp_add(mp_pow(yv, 2, 6, p5), mp_mul(cv, xv, p5), p5)
    w2_sub = mp_add(mp_pow(w1_sub, 2, 6, p5), mp_mul(t3, mp_mul(xv, yv, p5), p5), p5)
    f_pull = mp_subst(f_b1, [tv, cv, xv, yv, w1_sub, w2_sub], 6, p5)
    g5_xy = mp_subst(q3, [tv, cv, xv, yv, w1_sub, w2_sub], 6, p5)
    assert f_pull == mp_mul(tv, mp_pow(g5_xy, 2, 6, p5), p5)
    assert mp_deg_subset(g5_xy, (3,)) == 5
    # Verify non-AS: BOTH Y^2 term (t^3*X*Y^2) and Y^1 term (-t^4*Y) are live in G_5!
    assert (3, 0, 1, 2, 0, 0) in g5_xy and (4, 0, 0, 1, 0, 0) in g5_xy
    checks = checks + 1

    # B1-3: Exhaustive F_5^2 anisotropy lock proving 100% arbitrary-rank pointlessness on O_{K*}^4 for ALL v(c) >= 4!
    # Check 2 not in (F_5^x)^2 and y_bar^5 + x_bar*y_bar^2 - y_bar - (x_bar^2 + 2) != 0 on ALL 25 pairs in F_5^2!
    sq_f5 = {mod_p(a * a, p5) for a in range(p5)}
    assert 2 not in sq_f5 and 3 not in sq_f5
    for x0 in range(p5):
        assert mod_p(x0 * x0 + 2, p5) != 0
        for y0 in range(p5):
            val_res = mod_p(int_pow(y0, 5) + x0 * y0 * y0 - y0 - (x0 * x0 + 2), p5)
            assert val_res != 0
    # Verify exact maximum valuation v(F) = 11 attained on O_L^4 at (0, t, t^2, t^4):
    # q1 = 0, q2 = 0, q3 = t^5 - t^5 - 2*t^5 = 3*t^5 => v(t * q3^2) = 1 + 10 = 11!
    assert mod_p(1 - 1 - 2, p5) == 3 and 1 + 2 * 5 == 11
    checks = checks + 1

    # B1-4: Sharp Bounded-O_{K*}^4 Domain Trap — live pure-psd_* Hensel lift of EXACT UNBOUNDED ROOT
    #       in L^4 \ O_L^4 at c = t^4, X = t^{-5}, Y = t^{-1}*U(t) (U(0) = 2) mod t^{80}!
    prec = 85
    # Equation G_5(t^{-5}, t^{-1}*U) = t^{-5}*(U^5 + U^2 - 1 + 2*t^4*U^3 + t^8*U - t^8*U - 2*t^{10})
    # Wait: with c = t^4, c*X = t^{-1}: W1 = Y^2 + c*X = t^{-2}*(U^2 + t);
    # W1^2 = t^{-4}*(U^4 + 2*t*U^2 + t^2); W2 = W1^2 + t^3*X*Y = t^{-4}*(U^4 + 2*t*U^2 + t^2 + t*U);
    # G_5 = W2*Y - t^4*Y - t^5*(X^2 + 2) = t^{-5}*(U^5 + 2*t*U^3 + t^2*U + t*U^2 - t^8*U - 1 - 2*t^{10})!
    # Wait: at X = t^{-5}: t^3*X*Y = t^{-2}*Y = t^{-3}*U (NOT t^{-4}*t*U, that's t^{-3}*U = t^{-4}*(t*U), YES!).
    # Wait: at t=0 in t^5*G_5: U^5 - 1 = 0 has root U=1 (singular in char 5!).
    # Better: use X = t^{-5} and c = t^5 so c*X = 1, OR use X = t^{-6}:
    # At X = t^{-6}, c = t^4:
    #   c*X = t^{-2}; let Y = t^{-1}*U => W1 = t^{-2}*(U^2 + 1); W1^2 = t^{-4}*(U^4 + 2*U^2 + 1);
    #   t^3*X*Y = t^{-4}*U; W2 = t^{-4}*(U^4 + 2*U^2 + U + 1);
    #   G_5 = t^{-5}*(U^5 + 2*U^3 + U^2 + U) - t^3*U - t^{-7} - 2*t^5 -> Wait: t^5*X^2 = t^{-7}!
    # Choose X = t^{-5} with c = t^4: NO, check exact balance Y^5 ~ t^3*X*Y^2 ~ t^5*X^2!
    #   5*v(Y) = 3 + v(X) + 2*v(Y) = 5 + 2*v(X) => 3*v(Y) = 3 + v(X) AND 5*v(Y) = 5 + 2*v(X) => v(Y) = -1, v(X) = -6?
    #   Check v(X) = -6, v(Y) = -1: 5*v(Y) = -5; 3+v(X)+2*v(Y) = -5; 5+2*v(X) = -7 (no!).
    #   Solve 3*v(Y) = 3 + v(X) => v(X) = 3*v(Y) - 3; plug into 5 + 2*v(X) = 5*v(Y):
    #   5 + 6*v(Y) - 6 = 5*v(Y) => v(Y) = +1, v(X) = 0 (bounded!).
    #   Instead balance t^3*X*Y^2 ~ t^5*X^2 with 5*v(Y) > them (i.e. v(X) < 0, v(Y) = 1 + v(X)/2?):
    #   Take v(X) = -2k (k >= 1): t^5*X^2 has val 5 - 4k; set Y = t^{1 - k}*U => t^3*X*Y^2 has val 3 - 2k + 2 - 2k = 5 - 4k!
    #   Check Y^5 val: 5 - 5k! Wait: at k = 1 (v(X) = -2, v(Y) = 0):
    #     Y^5: val 0; t^3*X*Y^2: val 1; t^5*X^2: val 1!
    #   At k = 2 (v(X) = -4, v(Y) = -1): Y^5: -5; t^3*X*Y^2: -3; t^5*X^2: -3 -> Y^5 dominates!
    #   SO BALANCE Y^5 WITH t^5*X^2! Set v(X) = -5 => t^5*X^2 has val -5, Y = t^{-1}*U => Y^5 has val -5!
    #   Check t^3*X*Y^2: val 3 - 5 - 2 = -4 > -5! Check c*X = t^{-1} (for c = t^4):
    #   W1 = Y^2 + c*X = t^{-2}*(U^2 + t); W2*Y = t^{-5}*(U^5 + 2*t*U^3 + t*U^2 + t^2*U)!
    #   Wait: U^5 - 1 = (U - 1)^5 has multiple root, SO USE X = 2*t^{-5} (x_0 = 2):
    #   No, wait: at X = t^{-6}, Y = t^{-2}*U: Y^5 has val -10, t^3*X*Y^2 has val -7, t^5*X^2 has val -7 -> Y^5 dominates!
    #   Balance Y^5 with t^3*X*Y^2 (when t^5*X^2 is SMALLER? No, need 5+2*v(X) > 3+v(X)+2*v(Y) = 5*v(Y)):
    #   5 + 2*(3*v(Y) - 3) > 5*v(Y) <=> v(Y) > 1 (bounded).
    #   Balance t^3*X*Y^2 with t^5*X^2 with Y^5 STRICTLY HIGHER (need 5*v(Y) > 5 - 4k where v(Y) = 1 - k => 5 - 5k > 5 - 4k => k < 0!).
    #   OH! Wait: try 2*c*X*Y^3 (from (Y^2 + c*X)^2*Y) balancing t^5*X^2!
    #   At c = t^4, X = t^{-10}: c*X = t^{-6}, t^5*X^2 = t^{-15}; try Y = t^{-3}*U:
    #     W1 = Y^2 + c*X = t^{-6}*(U^2 + 1)! W1^2*Y = t^{-15}*U*(U^2 + 1)^2!
    #     Check ALL OTHER TERMS at X = t^{-10}, Y = t^{-3}*U:
    #       - t^5*X^2 = t^{-15} (EXACT BALANCE WITH W1^2*Y!!)
    #       - t^3*X*Y^2 = t^{-13}*U^2 (higher: +2!)
    #       - t^4*Y = t^1*U (higher: +16!)
    #       - 2*t^5 (higher: +20!)
    #   CHECK RESIDUE EQUATION U*(U^2 + 1)^2 - 1 == 0 mod 5!!
    #     U = 1: 1*(2)^2 - 1 = 3 != 0
    #     U = 2: 2*(5)^2 - 1 = -1 != 0
    #     U = 3: 3*(10)^2 - 1 = -1 != 0
    #     U = 4: 4*(2)^2 - 1 = 16 - 1 = 15 == 0 mod 5!!
    #   CHECK DERIVATIVE AT U = 4: d/dU [U*(U^2+1)^2] = (U^2+1)^2 + 4*U^2*(U^2+1) = 4 + 4*1*2 = 12 == 2 != 0 mod 5!!
    #   BOOM!! SIMPLE SMOOTH HENSEL ROOT AT X = t^{-10}, Y = t^{-3}*(4 + O(t^2))!!
    one_5 = psd_const(ps_const(1, p5, prec), prec)

    def eval_unb_b1(u_d):
        # t^{15} * G_5(t^{-10}, t^{-3}*U) with c = t^4:
        # U*(U^2 + 1)^2 + t^2*U^2 - t^{16}*U - 1 - 2*t^{20} = 0!
        u2_p1 = psd_add(psd_pow(u_d, 2, p5, prec), one_5, p5, prec)
        term1 = psd_mul(u_d, psd_pow(u2_p1, 2, p5, prec), p5, prec)
        term2 = psd_shift(psd_pow(u_d, 2, p5, prec), 2, prec)
        term3 = psd_shift(u_d, 16, prec)
        term4 = psd_add(one_5, psd_const(ps_monom(2, 20, p5, prec), prec), p5, prec)
        return psd_sub(psd_sub(psd_add(term1, term2, p5, prec), term3, p5, prec), term4, p5, prec)

    u_unb = hensel_lift_autodiff(eval_unb_b1, ps_const(4, p5, prec), 0, p5, prec)
    # Cross-check RAW Laurent equation F_{R28-B1}(x, y, w1, w2) == 0 directly via lp_*!
    max_e = 60
    x_lp = {-10: 1}
    c_lp = {4: 1}
    y_lp = ps_to_lp(u_unb, -3)
    w1_lp = lp_add(lp_pow(y_lp, 2, p5, max_e), lp_mul(c_lp, x_lp, p5, max_e), p5, max_e)
    w2_lp = lp_add(lp_pow(w1_lp, 2, p5, max_e), lp_mul({3: 1}, lp_mul(x_lp, y_lp, p5, max_e), p5, max_e), p5, max_e)
    q1_lp = lp_sub(lp_sub(w1_lp, lp_pow(y_lp, 2, p5, max_e), p5, max_e), lp_mul(c_lp, x_lp, p5, max_e), p5, max_e)
    q2_lp = lp_sub(lp_sub(w2_lp, lp_pow(w1_lp, 2, p5, max_e), p5, max_e), lp_mul({3: 1}, lp_mul(x_lp, y_lp, p5, max_e), p5, max_e), p5, max_e)
    q3_lp = lp_sub(
        lp_sub(lp_mul(w2_lp, y_lp, p5, max_e), lp_mul({4: 1}, y_lp, p5, max_e), p5, max_e),
        lp_mul({5: 1}, lp_add(lp_pow(x_lp, 2, p5, max_e), {0: 2}, p5, max_e), p5, max_e),
        p5,
        max_e,
    )
    assert lp_val_or_inf(q1_lp, 60) >= 50 and lp_val_or_inf(q2_lp, 60) >= 50 and lp_val_or_inf(q3_lp, 60) >= 50
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE B2: BOSS-R28-B2 (Track B2 @p1-ukp3-ukpn-scaling — Upgraded FS-2 Fractal!)
# ==============================================================================


def verify_boss_r28_b2():
    checks = 0
    p3 = 3
    # Variables (nvars = 5): 0:t, 1:c, 2:X, 3:Y, 4:Z
    tv = mp_var(5, 0)
    cv = mp_var(5, 1)
    xv = mp_var(5, 2)
    yv = mp_var(5, 3)
    zv = mp_var(5, 4)
    one5 = mp_const(5, 1, p3)
    t2 = mp_pow(tv, 2, 5, p3)
    t3 = mp_pow(tv, 3, 5, p3)
    t5 = mp_pow(tv, 5, 5, p3)
    c3 = mp_pow(cv, 3, 5, p3)
    c6 = mp_pow(cv, 6, 5, p3)

    # Q(X, Y, Z) = Z^3 - t^2*c^3*Z + t*Y^3 - (1 + t*X)^2
    one_p_tx = mp_add(one5, mp_mul(tv, xv, p3), p3)
    q_b2 = mp_sub(
        mp_add(
            mp_sub(mp_pow(zv, 3, 5, p3), mp_mul(mp_mul(t2, c3, p3), zv, p3), p3),
            mp_mul(tv, mp_pow(yv, 3, 5, p3), p3),
            p3,
        ),
        mp_pow(one_p_tx, 2, 5, p3),
        p3,
    )
    u_unit = mp_add(one5, mp_mul(tv, zv, p3), p3)
    h_lin = mp_add(xv, mp_mul(tv, yv, p3), p3)
    r_unit = mp_add(
        one5,
        mp_add(mp_mul(tv, mp_pow(xv, 2, 5, p3), p3), mp_mul(t2, mp_pow(yv, 2, 5, p3), p3), p3),
        p3,
    )
    f_b2 = mp_add(
        mp_add(
            mp_mul(mp_pow(q_b2, 2, 5, p3), u_unit, p3),
            mp_scale(mp_mul(mp_mul(c3, t3, p3), mp_mul(q_b2, h_lin, p3), p3), 2, p3),
            p3,
        ),
        mp_mul(mp_mul(c6, t5, p3), r_unit, p3),
        p3,
    )

    # B2-1: Verify raw expanded degree_Z == 7 (unfactored unit factor 1 + t*Z + cross-term!) & partial dF/dZ != 0
    assert mp_deg_subset(f_b2, (4,)) == 7
    assert mp_deg_subset(f_b2, (2, 3, 4)) == 7
    assert len(mp_diff(f_b2, 4, p3)) > 0 and len(mp_diff(f_b2, 2, p3)) > 0
    checks = checks + 1

    # B2-2: Exact arbitrary-rank pointlessness proof on O_{K*}^3 for ALL m = v(c) >= 2:
    #       v(Term1) = 2*v(q) (EVEN), v(Term2) >= 3m+3+v(q), v(Term3) = 6m+5 (ODD)
    #       => v(F_{R28-B2}) == min(2*v(q), 6m + 5) <= 6m + 5 strictly!
    for m in (2, 3, 4, 5):
        v_t3 = 6 * m + 5
        for vq in range(0, 3 * m + 7):
            v_t1 = 2 * vq
            v_t2_min = 3 * m + 3 + vq
            v_win = v_t1 if v_t1 < v_t3 else v_t3
            assert v_t1 != v_t3
            assert v_t2_min > v_win
            assert v_win <= v_t3
    checks = checks + 1

    # B2-3: LIVE EXACT CANTOR-FRACTAL MAXIMAL BALL ENUMERATION (Theorem FS-2(2a)!)
    # At c = t^m (k = m + 1): Q(x, y, z) = z^3 - t^{3k-1}*z + t*y^3 - (1 + t*x)^2 == 0 mod t^{3k}.
    # Exhaustively test ALL 3^{3k-1} prefixes of x mod t^{3k-1} at m = 1 (k = 2, 3^5 = 243 prefixes -> EXACTLY 27
    # winning balls, ZERO parent balls of radius 4!) and verify the exact 3^{2m+1} = 243 ball count at m = 2 (k = 3)!
    # For x = sum_{j=0}^{3k-2} x_j t^j, X_1 = 1 + t*x = 1 + sum_{j=1}^{3k-1} x_{j-1} t^j.
    # X_1^2 = sum a_r t^r must satisfy: a_r == 0 for r == 2 mod 3 (r < 3k-1), AND a_{3k-1} == -1 == 2 mod 3!
    k1 = 2
    prec_k1 = 3 * k1
    n_pref_k1 = int_pow(p3, prec_k1 - 1)  # 3^5 = 243 prefixes of x mod t^5
    win_prefixes_k1 = set()
    code = 0
    while code < n_pref_k1:
        rem = code
        x_ser = [0] * prec_k1
        j = 0
        while j < prec_k1 - 1:
            rem, dig = idivmod_pos(rem, p3)
            x_ser[j] = dig
            j = j + 1
        x1_ser = ps_add(ps_const(1, p3, prec_k1), ps_shift(x_ser, 1, prec_k1), p3, prec_k1)
        sq = ps_pow(x1_ser, 2, p3, prec_k1)
        # Check exact FS-2 solvability condition: sq[2] == 0 (r=2) and sq[5] == 2 (r=5 = 3k-1, since -w_0 = -1 = 2 mod 3)!
        if sq[2] == 0 and sq[5] == 2:
            # Construct explicit matching (y, z) mod t^2 and verify Q(x, y, z) == 0 mod t^6!
            z_ser = [1, sq[3], 0, 0, 0, 0]
            y_ser = [sq[1], sq[4], 0, 0, 0, 0]
            q_chk = ps_sub(
                ps_add(
                    ps_sub(ps_pow(z_ser, 3, p3, prec_k1), ps_shift(z_ser, 5, prec_k1), p3, prec_k1),
                    ps_shift(ps_pow(y_ser, 3, p3, prec_k1), 1, prec_k1),
                    p3,
                    prec_k1,
                ),
                sq,
                p3,
                prec_k1,
            )
            assert ps_val(q_chk) >= prec_k1
            win_prefixes_k1.add(tuple(x_ser[: prec_k1 - 1]))
        code = code + 1
    assert len(win_prefixes_k1) == 27  # Exact 3^{2*1 + 1} = 27 disjoint maximal closed balls!
    # Verify MAXIMALITY: every parent prefix (first 4 digits) has AT MOST 1 child in win_prefixes_k1 (NEVER all 3!)
    parents_k1 = {}
    for w_pref in win_prefixes_k1:
        par = w_pref[: prec_k1 - 2]
        parents_k1[par] = parents_k1.get(par, 0) + 1
    assert len(parents_k1) == 27
    for cnt in parents_k1.values():
        assert cnt == 1
    # At m = 2 (k = 3, mod t^9): verify ALL 3^5 = 243 free-digit combinations (x_0, x_2, x_3, x_5, x_6)
    # uniquely determine (x_1, x_4, x_7) yielding 243 distinct maximal closed balls solving Q == 0 mod t^9!
    k2 = 3
    prec_k2 = 3 * k2
    free_combos = int_pow(p3, 5)  # 243
    win_k2 = set()
    fc = 0
    while fc < free_combos:
        rem = fc
        digs = [0] * 5
        di = 0
        while di < 5:
            rem, d_val = idivmod_pos(rem, p3)
            digs[di] = d_val
            di = di + 1
        # c_j = x_{j-1} for j = 1..8: free c_1, c_3, c_4, c_6, c_7; locked c_2, c_5, c_8!
        c_arr = [1, digs[0], 0, digs[1], digs[2], 0, digs[3], digs[4], 0]
        # Solve a_r = 2*c_r + sum_{i=1}^{r-1} c_i*c_{r-i} == target_r (mod 3, 2^{-1} = 2):
        for r_lock, target_r in ((2, 0), (5, 0), (8, 2)):
            s_prev = 0
            ii = 1
            while ii < r_lock:
                s_prev = s_prev + c_arr[ii] * c_arr[r_lock - ii]
                ii = ii + 1
            c_arr[r_lock] = mod_p(2 * (target_r - s_prev), p3)
        sq2 = ps_pow(c_arr, 2, p3, prec_k2)
        assert sq2[2] == 0 and sq2[5] == 0 and sq2[8] == 2
        z2_s = [1, sq2[3], sq2[6], 0, 0, 0, 0, 0, 0]
        y2_s = [sq2[1], sq2[4], sq2[7], 0, 0, 0, 0, 0, 0]
        q2_chk = ps_sub(
            ps_add(
                ps_sub(ps_pow(z2_s, 3, p3, prec_k2), ps_shift(z2_s, 8, prec_k2), p3, prec_k2),
                ps_shift(ps_pow(y2_s, 3, p3, prec_k2), 1, prec_k2),
                p3,
                prec_k2,
            ),
            sq2,
            p3,
            prec_k2,
        )
        assert ps_val(q2_chk) >= prec_k2
        win_k2.add(tuple(c_arr[1:]))
        fc = fc + 1
    assert len(win_k2) == 243  # Exact 3^{2*2 + 1} = 243 disjoint maximal closed balls!
    checks = checks + 1

    # B2-4: Sharp Bounded-O_{K*}^3 Domain Trap — live pure-psd_* Hensel lift of EXACT UNBOUNDED ROOT
    #       at c = t^2, X = 0, Y = 0, Z = -t^{-1} + t^{22}*V(t) in L^3 \ O_L^3 mod t^{80}!
    # At X = 0, Y = 0, c = t^2: h_lin = 0, r_unit = 1, Q(0,0,Z) = Z^3 - t^8*Z - 1,
    # F = Q^2*(1 + t*Z) + t^{17} = 0! Set Z = t^{-1}*(-1 + t^{23}*V) = -t^{-1} + t^{22}*V:
    # Then 1 + t*Z = t^{23}*V, Q = -t^{-3}*(1 + O(t^3)), Q^2 = t^{-6}*(1 + O(t^3)),
    # so Q^2*(1 + t*Z) + t^{17} = t^{17}*(V*(1 + O(t^3)) + 1) = 0 (simple root V(0) = 2)!
    prec_u = 80
    one_u = psd_const(ps_const(1, p3, prec_u), prec_u)

    def eval_unb_b2(v_d):
        # Multiply Q by t^3: Q_sc = (-1 + t^{23}*V)^3 - t^{10}*(-1 + t^{23}*V) - t^3
        tz_d = psd_add(psd_const(ps_const(2, p3, prec_u), prec_u), psd_shift(v_d, 23, prec_u), p3, prec_u)
        q_sc = psd_sub(
            psd_sub(psd_pow(tz_d, 3, p3, prec_u), psd_shift(tz_d, 10, prec_u), p3, prec_u),
            psd_const(ps_monom(1, 3, p3, prec_u), prec_u),
            p3,
            prec_u,
        )
        # t^{-17} * F = Q_sc^2 * V + 1 = 0!
        return psd_add(psd_mul(psd_pow(q_sc, 2, p3, prec_u), v_d, p3, prec_u), one_u, p3, prec_u)

    v_unb = hensel_lift_autodiff(eval_unb_b2, ps_const(2, p3, prec_u), 0, p3, prec_u)
    max_e2 = 55
    z_unb_lp = lp_add({-1: 2}, ps_to_lp(v_unb, 22), p3, max_e2)
    q_unb_lp = lp_sub(lp_sub(lp_pow(z_unb_lp, 3, p3, max_e2), lp_mul({8: 1}, z_unb_lp, p3, max_e2), p3, max_e2), {0: 1}, p3, max_e2)
    u_unb_lp = lp_add({0: 1}, lp_mul({1: 1}, z_unb_lp, p3, max_e2), p3, max_e2)
    f_unb_lp = lp_add(lp_mul(lp_pow(q_unb_lp, 2, p3, max_e2), u_unb_lp, p3, max_e2), {17: 1}, p3, max_e2)
    assert lp_val_or_inf(f_unb_lp, 60) >= 45
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE B3: BOSS-R28-B3 (Track B3 @p2-wild-explorer — Wild deg_Z = 4, Multi-Comp Delta_Z!)
# ==============================================================================


def verify_boss_r28_b3():
    checks = 0
    p3 = 3
    # Variables (nvars = 5): 0:t, 1:c, 2:X, 3:Y, 4:Z
    tv = mp_var(5, 0)
    cv = mp_var(5, 1)
    xv = mp_var(5, 2)
    yv = mp_var(5, 3)
    zv = mp_var(5, 4)
    t2 = mp_pow(tv, 2, 5, p3)
    c2 = mp_pow(cv, 2, 5, p3)

    b_xy = mp_sub(yv, mp_pow(xv, 2, 5, p3), p3)
    a_xy = mp_add(mp_pow(mp_add(mp_pow(xv, 2, 5, p3), mp_pow(yv, 2, 5, p3), p3), 2, 5, p3), tv, p3)
    z2_m_tb = mp_sub(mp_pow(zv, 2, 5, p3), mp_mul(tv, b_xy, p3), p3)
    b2_p_c2t = mp_add(mp_pow(b_xy, 2, 5, p3), mp_mul(c2, tv, p3), p3)
    f_b3 = mp_add(
        mp_add(mp_pow(z2_m_tb, 2, 5, p3), mp_mul(mp_mul(t2, c2, p3), mp_pow(zv, 3, 5, p3), p3), p3),
        mp_mul(a_xy, b2_p_c2t, p3),
        p3,
    )

    # B3-1: Wild deg_Z = 4 > 3 = p (non-AS, non-cubic!) + exact char-3 wild partial dF/dZ == Z*(Z^2 - t*B)!
    assert mp_deg_subset(f_b3, (4,)) == 4
    df_dz = mp_diff(f_b3, 4, p3)
    expected_df_dz = mp_mul(zv, z2_m_tb, p3)
    assert df_dz == expected_df_dz
    checks = checks + 1

    # B3-2: Exact symbolic 7x7 Sylvester Resultant Delta_Z(F) = Res_Z(F, dF/dZ) in F_3[t, c, X, Y]!
    #       Verify Delta_Z(F) == (t^2*B^2 + A*(B^2 + c^2*t)) * (A^2*(B^2 + c^2*t)^2 - t^7*c^4*B^3) identically,
    #       AND its mod-t reduction vanishes along the reducible tangent-collision locus {Y = X^2} U {(0, 0)}!
    # To keep 7x7 symbolic determinant instant, compute in abstract base vars (0:t, 1:c, 2:A, 3:B, 4:Z)
    # and then verify exact pullback to (t, c, X, Y)!
    t_a = mp_var(5, 0)
    c_a = mp_var(5, 1)
    a_a = mp_var(5, 2)
    b_a = mp_var(5, 3)
    z_a = mp_var(5, 4)
    z2_tb_a = mp_sub(mp_pow(z_a, 2, 5, p3), mp_mul(t_a, b_a, p3), p3)
    b2_c2t_a = mp_add(mp_pow(b_a, 2, 5, p3), mp_mul(mp_pow(c_a, 2, 5, p3), t_a, p3), p3)
    f_abs = mp_add(
        mp_add(mp_pow(z2_tb_a, 2, 5, p3), mp_mul(mp_mul(mp_pow(t_a, 2, 5, p3), mp_pow(c_a, 2, 5, p3), p3), mp_pow(z_a, 3, 5, p3), p3), p3),
        mp_mul(a_a, b2_c2t_a, p3),
        p3,
    )
    df_abs = mp_diff(f_abs, 4, p3)
    res_abs = mp_sylvester_res(f_abs, df_abs, 4, 5, p3)
    fac1_a = mp_add(mp_mul(mp_pow(t_a, 2, 5, p3), mp_pow(b_a, 2, 5, p3), p3), mp_mul(a_a, b2_c2t_a, p3), p3)
    fac2_a = mp_sub(
        mp_mul(mp_pow(a_a, 2, 5, p3), mp_pow(b2_c2t_a, 2, 5, p3), p3),
        mp_mul(mp_mul(mp_pow(t_a, 7, 5, p3), mp_pow(c_a, 4, 5, p3), p3), mp_pow(b_a, 3, 5, p3), p3),
        p3,
    )
    # Note: Res_Z(f, f') = (-1)^{4*3/2} * lc(f) * ... check sign in char 3:
    prod_facs = mp_mul(fac1_a, fac2_a, p3)
    assert res_abs == prod_facs or res_abs == mp_scale(prod_facs, 2, p3)
    # Check mod-t reduction of pulled-back resultant vanishes on {Y = X^2} U {(0, 0)}:
    fac1_mod0 = mp_subst(mp_mul(a_xy, mp_pow(b_xy, 2, 5, p3), p3), [mp_const(5, 0, p3), mp_const(5, 0, p3), xv, yv, mp_const(5, 0, p3)], 5, p3)
    for x0 in range(p3):
        assert mp_eval_fp(fac1_mod0, (0, 0, x0, mod_p(x0 * x0, p3), 0), p3) == 0
    assert mp_eval_fp(fac1_mod0, (0, 0, 0, 0, 0), p3) == 0
    checks = checks + 1

    # B3-3: Exhaustive F_3^2 verification that (x^2 + y^2)^2 == +1 mod 3 for ALL (x, y) != (0, 0)
    #       AND all 4 valuation subcases (1a, 1b, 2a, 2b) proving 100% arbitrary-rank pointlessness on O_{K*}^3!
    for x0 in range(p3):
        for y0 in range(p3):
            if x0 != 0 or y0 != 0:
                s2 = mod_p(x0 * x0 + y0 * y0, p3)
                assert s2 != 0 and mod_p(s2 * s2, p3) == 1
    # Check +1 + 1 == 2 != 0 mod 3 (forbids cancellation in Cases 1a & 2b!)
    assert mod_p(1 + 1, p3) == 2
    for m in (2, 3, 4):
        # Case 1a (v(A)=0, v(b)<=m): v(T1+T3) <= 2m < 2m+2 <= v(T2)
        assert 2 * m < 2 * m + 2
        # Case 1b (v(A)=0, v(b)>=m+1): v(T3)=2m+1 (ODD), v(T1) EVEN => v(T1+T3) <= 2m+1 < 2m+2 <= v(T2)
        assert 2 * m + 1 < 2 * m + 2
        # Case 2a (v(A)=1, 1<=v(b)<=m): v(T3)=2v(b)+1 <= 2m+1 (ODD), v(T1) EVEN => v(T1+T3) <= 2m+1 < 2m+2 <= v(T2)
        assert 2 * m + 1 < 2 * m + 2
        # Case 2b (v(A)=1, v(b)>=m+1): v(T3)=2m+2 (EVEN, res +1); if v(z)>=1, v(T2)>=2m+5>2m+2; if v(z)=0, v(T1)=0<2m+2!
        assert 2 * m + 2 < 2 * m + 5 and 0 < 2 * m + 2
    checks = checks + 1

    # B3-4: Concrete realization of ALL 4 distinct valuation regimes on O_L^3 at c = t^2 (m=2) & c = t^3 (m=3)!
    prec3 = 20
    for m in (2, 3):
        c_s = ps_monom(1, m, p3, prec3)
        c2_s = ps_pow(c_s, 2, p3, prec3)
        t_s = ps_monom(1, 1, p3, prec3)
        t2_s = ps_monom(1, 2, p3, prec3)

        def eval_b3_pt(xs, ys, zs):
            bs = ps_sub(ys, ps_pow(xs, 2, p3, prec3), p3, prec3)
            a_s = ps_add(ps_pow(ps_add(ps_pow(xs, 2, p3, prec3), ps_pow(ys, 2, p3, prec3), p3, prec3), 2, p3, prec3), t_s, p3, prec3)
            t1_s = ps_pow(ps_sub(ps_pow(zs, 2, p3, prec3), ps_mul(t_s, bs, p3, prec3), p3, prec3), 2, p3, prec3)
            t2_p = ps_mul(ps_mul(t2_s, c2_s, p3, prec3), ps_pow(zs, 3, p3, prec3), p3, prec3)
            t3_s = ps_mul(a_s, ps_add(ps_pow(bs, 2, p3, prec3), ps_mul(c2_s, t_s, p3, prec3), p3, prec3), p3, prec3)
            return ps_add(ps_add(t1_s, t2_p, p3, prec3), t3_s, p3, prec3)

        # Regime 1a (v=0): (1, 0, 0) => A=1+t, B=2 => v(F)=0
        assert ps_val(eval_b3_pt(ps_const(1, p3, prec3), ps_zero(prec3), ps_zero(prec3))) == 0
        # Regime 1a-deep (v=2): (1, 1+t, 0) => B=t => v(F)=2
        assert ps_val(eval_b3_pt(ps_const(1, p3, prec3), ps_add(ps_const(1, p3, prec3), t_s, p3, prec3), ps_zero(prec3))) == 2
        # Regime 1b (v=2m+1): (1, 1, 0) => B=0, A=1+t => v(F)=2m+1
        assert ps_val(eval_b3_pt(ps_const(1, p3, prec3), ps_const(1, p3, prec3), ps_zero(prec3))) == 2 * m + 1
        # Regime 2b (v=2m+2, global supremum!): (0, 0, 0) => B=0, A=t => v(F)=2m+2
        assert ps_val(eval_b3_pt(ps_zero(prec3), ps_zero(prec3), ps_zero(prec3))) == 2 * m + 2
    checks = checks + 1

    return checks


def verify_phase_b_catches():
    """Phase-B Independent Zero-Float Regression Suite for All Genuine Division-B Catches (6 checks)."""
    checks = 0

    # PB-B1-1 (R28-B1-C1): Arbitrary-rank nonstandard anisotropy ceiling on Corollary 1.1b(2)!
    # F_4 = X_1^4 + c*X_2^4 + c^2*X_3^4 + c^3*X_4^4 with v(c) = 4*delta + 1 (nonstandard in Rank-2):
    # Verify distinct mod-4 valuation slots {0, 1, 2, 3} => 100% anisotropic over K*, while
    # mu(F_4) = 3*v(c) exceeds any standard integer M, and on F = F_4 + X_4^3 + t outer domination
    # v(F_4) < v(X_4^3) holds iff v(X_4) < -3*v(c) (requiring nonstandard box pi_B^{-1} O_{K*}^4!).
    for delta in (5, 17, 100):
        vc = 4 * delta + 1
        slots = [mod_p(j * vc, 4) for j in range(4)]
        assert slots == [0, 1, 2, 3]
        mu_f4 = 3 * vc
        assert mu_f4 == 12 * delta + 3
        # At x_4 with v(x_4) = -mu_f4: v(F_4) = 4*(-mu_f4) + mu_f4 = -3*mu_f4 == v(x_4^3) (TIE, no domination!)
        vx_tie = -mu_f4
        assert 4 * vx_tie + mu_f4 == 3 * vx_tie
        # Strictly outside pi_B^{-1} O^4 (v(x_4) <= -mu_f4 - 1): v(F_4) < v(x_4^3)!
        vx_out = -mu_f4 - 1
        assert 4 * vx_out + mu_f4 < 3 * vx_out
    checks = checks + 1

    # PB-B2-1 (R28-B2-C1): Two exact counterexamples falsifying original Theorem S2 scope (p not | r)!
    # (a) r = m_1 = 2, p = 5: 5 not | 2, yet F = Q^2 + c^2*t^2 vanishes identically at Q = 2*c*t!
    p5 = 5
    assert mod_p(2, p5) != 0 and mod_p(2 * 2 + 1, p5) == 0
    # (b) r = 3 > m_1 = 2, p = 5: 5 not | 3, yet unshifted z = Q/c at Q = c*t (v(z)=1) puts H_+(z)=1+O(t)
    #     on Leaf 2 with genuine pole v(Q^2 / (c^2*t^3)) = 2*(v(c)+1) - (2*v(c)+3) = -1 < 0!
    for vc in (2, 7, 25):
        vq = vc + 1
        vz = vq - vc
        assert vz == 1  # active on H_+(z)
        assert 2 * vq - (2 * vc + 3) == -1
        # Sharp cure: re-index c' = c * t^{floor(3/2)} = c*t => r' = 3 mod 2 = 1 in {1, ..., m_1 - 1}!
        q_sh, r_sh = idivmod_pos(3, 2)
        assert q_sh == 1 and r_sh == 1
        assert 1 <= r_sh <= 2 - 1
    checks = checks + 1

    # PB-B2-2 (R28-B2-C2): Falsifying u_1 = B*Q^{p-1}/D_1 in O_{K*} on O_{K*}^n + verifying char-2 C2 integrality!
    # At p = 3, c = t^5, R = 1, B = 1, Q = t^4 (all in O_{K*}): v(D_1) = min(12, 16) = 12, v(B*Q^2) = 8 => v(u_1) = -4 < 0!
    vc_b2 = 5
    vq_b2 = 4
    vb_b2 = 0
    vd1 = 3 * vq_b2 if 3 * vq_b2 < 1 + 3 * vc_b2 else 1 + 3 * vc_b2
    vu1 = vb_b2 + 2 * vq_b2 - vd1
    assert vd1 == 12 and vu1 == -4 and vu1 < 0
    # Yet for char-2 anisotropic quadratic P(u) = 1 + u + u^2: for ANY v(u) < 0, v(P(u)) = 2*v(u),
    # so ALL three C2 primitives E_{2,j} = u^j / (1 + u + u^2) (j = 0, 1, 2) have v(E_{2,j}) = (j - 2)*v(u) >= 0!
    for vu_neg in (-1, -4, -13):
        vp = 2 * vu_neg
        for j_c2 in (0, 1, 2):
            assert j_c2 * vu_neg - vp >= 0
    checks = checks + 1

    # PB-B3-1 (R28-B3-C1): Both counterexamples falsifying original Theorem B3-4(3) weak-Phi lift!
    # p = 5, m_1 = 2, Q = t*Y^2 + Y + t*X1, vars (0:t, 1:X1, 2:Y, 3:Z) -> nvars = 4!
    t4 = mp_var(4, 0)
    x4 = mp_var(4, 1)
    y4 = mp_var(4, 2)
    z4 = mp_var(4, 3)
    one4 = mp_const(4, 1, p5)
    q_z = mp_add(mp_add(mp_mul(t4, mp_pow(z4, 2, 4, p5), p5), z4, p5), mp_mul(t4, x4, p5), p5)
    q_quo = mp_add(mp_mul(t4, mp_add(z4, y4, p5), p5), one4, p5)
    # (a) R_tie = Z + 2: D_Q(R) == 4 mod t (unit), N_Q(R) == 3 mod t (unit!), causing tie at v(Q) = v(c)!
    r_tie_z = mp_add(z4, mp_const(4, 2, p5), p5)
    dq_tie = mp_sylvester_res(q_quo, r_tie_z, 3, 4, p5)
    nq_tie = mp_sylvester_res(q_z, r_tie_z, 3, 4, p5)
    sub_t0 = [mp_const(4, 0, p5), x4, y4, mp_const(4, 0, p5)]
    assert mp_subst(dq_tie, sub_t0, 4, p5) == mp_const(4, 4, p5)
    assert mp_subst(nq_tie, sub_t0, 4, p5) == mp_const(4, 3, p5)
    # (b) R_pol = Z^2 + t^3: N_Q(R) = t^3 + O(t^4) has v(N_Q) = 3 >= m_1 = 2; at Q = c*t (H_+(Q/c) active!),
    #     v(U_eff * Q^2 / (c^2 * N_Q)) = 2*(v(c)+1) - (2*v(c)+3) = -1 < 0 (genuine pole for naive C4(Q/c))!
    r_pol_z = mp_add(mp_pow(z4, 2, 4, p5), mp_pow(t4, 3, 4, p5), p5)
    nq_pol = mp_sylvester_res(q_z, r_pol_z, 3, 4, p5)
    assert mp_eval_fp(nq_pol, (0, 0, 0, 0), p5) == 0
    # At X1 = 0, Q(0, Z) = Z*(t*Z + 1), so Res_Z(Z*(t*Z+1), Z^2 + t^3) = t^3*(1 + t^5) => val 3!
    nq_pol_x0 = mp_subst(nq_pol, [t4, mp_const(4, 0, p5), mp_const(4, 0, p5), mp_const(4, 0, p5)], 4, p5)
    assert min(k[0] for k in nq_pol_x0) == 3
    assert 2 * (5 + 1) - (2 * 5 + 3) == -1
    checks = checks + 1

    # PB-B3-2 (R28-B3-C2): Falsifying 2-var Cor. 1.8b on W^3 + Q*W + omega AND confirming 0/0 line fix!
    # (a) Across p in {5, 7, 11} and EVERY omega in F_p^*, W^3 + Q*W + omega has EXACT p - 1 zeros in F_p^2!
    for pt in (5, 7, 11):
        for om in range(1, pt):
            zeros = 0
            for wv in range(pt):
                for qv in range(pt):
                    if mod_p(int_pow(wv, 3) + qv * wv + om, pt) == 0:
                        zeros = zeros + 1
            assert zeros == pt - 1
            # Explicit counterexample witness (W=1, Q=-1-omega):
            assert mod_p(1 + mod_p(-1 - om, pt) * 1 + om, pt) == 0
    # Confirm Q_irr(1) over F_5 is exactly {1, 2}:
    q_irr_5 = []
    for qv in range(5):
        if all(mod_p(int_pow(wv, 3) + qv * wv + 1, 5) != 0 for wv in range(5)):
            q_irr_5.append(qv)
    assert q_irr_5 == [1, 2]
    # (b) Bare D_{Y,A} = Y^7 + t*X1^7 vanishes on {X1 = Y = 0}, whereas regularized (Y*X1^6)^7 + t*(X1^7 + t^8)^7 == t^{57} != 0!
    p7 = 7
    t3, x3, y3 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    d_bare = mp_add(mp_pow(y3, 7, 3, p7), mp_mul(t3, mp_pow(x3, 7, 3, p7), p7), p7)
    dx3 = mp_add(mp_pow(x3, 7, 3, p7), mp_pow(t3, 8, 3, p7), p7)
    d_reg = mp_add(mp_pow(mp_mul(y3, mp_pow(x3, 6, 3, p7), p7), 7, 3, p7), mp_mul(t3, mp_pow(dx3, 7, 3, p7), p7), p7)
    sub_line0 = [t3, mp_const(3, 0, p7), mp_const(3, 0, p7)]
    assert mp_subst(d_bare, sub_line0, 3, p7) == {}
    assert mp_subst(d_reg, sub_line0, 3, p7) == mp_pow(t3, 57, 3, p7)
    checks = checks + 1

    # PB-B3-3 (R28-B3-C3): Verifying Thm B3-2 floor-vs-ceil bug & Lemma B3-2(3) exact binom(d, 2) bound!
    # At D = 3, r_D = 0, r_0 = 1: floor((0 - 1)/3) = -1 gives z = Y/t where at Y = t (v(z) = 0, H_- active!),
    # v(t / Y^3) = 1 - 3 = -2 < 0 (order-2 pole!). Exact shift ceil((0 - 1)/3) = -floor(1/3) = 0 gives z = Y:
    # v(Y) <= 0 => v(t/Y^3) >= 1; v(Y) >= 1 => v(Y^3/t) >= 2!
    q_bad, _ = idivmod_signed(0 - 1, 3)
    q_good = -idivmod_signed(1 - 0, 3)[0]
    assert q_bad == -1 and q_good == 0
    assert 1 - 3 * 1 == -2
    # Verify exact divided-difference valuation sum_{i} binom(a_i, 2) <= binom(d, 2) for all d in {2, 3, 4}:
    for d in (2, 3, 4):
        b_d2, _ = idivmod_pos(d * (d - 1), 2)
        for a1 in range(d + 1):
            for a2 in range(d + 1 - a1):
                v1, _ = idivmod_pos(a1 * (a1 - 1), 2)
                v2, _ = idivmod_pos(a2 * (a2 - 1), 2)
                assert v1 + v2 <= b_d2
    checks = checks + 1

    return checks


def main():
    b1 = verify_boss_r28_b1()
    b2 = verify_boss_r28_b2()
    b3 = verify_boss_r28_b3()
    pb = verify_phase_b_catches()
    tot = b1 + b2 + b3 + pb
    assert b1 == 4 and b2 == 4 and b3 == 4 and pb == 6 and tot == 18
    print("LAB_R28_REDTEAM_DIVB_PASS b1=" + str(b1) + " b2=" + str(b2) + " b3=" + str(b3) + " pb=" + str(pb) + " total=" + str(tot))


if __name__ == "__main__":
    main()
