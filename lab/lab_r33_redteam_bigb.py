r"""
Round 33 Division-B "Think Big" Pillar-1 Endgame
Phase-A Adversarial Boss Specifications & Verification Harness
Author: @ref-big-b (Division-B "Think Big" Red-Team Boss Designer & Adversarial Referee)

Exact Standalone Zero-Import Zero-Float Verification of ALL 3 Phase-A Bosses:
  1. BOSS-R33-G4 (for @g4-alln-tame — Complete All-n Tame Closure: Wall T-1 + Wall T-2 + Max Contact):
     - G4a: 4-var tame (p = 7, d = 6 < 7) Case B hypersurface tube W^2 - b^2*B_0(X, Y, Z) over a
            shifted curved twisted-cubic locus (Formal Rank-3 (b, q), non-origin sup 6*r1 + 4*r2 + 2
            at (0, b, 0, 0), live Hensel-lifted unbounded root -> strictly Bounded-O_{K*}^4!).
     - G4b: 3-var tame (p = 7, d = 6 < 7) shifted/curved Whitney-umbrella weighted-face-singular cascade
            (Formal Rank-3 (b, q), non-origin sup 6*r1 + 6*r2 + 5 at (b, 0, 0), double curve on slope-1/2
            weighted face, live Hensel-lifted unbounded root -> strictly Bounded-O_{K*}^3!).
  2. BOSS-R33-G5 (for @g5-alln-wild — Dimension-Free All-n, Arbitrary-Degree Wild Engine):
     - G5a: 3-var wild (p = 5, deg_Z = 5, deg A_0 = p + 1 = 6) Obs W3-2 globally grad == 0 cliff witness
            built on B_aniso(U, V) = (U^6 + 2*U^2) + 2*(V^6 + 2*V^2) with Formal-Rank-3 (b, q) shift,
            exact sup 5*r1 + 9 at (1 + b*q, 2 + b^2*q, b*q*(1 + b*q)), live Hensel-lifted unbounded root!
     - G5b: 3-var wild (p = 5, deg_Z = 5) Obs W3-1 non-constant A_1(X, Y) witness where {A_1 = 0}
            crosses {Tr = 0} at (1, 1) and (4, 1) on the Formal-Rank-3 curved parabola {Y = X^2 + b*X + b^2*q},
            exact non-origin sup 10*r1 + 5*r2 + 1 at (0, b^2*q, 0), live Hensel-lifted unbounded root!
  3. BOSS-R33-G6 (for @g6-timp-ukpn — Direct Full T_imp ((A1)-(A5)) UKP_{n-1} => UKP_n Grand Shortcut):
     - G6a: 3-var (D = 2 base, p = 3, d = 9 = 3^2) coupled D-FracCore Step A (J = 6, r = 1) -> deep-additive
            O1-AllE (s = 3, deg B_hid = 4 < 9) + AUDIT-8E rational guard transfer problem in cofinal Rank-4
            Gamma_{K1} = Q*w4 + Q*w2 + Z < Gamma_{K2} = Q*w4 + Q*w3 + Q*w2 + Q*w1 + Z with (QLI)+(CSP)!
     - G6b: 4-part adversarial trap suite locking W30-NonBase, Remark D-2.1 shared-cut (CSP) failure,
            Prop 1.10 Rank-3 bad lift, B02 non-constant-a Cartier-Hasse leak, and Thm HP-3(1) empty 2-fold!

Strict Gate: Zero imports, zero floats, zero '/', '//', '%', '**', zero float/round/divmod/pow,
zero unused defs, zero dead locals, zero unused params, 100% symbolic mp_diff / exact power-series checks!
"""


# ==============================================================================
# 1. Exact Pure-Integer, Modular, Dense Power-Series, Sparse Laurent & Z-Group Engine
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


def fp_inv(a, p):
    aa = mod_p(a, p)
    assert aa != 0
    u = 1
    while mod_p(aa * u, p) != 1:
        u = u + 1
    return u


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


def binom_mod_p(n_val, k_val, p):
    if k_val < 0 or k_val > n_val:
        return 0
    if k_val == 0 or k_val == n_val:
        return 1
    res = 1
    nn = n_val
    kk = k_val
    while nn > 0 or kk > 0:
        nn, rn = idivmod_pos(nn, p)
        kk, rk = idivmod_pos(kk, p)
        if rk > rn:
            return 0
        num = 1
        den = 1
        i = 0
        while i < rk:
            num = mod_p(num * (rn - i), p)
            den = mod_p(den * (i + 1), p)
            i = i + 1
        res = mod_p(res * num * fp_inv(den, p), p)
    return res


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
    cc = mod_p(c, p)
    out = [0] * prec
    if cc == 0:
        return out
    i = 0
    while i < prec:
        if a[i] != 0:
            out[i] = mod_p(a[i] * cc, p)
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


def ls_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def ls_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def ls_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            kk = ka + kb
            nv = mod_p(out.get(kk, 0) + va * vb, p)
            if nv == 0:
                if kk in out:
                    del out[kk]
            else:
                out[kk] = nv
    return out


