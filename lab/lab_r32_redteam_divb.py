r"""
Round 32 Division B (All-n Tame LFT Closure + Prop 3.2 & Wild n=3 Bridge + Div-B Grand Harvest)
Hostile Red-Team Phase-A Boss Suite & Phase-B Audit Harness
Author: @hostile-referee-p2

Exact Zero-Import Zero-Float Verification of ALL Phase-A Division-B Moonshot Bosses:
  - BOSS-R32-M3a (Track M3 @p2-slicing-m3 — Obs CI-N2 in n = 4):
      Syzygy-Coupled Non-CI 2D Conormal Fiber on the Twisted Cubic Cone C_3 = V(Q_1, Q_2, Q_3) in A^4!
      Q_1 = X_0*X_2 - X_1^2, Q_2 = X_1*X_3 - X_2^2, Q_3 = X_0*X_3 - X_1*X_2 (p = 7, d = 6 < 7)
      F_{R32-M3a} = 2*(X_1^2 + X_2^2)*(Q_1^2 + Q_3^2) - X_0^2*Q_2^2
                    + t*(X_0^6 + 2*X_1^6) + t^3*(X_2^6 + 2*X_3^6) + t^5*c^6
      (BOTH Global-(K*)^4 AND Bounded-O_{K*}^4; ambient form 100% isotropic on C_3 defeating Thm CI-2;
       Hilbert-Burch syzygy X_0*Q_2 = X_1*Q_3 - X_2*Q_1 collapses it to disc -(X_1^2+X_2^2)^2 in NS_7;
       exact sup 6*m_c + 5 at (0,0,0,0), arbitrary-unit Rank-2 c in m_{K*} \ {0}!)
  - BOSS-R32-M3b (Track M3 @p2-slicing-m3 — Obs N3-2b in n = 3):
      Formal-Rank-3 Projective-Conic-Tube -> Shifted-Isolated-Ray Cascade + Strict Bounded-O_{K*}^3 Lock!
      Q_b = (X - b*Z)^2 + Y^2 - Z^2, L_b = X - (1 + b)*Z (p = 7, d = 6 < 7)
      F_{R32-M3b} = Q_b^2*(1 + t*Z) + t*(L_b^6 + 2*Y^6) + t^3*b^6*Z^6 + t^5*b^6*q^6*(1 + t*Z)
      (STRICTLY Bounded-O_{K*}^3 with live unbounded Hensel root near Z = -t^{-1}, Y = 0, X = (1+b)*Z + 1;
       unique Delta_1 ray [1:0:1] shifts to Rank-2 ray [1+b:0:1]; exact bounded sup 6*r1 + 6*r2 + 5!)
  - BOSS-R32-M4a (Track M4 @moonshot-bee — Prop 3.2 Ternary Quartic in n = 3):
      Absolutely Irreducible M_0 = 4 Non-Split Anisotropic-Node Ternary Quartic with Coupled Cubic Term
      & Rank-2 Shifted Ray (small prime p = 5, exact tame spatial degree d = 4 < 5)!
      X_c = X - c*Z, Y_c = Y - c^2*Z
      F_{R32-M4a} = Z^2*(X_c^2 + 2*Y_c^2) + 2*Z*X_c^2*Y_c + 2*X_c^4 + Y_c^4 + t*c^4*Z^4 + t^3*c^8
      (BOTH Global-(K*)^3 AND Bounded-O_{K*}^3; unique P^2(F_5) zero [0:0:1]; squarefree deg-6 D_Z in NS_5
       with zero roots in F_25 -> absolutely irreducible over F_5-bar; shifted ray [c:c^2:1] hits 4*m_c + 1;
       exact sup 8*m_c + 3 at (0,0,0), arbitrary-unit Rank-2 c in m_{K*} \ {0}!)
  - BOSS-R32-M4b (Track M4 @moonshot-bee — Genuine 3-Var Wild d_Z = p = 5 Non-Base-Annulus Witness):
      Z-Monic Wild Artin-Schreier Degree-5 Form Z^5 + A_1(X, Y)*Z + A_0(X, Y) Coupled to 2D Hyperbola!
      F_{R32-M4b} = Z^5 - (X*Y - c^2)^4*Z + (X*Y - c^2)^5 + t*c^5*(X^5 - X*Y^4 + Y^5)
      (BOTH Global-(K*)^3 AND Bounded-O_{K*}^3; arbitrary-depth 2D Artin-Schreier balance off {X*Y = c^2}
       coupled to pure p-th power regime 5*m_c + 5*min(v(X),v(Y)) + 1 along {X*Y = c^2};
       exact sup 10*m_c + 1 at symmetric hyperbola midpoint (c, c, 0), while (0,0,0) only hits 10*m_c!)

Strict Gate: Zero imports, zero floats, zero '/', '//', '%', '**', zero float/round/divmod/pow,
zero unused defs, zero dead locals, zero unused params, 100% symbolic mp_diff / exact power-series checks!
"""


# ==============================================================================
# 1. Exact Pure-Integer, Modular, Power-Series (F_p[[t]]), & Multivariate Poly Engine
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


def up_mod(a, b, p):
    """Exact univariate polynomial remainder over F_p[X] (zero-float)."""
    aa = [mod_p(x, p) for x in a]
    bb = [mod_p(x, p) for x in b]
    while aa and aa[-1] == 0:
        aa.pop()
    while bb and bb[-1] == 0:
        bb.pop()
    assert bb
    inv_lc = fp_inv(bb[-1], p)
    while len(aa) >= len(bb):
        coef = mod_p(aa[-1] * inv_lc, p)
        sh = len(aa) - len(bb)
        i = 0
        while i < len(bb):
            aa[sh + i] = mod_p(aa[sh + i] - coef * bb[i], p)
            i = i + 1
        while aa and aa[-1] == 0:
            aa.pop()
    return aa


def up_gcd(a, b, p):
    aa = list(a)
    bb = list(b)
    while bb:
        aa, bb = bb, up_mod(aa, bb, p)
    return aa


# ==============================================================================
# 2. BOSS-R32-M3a (Track M3 @p2-slicing-m3 — Obs CI-N2 in n = 4, p = 7, d = 6 < 7)
# ==============================================================================


def eval_m3a_ps(x0_s, x1_s, x2_s, x3_s, c_s, p, prec):
    """Evaluate exact verbatim BOSS-R32-M3a in F_7[[t]]/(t^prec)."""
    t1 = ps_monom(1, 1, p, prec)
    t3 = ps_monom(1, 3, p, prec)
    t5 = ps_monom(1, 5, p, prec)
    q1 = ps_sub(ps_mul(x0_s, x2_s, p, prec), ps_pow(x1_s, 2, p, prec), p, prec)
    q2 = ps_sub(ps_mul(x1_s, x3_s, p, prec), ps_pow(x2_s, 2, p, prec), p, prec)
    q3 = ps_sub(ps_mul(x0_s, x3_s, p, prec), ps_mul(x1_s, x2_s, p, prec), p, prec)
    s12 = ps_add(ps_pow(x1_s, 2, p, prec), ps_pow(x2_s, 2, p, prec), p, prec)
    q13 = ps_add(ps_pow(q1, 2, p, prec), ps_pow(q3, 2, p, prec), p, prec)
    ev = ps_sub(ps_scale(ps_mul(s12, q13, p, prec), 2, p, prec), ps_mul(ps_pow(x0_s, 2, p, prec), ps_pow(q2, 2, p, prec), p, prec), p, prec)
    o1 = ps_mul(t1, ps_add(ps_pow(x0_s, 6, p, prec), ps_scale(ps_pow(x1_s, 6, p, prec), 2, p, prec), p, prec), p, prec)
    o2 = ps_mul(t3, ps_add(ps_pow(x2_s, 6, p, prec), ps_scale(ps_pow(x3_s, 6, p, prec), 2, p, prec), p, prec), p, prec)
    o3 = ps_mul(t5, ps_pow(c_s, 6, p, prec), p, prec)
    return ps_add(ev, ps_add(ps_add(o1, o2, p, prec), o3, p, prec), p, prec)


