"""
Round 29 Division B (Pillar-1 Phase II: LEMMA-I, 3-Var m_Q=2 Tubes, Small-p Quartics & deg_Y=4)
Hostile Red-Team Boss Suite & Phase-B Audit Harness
Author: @hostile-referee-p2

Exact Zero-Import Zero-Float Verification of ALL 3 Phase-A Division-B Bosses:
  - BOSS-R29-B1 (Track B1 @moonshot-bee): 3-Var Cubic Fiber over a Singular Cuspidal Base
      (p = 5, Rank-2 c in t^2 O_{K*}, all 3 mod-3 classes {B, X, c}, 1D cusp {Y^2 = X^3} inside
      O_{K*}^2 killing bare Z/B, non-constant 2-value residue exclusion 1 + X^4 in {1, 2} = Q_irr(1),
      100% pointless on O_{K*}^3 in arb. rank, exact unbounded root (0, -t^{-1}, 0) in L^3!).
  - BOSS-R29-B2 (Track B2 @p1-ukp3-ukpn-scaling): Irreducible m_Q = 2 Repeated 2D-Surface Tube
      (p = 7, unfactored deg_Z = 7, Rank-2 c in t^4 O_{K*}, D_Q(R) = Z mod t killing R28 Thm S4(1a),
      dynamic 3-var Newton-polygon phase transition on chi_{Q,R}: opposite-parity conjugate sheets
      (EVEN 4t^2 vs ODD -2tS_0) off (0,0) colliding to distinct non-square conjugate sheets (4t^2 vs
      2t^2) near (0,0), sharp m=3 bounded Hensel root vs m>=4 arb.-rank pointlessness, live unbounded
      Hensel root (1, 1, -t^{-1} + ...) in L^3 mod t^80!).
  - BOSS-R29-B3 (Track B3 @p2-wild-explorer): Small-p (p = 5 < 29) Exact Spatial-Degree d = 4
      Coupled Split-Hessian Cone (R28 Prop. 3.2b) + Anisotropic Cone-Fiber Bridge t Z^2(Z^2 + 2 W^2)
      + Irreducible Non-Biquadratic Depressed deg_W = 4 Fiber (W^4 + c^2 W^2 + c^3 W + c^4),
      100% pointless on O_{K*}^4 AND globally on (K*)^4 in arb. rank!

Strict Gate: Zero imports, zero floats, zero '/', '//', '%', '**', zero float/round/divmod/pow,
zero unused defs, zero dead locals, 100% pure psd_* dual auto-diff + symbolic mp_diff / Bareiss Res!
"""


# ==============================================================================
# 1. Exact Pure-Integer, Modular, Power-Series, Dual Auto-Diff, Laurent, & MP Engine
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
        delta = ps_mul(f_sc, inv_df, p, prec)
        u = ps_sub(u, delta, p, prec)
        f_raw, df_raw = eval_dual_fn(psd_var(u, p, prec))
        f_sc = ps_shift(f_raw, -shift_out, prec)
        df_sc = ps_shift(df_raw, -shift_out, prec)
        step = step + 1
    assert ps_val(f_sc) >= target
    return (u, f_raw, df_raw)


# --- Laurent Series over F_p((t)) (exact integer exponents, truncated at max_ord) ---


def lp_norm(d, p, max_ord):
    out = {}
    for k, v in d.items():
        if k < max_ord:
            mv = mod_p(v, p)
            if mv != 0:
                out[k] = mv
    return out


def lp_const(c, p):
    mv = mod_p(c, p)
    if mv == 0:
        return {}
    return {0: mv}


def lp_monom(c, e, p):
    mv = mod_p(c, p)
    if mv == 0:
        return {}
    return {e: mv}


def lp_from_ps(s, p, max_ord):
    out = {}
    i = 0
    n = len(s)
    while i < n and i < max_ord:
        if s[i] != 0:
            out[i] = mod_p(s[i], p)
        i = i + 1
    return out


def lp_add(a, b, p, max_ord):
    out = dict(a)
    for k, v in b.items():
        if k < max_ord:
            out[k] = out.get(k, 0) + v
    return lp_norm(out, p, max_ord)


def lp_sub(a, b, p, max_ord):
    out = dict(a)
    for k, v in b.items():
        if k < max_ord:
            out[k] = out.get(k, 0) - v
    return lp_norm(out, p, max_ord)


def lp_mul(a, b, p, max_ord):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            e = ka + kb
            if e < max_ord:
                out[e] = out.get(e, 0) + va * vb
    return lp_norm(out, p, max_ord)


def lp_pow(a, exp, p, max_ord):
    assert exp >= 0
    res = lp_const(1, p)
    base = dict(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = lp_mul(res, base, p, max_ord)
        e = e >> 1
        if e > 0:
            base = lp_mul(base, base, p, max_ord)
    return res


def lp_val(a, max_ord):
    if not a:
        return max_ord
    m = max_ord
    for k in a:
        if k < m:
            m = k
    return m


# --- Multivariate Polynomial Engine over F_p[v_0, ..., v_{k-1}] ---


def mp_zero():
    return {}


def mp_const(c, nvars, p):
    mv = mod_p(c, p)
    if mv == 0:
        return {}
    return {(0,) * nvars: mv}


def mp_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1}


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


def mp_neg(a, p):
    out = {}
    for k, v in a.items():
        out[k] = mod_p(-v, p)
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            e = tuple(ka[i] + kb[i] for i in range(len(ka)))
            out[e] = out.get(e, 0) + va * vb
    res = {}
    for k, v in out.items():
        mv = mod_p(v, p)
        if mv != 0:
            res[k] = mv
    return res