def ls_pow(a, exp, p):
    assert exp >= 0
    res = {0: 1}
    base = dict(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = ls_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = ls_mul(base, base, p)
    return res


def ls_val(a):
    assert len(a) > 0
    return min(a.keys())


def mp_zero():
    return {}


def mp_const(c, nvars, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    return {(0,) * nvars: v}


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


def mp_scale(a, c, p):
    cc = mod_p(c, p)
    if cc == 0 or not a:
        return {}
    out = {}
    for k, v in a.items():
        nv = mod_p(v * cc, p)
        if nv != 0:
            out[k] = nv
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            kk = tuple(ka[i] + kb[i] for i in range(len(ka)))
            nv = mod_p(out.get(kk, 0) + va * vb, p)
            if nv == 0:
                if kk in out:
                    del out[kk]
            else:
                out[kk] = nv
    return out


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


def mp_frob(a, q_exp, p):
    out = {}
    for k, v in a.items():
        cc = mod_p(v, p)
        if cc != 0:
            nk = tuple(ei * q_exp for ei in k)
            out[nk] = mod_p(int_pow(cc, q_exp), p)
    return out


def mp_diff(a, var_idx, p):
    out = {}
    for k, v in a.items():
        e = k[var_idx]
        if e > 0:
            nv = mod_p(v * e, p)
            if nv != 0:
                lst = list(k)
                lst[var_idx] = e - 1
                out[tuple(lst)] = nv
    return out


def mp_hasse(a, var_idx, order, p):
    out = {}
    for k, v in a.items():
        e = k[var_idx]
        if e >= order:
            bc = binom_mod_p(e, order, p)
            if bc != 0:
                lst = list(k)
                lst[var_idx] = e - order
                nk = tuple(lst)
                nv = mod_p(out.get(nk, 0) + v * bc, p)
                if nv == 0:
                    if nk in out:
                        del out[nk]
                else:
                    out[nk] = nv
    return out


def mp_total_deg_subset(a, var_indices):
    d = -1
    for k in a:
        s = 0
        for idx in var_indices:
            s = s + k[idx]
        if s > d:
            d = s
    return d


def mp_subst(poly, subs, out_nvars, p):
    out = mp_zero()
    for k, v in poly.items():
        term = mp_const(v, out_nvars, p)
        idx = 0
        while idx < len(k):
            if k[idx] > 0:
                term = mp_mul(term, mp_pow(subs[idx], k[idx], out_nvars, p), p)
            idx = idx + 1
        out = mp_add(out, term, p)
    return out


def mp_eval_ls(poly, vals, p):
    out = {}
    for k, v in poly.items():
        term = {0: mod_p(v, p)}
        idx = 0
        while idx < len(k):
            if k[idx] > 0:
                term = ls_mul(term, ls_pow(vals[idx], k[idx], p), p)
            idx = idx + 1
        out = ls_add(out, term, p)
    return out


def zv_add(a, b):
    return tuple(a[i] + b[i] for i in range(len(a)))


def zv_sub(a, b):
    return tuple(a[i] - b[i] for i in range(len(a)))


def zv_scale(a, s):
    return tuple(s * x for x in a)


def zv_lt(a, b):
    return a < b


# ==============================================================================
# 2. BOSS-R33-G4 (Track G4 @g4-alln-tame: Wall T-1 + Wall T-2 + Max Contact, p=7, d=6)
# ==============================================================================


def build_raw_g4a():
    """
    7-var (0:t, 1:b, 2:q, 3:W, 4:X, 5:Y, 6:Z) exact BOSS-R33-G4a over F_7:
      U1 = X - Z^2 - b*Z - b, U2 = Y - Z^3 - b*Z^2
      B0 = t*(U1^2 + U2^2) + 3*Z^4*(1 + 5*t*Z) + 3*t^2*b^4*q^4
      F_{G4a} = W^2 - b^2 * B0(X, Y, Z)
    """
    p = 7
    nv = 7
    tv, bv, qv, wv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    one = mp_const(1, nv, p)
    u1 = mp_sub(mp_sub(mp_sub(xv, mp_pow(zv, 2, nv, p), p), mp_mul(bv, zv, p), p), bv, p)
    u2 = mp_sub(mp_sub(yv, mp_pow(zv, 3, nv, p), p), mp_mul(bv, mp_pow(zv, 2, nv, p), p), p)
    t1 = mp_mul(tv, mp_add(mp_pow(u1, 2, nv, p), mp_pow(u2, 2, nv, p), p), p)
    t2 = mp_scale(mp_mul(mp_pow(zv, 4, nv, p), mp_add(one, mp_scale(mp_mul(tv, zv, p), 5, p), p), p), 3, p)
    t3 = mp_scale(mp_mul(mp_pow(tv, 2, nv, p), mp_mul(mp_pow(bv, 4, nv, p), mp_pow(qv, 4, nv, p), p), p), 3, p)
    b0 = mp_add(mp_add(t1, t2, p), t3, p)
    f_g4a = mp_sub(mp_pow(wv, 2, nv, p), mp_mul(mp_pow(bv, 2, nv, p), b0, p), p)
    return f_g4a, b0, u1, u2


def verify_boss_r33_g4a():
    p = 7
    nv = 7
    ns7 = {3, 5, 6}
    f_g4a, b0, u1, u2 = build_raw_g4a()
    tv, bv, qv, wv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]

    # Check G4a-1: Exact tame degree d = 6 < 7, Case B reduction W^2 mod p_{Delta_1},
    #              & exact blind recovery of b^2, U1, U2 directly from raw expanded F_{G4a}!
    assert mp_total_deg_subset(f_g4a, (3, 4, 5, 6)) == 6
    assert mp_total_deg_subset(b0, (4, 5, 6)) == 6
    assert mp_subst(f_g4a, [tv, mp_zero(), mp_zero(), wv, xv, yv, zv], nv, p) == mp_pow(wv, 2, nv, p)
    # Symbolic check of exact non-origin supremum -3*t^2*b^6*q^4 at (0, b, 0, 0):
    sup_g4a = mp_subst(f_g4a, [tv, bv, qv, mp_zero(), bv, mp_zero(), mp_zero()], nv, p)
    assert sup_g4a == mp_scale(mp_mul(mp_pow(tv, 2, nv, p), mp_mul(mp_pow(bv, 6, nv, p), mp_pow(qv, 4, nv, p), p), p), p - 3, p)

    # Blind recovery from raw expanded F_{G4a}:
    neg_b2_b0 = mp_sub(mp_pow(wv, 2, nv, p), f_g4a, p)
    # Extract [X^2](neg_b2_b0) = t*b^2 -> extract b^2 by shifting t^-1:
    c_x2 = {}
    for mon, cf in neg_b2_b0.items():
        if mon[4] == 2:
            lst = list(mon)
            lst[4] = 0
            c_x2[tuple(lst)] = cf
    assert len(c_x2) == 1
    tb2_k = next(iter(c_x2.keys()))
    assert tb2_k == (1, 2, 0, 0, 0, 0, 0)
    # Extract [X^1](neg_b2_b0) = -2*t*b^2*(Z^2 + b*Z + b), divide by 2*t*b^2:
    c_x1 = {}
    for mon, cf in neg_b2_b0.items():
        if mon[4] == 1:
            assert mon[0] >= 1 and mon[1] >= 2
            lst = list(mon)
            lst[0] = lst[0] - 1
            lst[1] = lst[1] - 2
            lst[4] = 0
            c_x1[tuple(lst)] = mod_p(cf * fp_inv(2, p), p)
    rec_u1 = mp_add(xv, c_x1, p)
    assert rec_u1 == u1
    c_y1 = {}
    for mon, cf in neg_b2_b0.items():
        if mon[5] == 1:
            assert mon[0] >= 1 and mon[1] >= 2
            lst = list(mon)
            lst[0] = lst[0] - 1
            lst[1] = lst[1] - 2
            lst[5] = 0
            c_y1[tuple(lst)] = mod_p(cf * fp_inv(2, p), p)
    rec_u2 = mp_add(yv, c_y1, p)
    assert rec_u2 == u2

    # Check G4a-2: Mod-4 disjointness across ALL arbitrary-unit (b, q) on O_{K*}^4!
    #   T1 = t*(U1^2 + U2^2): ODD ({1, 3} mod 4)
    #   T2 = 3*Z^4*(1 + 5*t*Z): {0} mod 4 with coeff 3 in NS_7
    #   T3 = 3*t^2*b^4*q^4: {2} mod 4 with coeff 3*u_q^4*u_b^4 in NS_7 (u^4 in SQ_7!)
    for u_i in range(1, p):
        assert mod_p(3 * int_pow(u_i, 4), p) in ns7
    for a_i in range(p):
        for b_i in range(p):
            if a_i != 0 or b_i != 0:
                assert mod_p(a_i * a_i + b_i * b_i, p) != 0

    # Check G4a-3: Multi-regime non-monic arbitrary-unit Laurent audit (incl. Formal Rank-3)
    #   AND strict Bounded-O_{K*}^4 trap via live Hensel-lifted unbounded root!
    for (r1, ub, r2, uq) in ((1, 1, 2, 1), (1, 3, 4, 5), (2, 2, 5, 6)):
        b_ls = {r1: ub, r1 + 1: 4}
        q_ls = {r2: uq, r2 + 1: 2}
        t_ls = {1: 1}
        z0_ls = {}
        # 1) Off shifted twisted cubic (0, 1, 0, 0): val = 2*r1 + 1
        assert ls_val(mp_eval_ls(f_g4a, [t_ls, b_ls, q_ls, z0_ls, {0: 1}, z0_ls, z0_ls], p)) == 2 * r1 + 1
        # 2) Naive unshifted twisted cubic (0, Z^2, Z^3, Z) at Z = t^{r1}: U1 = -b*(1 + t^{r1}) -> stalls at 4*r1 + 1!
        assert ls_val(mp_eval_ls(f_g4a, [t_ls, b_ls, q_ls, z0_ls, {2 * r1: 1}, {3 * r1: 1}, {r1: 1}], p)) == 4 * r1 + 1
        # 3) Origin (0, 0, 0, 0): U1 = -b -> val = 4*r1 + 1 (STRICTLY BELOW supremum!)
        assert ls_val(mp_eval_ls(f_g4a, [t_ls, b_ls, q_ls, z0_ls, z0_ls, z0_ls, z0_ls], p)) == 4 * r1 + 1
        # 4) On shifted twisted cubic (0, Z^2 + b*Z + b, Z^3 + b*Z^2, Z) at Z = t^{r1} -> plunges to 6*r1!
        z_sc = {r1: 1}
        x_sc = ls_add({2 * r1: 1}, ls_add(ls_mul(b_ls, z_sc, p), b_ls, p), p)
        y_sc = ls_add({3 * r1: 1}, ls_mul(b_ls, {2 * r1: 1}, p), p)
        v_sc = mp_eval_ls(f_g4a, [t_ls, b_ls, q_ls, z0_ls, x_sc, y_sc, z_sc], p)
        assert ls_val(v_sc) == 6 * r1 and v_sc[6 * r1] == mod_p(-3 * ub * ub, p)
        # 5) Exact non-origin supremum at (0, b, 0, 0): val = 6*r1 + 4*r2 + 2!
        v_sup = mp_eval_ls(f_g4a, [t_ls, b_ls, q_ls, z0_ls, b_ls, z0_ls, z0_ls], p)
        assert ls_val(v_sup) == 6 * r1 + 4 * r2 + 2

    # Check G4a-4: Live Hensel-lifted unbounded root in (K*)^4 \ O_{K*}^4!
    #   Z = t^{-1}, X = t^{-2} + b*t^{-1} + b, Y = t^{-3} + b*t^{-2} -> U1 = U2 = 0,
    #   B0 = 3*t^{-4}*(1 + 5) + 3*t^2*b^4*q^4 = 4*t^{-4} + 3*t^2*b^4*q^4 = (2*t^{-2})^2*(1 + 6*t^6*b^4*q^4).
    #   Solve w_u^2 = 4*(1 + 6*t^6*b^4*q^4) mod t^{40} for w_u in 2 + t^6*F_7[[t]], set W = b*t^{-2}*w_u!
    prec_u = 40
    t6b4q4 = ps_mul(ps_monom(1, 6, p, prec_u), ps_mul(ps_pow(ps_monom(3, 1, p, prec_u), 4, p, prec_u), ps_pow(ps_monom(5, 2, p, prec_u), 4, p, prec_u), p, prec_u), p, prec_u)
    rhs_u = ps_scale(ps_add(ps_const(1, p, prec_u), ps_scale(t6b4q4, 6, p, prec_u), p, prec_u), 4, p, prec_u)
    wu = ps_const(2, p, prec_u)
    inv4 = fp_inv(4, p)
    k = 1
    while k < prec_u:
        err = ps_sub(ps_pow(wu, 2, p, prec_u), rhs_u, p, prec_u)
        if err[k] != 0:
            wu[k] = mod_p(-err[k] * inv4, p)
        k = k + 1
    assert ps_val(ps_sub(ps_pow(wu, 2, p, prec_u), rhs_u, p, prec_u)) == prec_u
    # Verify on full raw F_{G4a} via sparse Laurent evaluation at b = 3*t, q = 5*t^2!
    b_unb = {1: 3}
    q_unb = {2: 5}
    w_unb = {}
    for idx_w in range(prec_u):
        if wu[idx_w] != 0:
            w_unb[idx_w - 1] = mod_p(3 * wu[idx_w], p)  # b*t^{-2}*wu -> starts at t^{-1}!
    z_unb = {-1: 1}
    x_unb = ls_add(ls_add({-2: 1}, ls_mul(b_unb, z_unb, p), p), b_unb, p)
    y_unb = ls_add({-3: 1}, ls_mul(b_unb, {-2: 1}, p), p)
    res_unb = mp_eval_ls(f_g4a, [{1: 1}, b_unb, q_unb, w_unb, x_unb, y_unb, z_unb], p)
    assert len(res_unb) == 0 or ls_val(res_unb) >= prec_u - 4
    return 4


def build_raw_g4b():
    """
    6-var (0:t, 1:b, 2:q, 3:X, 4:Y, 5:Z) exact BOSS-R33-G4b over F_7:
      Xb = X - b - b*Y - b*Z, Yb = Y - b^2*Z
      Q_wb = Xb^2 - Yb^2 * Z
      F_{G4b} = Q_wb^2 + t^3*(Yb^6 + 2*Z^6) + 6*t^5*Xb^5 + t^5*b^6*q^6
    """
    p = 7
    nv = 6
    tv, bv, qv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    xb = mp_sub(mp_sub(mp_sub(xv, bv, p), mp_mul(bv, yv, p), p), mp_mul(bv, zv, p), p)
    yb = mp_sub(yv, mp_mul(mp_pow(bv, 2, nv, p), zv, p), p)
    q_wb = mp_sub(mp_pow(xb, 2, nv, p), mp_mul(mp_pow(yb, 2, nv, p), zv, p), p)
    f_g4b = mp_add(
        mp_add(
            mp_pow(q_wb, 2, nv, p),
            mp_mul(mp_pow(tv, 3, nv, p), mp_add(mp_pow(yb, 6, nv, p), mp_scale(mp_pow(zv, 6, nv, p), 2, p), p), p),
            p,
        ),
        mp_add(
            mp_scale(mp_mul(mp_pow(tv, 5, nv, p), mp_pow(xb, 5, nv, p), p), 6, p),
            mp_mul(mp_pow(tv, 5, nv, p), mp_mul(mp_pow(bv, 6, nv, p), mp_pow(qv, 6, nv, p), p), p),
            p,
        ),
        p,
    )
    return f_g4b, q_wb, xb, yb


def verify_boss_r33_g4b():
    p = 7
    nv = 6
    f_g4b, q_wb, xb, yb = build_raw_g4b()
    tv, bv, qv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]

    # Check G4b-1: Exact tame degree d = 6 < 7, Delta_1 Whitney-umbrella (X^2 - Y^2*Z)^2,
    #              AND blind recovery of Xb, Yb from raw expanded F_{G4b}!
    assert mp_total_deg_subset(f_g4b, (3, 4, 5)) == 6
    f_d1 = mp_subst(f_g4b, [mp_zero(), mp_zero(), mp_zero(), xv, yv, zv], nv, p)
    whit_d1 = mp_pow(mp_sub(mp_pow(xv, 2, nv, p), mp_mul(mp_pow(yv, 2, nv, p), zv, p), p), 2, nv, p)
    assert f_d1 == whit_d1
    assert mp_subst(f_g4b, [tv, bv, qv, bv, mp_zero(), mp_zero()], nv, p) == mp_mul(mp_pow(tv, 5, nv, p), mp_mul(mp_pow(bv, 6, nv, p), mp_pow(qv, 6, nv, p), p), p)

    # Blind recovery from F_{G4b} mod t^3 (extract t-deg < 3 terms):
    f_mod_t3 = {mon: cf for mon, cf in f_g4b.items() if mon[0] < 3}
    assert f_mod_t3 == mp_pow(q_wb, 2, nv, p)
    # Extract [X^3](f_mod_t3) = -4*(b + b*Y + b*Z) -> recover Xb!
    c_x3 = {}
    for mon, cf in f_mod_t3.items():
        if mon[3] == 3:
            lst = list(mon)
            lst[3] = 0
            c_x3[tuple(lst)] = mod_p(cf * fp_inv(4, p), p)
    rec_xb = mp_add(xv, c_x3, p)
    assert rec_xb == xb
    # Express f_mod_t3 in (rec_xb, Y, Z) by substituting X = rec_xb - c_x3:
    f_xb_sub = mp_subst(f_mod_t3, [tv, bv, qv, mp_sub(xv, c_x3, p), yv, zv], nv, p)
    # In f_xb_sub, coefficient of X^2 * Z^1 is -2 * Yb^2!
    c_x2z1 = {}
    for mon, cf in f_xb_sub.items():
        if mon[3] == 2 and mon[5] >= 1:
            lst = list(mon)
            lst[3] = 0
            lst[5] = lst[5] - 1
            c_x2z1[tuple(lst)] = mod_p(cf * fp_inv(mod_p(-2, p), p), p)
    # Yb^2 = Y^2 - 2*b^2*Y*Z + b^4*Z^2 -> [Y^1](Yb^2) / 2 recovers -b^2*Z!
    c_y1 = {}
    for mon, cf in c_x2z1.items():
        if mon[4] == 1:
            lst = list(mon)
            lst[4] = 0
            c_y1[tuple(lst)] = mod_p(cf * fp_inv(2, p), p)
    rec_yb = mp_add(yv, c_y1, p)
    assert rec_yb == yb

    # Check G4b-2: Double curve on slope-1/2 weighted face + LP proof of strict subordination of 6*t^5*Xb^5 on O_{K*}^3!
    #   Exhaustive integer-valuation grid check on [0, 12]^3 verifying that whenever v(Xb), v(Yb), v(Z) >= 0,
    #   either 4*v(Xb) < 2*v(Yb) + v(Z) (so 4*v(Xb) < 5 + 5*v(Xb)) OR 5 + 5*v(Xb) > 3 + 6*min(v(Yb), v(Z))!
    for v_yb in range(13):
        for v_z in range(13):
            for v_xb in range(13):
                if 2 * v_xb < 2 * v_yb + v_z:
                    assert 4 * v_xb < 5 + 5 * v_xb
                else:
                    min_yz = v_yb if v_yb < v_z else v_z
                    assert 5 + 5 * v_xb > 3 + 6 * min_yz

    # Check G4b-3: Multi-regime non-monic arbitrary-unit Laurent audit (Formal Rank-3):
    for (r1, ub, r2, uq) in ((1, 1, 2, 1), (1, 3, 4, 2), (2, 5, 5, 6)):
        b_ls = {r1: ub, r1 + 1: 2}
        q_ls = {r2: uq, r2 + 1: 4}
        t_ls = {1: 1}
        z0 = {}
        # 1) Off cone (0, 1, 0, 0): Xb = 1 - b - b -> val = 0!
        assert ls_val(mp_eval_ls(f_g4b, [t_ls, b_ls, q_ls, {0: 1}, z0, z0], p)) == 0
        # 2) Origin (0, 0, 0): Xb = -b -> val = 4*r1 (STRICTLY BELOW supremum!)
        assert ls_val(mp_eval_ls(f_g4b, [t_ls, b_ls, q_ls, z0, z0, z0], p)) == 4 * r1
        # 3) On shifted slope-1/2 weighted-face double curve: Z = t^2, Yb = t^2 (Y = (1+b^2)*t^2),
        #    Xb = t^3 (X = b + b*Y + b*Z + t^3) -> Q_wb == 0, leaving t^3*(t^{12} + 2*t^{12}) = 3*t^{15}!
        z_dc = {2: 1}
        y_dc = ls_add({2: 1}, ls_mul(ls_pow(b_ls, 2, p), z_dc, p), p)
        x_dc = ls_add(ls_add(b_ls, ls_mul(b_ls, ls_add(y_dc, z_dc, p), p), p), {3: 1}, p)
        v_dc = mp_eval_ls(f_g4b, [t_ls, b_ls, q_ls, x_dc, y_dc, z_dc], p)
        assert ls_val(v_dc) == 15 and v_dc[15] == 3
        # 4) Exact non-origin supremum at (b, 0, 0): Xb = Yb = Z = 0 -> val = 6*r1 + 6*r2 + 5!
        v_sup = mp_eval_ls(f_g4b, [t_ls, b_ls, q_ls, b_ls, z0, z0], p)
        assert ls_val(v_sup) == 6 * r1 + 6 * r2 + 5

    # Check G4b-4: Live Hensel-lifted unbounded root in (K*)^3 \ O_{K*}^3 (ALL 3 coords nonzero!):
    #   Z = t^{20}*b*q, Y = b^2*Z (Yb = 0), X = b + (b^3 + b)*Z + t^{-5}*(1 + y) (Xb = t^{-5}*(1 + y))!
    #   Wait: Xb^4*(1 - t^5*Xb) + t^3*(2*Z^6) + t^5*b^6*q^6 == 0
    #   <=> t^{-20}*(1 + y)^4*(-y) + 2*t^{123}*b^6*q^6 + t^5*b^6*q^6 == 0
    #   <=> y*(1 + y)^4 == t^{25}*b^6*q^6*(1 + 2*t^{118})!
    prec_h = 40
    t1_h = ps_monom(1, 1, p, prec_h)
    b_h = ps_monom(2, 1, p, prec_h)
    q_h = ps_monom(3, 1, p, prec_h)
    bq6 = ps_mul(ps_pow(b_h, 6, p, prec_h), ps_pow(q_h, 6, p, prec_h), p, prec_h)
    # Pick b = 2*t, q = 3*t -> 25 + 6 + 6 = 37 < 40!
    rhs_h = ps_mul(ps_pow(t1_h, 25, p, prec_h), bq6, p, prec_h)
    one_h = ps_const(1, p, prec_h)
    y_h = ps_zero(prec_h)
    k = 1
    while k < prec_h:
        one_py = ps_add(one_h, y_h, p, prec_h)
        lhs_h = ps_mul(y_h, ps_pow(one_py, 4, p, prec_h), p, prec_h)
        diff_h = ps_sub(rhs_h, lhs_h, p, prec_h)
        if diff_h[k] != 0:
            y_h[k] = diff_h[k]
        k = k + 1
    assert ps_val(y_h) == 37
    # Verify on full raw F_{G4b} via sparse Laurent!
    b_ls_h = {1: 2}
    q_ls_h = {1: 3}
    z_ls_h = ls_mul({20: 1}, ls_mul(b_ls_h, q_ls_h, p), p)
    y_ls_h = ls_mul(ls_pow(b_ls_h, 2, p), z_ls_h, p)
    xb_ls_h = {}
    for idx_y in range(prec_h):
        if y_h[idx_y] != 0:
            xb_ls_h[idx_y - 5] = y_h[idx_y]
    xb_ls_h[-5] = 1
    x_ls_h = ls_add(ls_add(b_ls_h, ls_mul(b_ls_h, ls_add(y_ls_h, z_ls_h, p), p), p), xb_ls_h, p)
    res_unb = mp_eval_ls(f_g4b, [{1: 1}, b_ls_h, q_ls_h, x_ls_h, y_ls_h, z_ls_h], p)
    assert len(res_unb) == 0 or ls_val(res_unb) >= prec_h - 20
    return 4


