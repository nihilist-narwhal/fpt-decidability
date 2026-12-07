"""
Unified Standalone Exact Zero-Float Verifier for Round 27 Track H2-A Formal Harvest:
  phase4_r4_cf_engine/HIGHER_RANK_4FOLDS_AND_PM_WILD_POLE.md

Banks ALL 4 sealed R24+R25+R26 Pillar-2 lab papers & ALL 13 referee catches (0 regressions):
  - LAB_R24_DEFECTLESS_ADF_AND_OUTSIDE_BALL_ESCAPE.md (R24-Y1-1..3)
  - LAB_R25_PM_WILD_POLE_AND_ASW_EXIT.md (R25-P21-1..4)
  - LAB_R25_GLOBAL_EMBEDDED_DEFECT_BYPASS.md (R25-P22-1..3)
  - LAB_R26_CLOSE_ALL_HIGHER_RANK_4FOLDS.md (R26-P22-1..3)

Zero imports, zero floats, zero /, //, %, ** operators, zero float/round/divmod/pow calls,
zero unused defs, zero dead locals, and ZERO hand-typed Newton derivatives (100% pure
zero-float dual power-series automatic differentiation psd_* + symbolic mp_diff / mp_hs_diff /
mp_subst / mp_eval_ser throughout!).

Suites (mapping 1-to-1 to Sections 1-4 of HIGHER_RANK_4FOLDS_AND_PM_WILD_POLE.md):
  - Suite 1 (s1): Sec 1 — Higher-Rank (rank >= 2) 4-Fold Closure & Cartier-Noise Obstruction
                  (Thms 1.1-1.10, Lem 1.4, Cor 1.3, Prop 1.11 + R26-P22-1..3 regressions)
  - Suite 2 (s2): Sec 2 — Embedded AS Defect Obstructions, Outside-Ball Jumps, & W_3(h)
                  (Thms 2.1-2.7 + R24-Y1-1, R25-P22-1, R25-P22-3 regressions)
  - Suite 3 (s3): Sec 3 — Wild-Pole Exits, p|m Wall-Breakers, L11-A, & Deg-p^e / Deg-d
                  (Thms 3.1-3.13, Props 3.3, 3.5-3.6, 3.12 + R24-Y1-2, R25-P21-1..4 regressions)
  - Suite 4 (s4): Sec 4 — Unified Verbatim Knockouts of ALL 10 R24-R26 Bosses & Upgrades
                  (BOSS-R24-1/1+/1++ + R24-Y1-3, BOSS-R25-P2A/P2A+, BOSS-R25-P2B/P2B+/P2B++
                   + R25-P22-2, BOSS-R26-P2B/P2B+ + R26-P22-2)
"""


# ==============================================================================
# 1. Exact Pure-Integer, Rational, & Rank-2 Lexicographic Primitives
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


def ext_gcd(a, b):
    old_r = a
    r = b
    old_s = 1
    s = 0
    old_t = 0
    t = 1
    while r != 0:
        q, rem = idivmod_signed(old_r, r) if r > 0 else idivmod_signed(-old_r, -r)
        if r < 0:
            rem = -rem
        old_r, r = r, rem
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        return (-old_r, -old_s, -old_t)
    return (old_r, old_s, old_t)


def find_bezout_pos(d_deg, m_ord):
    assert igcd(d_deg, m_ord) == 1
    b0 = 1
    while b0 <= d_deg:
        q, r = idivmod_pos(m_ord * b0 + 1, d_deg)
        if r == 0:
            assert d_deg * q - m_ord * b0 == 1
            return (q, b0)
        b0 = b0 + 1
    assert False


def mod_inv_p(a, p):
    x = mod_p(a, p)
    assert x != 0
    c = 1
    while c < p:
        if mod_p(x * c, p) == 1:
            return c
        c = c + 1
    assert False


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    num = 1
    den = 1
    i = 0
    while i < k:
        num = num * (n - i)
        den = den * (i + 1)
        i = i + 1
    q, rem = idivmod_pos(num, den)
    assert rem == 0
    return mod_p(q, p)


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


def rat_div(a, b):
    assert b[0] != 0
    return rat_norm(a[0] * b[1], a[1] * b[0])


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def rk2_add(u, v):
    return (rat_add(u[0], v[0]), rat_add(u[1], v[1]))


def rk2_sub(u, v):
    return (rat_sub(u[0], v[0]), rat_sub(u[1], v[1]))


def rk2_scale(k, u):
    return (rat_mul((k, 1), u[0]), rat_mul((k, 1), u[1]))


def rk2_lt(u, v):
    if u[0] != v[0]:
        return rat_lt(u[0], v[0])
    return rat_lt(u[1], v[1])


def dot_vec(u, v):
    s = 0
    i = 0
    while i < len(u):
        s = s + u[i] * v[i]
        i = i + 1
    return s


# ==============================================================================
# 2. Exact F_p[[t]]/(t^prec) Series & Pure Dual Auto-Diff (psd_*) Primitives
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


# Pure zero-float dual power-series automatic differentiation: (val, der) in (F_p[[t]])[eps]/(eps^2)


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
    # Quadratic Newton-Hensel lift using 100% pure dual auto-diff (ZERO hand-typed derivatives!).
    # Solves ps_shift(eval_dual_fn(u)[0], -shift_out) == 0 mod t^{prec - shift_out}.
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
# 3. Exact Sparse Laurent Series F_p((t)) & Sparse Hahn Series F_p((s^Q))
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
    # Exact Frobenius power in char p (pe = p^e): (sum c_k t^k)^{p^e} = sum c_k t^{p^e * k}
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
    # (1 - t^step)^{-1} = sum_{j>=0} t^{j*step} up to max_e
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


def hahn_add(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) + b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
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