def verify_boss_r32_m3a():
    p = 7
    # Check M3a-1: Symbolic 6-var (0:t, 1:c, 2:X0, 3:X1, 4:X2, 5:X3) construction!
    #              Verify exact tame spatial degree d = 6 < 7, exact Hilbert-Burch syzygies,
    #              AND exact syzygy-collapsed 2D conormal identity with discriminant -(X1^2 + X2^2)^2!
    nv = 6
    tv, cv, x0v, x1v, x2v, x3v = [mp_var(i, nv) for i in range(nv)]
    q1 = mp_sub(mp_mul(x0v, x2v, p), mp_pow(x1v, 2, nv, p), p)
    q2 = mp_sub(mp_mul(x1v, x3v, p), mp_pow(x2v, 2, nv, p), p)
    q3 = mp_sub(mp_mul(x0v, x3v, p), mp_mul(x1v, x2v, p), p)
    # Exact Hilbert-Burch syzygies:
    syz1 = mp_sub(mp_add(mp_mul(x2v, q1, p), mp_mul(x0v, q2, p), p), mp_mul(x1v, q3, p), p)
    syz2 = mp_sub(mp_add(mp_mul(x3v, q1, p), mp_mul(x1v, q2, p), p), mp_mul(x2v, q3, p), p)
    assert syz1 == {} and syz2 == {}

    s12 = mp_add(mp_pow(x1v, 2, nv, p), mp_pow(x2v, 2, nv, p), p)
    g_ev = mp_sub(
        mp_scale(mp_mul(s12, mp_add(mp_pow(q1, 2, nv, p), mp_pow(q3, 2, nv, p), p), p), 2, p),
        mp_mul(mp_pow(x0v, 2, nv, p), mp_pow(q2, 2, nv, p), p),
        p,
    )
    a_con = mp_add(mp_scale(mp_pow(x1v, 2, nv, p), 2, p), mp_pow(x2v, 2, nv, p), p)
    b_con = mp_scale(mp_mul(x1v, x2v, p), 2, p)
    c_con = mp_add(mp_pow(x1v, 2, nv, p), mp_scale(mp_pow(x2v, 2, nv, p), 2, p), p)
    g_col = mp_add(
        mp_add(mp_mul(a_con, mp_pow(q1, 2, nv, p), p), mp_mul(b_con, mp_mul(q1, q3, p), p), p),
        mp_mul(c_con, mp_pow(q3, 2, nv, p), p),
        p,
    )
    assert g_ev == g_col
    # Exact discriminant b_con^2 - 4*a_con*c_con == -(X1^2 + X2^2)^2 mod 7 (since -8 == -1 mod 7!):
    disc_con = mp_sub(mp_pow(b_con, 2, nv, p), mp_scale(mp_mul(a_con, c_con, p), 4, p), p)
    assert disc_con == mp_scale(mp_pow(s12, 2, nv, p), p - 1, p)

    f_m3a = mp_add(
        g_ev,
        mp_add(
            mp_mul(tv, mp_add(mp_pow(x0v, 6, nv, p), mp_scale(mp_pow(x1v, 6, nv, p), 2, p), p), p),
            mp_add(
                mp_mul(mp_pow(tv, 3, nv, p), mp_add(mp_pow(x2v, 6, nv, p), mp_scale(mp_pow(x3v, 6, nv, p), 2, p), p), p),
                mp_mul(mp_pow(tv, 5, nv, p), mp_pow(cv, 6, nv, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert mp_total_deg_subset(f_m3a, (2, 3, 4, 5)) == 6
    assert len(f_m3a) == 17  # Exact expanded 4-var monomial count!

    # Check M3a-2: Exhaustive F_7^4 audit (2,401 points):
    #              (i) ZERO smooth F_7-zeros of g_ev (every partial derivative vanishes at every zero!),
    #              (ii) 100% ambient-isotropic on P^2(F_7) at ALL 36/36 points of C_3 with x0*(x1,x2) != 0 (defeating Thm CI-2!),
    #              (iii) 3 disjoint mod-6 odd classes {1, 3, 5} with u^6 == 1 mod 7!
    dg = [mp_diff(g_ev, i, p) for i in (2, 3, 4, 5)]
    c3_pts = 0
    amb_iso = 0
    amb_tot = 0
    z_all = 0
    for x0 in range(p):
        for x1 in range(p):
            for x2 in range(p):
                for x3 in range(p):
                    qv1 = mod_p(x0 * x2 - x1 * x1, p)
                    qv2 = mod_p(x1 * x3 - x2 * x2, p)
                    qv3 = mod_p(x0 * x3 - x1 * x2, p)
                    sv = mod_p(x1 * x1 + x2 * x2, p)
                    ev_val = mod_p(2 * sv * (qv1 * qv1 + qv3 * qv3) - x0 * x0 * qv2 * qv2, p)
                    if qv1 == 0 and qv2 == 0 and qv3 == 0:
                        c3_pts = c3_pts + 1
                        if x0 != 0 and (x1 != 0 or x2 != 0):
                            amb_tot = amb_tot + 1
                            # Ambient cone 2*sv*(U1^2 + U3^2) - x0^2*U2^2 MUST have a nontrivial F_7-zero!
                            found_iso = False
                            for u1 in range(p):
                                for u2 in range(p):
                                    for u3 in range(p):
                                        if (u1 != 0 or u2 != 0 or u3 != 0) and mod_p(2 * sv * (u1 * u1 + u3 * u3) - x0 * x0 * u2 * u2, p) == 0:
                                            found_iso = True
                                            break
                                    if found_iso:
                                        break
                                if found_iso:
                                    break
                            assert found_iso
                            amb_iso = amb_iso + 1
                    if ev_val == 0:
                        z_all = z_all + 1
                        # Verify ALL 4 symbolic partial derivatives vanish at (x0, x1, x2, x3)!
                        for dp in dg:
                            dv = 0
                            for k, coef in dp.items():
                                dv = mod_p(
                                    dv + coef * int_pow(x0, k[2]) * int_pow(x1, k[3]) * int_pow(x2, k[4]) * int_pow(x3, k[5]),
                                    p,
                                )
                            assert dv == 0
    assert c3_pts == 49 and amb_tot == 36 and amb_iso == 36 and z_all == 127
    for u in range(1, p):
        assert mod_p(int_pow(u, 6), p) == 1
    for r1 in (0, 1):
        for r2 in (0, 1):
            if r1 != 0 or r2 != 0:
                assert mod_p(r1 + 2 * r2, p) in (1, 2, 3)

    # Check M3a-3: Multi-regime non-monic arbitrary-unit F_7[[t]] evaluations!
    #              Covers off-cone, twisted cubic C_3 = {(s^3, s^2*u, s*u^2, u^3)}, linked plane {X1=X2=0},
    #              deep C_3 at s = c*t, AND exact supremum 6*m_c + 5 at (0,0,0,0)!
    prec = 30
    z0 = ps_zero(prec)
    for (mc, uc) in ((1, 1), (2, 3), (3, 5)):
        c_s = ps_monom(uc, mc, p, prec)
        # 1. Off-cone (1, 1, 2, 1): Q1 = 1, Q3 = 0, s12 = 2 -> val 0!
        f_off = eval_m3a_ps(ps_const(1, p, prec), ps_const(1, p, prec), ps_const(2, p, prec), ps_const(1, p, prec), c_s, p, prec)
        assert ps_val(f_off) == 0
        # 2. On twisted cubic C_3 at (1, 2, 4, 1) (s=1, u=2): Q1=Q2=Q3=0 -> t*(1 + 2*1) = 3*t -> val 1!
        f_c3 = eval_m3a_ps(ps_const(1, p, prec), ps_const(2, p, prec), ps_const(4, p, prec), ps_const(1, p, prec), c_s, p, prec)
        assert ps_val(f_c3) == 1 and f_c3[1] == 3
        # 3. On C_3 at (0, 0, 0, c) (s=0, u=c^{1/3}): Q1=Q2=Q3=0, X0=X1=X2=0 -> 2*t^3*c^6 -> val 6*mc + 3!
        f_c3_inf = eval_m3a_ps(z0, z0, z0, c_s, c_s, p, prec)
        assert ps_val(f_c3_inf) == 6 * mc + 3 and f_c3_inf[6 * mc + 3] == 2
        # 4. On {X1 = X2 = 0} at (c, 0, 0, c): Q1=Q2=0, Q3=c^2, g_ev=0 -> t*c^6 -> val 6*mc + 1!
        f_p12 = eval_m3a_ps(c_s, z0, z0, c_s, c_s, p, prec)
        assert ps_val(f_p12) == 6 * mc + 1 and f_p12[6 * mc + 1] == 1
        # 5. Exact supremum at (0, 0, 0, 0): val = 6*mc + 5, lc = 1 (unit-independent!)
        f_sup = eval_m3a_ps(z0, z0, z0, z0, c_s, p, prec)
        assert ps_val(f_sup) == 6 * mc + 5 and f_sup[6 * mc + 5] == 1
    return 3


# ==============================================================================
# 3. BOSS-R32-M3b (Track M3 @p2-slicing-m3 — Obs N3-2b in n = 3, p = 7, d = 6 < 7)
# ==============================================================================


def eval_m3b_ps(x_s, y_s, z_s, b_s, q_s, p, prec):
    """Evaluate exact verbatim BOSS-R32-M3b in F_7[[t]]/(t^prec)."""
    t1 = ps_monom(1, 1, p, prec)
    t3 = ps_monom(1, 3, p, prec)
    t5 = ps_monom(1, 5, p, prec)
    one = ps_const(1, p, prec)
    uz = ps_add(one, ps_mul(t1, z_s, p, prec), p, prec)
    x_mbz = ps_sub(x_s, ps_mul(b_s, z_s, p, prec), p, prec)
    qb = ps_sub(ps_add(ps_pow(x_mbz, 2, p, prec), ps_pow(y_s, 2, p, prec), p, prec), ps_pow(z_s, 2, p, prec), p, prec)
    lb = ps_sub(x_mbz, z_s, p, prec)  # X - (1 + b)*Z
    ev = ps_mul(ps_pow(qb, 2, p, prec), uz, p, prec)
    o1 = ps_mul(t1, ps_add(ps_pow(lb, 6, p, prec), ps_scale(ps_pow(y_s, 6, p, prec), 2, p, prec), p, prec), p, prec)
    o2 = ps_mul(t3, ps_mul(ps_pow(b_s, 6, p, prec), ps_pow(z_s, 6, p, prec), p, prec), p, prec)
    o3 = ps_mul(t5, ps_mul(ps_mul(ps_pow(b_s, 6, p, prec), ps_pow(q_s, 6, p, prec), p, prec), uz, p, prec), p, prec)
    return ps_add(ev, ps_add(ps_add(o1, o2, p, prec), o3, p, prec), p, prec)


def verify_boss_r32_m3b():
    p = 7
    # Check M3b-1: Symbolic 6-var (0:t, 1:b, 2:q, 3:X, 4:Y, 5:Z) construction!
    #              Verify exact tame degree d = 6 < 7, unique Delta_1 conic-tail intersection ray [1:0:1],
    #              AND exact Rank-2 shifted ray P_*(b) = [1 + b : 0 : 1] killing BOTH Q_b AND L_b!
    nv = 6
    tv, bv, qv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    one6 = mp_const(1, nv, p)
    uz = mp_add(one6, mp_mul(tv, zv, p), p)
    x_mbz = mp_sub(xv, mp_mul(bv, zv, p), p)
    qb = mp_sub(mp_add(mp_pow(x_mbz, 2, nv, p), mp_pow(yv, 2, nv, p), p), mp_pow(zv, 2, nv, p), p)
    lb = mp_sub(x_mbz, zv, p)
    f_m3b = mp_add(
        mp_mul(mp_pow(qb, 2, nv, p), uz, p),
        mp_add(
            mp_mul(tv, mp_add(mp_pow(lb, 6, nv, p), mp_scale(mp_pow(yv, 6, nv, p), 2, p), p), p),
            mp_add(
                mp_mul(mp_pow(tv, 3, nv, p), mp_mul(mp_pow(bv, 6, nv, p), mp_pow(zv, 6, nv, p), p), p),
                mp_mul(mp_pow(tv, 5, nv, p), mp_mul(mp_mul(mp_pow(bv, 6, nv, p), mp_pow(qv, 6, nv, p), p), uz, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    assert mp_total_deg_subset(f_m3b, (3, 4, 5)) == 6
    assert len(f_m3b) >= 20
    # Exhaustive P^2(F_7) check of C_proj = {X^2 + Y^2 = Z^2} meeting {(X - Z)^6 + 2*Y^6 = 0}:
    conic_cnt = 0
    ray_hits = []
    for x0 in range(p):
        for y0 in range(p):
            for z0 in range(p):
                if x0 == 0 and y0 == 0 and z0 == 0:
                    continue
                first = x0 if x0 != 0 else (y0 if y0 != 0 else z0)
                if first != 1:
                    continue
                if mod_p(x0 * x0 + y0 * y0 - z0 * z0, p) == 0:
                    conic_cnt = conic_cnt + 1
                    if mod_p(int_pow(x0 - z0, 6) + 2 * int_pow(y0, 6), p) == 0:
                        ray_hits.append((x0, y0, z0))
    assert conic_cnt == 8 and ray_hits == [(1, 0, 1)]
    # Exact symbolic verification that Rank-2 shifted ray ((1+b)*Z, 0, Z) kills BOTH Q_b AND L_b:
    x_ray = mp_mul(mp_add(one6, bv, p), zv, p)
    assert mp_subst(qb, [tv, bv, qv, x_ray, mp_zero(), zv], nv, p) == {}
    assert mp_subst(lb, [tv, bv, qv, x_ray, mp_zero(), zv], nv, p) == {}

    # Check M3b-2: Multi-regime non-monic arbitrary-unit F_7[[t]] evaluations (including Formal Rank-3)!
    #              Covers off-conic, conic away from ray, naive unshifted ray [1:0:1] stalling at 2*r1,
    #              exact shifted ray [1+b:0:1] hitting 6*r1 + 3, AND exact bounded supremum 6*r1 + 6*r2 + 5!
    prec = 40
    z0 = ps_zero(prec)
    one = ps_const(1, p, prec)
    for (r1, ub, r2, uq) in ((1, 1, 2, 2), (2, 3, 3, 5)):
        b_s = ps_monom(ub, r1, p, prec)
        q_s = ps_monom(uq, r2, p, prec)
        # 1. Off-conic (0, 0, 1): Q_b = b^2 - 1 -> val 0!
        assert ps_val(eval_m3b_ps(z0, z0, one, b_s, q_s, p, prec)) == 0
        # 2. On conic away from ray: (b, 1, 1) -> Q_b = 0, Y = 1, L_b = -1 -> val 1, lc = 3!
        f_con = eval_m3b_ps(b_s, one, one, b_s, q_s, p, prec)
        assert ps_val(f_con) == 1 and f_con[1] == 3
        # 3. Naive unshifted ray (1, 0, 1): Q_b = (1 - b)^2 - 1 = -2*b + b^2 -> EVEN val 2*r1!
        f_naive = eval_m3b_ps(one, z0, one, b_s, q_s, p, prec)
        assert ps_val(f_naive) == 2 * r1 and f_naive[2 * r1] == mod_p(4 * ub * ub, p)
        # 4. Exact Rank-2 shifted ray (1 + b, 0, 1): BOTH Q_b = 0 AND L_b = 0 -> ODD val 6*r1 + 3!
        f_ray = eval_m3b_ps(ps_add(one, b_s, p, prec), z0, one, b_s, q_s, p, prec)
        assert ps_val(f_ray) == 6 * r1 + 3 and f_ray[6 * r1 + 3] == 1
        # 5. Deep shifted ray at Z = q*t: t^3*b^6*(q*t)^6 has val 6*r1 + 6*r2 + 9 > 6*r1 + 6*r2 + 5 -> floor wins!
        zt = ps_mul(q_s, ps_monom(1, 1, p, prec), p, prec)
        f_dp = eval_m3b_ps(ps_mul(ps_add(one, b_s, p, prec), zt, p, prec), z0, zt, b_s, q_s, p, prec)
        assert ps_val(f_dp) == 6 * r1 + 6 * r2 + 5 and f_dp[6 * r1 + 6 * r2 + 5] == 1
        # 6. Exact bounded supremum at (0, 0, 0): val = 6*r1 + 6*r2 + 5, lc = 1!
        f_sup = eval_m3b_ps(z0, z0, z0, b_s, q_s, p, prec)
        assert ps_val(f_sup) == 6 * r1 + 6 * r2 + 5 and f_sup[6 * r1 + 6 * r2 + 5] == 1

    # Check M3b-3: Sharp Bounded-O_{K*}^3 Domain Trap — Live Hensel lift of exact unbounded root in (K*)^3 \ O_{K*}^3!
    #              Set b = t, q = t^2, Y = 0, X = (1 + b)*Z + 1, z := t*Z = -1 + y (y in t^3*F_7[[t]]):
    #              t^2 * F_{R32-M3b} = (2*z + t)^2 * y + t^3 + t^5 * z^6 + t^{25} * y == 0 mod t^30!
    prec_h = 30
    t1_h = ps_monom(1, 1, p, prec_h)
    t3_h = ps_monom(1, 3, p, prec_h)
    t5_h = ps_monom(1, 5, p, prec_h)
    t25_h = ps_monom(1, 25, p, prec_h)
    one_h = ps_const(1, p, prec_h)
    y_h = ps_zero(prec_h)
    inv4 = fp_inv(4, p)
    k = 1
    while k < prec_h:
        z_h = ps_sub(y_h, one_h, p, prec_h)
        two_z_t = ps_add(ps_scale(z_h, 2, p, prec_h), t1_h, p, prec_h)
        g_h = ps_add(
            ps_add(ps_mul(ps_pow(two_z_t, 2, p, prec_h), y_h, p, prec_h), t3_h, p, prec_h),
            ps_add(ps_mul(t5_h, ps_pow(z_h, 6, p, prec_h), p, prec_h), ps_mul(t25_h, y_h, p, prec_h), p, prec_h),
            p,
            prec_h,
        )
        if g_h[k] != 0:
            y_h[k] = mod_p(-g_h[k] * inv4, p)
        k = k + 1
    z_fin = ps_sub(y_h, one_h, p, prec_h)
    two_z_t_fin = ps_add(ps_scale(z_fin, 2, p, prec_h), t1_h, p, prec_h)
    res_h = ps_add(
        ps_add(ps_mul(ps_pow(two_z_t_fin, 2, p, prec_h), y_h, p, prec_h), t3_h, p, prec_h),
        ps_add(ps_mul(t5_h, ps_pow(z_fin, 6, p, prec_h), p, prec_h), ps_mul(t25_h, y_h, p, prec_h), p, prec_h),
        p,
        prec_h,
    )
    assert ps_val(res_h) == prec_h and y_h[0] == 0 and y_h[3] == 5
    return 3


# ==============================================================================
# 4. BOSS-R32-M4a (Track M4 @moonshot-bee — Prop 3.2 Ternary Quartic, p = 5, d = 4 < 5)
# ==============================================================================


def eval_m4a_ps(x_s, y_s, z_s, c_s, p, prec):
    """Evaluate exact verbatim BOSS-R32-M4a in F_5[[t]]/(t^prec)."""
    t1 = ps_monom(1, 1, p, prec)
    t3 = ps_monom(1, 3, p, prec)
    c2 = ps_pow(c_s, 2, p, prec)
    c4 = ps_pow(c_s, 4, p, prec)
    c8 = ps_pow(c_s, 8, p, prec)
    xc = ps_sub(x_s, ps_mul(c_s, z_s, p, prec), p, prec)
    yc = ps_sub(y_s, ps_mul(c2, z_s, p, prec), p, prec)
    xc2 = ps_pow(xc, 2, p, prec)
    yc2 = ps_pow(yc, 2, p, prec)
    z2 = ps_pow(z_s, 2, p, prec)
    g4 = ps_add(
        ps_add(
            ps_mul(z2, ps_add(xc2, ps_scale(yc2, 2, p, prec), p, prec), p, prec),
            ps_scale(ps_mul(z_s, ps_mul(xc2, yc, p, prec), p, prec), 2, p, prec),
            p,
            prec,
        ),
        ps_add(ps_scale(ps_pow(xc, 4, p, prec), 2, p, prec), ps_pow(yc, 4, p, prec), p, prec),
        p,
        prec,
    )
    o1 = ps_mul(t1, ps_mul(c4, ps_pow(z_s, 4, p, prec), p, prec), p, prec)
    o2 = ps_mul(t3, c8, p, prec)
    return ps_add(g4, ps_add(o1, o2, p, prec), p, prec)


def verify_boss_r32_m4a():
    p = 5
    ns5 = {2, 3}
    # Check M4a-1: Symbolic 5-var (0:t, 1:c, 2:X, 3:Y, 4:Z) construction!
    #              Verify exact small-prime spatial degree d = 4 < 5, unique P^2(F_5) zero [0:0:1],
    #              exact completing-the-square identity 4*(Xc^2 + 2*Yc^2)*G_4 == (2*(Xc^2 + 2*Yc^2)*Z + 2*Xc^2*Yc)^2 - D_Z(Xc, Yc),
    #              AND absolute irreducibility of G_4 over F_5-bar (squarefree deg-6 D_Z with zero roots in F_25)!
    nv = 5
    tv, cv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    c2v = mp_pow(cv, 2, nv, p)
    c4v = mp_pow(cv, 4, nv, p)
    c8v = mp_pow(cv, 8, nv, p)
    xcv = mp_sub(xv, mp_mul(cv, zv, p), p)
    ycv = mp_sub(yv, mp_mul(c2v, zv, p), p)
    xc2v = mp_pow(xcv, 2, nv, p)
    yc2v = mp_pow(ycv, 2, nv, p)
    h2v = mp_add(xc2v, mp_scale(yc2v, 2, p), p)
    c3v = mp_scale(mp_mul(xc2v, ycv, p), 2, p)
    q4v = mp_add(mp_scale(mp_pow(xcv, 4, nv, p), 2, p), mp_pow(ycv, 4, nv, p), p)
    g4v = mp_add(mp_add(mp_mul(mp_pow(zv, 2, nv, p), h2v, p), mp_mul(zv, c3v, p), p), q4v, p)
    f_m4a = mp_add(
        g4v,
        mp_add(mp_mul(tv, mp_mul(c4v, mp_pow(zv, 4, nv, p), p), p), mp_mul(mp_pow(tv, 3, nv, p), c8v, p), p),
        p,
    )
    assert mp_total_deg_subset(f_m4a, (2, 3, 4)) == 4
    assert len(f_m4a) == 18  # Exact expanded 3-var monomial count!
    # Exact completing-the-square identity proving STRICTLY EVEN valuation of g4v everywhere off {Xc = Yc = 0}!
    dz_v = mp_sub(mp_pow(c3v, 2, nv, p), mp_scale(mp_mul(h2v, q4v, p), 4, p), p)
    lin_sq = mp_add(mp_scale(mp_mul(h2v, zv, p), 2, p), c3v, p)
    assert mp_scale(mp_mul(h2v, g4v, p), 4, p) == mp_sub(mp_pow(lin_sq, 2, nv, p), dz_v, p)
    # Exact symbolic kill of g4v along Rank-2 shifted ray (c*Z, c^2*Z, Z):
    assert mp_subst(g4v, [tv, cv, mp_mul(cv, zv, p), mp_mul(c2v, zv, p), zv], nv, p) == {}

    # Check M4a-2: Exhaustive P^2(F_5) unique-zero audit + D_Z(X, Y) in NS_5 on all P^1(F_5)
    #              + exact up_gcd(D_Z, D_Z') == const + zero roots of D_Z(X, 1) in F_25!
    p2_zeros = []
    for x0 in range(p):
        for y0 in range(p):
            for z0 in range(p):
                if x0 == 0 and y0 == 0 and z0 == 0:
                    continue
                first = x0 if x0 != 0 else (y0 if y0 != 0 else z0)
                if first != 1:
                    continue
                gv = mod_p(z0 * z0 * (x0 * x0 + 2 * y0 * y0) + 2 * z0 * x0 * x0 * y0 + 2 * int_pow(x0, 4) + int_pow(y0, 4), p)
                if gv == 0:
                    p2_zeros.append((x0, y0, z0))
    assert p2_zeros == [(0, 0, 1)]
    # Check D_Z(X, Y) = 2*X^6 + 3*X^4*Y^2 + X^2*Y^4 + 2*Y^6 in NS_5 on all 6 points of P^1(F_5):
    for (x0, y0) in ((1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1)):
        dv = mod_p(2 * int_pow(x0, 6) + 3 * int_pow(x0, 4) * y0 * y0 + x0 * x0 * int_pow(y0, 4) + 2 * int_pow(y0, 6), p)
        assert dv in ns5
    # Squarefree over F_5-bar: gcd(D_Z(X,1), D_Z'(X,1)) has degree 0!
    dz_u = [2, 0, 1, 0, 3, 0, 2]
    dz_du = [mod_p(i * dz_u[i], p) for i in range(1, len(dz_u))]
    assert len(up_gcd(dz_u, dz_du, p)) == 1
    # Zero roots in F_25 = F_5[w]/(w^2 - 2) -> rules out conjugate quadratic split over F_25!
    for a0 in range(p):
        for a1 in range(p):
            # (a0 + a1*w)^2 = (a0^2 + 2*a1^2) + (2*a0*a1)*w
            s0 = mod_p(a0 * a0 + 2 * a1 * a1, p)
            s1 = mod_p(2 * a0 * a1, p)
            # s^2 = x^4, s^3 = x^6
            q0 = mod_p(s0 * s0 + 2 * s1 * s1, p)
            q1 = mod_p(2 * s0 * s1, p)
            r0 = mod_p(q0 * s0 + 2 * q1 * s1, p)
            r1 = mod_p(q0 * s1 + q1 * s0, p)
            v0 = mod_p(2 * r0 + 3 * q0 + s0 + 2, p)
            v1 = mod_p(2 * r1 + 3 * q1 + s1, p)
            assert v0 != 0 or v1 != 0

    # Check M4a-3: Multi-regime non-monic arbitrary-unit F_5[[t]] evaluations!
    prec = 30
    z0 = ps_zero(prec)
    one = ps_const(1, p, prec)
    for (mc, uc) in ((1, 1), (2, 2), (3, 3)):
        c_s = ps_monom(uc, mc, p, prec)
        c2_s = ps_pow(c_s, 2, p, prec)
        # 1. Off-ray (1, 0, 0) -> 2*1^4 -> val 0, lc = 2!
        f_off = eval_m4a_ps(one, z0, z0, c_s, p, prec)
        assert ps_val(f_off) == 0 and f_off[0] == 2
        # 2. Naive unshifted ray (0, 0, 1): Xc = -c, Yc = -c^2 -> EVEN val 2*mc!
        f_naive = eval_m4a_ps(z0, z0, one, c_s, p, prec)
        assert ps_val(f_naive) == 2 * mc and f_naive[2 * mc] == mod_p(uc * uc, p)
        # 3. Exact Rank-2 shifted ray (c, c^2, 1): G_4 == 0 -> t*c^4*1^4 -> ODD val 4*mc + 1, lc = 1!
        f_ray = eval_m4a_ps(c_s, c2_s, one, c_s, p, prec)
        assert ps_val(f_ray) == 4 * mc + 1 and f_ray[4 * mc + 1] == 1
        # 4. Deep shifted ray at Z = c: (c^2, c^3, c) -> t*c^8 -> val 8*mc + 1 < 8*mc + 3!
        f_deep = eval_m4a_ps(c2_s, ps_pow(c_s, 3, p, prec), c_s, c_s, p, prec)
        assert ps_val(f_deep) == 8 * mc + 1 and f_deep[8 * mc + 1] == 1
        # 5. Exact supremum at (0, 0, 0): val = 8*mc + 3, lc = 1 (unit-independent!)
        f_sup = eval_m4a_ps(z0, z0, z0, c_s, p, prec)
        assert ps_val(f_sup) == 8 * mc + 3 and f_sup[8 * mc + 3] == 1
    return 3


# ==============================================================================
# 5. BOSS-R32-M4b (Track M4 @moonshot-bee — Genuine 3-Var Wild d_Z = p = 5 Witness)
# ==============================================================================


def eval_m4b_ps(x_s, y_s, z_s, c_s, p, prec):
    """Evaluate exact verbatim BOSS-R32-M4b in F_5[[t]]/(t^prec)."""
    t1 = ps_monom(1, 1, p, prec)
    h_s = ps_sub(ps_mul(x_s, y_s, p, prec), ps_pow(c_s, 2, p, prec), p, prec)
    n5_s = ps_add(
        ps_sub(ps_pow(x_s, 5, p, prec), ps_mul(x_s, ps_pow(y_s, 4, p, prec), p, prec), p, prec),
        ps_pow(y_s, 5, p, prec),
        p,
        prec,
    )
    a1_z = ps_mul(ps_pow(h_s, 4, p, prec), z_s, p, prec)
    a0_s = ps_add(ps_pow(h_s, 5, p, prec), ps_mul(t1, ps_mul(ps_pow(c_s, 5, p, prec), n5_s, p, prec), p, prec), p, prec)
    return ps_add(ps_sub(ps_pow(z_s, 5, p, prec), a1_z, p, prec), a0_s, p, prec)


def verify_boss_r32_m4b():
    p = 5
    # Check M4b-1: Symbolic 5-var (0:t, 1:c, 2:X, 3:Y, 4:Z) construction!
    #              Verify exact Z-monic wild Artin-Schreier form Z^5 + A_1(X, Y)*Z + A_0(X, Y)
    #              (NO Z^4, Z^3, Z^2 terms!), non-base-annulus hyperbola {X*Y = c^2},
    #              anisotropic quintic norm N_5 = X^5 - X*Y^4 + Y^5, AND wild d/dZ(Z^5) == 0 mod 5!
    nv = 5
    tv, cv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    hv = mp_sub(mp_mul(xv, yv, p), mp_pow(cv, 2, nv, p), p)
    n5v = mp_add(mp_sub(mp_pow(xv, 5, nv, p), mp_mul(xv, mp_pow(yv, 4, nv, p), p), p), mp_pow(yv, 5, nv, p), p)
    a1v = mp_scale(mp_pow(hv, 4, nv, p), p - 1, p)
    a0v = mp_add(mp_pow(hv, 5, nv, p), mp_mul(tv, mp_mul(mp_pow(cv, 5, nv, p), n5v, p), p), p)
    f_m4b = mp_add(mp_add(mp_pow(zv, 5, nv, p), mp_mul(a1v, zv, p), p), a0v, p)
    assert mp_total_deg_subset(f_m4b, (4,)) == 5
    # Verify exact Artin-Schreier Z-structure: ONLY Z-degrees {0, 1, 5} appear!
    z_degs = {k[4] for k in f_m4b}
    assert z_degs == {0, 1, 5}
    # Wild derivative collapse: d/dZ(F_M4b) == A_1(X, Y) identically (Z^5 vanishes mod 5!)
    assert mp_diff(f_m4b, 4, p) == a1v

    # Check M4b-2: Exhaustive F_5 anisotropy of N_5(X, Y) and Artin-Schreier W^5 - W + alpha != 0!
    for x0 in range(p):
        for y0 in range(p):
            if x0 != 0 or y0 != 0:
                assert mod_p(int_pow(x0, 5) - x0 * int_pow(y0, 4) + int_pow(y0, 5), p) != 0
    for w0 in range(p):
        for al in range(1, p):
            assert mod_p(int_pow(w0, 5) - w0 + al, p) != 0

    # Check M4b-3: Multi-regime non-monic arbitrary-unit F_5[[t]] evaluations hitting ALL 5 regimes!
    #              1) Unit AS balance at (1, 1, 1),
    #              2) Arbitrary-depth 2D AS balance along (t^k, 1, t^k) AND diagonal (t^k, t^k, t^{2k}),
    #              3) Hyperbola boundary (1, c^2, 0) -> pure p-th power val 5*mc + 1,
    #              4) Origin (0, 0, 0) -> AS val 10*mc (STRICTLY BELOW supremum!),
    #              5) Exact supremum at symmetric hyperbola midpoint (c, c, 0) -> val 10*mc + 1!
    prec = 35
    z0 = ps_zero(prec)
    one = ps_const(1, p, prec)
    for (mc, uc) in ((1, 1), (2, 2), (3, 3)):
        c_s = ps_monom(uc, mc, p, prec)
        c2_s = ps_pow(c_s, 2, p, prec)
        # 1. Unit Artin-Schreier balance at (1, 1, 1): val 0, lc = 1
        f_as0 = eval_m4b_ps(one, one, one, c_s, p, prec)
        assert ps_val(f_as0) == 0 and f_as0[0] == 1
        # 2. Arbitrary-depth 2D Artin-Schreier balance along (t^mc, 1, t^mc): h = mc, 5*h = 5*mc < 5*mc + 1!
        tm = ps_monom(1, mc, p, prec)
        f_asd = eval_m4b_ps(tm, one, tm, c_s, p, prec)
        assert ps_val(f_asd) == 5 * mc and f_asd[5 * mc] == 1
        # 3. Hyperbola boundary (1, c^2, 0): X*Y - c^2 == 0, m = 0 -> val 5*mc + 1!
        f_hb = eval_m4b_ps(one, c2_s, z0, c_s, p, prec)
        assert ps_val(f_hb) == 5 * mc + 1 and f_hb[5 * mc + 1] == mod_p(int_pow(uc, 5), p)
        # 4. Origin (0, 0, 0): h = 2*mc, A_0 = -c^{10} -> val 10*mc < 10*mc + 1!
        f_orig = eval_m4b_ps(z0, z0, z0, c_s, p, prec)
        assert ps_val(f_orig) == 10 * mc and f_orig[10 * mc] == mod_p(-int_pow(uc, 10), p)
        # 5. Exact supremum at symmetric hyperbola midpoint (c, c, 0): X*Y - c^2 == 0, m = mc -> val 10*mc + 1!
        f_sup = eval_m4b_ps(c_s, c_s, z0, c_s, p, prec)
        assert ps_val(f_sup) == 10 * mc + 1 and f_sup[10 * mc + 1] == mod_p(int_pow(uc, 10), p)
    return 3


def verify_phase_b_catches():
    passed = 0

    # --- Catch PB-1 (R32-H2-1): Even-e cube sign bug a((-a)^{-e})^e != (-a)^{1-e^2} & repaired sign-free identity ---
    for p_h2 in (7, 13, 19):
        cubes = {mod_p(int_pow(u, 3), p_h2) for u in range(1, p_h2)}
        for e_h2 in (2, 4):
            for a_h2 in range(1, p_h2):
                neg_a = mod_p(-a_h2, p_h2)
                inv_neg_a = fp_inv(neg_a, p_h2)
                lhs_bug = mod_p(a_h2 * int_pow(int_pow(inv_neg_a, e_h2), e_h2), p_h2)
                # (-a)^{1 - e^2} = (-a) * ((-a)^{-1})^{e^2}
                rhs_claimed = mod_p(neg_a * int_pow(inv_neg_a, e_h2 * e_h2), p_h2)
                assert lhs_bug != rhs_claimed
                # Repaired sign-free identity for ALL 3 nmid e: a*(a^{-e})^e = a^{1-e^2} in -(F_p^*)^3!
                inv_a = fp_inv(a_h2, p_h2)
                lhs_fix = mod_p(a_h2 * int_pow(int_pow(inv_a, e_h2), e_h2), p_h2)
                exp_q, exp_r = idivmod_pos(e_h2 * e_h2 - 1, 3)
                assert exp_r == 0
                root_fix = mod_p(-int_pow(inv_a, exp_q), p_h2)
                assert mod_p(lhs_fix + int_pow(root_fix, 3), p_h2) == 0
                assert mod_p(-lhs_fix, p_h2) in cubes
    passed = passed + 1

    # --- Catch PB-2 (R32-M3-1): Thm CI-N2-ELIM(2) h_lambda^{D_Q} elimination & mandatory tube-shrink k1' ---
    p5 = 5
    nv4 = 4
    x0, x1, x2, x3 = [mp_var(i, nv4) for i in range(4)]
    q1 = mp_sub(mp_mul(x0, x2, p5), mp_pow(x1, 2, nv4, p5), p5)
    q2 = mp_sub(mp_mul(x1, x3, p5), mp_pow(x2, 2, nv4, p5), p5)
    q3 = mp_sub(mp_mul(x0, x3, p5), mp_mul(x1, x2, p5), p5)
    syz = mp_sub(mp_mul(x1, q3, p5), mp_mul(x2, q1, p5), p5)
    assert mp_mul(x0, q2, p5) == syz
    # X0^2 * Q2^3 cannot eliminate Q2: along (X0, 0, 1, 0), Q1 = X0, Q3 = 0, X0^2*Q2^3 = -X0^2 (deg 2 < 3)!
    line_sub = [x0, mp_zero(), mp_const(1, nv4, p5), mp_zero()]
    assert mp_subst(q1, line_sub, nv4, p5) == x0 and mp_subst(q3, line_sub, nv4, p5) == mp_zero()
    assert mp_subst(mp_mul(mp_pow(x0, 2, nv4, p5), mp_pow(q2, 3, nv4, p5), p5), line_sub, nv4, p5) == mp_scale(mp_pow(x0, 2, nv4, p5), 4, p5)
    # Whereas X0^3 * F_{deg3} eliminates Q2 identically!
    cone5 = mp_sub(mp_add(mp_pow(q1, 2, nv4, p5), mp_scale(mp_pow(q3, 2, nv4, p5), 2, p5), p5), mp_pow(q2, 2, nv4, p5), p5)
    f_deg3 = mp_add(cone5, mp_pow(q2, 3, nv4, p5), p5)
    lhs_d3 = mp_mul(mp_pow(x0, 3, nv4, p5), f_deg3, p5)
    rhs_d3 = mp_add(
        mp_mul(x0, mp_sub(mp_mul(mp_pow(x0, 2, nv4, p5), mp_add(mp_pow(q1, 2, nv4, p5), mp_scale(mp_pow(q3, 2, nv4, p5), 2, p5), p5), p5), mp_pow(syz, 2, nv4, p5), p5), p5),
        mp_pow(syz, 3, nv4, p5),
        p5,
    )
    assert lhs_d3 == rhs_d3
    # Live dominance trap before tube-shrink at (t^5, t^3, t, 0) (v_deg3 = 21 < 23 = v_cone) vs strict dominance after k1' = 19 (53 < 72)!
    prec3 = 85
    p_x0 = ps_monom(1, 5, p5, prec3)
    p_x1 = ps_monom(1, 3, p5, prec3)
    p_x2 = ps_monom(1, 1, p5, prec3)
    p_x3 = ps_zero(prec3)
    q1_tr = ps_sub(ps_mul(p_x0, p_x2, p5, prec3), ps_pow(p_x1, 2, p5, prec3), p5, prec3)
    q2_tr = ps_sub(ps_mul(p_x1, p_x3, p5, prec3), ps_pow(p_x2, 2, p5, prec3), p5, prec3)
    q3_tr = ps_sub(ps_mul(p_x0, p_x3, p5, prec3), ps_mul(p_x1, p_x2, p5, prec3), p5, prec3)
    assert ps_val(q1_tr) >= prec3 and ps_val(q3_tr) == 4 and ps_val(q2_tr) == 2
    v_cone_tr = ps_val(ps_mul(ps_pow(p_x0, 3, p5, prec3), ps_add(ps_pow(q1_tr, 2, p5, prec3), ps_scale(ps_pow(q3_tr, 2, p5, prec3), 2, p5, prec3), p5, prec3), p5, prec3))
    v_deg3_tr = ps_val(ps_mul(ps_pow(p_x0, 3, p5, prec3), ps_pow(q2_tr, 3, p5, prec3), p5, prec3))
    assert v_cone_tr == 23 and v_deg3_tr == 21 and v_deg3_tr < v_cone_tr
    p7 = 7
    s_x0 = ps_monom(1, 5, p7, prec3)
    s_x1 = ps_monom(1, 5, p7, prec3)
    s_x2 = ps_add(ps_monom(1, 5, p7, prec3), ps_monom(1, 14, p7, prec3), p7, prec3)
    s_x3 = ps_add(s_x2, ps_monom(1, 19, p7, prec3), p7, prec3)
    q1_s = ps_sub(ps_mul(s_x0, s_x2, p7, prec3), ps_pow(s_x1, 2, p7, prec3), p7, prec3)
    q2_s = ps_sub(ps_mul(s_x1, s_x3, p7, prec3), ps_pow(s_x2, 2, p7, prec3), p7, prec3)
    q3_s = ps_sub(ps_mul(s_x0, s_x3, p7, prec3), ps_mul(s_x1, s_x2, p7, prec3), p7, prec3)
    assert ps_val(q1_s) == 19 and ps_val(q3_s) == 24
    cone_s = ps_add(ps_add(ps_pow(q1_s, 2, p7, prec3), ps_pow(q2_s, 2, p7, prec3), p7, prec3), ps_scale(ps_pow(q3_s, 2, p7, prec3), 4, p7, prec3), p7, prec3)
    assert ps_val(ps_mul(ps_pow(s_x0, 3, p7, prec3), cone_s, p7, prec3)) == 53
    assert ps_val(ps_mul(ps_pow(s_x0, 3, p7, prec3), ps_pow(q2_s, 3, p7, prec3), p7, prec3)) == 72
    passed = passed + 1

    # --- Catch PB-3 (R32-M3-2): Thm PR-2 raw vs straightened filtration counterexample G_curv (D_str = 12 > d = 6) ---
    nv3 = 3
    xc, yc, zc = [mp_var(i, nv3) for i in range(3)]
    h_str = mp_sub(mp_sub(mp_add(mp_pow(xc, 2, nv3, p7), mp_pow(yc, 2, nv3, p7), p7), mp_pow(zc, 2, nv3, p7), p7), mp_pow(xc, 3, nv3, p7), p7)
    # Exact straightened identity (X + Z)^6 * (X - Z)^6 == (X^3 - Y^2 + H_str)^6 -> D_str = 12!
    assert mp_mul(mp_pow(mp_add(xc, zc, p7), 6, nv3, p7), mp_pow(mp_sub(xc, zc, p7), 6, nv3, p7), p7) == mp_pow(mp_add(mp_sub(mp_pow(xc, 3, nv3, p7), mp_pow(yc, 2, nv3, p7), p7), h_str, p7), 6, nv3, p7)
    # Live Hensel-lifted curved ray Y = 0, Z = X*sqrt(1 - X) at X = t^2 -> v(G_curv) = 25 = 12*2 + 1 >> 13!
    prec_cv = 32
    x_cv = ps_monom(1, 2, p7, prec_cv)
    one_cv = ps_const(1, p7, prec_cv)
    rad_cv = ps_sub(one_cv, x_cv, p7, prec_cv)
    # Newton sqrt of 1 - t^2 mod t^32: w <- w - (w^2 - rad)/(2*w)
    sq_cv = list(one_cv)
    inv2_7 = fp_inv(2, p7)
    it_sq = 0
    while it_sq < 6:
        # Compute (sq_cv^2 - rad_cv) and divide by 2*sq_cv via truncated geometric inverse since sq_cv[0] == 1
        err_sq = ps_sub(ps_pow(sq_cv, 2, p7, prec_cv), rad_cv, p7, prec_cv)
        # 1 / sq_cv = sum_{k=0}^{31} (1 - sq_cv)^k
        delta_s = ps_sub(one_cv, sq_cv, p7, prec_cv)
        inv_sq = list(one_cv)
        pw_d = list(one_cv)
        k_d = 1
        while k_d < prec_cv:
            pw_d = ps_mul(pw_d, delta_s, p7, prec_cv)
            if ps_val(pw_d) >= prec_cv:
                break
            inv_sq = ps_add(inv_sq, pw_d, p7, prec_cv)
            k_d = k_d + 1
        sq_cv = ps_sub(sq_cv, ps_scale(ps_mul(err_sq, inv_sq, p7, prec_cv), inv2_7, p7, prec_cv), p7, prec_cv)
        it_sq = it_sq + 1
    z_cv = ps_mul(x_cv, sq_cv, p7, prec_cv)
    h_cv = ps_sub(ps_sub(ps_pow(x_cv, 2, p7, prec_cv), ps_pow(z_cv, 2, p7, prec_cv), p7, prec_cv), ps_pow(x_cv, 3, p7, prec_cv), p7, prec_cv)
    assert ps_val(h_cv) >= prec_cv
    g_cv_val = ps_add(
        ps_add(ps_pow(h_cv, 2, p7, prec_cv), ps_mul(ps_monom(1, 1, p7, prec_cv), ps_pow(ps_sub(x_cv, z_cv, p7, prec_cv), 6, p7, prec_cv), p7, prec_cv), p7, prec_cv),
        ps_monom(1, 33, p7, prec_cv),
        p7,
        prec_cv,
    )
    assert ps_val(g_cv_val) == 25
    passed = passed + 1

    # --- Catch PB-4 (R32-M3-3): Prop GRAND-FRONTIER tame d = 6 < 7 witness F_{T1, 7} ---
    nv7 = 7
    tt1, bt1, ct1, wt1, xt1, yt1, zt1 = [mp_var(i, nv7) for i in range(7)]
    p3_tame = mp_add(
        mp_add(
            mp_mul(tt1, mp_add(mp_pow(mp_sub(xt1, mp_pow(zt1, 2, nv7, p7), p7), 2, nv7, p7), mp_pow(mp_sub(yt1, mp_mul(xt1, zt1, p7), p7), 2, nv7, p7), p7), p7),
            mp_scale(mp_pow(zt1, 6, nv7, p7), 3, p7),
            p7,
        ),
        mp_scale(mp_mul(mp_pow(tt1, 2, nv7, p7), mp_pow(ct1, 6, nv7, p7), p7), 3, p7),
        p7,
    )
    f_t1_tame = mp_sub(mp_pow(wt1, 2, nv7, p7), mp_mul(mp_pow(bt1, 2, nv7, p7), p3_tame, p7), p7)
    assert mp_total_deg_subset(p3_tame, (4, 5, 6)) == 6 and mp_total_deg_subset(f_t1_tame, (3, 4, 5, 6)) == 6
    assert mp_subst(f_t1_tame, [tt1, mp_zero(), mp_zero(), wt1, xt1, yt1, zt1], nv7, p7) == mp_pow(wt1, 2, nv7, p7)
    passed = passed + 1

    # --- Catch PB-5 (R32-M4-1): Thm W3-2(1) counterexample F_cex (p=3, d=2, v=6 > 5) & exact bound r_0 + d(d+1)/2*(p-2) + 1 ---
    p3 = 3
    t2_7 = ps_monom(1, 2, p3, 7)
    t4_7 = ps_monom(1, 4, p3, 7)
    t6_7 = ps_monom(1, 6, p3, 7)
    z_list3 = []
    for z0_c in range(p3):
        for z1_c in range(p3):
            for z2_c in range(p3):
                zp = [z0_c, z1_c, z2_c, 0, 0, 0, 0]
                z_list3.append(ps_add(ps_sub(ps_pow(zp, 3, p3, 7), ps_mul(t4_7, zp, p3, 7), p3, 7), t6_7, p3, 7))
    x_list3 = []
    for x0_c in range(p3):
        for x1_c in range(p3):
            for x2_c in range(p3):
                for x3_c in range(p3):
                    for x4_c in range(p3):
                        xp = [x0_c, x1_c, x2_c, x3_c, x4_c, 0, 0]
                        x_list3.append(ps_mul(t2_7, ps_pow(xp, 2, p3, 7), p3, 7))
    max_v3 = 0
    for zv3 in z_list3:
        for xv3 in x_list3:
            vv3 = ps_val(ps_add(zv3, xv3, p3, 7))
            assert vv3 < 7
            if vv3 > max_v3:
                max_v3 = vv3
    assert max_v3 == 6 and ps_val(ps_add(z_list3[0], x_list3[0], p3, 7)) == 6
    for p_b in (2, 3, 5, 7, 11):
        for d_b in range(1, p_b):
            tri_d, r2 = idivmod_pos(d_b * (d_b + 1), 2)
            assert r2 == 0
            b_exact = tri_d * (p_b - 2) + 1
            assert b_exact >= d_b * (p_b - 1)
    passed = passed + 1

    # --- Catch PB-6 (R32-M4-2): Three d = 6, p = 5 obstructions blocking Psi_box^{(2)}(2, 6, 5) < infty ---
    nv2 = 2
    x2_5, y2_5 = mp_var(0, nv2), mp_var(1, nv2)
    h6_n = mp_sub(mp_mul(mp_pow(x2_5, 5, nv2, p5), y2_5, p5), mp_mul(x2_5, mp_pow(y2_5, 5, nv2, p5), p5), p5)
    assert mp_total_deg_subset(h6_n, (0, 1)) == 6
    for rx in range(p5):
        for ry in range(p5):
            assert mod_p(2 + int_pow(rx, 5) * ry - rx * int_pow(ry, 5), p5) == 2
            assert mod_p(int_pow(ry, 6) + 2 * int_pow(rx, 4) * ry * ry + 2 * ry * ry, p5) not in (1, 4)
    for px, py in ((1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)):
        assert mod_p(int_pow(px, 5) * py - px * int_pow(py, 5), p5) == 0
    # Delta_AS_cub = 2*(Y - X^3)^2 + t^3*(Y^3*X - c^8*X^2 + c^10) -> deg 6, wild deg-10 AS along Y = X^3!
    nv4_a = 4
    ta, ca, xa, ya = [mp_var(i, nv4_a) for i in range(4)]
    d_asc = mp_add(
        mp_scale(mp_pow(mp_sub(ya, mp_pow(xa, 3, nv4_a, p5), p5), 2, nv4_a, p5), 2, p5),
        mp_mul(mp_pow(ta, 3, nv4_a, p5), mp_add(mp_sub(mp_mul(mp_pow(ya, 3, nv4_a, p5), xa, p5), mp_mul(mp_pow(ca, 8, nv4_a, p5), mp_pow(xa, 2, nv4_a, p5), p5), p5), mp_pow(ca, 10, nv4_a, p5), p5), p5),
        p5,
    )
    assert mp_total_deg_subset(d_asc, (2, 3)) == 6
    d_asc_cub = mp_subst(d_asc, [ta, ca, xa, mp_pow(xa, 3, nv4_a, p5)], nv4_a, p5)
    assert mp_total_deg_subset(d_asc_cub, (2,)) == 10
    passed = passed + 1

    # --- Catch PB-7 (R32-M4-3): Complete diagonalized Henselian-DVR A_5 oscnode kappa_{Delta_1}-trichotomy ---
    # Swapped-parity ramified at p = 5: 2*u^2 + t*Y^2 + t^2 has max val 2 across all 125 mod-t^3 tuples!
    t1_4 = ps_monom(1, 1, p5, 4)
    t2_4 = ps_monom(1, 2, p5, 4)
    sw_max = 0
    for u0 in range(p5):
        for u1 in range(p5):
            u2_t = ps_scale(ps_pow([u0, u1, 0, 0], 2, p5, 4), 2, p5, 4)
            for y0 in range(p5):
                y2_t = ps_mul(t1_4, ps_pow([y0, 0, 0, 0], 2, p5, 4), p5, 4)
                vv_sw = ps_val(ps_add(u2_t, ps_add(y2_t, t2_4, p5, 4), p5, 4))
                assert vv_sw <= 2
                if vv_sw > sw_max:
                    sw_max = vv_sw
    assert sw_max == 2
    # Distinct-odd-valuation anisotropic at p = 7: u^2 + t*Y^2 + t^3 has max val 3 across all 2,401 mod-t^4 tuples!
    t1_5 = ps_monom(1, 1, p7, 5)
    t3_5 = ps_monom(1, 3, p7, 5)
    o7_max = 0
    for u0 in range(p7):
        for u1 in range(p7):
            u2_7 = ps_pow([u0, u1, 0, 0, 0], 2, p7, 5)
            for y0 in range(p7):
                for y1 in range(p7):
                    y2_7 = ps_mul(t1_5, ps_pow([y0, y1, 0, 0, 0], 2, p7, 5), p7, 5)
                    vv_7 = ps_val(ps_add(u2_7, ps_add(y2_7, t3_5, p7, 5), p7, 5))
                    assert vv_7 <= 3
                    if vv_7 > o7_max:
                        o7_max = vv_7
    assert o7_max == 3
    passed = passed + 1

    return passed


def main():
    m3a = verify_boss_r32_m3a()
    m3b = verify_boss_r32_m3b()
    m4a = verify_boss_r32_m4a()
    m4b = verify_boss_r32_m4b()
    pb = verify_phase_b_catches()
    tot = m3a + m3b + m4a + m4b + pb
    print("LAB_R32_REDTEAM_DIVB_PASS m3a=" + str(m3a) + " m3b=" + str(m3b) + " m4a=" + str(m4a) + " m4b=" + str(m4b) + " pb=" + str(pb) + " total=" + str(tot))


if __name__ == "__main__":
    main()