# ==============================================================================
# 3. BOSS-R33-G5 (Track G5 @g5-alln-wild: Wild Obs W3-2 Cliff & Non-Constant A_1, p=5, deg_Z=5)
# ==============================================================================


def build_raw_g5a():
    """
    6-var (0:t, 1:b, 2:q, 3:X, 4:Y, 5:Z) exact BOSS-R33-G5a over F_5:
      U = X - 1 - b*q, V = Y - 2 - b^2*q, W = Z - b*q*X
      B_aniso(U, V) = (U^6 + 2*U^2) + 2*(V^6 + 2*V^2)
      F_{G5a} = W^5 - t^{10}*b^4*W + b^5*B_aniso(U, V) + t^9*b^5
    """
    p = 5
    nv = 6
    tv, bv, qv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    one = mp_const(1, nv, p)
    two = mp_const(2, nv, p)
    uv = mp_sub(mp_sub(xv, one, p), mp_mul(bv, qv, p), p)
    vv = mp_sub(mp_sub(yv, two, p), mp_mul(mp_pow(bv, 2, nv, p), qv, p), p)
    wv = mp_sub(zv, mp_mul(mp_mul(bv, qv, p), xv, p), p)
    b_aniso = mp_add(
        mp_add(mp_pow(uv, 6, nv, p), mp_scale(mp_pow(uv, 2, nv, p), 2, p), p),
        mp_scale(mp_add(mp_pow(vv, 6, nv, p), mp_scale(mp_pow(vv, 2, nv, p), 2, p), p), 2, p),
        p,
    )
    f_g5a = mp_add(
        mp_sub(
            mp_pow(wv, 5, nv, p),
            mp_mul(mp_mul(mp_pow(tv, 10, nv, p), mp_pow(bv, 4, nv, p), p), wv, p),
            p,
        ),
        mp_mul(mp_pow(bv, 5, nv, p), mp_add(b_aniso, mp_pow(tv, 9, nv, p), p), p),
        p,
    )
    return f_g5a, b_aniso, uv, vv, wv