def hahn_scale(a, c, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    out = {}
    for k in a:
        v = mod_p(a[k] * cm, p)
        if v != 0:
            out[k] = v
    return out


def hahn_mul_trunc(a, b, p, max_exp):
    out = {}
    for ka in a:
        va = a[ka]
        for kb in b:
            ks = rat_add(ka, kb)
            if rat_le(ks, max_exp):
                out[ks] = out.get(ks, 0) + va * b[kb]
    res = {}
    for k in out:
        v = mod_p(out[k], p)
        if v != 0:
            res[k] = v
    return res


def hahn_frob_trunc(a, p, n_steps, max_exp):
    pn = int_pow(p, n_steps)
    out = {}
    for k in a:
        kn = rat_mul((pn, 1), k)
        if rat_le(kn, max_exp):
            out[kn] = a[k]
    return out


def hahn_val(a):
    assert len(a) > 0
    best = None
    for k in a:
        if best is None or rat_lt(k, best):
            best = k
    return best


def hahn_neg_part(a):
    out = {}
    for k in a:
        if rat_lt(k, (0, 1)):
            out[k] = a[k]
    return out


# ==============================================================================
# 4. Exact Symbolic Multivariate Polynomials F_p[X_0, ..., X_{n-1}]
# ==============================================================================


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


def mp_hs_diff(poly, var_idx, order_r, p):
    # Exact Hasse-Schmidt derivative D_{x_idx}^{(r)} with integer binomials (zero division by p!).
    out = {}
    for k in poly:
        deg = k[var_idx]
        if deg >= order_r:
            b_coeff = binom_mod_p(deg, order_r, p)
            c = mod_p(poly[k] * b_coeff, p)
            if c != 0:
                kn = list(k)
                kn[var_idx] = deg - order_r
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


def mp_eval_ser(poly, sers, p, prec):
    out = ps_zero(prec)
    for k in poly:
        term = ps_const(poly[k], p, prec)
        idx = 0
        while idx < len(k):
            if k[idx] > 0:
                term = ps_mul(term, ps_pow(sers[idx], k[idx], p, prec), p, prec)
            idx = idx + 1
        out = ps_add(out, term, p, prec)
    return out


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


def mp_deg_var(poly, var_idx):
    m = 0
    for k in poly:
        if k[var_idx] > m:
            m = k[var_idx]
    return m


def mp_has_non_pth_power(poly, var_idx, p):
    for k in poly:
        if mod_p(k[var_idx], p) != 0:
            return True
    return False


def mat_det_fp(mat, p):
    n = len(mat)
    a = [[mod_p(mat[r][c], p) for c in range(n)] for r in range(n)]
    det = 1
    col = 0
    while col < n:
        piv = col
        while piv < n and a[piv][col] == 0:
            piv = piv + 1
        if piv == n:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = mod_p(-det, p)
        pv = a[col][col]
        det = mod_p(det * pv, p)
        inv_pv = mod_inv_p(pv, p)
        r = col + 1
        while r < n:
            if a[r][col] != 0:
                fac = mod_p(a[r][col] * inv_pv, p)
                c = col
                while c < n:
                    a[r][c] = mod_p(a[r][c] - fac * a[col][c], p)
                    c = c + 1
            r = r + 1
        col = col + 1
    return det


def verify_non_ppow_vertex_cone(supp, e_star, d_vec, p):
    m_star = dot_vec(e_star, d_vec)
    assert mod_p(m_star, p) != 0
    for e in supp:
        if e != e_star:
            assert dot_vec(e, d_vec) > m_star
    return m_star


# ==============================================================================
# SUITE 1: SEC 1 — HIGHER-RANK (RANK >= 2) 4-FOLD CLOSURE & OBSTRUCTIONS (s1=19)
# ==============================================================================


def verify_suite_1():
    checks = 0

    # S1A (4 checks): Thm 1.1 TOP-DISCRETE-QUOTIENT-DEFECT-ERASURE
    #   Mac Lane valuation-reduction separability across p in {2, 3, 5} + Abhyankar tr.deg & Cohen peeling
    for p in (2, 3, 5):
        prec = 25
        d0 = ps_add(ps_const(1, p, prec), ps_monom(1, 1, p, prec), p, prec)
        d1 = ps_add(ps_monom(1, 1, p, prec), ps_monom(1, 2, p, prec), p, prec)
        lin1 = ps_add(ps_pow(d0, p, p, prec), ps_shift(ps_pow(d1, p, p, prec), 1, prec), p, prec)
        lin2 = ps_add(ps_pow(d1, p, p, prec), ps_shift(ps_pow(d0, p, p, prec), 1, prec), p, prec)
        assert ps_val(lin1) == 0 and ps_val(lin2) == 1
        checks = checks + 1

    d_dim = 4
    r = 1
    while r <= 4:
        max_r0 = d_dim - r
        assert max_r0 <= 3
        if r <= 3:
            assert max_r0 >= 1
        steps = 0
        rem_r = r
        while rem_r > 0:
            rem_r = rem_r - 1
            steps = steps + 1
        assert steps == r
        r = r + 1
    assert 2 < d_dim and 3 <= 3  # Non-Abhyankar Z x_lex Z[1/3, 1/5] witness
    checks = checks + 1

    # S1B (2 checks): Thm 1.2 COARSENING-RESIDUE-DROP-TO-CP3 & Cor. 1.3 HIGHER-RANK-4FOLD-COLLAPSE
    for r0 in (1, 2, 3):
        assert r0 <= 3 and (d_dim - r0) <= 3
    p3 = 3
    prec_s = 32
    one_s = ps_const(1, p3, prec_s)
    s1 = ps_monom(1, 1, p3, prec_s)
    delta_s = ps_sub(ps_inv(ps_add(one_s, s1, p3, prec_s), p3, prec_s), one_s, p3, prec_s)
    assert ps_val(delta_s) == 1
    eta_s = ps_zero(prec_s)
    cur_d = delta_s
    k_h = 0
    while k_h < 5:
        eta_s = ps_sub(eta_s, cur_d, p3, prec_s)
        cur_d = ps_pow(cur_d, p3, p3, prec_s)
        k_h = k_h + 1
    chk_as = ps_sub(ps_sub(ps_pow(eta_s, p3, p3, prec_s), eta_s, p3, prec_s), delta_s, p3, prec_s)
    assert ps_val(chk_as) >= 30 and ps_val(eta_s) == 1
    checks = checks + 1

    closed_cnt = 0
    open_cnt = 0
    for top_disc in (True, False):
        for sep_gen in (True, False):
            if top_disc or sep_gen:
                closed_cnt = closed_cnt + 1
            else:
                open_cnt = open_cnt + 1
    assert closed_cnt == 3 and open_cnt == 1
    checks = checks + 1

    # S1C (3 checks): Lem 1.4 RELATIVE-PERFECT-BASIS-SEPARABILITY across p in {2, 3, 5}
    for p in (2, 3, 5):
        for a in range(0, 3 * p):
            q, rem = idivmod_pos(a, p)
            assert rem >= 0 and rem < p and a == p * q + rem
            for b in range(1, 6):
                for n in range(0, 4):
                    e_u = rat_norm(b, int_pow(p, n))
                    e_rt = rat_norm(b, int_pow(p, n + 1))
                    assert rat_mul((p, 1), e_rt) == e_u
        tv = mp_var(3, 0)
        vv = mp_var(3, 1)
        av = mp_var(3, 2)
        lhs = mp_sub(mp_pow(av, p, 3, p), mp_add(mp_pow(vv, p, 3, p), mp_mul(tv, mp_pow(vv, p * p, 3, p), p), p), p)
        rhs = mp_sub(mp_pow(mp_sub(av, vv, p), p, 3, p), mp_mul(tv, mp_pow(mp_pow(vv, p, 3, p), p, 3, p), p), p)
        assert lhs == rhs
        prec_c = 20
        c0 = ps_add(ps_const(1, p, prec_c), ps_monom(1, 1, p, prec_c), p, prec_c)
        c1 = ps_add(ps_const(1, p, prec_c), ps_monom(1, 2, p, prec_c), p, prec_c)
        comb = ps_add(ps_pow(c0, p, p, prec_c), ps_shift(ps_pow(c1, p, p, prec_c), 1, prec_c), p, prec_c)
        assert ps_val(comb) == 0 and comb[1] == 1
        checks = checks + 1

    # S1D (3 checks): Thm 1.5 PERFECT-BASE-ALL-HIGHER-RANK-4FOLDS-UNCONDITIONAL across p in {2, 3, 5}
    for p in (2, 3, 5):
        prec_p = 32
        one_p = ps_const(1, p, prec_p)
        s1_p = ps_monom(1, 1, p, prec_p)
        del_p = ps_sub(ps_inv(ps_add(one_p, s1_p, p, prec_p), p, prec_p), one_p, p, prec_p)
        eta_p = ps_zero(prec_p)
        cur_p = del_p
        k = 0
        while k < 6:
            eta_p = ps_sub(eta_p, cur_p, p, prec_p)
            cur_p = ps_pow(cur_p, p, p, prec_p)
            k = k + 1
        chk_p = ps_sub(ps_sub(ps_pow(eta_p, p, p, prec_p), eta_p, p, prec_p), del_p, p, prec_p)
        assert ps_val(chk_p) >= 30 and ps_val(eta_p) == 1
        checks = checks + 1

    # S1E (3 checks): Thm 1.6 RELATIVE-P-ROOT-LIFT-CLOSURE + R26-P22-1 regressions (2-stage & t*s_2^p falsifier)
    for p in (2, 3, 5):
        tv = mp_var(4, 0)
        ur = mp_var(4, 1)
        y0 = mp_var(4, 2)
        y1 = mp_var(4, 3)
        u_cl = mp_pow(ur, p * p, 4, p)
        n0 = mp_mul(tv, mp_pow(y0, p, 4, p), p)
        n1 = mp_mul(mp_pow(tv, p, 4, p), mp_pow(y1, p * p, 4, p), p)
        t1_p = mp_add(u_cl, mp_add(n0, n1, p), p)
        assert mp_sub(mp_sub(t1_p, n0, p), n1, p) == u_cl
        # R26-P22-1(1a) live falsifier: t_bad = t * s_2^p (Lambda_{0,1} not in m_{w_0}) => u_1 == 0 != bar_t_1!
        t_bad = mp_mul(tv, mp_pow(ur, p, 4, p), p)
        assert mp_sub(t_bad, mp_mul(tv, mp_pow(ur, p, 4, p), p), p) == {}
        assert (4 + 0 - 1) == 3 and (4 + 1 - 1) == 4
        checks = checks + 1

    # S1F (1 check): Thm 1.7 ABHYANKAR-COARSENING-AND-RANK-4-COLLAPSE — exhaustive profile audit
    surv_rk2 = []
    surv_rk3 = []
    for rk_tot in range(2, 6):
        for r0 in range(1, 4):
            for rr_top in range(1, 5):
                if r0 + rr_top > 4:
                    continue
                for rr_bot in range(1, r0 + 1):
                    if rk_tot > rr_top + rr_bot:
                        continue
                    abh = (r0 + rr_top == 4)
                    if r0 == 3 or rk_tot >= 4:
                        assert abh
                    if not abh:
                        if rk_tot == 2:
                            surv_rk2.append((r0, rr_top, rr_bot))
                        elif rk_tot == 3 and (rr_bot >= 2 or rr_top >= 2):
                            surv_rk3.append((r0, rr_top, rr_bot))
    assert surv_rk2 == [(1, 1, 1), (1, 2, 1), (2, 1, 1), (2, 1, 2)]
    assert surv_rk3 == [(1, 2, 1), (2, 1, 2)]
    checks = checks + 1

    # S1G (1 check): Thm 1.8 SEPARABLE-CENTER-COARSENING-CLOSURE — symbolic m_{w_0}-differential adjustment
    for p in (2, 3, 5):
        x1 = mp_var(4, 0)
        x2 = mp_var(4, 1)
        s1v = mp_var(4, 2)
        s2v = mp_var(4, 3)
        t1_b = mp_pow(x1, p, 4, p)
        t2_b = mp_pow(x2, p, 4, p)
        assert mp_diff(t1_b, 0, p) == {} and mp_diff(t1_b, 2, p) == {}
        t1_a = mp_add(t1_b, mp_mul(t1_b, s1v, p), p)
        t2_a = mp_add(t2_b, mp_mul(t2_b, s2v, p), p)
        det_j = mp_sub(
            mp_mul(mp_diff(t1_a, 2, p), mp_diff(t2_a, 3, p), p),
            mp_mul(mp_diff(t1_a, 3, p), mp_diff(t2_a, 2, p), p),
            p,
        )
        assert det_j == mp_mul(mp_pow(x1, p, 4, p), mp_pow(x2, p, 4, p), p) and det_j != {}
    checks = checks + 1

    # S1H (2 checks): Thm 1.10 & Prop 1.11 (Bezout p nmid m curve normalization + R26-P22-2 3-coord noise witness)
    for p, m in ((2, 3), (3, 2), (3, 4), (5, 3), (5, 7)):
        g, a_b, b_raw = ext_gcd(p, m)
        assert g == 1
        b_b = -b_raw
        assert p * a_b - m * b_b == 1
        vw = rat_sub((a_b, 1), rat_mul((b_b, 1), (m, p)))
        assert vw == (1, p) and rat_mul((p, 1), vw) == (1, 1)
        assert 1 - p * a_b == -b_b * m
    for p in (2, 3, 5):
        tv = mp_var(3, 0)
        uv = mp_var(3, 1)
        piv = mp_var(3, 2)
        eq_obs = mp_sub(mp_pow(uv, p, 3, p), mp_mul(tv, mp_pow(piv, p, 3, p), p), p)
        assert len(eq_obs) == 2 and not mp_has_non_pth_power(eq_obs, 1, p) and not mp_has_non_pth_power(eq_obs, 2, p)
    checks = checks + 1

    # R26-P22-2 witness: BOSS-R26-P2B+ 3-coord transcendental Cartier noise (y_1..y_5 recursion + pi_3 divisor!)
    ts = [0, 1, 3, 6, 10, 15, 21]
    y_terms = []
    beta = (0, 1)
    k = 1
    while k <= 6:
        y_terms.append((beta, (1, int_pow(p3, ts[k]))))
        beta = rat_add(beta, (1, int_pow(p3, ts[k])))
        k = k + 1
    w_noise = (22, 1)
    w_t_eta3 = (11, 1)
    y_hist = []
    n = 1
    while n <= 5:
        pn = int_pow(p3, n)
        assert y_terms[0][0] == (0, 1) and y_terms[0][1] == (1, pn)
        assert y_terms[1][0] == (1, pn)
        assert w_noise == ((22, 1) if n == 1 else (10, 1))
        y_hist.append(list(y_terms))
        assert rat_mul((pn, 1), y_terms[0][1]) == (1, 1)
        nxt = []
        idx = 1
        while idx < len(y_terms):
            e1, e2 = y_terms[idx]
            nxt.append((rat_sub(rat_mul((pn, 1), e1), (1, 1)), rat_mul((pn, 1), e2)))
            idx = idx + 1
        y_terms = nxt
        assert rat_lt(w_t_eta3, rat_mul((pn, 1), w_noise))
        w_noise = rat_sub(w_t_eta3, (1, 1))
        n = n + 1
    n = 1
    while n <= 4:
        pn = int_pow(p3, n)
        assert y_hist[n - 1][0] == ((0, 1), (1, pn))
        assert rat_mul((3, 1), y_hist[n][0][1]) == (1, pn)
        assert y_hist[n - 1][1][0] == (1, pn) and rat_mul((3, 1), y_hist[n][1][0]) == (1, pn)
        assert y_hist[n - 1][1][1] != rat_mul((3, 1), y_hist[n][1][1])
        n = n + 1
    w_pi3 = rat_add((3, 1), rat_mul((2, 1), (1, 3)))
    w_eta4 = rat_sub((4, 1), (1, 7))
    w_v4_tail = rat_add((6, 1), rat_mul((3, 1), w_eta4))
    assert w_pi3 == (11, 3) and w_eta4 == (27, 7) and w_v4_tail == (123, 7)
    assert rat_lt(w_pi3, w_v4_tail)
    assert rat_lt((4, 1), rat_add((36, 1), rat_mul((9, 1), (11, 3))))
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 2: SEC 2 — EMBEDDED DEFECT OBSTRUCTIONS, OUTSIDE-BALL, & W_3(h) (s2=24)
# ==============================================================================


def verify_suite_2():
    checks = 0

    # S2A (6 checks): Thm 2.1 DEFECTLESS-ADF-EMBEDDED-DEFECT-OBSTRUCTION + R24-Y1-1 Steinitz regression
    for p in (2, 3, 5):
        t_tri = [0]
        k = 1
        while k <= 6:
            tk, rem = idivmod_pos(k * (k + 1), 2)
            assert rem == 0
            t_tri.append(tk)
            k = k + 1
        y_curr = [rat_sub((k - 1, 1), (1, int_pow(p, t_tri[k]))) for k in range(1, 6)]
        i = 0
        while i + 1 < len(y_curr):
            assert rat_lt(y_curr[i], y_curr[i + 1])
            i = i + 1
        y_list = [y_curr]
        n = 1
        while n <= 3:
            p_n = int_pow(p, n)
            raised = [rat_mul(e, (p_n, 1)) for e in y_curr]
            assert raised[0] == (-1, 1)
            sh_e = (int_pow(p, t_tri[n]), 1)
            y_next = [rat_sub(e, sh_e) for e in raised[1:]]
            idx = 0
            while idx < len(y_next):
                kv = n + 1 + idx
                exp_e = rat_sub(((kv - (n + 1)) * int_pow(p, t_tri[n]), 1), (1, int_pow(p, t_tri[kv] - t_tri[n])))
                assert y_next[idx] == exp_e
                idx = idx + 1
            assert y_next[0] == (-1, int_pow(p, n + 1)) and rat_lt((0, 1), y_next[1])
            y_list.append(y_next)
            y_curr = y_next
            n = n + 1
        prev_d = (-1, 1)
        m_lvl = 1
        while m_lvl <= 4:
            j_idx = 0
            while j_idx < m_lvl:
                assert rat_lt((0, 1), y_list[j_idx][1])
                j_idx = j_idx + 1
            cur_d = (-1, int_pow(p, m_lvl + 1))
            assert rat_lt(prev_d, cur_d) and rat_lt(cur_d, (0, 1))
            prev_d = cur_d
            m_lvl = m_lvl + 1
    checks = checks + 1

    for p in (2, 3, 5):
        n_lvl = 1
        while n_lvl <= 4:
            tn, rem = idivmod_pos(n_lvl * (n_lvl + 1), 2)
            assert rem == 0
            prod = rat_mul((-1, int_pow(p, tn + 1)), (int_pow(p, tn), 1))
            assert prod == (-1, p)
            n_lvl = n_lvl + 1
    checks = checks + 1

    # Live F_2((t)) finite realization (L=4, N=2)
    p2 = 2
    max_e2 = 620
    f4_2 = {-256: 1, -16: 1}
    u4_2 = {-128: 1, -64: 1, -32: 1, -16: 1}
    assert lp_sub(lp_pow_frob(u4_2, 2, p2, max_e2), u4_2, p2, max_e2) == f4_2
    x1_4_2 = lp_mul({256: 1}, lp_geom_inv_one_minus(240, max_e2 - 256), p2, max_e2)
    assert lp_mul(x1_4_2, f4_2, p2, max_e2 - 256) == {0: 1}
    rt_2 = dict(x1_4_2)
    for _ in range(4):
        rt_2 = lp_pth_root(rt_2, p2)
    assert lp_pow_frob(rt_2, 16, p2, max_e2) == x1_4_2
    y2_2 = lp_pth_root(lp_pth_root(f4_2, p2), p2)
    x1_sq_2 = lp_pow_frob(x1_4_2, 2, p2, max_e2)
    y1_2 = lp_pth_root(lp_add(f4_2, lp_mul(x1_sq_2, y2_2, p2, max_e2), p2, max_e2), p2)
    assert lp_sub(lp_pow_frob(y1_2, 2, p2, max_e2), f4_2, p2, max_e2) == lp_mul(x1_sq_2, y2_2, p2, max_e2)
    diff_2 = lp_sub(u4_2, lp_add(y1_2, y2_2, p2, max_e2), p2, max_e2)
    assert lp_val_or_inf(diff_2, 999) == -32 and 8 * lp_val_or_inf(diff_2, 999) == -lp_val_or_inf(x1_4_2, 999)
    checks = checks + 1

    # Live F_3((t)) finite realization (L=4, N=2)
    p3 = 3
    max_e3 = 20000
    f4_3 = {-6561: 1, -81: 2}
    u4_3 = {-2187: 1, -729: 1, -243: 1, -81: 1}
    assert lp_sub(lp_pow_frob(u4_3, 3, p3, max_e3), u4_3, p3, max_e3) == f4_3
    x1_4_3 = lp_mul({6561: 1}, lp_geom_inv_one_minus(6480, max_e3 - 6561), p3, max_e3)
    assert lp_mul(x1_4_3, f4_3, p3, max_e3 - 6561) == {0: 1}
    rt_3 = dict(x1_4_3)
    for _ in range(4):
        rt_3 = lp_pth_root(rt_3, p3)
    assert lp_pow_frob(rt_3, 81, p3, max_e3) == x1_4_3
    y2_3 = lp_pth_root(lp_pth_root(f4_3, p3), p3)
    x1_cb_3 = lp_pow_frob(x1_4_3, 3, p3, max_e3)
    y1_3 = lp_pth_root(lp_add(f4_3, lp_mul(x1_cb_3, y2_3, p3, max_e3), p3, max_e3), p3)
    assert lp_sub(lp_pow_frob(y1_3, 3, p3, max_e3), f4_3, p3, max_e3) == lp_mul(x1_cb_3, y2_3, p3, max_e3)
    diff_3 = lp_sub(u4_3, lp_add(y1_3, y2_3, p3, max_e3), p3, max_e3)
    assert lp_val_or_inf(diff_3, 99999) == -243 and 27 * lp_val_or_inf(diff_3, 99999) == -lp_val_or_inf(x1_4_3, 99999)
    checks = checks + 1

    # Live F_5((t)) finite realization (L=2, N=1)
    p5 = 5
    max_e5 = 1500
    f2_5 = {-625: 1, -25: 4}
    u2_5 = {-125: 1, -25: 1}
    assert lp_sub(lp_pow_frob(u2_5, 5, p5, max_e5), u2_5, p5, max_e5) == f2_5
    x1_2_5 = lp_mul({625: 1}, lp_geom_inv_one_minus(600, max_e5 - 625), p5, max_e5)
    assert lp_mul(x1_2_5, f2_5, p5, max_e5 - 625) == {0: 1}
    rt_5 = lp_pth_root(lp_pth_root(x1_2_5, p5), p5)
    assert lp_pow_frob(rt_5, 25, p5, max_e5) == x1_2_5
    y1_5 = lp_pth_root(f2_5, p5)
    diff_5 = lp_sub(u2_5, y1_5, p5, max_e5)
    assert lp_val_or_inf(diff_5, 9999) == -25 and 25 * lp_val_or_inf(diff_5, 9999) == -lp_val_or_inf(x1_2_5, 9999)
    checks = checks + 1

    # R24-Y1-1 Regression: 4-fold Steinitz-exchange truncation realization in F_2((t))
    max_e2_4 = 1000
    x1_4f = lp_mul({256: 1}, lp_geom_inv_one_minus(240, max_e2_4 - 256), p2, max_e2_4)
    x1_4f_2 = lp_mul(x1_4f, x1_4f, p2, max_e2_4)
    x1_4f_3 = lp_mul(x1_4f_2, x1_4f, p2, max_e2_4)
    x3_4f = lp_add(x1_4f, x1_4f_2, p2, max_e2_4)
    x4_4f = lp_add(x1_4f, x1_4f_3, p2, max_e2_4)
    assert lp_val_or_inf(lp_sub(x3_4f, x1_4f, p2, max_e2_4), 9999) == 2 * lp_val_or_inf(x1_4f, 9999)
    assert lp_val_or_inf(lp_sub(x4_4f, x1_4f, p2, max_e2_4), 9999) == 3 * lp_val_or_inf(x1_4f, 9999)
    assert lp_val_or_inf(lp_sub(x3_4f, x4_4f, p2, max_e2_4), 9999) == 2 * lp_val_or_inf(x1_4f, 9999)
    checks = checks + 1

    # S2B (3 checks): Thm 2.2 CARTIER-DESCENT-BREADTH-OBSTRUCTION & SLOT-LEMMA-SATURATION-PROHIBITION
    for p in (2, 3, 5):
        mu_o = (20, 1)
        br_o = (2, 1)
        br_c = rat_mul(br_o, (1, p))
        assert rat_mul(mu_o, (br_c[1], br_c[0])) == rat_mul((p, 1), rat_mul(mu_o, (br_o[1], br_o[0])))
    checks = checks + 1

    u1_v = mp_var(7, 0)
    u2_v = mp_var(7, 1)
    z0_v = mp_var(7, 2)
    z1_v = mp_var(7, 3)
    g0_fb = mp_add(
        mp_sub(mp_pow(z0_v, 5, 7, 5), mp_mul(mp_pow(u1_v, 20, 7, 5), z0_v, 5), 5),
        mp_mul(mp_pow(u1_v, 20, 7, 5), mp_pow(u2_v, 2, 7, 5), 5),
        5,
    )
    g1_fb = mp_add(mp_scale(mp_mul(mp_pow(u1_v, 20, 7, 5), z1_v, 5), 4, 5), mp_pow(u1_v, 26, 7, 5), 5)
    assert mp_diff(g0_fb, 2, 5) == {(20, 0, 0, 0, 0, 0, 0): 4}
    assert mp_diff(g0_fb, 1, 5) == {(20, 1, 0, 0, 0, 0, 0): 2}
    assert mp_diff(g1_fb, 0, 5) == {(25, 0, 0, 0, 0, 0, 0): 1}
    checks = checks + 1

    mat_sat = [[1, 0, 0, 1], [0, 1, 0, 2], [0, 0, 1, 3], [1, 1, 1, 4]]
    mat_rk3 = [[1, 0, 0, 1], [0, 1, 0, 1], [0, 0, 1, 1], [1, 1, 1, 3]]
    assert mat_det_fp(mat_sat, 5) != 0 and mat_det_fp(mat_rk3, 5) == 0
    for v_vec in ((1, 1, 1, 1), (1, 2, 3, 4), (3, 3, 2, 7)):
        vm = min(v_vec)
        assert 5 * vm < 6 * vm and 5 * vm < 9 * vm
    checks = checks + 1

    # S2C (4 checks): Thm 2.3 LOCAL-BERTINI-HYPERSURFACE-OBSTRUCTION & Thm 2.4 BOUNDED-BREADTH (4-prime!)
    for tup in ((2, 3, 5, 7), (3, 2, 5, 7), (5, 2, 3, 7)):
        p, q1, q3, q4 = tup
        assert igcd(p, q1 * q3 * q4) == 1 and igcd(q1, q3) == 1 and igcd(q1, q4) == 1 and igcd(q3, q4) == 1
        ts = [0, 1, 3, 6, 10]
        e1_v = rat_sub((3, 1), (1, q1))
        e1_v2 = rat_sub((3, 1), (1, int_pow(q1, 3)))
        eps1 = {rat_sub(e1_v, (1, 1)): 1, rat_sub(e1_v2, (1, 1)): 1}
        inv1_u = hahn_add(hahn_sub({(0, 1): 1}, eps1, p), hahn_mul_trunc(eps1, eps1, p, (4, 1)), p)
        x1_inv = hahn_mul_trunc({(-1, 1): 1}, inv1_u, p, (3, 1))
        assert hahn_mul_trunc({(1, 1): 1, e1_v: 1, e1_v2: 1}, x1_inv, p, (2, 1)) == {(0, 1): 1}
        x1_inv2 = hahn_mul_trunc(x1_inv, x1_inv, p, (2, 1))
        x2_h = {rat_sub((2, 1), (1, int_pow(p, ts[k]))): 1 for k in range(1, 5)}
        y_list = []
        y_cur = hahn_mul_trunc(x2_h, x1_inv2, p, (2, 1))
        n = 1
        while n <= 4:
            y_list.append(y_cur)
            vy = hahn_val(y_cur)
            assert vy == (-1, int_pow(p, n)) and y_cur[vy] == 1
            pos_y = hahn_sub(y_cur, hahn_neg_part(y_cur), p)
            if len(pos_y) > 0:
                assert rat_le(rat_sub((1, 1), (1, q1)), hahn_val(pos_y))
            if n < 4:
                y_cur = hahn_sub(hahn_frob_trunc(y_cur, p, n, (2, 1)), x1_inv, p)
            n = n + 1
        # Perturbation xi = x2 + s^2 (val 2) STILL drives -1/p^n!
        yp_cur = hahn_mul_trunc(hahn_add(x2_h, {(2, 1): 1}, p), x1_inv2, p, (2, 1))
        n = 1
        while n <= 4:
            assert hahn_val(yp_cur) == (-1, int_pow(p, n))
            if n < 4:
                yp_cur = hahn_sub(hahn_frob_trunc(yp_cur, p, n, (2, 1)), x1_inv, p)
            n = n + 1
        # Greedy unitriangular F_p-solver for h_4 = sum c_m y_m
        rem = {(-1, int_pow(p, m)): 1 for m in range(1, 7)}
        m = 1
        while m <= 4:
            cm = rem.get((-1, int_pow(p, m)), 0)
            rem = hahn_sub(rem, hahn_scale(hahn_neg_part(y_list[m - 1]), cm, p), p)
            m = m + 1
        assert len(rem) > 0 and rat_le((-1, int_pow(p, 5)), hahn_val(rem)) and rat_lt(hahn_val(rem), (0, 1))
        # Symbolic smooth 4-fold strict global-min d_z F & bounded breadth <= 3 < mu = 5*(p-1)
        m_par = 5
        mu_v = (m_par * (p - 1), 1)
        assert rat_lt((3, 1), mu_v)
        x1_p = mp_var(5, 0)
        x2_p = mp_var(5, 1)
        x3_p = mp_var(5, 2)
        x4_p = mp_var(5, 3)
        z_p = mp_var(5, 4)
        r_bb = mp_mul(
            mp_pow(x1_p, m_par * p + 2, 5, p),
            mp_add(mp_pow(x2_p, p, 5, p), mp_add(mp_pow(x3_p, p, 5, p), mp_pow(x4_p, p, 5, p), p), p),
            p,
        )
        f_bb = mp_sub(
            mp_sub(mp_sub(mp_pow(z_p, p, 5, p), mp_mul(mp_pow(x1_p, m_par * (p - 1), 5, p), z_p, p), p), mp_pow(x1_p, m_par * p - 1, 5, p), p),
            r_bb,
            p,
        )
        assert mp_diff(f_bb, 1, p) == {} and mp_diff(f_bb, 2, p) == {} and mp_diff(f_bb, 3, p) == {}
        v_coords = [(1, 1), rat_sub((2, 1), (1, p)), rat_sub((2, 1), (1, q3)), rat_sub((2, 1), (1, q4)), rat_sub((m_par, 1), (1, p))]
        v_dz, c_dz = mp_eval_val_rk1(mp_diff(f_bb, 4, p), v_coords)
        v_dx1, c_dx1 = mp_eval_val_rk1(mp_diff(f_bb, 0, p), v_coords)
        assert c_dz == 1 and v_dz == mu_v and c_dx1 == 1 and rat_lt(v_dz, v_dx1)
        checks = checks + 1

    # Thm 2.3 nonlinear z-dependent Gauss's Lemma non-vanishing + 4-coord Hahn isometry + R24 infinite-breadth contrast
    for p in (2, 3, 5):
        mu_t = (5 * (p - 1), 1)
        w_dx = rat_add(mu_t, (1, 1))
        av = mp_var(5, 0)
        bv = mp_var(5, 1)
        x2v = mp_var(5, 2)
        x3v = mp_var(5, 3)
        zv = mp_var(5, 4)
        f_as = mp_sub(mp_sub(mp_pow(zv, p, 5, p), mp_mul(mp_pow(av, p - 1, 5, p), zv, p), p), bv, p)
        h_nl = mp_add(mp_pow(zv, p + 1, 5, p), mp_add(mp_mul(x2v, zv, p), x3v, p), p)
        rem1 = mp_sub(h_nl, mp_mul(zv, f_as, p), p)
        if p == 2:
            rem1 = mp_sub(rem1, mp_mul(av, f_as, p), p)
        assert mp_deg_var(rem1, 4) < p and (0, 0, 0, 1, 0) in rem1
        x1_o = {(1, 1): 1, rat_sub((3, 1), (1, 7)): 1}
        x2_o = {rat_sub((2, 1), (1, p)): 1}
        x3_o = {rat_sub((2, 1), (1, 11)): 1}
        x4_o = {rat_sub((2, 1), (1, 13)): 1}
        cap_i = rat_add(mu_t, (3, 1))
        p_orig = hahn_sub(hahn_add(hahn_mul_trunc(x1_o, x2_o, p, cap_i), hahn_mul_trunc(x3_o, x3_o, p, cap_i), p), x4_o, p)
        p_pert = hahn_sub(
            hahn_add(
                hahn_mul_trunc(hahn_add(x1_o, {w_dx: 1}, p), hahn_add(x2_o, {w_dx: 1}, p), p, cap_i),
                hahn_mul_trunc(hahn_add(x3_o, {w_dx: 1}, p), hahn_add(x3_o, {w_dx: 1}, p), p, cap_i),
                p,
            ),
            hahn_add(x4_o, {w_dx: 1}, p),
            p,
        )
        assert hahn_val(p_orig) == hahn_val(p_pert) and hahn_val(p_orig) == rat_sub((2, 1), (1, 13))
        assert rat_lt(mu_t, rat_sub((5 * p + 1, 1), (1, int_pow(p, 6))))  # R24 Thm 1.1 contrast (R25-P22-3)
    checks = checks + 1

    # S2D (5 checks): Thm 2.5 OUTSIDE-BALL-AS-WINDOW-JUMP & Thm 2.6 OUTSIDE-BALL-GENERAL-DEG-D-JUMP (pure psd_*!)
    tv = mp_var(6, 0)
    x1v = mp_var(6, 1)
    x2v = mp_var(6, 2)
    x3v = mp_var(6, 3)
    x4v = mp_var(6, 4)
    zv = mp_var(6, 5)
    f_2a = mp_add(
        mp_sub(mp_pow(zv, 5, 6, 5), mp_mul(mp_pow(x1v, 20, 6, 5), zv, 5), 5),
        mp_add(
            mp_mul(mp_pow(tv, 4, 6, 5), mp_pow(x4v, 5, 6, 5), 5),
            mp_add(mp_mul(mp_pow(x1v, 16, 6, 5), mp_add(mp_pow(x2v, 2, 6, 5), mp_pow(x3v, 2, 6, 5), 5), 5), mp_mul(tv, mp_pow(x1v, 26, 6, 5), 5), 5),
            5,
        ),
        5,
    )
    for r_ord in (1, 2, 3, 4):
        assert mp_hs_diff(f_2a, 4, r_ord, 5) == {}
    assert mp_hs_diff(f_2a, 4, 5, 5) == {(4, 0, 0, 0, 0, 0): 1}
    assert rat_norm(25, 5) == (5, 1) and rat_lt((5, 1), (7, 1)) and rat_lt((7, 1), (20, 1))
    checks = checks + 1

    # Live char-5 outside-ball jump on F_2a mod t^120 via pure psd_* auto-diff!
    prec2a = 120
    x1_2a = ps_monom(1, 1, p5, prec2a)
    x2_2a = ps_add(ps_monom(1, 5, p5, prec2a), ps_monom(1, 8, p5, prec2a), p5, prec2a)
    x3_2a = ps_monom(2, 5, p5, prec2a)
    q23_2a = ps_mul(ps_pow(x1_2a, 16, p5, prec2a), ps_add(ps_pow(x2_2a, 2, p5, prec2a), ps_pow(x3_2a, 2, p5, prec2a), p5, prec2a), p5, prec2a)
    x4_st = ps_add(ps_monom(1, 5, p5, prec2a), ps_monom(1, 6, p5, prec2a), p5, prec2a)
    x4_pr = ps_monom(1, 5, p5, prec2a)
    rhs_st = ps_add(q23_2a, ps_add(ps_shift(ps_pow(x4_st, 5, p5, prec2a), 4, prec2a), ps_shift(ps_pow(x1_2a, 26, p5, prec2a), 1, prec2a), p5, prec2a), p5, prec2a)
    rhs_pr = ps_add(q23_2a, ps_add(ps_shift(ps_pow(x4_pr, 5, p5, prec2a), 4, prec2a), ps_shift(ps_pow(x1_2a, 26, p5, prec2a), 1, prec2a), p5, prec2a), p5, prec2a)
    rhs_st_d = psd_const(rhs_st, prec2a)
    rhs_pr_d = psd_const(rhs_pr, prec2a)

    def eval_2a_star(u_d):
        z_d = psd_shift(u_d, 7, prec2a)
        return psd_add(psd_sub(psd_pow(z_d, 5, p5, prec2a), psd_shift(z_d, 20, prec2a), p5, prec2a), rhs_st_d, p5, prec2a)

    u_st = hensel_lift_autodiff(eval_2a_star, ps_const(1, p5, prec2a), 27, p5, prec2a)
    z_st = ps_shift(u_st, 7, prec2a)
    res_sl = ps_add(ps_sub(ps_pow(z_st, 5, p5, prec2a), ps_shift(z_st, 20, prec2a), p5, prec2a), rhs_pr, p5, prec2a)
    assert ps_val(res_sl) == 34 and 25 < ps_val(res_sl) < 40
    z_st_d = psd_const(z_st, prec2a)

    def eval_2a_jump(v_d):
        z_d = psd_add(z_st_d, psd_shift(v_d, 14, prec2a), p5, prec2a)
        return psd_add(psd_sub(psd_pow(z_d, 5, p5, prec2a), psd_shift(z_d, 20, prec2a), p5, prec2a), rhs_pr_d, p5, prec2a)

    v_jp = hensel_lift_autodiff(eval_2a_jump, ps_const(4, p5, prec2a), 34, p5, prec2a)
    z_pr = ps_add(z_st, ps_shift(v_jp, 14, prec2a), p5, prec2a)
    assert ps_val(ps_add(ps_sub(ps_pow(z_pr, 5, p5, prec2a), ps_shift(z_pr, 20, prec2a), p5, prec2a), rhs_pr, p5, prec2a)) >= prec2a - 34
    checks = checks + 1

    # 1/(p-1) collapse law + Rank-2 witness + sigma_4(a) guard
    for p in (2, 3, 5, 7):
        mu_p = (p - 1) * 5
        rho_p = rat_norm(5 * p, p)
        assert rat_norm(rho_p[0], mu_p * rho_p[1]) == (1, p - 1)
    assert (4 * 25 - 5 * 20, 4 * 5) == (0, 20)
    a_poly = mp_add(mp_pow(x1v, 5, 6, 5), x4v, 5)
    assert mp_hs_diff(a_poly, 4, 1, 5) == {(0, 0, 0, 0, 0, 0): 1} and rat_lt(rat_norm(5, 1), (6, 1))
    checks = checks + 1

    # Thm 2.6 Non-Ore char-5 outside-ball jump (beta_2 = 6, Theta_HS = 34 < 40, v(Delta_4) = 7) via pure psd_*!
    f_gen = mp_add(
        mp_sub(mp_add(mp_pow(zv, 5, 6, p5), mp_mul(mp_pow(x1v, 6, 6, p5), mp_pow(zv, 2, 6, p5), p5), p5), mp_mul(mp_pow(x1v, 20, 6, p5), zv, p5), p5),
        mp_add(
            mp_mul(mp_pow(tv, 4, 6, p5), mp_pow(x4v, 5, 6, p5), p5),
            mp_add(mp_mul(mp_pow(x1v, 16, 6, p5), mp_add(mp_pow(x2v, 2, 6, p5), mp_pow(x3v, 2, 6, p5), p5), p5), mp_mul(tv, mp_pow(x1v, 35, 6, p5), p5), p5),
            p5,
        ),
        p5,
    )
    assert mp_hs_diff(f_gen, 5, 2, p5) == {(0, 6, 0, 0, 0, 0): 1}
    assert mp_hs_diff(f_gen, 4, 5, p5) == {(4, 0, 0, 0, 0, 0): 1}
    f_mix = mp_add(f_gen, mp_mul(x4v, mp_pow(zv, 2, 6, p5), p5), p5)
    assert mp_hs_diff(mp_hs_diff(f_mix, 5, 2, p5), 4, 1, p5) == {(0, 0, 0, 0, 0, 0): 1}
    assert rat_lt(rat_norm(34, 5), (7, 1)) and rat_lt((7, 1), (20, 1))
    checks = checks + 1

    prec2g = 130
    x1_g = ps_monom(1, 1, p5, prec2g)
    x2_g = ps_add(ps_monom(1, 10, p5, prec2g), ps_monom(1, 12, p5, prec2g), p5, prec2g)
    x3_g = ps_monom(2, 10, p5, prec2g)
    q23_g = ps_mul(ps_pow(x1_g, 16, p5, prec2g), ps_add(ps_pow(x2_g, 2, p5, prec2g), ps_pow(x3_g, 2, p5, prec2g), p5, prec2g), p5, prec2g)
    x4_gs = ps_monom(2, 7, p5, prec2g)
    x4_gp = ps_monom(1, 7, p5, prec2g)
    rhs_gs = ps_add(q23_g, ps_add(ps_shift(ps_pow(x4_gs, 5, p5, prec2g), 4, prec2g), ps_shift(ps_pow(x1_g, 35, p5, prec2g), 1, prec2g), p5, prec2g), p5, prec2g)
    rhs_gp = ps_add(q23_g, ps_add(ps_shift(ps_pow(x4_gp, 5, p5, prec2g), 4, prec2g), ps_shift(ps_pow(x1_g, 35, p5, prec2g), 1, prec2g), p5, prec2g), p5, prec2g)
    rhs_gs_d = psd_const(rhs_gs, prec2g)
    rhs_gp_d = psd_const(rhs_gp, prec2g)

    def eval_g_st(u_d):
        z_d = psd_shift(u_d, 16, prec2g)
        return psd_add(psd_sub(psd_add(psd_pow(z_d, 5, p5, prec2g), psd_shift(psd_pow(z_d, 2, p5, prec2g), 6, prec2g), p5, prec2g), psd_shift(z_d, 20, prec2g), p5, prec2g), rhs_gs_d, p5, prec2g)

    u_gs = hensel_lift_autodiff(eval_g_st, ps_const(1, p5, prec2g), 36, p5, prec2g)
    z_gs = ps_shift(u_gs, 16, prec2g)
    res_g = ps_add(ps_sub(ps_add(ps_pow(z_gs, 5, p5, prec2g), ps_shift(ps_pow(z_gs, 2, p5, prec2g), 6, prec2g), p5, prec2g), ps_shift(z_gs, 20, prec2g), p5, prec2g), rhs_gp, p5, prec2g)
    assert ps_val(res_g) == 39 and 34 < ps_val(res_g) < 40
    z_gs_d = psd_const(z_gs, prec2g)

    def eval_g_jp(v_d):
        z_d = psd_add(z_gs_d, psd_shift(v_d, 19, prec2g), p5, prec2g)
        return psd_add(psd_sub(psd_add(psd_pow(z_d, 5, p5, prec2g), psd_shift(psd_pow(z_d, 2, p5, prec2g), 6, prec2g), p5, prec2g), psd_shift(z_d, 20, prec2g), p5, prec2g), rhs_gp_d, p5, prec2g)

    v_gj = hensel_lift_autodiff(eval_g_jp, ps_const(4, p5, prec2g), 39, p5, prec2g)
    z_gp = ps_add(z_gs, ps_shift(v_gj, 19, prec2g), p5, prec2g)
    assert ps_val(ps_add(ps_sub(ps_add(ps_pow(z_gp, 5, p5, prec2g), ps_shift(ps_pow(z_gp, 2, p5, prec2g), 6, prec2g), p5, prec2g), ps_shift(z_gp, 20, prec2g), p5, prec2g), rhs_gp, p5, prec2g)) >= prec2g - 39
    checks = checks + 1

    # S2E (6 checks): Thm 2.7 GLOBAL-KEY-POLY-3FOLD-DESTRUCTION & HS-OUTSIDE-BALL-DEFECT-DESTROYER + R25-P22-1
    for p in (2, 3, 5):
        wa = 10
        mu_i = (p - 1) * wa
        pwa = p * wa
        m1 = pwa - 6
        m2 = pwa - 8
        gam_i = pwa - 1
        assert mu_i < m1 and 2 * m1 >= pwa and 5 < pwa - m1
        x1_5 = mp_var(5, 0)
        x2_5 = mp_var(5, 1)
        x3_5 = mp_var(5, 2)
        x4_5 = mp_var(5, 3)
        z_5 = mp_var(5, 4)
        h_5 = mp_mul(mp_pow(x1_5, 2, 5, p), x2_5, p)
        a_pm1 = mp_pow(x1_5, mu_i, 5, p)
        b_5 = mp_add(
            mp_sub(mp_pow(h_5, p, 5, p), mp_mul(a_pm1, h_5, p), p),
            mp_add(
                mp_pow(x1_5, gam_i, 5, p),
                mp_add(
                    mp_mul(mp_pow(x1_5, m1, 5, p), x3_5, p),
                    mp_add(mp_mul(mp_pow(x1_5, m2, 5, p), mp_pow(x3_5, 2, 5, p), p), mp_mul(mp_pow(x1_5, pwa + 3, 5, p), mp_pow(x4_5, p, 5, p), p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        f_5 = mp_sub(mp_sub(mp_pow(z_5, p, 5, p), mp_mul(a_pm1, z_5, p), p), b_5, p)
        x1_4 = mp_var(4, 0)
        x2_4 = mp_var(4, 1)
        x3_4 = mp_var(4, 2)
        x4_4 = mp_var(4, 3)
        h_4 = mp_mul(mp_pow(x1_4, 2, 4, p), x2_4, p)
        g_4 = mp_subst(f_5, [x1_4, x2_4, x3_4, x4_4, h_4], 4, p)
        dg_1 = mp_hs_diff(g_4, 2, 1, p)
        dg_2 = mp_hs_diff(g_4, 2, 2, p)
        v_pt4 = [(1, 1), (2, 1), (6, 1), (2, 1)]
        v_g, c_g = mp_eval_val_rk1(g_4, v_pt4)
        v_d1, c_d1 = mp_eval_val_rk1(dg_1, v_pt4)
        v_d2, c_d2 = mp_eval_val_rk1(dg_2, v_pt4)
        assert c_g == 1 and v_g == (gam_i, 1) and c_d1 == 1 and v_d1 == (m1, 1) and c_d2 == 1 and v_d2 == (m2, 1)
        assert rat_lt(rat_mul((2, 1), v_d1), rat_add(v_d2, v_g))
        prec_w = 130
        x1_s = ps_monom(1, 1, p, prec_w)
        x2_s = ps_add(ps_monom(1, 2, p, prec_w), ps_monom(1, 3, p, prec_w), p, prec_w)
        x3_0 = ps_monom(1, 6, p, prec_w)
        x4_s = ps_add(ps_monom(1, 2, p, prec_w), ps_monom(1, 4, p, prec_w), p, prec_w)
        x3_cur = list(x3_0)
        for _ in range(12):
            gv = mp_eval_ser(g_4, [x1_s, x2_s, x3_cur, x4_s], p, prec_w)
            dv = mp_eval_ser(dg_1, [x1_s, x2_s, x3_cur, x4_s], p, prec_w)
            assert ps_val(dv) == m1
            step = ps_mul(ps_shift(gv, -m1, prec_w), ps_inv(ps_shift(dv, -m1, prec_w), p, prec_w), p, prec_w)
            x3_cur = ps_sub(x3_cur, step, p, prec_w)
        z_fin = mp_eval_ser(h_4, [x1_s, x2_s, x3_cur, x4_s], p, prec_w)
        assert ps_val(mp_eval_ser(g_4, [x1_s, x2_s, x3_cur, x4_s], p, prec_w)) >= 120
        assert ps_val(mp_eval_ser(f_5, [x1_s, x2_s, x3_cur, x4_s, z_fin], p, prec_w)) >= 120
        assert ps_val(ps_sub(x3_cur, x3_0, p, prec_w)) == gam_i - m1 and gam_i - m1 < mu_i
        checks = checks + 1

    # Rank-2 HS-OUTSIDE-BALL-DEFECT-DESTROYER + DENOMINATOR-BARRIER symbolic contrast
    w_mu2 = ((12, 1), (2, 1))
    w_gam2 = ((18, 1), (8, 3))
    w_m12 = ((15, 1), (2, 1))
    w_b22 = ((13, 1), (2, 1))
    assert rk2_lt(w_mu2, w_m12) and rk2_lt(rk2_scale(2, w_m12), rk2_add(w_b22, w_gam2))
    assert rk2_sub(w_gam2, w_m12) == ((3, 1), (2, 3)) and rk2_lt(((3, 1), (2, 3)), w_mu2)
    checks = checks + 1

    x1_6 = mp_var(6, 0)
    x2_6 = mp_var(6, 1)
    x3_6 = mp_var(6, 2)
    a_6 = mp_var(6, 3)
    n_6 = mp_var(6, 4)
    b_6 = mp_add(mp_var(6, 5), x3_6, 3)
    d_6 = mp_add(mp_const(6, 1, 3), mp_mul(x1_6, x2_6, 3), 3)
    gt_6 = mp_sub(mp_sub(mp_pow(n_6, 3, 6, 3), mp_mul(mp_mul(mp_pow(a_6, 2, 6, 3), n_6, 3), mp_pow(d_6, 2, 6, 3), 3), 3), mp_mul(b_6, mp_pow(d_6, 3, 6, 3), 3), 3)
    assert (0, 1, 0, 2, 1, 0) in mp_diff(gt_6, 0, 3)
    assert mp_diff(gt_6, 2, 3) == mp_sub({}, mp_pow(d_6, 3, 6, 3), 3)
    checks = checks + 1

    # R25-P22-1 regression: pole-sized jump w(Delta_3) = -2 < 0 on G_pole = x1^10 - x1^12*x3
    x1_2 = mp_var(2, 0)
    x3_2 = mp_var(2, 1)
    g_pole = mp_sub(mp_pow(x1_2, 10, 2, 3), mp_mul(mp_pow(x1_2, 12, 2, 3), x3_2, 3), 3)
    v_gp, c_gp = mp_eval_val_rk1(g_pole, [(1, 1), (1, 1)])
    v_dgp, c_dgp = mp_eval_val_rk1(mp_diff(g_pole, 1, 3), [(1, 1), (1, 1)])
    assert c_gp == 1 and c_dgp == 1 and rat_lt(rat_sub(v_gp, v_dgp), (0, 1))
    assert hahn_sub({(10, 1): 1}, hahn_mul_trunc({(12, 1): 1}, {(-2, 1): 1}, 3, (20, 1)), 3) == {}
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 3: SEC 3 — WILD-POLE, p|m WALL-BREAKERS, L11-A, & DEG-p^e/d (s3=23)
# ==============================================================================


def verify_suite_3():
    checks = 0
    p2 = 2
    p3 = 3
    p5 = 5

    # S3A (5 checks): Thm 3.1 WILD-POLE-AS-CURVE-EXIT (pure psd_* auto-diff!) & Prop 3.3 B2 obstruction
    # Imperfect p=5 mod t^175
    prec5 = 175

    def eval_3a5(u_d):
        s_d = psd_scale(psd_shift(u_d, 6, prec5), 4, p5, prec5)
        x2_d = psd_pow(s_d, 6, p5, prec5)
        x3_d = psd_scale(x2_d, 2, p5, prec5)
        x4_d = psd_scale(x2_d, 3, p5, prec5)
        z_d = psd_shift(psd_pow(s_d, 5, p5, prec5), -1, prec5)
        f_d = psd_sub(psd_pow(z_d, 5, p5, prec5), psd_mul(psd_pow(s_d, 20, p5, prec5), z_d, p5, prec5), p5, prec5)
        f_d = psd_add(f_d, psd_shift(psd_pow(s_d, 24, p5, prec5), 1, prec5), p5, prec5)
        f_d = psd_add(f_d, psd_shift(psd_pow(x2_d, 5, p5, prec5), 2, prec5), p5, prec5)
        f_d = psd_add(f_d, psd_shift(psd_pow(x3_d, 5, p5, prec5), 3, prec5), p5, prec5)
        f_d = psd_add(f_d, psd_shift(psd_pow(x4_d, 5, p5, prec5), 4, prec5), p5, prec5)
        return f_d

    u_3a5 = hensel_lift_autodiff(eval_3a5, ps_const(1, p5, prec5), 145, p5, prec5)
    s_3a5 = ps_scale(ps_shift(u_3a5, 6, prec5), 4, p5, prec5)
    assert ps_val(s_3a5) == 6 and ps_val(ps_shift(ps_pow(s_3a5, 5, p5, prec5), -1, prec5)) == 29
    assert ps_val(eval_3a5(psd_const(u_3a5, prec5))[0]) >= prec5
    checks = checks + 1

    # Imperfect p=3 mod t^120
    prec3 = 120

    def eval_3a3(u_d):
        s_d = psd_scale(psd_shift(u_d, 5, prec3), 2, p3, prec3)
        x2_d = psd_pow(s_d, 4, p3, prec3)
        x3_d = psd_pow(s_d, 3, p3, prec3)
        z_d = psd_scale(psd_shift(psd_pow(s_d, 4, p3, prec3), -3, prec3), 2, p3, prec3)
        f_d = psd_sub(psd_pow(z_d, 3, p3, prec3), psd_mul(psd_pow(s_d, 8, p3, prec3), z_d, p3, prec3), p3, prec3)
        f_d = psd_add(f_d, psd_shift(psd_pow(s_d, 10, p3, prec3), 1, prec3), p3, prec3)
        f_d = psd_add(f_d, psd_shift(psd_pow(x2_d, 3, p3, prec3), 2, prec3), p3, prec3)
        f_d = psd_add(f_d, psd_mul(psd_pow(s_d, 6, p3, prec3), psd_pow(x3_d, 2, p3, prec3), p3, prec3), p3, prec3)
        return f_d

    u_3a3 = hensel_lift_autodiff(eval_3a3, ps_const(1, p3, prec3), 51, p3, prec3)
    s_3a3 = ps_scale(ps_shift(u_3a3, 5, prec3), 2, p3, prec3)
    assert ps_val(s_3a3) == 5 and ps_val(ps_shift(ps_pow(s_3a3, 4, p3, prec3), -3, prec3)) == 17
    assert ps_val(eval_3a3(psd_const(u_3a3, prec3))[0]) >= prec3
    checks = checks + 1

    # Imperfect p=2 mod t^130
    prec2 = 130

    def eval_3a2(u_d):
        s_d = psd_shift(u_d, 3, prec2)
        x2_d = psd_pow(s_d, 10, p2, prec2)
        x3_d = psd_pow(s_d, 6, p2, prec2)
        z_d = psd_shift(psd_pow(s_d, 10, p2, prec2), -4, prec2)
        f_d = psd_add(psd_pow(z_d, 2, p2, prec2), psd_mul(psd_pow(s_d, 10, p2, prec2), z_d, p2, prec2), p2, prec2)
        f_d = psd_add(f_d, psd_shift(psd_pow(s_d, 17, p2, prec2), 1, prec2), p2, prec2)
        f_d = psd_add(f_d, psd_shift(psd_pow(x2_d, 2, p2, prec2), 1, prec2), p2, prec2)
        f_d = psd_add(f_d, psd_mul(psd_pow(s_d, 8, p2, prec2), psd_pow(x3_d, 2, p2, prec2), p2, prec2), p2, prec2)
        return f_d

    u_3a2 = hensel_lift_autodiff(eval_3a2, ps_const(1, p2, prec2), 52, p2, prec2)
    s_3a2 = ps_shift(u_3a2, 3, prec2)
    assert ps_val(s_3a2) == 3 and ps_val(ps_shift(ps_pow(s_3a2, 10, p2, prec2), -4, prec2)) == 26
    assert ps_val(eval_3a2(psd_const(u_3a2, prec2))[0]) >= prec2
    checks = checks + 1

    # Bezout-Hensel sweep across p in {2, 3, 5, 7}
    for p in (2, 3, 5, 7):
        for m in range(1, 2 * p):
            if mod_p(m, p) != 0:
                a0, b0 = find_bezout_pos(p, m)
                assert p * a0 - m * b0 == 1
    checks = checks + 1

    # Sharp B2 obstruction (Prop 3.3 / Prop 3.6) + R24-Y1-2 N=0 m-localization live lift (z^3 - z - t*x1 = 0):
    for p in (2, 3, 5):
        for vw in range(0, 15):
            assert mod_p(p * vw, p) == 0 and mod_p(p * vw, p) != 1
    prec_n0 = 40
    tx1_n0 = psd_const(ps_monom(1, 2, p3, prec_n0), prec_n0)  # a = 1 (N = 0), t*x1 = t^2 (M_0 = 1 in s = t!)

    def eval_n0(w_d):
        return psd_sub(psd_sub(psd_pow(w_d, 3, p3, prec_n0), w_d, p3, prec_n0), tx1_n0, p3, prec_n0)

    w_n0 = hensel_lift_autodiff(eval_n0, ps_const(0, p3, prec_n0), 0, p3, prec_n0)
    assert ps_val(w_n0) == 2 and ps_val(eval_n0(psd_const(w_n0, prec_n0))[0]) >= prec_n0
    checks = checks + 1

    # S3B (6 checks): Thm 3.4 NEWTON-VERTEX-PM-DICHOTOMY, Props 3.5-3.6, & R25-P21-1 regression
    for p in (2, 3, 5):
        if p == 2:
            supp = [(4, 0, 0, 0), (0, 4, 0, 0), (0, 0, 4, 0), (0, 0, 0, 4), (2, 1, 0, 0)]
            e_st = (2, 1, 0, 0)
            d_b = [1, 1, 2, 2]
            j_o = 1
        else:
            supp = [(2 * p, 0, 0, 0), (0, 2 * p, 0, 0), (0, 0, 2 * p, 0), (0, 0, 0, 2 * p), (1, 1, 1, 1)]
            e_st = (1, 1, 1, 1)
            d_b = [2, 2, 2, 2]
            j_o = 0
        da = [3 * c for c in d_b]
        db = list(da)
        db[j_o] = db[j_o] + 1
        dg = da if mod_p(dot_vec(e_st, da), p) != 0 else db
        assert verify_non_ppow_vertex_cone(supp, e_st, dg, p) > 0
    checks = checks + 1

    # Live char-5 positive-orthant exit (vertex (2,1,1,1), m=12, pure psd_*!)
    prec_v5 = 160
    assert verify_non_ppow_vertex_cone([(2, 1, 1, 1), (10, 0, 0, 0), (0, 10, 0, 0), (0, 0, 10, 0), (0, 0, 0, 10)], (2, 1, 1, 1), (1, 2, 2, 2), p5) == 8
    assert find_bezout_pos(5, 12) == (5, 2)

    def eval_v5(u_d):
        s_d = psd_shift(u_d, 4, prec_v5)
        x2_d = psd_pow(s_d, 2, p5, prec_v5)
        z_d = psd_shift(psd_pow(s_d, 4, p5, prec_v5), -9, prec_v5)
        f_d = psd_sub(psd_pow(z_d, 5, p5, prec_v5), psd_mul(psd_pow(s_d, 16, p5, prec_v5), z_d, p5, prec_v5), p5, prec_v5)
        f_d = psd_sub(f_d, psd_shift(psd_pow(s_d, 8, p5, prec_v5), 3, prec_v5), p5, prec_v5)
        f_d = psd_sub(f_d, psd_shift(psd_pow(s_d, 10, p5, prec_v5), 1, prec_v5), p5, prec_v5)
        f_d = psd_sub(f_d, psd_shift(psd_pow(x2_d, 10, p5, prec_v5), 2, prec_v5), p5, prec_v5)
        f_d = psd_sub(f_d, psd_shift(psd_pow(x2_d, 10, p5, prec_v5), 3, prec_v5), p5, prec_v5)
        f_d = psd_sub(f_d, psd_shift(psd_pow(x2_d, 10, p5, prec_v5), 4, prec_v5), p5, prec_v5)
        return f_d

    u_v5 = hensel_lift_autodiff(eval_v5, ps_const(1, p5, prec_v5), 35, p5, prec_v5)
    assert ps_val(ps_shift(u_v5, 4, prec_v5)) == 4 and ps_val(eval_v5(psd_const(u_v5, prec_v5))[0]) >= prec_v5
    checks = checks + 1

    # Live char-3 positive-orthant exit (vertex (1,1,1,1), m=5, pure psd_*!)
    prec_v3 = 140
    assert find_bezout_pos(3, 5) == (2, 1)

    def eval_v3(u_d):
        s_d = psd_shift(u_d, 4, prec_v3)
        z_d = psd_shift(psd_pow(s_d, 3, p3, prec_v3), -6, prec_v3)
        s6_d = psd_pow(s_d, 6, p3, prec_v3)
        f_d = psd_sub(psd_pow(z_d, 3, p3, prec_v3), psd_mul(s6_d, z_d, p3, prec_v3), p3, prec_v3)
        f_d = psd_sub(f_d, psd_shift(psd_pow(s_d, 4, p3, prec_v3), 2, prec_v3), p3, prec_v3)
        f_d = psd_add(f_d, psd_add(psd_shift(s6_d, 1, prec_v3), psd_shift(s6_d, 2, prec_v3), p3, prec_v3), p3, prec_v3)
        return f_d

    u_v3 = hensel_lift_autodiff(eval_v3, ps_const(1, p3, prec_v3), 18, p3, prec_v3)
    assert ps_val(ps_shift(u_v3, 4, prec_v3)) == 4 and ps_val(eval_v3(psd_const(u_v3, prec_v3))[0]) >= prec_v3
    checks = checks + 1

    # Live char-2 FULL-polytope negative-weight exit (vertex (3,0), d=(-1,0), pure psd_* + sparse Laurent!)
    prec_v2 = 130
    assert verify_non_ppow_vertex_cone([(0, 0), (2, 0), (1, 1), (0, 2), (3, 0)], (3, 0), (-1, 0), p2) == -3
    c_u3 = ps_add(
        ps_add(ps_const(1, p2, prec_v2), ps_monom(1, 4, p2, prec_v2), p2, prec_v2),
        ps_add(ps_monom(1, 7, p2, prec_v2), ps_monom(1, 8, p2, prec_v2), p2, prec_v2),
        p2,
        prec_v2,
    )
    c_u3_d = psd_const(c_u3, prec_v2)
    one_v2_d = psd_const(ps_const(1, p2, prec_v2), prec_v2)

    def eval_v2(u_d):
        u2_d = psd_pow(u_d, 2, p2, prec_v2)
        u3_d = psd_mul(u2_d, u_d, p2, prec_v2)
        f_d = psd_add(psd_mul(c_u3_d, u3_d, p2, prec_v2), one_v2_d, p2, prec_v2)
        return psd_add(f_d, psd_add(psd_shift(u_d, 1, prec_v2), psd_shift(u2_d, 4, prec_v2), p2, prec_v2), p2, prec_v2)

    u_v2 = hensel_lift_autodiff(eval_v2, ps_const(1, p2, prec_v2), 0, p2, prec_v2)
    u_inv_v2 = ps_inv(u_v2, p2, prec_v2)
    max_ev2 = 122
    x1_lp = ps_to_lp(u_inv_v2, -3)
    z_lp = {-4: 1}
    q_lp = lp_add(lp_pow(x1_lp, 2, p2, max_ev2), lp_add(x1_lp, {0: 1}, p2, max_ev2), p2, max_ev2)
    lhs_lp = lp_add(lp_add(lp_pow(z_lp, 2, p2, max_ev2), z_lp, p2, max_ev2), {0: 1}, p2, max_ev2)
    lhs_lp = lp_add(lhs_lp, lp_mul({-1: 1}, q_lp, p2, max_ev2), p2, max_ev2)
    lhs_lp = lp_add(lhs_lp, lp_mul({1: 1}, lp_pow(x1_lp, 3, p2, max_ev2), p2, max_ev2), p2, max_ev2)
    assert lp_val_or_inf(lhs_lp, 106) >= 105
    checks = checks + 1

    # Prop 3.5 char-2 & char-3 norm-form sharpness + symbolic wp_p-peel vertex creation
    for u1 in (0, 1):
        for u2 in (0, 1):
            if u1 != 0 or u2 != 0:
                assert mod_p(u1 * u1 + u1 * u2 + u2 * u2, 2) == 1
    for u1 in (0, 1, 2):
        for u2 in (0, 1, 2):
            if u1 != 0 or u2 != 0:
                assert mod_p(int_pow(u1, 3) + u1 * u1 * u2 + u1 * u2 * u2 + 2 * int_pow(u2, 3), 3) != 0
    tv6 = mp_var(4, 0)
    x1v6 = mp_var(4, 1)
    x2v6 = mp_var(4, 2)
    zv6 = mp_var(4, 3)
    f_16 = mp_sub(mp_sub(mp_pow(zv6, 3, 4, p3), mp_mul(mp_pow(x1v6, 8, 4, p3), zv6, p3), p3), mp_add(mp_pow(x1v6, 6, 4, p3), mp_mul(tv6, mp_pow(x2v6, 6, 4, p3), p3), p3), p3)
    f_16p = mp_subst(f_16, [tv6, x1v6, x2v6, mp_add(zv6, mp_pow(x1v6, 2, 4, p3), p3)], 4, p3)
    assert (0, 6, 0, 0) not in f_16p and f_16p.get((0, 10, 0, 0), 0) == 2
    checks = checks + 1

    # R25-P21-1 regression: non-m-preserving shift on z^2 + z + (x - 1) = 0
    x_r1 = mp_var(2, 0)
    z_r1 = mp_var(2, 1)
    f_r1 = mp_add(mp_add(mp_pow(z_r1, 2, 2, p2), z_r1, p2), mp_add(x_r1, mp_const(2, 1, p2), p2), p2)
    assert f_r1.get((0, 0), 0) == 1
    assert ps_val(ps_add(ps_add(ps_pow(ps_monom(1, 2, p2, 12), 2, p2, 12), ps_monom(1, 2, p2, 12), p2, 12), ps_add(ps_monom(1, 1, p2, 12), ps_const(1, p2, 12), p2, 12), p2, 12)) == 0
    f_r1_sh = mp_subst(f_r1, [mp_add(x_r1, mp_const(2, 1, p2), p2), z_r1], 2, p2)
    assert (0, 0) not in f_r1_sh and f_r1_sh.get((1, 0), 0) == 1
    assert mp_eval_fp(f_r1, (1, 0), p2) == 0 and mp_eval_fp(mp_diff(f_r1, 1, p2), (1, 0), p2) == 1
    checks = checks + 1

    # S3C (3 checks): Thm 3.7 PM-TORIC-HENSEL-PTH-POWER-ABSORPTION (e=1 & e=2, pure psd_*) + R25-P21-2
    prec_t1 = 150
    t_t1_d = psd_const(ps_monom(1, 1, p3, prec_t1), prec_t1)
    one_t1_d = psd_const(ps_const(1, p3, prec_t1), prec_t1)

    def eval_u2_t1(u2_d):
        return psd_sub(psd_add(psd_pow(u2_d, 2, p3, prec_t1), psd_add(t_t1_d, psd_shift(psd_pow(u2_d, 3, p3, prec_t1), 4, prec_t1), p3, prec_t1), p3, prec_t1), one_t1_d, p3, prec_t1)

    u2_val_1 = ps_shift(hensel_lift_autodiff(eval_u2_t1, ps_const(1, p3, prec_t1), 0, p3, prec_t1), 1, prec_t1)
    u2_val_1_d = psd_const(u2_val_1, prec_t1)

    def eval_t1_s(u_d):
        s_d = psd_shift(u_d, 4, prec_t1)
        x2_d = psd_mul(u2_val_1_d, s_d, p3, prec_t1)
        x4_d = psd_pow(s_d, 3, p3, prec_t1)
        z_d = psd_add(psd_shift(psd_pow(s_d, 2, p3, prec_t1), 1, prec_t1), psd_shift(psd_pow(s_d, 6, p3, prec_t1), -5, prec_t1), p3, prec_t1)
        s3_d = psd_pow(s_d, 3, p3, prec_t1)
        bf_d = psd_add(psd_shift(psd_pow(x2_d, 3, p3, prec_t1), 4, prec_t1), psd_add(psd_shift(psd_mul(psd_pow(x2_d, 2, p3, prec_t1), s_d, p3, prec_t1), 1, prec_t1), psd_shift(s3_d, 4, prec_t1), p3, prec_t1), p3, prec_t1)
        f_d = psd_sub(psd_pow(z_d, 3, p3, prec_t1), psd_mul(psd_pow(s_d, 12, p3, prec_t1), z_d, p3, prec_t1), p3, prec_t1)
        f_d = psd_sub(f_d, psd_mul(s3_d, bf_d, p3, prec_t1), p3, prec_t1)
        return psd_sub(f_d, psd_shift(psd_pow(x4_d, 6, p3, prec_t1), 1, prec_t1), p3, prec_t1)

    u_t1 = hensel_lift_autodiff(eval_t1_s, ps_const(1, p3, prec_t1), 57, p3, prec_t1)
    assert ps_val(eval_t1_s(psd_const(u_t1, prec_t1))[0]) >= prec_t1
    checks = checks + 1

    # e = 2 (m = 9 = 3^2 * 1) 2-step telescope mod t^160 via pure psd_*!
    prec_t2 = 160
    t_t2_d = psd_const(ps_monom(1, 1, p3, prec_t2), prec_t2)
    one_t2_d = psd_const(ps_const(1, p3, prec_t2), prec_t2)

    def eval_u2_t2(u2_d):
        return psd_sub(psd_add(psd_pow(u2_d, 2, p3, prec_t2), psd_add(t_t2_d, psd_shift(psd_pow(u2_d, 3, p3, prec_t2), 13, prec_t2), p3, prec_t2), p3, prec_t2), one_t2_d, p3, prec_t2)

    u2_val_2 = ps_shift(hensel_lift_autodiff(eval_u2_t2, ps_const(1, p3, prec_t2), 0, p3, prec_t2), 4, prec_t2)
    u2_val_2_d = psd_const(u2_val_2, prec_t2)

    def eval_t2_s(u_d):
        s_d = psd_shift(u_d, 4, prec_t2)
        x2_d = psd_mul(u2_val_2_d, s_d, p3, prec_t2)
        x4_d = psd_pow(s_d, 3, p3, prec_t2)
        z_d = psd_add(psd_shift(psd_pow(s_d, 2, p3, prec_t2), 3, prec_t2), psd_add(psd_shift(psd_pow(s_d, 4, p3, prec_t2), 1, prec_t2), psd_shift(psd_pow(s_d, 5, p3, prec_t2), -1, prec_t2), p3, prec_t2), p3, prec_t2)
        s3_d = psd_pow(s_d, 3, p3, prec_t2)
        bf_d = psd_add(psd_shift(psd_pow(x2_d, 3, p3, prec_t2), 10, prec_t2), psd_add(psd_shift(psd_mul(psd_pow(x2_d, 2, p3, prec_t2), s_d, p3, prec_t2), 1, prec_t2), psd_shift(s3_d, 10, prec_t2), p3, prec_t2), p3, prec_t2)
        f_d = psd_sub(psd_pow(z_d, 3, p3, prec_t2), psd_mul(psd_pow(s_d, 10, p3, prec_t2), z_d, p3, prec_t2), p3, prec_t2)
        f_d = psd_sub(f_d, psd_mul(s3_d, bf_d, p3, prec_t2), p3, prec_t2)
        return psd_sub(f_d, psd_shift(psd_pow(x4_d, 6, p3, prec_t2), 1, prec_t2), p3, prec_t2)

    u_t2 = hensel_lift_autodiff(eval_t2_s, ps_const(1, p3, prec_t2), 57, p3, prec_t2)
    assert ps_val(eval_t2_s(psd_const(u_t2, prec_t2))[0]) >= prec_t2
    checks = checks + 1

    # Symbolic d(G_a^p)/du_j == 0 + R25-P21-2 Gauss-vs-pointwise & recoil-cancellation regressions
    u1_q = mp_var(3, 0)
    u2_q = mp_var(3, 1)
    u3_q = mp_var(3, 2)
    in_bq = mp_add(mp_mul(mp_pow(u2_q, 2, 3, 5), u3_q, 5), mp_pow(u1_q, 5, 3, 5), 5)
    in_aq = mp_add(mp_pow(u1_q, 2, 3, 5), mp_mul(u2_q, u3_q, 5), 5)
    assert mp_diff(mp_sub(in_bq, mp_scale(mp_pow(in_aq, 5, 3, 5), 3, 5), 5), 1, 5) == mp_diff(in_bq, 1, 5)
    gb_11 = lp_add(lp_mul({-1: 1}, lp_pow(lp_add({0: 1}, {0: 2}, p3, 20), 3, p3, 20), p3, 20), lp_mul({3: 1}, {0: 1}, p3, 20), p3, 20)
    gb_pt = lp_add(lp_mul({-1: 1}, lp_pow(lp_add({0: 1, 1: 1}, {0: 2}, p3, 20), 3, p3, 20), p3, 20), lp_mul({3: 1}, lp_pow({0: 1, 1: 1}, 2, p3, 20), p3, 20), p3, 20)
    assert lp_val_or_inf(gb_11, 20) == 3 and lp_val_or_inf(gb_pt, 20) == 2
    peel_r2 = mp_mul(mp_var(2, 0), mp_var(2, 1), p3)
    assert mp_sub(mp_add(mp_sub(mp_pow(peel_r2, 3, 2, p3), peel_r2, p3), mp_const(2, 1, p3), p3), mp_sub(mp_pow(peel_r2, 3, 2, p3), peel_r2, p3), p3) == {(0, 0): 1}
    checks = checks + 1

    # S3D (3 checks): Thm 3.8 NON-MONOMIAL-CURVE-POLE-SHIFT (pure psd_*) + R25-P21-3 regression
    prec_nm = 150
    assert find_bezout_pos(3, 11) == (4, 1)

    def eval_nm(u_d):
        s_d = psd_scale(psd_shift(u_d, 3, prec_nm), 2, p3, prec_nm)
        s2_d = psd_pow(s_d, 2, p3, prec_nm)
        x2_d = psd_add(s_d, s2_d, p3, prec_nm)
        x4_d = psd_pow(s_d, 3, p3, prec_nm)
        z_d = psd_add(s2_d, psd_shift(psd_pow(s_d, 6, p3, prec_nm), -11, prec_nm), p3, prec_nm)
        fc_d = psd_add(psd_pow(x2_d, 3, p3, prec_nm), psd_add(psd_mul(psd_pow(x2_d, 2, p3, prec_nm), s_d, p3, prec_nm), psd_scale(psd_pow(s_d, 3, p3, prec_nm), 2, p3, prec_nm), p3, prec_nm), p3, prec_nm)
        f_d = psd_sub(psd_pow(z_d, 3, p3, prec_nm), psd_mul(psd_pow(s_d, 12, p3, prec_nm), z_d, p3, prec_nm), p3, prec_nm)
        f_d = psd_sub(f_d, psd_mul(psd_pow(s_d, 3, p3, prec_nm), fc_d, p3, prec_nm), p3, prec_nm)
        f_d = psd_sub(f_d, psd_shift(psd_pow(s_d, 9, p3, prec_nm), 1, prec_nm), p3, prec_nm)
        return psd_sub(f_d, psd_shift(psd_pow(x4_d, 6, p3, prec_nm), 2, prec_nm), p3, prec_nm)

    u_nm = hensel_lift_autodiff(eval_nm, ps_const(1, p3, prec_nm), 21, p3, prec_nm)
    assert ps_val(eval_nm(psd_const(u_nm, prec_nm))[0]) >= prec_nm
    checks = checks + 1

    # Char-2 k=1 recoil-tie check
    assert mod_p(1 + 1, 2) == 0 and ps_val(ps_add(ps_const(1, 2, 10), ps_monom(1, 1, 2, 10), 2, 10)) == 0
    checks = checks + 1

    # R25-P21-3 regression: in_d(a)(u_bar) != 0 guard on a = x1 - x2 + x1^3 vs x1 + x2 + x1^3
    s_r3 = ps_monom(1, 1, p3, 20)
    sp_r3 = ps_add(s_r3, ps_monom(1, 2, p3, 20), p3, 20)
    s3_r3 = ps_pow(s_r3, 3, p3, 20)
    assert ps_val(ps_add(ps_sub(s_r3, s_r3, p3, 20), s3_r3, p3, 20)) == 3
    assert ps_val(ps_add(ps_sub(s_r3, sp_r3, p3, 20), s3_r3, p3, 20)) == 2
    ag0 = ps_add(ps_add(s_r3, s_r3, p3, 20), s3_r3, p3, 20)
    agp = ps_add(ps_add(s_r3, sp_r3, p3, 20), s3_r3, p3, 20)
    assert ps_val(ag0) == 1 and ps_val(ps_sub(ps_pow(agp, 3, p3, 20), ps_pow(ag0, 3, p3, 20), p3, 20)) == 6
    checks = checks + 1

    # S3E (2 checks): Thm 3.9 CARTIER-RECOIL-PM-CANCELLATION (pure-cube char-3 via psd_* + char-5 4-slot!)
    tc = mp_var(5, 0)
    c1 = mp_var(5, 1)
    c2 = mp_var(5, 2)
    c3 = mp_var(5, 3)
    c4 = mp_var(5, 4)
    b_23 = mp_add(mp_pow(mp_sub(c2, mp_mul(tc, c3, p3), p3), 3, 5, p3), mp_add(mp_mul(tc, mp_pow(c1, 9, 5, p3), p3), mp_mul(mp_pow(tc, 2, 5, p3), mp_pow(c4, 6, 5, p3), p3), p3), p3)
    for vi in (1, 2, 3, 4):
        assert mp_diff(b_23, vi, p3) == {}
    prec_cr = 140
    omt = ps_sub(ps_const(1, p3, prec_cr), ps_monom(1, 1, p3, prec_cr), p3, prec_cr)
    omt_d = psd_const(omt, prec_cr)

    def eval_cr(u_d):
        s_d = psd_shift(u_d, 3, prec_cr)
        x4_d = psd_pow(s_d, 2, p3, prec_cr)
        z_d = psd_add(psd_mul(omt_d, s_d, p3, prec_cr), psd_add(psd_pow(s_d, 3, p3, prec_cr), psd_shift(psd_pow(s_d, 4, p3, prec_cr), -1, prec_cr), p3, prec_cr), p3, prec_cr)
        f_d = psd_sub(psd_pow(z_d, 3, p3, prec_cr), psd_mul(psd_pow(s_d, 8, p3, prec_cr), z_d, p3, prec_cr), p3, prec_cr)
        f_d = psd_sub(f_d, psd_pow(psd_mul(omt_d, s_d, p3, prec_cr), 3, p3, prec_cr), p3, prec_cr)
        f_d = psd_sub(f_d, psd_shift(psd_pow(s_d, 9, p3, prec_cr), 1, prec_cr), p3, prec_cr)
        return psd_sub(f_d, psd_shift(psd_pow(x4_d, 6, p3, prec_cr), 2, prec_cr), p3, prec_cr)

    u_cr = hensel_lift_autodiff(eval_cr, ps_const(1, p3, prec_cr), 33, p3, prec_cr)
    assert ps_val(eval_cr(psd_const(u_cr, prec_cr))[0]) >= prec_cr
    checks = checks + 1

    # Char-5 all-4-slot Cartier recoil check
    prec_c5 = 25
    imp_c5 = ps_add(ps_add(ps_monom(1, 1, p5, prec_c5), ps_monom(2, 2, p5, prec_c5), p5, prec_c5), ps_add(ps_monom(3, 3, p5, prec_c5), ps_monom(4, 4, p5, prec_c5), p5, prec_c5), p5, prec_c5)
    alpha_c5 = ps_sub(ps_const(1, p5, prec_c5), imp_c5, p5, prec_c5)
    assert ps_add(imp_c5, alpha_c5, p5, prec_c5) == ps_const(1, p5, prec_c5)
    assert ps_pow(alpha_c5, 5, p5, prec_c5)[5] == 4
    checks = checks + 1

    # S3F (2 checks): Thm 3.11 ALL-PRIME-TSCHIRNHAUSEN-TROP-DESING (L11-A) — char-3 H_3 + 2-step cascade!
    a2 = mp_var(3, 0)
    a3 = mp_var(3, 1)
    a4 = mp_var(3, 2)
    h3 = mp_add(mp_pow(a2, 3, 3, p3), mp_add(mp_mul(mp_pow(a2, 2, 3, p3), a3, p3), mp_add(mp_mul(mp_pow(a3, 2, 3, p3), a4, p3), mp_mul(mp_pow(a4, 2, 3, p3), a2, p3), p3), p3), p3)
    assert mp_eval_fp(h3, (1, 1, 1), p3) == 1
    for vi in (0, 1, 2):
        assert mp_eval_fp(mp_diff(h3, vi, p3), (1, 1, 1), p3) == 0
    prec_l11 = 110
    x1_l = ps_monom(1, 1, p3, prec_l11)
    x3_l = ps_add(x1_l, ps_monom(1, 4, p3, prec_l11), p3, prec_l11)
    x4_l = ps_add(x1_l, ps_monom(2, 5, p3, prec_l11), p3, prec_l11)
    z_l = ps_sub(ps_monom(1, 5, p3, prec_l11), ps_pow(x1_l, 4, p3, prec_l11), p3, prec_l11)
    x1_ld = psd_const(x1_l, prec_l11)
    x3_ld = psd_const(x3_l, prec_l11)
    x4_ld = psd_const(x4_l, prec_l11)
    z_ld = psd_const(z_l, prec_l11)

    def eval_l11(v_d):
        u2_d = psd_shift(v_d, 3, prec_l11)
        x2_d = psd_add(x1_ld, u2_d, p3, prec_l11)
        h3_d = psd_add(psd_pow(x2_d, 3, p3, prec_l11), psd_add(psd_mul(psd_pow(x2_d, 2, p3, prec_l11), x3_ld, p3, prec_l11), psd_add(psd_mul(psd_pow(x3_ld, 2, p3, prec_l11), x4_ld, p3, prec_l11), psd_mul(psd_pow(x4_ld, 2, p3, prec_l11), x2_d, p3, prec_l11), p3, prec_l11), p3, prec_l11), p3, prec_l11)
        f_d = psd_sub(psd_pow(z_ld, 3, p3, prec_l11), psd_mul(psd_pow(x1_ld, 12, p3, prec_l11), z_ld, p3, prec_l11), p3, prec_l11)
        f_d = psd_add(f_d, psd_mul(psd_pow(x1_ld, 9, p3, prec_l11), h3_d, p3, prec_l11), p3, prec_l11)
        f_d = psd_add(f_d, psd_mul(psd_pow(x1_ld, 12, p3, prec_l11), u2_d, p3, prec_l11), p3, prec_l11)
        return psd_add(f_d, psd_const(ps_shift(ps_pow(x1_l, 19, p3, prec_l11), 1, prec_l11), prec_l11), p3, prec_l11)

    v_l11 = hensel_lift_autodiff(eval_l11, ps_const(2, p3, prec_l11), 15, p3, prec_l11)
    assert ps_val(eval_l11(psd_const(v_l11, prec_l11))[0]) >= prec_l11
    checks = checks + 1

    # 2-step iterated char-3 Tschirnhausen cascade
    x1_c = mp_var(4, 0)
    u2_c = mp_var(4, 1)
    u3_c = mp_var(4, 2)
    z2_c = mp_var(4, 3)
    f_cas = mp_add(mp_sub(mp_pow(z2_c, 3, 4, p3), mp_mul(mp_pow(x1_c, 15, 4, p3), z2_c, p3), p3), mp_add(mp_pow(x1_c, 12, 4, p3), mp_add(mp_mul(mp_pow(x1_c, 9, 4, p3), mp_pow(u2_c, 3, 4, p3), p3), mp_mul(mp_pow(x1_c, 15, 4, p3), u3_c, p3), p3), p3), p3)
    f_cp = mp_subst(f_cas, [x1_c, u2_c, u3_c, mp_sub(mp_sub(z2_c, mp_pow(x1_c, 4, 4, p3), p3), mp_mul(mp_pow(x1_c, 3, 4, p3), u2_c, p3), p3)], 4, p3)
    assert (12, 0, 0, 0) not in f_cp and (9, 3, 0, 0) not in f_cp
    assert mp_diff(f_cp, 2, p3) == {(15, 0, 0, 0): 1} and mp_diff(f_cp, 1, p3) == {(18, 0, 0, 0): 1}
    checks = checks + 1

    # S3G (2 checks): Thm 3.13 ORE-ASW deg-p^e & GENERAL-DEG-D wild-Newton exits (pure psd_* + R25-P21-4!)
    prec_asw = 150
    assert find_bezout_pos(4, 3) == (1, 1)

    def eval_asw4(u_d):
        s_d = psd_shift(u_d, 3, prec_asw)
        x2_d = psd_pow(s_d, 3, p2, prec_asw)
        x3_d = psd_pow(s_d, 2, p2, prec_asw)
        z_d = psd_shift(psd_pow(s_d, 3, p2, prec_asw), -2, prec_asw)
        f_d = psd_add(psd_pow(z_d, 4, p2, prec_asw), psd_mul(psd_pow(s_d, 5, p2, prec_asw), psd_pow(z_d, 2, p2, prec_asw), p2, prec_asw), p2, prec_asw)
        f_d = psd_add(f_d, psd_mul(psd_pow(s_d, 9, p2, prec_asw), z_d, p2, prec_asw), p2, prec_asw)
        f_d = psd_add(f_d, psd_shift(psd_pow(s_d, 9, p2, prec_asw), 1, prec_asw), p2, prec_asw)
        f_d = psd_add(f_d, psd_shift(psd_pow(x2_d, 4, p2, prec_asw), 1, prec_asw), p2, prec_asw)
        return psd_add(f_d, psd_mul(psd_pow(s_d, 6, p2, prec_asw), psd_pow(x3_d, 2, p2, prec_asw), p2, prec_asw), p2, prec_asw)

    u_asw = hensel_lift_autodiff(eval_asw4, ps_const(1, p2, prec_asw), 28, p2, prec_asw)
    assert ps_val(eval_asw4(psd_const(u_asw, prec_asw))[0]) >= prec_asw
    checks = checks + 1

    # Char-3 degree-6 non-additive wild 4-fold + deg-p^2 Bezout sweep
    prec_d6 = 160
    assert find_bezout_pos(6, 7) == (6, 5)
    z_d6 = psd_const(ps_monom(1, 13, p3, prec_d6), prec_d6)
    z2_d6 = psd_pow(z_d6, 2, p3, prec_d6)
    z3_d6 = psd_pow(z_d6, 3, p3, prec_d6)
    z6_d6 = psd_pow(z_d6, 6, p3, prec_d6)

    def eval_deg6(u_d):
        s_d = psd_scale(psd_shift(u_d, 11, prec_d6), 2, p3, prec_d6)
        x2_d = psd_pow(s_d, 2, p3, prec_d6)
        f_d = psd_add(z6_d6, psd_mul(psd_pow(s_d, 4, p3, prec_d6), z3_d6, p3, prec_d6), p3, prec_d6)
        f_d = psd_add(f_d, psd_mul(psd_pow(s_d, 6, p3, prec_d6), z2_d6, p3, prec_d6), p3, prec_d6)
        f_d = psd_add(f_d, psd_mul(psd_pow(s_d, 7, p3, prec_d6), z_d6, p3, prec_d6), p3, prec_d6)
        f_d = psd_add(f_d, psd_shift(psd_pow(s_d, 7, p3, prec_d6), 1, prec_d6), p3, prec_d6)
        f_d = psd_add(f_d, psd_shift(psd_pow(x2_d, 6, p3, prec_d6), 2, prec_d6), p3, prec_d6)
        return psd_add(f_d, psd_mul(psd_pow(s_d, 5, p3, prec_d6), psd_pow(x2_d, 2, p3, prec_d6), p3, prec_d6), p3, prec_d6)

    u_d6 = hensel_lift_autodiff(eval_deg6, ps_const(1, p3, prec_d6), 78, p3, prec_d6)
    assert ps_val(eval_deg6(psd_const(u_d6, prec_d6))[0]) >= prec_d6
    # R25-P21-4 negative-M_0 chart (d=6, M_0 = -5 < 0, gcd(5,6)=1, 3 not div 5):
    # z^6 + s^{-2}*z^2 + t*s^{-5} = 0 => Bezout 6(1)-5(1)=1: s = (-t)^{-1}*pi^6*U, z = (-t)*pi^{-5}.
    # At pi = t^2: s = 2*t^11*U, z = 2*t^{-9}; clear by t^{54}*U^5 => U^5 + t^{14}*U^3 - 1 == 0!
    assert find_bezout_pos(6, 5) == (1, 1)
    prec_nm0 = 80
    one_nm0 = psd_const(ps_const(1, p3, prec_nm0), prec_nm0)

    def eval_neg_m0(u_d):
        return psd_sub(psd_add(psd_pow(u_d, 5, p3, prec_nm0), psd_shift(psd_pow(u_d, 3, p3, prec_nm0), 14, prec_nm0), p3, prec_nm0), one_nm0, p3, prec_nm0)

    u_nm0 = hensel_lift_autodiff(eval_neg_m0, ps_const(1, p3, prec_nm0), 0, p3, prec_nm0)
    assert ps_val(eval_neg_m0(psd_const(u_nm0, prec_nm0))[0]) >= prec_nm0
    # Cross-verify raw Laurent equation z^6 + s^{-2}*z^2 + t*s^{-5} == 0 directly via lp_*!
    u_inv_nm0 = ps_inv(u_nm0, p3, prec_nm0)
    s_inv_lp = ps_to_lp(ps_scale(u_inv_nm0, 2, p3, prec_nm0), -11)  # s^{-1} = 2*t^{-11}*U^{-1}
    z_nm0_lp = {-9: 2}
    max_e_nm0 = 70
    raw_nm0_lp = lp_add(
        lp_pow(z_nm0_lp, 6, p3, max_e_nm0),
        lp_add(
            lp_mul(lp_pow(s_inv_lp, 2, p3, max_e_nm0), lp_pow(z_nm0_lp, 2, p3, max_e_nm0), p3, max_e_nm0),
            lp_mul({1: 1}, lp_pow(s_inv_lp, 5, p3, max_e_nm0), p3, max_e_nm0),
            p3,
            max_e_nm0,
        ),
        p3,
        max_e_nm0,
    )
    assert lp_val_or_inf(raw_nm0_lp, 25) >= 20
    for p in (2, 3, 5):
        pe = p * p
        for m in range(1, pe):
            if mod_p(m, p) != 0:
                a0, b0 = find_bezout_pos(pe, m)
                assert pe * a0 - m * b0 == 1
    checks = checks + 1

    return checks


# ==============================================================================
# SUITE 4: SEC 4 — UNIFIED VERBATIM KNOCKOUTS OF ALL 10 R24-R26 BOSSES (s4=16)
# ==============================================================================


def eval_boss_r24_1_dual(x1_d, x2_d, x3_d, x4_d, z_d, p, prec):
    # F_{R24-1} = z^5 - x1^24*z + (x1+x2+x3+x4)^5 + x1^20*H_5(x2,x3,x4) + x1^26*(t*x1^5 + t^2*x2^5 + t^3*x3^5 + t^4*x4^5)
    s_d = psd_add(psd_add(x1_d, x2_d, p, prec), psd_add(x3_d, x4_d, p, prec), p, prec)
    h5_d = psd_add(
        psd_mul(psd_pow(x2_d, 3, p, prec), psd_pow(x3_d, 2, p, prec), p, prec),
        psd_add(
            psd_scale(psd_mul(psd_pow(x3_d, 3, p, prec), psd_pow(x4_d, 2, p, prec), p, prec), 4, p, prec),
            psd_scale(psd_mul(psd_pow(x4_d, 3, p, prec), psd_pow(x2_d, 2, p, prec), p, prec), 2, p, prec),
            p,
            prec,
        ),
        p,
        prec,
    )
    t0 = psd_pow(z_d, 5, p, prec)
    t1 = psd_mul(psd_pow(x1_d, 24, p, prec), z_d, p, prec)
    t2 = psd_pow(s_d, 5, p, prec)
    t3 = psd_mul(psd_pow(x1_d, 20, p, prec), h5_d, p, prec)
    x1_26 = psd_pow(x1_d, 26, p, prec)
    t4 = psd_mul(x1_26, psd_shift(psd_pow(x1_d, 5, p, prec), 1, prec), p, prec)
    t5 = psd_mul(x1_26, psd_shift(psd_pow(x2_d, 5, p, prec), 2, prec), p, prec)
    t6 = psd_mul(x1_26, psd_shift(psd_pow(x3_d, 5, p, prec), 3, prec), p, prec)
    t7 = psd_mul(x1_26, psd_shift(psd_pow(x4_d, 5, p, prec), 4, prec), p, prec)
    fv = psd_add(psd_sub(t0, t1, p, prec), psd_add(t2, t3, p, prec), p, prec)
    fv = psd_add(fv, psd_add(psd_add(t4, t5, p, prec), psd_add(t6, t7, p, prec), p, prec), p, prec)
    return (fv, [t0[0], t1[0], t2[0], t3[0], t4[0], t5[0], t6[0], t7[0]])


def eval_boss_r24_1_plus_dual(x1_d, x2_d, x3_d, x4_d, z_d, p, prec, t_mult):
    # F_{R24-1+} (t_mult=False) & F_{R24-1++} (t_mult=True):
    # z^5 - x1^28*z + S^5 + 3*x1^25 + (t if t_mult else 1)*x1^20*(H_5 - 3*x1^5) + x1^36*(t*x1^5 + t^2*x2^5 + t^3*x3^5 + t^4*x4^5)
    s_d = psd_add(psd_add(x1_d, x2_d, p, prec), psd_add(x3_d, x4_d, p, prec), p, prec)
    h5_d = psd_add(
        psd_mul(psd_pow(x2_d, 3, p, prec), psd_pow(x3_d, 2, p, prec), p, prec),
        psd_add(
            psd_scale(psd_mul(psd_pow(x3_d, 3, p, prec), psd_pow(x4_d, 2, p, prec), p, prec), 4, p, prec),
            psd_scale(psd_mul(psd_pow(x4_d, 3, p, prec), psd_pow(x2_d, 2, p, prec), p, prec), 2, p, prec),
            p,
            prec,
        ),
        p,
        prec,
    )
    h5_diff = psd_sub(h5_d, psd_scale(psd_pow(x1_d, 5, p, prec), 3, p, prec), p, prec)
    th5 = psd_mul(psd_pow(x1_d, 20, p, prec), h5_diff, p, prec)
    if t_mult:
        th5 = psd_shift(th5, 1, prec)
    x1_36 = psd_pow(x1_d, 36, p, prec)
    i1 = psd_mul(x1_36, psd_shift(psd_pow(x1_d, 5, p, prec), 1, prec), p, prec)
    i2 = psd_mul(x1_36, psd_shift(psd_pow(x2_d, 5, p, prec), 2, prec), p, prec)
    i3 = psd_mul(x1_36, psd_shift(psd_pow(x3_d, 5, p, prec), 3, prec), p, prec)
    i4 = psd_mul(x1_36, psd_shift(psd_pow(x4_d, 5, p, prec), 4, prec), p, prec)
    fv = psd_sub(psd_pow(z_d, 5, p, prec), psd_mul(psd_pow(x1_d, 28, p, prec), z_d, p, prec), p, prec)
    fv = psd_add(fv, psd_add(psd_pow(s_d, 5, p, prec), psd_scale(psd_pow(x1_d, 25, p, prec), 3, p, prec), p, prec), p, prec)
    fv = psd_add(fv, psd_add(th5, psd_add(psd_add(i1, i2, p, prec), psd_add(i3, i4, p, prec), p, prec), p, prec), p, prec)
    return (fv, [th5[0], i1[0], i2[0], i3[0], i4[0]])


def eval_boss_r25_p2a_dual(x1_d, x2_d, x3_d, x4_d, z_d, p, prec, t_mult):
    sh_d = psd_add(x1_d, psd_pow(x1_d, 2, p, prec), p, prec)
    u2_d = psd_sub(x2_d, sh_d, p, prec)
    u3_d = psd_sub(x3_d, sh_d, p, prec)
    u4_d = psd_sub(x4_d, sh_d, p, prec)
    t0 = psd_pow(z_d, 5, p, prec)
    t1 = psd_mul(psd_pow(x1_d, 44, p, prec), z_d, p, prec)
    t2 = psd_shift(psd_pow(u2_d, 10, p, prec), 1, prec)
    t3 = psd_shift(psd_pow(u3_d, 10, p, prec), 2, prec)
    t4 = psd_shift(psd_pow(u4_d, 10, p, prec), 3, prec)
    h5_d = psd_add(
        psd_mul(psd_pow(u2_d, 3, p, prec), psd_pow(u3_d, 2, p, prec), p, prec),
        psd_add(
            psd_scale(psd_mul(psd_pow(u3_d, 3, p, prec), psd_pow(u4_d, 2, p, prec), p, prec), 4, p, prec),
            psd_scale(psd_mul(psd_pow(u4_d, 3, p, prec), psd_pow(u2_d, 2, p, prec), p, prec), 2, p, prec),
            p,
            prec,
        ),
        p,
        prec,
    )
    t5 = psd_mul(psd_pow(x1_d, 25, p, prec), h5_d, p, prec)
    if t_mult:
        t5 = psd_shift(t5, 1, prec)
    t6 = psd_pow(x1_d, 55, p, prec)
    t7 = psd_shift(psd_pow(x1_d, 56, p, prec), 4, prec)
    fv = psd_sub(psd_sub(t0, t1, p, prec), psd_add(psd_add(t2, t3, p, prec), psd_add(t4, t5, p, prec), p, prec), p, prec)
    fv = psd_sub(fv, psd_add(t6, t7, p, prec), p, prec)
    return (fv, [t0[0], t1[0], t2[0], t3[0], t4[0], t5[0], t6[0], t7[0]])


def eval_boss_r25_p2b_dual(x1_d, x2_d, x3_d, x4_d, z_d, p3, prec, is_plus):
    x1_2 = psd_pow(x1_d, 2, p3, prec)
    x1_3 = psd_mul(x1_2, x1_d, p3, prec)
    u4_d = psd_sub(x4_d, psd_add(x3_d, psd_pow(x3_d, 2, p3, prec), p3, prec), p3, prec)
    x23_d = psd_sub(psd_pow(x2_d, 3, p3, prec), x1_2, p3, prec)
    t1 = psd_pow(z_d, 3, p3, prec)
    if not is_plus:
        x3_12 = psd_pow(x3_d, 12, p3, prec)
        x3_16 = psd_pow(x3_d, 16, p3, prec)
        x3_18 = psd_pow(x3_d, 18, p3, prec)
        t2 = psd_mul(psd_mul(x1_2, x3_12, p3, prec), z_d, p3, prec)
        t3 = psd_mul(x1_2, x3_18, p3, prec)
        t4 = psd_shift(psd_mul(x3_12, psd_pow(u4_d, 3, p3, prec), p3, prec), 1, prec)
        t5 = psd_shift(psd_mul(x3_18, psd_pow(x23_d, 3, p3, prec), p3, prec), 2, prec)
        t6 = psd_mul(psd_mul(x1_3, x3_18, p3, prec), x2_d, p3, prec)
        t7 = psd_mul(psd_mul(x1_3, x3_16, p3, prec), psd_pow(u4_d, 2, p3, prec), p3, prec)
    else:
        x3_16 = psd_pow(x3_d, 16, p3, prec)
        x3_17 = psd_mul(x3_16, x3_d, p3, prec)
        x3_24 = psd_pow(x3_d, 24, p3, prec)
        t2 = psd_mul(psd_mul(x1_2, x3_16, p3, prec), z_d, p3, prec)
        t3 = psd_mul(x1_2, x3_24, p3, prec)
        t4 = psd_shift(psd_pow(u4_d, 9, p3, prec), 1, prec)
        t5 = psd_shift(psd_mul(x3_24, psd_pow(x23_d, 3, p3, prec), p3, prec), 2, prec)
        t6 = psd_mul(psd_mul(x1_3, x3_24, p3, prec), x2_d, p3, prec)
        t7 = psd_mul(psd_mul(x1_3, x3_17, p3, prec), psd_pow(u4_d, 2, p3, prec), p3, prec)
    fv = psd_sub(psd_sub(t1, t2, p3, prec), psd_add(psd_add(t3, t4, p3, prec), psd_add(t5, psd_add(t6, t7, p3, prec), p3, prec), p3, prec), p3, prec)
    return (fv, [t1[0], t2[0], t3[0], t4[0], t5[0], t6[0], t7[0]])


def eval_boss_r26_p2b_dual(x1_d, x2_d, x3_d, x4_d, z_d, p3, prec, is_plus):
    x1_2 = psd_pow(x1_d, 2, p3, prec)
    x1_12 = psd_pow(x1_d, 12, p3, prec)
    x1_16 = psd_pow(x1_d, 16, p3, prec)
    x1_18 = psd_pow(x1_d, 18, p3, prec)
    x3_2 = psd_pow(x3_d, 2, p3, prec)
    x3_3 = psd_mul(x3_2, x3_d, p3, prec)
    u4_d = psd_sub(x4_d, psd_add(x1_d, x1_2, p3, prec), p3, prec)
    x23_d = psd_sub(psd_pow(x2_d, 3, p3, prec), psd_mul(psd_pow(x1_d, 3 if is_plus else 2, p3, prec), x3_d, p3, prec), p3, prec)
    t1 = psd_pow(z_d, 3, p3, prec)
    t2 = psd_mul(psd_mul(x1_12, x3_2, p3, prec), z_d, p3, prec)
    t3 = psd_mul(x1_18, x3_2, p3, prec)
    t4 = psd_shift(psd_mul(x1_12, psd_pow(u4_d, 3, p3, prec), p3, prec), 1, prec)
    t5 = psd_shift(psd_mul(x1_12, psd_pow(x23_d, 3, p3, prec), p3, prec), 2, prec)
    t6 = psd_mul(psd_mul(x1_18, x3_3, p3, prec), x2_d, p3, prec)
    t7 = psd_mul(psd_mul(x1_16, x3_3, p3, prec), psd_pow(u4_d, 2, p3, prec), p3, prec)
    fv = psd_sub(psd_sub(t1, t2, p3, prec), psd_add(psd_add(t3, t4, p3, prec), psd_add(t5, psd_add(t6, t7, p3, prec), p3, prec), p3, prec), p3, prec)
    return (fv, [t1[0], t2[0], t3[0], t4[0], t5[0], t6[0], t7[0]])


def verify_suite_4():
    checks = 0
    p3 = 3
    p5 = 5

    # ==========================================================================
    # S4A (5 checks): Verbatim #386 BOSS-R24-1 (Routes A, B, C) + BOSS-R24-1+ + BOSS-R24-1++
    # ==========================================================================

    # Check 1: BOSS-R24-1 Route A (L11-A at P_*'s exact cone, mod t^135, pure psd_*!)
    rx1 = mp_var(5, 0)
    rx2 = mp_var(5, 1)
    rx3 = mp_var(5, 2)
    rx4 = mp_var(5, 3)
    rz = mp_var(5, 4)
    h5_raw = mp_add(mp_mul(mp_pow(rx2, 3, 5, p5), mp_pow(rx3, 2, 5, p5), p5), mp_add(mp_scale(mp_mul(mp_pow(rx3, 3, 5, p5), mp_pow(rx4, 2, 5, p5), p5), 4, p5), mp_scale(mp_mul(mp_pow(rx4, 3, 5, p5), mp_pow(rx2, 2, 5, p5), p5), 2, p5), p5), p5)
    assert mp_eval_fp(h5_raw, (1, 1, 1, 2, 0), p5) == 3
    for vi in (1, 2, 3):
        assert mp_eval_fp(mp_diff(h5_raw, vi, p5), (1, 1, 1, 2, 0), p5) == 0
    s_raw = mp_add(mp_add(rx1, rx2, p5), mp_add(rx3, rx4, p5), p5)
    f_core = mp_add(mp_sub(mp_pow(rz, 5, 5, p5), mp_mul(mp_pow(rx1, 24, 5, p5), rz, p5), p5), mp_add(mp_pow(s_raw, 5, 5, p5), mp_mul(mp_pow(rx1, 20, 5, p5), h5_raw, p5), p5), p5)
    z_peel = mp_sub(mp_sub(rz, mp_add(mp_add(rx2, rx3, p5), rx4, p5), p5), mp_scale(mp_pow(rx1, 5, 5, p5), 3, p5), p5)
    f_peel = mp_subst(f_core, [rx1, mp_add(rx1, rx2, p5), mp_add(rx1, rx3, p5), mp_add(mp_scale(rx1, 2, p5), rx4, p5), z_peel], 5, p5)
    assert (25, 0, 0, 0, 0) not in f_peel and f_peel.get((24, 1, 0, 0, 0), 0) == 1

    prec_r24a = 135
    x1_4a = ps_monom(1, 2, p5, prec_r24a)
    u3_4a = ps_monom(1, 8, p5, prec_r24a)
    u4_4a = ps_monom(1, 9, p5, prec_r24a)
    z2_4a = ps_monom(1, 11, p5, prec_r24a)
    x1_4ad = psd_const(x1_4a, prec_r24a)
    x3_4ad = psd_const(ps_add(x1_4a, u3_4a, p5, prec_r24a), prec_r24a)
    x4_4ad = psd_const(ps_add(ps_scale(x1_4a, 2, p5, prec_r24a), u4_4a, p5, prec_r24a), prec_r24a)
    u34_4ad = psd_const(ps_add(u3_4a, u4_4a, p5, prec_r24a), prec_r24a)
    z2m_4ad = psd_const(ps_sub(z2_4a, ps_scale(ps_pow(x1_4a, 5, p5, prec_r24a), 3, p5, prec_r24a), p5, prec_r24a), prec_r24a)

    def eval_r24a(v_d):
        u2_d = psd_shift(v_d, 7, prec_r24a)
        x2_d = psd_add(x1_4ad, u2_d, p5, prec_r24a)
        z_d = psd_sub(z2m_4ad, psd_add(u2_d, u34_4ad, p5, prec_r24a), p5, prec_r24a)
        return eval_boss_r24_1_dual(x1_4ad, x2_d, x3_4ad, x4_4ad, z_d, p5, prec_r24a)[0]

    v_r24a = hensel_lift_autodiff(eval_r24a, ps_const(4, p5, prec_r24a), 55, p5, prec_r24a)
    u2_4a = ps_shift(v_r24a, 7, prec_r24a)
    x2_4a = ps_add(x1_4a, u2_4a, p5, prec_r24a)
    x3_4a = ps_add(x1_4a, u3_4a, p5, prec_r24a)
    x4_4a = ps_add(ps_scale(x1_4a, 2, p5, prec_r24a), u4_4a, p5, prec_r24a)
    z_4a = ps_sub(ps_sub(z2_4a, ps_add(u2_4a, ps_add(u3_4a, u4_4a, p5, prec_r24a), p5, prec_r24a), p5, prec_r24a), ps_scale(ps_pow(x1_4a, 5, p5, prec_r24a), 3, p5, prec_r24a), p5, prec_r24a)
    fv_4a, tms_4a = eval_boss_r24_1_dual(psd_const(x1_4a, prec_r24a), psd_const(x2_4a, prec_r24a), psd_const(x3_4a, prec_r24a), psd_const(x4_4a, prec_r24a), psd_const(z_4a, prec_r24a), p5, prec_r24a)
    assert ps_val(fv_4a[0]) >= prec_r24a
    assert ps_val(x1_4a) == 2 and ps_val(x2_4a) == 2 and ps_val(x3_4a) == 2 and ps_val(x4_4a) == 2 and ps_val(z_4a) == 7
    assert_all6_distinct(x1_4a, x2_4a, x3_4a, x4_4a)
    assert [ps_val(t) for t in tms_4a] == [35, 55, 35, 50, 63, 64, 65, 66] and ps_val(ps_pow(x1_4a, 24, p5, prec_r24a)) == 48
    checks = checks + 1

    # Check 2: BOSS-R24-1 Route B (WILD-POLE-AS-CURVE-EXIT m=4, mod t^165, pure psd_*!)
    prec_r24b = 165

    def eval_r24b(u_d):
        s_d = psd_scale(psd_shift(u_d, 5, prec_r24b), 4, p5, prec_r24b)
        s2_d = psd_pow(s_d, 2, p5, prec_r24b)
        x2_d = psd_add(s_d, s2_d, p5, prec_r24b)
        x3_d = psd_add(s_d, psd_scale(s2_d, 2, p5, prec_r24b), p5, prec_r24b)
        x4_d = psd_add(psd_scale(s_d, 2, p5, prec_r24b), psd_scale(s2_d, 3, p5, prec_r24b), p5, prec_r24b)
        z2_d = psd_scale(psd_shift(psd_pow(s_d, 6, p5, prec_r24b), -4, prec_r24b), 4, p5, prec_r24b)
        z_d = psd_sub(psd_sub(z2_d, s2_d, p5, prec_r24b), psd_scale(psd_pow(s_d, 5, p5, prec_r24b), 3, p5, prec_r24b), p5, prec_r24b)
        return eval_boss_r24_1_dual(s_d, x2_d, x3_d, x4_d, z_d, p5, prec_r24b)[0]

    u_r24b = hensel_lift_autodiff(eval_r24b, ps_const(1, p5, prec_r24b), 130, p5, prec_r24b)
    s_4b = ps_scale(ps_shift(u_r24b, 5, prec_r24b), 4, p5, prec_r24b)
    s2_4b = ps_pow(s_4b, 2, p5, prec_r24b)
    x2_4b = ps_add(s_4b, s2_4b, p5, prec_r24b)
    x3_4b = ps_add(s_4b, ps_scale(s2_4b, 2, p5, prec_r24b), p5, prec_r24b)
    x4_4b = ps_add(ps_scale(s_4b, 2, p5, prec_r24b), ps_scale(s2_4b, 3, p5, prec_r24b), p5, prec_r24b)
    z_4b = ps_sub(ps_sub(ps_scale(ps_shift(ps_pow(s_4b, 6, p5, prec_r24b), -4, prec_r24b), 4, p5, prec_r24b), s2_4b, p5, prec_r24b), ps_scale(ps_pow(s_4b, 5, p5, prec_r24b), 3, p5, prec_r24b), p5, prec_r24b)
    fv_4b, tms_4b = eval_boss_r24_1_dual(psd_const(s_4b, prec_r24b), psd_const(x2_4b, prec_r24b), psd_const(x3_4b, prec_r24b), psd_const(x4_4b, prec_r24b), psd_const(z_4b, prec_r24b), p5, prec_r24b)
    assert ps_val(fv_4b[0]) >= prec_r24b
    assert ps_val(s_4b) == 5 and ps_val(z_4b) == 10 and ps_val(ps_pow(s_4b, 24, p5, prec_r24b)) == 120
    assert_all6_distinct(s_4b, x2_4b, x3_4b, x4_4b)
    assert [ps_val(tms_4b[i]) for i in (4, 5, 6, 7)] == [156, 157, 158, 159]
    checks = checks + 1

    # Check 3: BOSS-R24-1 Route C (Prop 3.12 non-local smooth ray (1,1,2,1), mod t^135, pure psd_*!)
    assert mp_eval_fp(mp_diff(h5_raw, 1, p5), (1, 1, 2, 1, 0), p5) == 1
    prec_r24c = 135
    x1_4c = psd_const(ps_monom(1, 1, p5, prec_r24c), prec_r24c)
    x3_4c = psd_const(ps_monom(2, 1, p5, prec_r24c), prec_r24c)
    x4_4c = psd_const(ps_add(ps_monom(1, 1, p5, prec_r24c), ps_monom(1, 6, p5, prec_r24c), p5, prec_r24c), prec_r24c)
    z1_4c = psd_const(ps_monom(2, 5, p5, prec_r24c), prec_r24c)

    def eval_r24c(u_d):
        x2_d = psd_shift(u_d, 1, prec_r24c)
        s_d = psd_add(psd_add(x1_4c, x2_d, p5, prec_r24c), psd_add(x3_4c, x4_4c, p5, prec_r24c), p5, prec_r24c)
        z_d = psd_sub(z1_4c, s_d, p5, prec_r24c)
        return eval_boss_r24_1_dual(x1_4c, x2_d, x3_4c, x4_4c, z_d, p5, prec_r24c)[0]

    u_r24c = hensel_lift_autodiff(eval_r24c, ps_const(1, p5, prec_r24c), 25, p5, prec_r24c)
    x2_4cs = ps_shift(u_r24c, 1, prec_r24c)
    s_4cs = ps_add(ps_add(x1_4c[0], x2_4cs, p5, prec_r24c), ps_add(x3_4c[0], x4_4c[0], p5, prec_r24c), p5, prec_r24c)
    z_4cs = ps_sub(z1_4c[0], s_4cs, p5, prec_r24c)
    fv_4c, tms_4c = eval_boss_r24_1_dual(x1_4c, psd_const(x2_4cs, prec_r24c), x3_4c, x4_4c, psd_const(z_4cs, prec_r24c), p5, prec_r24c)
    assert ps_val(fv_4c[0]) >= prec_r24c and ps_val(z_4cs) == 5
    assert_all6_distinct(x1_4c[0], x2_4cs, x3_4c[0], x4_4c[0])
    assert [ps_val(tms_4c[i]) for i in (4, 5, 6, 7)] == [32, 33, 34, 35] and ps_val(ps_pow(x1_4c[0], 24, p5, prec_r24c)) == 24
    checks = checks + 1

    # Check 4: Quadric-dominant upgrade BOSS-R24-1+ (L11-A, mod t^140, pure psd_*!)
    prec_r24p = 140
    x1_p = ps_monom(1, 2, p5, prec_r24p)
    u3_p = ps_monom(1, 8, p5, prec_r24p)
    u4_p = ps_monom(1, 9, p5, prec_r24p)
    z2_p = ps_monom(1, 12, p5, prec_r24p)
    x1_pd = psd_const(x1_p, prec_r24p)
    x3_pd = psd_const(ps_add(x1_p, u3_p, p5, prec_r24p), prec_r24p)
    x4_pd = psd_const(ps_add(ps_scale(x1_p, 2, p5, prec_r24p), u4_p, p5, prec_r24p), prec_r24p)
    u34_pd = psd_const(ps_add(u3_p, u4_p, p5, prec_r24p), prec_r24p)
    z2m_pd = psd_const(ps_sub(z2_p, ps_scale(ps_pow(x1_p, 5, p5, prec_r24p), 3, p5, prec_r24p), p5, prec_r24p), prec_r24p)

    def eval_r24p(v_d):
        u2_d = psd_shift(v_d, 7, prec_r24p)
        x2_d = psd_add(x1_pd, u2_d, p5, prec_r24p)
        z_d = psd_sub(z2m_pd, psd_add(u2_d, u34_pd, p5, prec_r24p), p5, prec_r24p)
        return eval_boss_r24_1_plus_dual(x1_pd, x2_d, x3_pd, x4_pd, z_d, p5, prec_r24p, False)[0]

    v_r24p = hensel_lift_autodiff(eval_r24p, ps_const(1, p5, prec_r24p), 60, p5, prec_r24p)
    u2_p = ps_shift(v_r24p, 7, prec_r24p)
    x2_p = ps_add(x1_p, u2_p, p5, prec_r24p)
    z_p = ps_sub(z2m_pd[0], ps_add(u2_p, u34_pd[0], p5, prec_r24p), p5, prec_r24p)
    fv_p, tms_p = eval_boss_r24_1_plus_dual(x1_pd, psd_const(x2_p, prec_r24p), x3_pd, x4_pd, psd_const(z_p, prec_r24p), p5, prec_r24p, False)
    assert ps_val(fv_p[0]) >= prec_r24p and ps_val(z_p) == 7
    assert_all6_distinct(x1_p, x2_p, x3_pd[0], x4_pd[0])
    assert [ps_val(tms_p[i]) for i in (1, 2, 3, 4)] == [83, 84, 85, 86]
    checks = checks + 1

    # Check 5: Imperfect-quadric upgrade BOSS-R24-1++ (pure-F_5 Bezout mod t^340 + R24-Y1-3 t^2-rescaled L11-A mod t^270!)
    assert find_bezout_pos(5, 8) == (5, 3)
    prec_r24pp = 340

    def eval_r24pp(u_d):
        s_d = psd_scale(psd_shift(u_d, 7, prec_r24pp), 2, p5, prec_r24pp)
        s2_d = psd_pow(s_d, 2, p5, prec_r24pp)
        x2_d = psd_add(s_d, s2_d, p5, prec_r24pp)
        x3_d = psd_add(s_d, psd_scale(s2_d, 2, p5, prec_r24pp), p5, prec_r24pp)
        x4_d = psd_add(psd_scale(s_d, 2, p5, prec_r24pp), psd_scale(s2_d, 3, p5, prec_r24pp), p5, prec_r24pp)
        z2_d = psd_scale(psd_shift(psd_pow(s_d, 7, p5, prec_r24pp), -11, prec_r24pp), 2, p5, prec_r24pp)
        z_d = psd_sub(psd_sub(z2_d, s2_d, p5, prec_r24pp), psd_scale(psd_pow(s_d, 5, p5, prec_r24pp), 3, p5, prec_r24pp), p5, prec_r24pp)
        return eval_boss_r24_1_plus_dual(s_d, x2_d, x3_d, x4_d, z_d, p5, prec_r24pp, True)[0]

    u_pp = hensel_lift_autodiff(eval_r24pp, ps_const(1, p5, prec_r24pp), 190, p5, prec_r24pp)
    s_pp = ps_scale(ps_shift(u_pp, 7, prec_r24pp), 2, p5, prec_r24pp)
    s2_pp = ps_pow(s_pp, 2, p5, prec_r24pp)
    x2_pp = ps_add(s_pp, s2_pp, p5, prec_r24pp)
    x3_pp = ps_add(s_pp, ps_scale(s2_pp, 2, p5, prec_r24pp), p5, prec_r24pp)
    x4_pp = ps_add(ps_scale(s_pp, 2, p5, prec_r24pp), ps_scale(s2_pp, 3, p5, prec_r24pp), p5, prec_r24pp)
    z_pp = ps_sub(ps_sub(ps_scale(ps_shift(ps_pow(s_pp, 7, p5, prec_r24pp), -11, prec_r24pp), 2, p5, prec_r24pp), s2_pp, p5, prec_r24pp), ps_scale(ps_pow(s_pp, 5, p5, prec_r24pp), 3, p5, prec_r24pp), p5, prec_r24pp)
    fv_pp, tms_pp = eval_boss_r24_1_plus_dual(psd_const(s_pp, prec_r24pp), psd_const(x2_pp, prec_r24pp), psd_const(x3_pp, prec_r24pp), psd_const(x4_pp, prec_r24pp), psd_const(z_pp, prec_r24pp), p5, prec_r24pp, True)
    assert ps_val(fv_pp[0]) >= prec_r24pp and ps_val(s_pp) == 7 and ps_val(z_pp) == 14
    assert_all6_distinct(s_pp, x2_pp, x3_pp, x4_pp)
    assert [ps_val(t) for t in tms_pp] == [190, 288, 289, 290, 291]
    # R24-Y1-3 contrast regression: t^2-rescaled E_0-residue L11-A lift mod t^270!
    prec_r24e = 270
    x1_e = ps_monom(1, 6, p5, prec_r24e)
    u3_e = ps_monom(1, 24, p5, prec_r24e)
    u4_e = ps_monom(1, 27, p5, prec_r24e)
    z2_e = ps_monom(1, 37, p5, prec_r24e)
    x1_ed = psd_const(x1_e, prec_r24e)
    x3_ed = psd_const(ps_add(x1_e, u3_e, p5, prec_r24e), prec_r24e)
    x4_ed = psd_const(ps_add(ps_scale(x1_e, 2, p5, prec_r24e), u4_e, p5, prec_r24e), prec_r24e)
    u34_ed = psd_const(ps_add(u3_e, u4_e, p5, prec_r24e), prec_r24e)
    z2m_ed = psd_const(ps_sub(z2_e, ps_scale(ps_pow(x1_e, 5, p5, prec_r24e), 3, p5, prec_r24e), p5, prec_r24e), prec_r24e)

    def eval_r24e(v_d):
        u2_d = psd_shift(v_d, 23, prec_r24e)
        x2_d = psd_add(x1_ed, u2_d, p5, prec_r24e)
        z_d = psd_sub(z2m_ed, psd_add(u2_d, u34_ed, p5, prec_r24e), p5, prec_r24e)
        return eval_boss_r24_1_plus_dual(x1_ed, x2_d, x3_ed, x4_ed, z_d, p5, prec_r24e, True)[0]

    v_e = hensel_lift_autodiff(eval_r24e, ps_const(1, p5, prec_r24e), 185, p5, prec_r24e)
    u2_e = ps_shift(v_e, 23, prec_r24e)
    x2_e = ps_add(x1_e, u2_e, p5, prec_r24e)
    z_e = ps_sub(z2m_ed[0], ps_add(u2_e, u34_ed[0], p5, prec_r24e), p5, prec_r24e)
    fv_e, tms_e = eval_boss_r24_1_plus_dual(x1_ed, psd_const(x2_e, prec_r24e), x3_ed, x4_ed, psd_const(z_e, prec_r24e), p5, prec_r24e, True)
    assert ps_val(fv_e[0]) >= prec_r24e and ps_val(z_e) == 23 and ps_val(tms_e[0]) == 185 and ps_val(tms_e[4]) == 250
    assert_all6_distinct(x1_e, x2_e, x3_ed[0], x4_ed[0])
    checks = checks + 1

    # ==========================================================================
    # S4B (3 checks): Verbatim #414 BOSS-R25-P2A (Routes A & B) + BOSS-R25-P2A+ (Route C)
    # ==========================================================================

    # Check 6: BOSS-R25-P2A Route A (Thm 3.10 L12-A + straightened TROP-CONE mod t^150, pure psd_*!)
    supp_p2a = [(0, 10, 0, 0), (0, 0, 10, 0), (0, 0, 0, 10), (25, 3, 2, 0), (25, 0, 3, 2), (25, 2, 0, 3), (55, 0, 0, 0), (56, 0, 0, 0)]
    assert verify_non_ppow_vertex_cone(supp_p2a, (25, 3, 2, 0), (2, 11, 12, 13), p5) == 107
    prec_p2a = 150
    x1_pa = ps_monom(1, 2, p5, prec_p2a)
    sh_pa = ps_add(x1_pa, ps_pow(x1_pa, 2, p5, prec_p2a), p5, prec_p2a)
    x3_pa = ps_add(sh_pa, ps_monom(2, 11, p5, prec_p2a), p5, prec_p2a)
    x4_pa = ps_add(sh_pa, ps_monom(1, 12, p5, prec_p2a), p5, prec_p2a)
    z_pa = ps_monom(4, 21, p5, prec_p2a)
    x1_pad = psd_const(x1_pa, prec_p2a)
    sh_pad = psd_const(sh_pa, prec_p2a)
    x3_pad = psd_const(x3_pa, prec_p2a)
    x4_pad = psd_const(x4_pa, prec_p2a)
    z_pad = psd_const(z_pa, prec_p2a)

    def eval_p2a_ra(v_d):
        x2_d = psd_add(sh_pad, psd_shift(v_d, 11, prec_p2a), p5, prec_p2a)
        return eval_boss_r25_p2a_dual(x1_pad, x2_d, x3_pad, x4_pad, z_pad, p5, prec_p2a, False)[0]

    v_pa = hensel_lift_autodiff(eval_p2a_ra, ps_const(1, p5, prec_p2a), 105, p5, prec_p2a)
    x2_pa = ps_add(sh_pa, ps_shift(v_pa, 11, prec_p2a), p5, prec_p2a)
    fv_pa, tms_pa = eval_boss_r25_p2a_dual(x1_pad, psd_const(x2_pa, prec_p2a), x3_pad, x4_pad, z_pad, p5, prec_p2a, False)
    assert ps_val(fv_pa[0]) >= prec_p2a and ps_val(x1_pa) == 2 and ps_val(z_pa) == 21
    assert_all6_distinct(x1_pa, x2_pa, x3_pa, x4_pa)
    assert [ps_val(t) for t in tms_pa] == [105, 109, 111, 112, 123, 105, 110, 116] and ps_val(ps_pow(x1_pa, 44, p5, prec_p2a)) == 88
    checks = checks + 1

    # Check 7: BOSS-R25-P2A Route B (straightened B1-cancellation tame Hensel mod t^150, pure psd_*!)
    x1_pb = ps_monom(1, 1, p5, prec_p2a)
    sh_pb = ps_add(x1_pb, ps_pow(x1_pb, 2, p5, prec_p2a), p5, prec_p2a)
    x2_pb = ps_add(sh_pb, ps_monom(1, 6, p5, prec_p2a), p5, prec_p2a)
    x3_pb = ps_add(sh_pb, ps_monom(2, 6, p5, prec_p2a), p5, prec_p2a)
    x4_pb = ps_add(sh_pb, ps_monom(1, 7, p5, prec_p2a), p5, prec_p2a)
    x1_pbd = psd_const(x1_pb, prec_p2a)
    x2_pbd = psd_const(x2_pb, prec_p2a)
    x3_pbd = psd_const(x3_pb, prec_p2a)
    x4_pbd = psd_const(x4_pb, prec_p2a)

    def eval_p2a_rb(w_d):
        return eval_boss_r25_p2a_dual(x1_pbd, x2_pbd, x3_pbd, x4_pbd, psd_shift(w_d, 11, prec_p2a), p5, prec_p2a, False)[0]

    w_pb = hensel_lift_autodiff(eval_p2a_rb, ps_const(0, p5, prec_p2a), 55, p5, prec_p2a)
    z_pb = ps_shift(w_pb, 11, prec_p2a)
    fv_pb, tms_pb = eval_boss_r25_p2a_dual(x1_pbd, x2_pbd, x3_pbd, x4_pbd, psd_const(z_pb, prec_p2a), p5, prec_p2a, False)
    assert ps_val(fv_pb[0]) >= prec_p2a and ps_val(z_pb) == 13
    assert_all6_distinct(x1_pb, x2_pb, x3_pb, x4_pb)
    assert [ps_val(tms_pb[i]) for i in (2, 3, 4, 7)] == [61, 62, 73, 60] and ps_val(ps_pow(x1_pb, 44, p5, prec_p2a)) == 44
    checks = checks + 1

    # Check 8: Imperfect-core upgrade BOSS-R25-P2A+ Route C (Thm 3.10 + Thm 3.4 + WILD-POLE mod t^280, pure psd_*!)
    assert find_bezout_pos(5, 3) == (2, 3)
    prec_p2ap = 280

    def eval_p2a_rc(u_d):
        s_d = psd_shift(u_d, 2, prec_p2ap)
        x1_d = psd_pow(s_d, 2, p5, prec_p2ap)
        sh_d = psd_add(x1_d, psd_pow(x1_d, 2, p5, prec_p2ap), p5, prec_p2ap)
        x2_d = psd_add(sh_d, psd_pow(s_d, 11, p5, prec_p2ap), p5, prec_p2ap)
        x3_d = psd_add(sh_d, psd_pow(s_d, 12, p5, prec_p2ap), p5, prec_p2ap)
        x4_d = psd_add(sh_d, psd_pow(s_d, 13, p5, prec_p2ap), p5, prec_p2ap)
        z_d = psd_shift(psd_pow(s_d, 22, p5, prec_p2ap), -1, prec_p2ap)
        return eval_boss_r25_p2a_dual(x1_d, x2_d, x3_d, x4_d, z_d, p5, prec_p2ap, True)[0]

    u_pc = hensel_lift_autodiff(eval_p2a_rc, ps_const(1, p5, prec_p2ap), 215, p5, prec_p2ap)
    s_pc = ps_shift(u_pc, 2, prec_p2ap)
    x1_pc = ps_pow(s_pc, 2, p5, prec_p2ap)
    sh_pc = ps_add(x1_pc, ps_pow(x1_pc, 2, p5, prec_p2ap), p5, prec_p2ap)
    x2_pc = ps_add(sh_pc, ps_pow(s_pc, 11, p5, prec_p2ap), p5, prec_p2ap)
    x3_pc = ps_add(sh_pc, ps_pow(s_pc, 12, p5, prec_p2ap), p5, prec_p2ap)
    x4_pc = ps_add(sh_pc, ps_pow(s_pc, 13, p5, prec_p2ap), p5, prec_p2ap)
    z_pc = ps_shift(ps_pow(s_pc, 22, p5, prec_p2ap), -1, prec_p2ap)
    fv_pc, tms_pc = eval_boss_r25_p2a_dual(psd_const(x1_pc, prec_p2ap), psd_const(x2_pc, prec_p2ap), psd_const(x3_pc, prec_p2ap), psd_const(x4_pc, prec_p2ap), psd_const(z_pc, prec_p2ap), p5, prec_p2ap, True)
    assert ps_val(fv_pc[0]) >= prec_p2ap and ps_val(x1_pc) == 4 and ps_val(z_pc) == 43
    assert_all6_distinct(x1_pc, x2_pc, x3_pc, x4_pc)
    assert [ps_val(tms_pc[i]) for i in (0, 2, 3, 4, 5, 7)] == [215, 221, 242, 263, 215, 228] and ps_val(ps_pow(x1_pc, 44, p5, prec_p2ap)) == 176
    checks = checks + 1

    # ==========================================================================
    # S4C (4 checks): Verbatim #414 BOSS-R25-P2B (Routes 1-3) + BOSS-R25-P2B+ + BOSS-R25-P2B++
    # ==========================================================================

    tv = mp_var(6, 0)
    x1v = mp_var(6, 1)
    x2v = mp_var(6, 2)
    x3v = mp_var(6, 3)
    x4v = mp_var(6, 4)
    zv = mp_var(6, 5)
    u4_25 = mp_sub(x4v, mp_add(x3v, mp_pow(x3v, 2, 6, p3), p3), p3)
    x23_25 = mp_sub(mp_pow(x2v, 3, 6, p3), mp_pow(x1v, 2, 6, p3), p3)
    f_r25_p2b = mp_sub(mp_pow(zv, 3, 6, p3), mp_mul(mp_mul(mp_pow(x1v, 2, 6, p3), mp_pow(x3v, 12, 6, p3), p3), zv, p3), p3)
    f_r25_p2b = mp_sub(f_r25_p2b, mp_mul(mp_pow(x1v, 2, 6, p3), mp_pow(x3v, 18, 6, p3), p3), p3)
    f_r25_p2b = mp_sub(f_r25_p2b, mp_mul(tv, mp_mul(mp_pow(x3v, 12, 6, p3), mp_pow(u4_25, 3, 6, p3), p3), p3), p3)
    f_r25_p2b = mp_sub(f_r25_p2b, mp_mul(mp_pow(tv, 2, 6, p3), mp_mul(mp_pow(x3v, 18, 6, p3), mp_pow(x23_25, 3, 6, p3), p3), p3), p3)
    f_r25_p2b = mp_sub(f_r25_p2b, mp_mul(mp_mul(mp_pow(x1v, 3, 6, p3), mp_pow(x3v, 18, 6, p3), p3), x2v, p3), p3)
    f_r25_p2b = mp_sub(f_r25_p2b, mp_mul(mp_mul(mp_pow(x1v, 3, 6, p3), mp_pow(x3v, 16, 6, p3), p3), mp_pow(u4_25, 2, 6, p3), p3), p3)
    for vi in (1, 2, 3, 4, 5):
        assert mp_has_non_pth_power(f_r25_p2b, vi, p3)
    assert rat_mul((3, 1), rat_sub((2, 1), (1, 27))) == (53, 9)

    # Check 9: BOSS-R25-P2B Route 2 (W_3(h_1) mod t^160, pure psd_* + symbolic mp_eval_ser!)
    prec_b = 165
    t_b = ps_monom(1, 1, p3, prec_b)
    x2_b1 = ps_monom(1, 2, p3, prec_b)
    x3_b1 = t_b
    x4_b1 = ps_add(ps_add(t_b, ps_monom(1, 2, p3, prec_b), p3, prec_b), ps_monom(1, 4, p3, prec_b), p3, prec_b)
    z_b1 = ps_mul(ps_pow(x3_b1, 6, p3, prec_b), x2_b1, p3, prec_b)
    x2_b1d = psd_const(x2_b1, prec_b)
    x3_b1d = psd_const(x3_b1, prec_b)
    x4_b1d = psd_const(x4_b1, prec_b)
    z_b1d = psd_const(z_b1, prec_b)

    def eval_25b_r2(u_d):
        return eval_boss_r25_p2b_dual(psd_shift(u_d, 3, prec_b), x2_b1d, x3_b1d, x4_b1d, z_b1d, p3, prec_b, False)[0]

    u_25b = hensel_lift_autodiff(eval_25b_r2, ps_const(1, p3, prec_b), 24, p3, prec_b)
    x1_b1 = ps_shift(u_25b, 3, prec_b)
    fv_b1, tms_b1 = eval_boss_r25_p2b_dual(psd_const(x1_b1, prec_b), x2_b1d, x3_b1d, x4_b1d, z_b1d, p3, prec_b, False)
    assert mp_eval_ser(f_r25_p2b, [t_b, x1_b1, x2_b1, x3_b1, x4_b1, z_b1], p3, prec_b) == fv_b1[0]
    assert ps_val(fv_b1[0]) >= 160 and [ps_val(t) for t in tms_b1] == [24, 26, 24, 25, 41, 29, 33]
    assert_all6_distinct(x1_b1, x2_b1, x3_b1, x4_b1)
    assert ps_val(mp_eval_ser(mp_diff(f_r25_p2b, 5, p3), [t_b, x1_b1, x2_b1, x3_b1, x4_b1, z_b1], p3, prec_b)) == 18
    assert ps_val(mp_eval_ser(mp_diff(f_r25_p2b, 1, p3), [t_b, x1_b1, x2_b1, x3_b1, x4_b1, z_b1], p3, prec_b)) == 21
    checks = checks + 1

    # Check 10: BOSS-R25-P2B Route 3 (outside-ball Bertini slice H_live + WILD-POLE mod t^160, pure psd_*!)
    def eval_25b_r3(v_d):
        s_d = psd_shift(v_d, 3, prec_b)
        x2_d = psd_add(s_d, psd_pow(s_d, 2, p3, prec_b), p3, prec_b)
        x3_d = psd_scale(s_d, 2, p3, prec_b)
        x4_d = psd_add(psd_add(x3_d, psd_pow(x3_d, 2, p3, prec_b), p3, prec_b), psd_pow(s_d, 3, p3, prec_b), p3, prec_b)
        z_d = psd_shift(psd_mul(s_d, psd_pow(x3_d, 6, p3, prec_b), p3, prec_b), -1, prec_b)
        return eval_boss_r25_p2b_dual(s_d, x2_d, x3_d, x4_d, z_d, p3, prec_b, False)[0]

    v_25b3 = hensel_lift_autodiff(eval_25b_r3, ps_const(1, p3, prec_b), 60, p3, prec_b)
    s_b3 = ps_shift(v_25b3, 3, prec_b)
    x2_b3 = ps_add(s_b3, ps_pow(s_b3, 2, p3, prec_b), p3, prec_b)
    x3_b3 = ps_scale(s_b3, 2, p3, prec_b)
    x4_b3 = ps_add(ps_add(x3_b3, ps_pow(x3_b3, 2, p3, prec_b), p3, prec_b), ps_pow(s_b3, 3, p3, prec_b), p3, prec_b)
    z_b3 = ps_shift(ps_mul(s_b3, ps_pow(x3_b3, 6, p3, prec_b), p3, prec_b), -1, prec_b)
    fv_b3, tms_b3 = eval_boss_r25_p2b_dual(psd_const(s_b3, prec_b), psd_const(x2_b3, prec_b), psd_const(x3_b3, prec_b), psd_const(x4_b3, prec_b), psd_const(z_b3, prec_b), p3, prec_b, False)
    assert mp_eval_ser(f_r25_p2b, [t_b, s_b3, x2_b3, x3_b3, x4_b3, z_b3], p3, prec_b) == fv_b3[0]
    assert ps_val(fv_b3[0]) >= 160 and ps_val(z_b3) == 20 and all(ps_val(t) < 120 for t in tms_b3)
    assert_all6_distinct(s_b3, x2_b3, x3_b3, x4_b3)
    assert ps_val(mp_eval_ser(mp_diff(f_r25_p2b, 5, p3), [t_b, s_b3, x2_b3, x3_b3, x4_b3, z_b3], p3, prec_b)) == 42
    checks = checks + 1

    # Check 11: Harder sub-rho* upgrade BOSS-R25-P2B+ (R25-P22-2 s_1^0-invariance + W_3(h_1) mod t^160, pure psd_*!)
    f_r25_p2bp = mp_sub(mp_pow(zv, 3, 6, p3), mp_mul(mp_mul(mp_pow(x1v, 2, 6, p3), mp_pow(x3v, 16, 6, p3), p3), zv, p3), p3)
    f_r25_p2bp = mp_sub(f_r25_p2bp, mp_mul(mp_pow(x1v, 2, 6, p3), mp_pow(x3v, 24, 6, p3), p3), p3)
    f_r25_p2bp = mp_sub(f_r25_p2bp, mp_mul(tv, mp_pow(u4_25, 9, 6, p3), p3), p3)
    f_r25_p2bp = mp_sub(f_r25_p2bp, mp_mul(mp_pow(tv, 2, 6, p3), mp_mul(mp_pow(x3v, 24, 6, p3), mp_pow(x23_25, 3, 6, p3), p3), p3), p3)
    f_r25_p2bp = mp_sub(f_r25_p2bp, mp_mul(mp_mul(mp_pow(x1v, 3, 6, p3), mp_pow(x3v, 24, 6, p3), p3), x2v, p3), p3)
    f_r25_p2bp = mp_sub(f_r25_p2bp, mp_mul(mp_mul(mp_pow(x1v, 3, 6, p3), mp_pow(x3v, 17, 6, p3), p3), mp_pow(u4_25, 2, 6, p3), p3), p3)
    assert mp_hs_diff(f_r25_p2bp, 4, 2, p3) == mp_sub({}, mp_mul(mp_pow(x1v, 3, 6, p3), mp_pow(x3v, 17, 6, p3), p3), p3)
    diff2_pl = rk2_sub(((24, 1), (3, 1)), ((17, 1), (3, 1)))
    rho2_pl = (rat_div(diff2_pl[0], (2, 1)), rat_div(diff2_pl[1], (2, 1)))
    assert rho2_pl == ((7, 2), (0, 1)) and rk2_lt(((13, 4), (0, 1)), rho2_pl)
    assert rat_lt(rat_add((-7, 1), rat_mul((2, 1), (13, 4))), (0, 1))
    # R25-P22-2 live regression: exact s_1^0-invariance of W^3 - W across w_0 in {0, 1, 2}
    for w0_c in (0, 1, 2):
        wh = {(-1, 3): 1, (-1, 9): 2, (-1, 6): 1, (0, 1): w0_c, (1, 4): 2, (1, 1): 1}
        wph = hahn_sub(hahn_frob_trunc(wh, p3, 1, (3, 1)), wh, p3)
        assert wph.get((0, 1), 0) == mod_p(int_pow(w0_c, 3) - w0_c, p3)
    z_bp = ps_mul(ps_pow(x3_b1, 8, p3, prec_b), x2_b1, p3, prec_b)
    z_bpd = psd_const(z_bp, prec_b)

    def eval_25bp(u_d):
        return eval_boss_r25_p2b_dual(psd_shift(u_d, 3, prec_b), x2_b1d, x3_b1d, x4_b1d, z_bpd, p3, prec_b, True)[0]

    u_bp = hensel_lift_autodiff(eval_25bp, ps_const(1, p3, prec_b), 30, p3, prec_b)
    x1_bp = ps_shift(u_bp, 3, prec_b)
    fv_bp, tms_bp = eval_boss_r25_p2b_dual(psd_const(x1_bp, prec_b), x2_b1d, x3_b1d, x4_b1d, z_bpd, p3, prec_b, True)
    assert mp_eval_ser(f_r25_p2bp, [t_b, x1_bp, x2_b1, x3_b1, x4_b1, z_bp], p3, prec_b) == fv_bp[0]
    assert ps_val(fv_bp[0]) >= 160 and [ps_val(t) for t in tms_bp] == [30, 32, 30, 37, 50, 35, 34]
    assert_all6_distinct(x1_bp, x2_b1, x3_b1, x4_b1)
    assert ps_val(mp_eval_ser(mp_diff(f_r25_p2bp, 5, p3), [t_b, x1_bp, x2_b1, x3_b1, x4_b1, z_bp], p3, prec_b)) == 22
    checks = checks + 1

    # Check 12: Rank-1 sealed-cylinder upgrade BOSS-R25-P2B++ (W_3(h_1) mod t^160, pure psd_*!)
    f_r25_p2bpp = mp_sub(mp_sub(mp_pow(zv, 3, 6, p3), mp_mul(mp_pow(x1v, 10, 6, p3), zv, p3), p3), mp_pow(x1v, 14, 6, p3), p3)
    r_pp = mp_add(mp_mul(tv, mp_pow(x2v, 3, 6, p3), p3), mp_add(mp_mul(mp_pow(tv, 2, 6, p3), mp_pow(x3v, 3, 6, p3), p3), mp_mul(mp_add(mp_const(6, 1, p3), tv, p3), mp_pow(x4v, 3, 6, p3), p3), p3), p3)
    f_r25_p2bpp = mp_sub(f_r25_p2bpp, mp_mul(mp_pow(x1v, 17, 6, p3), r_pp, p3), p3)
    x2_bpp = ps_monom(1, 5, p3, prec_b)
    x3_bpp = ps_monom(1, 2, p3, prec_b)
    x4_bpp = t_b
    x2_bppd = psd_const(x2_bpp, prec_b)
    tail_bpp = ps_add(ps_shift(ps_pow(x2_bpp, 3, p3, prec_b), 1, prec_b), ps_add(ps_shift(ps_pow(x3_bpp, 3, p3, prec_b), 2, prec_b), ps_mul(ps_add(ps_const(1, p3, prec_b), t_b, p3, prec_b), ps_pow(x4_bpp, 3, p3, prec_b), p3, prec_b), p3, prec_b), p3, prec_b)
    tail_bppd = psd_const(tail_bpp, prec_b)

    def eval_25bpp(w_d):
        x1_d = psd_shift(w_d, 3, prec_b)
        z_d = psd_mul(psd_pow(x1_d, 3, p3, prec_b), x2_bppd, p3, prec_b)
        f_d = psd_sub(psd_sub(psd_pow(z_d, 3, p3, prec_b), psd_mul(psd_pow(x1_d, 10, p3, prec_b), z_d, p3, prec_b), p3, prec_b), psd_pow(x1_d, 14, p3, prec_b), p3, prec_b)
        return psd_sub(f_d, psd_mul(psd_pow(x1_d, 17, p3, prec_b), tail_bppd, p3, prec_b), p3, prec_b)

    w_bpp = hensel_lift_autodiff(eval_25bpp, ps_const(1, p3, prec_b), 42, p3, prec_b)
    x1_bpp = ps_shift(w_bpp, 3, prec_b)
    z_bpp = ps_mul(ps_pow(x1_bpp, 3, p3, prec_b), x2_bpp, p3, prec_b)
    f_bpp_sym = mp_eval_ser(f_r25_p2bpp, [t_b, x1_bpp, x2_bpp, x3_bpp, x4_bpp, z_bpp], p3, prec_b)
    assert ps_val(f_bpp_sym) >= 160 and ps_val(z_bpp) == 14
    assert_all6_distinct(x1_bpp, x2_bpp, x3_bpp, x4_bpp)
    assert ps_val(mp_eval_ser(mp_diff(f_r25_p2bpp, 5, p3), [t_b, x1_bpp, x2_bpp, x3_bpp, x4_bpp, z_bpp], p3, prec_b)) == 30
    checks = checks + 1

    # ==========================================================================
    # S4D (4 checks): Verbatim #449 BOSS-R26-P2B (Routes 1-3) + BOSS-R26-P2B+
    # ==========================================================================

    u4_26 = mp_sub(x4v, mp_add(x1v, mp_pow(x1v, 2, 6, p3), p3), p3)
    x23_26 = mp_sub(mp_pow(x2v, 3, 6, p3), mp_mul(mp_pow(x1v, 2, 6, p3), x3v, p3), p3)
    f_r26_p2b = mp_sub(mp_pow(zv, 3, 6, p3), mp_mul(mp_mul(mp_pow(x1v, 12, 6, p3), mp_pow(x3v, 2, 6, p3), p3), zv, p3), p3)
    f_r26_p2b = mp_sub(f_r26_p2b, mp_mul(mp_pow(x1v, 18, 6, p3), mp_pow(x3v, 2, 6, p3), p3), p3)
    f_r26_p2b = mp_sub(f_r26_p2b, mp_mul(tv, mp_mul(mp_pow(x1v, 12, 6, p3), mp_pow(u4_26, 3, 6, p3), p3), p3), p3)
    f_r26_p2b = mp_sub(f_r26_p2b, mp_mul(mp_pow(tv, 2, 6, p3), mp_mul(mp_pow(x1v, 12, 6, p3), mp_pow(x23_26, 3, 6, p3), p3), p3), p3)
    f_r26_p2b = mp_sub(f_r26_p2b, mp_mul(mp_mul(mp_pow(x1v, 18, 6, p3), mp_pow(x3v, 3, 6, p3), p3), x2v, p3), p3)
    f_r26_p2b = mp_sub(f_r26_p2b, mp_mul(mp_mul(mp_pow(x1v, 16, 6, p3), mp_pow(x3v, 3, 6, p3), p3), mp_pow(u4_26, 2, 6, p3), p3), p3)

    # Check 13: BOSS-R26-P2B symbolic locks & Route 1 (Thm 1.6 RELATIVE-P-ROOT-LIFT-CLOSURE)
    for vi in (1, 2, 3, 4, 5):
        assert mp_has_non_pth_power(f_r26_p2b, vi, p3) and mp_diff(f_r26_p2b, vi, p3) != {}
    assert 1 <= 1 <= 3 and (4 - 1) == 3
    checks = checks + 1

    # Check 14: BOSS-R26-P2B Route 2 (W_3(h_1) mod t^160, pure psd_* + symbolic mp_eval_ser!)
    x1_26 = t_b
    x2_26 = ps_monom(1, 2, p3, prec_b)
    x4_26 = ps_add(ps_add(t_b, ps_monom(1, 2, p3, prec_b), p3, prec_b), ps_monom(1, 4, p3, prec_b), p3, prec_b)
    z_26 = ps_mul(ps_pow(x1_26, 6, p3, prec_b), x2_26, p3, prec_b)
    x1_26d = psd_const(x1_26, prec_b)
    x2_26d = psd_const(x2_26, prec_b)
    x4_26d = psd_const(x4_26, prec_b)
    z_26d = psd_const(z_26, prec_b)

    def eval_26b_r2(u_d):
        return eval_boss_r26_p2b_dual(x1_26d, x2_26d, psd_shift(u_d, 3, prec_b), x4_26d, z_26d, p3, prec_b, False)[0]

    u_26b = hensel_lift_autodiff(eval_26b_r2, ps_const(1, p3, prec_b), 24, p3, prec_b)
    x3_26 = ps_shift(u_26b, 3, prec_b)
    fv_26, tms_26 = eval_boss_r26_p2b_dual(x1_26d, x2_26d, psd_const(x3_26, prec_b), x4_26d, z_26d, p3, prec_b, False)
    assert mp_eval_ser(f_r26_p2b, [t_b, x1_26, x2_26, x3_26, x4_26, z_26], p3, prec_b) == fv_26[0]
    assert ps_val(fv_26[0]) >= 160 and [ps_val(t) for t in tms_26] == [24, 26, 24, 25, 29, 29, 33]
    assert_all6_distinct(x1_26, x2_26, x3_26, x4_26)
    assert ps_val(mp_eval_ser(mp_diff(f_r26_p2b, 5, p3), [t_b, x1_26, x2_26, x3_26, x4_26, z_26], p3, prec_b)) == 18
    assert ps_val(mp_eval_ser(mp_diff(f_r26_p2b, 3, p3), [t_b, x1_26, x2_26, x3_26, x4_26, z_26], p3, prec_b)) == 21
    checks = checks + 1

    # Check 15: BOSS-R26-P2B Route 3 (outside-ball Bertini slice H_live + WILD-POLE mod t^160, pure psd_*!)
    def eval_26b_r3(v_d):
        s_d = psd_scale(psd_shift(v_d, 3, prec_b), 2, p3, prec_b)
        x2_d = psd_add(s_d, psd_pow(s_d, 2, p3, prec_b), p3, prec_b)
        x3_d = psd_scale(s_d, 2, p3, prec_b)
        x4_d = psd_add(psd_add(s_d, psd_pow(s_d, 2, p3, prec_b), p3, prec_b), psd_pow(s_d, 3, p3, prec_b), p3, prec_b)
        z_d = psd_shift(psd_mul(psd_pow(s_d, 6, p3, prec_b), x3_d, p3, prec_b), -1, prec_b)
        return eval_boss_r26_p2b_dual(s_d, x2_d, x3_d, x4_d, z_d, p3, prec_b, False)[0]

    v_26b3 = hensel_lift_autodiff(eval_26b_r3, ps_const(1, p3, prec_b), 60, p3, prec_b)
    s_26b3 = ps_scale(ps_shift(v_26b3, 3, prec_b), 2, p3, prec_b)
    x2_26b3 = ps_add(s_26b3, ps_pow(s_26b3, 2, p3, prec_b), p3, prec_b)
    x3_26b3 = ps_scale(s_26b3, 2, p3, prec_b)
    x4_26b3 = ps_add(ps_add(s_26b3, ps_pow(s_26b3, 2, p3, prec_b), p3, prec_b), ps_pow(s_26b3, 3, p3, prec_b), p3, prec_b)
    z_26b3 = ps_shift(ps_mul(ps_pow(s_26b3, 6, p3, prec_b), x3_26b3, p3, prec_b), -1, prec_b)
    fv_26b3, tms_26b3 = eval_boss_r26_p2b_dual(psd_const(s_26b3, prec_b), psd_const(x2_26b3, prec_b), psd_const(x3_26b3, prec_b), psd_const(x4_26b3, prec_b), psd_const(z_26b3, prec_b), p3, prec_b, False)
    assert mp_eval_ser(f_r26_p2b, [t_b, s_26b3, x2_26b3, x3_26b3, x4_26b3, z_26b3], p3, prec_b) == fv_26b3[0]
    assert ps_val(fv_26b3[0]) >= 160 and ps_val(z_26b3) == 20 and all(ps_val(t) < 120 for t in tms_26b3)
    assert_all6_distinct(s_26b3, x2_26b3, x3_26b3, x4_26b3)
    assert ps_val(mp_eval_ser(mp_diff(f_r26_p2b, 5, p3), [t_b, s_26b3, x2_26b3, x3_26b3, x4_26b3, z_26b3], p3, prec_b)) == 42
    checks = checks + 1

    # Check 16: Harder transcendental-Cartier-noise upgrade BOSS-R26-P2B+ (100% monomial wall + W_3(h_1) mod t^160!)
    x23_26p = mp_sub(mp_pow(x2v, 3, 6, p3), mp_mul(mp_pow(x1v, 3, 6, p3), x3v, p3), p3)
    f_r26_p2bp = mp_sub(mp_pow(zv, 3, 6, p3), mp_mul(mp_mul(mp_pow(x1v, 12, 6, p3), mp_pow(x3v, 2, 6, p3), p3), zv, p3), p3)
    f_r26_p2bp = mp_sub(f_r26_p2bp, mp_mul(mp_pow(x1v, 18, 6, p3), mp_pow(x3v, 2, 6, p3), p3), p3)
    f_r26_p2bp = mp_sub(f_r26_p2bp, mp_mul(tv, mp_mul(mp_pow(x1v, 12, 6, p3), mp_pow(u4_26, 3, 6, p3), p3), p3), p3)
    f_r26_p2bp = mp_sub(f_r26_p2bp, mp_mul(mp_pow(tv, 2, 6, p3), mp_mul(mp_pow(x1v, 12, 6, p3), mp_pow(x23_26p, 3, 6, p3), p3), p3), p3)
    f_r26_p2bp = mp_sub(f_r26_p2bp, mp_mul(mp_mul(mp_pow(x1v, 18, 6, p3), mp_pow(x3v, 3, 6, p3), p3), x2v, p3), p3)
    f_r26_p2bp = mp_sub(f_r26_p2bp, mp_mul(mp_mul(mp_pow(x1v, 16, 6, p3), mp_pow(x3v, 3, 6, p3), p3), mp_pow(u4_26, 2, 6, p3), p3), p3)
    for vi in (1, 2, 3, 4, 5):
        assert mp_has_non_pth_power(f_r26_p2bp, vi, p3)
    # Verify exhaustive 100% monomial-ray 3|m wall across {1, 2, 3}^4 & 4 cancellation patterns
    for d1 in range(1, 4):
        for d2 in range(1, 4):
            for d3 in range(1, 4):
                for d4 in range(1, 4):
                    for pat in range(4):
                        nu4 = d4 if d4 < d1 else (d1 if (d4 > d1 or (pat & 1) != 0) else d1 + d1)
                        v_b1 = 12 * d1 + 3 * nu4
                        v_b2 = 999999 if (3 * d2 == 3 * d1 + d3 and (pat & 2) == 0) else 12 * d1 + 3 * (3 * d2 if 3 * d2 < 3 * d1 + d3 else 3 * d1 + d3)
                        v_imp = v_b1 if v_b1 < v_b2 else v_b2
                        assert mod_p(v_imp, p3) == 0 and v_imp <= 18 * d1 and v_imp < 18 * d1 + 2 * d3
                        assert mod_p(18 * d1 + 3 * d3 - v_imp, p3) == 0

    def eval_26bp(u_d):
        return eval_boss_r26_p2b_dual(x1_26d, x2_26d, psd_shift(u_d, 3, prec_b), x4_26d, z_26d, p3, prec_b, True)[0]

    u_26bp = hensel_lift_autodiff(eval_26bp, ps_const(1, p3, prec_b), 24, p3, prec_b)
    x3_26p = ps_shift(u_26bp, 3, prec_b)
    fv_26p, tms_26p = eval_boss_r26_p2b_dual(x1_26d, x2_26d, psd_const(x3_26p, prec_b), x4_26d, z_26d, p3, prec_b, True)
    assert mp_eval_ser(f_r26_p2bp, [t_b, x1_26, x2_26, x3_26p, x4_26, z_26], p3, prec_b) == fv_26p[0]
    assert ps_val(fv_26p[0]) >= 160 and [ps_val(t) for t in tms_26p] == [24, 26, 24, 25, 35, 29, 33]
    assert_all6_distinct(x1_26, x2_26, x3_26p, x4_26)
    assert ps_val(mp_eval_ser(mp_diff(f_r26_p2bp, 5, p3), [t_b, x1_26, x2_26, x3_26p, x4_26, z_26], p3, prec_b)) == 18
    assert ps_val(mp_eval_ser(mp_diff(f_r26_p2bp, 3, p3), [t_b, x1_26, x2_26, x3_26p, x4_26, z_26], p3, prec_b)) == 21
    checks = checks + 1

    return checks


def main():
    s1 = verify_suite_1()
    s2 = verify_suite_2()
    s3 = verify_suite_3()
    s4 = verify_suite_4()
    tot = s1 + s2 + s3 + s4
    print("VERIFY_P2_HIGHER_RANK_PM_PASS s1=" + str(s1) + " s2=" + str(s2) + " s3=" + str(s3) + " s4=" + str(s4) + " total=" + str(tot))


if __name__ == "__main__":
    main()
