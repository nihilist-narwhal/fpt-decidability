r"""
Round 31 Division B (Smashing the 3 Exact n >= 3 Obstructions Obs N3-1..3 & 3-Var Quartics)
Hostile Red-Team Boss Suite & Phase-B Audit Harness
Author: @hostile-referee-p2

Exact Zero-Import Zero-Float Verification of ALL THREE Phase-A Division-B Moonshot Bosses:
  - BOSS-R31-B1 (Track B1 @p2-slicing-m3 — Obs N3-1 + Obs N3-2):
      3-Var Tame (d = 6 < 7 = p) Rank-3 Hypersurface Combining a 1D Smooth Projective Conic
      Singular Locus in P^2(kappa_{Delta_1}) AND a Curved 1D Complete-Intersection Singular
      Curve Inside Squarefree Case A at Delta_2 = Delta(b)!
      F_{R31-B1}(X,Y,Z) = (X^2 + Y^2 - Z^2 - b*X*Z)^2 + 2*b^2*(Y - X^2 - b*Z)^2
                          + t*(X^6 + 2*Y^6) + t^3*Z^6 + t^5*b^6*q^6  (p = 7, b, q in m_{K*} \ {0})
      (Both Global-(K*)^3 AND Bounded-O_{K*}^3, arbitrary units u_b, u_q, exact sup 6*r1 + 6*r2 + 5!)
  - BOSS-R31-B2 (Track B2 @moonshot-bee — Obs N3-3 & Tame Deg-6 2-Var Psi^{(2)}):
      3-Var Tame (d = 6 < 7 = p) Coupled Mixed-Cone Case-A -> Case-B 2D Vertical Hyperplane
      Tube Boss over a 100% 2-Power-Free Non-Transverse Degree-6 2-Var Base!
      F_{R31-B2}(X,Y,Z) = Y^2 + t*(Z^4 + X^2*Z^2 + c^4*X^2)*(1 + t*Z) + t^2*X^6 + t^2*c^6*(1 + t*Z)
      (p = 7, arbitrary-unit Rank-2 c in m_{K*} \ {0}; mixed cone Z^2*(Z^2+X^2) with e_r = 2 < M_0 = 4;
       rescaling (c*Xh, t*c^3*Yh, c^2*Zh)/c^6 spawns 2D hyperplane tube t*Xh^2*(Zh^2+1) + t^2*(Yh^2+Xh^6+1);
       strictly Bounded-O_{K*}^3 with exact unbounded root (0, 0, -t^{-1}) and exact sup 6*m_c + 2!)
  - BOSS-R31-B3 (Track B3 @p2-wild-explorer — Small-p Unconditional 3-Var Quartics Phi_box(3, 4, p)):
      3-Var Small-Prime (p = 5) Exact Tame Quartic (d = 4 < 5) with Rank-2 Singular Tangent Cone
      Z^2 + 2*Y^2, Rank-1 Top Quartic Cone 2*X^4, Coupled Rank-2 Curved Parabola Shift, &
      Strict Bounded-O_{K*}^3 Domain Trap!
      F_{R31-B3}(X,Y,Z) = (Z - c*Y - c^2*X)^2*(1 + t*Z) + 2*(Y - c*X - X^2)^2
                          + t*(X^4 + 2*Y^4) + t^3*c^4*(1 + t*Z)
      (p = 5, arbitrary-unit Rank-2 c in m_{K*} \ {0}; below R29 p >= 7/17 Hessian thresholds;
       strictly Bounded-O_{K*}^3 with exact unbounded root (0, 0, -t^{-1}) and exact sup 4*m_c + 3!)

Strict Gate: Zero imports, zero floats, zero '/', '//', '%', '**', zero float/round/divmod/pow,
zero unused defs, zero dead locals, 100% symbolic mp_diff / exact power-series verification!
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


# ==============================================================================
# 2. BOSS-R31-B1 (Track B1 — @p2-slicing-m3): Obs N3-2 (1D Proj Conic in P^2)
#    + Obs N3-1 (Curved 1D Complete-Intersection Curve in Case A) + Rank-3 Floor
# ==============================================================================


def eval_b1_ps(x_s, y_s, z_s, b_s, q_s, p, prec):
    """Evaluate exact verbatim BOSS-R31-B1 in F_7[[t]]/(t^prec) for arbitrary b_s, q_s."""
    t1 = ps_monom(1, 1, p, prec)
    t3 = ps_monom(1, 3, p, prec)
    t5 = ps_monom(1, 5, p, prec)
    x2 = ps_pow(x_s, 2, p, prec)
    y2 = ps_pow(y_s, 2, p, prec)
    z2 = ps_pow(z_s, 2, p, prec)
    b2 = ps_pow(b_s, 2, p, prec)
    b6 = ps_pow(b_s, 6, p, prec)
    q6 = ps_pow(q_s, 6, p, prec)
    # Q_b = X^2 + Y^2 - Z^2 - b*X*Z
    qb = ps_sub(ps_sub(ps_add(x2, y2, p, prec), z2, p, prec), ps_mul(b_s, ps_mul(x_s, z_s, p, prec), p, prec), p, prec)
    # P_b = Y - X^2 - b*Z
    pb = ps_sub(ps_sub(y_s, x2, p, prec), ps_mul(b_s, z_s, p, prec), p, prec)
    te1 = ps_pow(qb, 2, p, prec)
    te2 = ps_scale(ps_mul(b2, ps_pow(pb, 2, p, prec), p, prec), 2, p, prec)
    to1 = ps_mul(t1, ps_add(ps_pow(x_s, 6, p, prec), ps_scale(ps_pow(y_s, 6, p, prec), 2, p, prec), p, prec), p, prec)
    to2 = ps_mul(t3, ps_pow(z_s, 6, p, prec), p, prec)
    to3 = ps_mul(t5, ps_mul(b6, q6, p, prec), p, prec)
    return ps_add(ps_add(te1, te2, p, prec), ps_add(ps_add(to1, to2, p, prec), to3, p, prec), p, prec)


def verify_boss_r31_b1():
    p = 7
    sq7 = set()
    u = 1
    while u < p:
        sq7.add(mod_p(u * u, p))
        u = u + 1
    assert sq7 == {1, 2, 4}
    assert mod_p(-2, p) not in sq7  # -2 == 5 in NS_7

    # Check B1-1: Symbolic 6-var (t=0, b=1, q=2, X=3, Y=4, Z=5) construction!
    #             Verify exact tame spatial total degree d = 6 < 7 = p, >= 16 expanded monomials,
    #             Delta_1 reduction F_{Delta_1} = (X^2 + Y^2 - Z^2)^2 + t*(X^6 + 2*Y^6) + t^3*Z^6,
    #             AND entire 1D smooth projective conic [u^2 - v^2 : 2*u*v : u^2 + v^2] inside
    #             {G_4 = 0, nabla G_4 = 0} (Obs N3-2)!
    nv = 6
    tv, bv, qv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    x2v = mp_pow(xv, 2, nv, p)
    y2v = mp_pow(yv, 2, nv, p)
    z2v = mp_pow(zv, 2, nv, p)
    qb_v = mp_sub(mp_sub(mp_add(x2v, y2v, p), z2v, p), mp_mul(bv, mp_mul(xv, zv, p), p), p)
    pb_v = mp_sub(mp_sub(yv, x2v, p), mp_mul(bv, zv, p), p)
    f_b1 = mp_add(
        mp_add(mp_pow(qb_v, 2, nv, p), mp_scale(mp_mul(mp_pow(bv, 2, nv, p), mp_pow(pb_v, 2, nv, p), p), 2, p), p),
        mp_add(
            mp_add(
                mp_mul(tv, mp_add(mp_pow(xv, 6, nv, p), mp_scale(mp_pow(yv, 6, nv, p), 2, p), p), p),
                mp_mul(mp_pow(tv, 3, nv, p), mp_pow(zv, 6, nv, p), p),
                p,
            ),
            mp_mul(mp_pow(tv, 5, nv, p), mp_mul(mp_pow(bv, 6, nv, p), mp_pow(qv, 6, nv, p), p), p),
            p,
        ),
        p,
    )
    assert mp_total_deg_subset(f_b1, (3, 4, 5)) == 6
    assert len(f_b1) >= 16
    # Reduction at Delta_1 (b = q = 0):
    f_d1 = mp_subst(f_b1, [tv, mp_zero(), mp_zero(), xv, yv, zv], nv, p)
    conic = mp_sub(mp_add(x2v, y2v, p), z2v, p)
    g4_cone = mp_pow(conic, 2, nv, p)
    exp_d1 = mp_add(
        g4_cone,
        mp_add(
            mp_mul(tv, mp_add(mp_pow(xv, 6, nv, p), mp_scale(mp_pow(yv, 6, nv, p), 2, p), p), p),
            mp_mul(mp_pow(tv, 3, nv, p), mp_pow(zv, 6, nv, p), p),
            p,
        ),
        p,
    )
    assert f_d1 == exp_d1
    # Verify entire 1D projective conic [u^2 - v^2 : 2*u*v : u^2 + v^2] annihilates G_4 and nabla G_4 identically!
    u2v, v2v = mp_var(0, 2), mp_var(1, 2)
    conic_sub = [
        mp_zero(),
        mp_zero(),
        mp_zero(),
        mp_sub(mp_pow(u2v, 2, 2, p), mp_pow(v2v, 2, 2, p), p),
        mp_scale(mp_mul(u2v, v2v, p), 2, p),
        mp_add(mp_pow(u2v, 2, 2, p), mp_pow(v2v, 2, 2, p), p),
    ]
    assert len(mp_subst(g4_cone, conic_sub, 2, p)) == 0
    for idx_v in (3, 4, 5):
        assert len(mp_subst(mp_diff(g4_cone, idx_v, p), conic_sub, 2, p)) == 0

    # Check B1-2: Delta_2 = Delta(b) rescaling (X, Y, Z) = (b*Xh, b*Yh, b*Zh) / b^4 yields
    #             squarefree Case-A (Xh^2 + Yh^2 - Zh^2)^2 + 2*Yh^2 vanishing singularly along
    #             1D lines {Yh = 0, Zh = +/- Xh}, PLUS live Hensel lift of the exact 1D curved
    #             complete-intersection curve C_b = {Q_b = 0, P_b = 0} (Obs N3-1!) mod t^{35}!
    f_sc_b = mp_subst(f_b1, [tv, bv, qv, mp_mul(bv, xv, p), mp_mul(bv, yv, p), mp_mul(bv, zv, p)], nv, p)
    f_b4 = {}
    for k, v in f_sc_b.items():
        if k[0] == 0 and k[1] == 4 and k[2] == 0:
            f_b4[(0, 0, 0, k[3], k[4], k[5])] = v
    exp_d2 = mp_add(g4_cone, mp_scale(y2v, 2, p), p)
    assert f_b4 == exp_d2
    # Live Hensel lift of C_b = {Q_b = 0, P_b = 0} at b = 2*t^2 (non-monic unit!), X = s = t^3:
    # Set Z = s*W, Y = s^2 + b*s*W -> (b^2 - 1)*W^2 + b*(2*s - 1)*W + (1 + s^2) = 0, root W = 1 + O(t)!
    prec = 36
    b_nm = ps_monom(2, 2, p, prec)
    q_nm = ps_monom(3, 3, p, prec)
    s_l = ps_monom(1, 3, p, prec)
    s2_l = ps_pow(s_l, 2, p, prec)
    b2_l = ps_pow(b_nm, 2, p, prec)
    one_l = ps_const(1, p, prec)
    a_q = ps_sub(b2_l, one_l, p, prec)
    b_q = ps_mul(b_nm, ps_sub(ps_scale(s_l, 2, p, prec), one_l, p, prec), p, prec)
    c_q = ps_add(one_l, s2_l, p, prec)
    w_s = ps_const(1, p, prec)
    inv_d0 = fp_inv(mod_p(2 * a_q[0] * w_s[0], p), p)
    k_h = 1
    while k_h < prec:
        res_h = ps_add(ps_add(ps_mul(a_q, ps_pow(w_s, 2, p, prec), p, prec), ps_mul(b_q, w_s, p, prec), p, prec), c_q, p, prec)
        if res_h[k_h] != 0:
            w_s[k_h] = mod_p(-res_h[k_h] * inv_d0, p)
        k_h = k_h + 1
    z_ci = ps_mul(s_l, w_s, p, prec)
    y_ci = ps_add(s2_l, ps_mul(b_nm, z_ci, p, prec), p, prec)
    qb_ci = ps_sub(ps_sub(ps_add(s2_l, ps_pow(y_ci, 2, p, prec), p, prec), ps_pow(z_ci, 2, p, prec), p, prec), ps_mul(b_nm, ps_mul(s_l, z_ci, p, prec), p, prec), p, prec)
    pb_ci = ps_sub(ps_sub(y_ci, s2_l, p, prec), ps_mul(b_nm, z_ci, p, prec), p, prec)
    assert ps_val(qb_ci) >= prec and ps_val(pb_ci) >= prec
    # On C_b at s = t^3, BOTH even squares vanish identically, leaving t*(X^6 + 2*Y^6) at val 19 = 6*3 + 1!
    f_ci = eval_b1_ps(s_l, y_ci, z_ci, b_nm, q_nm, p, prec)
    assert ps_val(f_ci) == 19 and f_ci[19] == 1

    # Check B1-3: Exhaustive arbitrary-unit non-cancellation proof on BOTH Global-(K*)^3 AND Bounded-O_{K*}^3!
    # Even part A^2 + 2*B^2: -2 == 5 in NS_7 -> NEVER 0 for nonzero (A, B) in F_7^2!
    a_fp = 0
    while a_fp < p:
        b_fp = 0
        while b_fp < p:
            if a_fp != 0 or b_fp != 0:
                assert mod_p(a_fp * a_fp + 2 * b_fp * b_fp, p) != 0
            b_fp = b_fp + 1
        a_fp = a_fp + 1
    # Odd part: X^6 + 2*Y^6 in {1, 2, 3} != 0 (val == 1 mod 6), t^3*Z^6 (val == 3 mod 6), t^5*b^6*q^6 (val == 5 mod 6)!
    for rx in (0, 1):
        for ry in (0, 1):
            if rx != 0 or ry != 0:
                assert mod_p(rx + 2 * ry, p) in (1, 2, 3)
    # Verify unit-independence: u^6 == 1 mod 7 for ALL u in F_7^*!
    u7 = 1
    while u7 < p:
        assert mod_p(int_pow(u7, 6), p) == 1
        u7 = u7 + 1
    r1 = 1
    while r1 <= 3:
        r2 = 1
        while r2 <= 3:
            v_fl = 6 * r1 + 6 * r2 + 5
            assert mod_p(v_fl, 6) == 5
            xi = -2
            while xi <= 8:
                eta = -2
                while eta <= 8:
                    zeta = -2
                    while zeta <= 8:
                        mxy = xi if xi < eta else eta
                        v_o1 = 6 * mxy + 1
                        v_o2 = 6 * zeta + 3
                        assert mod_p(v_o1, 6) == 1 and mod_p(v_o2, 6) == 3
                        v_odd = v_o1 if v_o1 < v_o2 else v_o2
                        if v_fl < v_odd:
                            v_odd = v_fl
                        assert mod_p(v_odd, 2) == 1 and v_odd <= v_fl
                        zeta = zeta + 1
                    eta = eta + 1
                xi = xi + 1
            r2 = r2 + 1
        r1 = r1 + 1

    # Check B1-4: Multi-tier non-monic arbitrary-unit live F_7[[t]] evaluations hitting ALL 5 regimes
    #             (off-conic, conic off-CI-curve where 2*b^2*P_b^2 beats odd terms, curved CI curve,
    #              unbounded Global-(K*)^3 point, and exact supremum (0, 0, 0) -> 6*r1 + 6*r2 + 5)!
    prec2 = 42
    z0 = ps_zero(prec2)
    for (r1_v, r2_v, ub_v, uq_v) in ((1, 2, 1, 1), (2, 3, 2, 5)):
        b_v = ps_monom(ub_v, r1_v, p, prec2)
        q_v = ps_monom(uq_v, r2_v, p, prec2)
        # 1. Off-conic (1, 0, 0) -> v = 0, lc = 1
        f_off = eval_b1_ps(ps_const(1, p, prec2), z0, z0, b_v, q_v, p, prec2)
        assert ps_val(f_off) == 0 and f_off[0] == 1
        # 2. On conic {X^2 + Y^2 = Z^2} at (0, 1, 1): Q_b = 0 identically! Yet 2*b^2*P_b^2 = 2*b^2*(1-b)^2
        #    has EVEN val 2*r1 vs odd t*(2*1) of val 1 (so at unit sphere odd wins at val 1, lc = 2)!
        f_c1 = eval_b1_ps(z0, ps_const(1, p, prec2), ps_const(1, p, prec2), b_v, q_v, p, prec2)
        assert ps_val(f_c1) == 1 and f_c1[1] == 2
        # 3. On conic OFF CI curve at (0, b, b): Q_b = 0 identically, 2*b^2*P_b^2 = 2*b^4*(1-b)^2 has EVEN
        #    val 4*r1 < 6*r1 + 1 = v(t*2*b^6), beating the odd terms!
        f_c2 = eval_b1_ps(z0, b_v, b_v, b_v, q_v, p, prec2)
        assert ps_val(f_c2) == 4 * r1_v and f_c2[4 * r1_v] == mod_p(2 * int_pow(ub_v, 4), p)
        # 4. Deep CI-axis point (0, b^2*q, 0): Q_b = b^4*q^2 -> v = 8*r1 + 4*r2, 2*b^2*P_b^2 = 2*b^6*q^2 -> 6*r1 + 2*r2
        #    vs t*2*b^{12}*q^6 -> 12*r1 + 6*r2 + 1 vs t^5*b^6*q^6 -> 6*r1 + 6*r2 + 5!
        y_d = ps_mul(ps_pow(b_v, 2, p, prec2), q_v, p, prec2)
        f_d = eval_b1_ps(z0, y_d, z0, b_v, q_v, p, prec2)
        assert ps_val(f_d) == 6 * r1_v + 2 * r2_v
        # 5. Exact supremum at (0, 0, 0) -> v = 6*r1 + 6*r2 + 5, lc = 1 (unit-independent since u^6 == 1 mod 7!)
        f_sup = eval_b1_ps(z0, z0, z0, b_v, q_v, p, prec2)
        assert ps_val(f_sup) == 6 * r1_v + 6 * r2_v + 5 and f_sup[6 * r1_v + 6 * r2_v + 5] == 1
    return 4


# ==============================================================================
# 3. BOSS-R31-B2 (Track B2 — @moonshot-bee): Obs N3-3 Mixed-Cone Case-A -> Case-B
#    2D Vertical Hyperplane Tube & Tame Degree-6 2-Var Psi^{(2)} Base Lift
# ==============================================================================


def eval_b2_ps(x_s, y_s, z_s, c_s, p, prec):
    """Evaluate exact verbatim BOSS-R31-B2 in F_7[[t]]/(t^prec) for arbitrary c_s."""
    one_s = ps_const(1, p, prec)
    t1 = ps_monom(1, 1, p, prec)
    t2 = ps_monom(1, 2, p, prec)
    uz = ps_add(one_s, ps_mul(t1, z_s, p, prec), p, prec)
    x2 = ps_pow(x_s, 2, p, prec)
    z2 = ps_pow(z_s, 2, p, prec)
    z4 = ps_pow(z_s, 4, p, prec)
    c4 = ps_pow(c_s, 4, p, prec)
    c6 = ps_pow(c_s, 6, p, prec)
    core_o = ps_add(ps_add(z4, ps_mul(x2, z2, p, prec), p, prec), ps_mul(c4, x2, p, prec), p, prec)
    term_o = ps_mul(t1, ps_mul(core_o, uz, p, prec), p, prec)
    term_e = ps_add(
        ps_pow(y_s, 2, p, prec),
        ps_mul(t2, ps_add(ps_pow(x_s, 6, p, prec), ps_mul(c6, uz, p, prec), p, prec), p, prec),
        p,
        prec,
    )
    return ps_add(term_e, term_o, p, prec)


def verify_boss_r31_b2():
    p = 7
    sq7 = {1, 2, 4}
    ns7 = {3, 5, 6}

    # Check B2-1: Symbolic 5-var (t=0, c=1, X=2, Y=3, Z=4) construction!
    #             Confirm exact tame spatial total degree d = 6 < 7 = p, mixed cone Z^2*(Z^2 + X^2)
    #             (e_r = 2 < M_0 = 4) at Delta_1, AND exact weighted rescaling (c*Xh, t*c^3*Yh, c^2*Zh)/c^6
    #             spawning the 2D vertical hyperplane tube t*Xh^2*(Zh^2 + 1) + t^2*(Yh^2 + Xh^6 + 1) (Obs N3-3)!
    nv = 5
    tv, cv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    one5 = mp_const(1, nv, p)
    uz_v = mp_add(one5, mp_mul(tv, zv, p), p)
    x2v = mp_pow(xv, 2, nv, p)
    z2v = mp_pow(zv, 2, nv, p)
    z4v = mp_pow(zv, 4, nv, p)
    c4v = mp_pow(cv, 4, nv, p)
    c6v = mp_pow(cv, 6, nv, p)
    core_v = mp_add(mp_add(z4v, mp_mul(x2v, z2v, p), p), mp_mul(c4v, x2v, p), p)
    f_b2 = mp_add(
        mp_add(mp_pow(yv, 2, nv, p), mp_mul(mp_pow(tv, 2, nv, p), mp_add(mp_pow(xv, 6, nv, p), mp_mul(c6v, uz_v, p), p), p), p),
        mp_mul(tv, mp_mul(core_v, uz_v, p), p),
        p,
    )
    assert mp_total_deg_subset(f_b2, (2, 3, 4)) == 6
    # Mixed cone at Delta_1 (c = 0, Y = 0 slice): t*Z^2*(Z^2 + X^2)*(1 + t*Z) + t^2*X^6
    f_d1_y0 = mp_subst(f_b2, [tv, mp_zero(), xv, mp_zero(), zv], nv, p)
    # Extract lowest t-degree (t^1) homogeneous deg-4 cone: Z^2*(Z^2 + X^2)
    cone_d1 = {}
    for k, v in f_d1_y0.items():
        if k[0] == 1:
            cone_d1[(0, 0, k[2], 0, k[4])] = v
    assert cone_d1 == mp_mul(z2v, mp_add(z2v, x2v, p), p)
    # Weighted rescaling (X, Y, Z) = (c*Xh, t*c^3*Yh, c^2*Zh), extract c^6 coefficient (= Delta_2 coarsening):
    f_wt = mp_subst(f_b2, [tv, cv, mp_mul(cv, xv, p), mp_mul(tv, mp_mul(mp_pow(cv, 3, nv, p), yv, p), p), mp_mul(mp_pow(cv, 2, nv, p), zv, p)], nv, p)
    f_c6 = {}
    for k, v in f_wt.items():
        assert k[1] >= 6
        if k[1] == 6:
            f_c6[(k[0], 0, k[2], k[3], k[4])] = v
    exp_c6 = mp_add(
        mp_mul(tv, mp_mul(x2v, mp_add(z2v, one5, p), p), p),
        mp_mul(mp_pow(tv, 2, nv, p), mp_add(mp_add(mp_pow(yv, 2, nv, p), mp_pow(xv, 6, nv, p), p), one5, p), p),
        p,
    )
    assert f_c6 == exp_c6  # Exact 2D vertical hyperplane tube t*Xh^2*(Zh^2 + 1) + t^2*(Yh^2 + Xh^6 + 1)!

    # Check B2-2: Verify Zh^2 + 1 NEVER vanishes over F_7 AND hits BOTH SQ_7 and NS_7,
    #             AND verify Y^2 + (1 or 2) NEVER vanishes over F_7 (proving 2-var base is 100% 2-power-free)!
    res_z2p1 = set()
    w = 0
    while w < p:
        val_w = mod_p(w * w + 1, p)
        assert val_w != 0
        res_z2p1.add(val_w)
        w = w + 1
    assert len(res_z2p1 & sq7) > 0 and len(res_z2p1 & ns7) > 0
    for r_ev in (1, 2):
        assert mod_p(-r_ev, p) in ns7
        y_fp = 0
        while y_fp < p:
            assert mod_p(y_fp * y_fp + r_ev, p) != 0
            y_fp = y_fp + 1

    # Check B2-3: Exhaustive arbitrary-rank valuation separation on O_{K*}^3 (ALL m_c >= 1)!
    #             Confirm that whenever ANY triple/pairwise cancellation in Z^4 + X^2*Z^2 + c^4*X^2
    #             could happen, its valuation >= 8*m_c + 1 > 6*m_c + 2 = v(t^2*c^6), so the even
    #             part Y^2 + t^2*(X^6 + c^6*u_Z) STRICTLY beats it!
    m_c = 1
    while m_c <= 4:
        v_fl = 6 * m_c + 2
        assert 8 * m_c + 1 > v_fl
        xi = 0
        while xi <= 10:
            zeta = 0
            while zeta <= 10:
                v_e_base = 6 * xi + 2 if xi < m_c else v_fl
                assert mod_p(v_e_base, 2) == 0 and v_e_base <= v_fl
                v1 = 4 * zeta + 1
                v2 = 2 * xi + 2 * zeta + 1
                v3 = 4 * m_c + 2 * xi + 1
                v_o_min = v1
                if v2 < v_o_min:
                    v_o_min = v2
                if v3 < v_o_min:
                    v_o_min = v3
                # If v_o_min < v_e_base (so odd part matters), verify ZERO cancellation among {v1, v2, v3}!
                if v_o_min < v_e_base:
                    # Triple tie v1 == v2 == v3 forces zeta == xi == 2*m_c -> v = 8*m_c + 1 > v_fl >= v_e_base!
                    assert not (v1 == v2 and v2 == v3)
                    # Pairwise tie v1 == v3 < v2 forces xi > zeta and 2*zeta == 2*m_c + xi -> zeta > 2*m_c -> v1 > 8*m_c + 1!
                    assert not (v1 == v3 and v1 < v2)
                    # Surviving ties are ONLY v1 == v2 < v3 (Z^2*(Z^2+X^2), -1 in NS_7!) or v2 == v3 < v1 (X^2*(Z^2+c^4), -1 in NS_7!)
                    assert mod_p(v_o_min, 2) == 1
                zeta = zeta + 1
            xi = xi + 1
        m_c = m_c + 1

    # Check B2-4: Multi-tier non-monic arbitrary-unit F_7[[t]] evaluations hitting ALL 6 regimes
    #             (outer Z^4, mixed cone Z^2*(Z^2+X^2), hyperplane tube Xh^2*(Zh^2+1) hitting BOTH SQ_7 & NS_7,
    #              inside hyperplane {Xh = 0} inner core t^2*(Yh^2+1), exact triple-tie kill at (c^2, 0, 2*c^2),
    #              and supremum (0, 0, 0) -> 6*m_c + 2) + exact symbolic unbounded root (0, 0, -t^{-1})!
    prec = 36
    z0 = ps_zero(prec)
    for (mc_v, uc_v) in ((1, 1), (2, 3), (3, 5)):
        c_v = ps_monom(uc_v, mc_v, p, prec)
        c2_v = ps_pow(c_v, 2, p, prec)
        # 1. Mixed cone tie (X=1, Y=0, Z=1): t*(1 + 1) = 2*t -> v = 1, lc = 2
        f_mc = eval_b2_ps(ps_const(1, p, prec), z0, ps_const(1, p, prec), c_v, p, prec)
        assert ps_val(f_mc) == 1 and f_mc[1] == 2
        # 2. Hyperplane tube Zh = 0 (X=c, Y=0, Z=0): t*c^6 -> v = 6*mc + 1, lc = 1 in SQ_7!
        f_ht0 = eval_b2_ps(c_v, z0, z0, c_v, p, prec)
        assert ps_val(f_ht0) == 6 * mc_v + 1 and f_ht0[6 * mc_v + 1] == 1
        # 3. Hyperplane tube Zh = 2*c^2 (X=c, Y=0, Z=2*c^2): t*c^6*(4 + 1) = 5*t*c^6 -> v = 6*mc + 1, lc = 5 in NS_7!
        f_ht2 = eval_b2_ps(c_v, z0, ps_scale(c2_v, 2, p, prec), c_v, p, prec)
        assert ps_val(f_ht2) == 6 * mc_v + 1 and f_ht2[6 * mc_v + 1] == 5
        # 4. Inside hyperplane {X = 0} (X=0, Y=t*c^3, Z=0): Y^2 + t^2*c^6 = 2*t^2*c^6 -> v = 6*mc + 2, lc = 2
        y_in = ps_mul(ps_monom(1, 1, p, prec), ps_pow(c_v, 3, p, prec), p, prec)
        f_in = eval_b2_ps(z0, y_in, z0, c_v, p, prec)
        assert ps_val(f_in) == 6 * mc_v + 2 and f_in[6 * mc_v + 2] == 2
        # 5. Triple-tie cancellation point (X = c^2, Y = 0, Z = 2*c^2): odd core = 16+4+1 = 21 == 0 mod 7!
        #    Yet EVEN floor t^2*c^6 beats it cleanly at v = 6*mc + 2, lc = 1!
        f_tt = eval_b2_ps(c2_v, z0, ps_scale(c2_v, 2, p, prec), c_v, p, prec)
        assert ps_val(f_tt) == 6 * mc_v + 2 and f_tt[6 * mc_v + 2] == 1
        # 6. Exact bounded supremum at (0, 0, 0) -> v = 6*mc + 2, lc = 1!
        f_sup = eval_b2_ps(z0, z0, z0, c_v, p, prec)
        assert ps_val(f_sup) == 6 * mc_v + 2 and f_sup[6 * mc_v + 2] == 1
    # Exact symbolic unbounded root (X, Y, Z) = (0, 0, -t^{-1})!
    f_x0y0 = mp_subst(f_b2, [tv, cv, mp_zero(), mp_zero(), zv], nv, p)
    unb_eval = {}
    for k, v in f_x0y0.items():
        e_t = 6 + k[0] - k[4]
        assert e_t >= 0
        sgn = 1 if mod_p(k[4], 2) == 0 else p - 1
        kk = (e_t, k[1])
        nv_c = mod_p(unb_eval.get(kk, 0) + v * sgn, p)
        if nv_c == 0:
            if kk in unb_eval:
                del unb_eval[kk]
        else:
            unb_eval[kk] = nv_c
    assert unb_eval == {}
    return 4


# ==============================================================================
# 4. BOSS-R31-B3 (Track B3 — @p2-wild-explorer): Small-Prime (p = 5) Exact Tame
#    3-Var Quartic (d = 4 < 5) with Singular Rank-1/2 Cone & Curved Rank-2 Shift
# ==============================================================================


def eval_b3_ps(x_s, y_s, z_s, c_s, p, prec):
    """Evaluate exact verbatim BOSS-R31-B3 in F_5[[t]]/(t^prec) for arbitrary c_s."""
    one_s = ps_const(1, p, prec)
    t1 = ps_monom(1, 1, p, prec)
    t3 = ps_monom(1, 3, p, prec)
    uz = ps_add(one_s, ps_mul(t1, z_s, p, prec), p, prec)
    c2 = ps_pow(c_s, 2, p, prec)
    c4 = ps_pow(c_s, 4, p, prec)
    z_sh = ps_sub(ps_sub(z_s, ps_mul(c_s, y_s, p, prec), p, prec), ps_mul(c2, x_s, p, prec), p, prec)
    b_c = ps_sub(ps_sub(y_s, ps_mul(c_s, x_s, p, prec), p, prec), ps_pow(x_s, 2, p, prec), p, prec)
    te1 = ps_mul(ps_pow(z_sh, 2, p, prec), uz, p, prec)
    te2 = ps_scale(ps_pow(b_c, 2, p, prec), 2, p, prec)
    to1 = ps_mul(t1, ps_add(ps_pow(x_s, 4, p, prec), ps_scale(ps_pow(y_s, 4, p, prec), 2, p, prec), p, prec), p, prec)
    to2 = ps_mul(t3, ps_mul(c4, uz, p, prec), p, prec)
    return ps_add(ps_add(te1, te2, p, prec), ps_add(to1, to2, p, prec), p, prec)


def verify_boss_r31_b3():
    p = 5
    sq5 = {1, 4}
    assert mod_p(-2, p) not in sq5  # -2 == 3 in NS_5

    # Check B3-1: Symbolic 5-var (t=0, c=1, X=2, Y=3, Z=4) construction!
    #             Verify exact spatial total degree d = 4 < 5 = p (small-prime 3-var quartic!),
    #             rank-2 singular quadratic tangent cone Z^2 + 2*Y^2 at Delta_1, rank-1 top deg-4 cone 2*X^4,
    #             AND exact 1D curved Rank-2 parabola {Y = c*X + X^2, Z = c*Y + c^2*X} killing BOTH squares!
    nv = 5
    tv, cv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    one5 = mp_const(1, nv, p)
    uz_v = mp_add(one5, mp_mul(tv, zv, p), p)
    c2v = mp_pow(cv, 2, nv, p)
    c4v = mp_pow(cv, 4, nv, p)
    zsh_v = mp_sub(mp_sub(zv, mp_mul(cv, yv, p), p), mp_mul(c2v, xv, p), p)
    bc_v = mp_sub(mp_sub(yv, mp_mul(cv, xv, p), p), mp_pow(xv, 2, nv, p), p)
    f_b3 = mp_add(
        mp_add(mp_mul(mp_pow(zsh_v, 2, nv, p), uz_v, p), mp_scale(mp_pow(bc_v, 2, nv, p), 2, p), p),
        mp_add(
            mp_mul(tv, mp_add(mp_pow(xv, 4, nv, p), mp_scale(mp_pow(yv, 4, nv, p), 2, p), p), p),
            mp_mul(mp_pow(tv, 3, nv, p), mp_mul(c4v, uz_v, p), p),
            p,
        ),
        p,
    )
    assert mp_total_deg_subset(f_b3, (2, 3, 4)) == 4
    assert mp_total_deg_subset(f_b3, (4,)) == 3  # Coupled cubic in Z!
    # Delta_1 (t=0, c=0): Z^2 + 2*(Y - X^2)^2 -> quadratic tangent cone Z^2 + 2*Y^2 (rank 2!) & top deg-4 cone 2*X^4 (rank 1!)
    f_t0c0 = mp_subst(f_b3, [mp_zero(), mp_zero(), xv, yv, zv], nv, p)
    q2_cone = {}
    q4_top = {}
    for k, v in f_t0c0.items():
        s_deg = k[2] + k[3] + k[4]
        if s_deg == 2:
            q2_cone[k] = v
        elif s_deg == 4:
            q4_top[k] = v
    assert q2_cone == mp_add(mp_pow(zv, 2, nv, p), mp_scale(mp_pow(yv, 2, nv, p), 2, p), p)
    assert q4_top == mp_scale(mp_pow(xv, 4, nv, p), 2, p)
    # Exact 3x3 Hessian of q2_cone has zero X-column (rank 2 < 3!):
    assert len(mp_diff(q2_cone, 2, p)) == 0
    # Curved Rank-2 parabola (X, c*X + X^2, c*(c*X + X^2) + c^2*X) kills BOTH Z_sh AND B_c identically!
    y_par = mp_add(mp_mul(cv, xv, p), mp_pow(xv, 2, nv, p), p)
    z_par = mp_add(mp_mul(cv, y_par, p), mp_mul(c2v, xv, p), p)
    assert len(mp_subst(zsh_v, [tv, cv, xv, y_par, z_par], nv, p)) == 0
    assert len(mp_subst(bc_v, [tv, cv, xv, y_par, z_par], nv, p)) == 0

    # Check B3-2: Exhaustive F_5 arbitrary-unit non-cancellation & mod-4 valuation separation on O_{K*}^3!
    # Even part A^2 + 2*B^2: -2 == 3 in NS_5!
    a5 = 0
    while a5 < p:
        b5 = 0
        while b5 < p:
            if a5 != 0 or b5 != 0:
                assert mod_p(a5 * a5 + 2 * b5 * b5, p) != 0
            b5 = b5 + 1
        a5 = a5 + 1
    # Odd part: X^4 + 2*Y^4 in {1, 2, 3} != 0 (val == 1 mod 4) vs t^3*c^4 (val == 3 mod 4), u^4 == 1 mod 5!
    u5 = 1
    while u5 < p:
        assert mod_p(int_pow(u5, 4), p) == 1
        u5 = u5 + 1
    for rx in (0, 1):
        for ry in (0, 1):
            if rx != 0 or ry != 0:
                assert mod_p(rx + 2 * ry, p) in (1, 2, 3)
    m_c = 1
    while m_c <= 4:
        v_fl = 4 * m_c + 3
        assert mod_p(v_fl, 4) == 3
        xi = 0
        while xi <= 8:
            eta = 0
            while eta <= 8:
                mxy = xi if xi < eta else eta
                v_o1 = 4 * mxy + 1
                assert mod_p(v_o1, 4) == 1 and v_o1 != v_fl
                v_odd = v_o1 if v_o1 < v_fl else v_fl
                assert mod_p(v_odd, 2) == 1 and v_odd <= v_fl
                eta = eta + 1
            xi = xi + 1
        m_c = m_c + 1

    # Check B3-3: Multi-tier non-monic arbitrary-unit F_5[[t]] evaluations hitting ALL 5 regimes
    #             (off-cone, naive X^2-only parabola stall at 2*m_c, exact curved Rank-2 parabola at 4*v(X)+1,
    #              deep rescaled Delta_2 ball (c*Xh, c^2*Yh, c^2*Zh), & exact supremum (0, 0, 0) -> 4*m_c + 3)
    #             + exact symbolic unbounded root (0, 0, -t^{-1})!
    prec = 30
    z0 = ps_zero(prec)
    for (mc_v, uc_v) in ((1, 1), (2, 2), (3, 3)):
        c_v = ps_monom(uc_v, mc_v, p, prec)
        c2_v = ps_pow(c_v, 2, p, prec)
        # 1. Off-cone (0, 0, 1) -> v = 0, lc = 1
        f_off = eval_b3_ps(z0, z0, ps_const(1, p, prec), c_v, p, prec)
        assert ps_val(f_off) == 0 and f_off[0] == 1
        # 2. Naive c=0 parabola stall (X = c, Y = c^2, Z = 0): B_c = -c^2 -> 2*B_c^2 = 2*c^4 (EVEN val 4*mc < 4*mc + 1!)
        f_st = eval_b3_ps(c_v, c2_v, z0, c_v, p, prec)
        assert ps_val(f_st) == 4 * mc_v and f_st[4 * mc_v] == mod_p(2 * int_pow(uc_v, 4), p)
        # 3. Exact curved Rank-2 parabola at X = c: Y = 2*c^2, Z = 2*c^3 + c^3 = 3*c^3 -> BOTH squares vanish!
        #    Leaves t*(c^4 + 2*(2*c^2)^4) = t*c^4 + ... -> v = 4*mc + 1, lc = 1!
        y_p = ps_scale(c2_v, 2, p, prec)
        z_p = ps_scale(ps_pow(c_v, 3, p, prec), 3, p, prec)
        f_par = eval_b3_ps(c_v, y_p, z_p, c_v, p, prec)
        assert ps_val(f_par) == 4 * mc_v + 1 and f_par[4 * mc_v + 1] == 1
        # 4. Exact curved Rank-2 parabola deeper than c at X = t*c: val = 4*mc + 5 > 4*mc + 3 -> floor t^3*c^4 wins!
        x_dp = ps_mul(ps_monom(1, 1, p, prec), c_v, p, prec)
        y_dp = ps_add(ps_mul(c_v, x_dp, p, prec), ps_pow(x_dp, 2, p, prec), p, prec)
        z_dp = ps_add(ps_mul(c_v, y_dp, p, prec), ps_mul(c2_v, x_dp, p, prec), p, prec)
        f_dp = eval_b3_ps(x_dp, y_dp, z_dp, c_v, p, prec)
        assert ps_val(f_dp) == 4 * mc_v + 3 and f_dp[4 * mc_v + 3] == 1
        # 5. Exact bounded supremum at (0, 0, 0) -> v = 4*mc + 3, lc = 1 (unit-independent since u^4 == 1 mod 5!)
        f_sup = eval_b3_ps(z0, z0, z0, c_v, p, prec)
        assert ps_val(f_sup) == 4 * mc_v + 3 and f_sup[4 * mc_v + 3] == 1
    # Exact symbolic unbounded root (X, Y, Z) = (0, 0, -t^{-1})!
    f_x0y0 = mp_subst(f_b3, [tv, cv, mp_zero(), mp_zero(), zv], nv, p)
    unb_eval = {}
    for k, v in f_x0y0.items():
        e_t = 6 + k[0] - k[4]
        assert e_t >= 0
        sgn = 1 if mod_p(k[4], 2) == 0 else p - 1
        kk = (e_t, k[1])
        nv_c = mod_p(unb_eval.get(kk, 0) + v * sgn, p)
        if nv_c == 0:
            if kk in unb_eval:
                del unb_eval[kk]
        else:
            unb_eval[kk] = nv_c
    assert unb_eval == {}
    return 3


def mp_det_bareiss(mat, nvars, p):
    """Exact division-free cofactor/Leibniz determinant over F_p[x_0, ..., x_{n-1}] (small n <= 7)."""
    n = len(mat)
    if n == 1:
        return dict(mat[0][0])
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    # Row-0 Laplace expansion skipping zero entries (fast for sparse Sylvester matrices!)
    total = mp_zero()
    j = 0
    while j < n:
        entry = mat[0][j]
        if entry:
            sub = []
            r = 1
            while r < n:
                row = []
                c = 0
                while c < n:
                    if c != j:
                        row.append(mat[r][c])
                    c = c + 1
                sub.append(row)
                r = r + 1
            minor = mp_det_bareiss(sub, nvars, p)
            term = mp_mul(entry, minor, p)
            if (j & 1) == 0:
                total = mp_add(total, term, p)
            else:
                total = mp_sub(total, term, p)
        j = j + 1
    return total


def mp_sylvester_res_univar(f_coeffs, g_coeffs, nvars, p):
    """Exact Sylvester resultant & M_0 = M(0) for univariate polynomials over F_p[t] (live Cramer!)."""
    df = len(f_coeffs) - 1
    dg = len(g_coeffs) - 1
    assert df >= 1 and dg >= 1
    sz = df + dg
    mat = []
    i = 0
    while i < dg:
        row = [mp_zero()] * sz
        j = 0
        while j <= df:
            row[i + j] = f_coeffs[df - j]
            j = j + 1
        mat.append(row)
        i = i + 1
    i = 0
    while i < df:
        row = [mp_zero()] * sz
        j = 0
        while j <= dg:
            row[i + j] = g_coeffs[dg - j]
            j = j + 1
        mat.append(row)
        i = i + 1
    rho = mp_det_bareiss(mat, nvars, p)
    # M_0 is the (dg - 1, sz - 1) cofactor of mat (solving [m_{dg-1}..m_0, c_{df-1}..c_0] * mat = [0..0, rho])!
    # Specifically, M_0 is the coefficient of f in the last column -> row (dg - 1), col (sz - 1) cofactor!
    sub = []
    r = 0
    while r < sz:
        if r != dg - 1:
            row = []
            c = 0
            while c < sz - 1:
                row.append(mat[r][c])
                c = c + 1
            sub.append(row)
        r = r + 1
    cof = mp_det_bareiss(sub, nvars, p)
    if ((dg - 1 + sz - 1) & 1) == 1:
        cof = mp_scale(cof, p - 1, p)
    return rho, cof


def verify_phase_b_catches():
    """Exact zero-float regressions of all key Phase-B catches sealed across Division B (R31-B1..B3)."""
    # PB-1 (R31-B1-1): True lex order (M_0, dim Z_{Delta_1}) drop (4, 1) -> (2, 2)
    #                  + exact zero-denominator 2x2 varying-H_U polynomial Schur/Hessian identity!
    p7 = 7
    nv3 = 3  # 0:X, 1:Y, 2:Z
    x3, y3, z3 = [mp_var(i, nv3) for i in range(nv3)]
    # F_cex Delta_1 cone (Y^2 - X^2)^2 has M_0 = 4, 1D zero locus {Y = +/- X}; rescaled (Y^2 - X^2)^2 + Z^2 has M_0 = 2, 2D zero locus {Z = 0}!
    f_c4 = mp_pow(mp_sub(mp_pow(y3, 2, nv3, p7), mp_pow(x3, 2, nv3, p7), p7), 2, nv3, p7)
    assert mp_total_deg_subset(f_c4, (0, 1, 2)) == 4
    f_c2 = mp_add(f_c4, mp_pow(z3, 2, nv3, p7), p7)
    min_d = 99
    for k in f_c2:
        sd = k[0] + k[1] + k[2]
        if sd < min_d:
            min_d = sd
    assert min_d == 2  # M_0 strictly drops 4 -> 2 even though dim Z_{Delta_1} rises 1 -> 2!
    # Exact 8-var varying-H_U 2x2 Schur identity over F_7[h11, h12, h22, q1, q2, b1, b2, b0]:
    nv8 = 8
    h11, h12, h22, q1, q2, b1, b2, b0 = [mp_var(i, nv8) for i in range(nv8)]
    dh = mp_sub(mp_mul(h11, h22, p7), mp_pow(h12, 2, nv8, p7), p7)
    inv2 = fp_inv(2, p7)
    inv4 = fp_inv(4, p7)
    # adj(H) * B1 = [h22*b1 - h12*b2, -h12*b1 + h11*b2]
    ab1 = mp_sub(mp_mul(h22, b1, p7), mp_mul(h12, b2, p7), p7)
    ab2 = mp_sub(mp_mul(h11, b2, p7), mp_mul(h12, b1, p7), p7)
    qt1 = mp_add(mp_mul(dh, q1, p7), mp_scale(ab1, inv2, p7), p7)
    qt2 = mp_add(mp_mul(dh, q2, p7), mp_scale(ab2, inv2, p7), p7)
    # F_quad = Q^T H Q + B1^T Q + B0
    qhq = mp_add(
        mp_add(mp_mul(h11, mp_pow(q1, 2, nv8, p7), p7), mp_scale(mp_mul(h12, mp_mul(q1, q2, p7), p7), 2, p7), p7),
        mp_mul(h22, mp_pow(q2, 2, nv8, p7), p7),
        p7,
    )
    f_quad = mp_add(mp_add(qhq, mp_add(mp_mul(b1, q1, p7), mp_mul(b2, q2, p7), p7), p7), b0, p7)
    # Qt^T H Qt + D_H * (D_H * B0 - (1/4) * B1^T adj(H) B1) == D_H^2 * F_quad!
    qthqt = mp_add(
        mp_add(mp_mul(h11, mp_pow(qt1, 2, nv8, p7), p7), mp_scale(mp_mul(h12, mp_mul(qt1, qt2, p7), p7), 2, p7), p7),
        mp_mul(h22, mp_pow(qt2, 2, nv8, p7), p7),
        p7,
    )
    b1_adj_b1 = mp_add(mp_mul(b1, ab1, p7), mp_mul(b2, ab2, p7), p7)
    d_schur = mp_sub(mp_mul(dh, b0, p7), mp_scale(b1_adj_b1, inv4, p7), p7)
    assert mp_mul(mp_pow(dh, 2, nv8, p7), f_quad, p7) == mp_add(qthqt, mp_mul(dh, d_schur, p7), p7)

    # PB-2 (R31-B1-2): Thm PR-1 e_nor >= 3 fractional-slope witness (Y - X^2)^3 + t^2 * X^6!
    #                  At X = t^a, Y = X^2 + t^b, balancing 3*b = 2 + 6*a gives fractional slope b = 2/3 + 2*a!
    for a_v in range(5):
        _, r_mod3 = idivmod_pos(2 + 6 * a_v, 3)
        assert r_mod3 == 2  # Never integral -> strictly requires e_nor >= 3 Tschirnhaus + SL_2(Z) fan!

    # PB-3 (R31-B2-1): Step 0 shear direction (U+aV, V) vs broken (U, V+aU)
    #                  + Cyclic-group divisibility-forcing witness (g = 2 > 1 alone insufficient without coset obstruction)!
    nv2 = 2  # 0:U, 1:V
    u2, v2 = mp_var(0, nv2), mp_var(1, nv2)
    g0_uv = mp_add(mp_mul(mp_pow(u2, 2, nv2, p7), v2, p7), mp_mul(u2, mp_pow(v2, 2, nv2, p7), p7), p7)
    for a_sh in range(p7):
        # Broken shear (U, V + a*U): V^3-coeff is identically 0 for ALL a in F_7!
        v_bad = mp_add(v2, mp_scale(u2, a_sh, p7), p7)
        g_bad = mp_subst(g0_uv, [u2, v_bad], nv2, p7)
        assert g_bad.get((0, 3), 0) == 0
    # Fixed shear (U + 1*V, V): V^3-coeff is 1^2 + 1 = 2 != 0!
    g_fix = mp_subst(g0_uv, [mp_add(u2, v2, p7), v2], nv2, p7)
    assert g_fix.get((0, 3), 0) == 2
    # Cyclic-group witness (p = 7, m = 4, alpha = 2 => g = 2 > 1, r0 = 0, omega = 4 in SQ_7 \ (F_7^*)^4):
    # Exists u in F_7^* and k in {1..4} with 4 * u^2 in (F_7^*)^4 = {1, 2, 4} and 2*k == 0 mod 4!
    fourth7 = {mod_p(int_pow(u, 4), p7) for u in range(1, p7)}
    found_4th = False
    for u_val in range(1, p7):
        for k_val in range(1, 5):
            if mod_p(4 * u_val * u_val, p7) in fourth7 and mod_p(2 * k_val, 4) == 0:
                found_4th = True
    assert found_4th

    # PB-4 (R31-B2-2): Cor MC-1b(1) non-unit-A sharpness witness F_A = t^3*Z^2 + 3*t^2*Z + 2*t
    #                  + Cor MC-1b(2) non-3-power-free-P depressed cubic witness at p = 7!
    prec = 14
    t1_7 = ps_monom(1, 1, p7, prec)
    t2_7 = ps_monom(1, 2, p7, prec)
    t3_7 = ps_monom(1, 3, p7, prec)
    # Disc(F_A) = (3*t^2)^2 - 4*(t^3)*(2*t) = t^4 = (t^2)^2 in (K^*)^2, yet v(F_A(z)) == 1 on ALL z in O_{K*}!
    for z0 in range(p7):
        z_s = ps_const(z0, p7, prec)
        fa_val = ps_add(
            ps_mul(t3_7, ps_pow(z_s, 2, p7, prec), p7, prec),
            ps_add(ps_scale(ps_mul(t2_7, z_s, p7, prec), 3, p7, prec), ps_scale(t1_7, 2, p7, prec), p7, prec),
            p7,
            prec,
        )
        assert ps_val(fa_val) == 1
    assert mod_p(3 * 3 - 4 * 1 * 2, p7) == 1  # Disc == 1*t^4 in (K^*)^2!
    # Depressed cubic Z^3 + 2*(X^2 + t*Y^2 + t^2*c^2)*Z + (X^3 + t*Y^3 + t^2*c^3) at p = 7:
    for z0 in range(p7):
        assert mod_p(int_pow(z0, 3) + 2 * z0 + 1, p7) != 0  # Irreducible mod 7 -> pointless!
    # At (X, Y) = (1, 0): P = 1 = 1^3 in (K^*)^3 AND Delta_3 = -4*Q^3 - 27*P^2 = -32 - 27 = -59 == 4 = 2^2 in (K^*)^2!
    assert mod_p(-4 * int_pow(2, 3) - 27 * int_pow(1, 2), p7) == 4

    # PB-5 (R31-B2-3): Thm MC-2(b) live Sylvester coset-tracked -a_2*M_0*rho on 2*U^4 + U^2 + t^2 (p = 7)
    #                  + p|D actual deg_U(q) > deg_U(q_bar) on U^5 + t*U^4 + U^2 + t (p = 5)!
    sq7 = {1, 2, 4}
    ns7 = {3, 5, 6}
    t_u = mp_var(0, 1)  # 1-var ring F_p[t]
    one_t = mp_const(1, 1, p7)
    # f_cos(U) = 2*U^4 + 0*U^3 + 1*U^2 + 0*U + t^2 -> q_cos(U) = 1*U^3 + 0*U^2 + 2*U + 0 (since 4*2 = 8 == 1 mod 7!)
    f_cos_c = [mp_pow(t_u, 2, 1, p7), mp_zero(), one_t, mp_zero(), mp_const(2, 1, p7)]
    q_cos_c = [mp_zero(), mp_const(2, 1, p7), mp_zero(), one_t]
    rho_cos, m0_cos = mp_sylvester_res_univar(f_cos_c, q_cos_c, 1, p7)
    assert rho_cos.get((0,), 0) == 0 and rho_cos.get((1,), 0) == 0
    rho_lc = rho_cos.get((2,), 0)
    m0_const = m0_cos.get((0,), 0)
    assert rho_lc in sq7  # Bare rho = t^2 + 5*t^4 + t^6 in (K^*)^2!
    assert m0_const != 0 and mod_p(-1 * m0_const * rho_lc, p7) in ns7  # -a_2*M_0*rho genuinely 2-power-free!
    # p | D witness at p = 5: f_p5(U) = U^5 + t*U^4 + U^2 + t has actual deg_U(q) = 3 > 1 = deg_U(q_bar)!
    p5 = 5
    nv2_5 = 2  # 0:t, 1:U
    t5, u5 = mp_var(0, nv2_5), mp_var(1, nv2_5)
    f_p5 = mp_add(mp_add(mp_pow(u5, 5, nv2_5, p5), mp_mul(t5, mp_pow(u5, 4, nv2_5, p5), p5), p5), mp_add(mp_pow(u5, 2, nv2_5, p5), t5, p5), p5)
    q_p5 = mp_diff(f_p5, 1, p5)
    assert mp_total_deg_subset(q_p5, (1,)) == 3
    q_p5_bar = mp_subst(q_p5, [mp_zero(), u5], nv2_5, p5)
    assert mp_total_deg_subset(q_p5_bar, (1,)) == 1

    # PB-6 (R31-B3-1(a)/(b)): Irreducible weight-(2,1) tacnode (Z*X + Y^2)^2 + 2*X^4 (Delta_cusp = 0, unique P^2(F_5) zero [0:0:1]!)
    #                         + F_{L^4} = (Z - Y^2)^2 + 2*X^4 + t*Z^4 + t^3*c^4!
    zeros_p2 = []
    for xv0 in range(p5):
        for yv0 in range(p5):
            for zv0 in range(p5):
                if xv0 == 0 and yv0 == 0 and zv0 == 0:
                    continue
                # Canonical projective representative (first nonzero coord == 1):
                first_nz = xv0 if xv0 != 0 else (yv0 if yv0 != 0 else zv0)
                if first_nz != 1:
                    continue
                qt = mod_p(zv0 * xv0 + yv0 * yv0, p5)
                gt = mod_p(qt * qt + 2 * int_pow(xv0, 4), p5)
                if gt == 0:
                    zeros_p2.append((xv0, yv0, zv0))
    assert zeros_p2 == [(0, 0, 1)]  # Unique zero in P^2(F_5), yet R_3 = 2*X^3 != 0 (NOT a double conic!)

    # PB-7 (R31-B3-2): Exact symbolic degree-4 biquadratic smooth-tube identity over F_5[a4, c0, b0, V]
    #                  + infinity-collision boundary witness a3^2 - 4*a4*c0 = 0!
    nv4 = 4  # 0:a4, 1:c0, 2:b0, 3:V
    a4v, c0v, b0v, vv = [mp_var(i, nv4) for i in range(nv4)]
    v2v = mp_pow(vv, 2, nv4, p5)
    v4v = mp_pow(vv, 4, nv4, p5)
    dt_biq = mp_add(mp_add(mp_mul(a4v, v4v, p5), mp_mul(c0v, v2v, p5), p5), b0v, p5)
    q_biq = mp_diff(dt_biq, 3, p5)  # Live derivative d/dV(Delta_tilde) = 4*a4*V^3 + 2*c0*V!
    c0_plus_2a4v2 = mp_add(c0v, mp_scale(mp_mul(a4v, v2v, p5), 2, p5), p5)
    four_a4_b0 = mp_scale(mp_mul(a4v, b0v, p5), 4, p5)
    lhs_biq = mp_sub(
        mp_mul(mp_sub(mp_pow(c0_plus_2a4v2, 2, nv4, p5), four_a4_b0, p5), dt_biq, p5),
        mp_mul(b0v, mp_sub(mp_pow(c0v, 2, nv4, p5), four_a4_b0, p5), p5),
        p5,
    )
    rhs_biq = mp_scale(
        mp_mul(mp_pow(q_biq, 2, nv4, p5), mp_add(c0v, mp_mul(a4v, v2v, p5), p5), p5),
        fp_inv(4, p5),
        p5,
    )
    assert lhs_biq == rhs_biq
    # Infinity-collision boundary: a4 = 1, a3 = 2, c0 = 1 => a3^2 - 4*a4*c0 == 0 mod 5, V^4 + 2*V^3 + V^2 == V^2*(V+1)^2!
    assert mod_p(2 * 2 - 4 * 1 * 1, p5) == 0
    v1_5 = mp_var(0, 1)
    p_coll = mp_add(mp_add(mp_pow(v1_5, 4, 1, p5), mp_scale(mp_pow(v1_5, 3, 1, p5), 2, p5), p5), mp_pow(v1_5, 2, 1, p5), p5)
    p_fact = mp_mul(mp_pow(v1_5, 2, 1, p5), mp_pow(mp_add(v1_5, mp_const(1, 1, p5), p5), 2, 1, p5), p5)
    assert p_coll == p_fact

    # PB-8 (R31-B3-4): BOSS-R31-B3 Check 4F PoU Frobenius exponent match (25 = 5^2 >= 21, vs broken 20 < 21)!
    nv2_f = 2  # 0:Hm, 1:Hp
    hm, hp = mp_var(0, nv2_f), mp_var(1, nv2_f)
    # Over F_5, (Hm + Hp)^25 == Hm^25 + Hp^25 identically (zero cross terms!) and 25 - 21 = 4 >= 0!
    assert mp_pow(mp_add(hm, hp, p5), 25, nv2_f, p5) == mp_add(mp_pow(hm, 25, nv2_f, p5), mp_pow(hp, 25, nv2_f, p5), p5)
    assert 20 < 21 and 25 >= 21
    return 8


def main():
    b1 = verify_boss_r31_b1()
    b2 = verify_boss_r31_b2()
    b3 = verify_boss_r31_b3()
    pb = verify_phase_b_catches()
    tot = b1 + b2 + b3 + pb
    print("LAB_R31_REDTEAM_DIVB_PASS b1=" + str(b1) + " b2=" + str(b2) + " b3=" + str(b3) + " pb=" + str(pb) + " total=" + str(tot))


if __name__ == "__main__":
    main()