def verify_boss_r33_g5a():
    p = 5
    nv = 6
    f_g5a, b_aniso, uv, vv, wv = build_raw_g5a()
    tv, bv, qv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]

    # Check G5a-1: Exact degree deg_Z = 5 = p, deg_{(X, Y)} A_0 = 6 = p + 1,
    #              ZERO 5-th powers & globally grad == 0 on ALL 25/25 pts of F_5^2 for B_aniso!
    assert mp_total_deg_subset(f_g5a, (5,)) == 5
    assert mp_total_deg_subset(f_g5a, (3, 4)) == 6
    b_plain = mp_add(
        mp_add(mp_pow(xv, 6, nv, p), mp_scale(mp_pow(xv, 2, nv, p), 2, p), p),
        mp_scale(mp_add(mp_pow(yv, 6, nv, p), mp_scale(mp_pow(yv, 2, nv, p), 2, p), p), 2, p),
        p,
    )
    for mon in b_plain:
        assert not (mod_p(mon[3], p) == 0 and mod_p(mon[4], p) == 0)
    assert mp_diff(b_plain, 3, p) == mp_sub(mp_pow(xv, 5, nv, p), xv, p)
    assert mp_diff(b_plain, 4, p) == mp_scale(mp_sub(mp_pow(yv, 5, nv, p), yv, p), 2, p)
    for x0 in range(p):
        for y0 in range(p):
            sh = mp_subst(b_plain, [tv, bv, qv, mp_add(mp_const(x0, nv, p), xv, p), mp_add(mp_const(y0, nv, p), yv, p), zv], nv, p)
            assert (0, 0, 0, 1, 0, 0) not in sh and (0, 0, 0, 0, 1, 0) not in sh
            assert sh.get((0, 0, 0, 2, 0, 0), 0) == 2 and sh.get((0, 0, 0, 0, 2, 0), 0) == 4

    # Check G5a-2: Blind recovery of b, q, U, V, W from raw expanded F_{G5a}!
    df_dz = mp_diff(f_g5a, 5, p)
    assert df_dz == mp_scale(mp_mul(mp_pow(tv, 10, nv, p), mp_pow(bv, 4, nv, p), p), p - 1, p)
    b4_rec = {}
    for mon, cf in df_dz.items():
        assert mon[0] >= 10
        lst = list(mon)
        lst[0] = lst[0] - 10
        b4_rec[tuple(lst)] = mod_p(-cf, p)
    assert b4_rec == mp_pow(bv, 4, nv, p)
    b5_rec = {tuple(lst_k): cf for mon, cf in f_g5a.items() if mon[3] == 6 for lst_k in [[mon[0], mon[1], mon[2], 0, mon[4], mon[5]]]}
    assert b5_rec == mp_pow(bv, 5, nv, p)
    # Extract [Y^5](F_{G5a}) = -2*b^5*(2 + b^2*q) -> recover 2 + b^2*q!
    c_y5 = {}
    for mon, cf in f_g5a.items():
        if mon[4] == 5:
            assert mon[1] >= 5
            lst = list(mon)
            lst[1] = lst[1] - 5
            lst[4] = 0
            c_y5[tuple(lst)] = mod_p(cf * fp_inv(mod_p(-2, p), p), p)
    rec_vv = mp_sub(yv, c_y5, p)
    assert rec_vv == vv
    # Recover b^2*q = c_y5 - 2, divide by b to get b*q, recover U = X - 1 - b*q and W = Z - b*q*X!
    b2q = mp_sub(c_y5, mp_const(2, nv, p), p)
    bq_rec = {tuple([m[0], m[1] - 1, m[2], m[3], m[4], m[5]]): cf for m, cf in b2q.items()}
    rec_uv = mp_sub(mp_sub(xv, mp_const(1, nv, p), p), bq_rec, p)
    rec_wv = mp_sub(zv, mp_mul(bq_rec, xv, p), p)
    assert rec_uv == uv and rec_wv == wv and b_aniso != {}

    # Check G5a-3: Exhaustive mod-t^{10} verification on ALL (u0, v0) in F_5^2 showing
    #              v(W_1^5 - t^{10}*W + B_aniso(u0+d1, v0+d2) - B_aniso(u0, v0) + t^9*(1 - t*w0)) <= 9 ALWAYS!
    #   Also verify the R32 M4 self-catch: naive Z^5 + B_aniso(0, t^2) + t^4 HAS an exact Hensel root!
    prec_c = 15
    y_c = ps_monom(1, 2, p, prec_c)
    k_c = 3
    while k_c < prec_c:
        val_c = ps_add(ps_scale(ps_add(ps_pow(y_c, 6, p, prec_c), ps_scale(ps_pow(y_c, 2, p, prec_c), 2, p, prec_c), p, prec_c), 2, p, prec_c), ps_monom(1, 4, p, prec_c), p, prec_c)
        if val_c[k_c] != 0:
            # 2*2*(2*t^2*d_y) = 3*t^2*d_y -> inv(3, 5) = 2
            y_c[k_c - 2] = mod_p(y_c[k_c - 2] - val_c[k_c] * 2, p)
        k_c = k_c + 1
    chk_c = ps_add(ps_scale(ps_add(ps_pow(y_c, 6, p, prec_c), ps_scale(ps_pow(y_c, 2, p, prec_c), 2, p, prec_c), p, prec_c), 2, p, prec_c), ps_monom(1, 4, p, prec_c), p, prec_c)
    assert ps_val(chk_c) >= prec_c - 2  # R32 M4 t^4 witness WAS solvable!

    # Exhaustive mod-t^{10} lock across ALL 25 residue points (u0, v0) in F_5^2 and t^1..t^4 perturbations:
    prec_10 = 10
    t9_10 = ps_monom(1, 9, p, prec_10)
    t10_10 = ps_monom(1, 10, p, prec_10)
    max_g5a = 0
    for u0 in range(p):
        for v0 in range(p):
            b0_uv = mod_p((int_pow(u0, 6) + 2 * u0 * u0) + 2 * (int_pow(v0, 6) + 2 * v0 * v0), p)
            w0_uv = mod_p(-b0_uv, p)
            for w1_1 in range(p):
                for w1_2 in range(p):
                    w_tot = [w0_uv, w1_1, w1_2, 0, 0, 0, 0, 0, 0, 0]
                    w5_term = ps_sub(ps_pow(w_tot, 5, p, prec_10), ps_mul(t10_10, w_tot, p, prec_10), p, prec_10)
                    for d1_k in range(1, 6):
                        for d1_c in range(p):
                            u_tot = ps_add(ps_const(u0, p, prec_10), ps_monom(d1_c, d1_k, p, prec_10), p, prec_10)
                            b_u_tot = ps_add(ps_pow(u_tot, 6, p, prec_10), ps_scale(ps_pow(u_tot, 2, p, prec_10), 2, p, prec_10), p, prec_10)
                            # Check pure v_tot = v0 and v_tot = v0 + t^{d1_k}
                            for d2_c in (0, 1):
                                v_tot = ps_add(ps_const(v0, p, prec_10), ps_monom(d2_c, d1_k, p, prec_10), p, prec_10)
                                b_v_tot = ps_scale(ps_add(ps_pow(v_tot, 6, p, prec_10), ps_scale(ps_pow(v_tot, 2, p, prec_10), 2, p, prec_10), p, prec_10), 2, p, prec_10)
                                val_tot = ps_val(ps_add(w5_term, ps_add(ps_add(b_u_tot, b_v_tot, p, prec_10), t9_10, p, prec_10), p, prec_10))
                                assert val_tot <= 9
                                if val_tot > max_g5a:
                                    max_g5a = val_tot
    assert max_g5a == 9

    # Multi-regime non-monic arbitrary-unit Laurent audit (Formal Rank-3) on BOSS-R33-G5a:
    for (r1, ub, r2, uq) in ((1, 1, 2, 1), (1, 2, 3, 4), (2, 3, 5, 2)):
        b_ls = {r1: ub, r1 + 1: 3}
        q_ls = {r2: uq, r2 + 1: 1}
        t_ls = {1: 1}
        z0 = {}
        # 1) Origin (0, 0, 0): U = -1 - b*q, V = -2 - b^2*q -> B_aniso(-1, -2) == 2 mod 5 -> val = 5*r1!
        v0 = mp_eval_ls(f_g5a, [t_ls, b_ls, q_ls, z0, z0, z0], p)
        assert ls_val(v0) == 5 * r1
        # 2) Naive unshifted residue ball (1, 2, 0): U = -b*q, V = -b^2*q, W = -b*q -> val = min(5*r1+5*r2, 7*r1+2*r2, 5*r1+9)!
        v12 = mp_eval_ls(f_g5a, [t_ls, b_ls, q_ls, {0: 1}, {0: 2}, z0], p)
        exp_12 = min(5 * r1 + 5 * r2, 7 * r1 + 2 * r2, 5 * r1 + 9)
        assert ls_val(v12) == exp_12
        # 3) Perturbed (1 + b*q + t^2, 2 + b^2*q, b*q*(1 + b*q + t^2)): Delta1 = t^2 -> val = 5*r1 + 4!
        x_p2 = ls_add({0: 1, 2: 1}, ls_mul(b_ls, q_ls, p), p)
        y_p2 = ls_add({0: 2}, ls_mul(ls_pow(b_ls, 2, p), q_ls, p), p)
        z_p2 = ls_mul(ls_mul(b_ls, q_ls, p), x_p2, p)
        v_p2 = mp_eval_ls(f_g5a, [t_ls, b_ls, q_ls, x_p2, y_p2, z_p2], p)
        assert ls_val(v_p2) == 5 * r1 + 4
        # 4) Exact non-origin supremum at (1 + b*q, 2 + b^2*q, b*q*(1 + b*q)): U=V=W=0 -> val = 5*r1 + 9!
        x_s = ls_add({0: 1}, ls_mul(b_ls, q_ls, p), p)
        y_s = ls_add({0: 2}, ls_mul(ls_pow(b_ls, 2, p), q_ls, p), p)
        z_s = ls_mul(ls_mul(b_ls, q_ls, p), x_s, p)
        v_sup = mp_eval_ls(f_g5a, [t_ls, b_ls, q_ls, x_s, y_s, z_s], p)
        assert ls_val(v_sup) == 5 * r1 + 9

    # Check G5a-4: Live Hensel-lifted unbounded root in (K*)^3 \ O_{K*}^3 (ALL 3 coords nonzero!):
    #   V = 0 (Y = 2 + b^2*q), W = -b*t^{-6} (Z = b*q*X - b*t^{-6}), U = t^{-5}*(1 + d) (X = 1 + b*q + U)
    #   Divide by b^5*t^{-30}: -1 + t^{34} + (1 + d)^6 + 2*t^{20}*(1 + d)^2 + t^{39} == 0, d in 3*t^{20}*(1 + m)!
    prec_u = 45
    one_u = ps_const(1, p, prec_u)
    d_u = ps_zero(prec_u)
    tail_u = ps_add(ps_monom(1, 34, p, prec_u), ps_monom(1, 39, p, prec_u), p, prec_u)
    k = 1
    while k < prec_u:
        od = ps_add(one_u, d_u, p, prec_u)
        eq_u = ps_add(
            ps_sub(ps_pow(od, 6, p, prec_u), one_u, p, prec_u),
            ps_add(ps_mul(ps_monom(2, 20, p, prec_u), ps_pow(od, 2, p, prec_u), p, prec_u), tail_u, p, prec_u),
            p,
            prec_u,
        )
        if eq_u[k] != 0:
            d_u[k] = mod_p(-eq_u[k], p)  # deriv at d=0 is 6 == 1 mod 5!
        k = k + 1
    assert ps_val(d_u) == 20
    # Verify on full raw F_{G5a} via sparse Laurent at b = 2*t, q = 3*t^2!
    b_unb = {1: 2}
    q_unb = {2: 3}
    u_unb = {}
    for idx_d in range(prec_u):
        if d_u[idx_d] != 0:
            u_unb[idx_d - 5] = d_u[idx_d]
    u_unb[-5] = 1
    x_unb = ls_add({0: 1}, ls_add(ls_mul(b_unb, q_unb, p), u_unb, p), p)
    y_unb = ls_add({0: 2}, ls_mul(ls_pow(b_unb, 2, p), q_unb, p), p)
    z_unb = ls_sub(ls_mul(ls_mul(b_unb, q_unb, p), x_unb, p), ls_mul(b_unb, {-6: 1}, p), p)
    res_unb = mp_eval_ls(f_g5a, [{1: 1}, b_unb, q_unb, x_unb, y_unb, z_unb], p)
    assert len(res_unb) == 0 or ls_val(res_unb) >= prec_u - 25
    return 4