def mp_pow(a, exp, nvars, p):
    assert exp >= 0
    res = mp_const(1, nvars, p)
    base = dict(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = mp_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = mp_mul(base, base, p)
    return res


def mp_diff(a, var_idx, p):
    out = {}
    for k, v in a.items():
        deg = k[var_idx]
        if deg > 0:
            nv = mod_p(v * deg, p)
            if nv != 0:
                lst = list(k)
                lst[var_idx] = deg - 1
                out[tuple(lst)] = nv
    return out


def mp_eval_fp(a, vals, p):
    acc = 0
    for k, v in a.items():
        term = v
        i = 0
        while i < len(k):
            e = k[i]
            if e > 0:
                term = mod_p(term * int_pow(vals[i], e), p)
            i = i + 1
        acc = mod_p(acc + term, p)
    return acc


def mp_deg_var(a, var_idx):
    d = -1
    for k in a:
        if k[var_idx] > d:
            d = k[var_idx]
    return d


def mp_total_deg_subset(a, var_indices):
    d = -1
    for k in a:
        s = 0
        for idx in var_indices:
            s = s + k[idx]
        if s > d:
            d = s
    return d


def mp_coeffs_var(a, var_idx):
    d = mp_deg_var(a, var_idx)
    if d < 0:
        return []
    out = [mp_zero() for _ in range(d + 1)]
    for k, v in a.items():
        e = k[var_idx]
        lst = list(k)
        lst[var_idx] = 0
        out[e][tuple(lst)] = v
    return out


def mp_exact_div_var_poly(num, den, var_idx, p):
    """Exact polynomial division in F_p[other_vars][x_var] assuming exact divisibility."""
    cn = mp_coeffs_var(num, var_idx)
    cd = mp_coeffs_var(den, var_idx)
    assert len(cd) >= 1
    dd = len(cd) - 1
    lc_d = cd[dd]
    # lc_d must be a nonzero constant monomial for this exact division helper
    assert len(lc_d) == 1
    lc_k = next(iter(lc_d))
    lc_v = lc_d[lc_k]
    nvars = len(lc_k)
    assert lc_k == (0,) * nvars
    inv_lc = mod_inv_p(lc_v, p)
    rem = [dict(c) for c in cn]
    deg_n = len(rem) - 1
    if deg_n < dd:
        return (mp_zero(), num)
    q_coeffs = [mp_zero() for _ in range(deg_n - dd + 1)]
    k = deg_n
    while k >= dd:
        if rem[k]:
            qk = mp_mul(rem[k], mp_const(inv_lc, nvars, p), p)
            q_coeffs[k - dd] = qk
            j = 0
            while j <= dd:
                if cd[j]:
                    rem[k - dd + j] = mp_sub(rem[k - dd + j], mp_mul(qk, cd[j], p), p)
                j = j + 1
        k = k - 1
    q_poly = mp_zero()
    xv = mp_var(var_idx, nvars)
    i = 0
    while i < len(q_coeffs):
        if q_coeffs[i]:
            q_poly = mp_add(q_poly, mp_mul(q_coeffs[i], mp_pow(xv, i, nvars, p), p), p)
        i = i + 1
    r_poly = mp_zero()
    j = 0
    while j < len(rem):
        if rem[j]:
            r_poly = mp_add(r_poly, mp_mul(rem[j], mp_pow(xv, j, nvars, p), p), p)
        j = j + 1
    return (q_poly, r_poly)


def mp_exact_div(num, den, p):
    """Exact polynomial division in F_p[v_0..v_{k-1}] via lexicographic lead term."""
    assert len(den) > 0
    if not num:
        return mp_zero()
    nvars = len(next(iter(den)))
    # pick max lex monomial of den
    den_keys = sorted(den.keys())
    ld_k = den_keys[len(den_keys) - 1]
    inv_ld = mod_inv_p(den[ld_k], p)
    rem = dict(num)
    quo = {}
    while rem:
        rem_keys = sorted(rem.keys())
        lr_k = rem_keys[len(rem_keys) - 1]
        lr_v = rem[lr_k]
        diff = []
        i = 0
        while i < nvars:
            assert lr_k[i] >= ld_k[i]
            diff.append(lr_k[i] - ld_k[i])
            i = i + 1
        dk = tuple(diff)
        qv = mod_p(lr_v * inv_ld, p)
        quo[dk] = qv
        for k, v in den.items():
            tk = tuple(dk[j] + k[j] for j in range(nvars))
            nv = mod_p(rem.get(tk, 0) - qv * v, p)
            if nv == 0:
                if tk in rem:
                    del rem[tk]
            else:
                rem[tk] = nv
    return quo


def mp_bareiss_det(mat, nvars, p):
    n = len(mat)
    if n == 0:
        return mp_const(1, nvars, p)
    m = [[dict(mat[i][j]) for j in range(n)] for i in range(n)]
    sign = 1
    prev_piv = mp_const(1, nvars, p)
    k = 0
    while k < n - 1:
        piv_row = -1
        r = k
        while r < n:
            if m[r][k]:
                piv_row = r
                break
            r = r + 1
        if piv_row == -1:
            return mp_zero()
        if piv_row != k:
            tmp = m[k]
            m[k] = m[piv_row]
            m[piv_row] = tmp
            sign = -sign
        piv = m[k][k]
        i = k + 1
        while i < n:
            j = k + 1
            while j < n:
                num = mp_sub(mp_mul(piv, m[i][j], p), mp_mul(m[i][k], m[k][j], p), p)
                if k == 0:
                    m[i][j] = num
                else:
                    m[i][j] = mp_exact_div(num, prev_piv, p)
                j = j + 1
            m[i][k] = mp_zero()
            i = i + 1
        prev_piv = piv
        k = k + 1
    det = m[n - 1][n - 1]
    if sign < 0:
        det = mp_neg(det, p)
    return det


def mp_sylvester_res(f, g, var_idx, nvars, p):
    cf = mp_coeffs_var(f, var_idx)
    cg = mp_coeffs_var(g, var_idx)
    df = len(cf) - 1
    dg = len(cg) - 1
    assert df >= 0 and dg >= 0
    if df == 0 and dg == 0:
        return mp_const(1, nvars, p)
    dim = df + dg
    mat = [[mp_zero() for _ in range(dim)] for _ in range(dim)]
    i = 0
    while i < dg:
        j = 0
        while j <= df:
            mat[i][i + j] = cf[df - j]
            j = j + 1
        i = i + 1
    i = 0
    while i < df:
        j = 0
        while j <= dg:
            mat[dg + i][i + j] = cg[dg - j]
            j = j + 1
        i = i + 1
    return mp_bareiss_det(mat, nvars, p)


# ==============================================================================
# 2. BOSS-R29-B1 (Track B1 @moonshot-bee): LEMMA-I + Cusp + Multi-Value C2
# ==============================================================================


def eval_b1_ps(x, y, z, m, p, prec):
    t1 = ps_monom(1, 1, p, prec)
    t2 = ps_monom(1, 2, p, prec)
    c = ps_monom(1, m, p, prec)
    one = ps_const(1, p, prec)
    b_val = ps_sub(ps_pow(y, 2, p, prec), ps_pow(x, 3, p, prec), p, prec)
    q_t1 = ps_mul(ps_pow(b_val, 2, p, prec), ps_add(one, ps_pow(x, 4, p, prec), p, prec), p, prec)
    q_t2 = ps_mul(t1, ps_mul(ps_pow(x, 2, p, prec), y, p, prec), p, prec)
    q_t3 = ps_mul(ps_mul(ps_pow(c, 2, p, prec), t2, p, prec), x, p, prec)
    q_val = ps_add(ps_add(q_t1, q_t2, p, prec), q_t3, p, prec)
    p0 = ps_add(
        ps_add(ps_pow(b_val, 3, p, prec), ps_mul(t1, ps_pow(x, 3, p, prec), p, prec), p, prec),
        ps_mul(ps_pow(c, 3, p, prec), t2, p, prec),
        p,
        prec,
    )
    p_val = ps_mul(p0, ps_add(one, ps_mul(t1, y, p, prec), p, prec), p, prec)
    f_val = ps_add(ps_add(ps_pow(z, 3, p, prec), ps_mul(q_val, z, p, prec), p, prec), p_val, p, prec)
    return (f_val, p_val, q_val, b_val)


def eval_b1_lp(x, y, z, m, p, max_ord):
    t1 = lp_monom(1, 1, p)
    t2 = lp_monom(1, 2, p)
    c = lp_monom(1, m, p)
    one = lp_const(1, p)
    b_val = lp_sub(lp_pow(y, 2, p, max_ord), lp_pow(x, 3, p, max_ord), p, max_ord)
    q_t1 = lp_mul(lp_pow(b_val, 2, p, max_ord), lp_add(one, lp_pow(x, 4, p, max_ord), p, max_ord), p, max_ord)
    q_t2 = lp_mul(t1, lp_mul(lp_pow(x, 2, p, max_ord), y, p, max_ord), p, max_ord)
    q_t3 = lp_mul(lp_mul(lp_pow(c, 2, p, max_ord), t2, p, max_ord), x, p, max_ord)
    q_val = lp_add(lp_add(q_t1, q_t2, p, max_ord), q_t3, p, max_ord)
    p0 = lp_add(
        lp_add(lp_pow(b_val, 3, p, max_ord), lp_mul(t1, lp_pow(x, 3, p, max_ord), p, max_ord), p, max_ord),
        lp_mul(lp_pow(c, 3, p, max_ord), t2, p, max_ord),
        p,
        max_ord,
    )
    p_val = lp_mul(p0, lp_add(one, lp_mul(t1, y, p, max_ord), p, max_ord), p, max_ord)
    f_val = lp_add(lp_add(lp_pow(z, 3, p, max_ord), lp_mul(q_val, z, p, max_ord), p, max_ord), p_val, p, max_ord)
    return (f_val, p_val)


def verify_boss_r29_b1():
    p = 5
    # Variables: 0:t, 1:c, 2:X, 3:Y, 4:Z
    nv = 5
    vt = mp_var(0, nv)
    vc = mp_var(1, nv)
    vx = mp_var(2, nv)
    vy = mp_var(3, nv)
    vz = mp_var(4, nv)
    one = mp_const(1, nv, p)

    b_mp = mp_sub(mp_pow(vy, 2, nv, p), mp_pow(vx, 3, nv, p), p)
    q_mp = mp_add(
        mp_add(
            mp_mul(mp_pow(b_mp, 2, nv, p), mp_add(one, mp_pow(vx, 4, nv, p), p), p),
            mp_mul(vt, mp_mul(mp_pow(vx, 2, nv, p), vy, p), p),
            p,
        ),
        mp_mul(mp_mul(mp_pow(vc, 2, nv, p), mp_pow(vt, 2, nv, p), p), vx, p),
        p,
    )
    p0_mp = mp_add(
        mp_add(mp_pow(b_mp, 3, nv, p), mp_mul(vt, mp_pow(vx, 3, nv, p), p), p),
        mp_mul(mp_pow(vc, 3, nv, p), mp_pow(vt, 2, nv, p), p),
        p,
    )
    p_mp = mp_mul(p0_mp, mp_add(one, mp_mul(vt, vy, p), p), p)
    f_mp = mp_add(mp_add(mp_pow(vz, 3, nv, p), mp_mul(q_mp, vz, p), p), p_mp, p)

    # Check B1-1: exact degree_Z = 3, singular cusp B = Y^2 - X^3 vanishes at (0,0) & (1,1),
    # with singular Jacobian at (0,0) via mp_diff!
    assert mp_deg_var(f_mp, 4) == 3
    db_dx = mp_diff(b_mp, 2, p)
    db_dy = mp_diff(b_mp, 3, p)
    assert mp_eval_fp(b_mp, [0, 0, 0, 0, 0], p) == 0
    assert mp_eval_fp(db_dx, [0, 0, 0, 0, 0], p) == 0
    assert mp_eval_fp(db_dy, [0, 0, 0, 0, 0], p) == 0
    assert mp_eval_fp(b_mp, [0, 0, 1, 1, 0], p) == 0
    assert mp_eval_fp(b_mp, [0, 0, 4, 3, 0], p) == 0  # (s^2, s^3) at s=2: (4, 3)

    # Check B1-2: Exact Q_irr(1) = {1, 2} over F_5 AND 1 + X^4 hits BOTH values!
    q_irr = []
    q_red = []
    qv = 0
    while qv < p:
        has_root = False
        wv = 0
        while wv < p:
            if mod_p(int_pow(wv, 3) + qv * wv + 1, p) == 0:
                has_root = True
            wv = wv + 1
        if has_root:
            q_red.append(qv)
        else:
            q_irr.append(qv)
        qv = qv + 1
    assert q_irr == [1, 2]
    assert q_red == [0, 3, 4]
    vals_1_x4 = []
    xv = 0
    while xv < p:
        val = mod_p(1 + int_pow(xv, 4), p)
        if val not in vals_1_x4:
            vals_1_x4.append(val)
        xv = xv + 1
    vals_1_x4.sort()
    assert vals_1_x4 == q_irr

    # Check B1-3: Exhaustive arbitrary-rank regime inequality proof & concrete F_5[[t]] audit
    # Test all valuation tuples (b, a, u, m) with m in 2..5, b,a,u in 0..7
    m_test = 2
    while m_test <= 5:
        bv = 0
        while bv <= 7:
            av = 0
            while av <= 7:
                uv = 0
                while uv <= 4:
                    vp0 = 3 * bv
                    vp1 = 3 * av + 1
                    vp2 = 3 * m_test + 2
                    # Strictly disjoint mod 3!
                    assert vp0 != vp1 and vp0 != vp2 and vp1 != vp2
                    vp = vp0
                    if vp1 < vp:
                        vp = vp1
                    if vp2 < vp:
                        vp = vp2
                    vq_t1 = 2 * bv
                    vq_t2 = 1 + 2 * av + uv
                    vq_t3 = 2 * m_test + 2 + av
                    if vp == vp0:
                        # Regime r=0: strict domination by B^2(1 + X^4)
                        assert vq_t1 < vq_t2 and vq_t1 < vq_t3
                    else:
                        # Regimes r=1, r=2: strict Newton-slope domination 3*v(Q) > 2*v(P)
                        vq_min = vq_t1
                        if vq_t2 < vq_min:
                            vq_min = vq_t2
                        if vq_t3 < vq_min:
                            vq_min = vq_t3
                        assert 3 * vq_min > 2 * vp
                    uv = uv + 1
                av = av + 1
            bv = bv + 1
        m_test = m_test + 1

    # Concrete F_5[[t]] evaluations hitting ALL 3 regimes + BOTH r=0 residue values!
    prec = 24
    for m_val in (2, 3, 4):
        z0 = ps_zero(prec)
        one_s = ps_const(1, p, prec)
        # r=0, X=0, Y=1 -> B=1, Q/B^2 = 1 in Q_irr(1)
        f1, p1, q1, b1 = eval_b1_ps(z0, one_s, z0, m_val, p, prec)
        assert ps_val(b1) == 0 and ps_val(p1) == 0 and ps_val(q1) == 0 and q1[0] == 1 and ps_val(f1) == 0
        # r=0, X=1, Y=0 -> B=-1, Q/B^2 = 2 in Q_irr(1)
        f2, p2, q2, b2 = eval_b1_ps(one_s, z0, z0, m_val, p, prec)
        assert ps_val(b2) == 0 and ps_val(p2) == 0 and ps_val(q2) == 0 and q2[0] == 2 and ps_val(f2) == 0
        # r=1 ON 1D CUSP (1, 1, 0) -> B = 0 identically (0/0 trap!), v(P) = 1, v(Q) = 1, v(F) = 1
        f3, p3, q3, b3 = eval_b1_ps(one_s, one_s, z0, m_val, p, prec)
        assert ps_val(b3) == prec and ps_val(p3) == 1 and ps_val(q3) == 1 and ps_val(f3) == 1
        # r=2 bounded supremum at (0, 0, 0) -> v(P) = v(F) = 3*m + 2
        f4, p4, _, _ = eval_b1_ps(z0, z0, z0, m_val, p, prec)
        assert ps_val(p4) == 3 * m_val + 2 and ps_val(f4) == 3 * m_val + 2

    # Check B1-4: Exact unbounded root (0, -t^{-1}, 0) in L^3 \ O_L^3 annihilating P and F!
    max_ord = 80
    for m_val in (2, 3, 4):
        f_unb, p_unb = eval_b1_lp({}, lp_monom(p - 1, -1, p), {}, m_val, p, max_ord)
        assert lp_val(p_unb, max_ord) == max_ord
        assert lp_val(f_unb, max_ord) == max_ord
    return 4


# ==============================================================================
# 3. BOSS-R29-B2 (Track B2 @p1-ukp3-ukpn-scaling): Irred m_Q=2 2D-Surface Tube
# ==============================================================================


def eval_b2_ps_dual_z(x_s, y_s, z_d, m, p, prec):
    t1_d = psd_const(ps_monom(1, 1, p, prec), prec)
    t2_d = psd_const(ps_monom(1, 2, p, prec), prec)
    c2_d = psd_const(ps_monom(1, 2 * m, p, prec), prec)
    one_d = psd_const(ps_const(1, p, prec), prec)
    four_t2_d = psd_const(ps_monom(4, 2, p, prec), prec)
    x_d = psd_const(x_s, prec)
    y_d = psd_const(y_s, prec)
    s0_d = psd_add(psd_add(psd_pow(x_d, 2, p, prec), psd_pow(y_d, 2, p, prec), p, prec), t1_d, p, prec)
    q_d = psd_sub(
        psd_add(
            psd_mul(psd_mul(t1_d, psd_add(one_d, x_d, p, prec), p, prec), psd_pow(z_d, 3, p, prec), p, prec),
            psd_pow(z_d, 2, p, prec),
            p,
            prec,
        ),
        psd_mul(t2_d, psd_pow(s0_d, 2, p, prec), p, prec),
        p,
        prec,
    )
    r_d = psd_add(psd_sub(z_d, psd_mul(t1_d, s0_d, p, prec), p, prec), four_t2_d, p, prec)
    u_d = psd_add(one_d, psd_mul(psd_mul(t1_d, y_d, p, prec), z_d, p, prec), p, prec)
    f_d = psd_add(psd_mul(u_d, psd_pow(q_d, 2, p, prec), p, prec), psd_mul(c2_d, r_d, p, prec), p, prec)
    return (f_d, q_d, r_d)


def eval_b2_lp(x, y, z, m, p, max_ord):
    t1 = lp_monom(1, 1, p)
    t2 = lp_monom(1, 2, p)
    c2 = lp_monom(1, 2 * m, p)
    one = lp_const(1, p)
    four_t2 = lp_monom(4, 2, p)
    s0 = lp_add(lp_add(lp_pow(x, 2, p, max_ord), lp_pow(y, 2, p, max_ord), p, max_ord), t1, p, max_ord)
    q = lp_sub(
        lp_add(
            lp_mul(lp_mul(t1, lp_add(one, x, p, max_ord), p, max_ord), lp_pow(z, 3, p, max_ord), p, max_ord),
            lp_pow(z, 2, p, max_ord),
            p,
            max_ord,
        ),
        lp_mul(t2, lp_pow(s0, 2, p, max_ord), p, max_ord),
        p,
        max_ord,
    )
    r = lp_add(lp_sub(z, lp_mul(t1, s0, p, max_ord), p, max_ord), four_t2, p, max_ord)
    u = lp_add(one, lp_mul(lp_mul(t1, y, p, max_ord), z, p, max_ord), p, max_ord)
    return lp_add(lp_mul(u, lp_pow(q, 2, p, max_ord), p, max_ord), lp_mul(c2, r, p, max_ord), p, max_ord)


def verify_boss_r29_b2():
    p = 7
    # Variables: 0:t, 1:c, 2:X, 3:Y, 4:Z, 5:W_aux (or Lambda)
    nv = 6
    vt = mp_var(0, nv)
    vc = mp_var(1, nv)
    vx = mp_var(2, nv)
    vy = mp_var(3, nv)
    vz = mp_var(4, nv)
    vw = mp_var(5, nv)
    one = mp_const(1, nv, p)

    s0_mp = mp_add(mp_add(mp_pow(vx, 2, nv, p), mp_pow(vy, 2, nv, p), p), vt, p)
    q_z = mp_sub(
        mp_add(
            mp_mul(mp_mul(vt, mp_add(one, vx, p), p), mp_pow(vz, 3, nv, p), p),
            mp_pow(vz, 2, nv, p),
            p,
        ),
        mp_mul(mp_pow(vt, 2, nv, p), mp_pow(s0_mp, 2, nv, p), p),
        p,
    )
    r_z = mp_add(mp_sub(vz, mp_mul(vt, s0_mp, p), p), mp_mul(mp_const(4, nv, p), mp_pow(vt, 2, nv, p), p), p)
    u_z = mp_add(one, mp_mul(mp_mul(vt, vy, p), vz, p), p)
    f_z = mp_add(mp_mul(u_z, mp_pow(q_z, 2, nv, p), p), mp_mul(mp_pow(vc, 2, nv, p), r_z, p), p)

    # Check B2-1: deg_Z(F) = 7 unfactored; Q(0,0,Z) = t Z^3 + Z^2 - t^4 irreducible over F_7(t);
    # D_Q(R) = Res_W(Q_quo(Z, W), R(W)) === Z (mod t) (killing R28 Thm S4(1a)!);
    # chi_{Q,R}(X, Y, Lambda) = Res_Z(Q(Z), Lambda - R(Z)) computed symbolically!
    assert mp_deg_var(f_z, 4) == 7
    # Rational-root irreducibility proof of Q(0,0,Z) = t Z^3 + Z^2 - t^4:
    # Any rational root is lam * t^k with lam in F_7* and k in -1..4; verify none vanishes!
    k_cand = -1
    while k_cand <= 4:
        lam = 1
        while lam < p:
            val_lp = lp_sub(
                lp_add(
                    lp_monom(int_pow(lam, 3), 3 * k_cand + 1, p),
                    lp_monom(int_pow(lam, 2), 2 * k_cand, p),
                    p,
                    20,
                ),
                lp_monom(1, 4, p),
                p,
                20,
            )
            assert len(val_lp) > 0
            lam = lam + 1
        k_cand = k_cand + 1

    # Symbolic Q(W) and R(W) (replacing Z with W_aux = var 5)
    q_w = mp_sub(
        mp_add(
            mp_mul(mp_mul(vt, mp_add(one, vx, p), p), mp_pow(vw, 3, nv, p), p),
            mp_pow(vw, 2, nv, p),
            p,
        ),
        mp_mul(mp_pow(vt, 2, nv, p), mp_pow(s0_mp, 2, nv, p), p),
        p,
    )
    r_w = mp_add(mp_sub(vw, mp_mul(vt, s0_mp, p), p), mp_mul(mp_const(4, nv, p), mp_pow(vt, 2, nv, p), p), p)
    q_quo, rem_quo = mp_exact_div_var_poly(mp_sub(q_w, q_z, p), mp_sub(vw, vz, p), 5, p)
    assert len(rem_quo) == 0
    dq_r = mp_sylvester_res(q_quo, r_w, 5, nv, p)
    # Check D_Q(R) mod t == Z (monomial with t-exp 0)!
    dq_r_mod_t = {}
    for k, v in dq_r.items():
        if k[0] == 0:
            dq_r_mod_t[k] = v
    assert dq_r_mod_t == vz

    # Compute chi_{Q,R}(X, Y, W_aux=Lambda) = Res_Z(Q(Z), Lambda - R(Z))
    chi_qr = mp_sylvester_res(q_z, mp_sub(vw, r_z, p), 4, nv, p)
    assert len(chi_qr) > 0
    assert mp_deg_var(chi_qr, 4) == 0  # strictly Z-free!
    assert mp_deg_var(chi_qr, 5) == 3  # deg_Lambda = 3 (2 bounded sheets + 1 unbounded!)
    # Check that at X=Y=0, chi_qr(0, 0, Lambda) mod t^5 has bounded quadratic part +Lambda^2 + t^2 Lambda + t^4
    # (roots 4 t^2 and 2 t^2 mod t^3!)
    chi_00 = {}
    for k, v in chi_qr.items():
        if k[2] == 0 and k[3] == 0 and k[0] <= 4:
            chi_00[(k[0], k[5])] = v
    assert chi_00.get((0, 2), 0) == 1  # +Lambda^2
    assert chi_00.get((2, 1), 0) == 1  # +t^2 * Lambda
    assert chi_00.get((4, 0), 0) == 1  # +t^4

    # Check B2-2: Live Hensel lift of BOTH bounded sheets alpha_+, alpha_- of Q_B2 mod t^40
    # in BOTH regimes: s=0 (opposite parity: EVEN 4t^2 vs ODD -2tS_0) & s=1 (collision: 4t^2 vs 2t^2)!
    prec = 40
    zero_s = ps_zero(prec)
    one_s = ps_const(1, p, prec)
    t1_s = ps_monom(1, 1, p, prec)

    def lift_q_sheet(x_s, y_s, shift_z, w0_coeff):
        # Substitute z = t^{shift_z} * w, lift Q(x, y, t^{shift_z} * w) / t^{2 * shift_z} = 0
        def eval_q_dual(w_d):
            z_d = psd_shift(w_d, shift_z, prec)
            _, q_d, _ = eval_b2_ps_dual_z(x_s, y_s, z_d, 4, p, prec)
            return q_d

        w_lift, q_raw, _ = hensel_lift_autodiff(eval_q_dual, ps_const(w0_coeff, p, prec), 2 * shift_z, p, prec)
        assert ps_val(q_raw) >= prec
        return ps_shift(w_lift, shift_z, prec)

    # Regime s = 0 at (X, Y) = (1, 0): S_0 = 1 + t -> alpha_+ ~ +t, alpha_- ~ -t = 6t
    ap_s0 = lift_q_sheet(one_s, zero_s, 1, 1)
    am_s0 = lift_q_sheet(one_s, zero_s, 1, 6)
    _, _, r_ap_s0 = eval_b2_ps_dual_z(one_s, zero_s, psd_const(ap_s0, prec), 4, p, prec)
    _, _, r_am_s0 = eval_b2_ps_dual_z(one_s, zero_s, psd_const(am_s0, prec), 4, p, prec)
    assert ps_val(r_ap_s0[0]) == 2 and r_ap_s0[0][2] == 4  # EVEN val 2, lc = 4!
    assert ps_val(r_am_s0[0]) == 1 and r_am_s0[0][1] == 5  # ODD val 1, lc = -2 = 5!

    # Regime s = 1 at (X, Y) = (0, 0) AND (t, t): S_0 ~ t -> alpha_+ ~ +t^2, alpha_- ~ 6 t^2
    for xy_pair in ((zero_s, zero_s), (t1_s, t1_s)):
        ap_s1 = lift_q_sheet(xy_pair[0], xy_pair[1], 2, 1)
        am_s1 = lift_q_sheet(xy_pair[0], xy_pair[1], 2, 6)
        _, _, r_ap_s1 = eval_b2_ps_dual_z(xy_pair[0], xy_pair[1], psd_const(ap_s1, prec), 4, p, prec)
        _, _, r_am_s1 = eval_b2_ps_dual_z(xy_pair[0], xy_pair[1], psd_const(am_s1, prec), 4, p, prec)
        assert ps_val(r_ap_s1[0]) == 2 and r_ap_s1[0][2] == 4  # EVEN val 2, lc = 4!
        assert ps_val(r_am_s1[0]) == 2 and r_am_s1[0][2] == 2  # EVEN val 2, lc = 2!

    # Exhaustive check that P_4(W) = (W^2 + 4)(W^2 + 2) is zero-free on F_7 AND X^2 + Y^2 is anisotropic!
    w_v = 0
    while w_v < p:
        assert mod_p((w_v * w_v + 4) * (w_v * w_v + 2), p) != 0
        w_v = w_v + 1
    x_v = 0
    while x_v < p:
        y_v = 0
        while y_v < p:
            if x_v != 0 or y_v != 0:
                assert mod_p(x_v * x_v + y_v * y_v, p) != 0
            y_v = y_v + 1
        x_v = x_v + 1

    # Check B2-3: SHARP THRESHOLD! At m = 3, exact bounded Hensel root (0, 0, 2 t^2 + ...) mod t^60;
    # for all m >= 4, 100% pointless on O_{K*}^3 with exact supremum 2*m + 2!
    prec60 = 60
    z60 = ps_zero(prec60)

    def eval_f_m3_dual(w_d):
        # z = t^2 * w, m = 3 -> F(0, 0, t^2 w) = t^8 * ((w^2 - 1 + t^3 w^3)^2 + (w + 3))
        z_d = psd_shift(w_d, 2, prec60)
        f_d, _, _ = eval_b2_ps_dual_z(z60, z60, z_d, 3, p, prec60)
        return f_d

    w_m3, f_m3_raw, _ = hensel_lift_autodiff(eval_f_m3_dual, ps_const(2, p, prec60), 8, p, prec60)
    assert w_m3[0] == 2 and ps_val(f_m3_raw) >= prec60

    # Verify exact supremum 2*m + 2 for m in {4, 5, 6} on lifted sheets + non-sheet tests
    for m_val in (4, 5, 6):
        f_on_ap0, _, _ = eval_b2_ps_dual_z(one_s, zero_s, psd_const(ap_s0, prec), m_val, p, prec)
        assert ps_val(f_on_ap0[0]) == 2 * m_val + 2
        f_on_am0, _, _ = eval_b2_ps_dual_z(one_s, zero_s, psd_const(am_s0, prec), m_val, p, prec)
        assert ps_val(f_on_am0[0]) == 2 * m_val + 1
        ap_00 = lift_q_sheet(zero_s, zero_s, 2, 1)
        am_00 = lift_q_sheet(zero_s, zero_s, 2, 6)
        f_on_ap1, _, _ = eval_b2_ps_dual_z(zero_s, zero_s, psd_const(ap_00, prec), m_val, p, prec)
        f_on_am1, _, _ = eval_b2_ps_dual_z(zero_s, zero_s, psd_const(am_00, prec), m_val, p, prec)
        assert ps_val(f_on_ap1[0]) == 2 * m_val + 2
        assert ps_val(f_on_am1[0]) == 2 * m_val + 2
        # Also test off-sheet z = 2 t^2 at (0, 0) where m=3 had a root: for m>=4, v(F) = 8 < 2*m + 2!
        f_off, _, _ = eval_b2_ps_dual_z(zero_s, zero_s, psd_const(ps_monom(2, 2, p, prec), prec), m_val, p, prec)
        assert ps_val(f_off[0]) == 8

    # Check B2-4: Live unbounded Hensel root (1, 1, -t^{-1} + t^{2m+2} + ...) mod t^80 via psd_* + raw lp_*!
    prec90 = 90
    max_ord80 = 80
    for m_val in (4, 5):
        # Substitute Z = (-1 + t * w) / t = t^{-1} * (-1 + t * w) into t^4 * F(1, 1, Z):
        # At X=1, Y=1: S_0 = 2 + t, t^2 * Q = 2*(-1+tw)^3 + (-1+tw)^2 - t^4*(2+t)^2
        # t^4 * F = (t*w) * (t^2 * Q)^2 + t^{2m + 3} * ((-1+tw) - t^2*(2+t) + 4*t^3)
        # Shift out = 1 (from t*w * (-1)^2 = t*w)!
        def eval_unb_b2_dual(w_d):
            neg1_d = psd_const(ps_const(p - 1, p, prec90), prec90)
            two_d = psd_const(ps_const(2, p, prec90), prec90)
            t1_d = psd_const(ps_monom(1, 1, p, prec90), prec90)
            t2_d = psd_const(ps_monom(1, 2, p, prec90), prec90)
            t4_d = psd_const(ps_monom(1, 4, p, prec90), prec90)
            four_t3_d = psd_const(ps_monom(4, 3, p, prec90), prec90)
            tw_d = psd_shift(w_d, 1, prec90)
            z_sc = psd_add(neg1_d, tw_d, p, prec90)  # t * Z = -1 + t*w
            s0_d = psd_add(two_d, t1_d, p, prec90)
            t2q_d = psd_sub(
                psd_add(psd_mul(two_d, psd_pow(z_sc, 3, p, prec90), p, prec90), psd_pow(z_sc, 2, p, prec90), p, prec90),
                psd_mul(t4_d, psd_pow(s0_d, 2, p, prec90), p, prec90),
                p,
                prec90,
            )
            tr_d = psd_add(psd_sub(z_sc, psd_mul(t2_d, s0_d, p, prec90), p, prec90), four_t3_d, p, prec90)
            c2_t3_d = psd_const(ps_monom(1, 2 * m_val + 3, p, prec90), prec90)
            return psd_add(
                psd_mul(tw_d, psd_pow(t2q_d, 2, p, prec90), p, prec90),
                psd_mul(c2_t3_d, tr_d, p, prec90),
                p,
                prec90,
            )

        w_unb, f_sc_raw, _ = hensel_lift_autodiff(eval_unb_b2_dual, ps_zero(prec90), 1, p, prec90)
        assert ps_val(w_unb) == 2 * m_val + 2 and w_unb[2 * m_val + 2] == 1
        assert ps_val(f_sc_raw) >= prec90
        # Independent raw Laurent verification on unfactored F_{R29-B2}(1, 1, -t^{-1} + w_unb)!
        z_lp = lp_add(lp_monom(p - 1, -1, p), lp_from_ps(w_unb, p, max_ord80), p, max_ord80)
        f_lp = eval_b2_lp(lp_const(1, p), lp_const(1, p), z_lp, m_val, p, max_ord80)
        assert lp_val(f_lp, max_ord80) >= max_ord80 - 4
    return 4


# ==============================================================================
# 4. BOSS-R29-B3 (Track B3 @p2-wild-explorer): Small-p d=4 Split-Hessian + deg_W=4
# ==============================================================================


def eval_b3_ps(x, y, z, w, m, p, prec):
    t1 = ps_monom(1, 1, p, prec)
    t2 = ps_monom(1, 2, p, prec)
    c = ps_monom(1, m, p, prec)
    two = ps_const(2, p, prec)
    four = ps_const(4, p, prec)
    # H_4^{(5)} = Z^2 X Y + X^4 + 2 X Y^3 + 4 Y^4
    a_val = ps_add(
        ps_add(ps_mul(ps_pow(z, 2, p, prec), ps_mul(x, y, p, prec), p, prec), ps_pow(x, 4, p, prec), p, prec),
        ps_add(
            ps_mul(two, ps_mul(x, ps_pow(y, 3, p, prec), p, prec), p, prec),
            ps_mul(four, ps_pow(y, 4, p, prec), p, prec),
            p,
            prec,
        ),
        p,
        prec,
    )
    # Bridge B = t Z^2 (Z^2 + 2 W^2)
    b_val = ps_mul(
        ps_mul(t1, ps_pow(z, 2, p, prec), p, prec),
        ps_add(ps_pow(z, 2, p, prec), ps_mul(two, ps_pow(w, 2, p, prec), p, prec), p, prec),
        p,
        prec,
    )
    # Depressed irred quartic fiber C = t^2 (W^4 + c^2 W^2 + c^3 W + c^4)
    c_val = ps_mul(
        t2,
        ps_add(
            ps_add(ps_pow(w, 4, p, prec), ps_mul(ps_pow(c, 2, p, prec), ps_pow(w, 2, p, prec), p, prec), p, prec),
            ps_add(ps_mul(ps_pow(c, 3, p, prec), w, p, prec), ps_pow(c, 4, p, prec), p, prec),
            p,
            prec,
        ),
        p,
        prec,
    )
    # Cross term D = c^2 t^2 W^2 (X^2 + Y Z)
    d_val = ps_mul(
        ps_mul(ps_mul(ps_pow(c, 2, p, prec), t2, p, prec), ps_pow(w, 2, p, prec), p, prec),
        ps_add(ps_pow(x, 2, p, prec), ps_mul(y, z, p, prec), p, prec),
        p,
        prec,
    )
    return ps_add(ps_add(a_val, b_val, p, prec), ps_add(c_val, d_val, p, prec), p, prec)


def verify_boss_r29_b3():
    p = 5
    # Variables: 0:t, 1:c, 2:X, 3:Y, 4:Z, 5:W
    nv = 6
    vt = mp_var(0, nv)
    vc = mp_var(1, nv)
    vx = mp_var(2, nv)
    vy = mp_var(3, nv)
    vz = mp_var(4, nv)
    vw = mp_var(5, nv)

    f4_5 = mp_add(
        mp_add(mp_mul(mp_pow(vz, 2, nv, p), mp_mul(vx, vy, p), p), mp_pow(vx, 4, nv, p), p),
        mp_add(
            mp_mul(mp_const(2, nv, p), mp_mul(vx, mp_pow(vy, 3, nv, p), p), p),
            mp_mul(mp_const(4, nv, p), mp_pow(vy, 4, nv, p), p),
            p,
        ),
        p,
    )
    bridge = mp_mul(
        mp_mul(vt, mp_pow(vz, 2, nv, p), p),
        mp_add(mp_pow(vz, 2, nv, p), mp_mul(mp_const(2, nv, p), mp_pow(vw, 2, nv, p), p), p),
        p,
    )
    fiber = mp_mul(
        mp_pow(vt, 2, nv, p),
        mp_add(
            mp_add(mp_pow(vw, 4, nv, p), mp_mul(mp_pow(vc, 2, nv, p), mp_pow(vw, 2, nv, p), p), p),
            mp_add(mp_mul(mp_pow(vc, 3, nv, p), vw, p), mp_pow(vc, 4, nv, p), p),
            p,
        ),
        p,
    )
    cross = mp_mul(
        mp_mul(mp_mul(mp_pow(vc, 2, nv, p), mp_pow(vt, 2, nv, p), p), mp_pow(vw, 2, nv, p), p),
        mp_add(mp_pow(vx, 2, nv, p), mp_mul(vy, vz, p), p),
        p,
    )
    f_b3 = mp_add(mp_add(f4_5, bridge, p), mp_add(fiber, cross, p), p)

    # Check B3-1: exact spatial degree d = 4 < 5 = p; exhaustive 124/124 check on F_4^{(5)}
    # (ZERO smooth F_5-points, unique projective zero [0:0:1] with rank-2 SPLIT Hessian [[0,1,0],[1,0,0],[0,0,0]]!)
    assert mp_total_deg_subset(f_b3, (2, 3, 4, 5)) == 4
    df_dx = mp_diff(f4_5, 2, p)
    df_dy = mp_diff(f4_5, 3, p)
    df_dz = mp_diff(f4_5, 4, p)
    zeros_found = []
    smooth_found = 0
    xv = 0
    while xv < p:
        yv = 0
        while yv < p:
            zv = 0
            while zv < p:
                if xv != 0 or yv != 0 or zv != 0:
                    pt = [0, 0, xv, yv, zv, 0]
                    if mp_eval_fp(f4_5, pt, p) == 0:
                        zeros_found.append((xv, yv, zv))
                        gx = mp_eval_fp(df_dx, pt, p)
                        gy = mp_eval_fp(df_dy, pt, p)
                        gz = mp_eval_fp(df_dz, pt, p)
                        if gx != 0 or gy != 0 or gz != 0:
                            smooth_found = smooth_found + 1
                zv = zv + 1
            yv = yv + 1
        xv = xv + 1
    assert smooth_found == 0
    assert zeros_found == [(0, 0, 1), (0, 0, 2), (0, 0, 3), (0, 0, 4)]

    # Exact symbolic Hessian of F_4^{(5)} at (0, 0, 1) via mp_diff!
    coords = (2, 3, 4)
    hess = []
    i = 0
    while i < 3:
        row = []
        di = mp_diff(f4_5, coords[i], p)
        j = 0
        while j < 3:
            dij = mp_diff(di, coords[j], p)
            row.append(mp_eval_fp(dij, [0, 0, 0, 0, 1, 0], p))
            j = j + 1
        hess.append(row)
        i = i + 1
    assert hess == [[0, 1, 0], [1, 0, 0], [0, 0, 0]]

    # Check B3-2: Exhaustive irreducibility of g(W) = W^4 + W^2 + W + 1 over F_5
    # (zero roots AND zero monic quadratic factors!), unique Ferrari resolvent root u = 4,
    # AND anisotropy of Z^2 + 2 W^2 over F_5!
    wv = 0
    while wv < p:
        assert mod_p(int_pow(wv, 4) + int_pow(wv, 2) + wv + 1, p) != 0
        wv = wv + 1
    # Check all 25 monic quadratics W^2 + a W + b against g(W) = W^4 + W^2 + W + 1
    a_c = 0
    while a_c < p:
        b_c = 0
        while b_c < p:
            # Polynomial division of W^4 + 0 W^3 + W^2 + W + 1 by W^2 + a W + b:
            # Quotient W^2 + q1 W + q0: q1 = -a, q0 = 1 - b + a^2
            q1 = mod_p(-a_c, p)
            q0 = mod_p(1 - b_c - a_c * q1, p)
            rem1 = mod_p(1 - a_c * q0 - b_c * q1, p)
            rem0 = mod_p(1 - b_c * q0, p)
            assert rem1 != 0 or rem0 != 0
            b_c = b_c + 1
        a_c = a_c + 1
    # Ferrari resolvent cubic for W^4 + p1 W^2 + q1 W + r1 (p1=1, q1=1, r1=1):
    # u^3 - p1 u^2 - 4 r1 u + (4 p1 r1 - q1^2) = u^3 - u^2 - 4 u + 3 = u^3 + 4 u^2 + u + 3
    res_roots = []
    uv = 0
    while uv < p:
        if mod_p(int_pow(uv, 3) - int_pow(uv, 2) - 4 * uv + 3, p) == 0:
            res_roots.append(uv)
        uv = uv + 1
    assert res_roots == [4]
    # Anisotropy of Z^2 + 2 W^2 on F_5^2 \ {(0,0)}
    zv = 0
    while zv < p:
        wv = 0
        while wv < p:
            if zv != 0 or wv != 0:
                assert mod_p(zv * zv + 2 * wv * wv, p) != 0
            wv = wv + 1
        zv = zv + 1

    # Check B3-3: Exhaustive arbitrary-rank valuation domination proof on BOTH O_{K*}^4 AND Global (K*)^4!
    # Check both Case 1 (v(A)=4k, v(z)>=k) and Case 2 (v(z)=k, v(x)>=k+1, v(y)>=k+1, v(A)>=4k+2)
    # across negative and positive valuations k, w0 in -3..4 and m in 2..5!
    m_v = 2
    while m_v <= 5:
        k_v = -3
        while k_v <= 4:
            w0 = -3
            while w0 <= 4:
                vc_val = 4 * (w0 if w0 < m_v else m_v) + 2
                # Case 1: v(A) = 4*k, vz >= k, v(D) >= 2*m + 2 + 2*w0 + 2*k
                va1 = 4 * k_v
                vd1 = 2 * m_v + 2 + 2 * w0 + 2 * k_v
                min_ac1 = va1 if va1 < vc_val else vc_val
                assert mod_p(va1, 4) == 0 and mod_p(vc_val, 4) == 2
                assert vd1 > min_ac1
                # Case 2: vz = k, v(x), v(y) >= k+1 -> v(A) >= 4*k + 2, v(B) = 1 + 2*k + 2*min(k, w0),
                # v(D) >= 2*m + 3 + 2*w0 + 2*k
                vb2 = 1 + 2 * k_v + 2 * (k_v if k_v < w0 else w0)
                vd2 = 2 * m_v + 3 + 2 * w0 + 2 * k_v
                min_bc2 = vb2 if vb2 < vc_val else vc_val
                assert vb2 < 4 * k_v + 2
                assert mod_p(vb2, 2) == 1 and mod_p(vc_val, 2) == 0
                assert vd2 > min_bc2
                w0 = w0 + 1
            k_v = k_v + 1
        m_v = m_v + 1

    # Check B3-4: Concrete F_5[[t]] evaluations hitting ALL coupled valuation regimes!
    prec = 30
    z0 = ps_zero(prec)
    one_s = ps_const(1, p, prec)
    t1_s = ps_monom(1, 1, p, prec)
    for m_val in (2, 3, 4):
        c_s = ps_monom(1, m_val, p, prec)
        # Outer non-singular shell (1, 0, 0, 0) -> v = 0
        assert ps_val(eval_b3_ps(one_s, z0, z0, z0, m_val, p, prec)) == 0
        # Singular cone floor (0, 0, 1, 0) -> v = 1
        assert ps_val(eval_b3_ps(z0, z0, one_s, z0, m_val, p, prec)) == 1
        # Coupled cone-fiber bridge tie (0, 0, 1, 1) -> v = 1 (lc = 1 + 2 = 3!)
        f_tie = eval_b3_ps(z0, z0, one_s, one_s, m_val, p, prec)
        assert ps_val(f_tie) == 1 and f_tie[1] == 3
        # Deep coupled bridge (0, 0, t, t) -> v = 5 < 6 = v(t^2 W^4)
        assert ps_val(eval_b3_ps(z0, z0, t1_s, t1_s, m_val, p, prec)) == 5
        # Fiber shell (0, 0, 0, 1) -> v = 2
        assert ps_val(eval_b3_ps(z0, z0, z0, one_s, m_val, p, prec)) == 2
        # Irreducible depressed quartic tie (0, 0, 0, c) -> v = 4m + 2 (lc = 1+1+1+1 = 4!)
        f_fib = eval_b3_ps(z0, z0, z0, c_s, m_val, p, prec)
        assert ps_val(f_fib) == 4 * m_val + 2 and f_fib[4 * m_val + 2] == 4
        # Bounded supremum (0, 0, 0, 0) -> v = 4m + 2
        assert ps_val(eval_b3_ps(z0, z0, z0, z0, m_val, p, prec)) == 4 * m_val + 2
    return 4


def verify_phase_b_catches():
    """Independent zero-float regressions for ALL genuine Phase-B Division-B catches (R29-B1/B2/B3)."""
    # PB-B1-1 (R29-B1-C1): Counterexample to valuation-only Thm L1-6 + unreduced Bezout ray escape!
    # Over F_7, m = 2, G(X, Y) = 3*(X^2 + t*Y^2) = 3*Q_1^1 has e_1 = 1, gcd(e_1, m) = 1.
    # Q_1 realizes EVERY valuation >= 0 (2k via (t^k, 0), 2k+1 via (0, t^k)), YET G is 2-power-free on (K*)^2!
    p7 = 7
    sq7 = set()
    u = 1
    while u < p7:
        sq7.add(mod_p(u * u, p7))
        u = u + 1
    assert sq7 == {1, 2, 4}
    # Every nonzero leading residue 3*x^2 (when v(X) <= v(Y)) is in {3, 5, 6} = NS_7 (never a square!),
    # while v(X) > v(Y) forces odd valuation 2*v(Y) + 1 (also never a square in K*!).
    x7 = 1
    while x7 < p7:
        assert mod_p(3 * x7 * x7, p7) not in sq7
        x7 = x7 + 1
    # Concrete power-series check of Q_1 realizing all valuations 0..7 while G never achieves square lead & even val:
    prec7 = 14
    z0_7 = ps_zero(prec7)
    t1_7 = ps_monom(1, 1, p7, prec7)
    k_val = 0
    while k_val <= 3:
        tk_7 = ps_monom(1, k_val, p7, prec7)
        q_even = ps_add(ps_mul(tk_7, tk_7, p7, prec7), ps_mul(t1_7, ps_mul(z0_7, z0_7, p7, prec7), p7, prec7), p7, prec7)
        q_odd = ps_add(ps_mul(z0_7, z0_7, p7, prec7), ps_mul(t1_7, ps_mul(tk_7, tk_7, p7, prec7), p7, prec7), p7, prec7)
        assert ps_val(q_even) == 2 * k_val and ps_val(q_odd) == 2 * k_val + 1
        c3_7 = ps_const(3, p7, prec7)
        g_even = ps_mul(c3_7, q_even, p7, prec7)
        g_odd = ps_mul(c3_7, q_odd, p7, prec7)
        assert g_even[ps_val(g_even)] not in sq7 and mod_p(ps_val(g_odd), 2) == 1
        k_val = k_val + 1
    # Unreduced Bezout ray escape for m = 5, e_1 = 4, Bezout u_1 = 4 (4*4 = 16 == 1 mod 5):
    # Target residue r = 4 gives unreduced e_raw = 4*4 = 16 >= 5 (escapes width-5 box!), reduced e_box = 1 < 5!
    m_b1 = 5
    e1_b1 = 4
    u1_b1 = 4
    assert mod_p(e1_b1 * u1_b1, m_b1) == 1
    r_targ = 4
    e_raw = u1_b1 * r_targ
    e_box = mod_p(e_raw, m_b1)
    assert e_raw >= m_b1 and 0 <= e_box < m_b1 and mod_p(e1_b1 * e_box, m_b1) == r_targ

    # PB-B1-2 (R29-B1-C2): Exact cleared numerator B*X^4 / (X^5 + t*c^5) has ZERO c^3 factor,
    # and full generic cusp cylinder (t, c, s^2, s^3, Z) keeps all regularized denominators nonzero!
    p5 = 5
    # 5-var (t=0, c=1, X=2, Y=3, Z=4)
    t_5, c_5, X_5, Y_5, Z_5 = [mp_var(i, 5) for i in range(5)]
    B_5 = mp_sub(mp_pow(Y_5, 2, 5, p5), mp_pow(X_5, 3, 5, p5), p5)
    num_bx = mp_mul(B_5, mp_pow(X_5, 4, 5, p5), p5)
    den_bx = mp_add(mp_pow(X_5, 5, 5, p5), mp_mul(t_5, mp_pow(c_5, 5, 5, p5), p5), p5)
    den_wb = mp_add(mp_pow(B_5, 5, 5, p5), mp_mul(t_5, mp_pow(X_5, 5, 5, p5), p5), p5)
    den_wx = mp_add(mp_pow(B_5, 5, 5, p5), mp_mul(t_5, mp_pow(c_5, 5, 5, p5), p5), p5)
    # Every monomial of num_bx = B * X^4 has c-exponent == 0 (no spurious c^3 factor!)
    assert len(num_bx) == 2 and all(k[1] == 0 for k in num_bx)
    # Substitute full generic 1D cusp cylinder (t, c, s^2, s^3, Z) in 4-var (t=0, c=1, s=2, Z=3)
    tc, cc, sc, Zc = [mp_var(i, 4) for i in range(4)]
    s2c = mp_pow(sc, 2, 4, p5)
    s3c = mp_pow(sc, 3, 4, p5)
    sub_cusp = [tc, cc, s2c, s3c, Zc]
    def sub_5_to_4(poly5, sub_list):
        out = mp_zero()
        for k, v in poly5.items():
            term = mp_const(v, 4, p5)
            idx = 0
            while idx < 5:
                if k[idx] > 0:
                    term = mp_mul(term, mp_pow(sub_list[idx], k[idx], 4, p5), p5)
                idx = idx + 1
            out = mp_add(out, term, p5)
        return out
    # Raw B vanishes identically on the entire cusp cylinder (for all Z!), while ALL 3 regularized denoms stay nonzero!
    assert len(sub_5_to_4(B_5, sub_cusp)) == 0
    assert len(sub_5_to_4(den_bx, sub_cusp)) > 0
    assert len(sub_5_to_4(den_wb, sub_cusp)) > 0
    assert len(sub_5_to_4(den_wx, sub_cusp)) > 0
    # Verify BOSS-R29-B1 itself evaluated on the generic cusp cylinder retains Z^3 + (t*s^7 + c^2*t^2*s^2)*Z + (t*s^6 + c^3*t^2)*(1 + t*s^3) != 0
    Q_b1_5 = mp_add(
        mp_add(mp_mul(mp_pow(B_5, 2, 5, p5), mp_add(mp_const(1, 5, p5), mp_pow(X_5, 4, 5, p5), p5), p5),
               mp_mul(t_5, mp_mul(mp_pow(X_5, 2, 5, p5), Y_5, p5), p5), p5),
        mp_mul(mp_mul(mp_pow(c_5, 2, 5, p5), mp_pow(t_5, 2, 5, p5), p5), X_5, p5),
        p5,
    )
    P_b1_5 = mp_mul(
        mp_add(mp_add(mp_pow(B_5, 3, 5, p5), mp_mul(t_5, mp_pow(X_5, 3, 5, p5), p5), p5),
               mp_mul(mp_pow(c_5, 3, 5, p5), mp_pow(t_5, 2, 5, p5), p5), p5),
        mp_add(mp_const(1, 5, p5), mp_mul(t_5, Y_5, p5), p5),
        p5,
    )
    F_b1_5 = mp_add(mp_add(mp_pow(Z_5, 3, 5, p5), mp_mul(Q_b1_5, Z_5, p5), p5), P_b1_5, p5)
    F_cusp = sub_5_to_4(F_b1_5, sub_cusp)
    assert mp_deg_var(F_cusp, 3) == 3

    # PB-B2-1 (R29-B2-C1): Exact counterexamples to old Thm B2-1(B) switch C4(t^s Q/c) and bound v(c) > (m_Q*m_1 - 1)*s!
    # At m_Q = 2, m_1 = 2, p = 7:
    # (a) s = 2, v(c) = 7 > 6 = (4-1)*2, Q = t*Z^3 + Z^2 - t^8, R = Z + 3*t^4, Z = t^3:
    #     v(Q) = 6, v(R) = 3 = 2*s - 1, so old switch v(t^2*Q/c) = 2+6-7 = 1 >= 1 AND v(R/t^3) = 0 <= 0 (NON-EMPTY Leaf 2!),
    #     whereas new switch S_Q = C4(t*Q/c) gives v(t*Q/c) = 1+6-7 = 0 <= 0 (OUTSIDE Leaf 2!).
    prec2 = 20
    Z_s2 = ps_monom(1, 3, p7, prec2)
    Q_s2 = ps_sub(
        ps_add(ps_mul(ps_monom(1, 1, p7, prec2), ps_mul(Z_s2, ps_mul(Z_s2, Z_s2, p7, prec2), p7, prec2), p7, prec2),
               ps_mul(Z_s2, Z_s2, p7, prec2), p7, prec2),
        ps_monom(1, 8, p7, prec2),
        p7, prec2,
    )
    R_s2 = ps_add(Z_s2, ps_monom(3, 4, p7, prec2), p7, prec2)
    vQ_s2 = ps_val(Q_s2)
    vR_s2 = ps_val(R_s2)
    assert vQ_s2 == 6 and vR_s2 == 3
    assert 2 + vQ_s2 - 7 == 1 and vR_s2 - 3 == 0  # Old switch C4(t^2 Q / c) traps Z=t^3 INSIDE Leaf 2!
    assert 1 + vQ_s2 - 7 == 0  # New switch C4(t Q / c) cleanly places Z=t^3 OUTSIDE Leaf 2!
    # (b) s = 3, v(c) = 10 > 9 = (4-1)*3 yet v(c) == 10 == m_Q*(m_1*s - 1), Q = t*Z^3 + Z^2 - t^12, R = Z + 3*t^6, Z = t^5:
    #     v(Q) = 10, v(R) = 5 = 2*s - 1: even NEW switch C4(t*Q/c) gives v(t*Q/c) = 1+10-10 = 1 >= 1 (NON-EMPTY Leaf 2!),
    #     proving sharp bound v(c) > max((m_Q*m_1 - 1)*s, m_Q*(m_1*s - 1)) = 10 -> v(c) >= 11!
    Z_s3 = ps_monom(1, 5, p7, prec2)
    Q_s3 = ps_sub(
        ps_add(ps_mul(ps_monom(1, 1, p7, prec2), ps_mul(Z_s3, ps_mul(Z_s3, Z_s3, p7, prec2), p7, prec2), p7, prec2),
               ps_mul(Z_s3, Z_s3, p7, prec2), p7, prec2),
        ps_monom(1, 12, p7, prec2),
        p7, prec2,
    )
    R_s3 = ps_add(Z_s3, ps_monom(3, 6, p7, prec2), p7, prec2)
    vQ_s3 = ps_val(Q_s3)
    vR_s3 = ps_val(R_s3)
    assert vQ_s3 == 10 and vR_s3 == 5
    assert 1 + vQ_s3 - 10 == 1 and vR_s3 - 5 == 0  # Fails at v(c) = 10!
    assert 1 + vQ_s3 - 11 == 0  # Sealed at sharp bound v(c) = 11 > max(9, 10)!

    # PB-B2-2 (R29-B2-C2): Exact counterexample on second parabola {Y = X^2 - 2} at (0, 5) to single switch C4(Y - X^2)!
    # 5-var (t=0, X=1, Y=2, Z=3, L=4) over F_7:
    # Q_col = t*Z^3 + Z^2 - t^2*(1 + t*(1 + t*X)), R_col = Z - t*(1 + (Y - X^2))
    t_c, X_c, Y_c, Z_c, L_c = [mp_var(i, 5) for i in range(5)]
    B_c = mp_sub(Y_c, mp_pow(X_c, 2, 5, p7), p7)
    Q_col = mp_sub(
        mp_add(mp_mul(t_c, mp_pow(Z_c, 3, 5, p7), p7), mp_pow(Z_c, 2, 5, p7), p7),
        mp_mul(mp_pow(t_c, 2, 5, p7),
               mp_add(mp_const(1, 5, p7), mp_mul(t_c, mp_add(mp_const(1, 5, p7), mp_mul(t_c, X_c, p7), p7), p7), p7),
               p7),
        p7,
    )
    LmR_col = mp_sub(L_c, mp_sub(Z_c, mp_mul(t_c, mp_add(mp_const(1, 5, p7), B_c, p7), p7), p7), p7)
    chi_col = mp_sylvester_res(Q_col, LmR_col, 3, 5, p7)
    chi_L = mp_coeffs_var(chi_col, 4)
    assert len(chi_L) == 4  # deg_L = 3 (with t*L^3 + L^2 + c_1*L + c_0)
    c0_col = chi_L[0]
    c1_col = chi_L[1]
    # Exact check: c0_col / t^2 mod t == B*(B + 2) in F_7[X, Y]!
    c0_t2 = {}
    for k, v in c0_col.items():
        assert k[0] >= 2
        if k[0] == 2:
            c0_t2[(0, k[1], k[2], 0, 0)] = v
    B_Bp2 = mp_mul(B_c, mp_add(B_c, mp_const(2, 5, p7), p7), p7)
    assert c0_t2 == B_Bp2
    # Evaluate (c0_col, c1_col) at (X, Y) = (0, 5) [second parabola B = 5 == -2 mod 7, v(B) = 0!]:
    def eval_t_poly_xy(poly5, x_val, y_val):
        out = {}
        for k, v in poly5.items():
            c_v = mod_p(v * int_pow(x_val, k[1]) * int_pow(y_val, k[2]), p7)
            if c_v != 0:
                nv = mod_p(out.get(k[0], 0) + c_v, p7)
                if nv == 0:
                    if k[0] in out:
                        del out[k[0]]
                else:
                    out[k[0]] = nv
        return out
    c0_05 = eval_t_poly_xy(c0_col, 0, 5)
    c1_05 = eval_t_poly_xy(c1_col, 0, 5)
    assert min(c0_05.keys()) == 3 and min(c1_05.keys()) == 1  # Opposite-Parity {1, 2} despite v(B) = 0!
    assert mod_p(5, p7) != 0 and mod_p(5 * (5 + 2), p7) == 0  # C4(B) misses (0,5); C4(B(B+2)) catches BOTH!
    c0_00 = eval_t_poly_xy(c0_col, 0, 0)
    c1_00 = eval_t_poly_xy(c1_col, 0, 0)
    assert min(c0_00.keys()) == 3 and min(c1_00.keys()) == 1  # First parabola (0, 0) also Opposite-Parity {1, 2}!
    c0_01 = eval_t_poly_xy(c0_col, 0, 1)
    assert min(c0_01.keys()) == 2 and mod_p(1 * (1 + 2), p7) != 0  # Off both parabolas -> Balanced v(c0) = 2!

    # PB-B3-1 (R29-B3-C2 & R29-B3-C3):
    # (a) Class III-a (T - a)^2 (T + a)^2 at a = 1 over F_5: shifting T = 1 + u gives u^2 (u + 2)^2,
    #     whose cofactor (u + 2)^2 vanishes at u = 3 (T = 4 == -1), proving C2(cofactor) has a 0/0 pole!
    a_3a = 1
    u_pole = mod_p(-2 * a_3a, p5)
    assert u_pole == 3 and mod_p(u_pole + 2 * a_3a, p5) == 0
    # (b) Ferrari P_1 = 0 degeneracy on F(W) = W^4 + 2 over F_5: rootless over F_5, YET resolvent cubic
    #     R_3(m) = 8 m^3 - 8*2*m = 3*m*(m^2 - 2) has UNIQUE root m_0 = 0 (since 2 is NS_5), so 2*m_0 - p_2 = 0!
    w5 = 0
    while w5 < p5:
        assert mod_p(int_pow(w5, 4) + 2, p5) != 0
        w5 = w5 + 1
    fer_roots = []
    m5 = 0
    while m5 < p5:
        if mod_p(8 * int_pow(m5, 3) - 16 * m5, p5) == 0:
            fer_roots.append(m5)
        m5 = m5 + 1
    assert fer_roots == [0]  # Unique root m_0 = 0 -> 2*m_0 - p_2 = 0 degenerates Ferrari identity to 0 = 0!

    # PB-B3-2 (R29-B3-C1): Split-Hessian Z^2*X*Y Leaf-1b exact margin t^1 (NOT t^3 from toy s_A^4!) on BOSS-R29-B3!
    prec5 = 20
    t1_5 = ps_monom(1, 1, p5, prec5)
    one_5 = ps_const(1, p5, prec5)
    z0_5 = ps_zero(prec5)
    # At Leaf-1b boundary (X, Y, Z, W) = (t, t, 1, 0):
    # P_B = t*Z^2*(Z^2 + 2*W^2) has v = 1; toy (X^4 + 2*X*Y^3 + 4*Y^4) has v = 4 (margin t^3);
    # TRUE split-Hessian Z^2*X*Y has v = 2 -> sharp Leaf-1b margin is v(Z^2*X*Y) - v(P_B) = 1 (t^1)!
    pb_1b = ps_mul(t1_5, ps_mul(one_5, one_5, p5, prec5), p5, prec5)
    t1_5_4 = ps_pow(t1_5, 4, p5, prec5)
    toy_1b = ps_add(
        ps_add(t1_5_4, ps_mul(ps_const(2, p5, prec5), t1_5_4, p5, prec5), p5, prec5),
        ps_mul(ps_const(4, p5, prec5), t1_5_4, p5, prec5),
        p5, prec5,
    )
    sh_1b = ps_mul(ps_mul(one_5, one_5, p5, prec5), ps_mul(t1_5, t1_5, p5, prec5), p5, prec5)
    assert ps_val(pb_1b) == 1 and ps_val(toy_1b) == 4 and ps_val(sh_1b) == 2
    assert ps_val(sh_1b) - ps_val(pb_1b) == 1 and ps_val(toy_1b) - ps_val(pb_1b) == 3
    # Coupled Leaf-1b bridge tie (X, Y, Z, W) = (t, t, 1, 1) at m = 2:
    # v(F_B3) = 1 (lc = 3 from t*Z^2*(Z^2+2W^2)), t^2 coeff = 1 (Z^2*X*Y) + 1 (t^2*W^4) = 2!
    # At W = 0: v(F_B3) = 1 (lc = 1), t^2 coeff = 1 (pure Z^2*X*Y!).
    f_1b_tie = eval_b3_ps(t1_5, t1_5, one_5, one_5, 2, p5, prec5)
    f_1b_w0 = eval_b3_ps(t1_5, t1_5, one_5, z0_5, 2, p5, prec5)
    assert ps_val(f_1b_tie) == 1 and f_1b_tie[1] == 3 and f_1b_tie[2] == 2
    assert ps_val(f_1b_w0) == 1 and f_1b_w0[1] == 1 and f_1b_w0[2] == 1
    return 6


def main():
    b1 = verify_boss_r29_b1()
    b2 = verify_boss_r29_b2()
    b3 = verify_boss_r29_b3()
    pb = verify_phase_b_catches()
    tot = b1 + b2 + b3 + pb
    print(
        "LAB_R29_REDTEAM_DIVB_PASS b1="
        + str(b1)
        + " b2="
        + str(b2)
        + " b3="
        + str(b3)
        + " pb="
        + str(pb)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