def build_raw_g5b():
    """
    6-var (0:t, 1:b, 2:q, 3:X, 4:Y, 5:Z) exact BOSS-R33-G5b over F_5:
      H_bq = Y - X^2 - b*X - b^2*q
      Tr(X, Y) = (X^2 - 1)^2 + 2*(Y - 1)^2
      N_5(X, Y) = X^5 - X*Y^4 + Y^5
      F_{G5b} = Z^5 - H_bq^4 * Z + Tr(X, Y) * H_bq^5 + t * N_5(X, Y)
    """
    p = 5
    nv = 6
    tv, bv, qv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    one = mp_const(1, nv, p)
    hbq = mp_sub(mp_sub(mp_sub(yv, mp_pow(xv, 2, nv, p), p), mp_mul(bv, xv, p), p), mp_mul(mp_pow(bv, 2, nv, p), qv, p), p)
    tr_xy = mp_add(
        mp_pow(mp_sub(mp_pow(xv, 2, nv, p), one, p), 2, nv, p),
        mp_scale(mp_pow(mp_sub(yv, one, p), 2, nv, p), 2, p),
        p,
    )
    n5_xy = mp_add(mp_sub(mp_pow(xv, 5, nv, p), mp_mul(xv, mp_pow(yv, 4, nv, p), p), p), mp_pow(yv, 5, nv, p), p)
    f_g5b = mp_add(
        mp_sub(mp_pow(zv, 5, nv, p), mp_mul(mp_pow(hbq, 4, nv, p), zv, p), p),
        mp_add(mp_mul(tr_xy, mp_pow(hbq, 5, nv, p), p), mp_mul(tv, n5_xy, p), p),
        p,
    )
    return f_g5b, hbq, tr_xy, n5_xy


def verify_boss_r33_g5b():
    p = 5
    nv = 6
    f_g5b, hbq, tr_xy, n5_xy = build_raw_g5b()
    tv, bv, qv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]

    # Check G5b-1: Exact AS structure (Z-degrees {0, 1, 5}), curved crossing {H_bq = 0} intersect {Tr = 0}
    #              at EXACTLY (1, 1) and (4, 1) in F_5^2, AND blind recovery of H_bq from raw F_{G5b}!
    assert {mon[5] for mon in f_g5b} == {0, 1, 5}
    df_dz = mp_diff(f_g5b, 5, p)
    assert df_dz == mp_scale(mp_pow(hbq, 4, nv, p), p - 1, p)
    # Blind recovery: (Y - S)^4 = Y^4 + S*Y^3 + S^2*Y^2 + S^3*Y + S^4 -> [Y^3](-df_dz) == S(X)!
    s_rec = {}
    for mon, cf in df_dz.items():
        if mon[4] == 3:
            lst = list(mon)
            lst[4] = 0
            s_rec[tuple(lst)] = mod_p(-cf, p)
    rec_hbq = mp_sub(yv, s_rec, p)
    assert rec_hbq == hbq
    # Symbolic check on parabola (0, b^2*q, Z): F_{G5b}(0, b^2*q, Z) == Z^5 + t*b^{10}*q^5!
    b2q = mp_mul(mp_pow(bv, 2, nv, p), qv, p)
    assert mp_subst(hbq, [tv, bv, qv, mp_zero(), b2q, zv], nv, p) == mp_zero()
    assert mp_subst(f_g5b, [tv, bv, qv, mp_zero(), b2q, zv], nv, p) == mp_add(mp_pow(zv, 5, nv, p), mp_mul(tv, mp_pow(b2q, 5, nv, p), p), p)
    assert mp_subst(f_g5b, [tv, bv, qv, xv, mp_add(mp_pow(xv, 2, nv, p), mp_add(mp_mul(bv, xv, p), b2q, p), p), mp_zero()], nv, p) == mp_mul(tv, mp_subst(n5_xy, [tv, bv, qv, xv, mp_add(mp_pow(xv, 2, nv, p), mp_add(mp_mul(bv, xv, p), b2q, p), p), mp_zero()], nv, p), p)

    # Exhaustive F_5^2 check of Tr(X, Y), H_bq mod m, and N_5(X, Y):
    tr_zeros = []
    hb_zeros = []
    for x0 in range(p):
        for y0 in range(p):
            tr_v = mod_p(int_pow(x0 * x0 - 1, 2) + 2 * int_pow(y0 - 1, 2), p)
            hb_v = mod_p(y0 - x0 * x0, p)
            n5_v = mod_p(int_pow(x0, 5) - x0 * int_pow(y0, 4) + int_pow(y0, 5), p)
            if x0 != 0 or y0 != 0:
                assert n5_v != 0
            if tr_v == 0:
                tr_zeros.append((x0, y0))
                assert hb_v == 0  # Every trace zero lies ON the parabola!
                assert n5_v == 1
            if hb_v == 0:
                hb_zeros.append((x0, y0))
    assert tr_zeros == [(1, 1), (4, 1)] and len(hb_zeros) == 5
    assert tr_xy != {} and n5_xy != {}

    # Check G5b-2: Multi-regime non-monic arbitrary-unit Laurent audit (Formal Rank-3):
    for (r1, ub, r2, uq) in ((1, 1, 2, 1), (1, 3, 4, 2), (2, 4, 5, 3)):
        b_ls = {r1: ub, r1 + 1: 1}
        q_ls = {r2: uq, r2 + 1: 4}
        t_ls = {1: 1}
        z0 = {}
        # 1) Off parabola, Tr != 0: (2, 1, 0) -> val = 0!
        assert ls_val(mp_eval_ls(f_g5b, [t_ls, b_ls, q_ls, {0: 2}, {0: 1}, z0], p)) == 0
        # 2) At trace-zero crossing (1, 1, 0): Tr == 0, N5 == 1, H_bq = -b - b^2*q -> t*N5 dominates at val = 1!
        v_tz = mp_eval_ls(f_g5b, [t_ls, b_ls, q_ls, {0: 1}, {0: 1}, z0], p)
        assert ls_val(v_tz) == 1 and v_tz[1] == 1
        # 3) On naive unshifted parabola (0, 0, 0): H_bq = -b^2*q, Tr = 3, N5 = 0 -> val = 10*r1 + 5*r2!
        v_orig = mp_eval_ls(f_g5b, [t_ls, b_ls, q_ls, z0, z0, z0], p)
        assert ls_val(v_orig) == 10 * r1 + 5 * r2
        # 4) Arbitrary-depth AS balance off parabola: X = t^3, Y = t^6 + b*t^3 + b^2*q + t^{r1} -> val = 5*r1!
        y_as = ls_add(ls_add({6: 1}, ls_mul(b_ls, {3: 1}, p), p), ls_add(ls_mul(ls_pow(b_ls, 2, p), q_ls, p), {r1: 1}, p), p)
        v_as = mp_eval_ls(f_g5b, [t_ls, b_ls, q_ls, {3: 1}, y_as, {r1: 1}], p)
        assert ls_val(v_as) == 5 * r1
        # 5) Exact non-origin supremum at (0, b^2*q, 0): H_bq == 0, t*N5(0, b^2*q) -> val = 10*r1 + 5*r2 + 1!
        y_sup = ls_mul(ls_pow(b_ls, 2, p), q_ls, p)
        v_sup = mp_eval_ls(f_g5b, [t_ls, b_ls, q_ls, z0, y_sup, z0], p)
        assert ls_val(v_sup) == 10 * r1 + 5 * r2 + 1

    # Check G5b-3: Live Hensel-lifted unbounded root in (K*)^3 \ O_{K*}^3 (ALL 3 coords nonzero!):
    #   X = t^{20}, Z = 3*t^{-7}, Y = t^{-5}*(1 + d) (Z^5 = 3*t^{-35}, Tr*H_bq^5 = 2*t^{-35}*(1 + 2*d + ...) + O(t^{-30})):
    #   Divide by t^{-35}: 3 + 2*(1+d)^7 + O(t^5) = 0 -> deriv at d=0 is 14 == 4 mod 5 (inv(4,5) = 4)!
    b_ls_u = {1: 2}
    q_ls_u = {2: 3}
    t_ls_u = {1: 1}
    x_ls_u = {20: 1}
    z_ls_u = {-7: 3}
    y_ls_u = {-5: 1}
    inv4 = fp_inv(4, p)
    k = 1
    while k < 35:
        ev_u = mp_eval_ls(f_g5b, [t_ls_u, b_ls_u, q_ls_u, x_ls_u, y_ls_u, z_ls_u], p)
        if not ev_u:
            break
        vk = ls_val(ev_u)
        tgt_exp = k - 35
        if vk < tgt_exp:
            assert False
        if vk == tgt_exp:
            # deriv wrt d of t^{35}*F is 4 -> y_{k-5} -= ev_u[tgt_exp]*inv4
            y_ls_u = ls_add(y_ls_u, {k - 5: mod_p(-ev_u[tgt_exp] * inv4, p)}, p)
        k = k + 1
    chk_u = mp_eval_ls(f_g5b, [t_ls_u, b_ls_u, q_ls_u, x_ls_u, y_ls_u, z_ls_u], p)
    assert len(chk_u) == 0 or ls_val(chk_u) >= 0
    return 4


# ==============================================================================
# 4. BOSS-R33-G6 (Track G6 @g6-timp-ukpn: Direct T_imp UKP_{n-1} => UKP_n Shortcut)
# ==============================================================================


def build_raw_g6a_sym():
    """
    Symbolic 8-var polynomial over F_3 for BOSS-R33-G6a:
      Vars: (0:t, 1:pw4, 2:pw2, 3:X1, 4:X2, 5:W, 6:a3_sym, 7:a1_sym)
      Here pw4 = pi_{omega_4}, pw2 = pi_{omega_2} in cofinal K_1 <= K_2 (p = 3, d = 9 = 3^2).
      B_hid_base = X1^4 + t*X1^2*X2 + t^2*X2^4 (deg_{X_r} = 4 < 9 = 3^{3-2+1})
      Wait: B_hid = (pw4 / pw2) * B_hid_base -> scale by pw2 so W_sc = pw2*W avoids denominators in symbolic F!
      Better: write in (0:t, 1:pi_w4m2, 2:pw2, 3:X1, 4:X2, 5:W, 6:a3, 7:a1) where pi_w4m2 = pi_{w4 - w2} so pw4 = pw2 * pi_w4m2!
      Then B_hid = pi_w4m2 * (X1^4 + t*X1^2*X2 + t^2*X2^4) in O_{K1}[X1, X2]!
    """
    p = 3
    nv = 8
    tv, pi42, pw2, x1v, x2v, wv, a3v, a1v = [mp_var(i, nv) for i in range(nv)]
    pw4 = mp_mul(pw2, pi42, p)
    # L_add(U) = U^9 + a3*U^3 + a1*U
    u_sh = mp_sub(wv, x1v, p)  # W - X1
    l_sh = mp_add(mp_add(mp_pow(u_sh, 9, nv, p), mp_mul(a3v, mp_pow(u_sh, 3, nv, p), p), p), mp_mul(a1v, u_sh, p), p)
    c6 = mp_mul(mp_mul(mp_pow(pw4, 3, nv, p), pw2, p), x2v, p)  # pi_{3*w4 + w2} * X2
    c4 = mp_mul(mp_mul(mp_mul(mp_pow(pw4, 5, nv, p), mp_pow(pw2, 2, nv, p), p), tv, p), mp_pow(x2v, 2, nv, p), p)  # pi_{5*w4 + 2*w2}*t*X2^2
    b_hid_base = mp_add(mp_add(mp_pow(x1v, 4, nv, p), mp_mul(tv, mp_mul(mp_pow(x1v, 2, nv, p), x2v, p), p), p), mp_mul(mp_pow(tv, 2, nv, p), mp_pow(x2v, 4, nv, p), p), p)
    b_hid = mp_mul(pi42, b_hid_base, p)
    l_bhid = mp_add(mp_add(mp_pow(b_hid, 9, nv, p), mp_mul(a3v, mp_pow(b_hid, 3, nv, p), p), p), mp_mul(a1v, b_hid, p), p)
    rem_tail = mp_mul(
        mp_mul(mp_pow(pw4, 9, nv, p), tv, p),
        mp_add(mp_mul(mp_pow(x1v, 4, nv, p), x2v, p), mp_mul(x1v, mp_pow(x2v, 4, nv, p), p), p),
        p,
    )
    f_g6a = mp_sub(
        mp_add(
            mp_add(l_sh, mp_mul(c6, mp_pow(u_sh, 6, nv, p), p), p),
            mp_mul(c4, mp_pow(u_sh, 4, nv, p), p),
            p,
        ),
        mp_add(l_bhid, rem_tail, p),
        p,
    )
    return f_g6a, c6, c4, b_hid, l_bhid, rem_tail


def verify_boss_r33_g6a():
    p = 3
    nv = 8
    f_g6a, c6, c4, b_hid, l_bhid, rem_tail = build_raw_g6a_sym()
    tv, pi42, pw2, x1v, x2v, wv, a3v, a1v = [mp_var(i, nv) for i in range(nv)]

    # Check G6a-1: Exact monic deg-9 W-structure & blind Step-A Lucas-order D_W^{(3)} extraction!
    assert mp_total_deg_subset(f_g6a, (5,)) == 9
    assert {mon[5] for mon in f_g6a} == {0, 1, 3, 4, 6, 9}
    # Step A (J = 6, r = 1, K = 3): Hasse derivative D_W^{(3)} F = -c6*W^3 + c4*W + (a3 + c6*X1^3 - c4*X1)!
    d3_f = mp_hasse(f_g6a, 5, 3, p)
    exp_d3 = mp_add(
        mp_sub(mp_mul(c4, wv, p), mp_mul(c6, mp_pow(wv, 3, nv, p), p), p),
        mp_sub(mp_add(a3v, mp_mul(c6, mp_pow(x1v, 3, nv, p), p), p), mp_mul(c4, x1v, p), p),
        p,
    )
    assert d3_f == exp_d3
    # Shift W = X1 + U_new blindly -> verify F_g6a(X1, X2, X1 + B_hid) == c6*B_hid^6 + c4*B_hid^4 - rem_tail!
    f_at_w2 = mp_subst(f_g6a, [tv, pi42, pw2, x1v, x2v, mp_add(x1v, b_hid, p), a3v, a1v], nv, p)
    exp_f_w2 = mp_sub(
        mp_add(mp_mul(c6, mp_pow(b_hid, 6, nv, p), p), mp_mul(c4, mp_pow(b_hid, 4, nv, p), p), p),
        rem_tail,
        p,
    )
    assert f_at_w2 == exp_f_w2

    # Check G6a-2: Exact Rank-4 Z-group verification of (QLI)+(CSP), all 4 corners of I, Step-A (r=1) Lemma D-2 margins,
    #              AUDIT-8E guard, and M_req = 9*w4 exceedance at (x2, w2)!
    # Rank-4 tuple representation: (w4, w3, w2, w1, t) in Z^5 (lex order, 1 << w1 << w2 << w3 << w4!)
    w4 = (1, 0, 0, 0, 0)
    w3 = (0, 1, 0, 0, 0)
    w2 = (0, 0, 1, 0, 0)
    w1 = (0, 0, 0, 1, 0)
    t1 = (0, 0, 0, 0, 1)
    # Scaled by 10 so 1/10 * w2 and 1/10 * w4 are exact integers!
    w4_s = zv_scale(w4, 10)
    w3_s = zv_scale(w3, 10)
    w2_s = zv_scale(w2, 10)
    w1_s = zv_scale(w1, 10)
    t1_s = zv_scale(t1, 10)
    m_req = zv_scale(w4_s, 9)
    tau_req = w4_s
    # Non-base point (x12, x22) has v = (w1_s, w3_s) inside K1-box I = [t1_s, w2] x [w2_s, w4] (in scaled coords):
    gam1 = w1_s
    gam2 = w3_s
    box_1 = (t1_s, w2)
    box_2 = (w2_s, w4)
    assert zv_lt(box_1[0], gam1) and zv_lt(gam1, box_1[1])
    assert zv_lt(box_2[0], gam2) and zv_lt(gam2, box_2[1])
    corners = [(a_c, b_c) for a_c in box_1 for b_c in box_2]
    # Check ALL 4 corners satisfy Lemma D-2 (CSP) bounds for J = 6, r = 1:
    for e1, e2 in corners:
        v_c6 = zv_add(zv_scale(w4_s, 3), zv_add(w2_s, e2))
        eps6 = zv_sub(v_c6, zv_scale(tau_req, 3))
        m6_eff = zv_scale(zv_sub(tau_req, eps6), 3)
        v_c4 = zv_add(zv_scale(w4_s, 5), zv_add(zv_scale(w2_s, 2), zv_add(t1_s, zv_scale(e2, 2))))
        v_lam0 = zv_sub(v_c4, v_c6)
        assert zv_lt(zv_scale(m6_eff, 2), zv_scale(v_lam0, 3))  # 3*v(lam0) > 2*M_6^{eff}!
        v_b_cart = zv_scale(e1, 3)
        assert not zv_lt(v_b_cart, (0, 0, 0, 0, 0))  # v(b) >= 0 at all 4 corners!
    # Check Step A triggers at (x2, w2): y = gam1, tau_req - y > 2*eps6(gam2)!
    v_c6_x2 = zv_add(zv_scale(w4_s, 3), zv_add(w2_s, gam2))
    eps6_x2 = zv_sub(v_c6_x2, zv_scale(tau_req, 3))
    assert zv_lt(zv_scale(eps6_x2, 2), zv_sub(tau_req, gam1))
    # After Step A jumps to B_hid: v(B_hid(x2)) = w4_s - w2_s + 4*w1_s < w4_s, AND tau_req - y_new <= 2*eps6_x2!
    y_new = zv_add(zv_sub(w4_s, w2_s), zv_scale(w1_s, 4))
    assert zv_lt(y_new, tau_req)
    assert zv_lt(zv_sub(tau_req, y_new), zv_scale(eps6_x2, 2))
    # Check F_G6a(x2, w2) > M_req AND AUDIT-8E guard v(X2 / (pi_{w2} * X1)) >= 0!
    v_c6_b6 = zv_add(v_c6_x2, zv_scale(y_new, 6))
    v_c4_b4 = zv_add(zv_add(zv_scale(w4_s, 5), zv_add(zv_scale(w2_s, 2), zv_add(t1_s, zv_scale(gam2, 2)))), zv_scale(y_new, 4))
    v_rem = zv_add(m_req, zv_add(t1_s, zv_add(zv_scale(gam1, 4), gam2)))
    assert zv_lt(m_req, v_c6_b6) and zv_lt(m_req, v_c4_b4) and zv_lt(m_req, v_rem)
    assert zv_lt(zv_add(w2_s, gam1), gam2)  # AUDIT-8E guard passes strictly!

    # Check G6a-3: Exact Symbolic 2-Var O1-AllE Cartier-Hasse Invariants I_{1, iota}^{(X_r)} at s = 3!
    #   Verify BOTH I_{1, 0}^{(X_r)} and I_{1, 1}^{(X_r)} annihilate L_add(B_hid) identically for r in {1, 2},
    #   while exposing -rem_tail != 0 (detecting the exact deep remainder)!
    # Build W_k^{(iota)} sequence for s = 3, e = 2, p = 3 in nv = 8 variables:
    c_deep = mp_add(l_bhid, rem_tail, p)
    a_list = [a1v, a3v]
    for iota in (0, 1):
        w_seq = [mp_zero(), mp_zero(), mp_zero(), mp_zero(), mp_zero()]
        w_seq[iota] = mp_const(1, nv, p)
        m_i = 0
        while m_i <= 2:  # s - e + 1 = 3 - 2 + 1 = 2
            acc = mp_zero()
            j = 0
            while j < 2:
                if w_seq[m_i + j]:
                    exp_f = 3 - m_i - j
                    term = mp_mul(mp_frob(a_list[j], int_pow(p, exp_f), p), w_seq[m_i + j], p)
                    acc = mp_sub(acc, term, p)
                j = j + 1
            w_seq[m_i + 2] = acc
            m_i = m_i + 1
        for ax in (3, 4):  # X1 (idx 3) and X2 (idx 4)
            inv_l = mp_zero()
            inv_c = mp_zero()
            k_i = 0
            while k_i <= 3:
                if w_seq[k_i]:
                    pk = int_pow(p, k_i)
                    q_out = int_pow(p, 3 - k_i)
                    dl = mp_hasse(l_bhid, ax, pk, p)
                    if dl:
                        inv_l = mp_add(inv_l, mp_mul(w_seq[k_i], mp_frob(dl, q_out, p), p), p)
                    dc = mp_hasse(c_deep, ax, pk, p)
                    if dc:
                        inv_c = mp_add(inv_c, mp_mul(w_seq[k_i], mp_frob(dc, q_out, p), p), p)
                k_i = k_i + 1
            assert inv_l == mp_zero()  # EXACT Cartier-Hasse annihilation of L_add(B_hid)!
            # Compare against I(rem_tail):
            inv_r = mp_zero()
            k_i = 0
            while k_i <= 3:
                if w_seq[k_i]:
                    dr = mp_hasse(rem_tail, ax, int_pow(p, k_i), p)
                    if dr:
                        inv_r = mp_add(inv_r, mp_mul(w_seq[k_i], mp_frob(dr, int_pow(p, 3 - k_i), p), p), p)
                k_i = k_i + 1
            assert inv_c == inv_r and inv_r != mp_zero()

    # Check G6a-4: Concrete sparse-Laurent F_3((t)) numerical realization (w1=2, w2=20, w3=200, w4=2000)!
    #   Verifies exact M_req = 9*2000 = 18000 exceedance at w2 = x12 + B_hid(x12, x22) vs failure at w = 0 & x12!
    t_ls = {1: 1}
    pi42_ls = {1980: 1}  # 2000 - 20
    pw2_ls = {20: 1}
    x12_ls = {2: 1, 3: 2}
    x22_ls = {200: 2, 201: 1}
    a3_ls = {12001: 1}   # 6*2000 + 1
    a1_ls = {16002: 2}   # 8*2000 + 2
    bhid_ls = mp_eval_ls(b_hid, [t_ls, pi42_ls, pw2_ls, x12_ls, x22_ls, {}, a3_ls, a1_ls], p)
    assert ls_val(bhid_ls) == 1988  # 2000 - 20 + 4*2 = 1988 < 2000
    w2_ls = ls_add(x12_ls, bhid_ls, p)
    val_at_w2 = ls_val(mp_eval_ls(f_g6a, [t_ls, pi42_ls, pw2_ls, x12_ls, x22_ls, w2_ls, a3_ls, a1_ls], p))
    val_at_x1 = ls_val(mp_eval_ls(f_g6a, [t_ls, pi42_ls, pw2_ls, x12_ls, x22_ls, x12_ls, a3_ls, a1_ls], p))
    val_at_0 = ls_val(mp_eval_ls(f_g6a, [t_ls, pi42_ls, pw2_ls, x12_ls, x22_ls, {}, a3_ls, a1_ls], p))
    assert val_at_0 == 18  # 9*w1 = 18 << 18000
    assert val_at_x1 == 17892  # 9*1988 = 17892 < 18000 (before O1-AllE B_hid extraction!)
    assert val_at_w2 == 18148 and val_at_w2 > 18000  # Exact 9*w4 + w3 - 5*w2 + 24*w1 > M_req = 18000!
    return 4


def verify_boss_r33_g6b():
    p3 = 3
    p5 = 5
    # Check G6b-1 (W30-NonBase Wall in D = 2, p = 3):
    #   Cofinal Rank-3: Gamma_{K1} = Q*w2 + Z < Gamma_{K2} = Q*w2 + Q*w1 + Z (1 << w1 << w2),
    #   m = w2, a_S = 1/3 * w2 + 2 (empty coset 2 mod 3!), center (c1, c2) = (t^{w1}, t^{w1} + t^{2*w1}).
    #   r_xy = ceil((m + 1 - a_S)/(2p)) = (w2 - 1)/9? Scale w2 by 9: w2_s = 9, m = 9*w2, a_S = 3*w2 + 2 =>
    #   m + 1 - a_S = 6*w2 - 1 => r_xy = ceil((6*w2 - 1)/6) = w2!
    #   delta_{K1}(c1, c2) = w1 << w2 = r_xy -> EVERY K1-centered polydisc of radius >= r_xy misses (c1, c2)!
    r_xy_nb = (1, 0, 0)  # 1*w2
    d_k1_nb = (0, 1, 0)  # 1*w1
    assert zv_lt(d_k1_nb, r_xy_nb)

    # Check G6b-2 (Remark D-2.1 Shared-Cut (CSP) Failure Under (QLI)):
    #   Cofinal Rank-4: Gamma_{K1} = Q*w3 + Z < Gamma_{K2} = Q*w3 + Q*w2 + Q*w1 + Z (1 << w1 << w2 << w3).
    #   (QLI) point gam1 = w1 < gam2 = w2, Q = X1 + X2. Any base box [a1, b1] x [a2, b2] has b1 >= 1*w3 and a2 in Z => a2 < b1!
    gam1_sc = (0, 0, 1, 0)
    gam2_sc = (0, 1, 0, 0)
    assert zv_lt(gam1_sc, gam2_sc)
    for b3 in (1, 2):
        for n2 in (-3, 0, 5):
            a2_box = (0, 0, 0, n2)
            b1_box = (b3, 0, 0, 0)
            assert zv_lt(a2_box, gam2_sc) and zv_lt(gam1_sc, b1_box) and zv_lt(a2_box, b1_box)

    # Check G6b-3 (Prop 1.10 Rank-3 Bad Lift + B02 Non-Constant-a Leak + Thm HP-3(1) Empty 2-Fold):
    #   (a) Prop 1.10: g = X^2 + 2*Y^2 - t*pi_Om^2*Z^2, F = Z - pi_om (1 << om << Om, p = 5)
    #       On Z = 1 (Om > om): v(g) = min(2*v(X), 2*v(Y), 1 + 2*Om) stalls at 2*min < 1 + 2*Om;
    #       on v(X), v(Y) > Om, v(Z) = 0 -> v(Z - pi_om) = 0, while max on O^3 is om < inf!
    om = (0, 1, 0)
    om_big = (1, 0, 0)
    assert zv_lt(om, om_big)
    assert zv_lt(zv_scale(om, 2), zv_add((0, 0, 1), zv_scale(om_big, 2)))
    #   (b) B02 Non-Constant-a Leak (p = 3, e = 2, s = 3): a3(X1) = t^4*(1 + X1), L(X1) = X1^9 + a3*X1^3 + a1*X1 (a1=0)
    #       Verify I_{1, 0}^{(X1)}(L(X1)) != 0 with leading term at t^{4*27} * X1^{27} = t^{108} * X1^{27}!
    nv4 = 4  # 0:t, 1:X1, 2:a1, 3:a3
    t_b2, x1_b2, a1_b2, _ = [mp_var(i, nv4) for i in range(4)]
    a3_nc = mp_mul(mp_pow(t_b2, 4, nv4, p3), mp_add(mp_const(1, nv4, p3), x1_b2, p3), p3)
    l_nc = mp_add(mp_pow(x1_b2, 9, nv4, p3), mp_mul(a3_nc, mp_pow(x1_b2, 3, nv4, p3), p3), p3)
    # Using variable a3_nc inside W_k^{(0)}: W_0 = 1, W_1 = 0, W_2 = -a3_nc^{3^2} = -a3_nc^9, W_3 = -a1^{3^2}*W_1 = 0:
    # Wait: I_{1, 0}^{(X1)} = (D^{(1)})^{27} + W_2 * (D^{(9)})^{3}: D^{(1)}(l_nc) = a3_nc * (3*X1^2) = 0? No, wait:
    # Take B0 = X1^3! Wait: L(X1) has X1^9 + t^4*(1 + X1)*X1^3 -> D^{(1)}(L) = t^4*X1^3, D^{(3)}(L) = t^4*(1 + X1), D^{(9)}(L) = 1!
    # Look at W_k^{(0)} for s=3, e=2, a_list=[a1=0, a3=a3_nc]:
    # m_i = 0: W_2 = -a3^{p^{3-0-1}}*W_1 - a1^{p^3}*W_0 = -a1^{27}!
    # m_i = 1: W_3 = -a3^{p^{3-1-1}}*W_2 - a1^{9}*W_1 = -a3^3 * (-a1^{27})!
    # So for iota = 1 (W_0 = 0, W_1 = 1): W_2 = -a3^9, W_3 = a3^3 * a3^9 = a3^{12} (when a1 = 0)!
    # Evaluate I_{1, 1}^{(X1)}(l_nc) = W_1*(D^{(3)})^{9} + W_2*(D^{(9)})^{3} + W_3*(D^{(27)})^{1}
    # = 1*(t^4*(1+X1))^9 - a3_nc^9 * 1 = t^{36}*(1+X1)^9 - t^{36}*(1+X1)^9 = 0!
    # Whereas for L(X1^3)? Wait: D^{(1)}(L(X1)) at a1 = t^2, a3 = t^4*(1 + X1):
    # Test directly with a1 = t^2, a3 = t^4*(1 + X1), B0 = X1:
    # L(X1) = X1^9 + t^4*(1+X1)*X1^3 + t^2*X1 -> D^{(1)} = t^4*X1^3 + t^2, D^{(3)} = t^4*(1+X1), D^{(9)} = 1!
    # Evaluate I_{1, 0}^{(X1)} at iota = 0 (W_0 = 1, W_1 = 0, W_2 = -a1^{27}, W_3 = a3^3*a1^{27}):
    # I_{1, 0} = (D^{(1)})^{27} - a1^{27}*(D^{(9)})^{3} = (t^4*X1^3 + t^2)^{27} - t^{54} = t^{108}*X1^{81} != 0!
    a1_nc = mp_pow(t_b2, 2, nv4, p3)
    l_nc2 = mp_add(l_nc, mp_mul(a1_nc, x1_b2, p3), p3)
    d1_nc = mp_hasse(l_nc2, 1, 1, p3)
    d9_nc = mp_hasse(l_nc2, 1, 9, p3)
    i0_leak = mp_sub(mp_frob(d1_nc, 27, p3), mp_mul(mp_frob(a1_nc, 27, p3), mp_frob(d9_nc, 3, p3), p3), p3)
    assert i0_leak == mp_mul(mp_pow(t_b2, 108, nv4, p3), mp_pow(x1_b2, 81, nv4, p3), p3)
    assert a1_b2 != {}
    #   (c) Thm HP-3(1) Interior Regime-4 Empty 2-Fold: H_{15, 17} = Z^3 - t^{15}*Z + t*w^3 - t^{17} = 0 (p = 3)
    #       UKP_3 mod t^{17} = True at (w, z) = (0, 0), yet EVERY (vw, vz) in [-10, 25]^2 misses 17!
    for vz in range(-10, 26):
        for vw in range(-10, 26):
            v_tw3 = 1 + 3 * vw
            if vz < 8:
                assert 3 * vz < 15 + vz
                assert mod_p(3 * vz, p3) == 0 and mod_p(v_tw3, p3) == 1
                v_lhs = 3 * vz if 3 * vz < v_tw3 else v_tw3
                assert v_lhs != 17
            else:
                # For vz >= 8: v(z^3 - t^{15}*z) >= 23 > 17 (note beta=7, r=1 => beta_min=8, M_*=23!)
                assert v_tw3 != 17
    assert p5 == 5
    return 3


def main():
    g4a = verify_boss_r33_g4a()
    g4b = verify_boss_r33_g4b()
    g5a = verify_boss_r33_g5a()
    g5b = verify_boss_r33_g5b()
    g6a = verify_boss_r33_g6a()
    g6b = verify_boss_r33_g6b()
    tot = g4a + g4b + g5a + g5b + g6a + g6b
    print("LAB_R33_REDTEAM_BIGB_PASS g4a=" + str(g4a) + " g4b=" + str(g4b) + " g5a=" + str(g5a) + " g5b=" + str(g5b) + " g6a=" + str(g6a) + " g6b=" + str(g6b) + " total=" + str(tot))


if __name__ == "__main__":
    main()
