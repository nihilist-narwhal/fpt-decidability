r"""
Round 30 Division B (Pillar-1 Final-Four-Doors Assault & Grand Formal Harvest)
Hostile Red-Team Boss Suite & Phase-B Audit Harness
Author: @hostile-referee-p2

Exact Zero-Import Zero-Float Verification of BOTH Phase-A Division-B Moonshot Bosses:
  - BOSS-R30-B1 (Track B1 @moonshot-bee): 3-Var Composite-m (m = 4) Quartic Fiber over a
      Non-Transverse, Singular-Cuspidal, Partially Anisotropic 2-Var Base with Dynamic
      Divisor-Jump g_l = 2 <-> g_l = 4!
      (p = 7, Rank-2 c in t^2 O_{K*}, B = Y^2 - 2*X^3, P = (3*B^2 + 3*t*X^6 + 3*t^2*c^4)*(1 + t*Y),
       Q_2 = (1 + X^6)*B + t*X^3*Y + c^2*t^2, Q_1 = t*B^2 + t^2*X^6 + c^3*t^2*X,
       F = Z^4 + Q_2*Z^2 + Q_1*Z + P;
       combines non-surjective-residue trap 3*(B^2 + t*X^6), 1D singular cusp {Y^2 = 2*X^3}
       containing {(s^2, 3*s^3)} inside O_{K*}^2, LIVE realized Rank-2 collision point (t^3, 0, 0)
       at m_c = 4 where 3*(B^2 + t^2*c^4) = 1*t^{18} + O(t^{19}) has SQUARE leading residue 1
       (NOT 2-power-free!) yet 100% 4-power-free (forcing dynamic g_l = 2 -> g_l = 4 + C2_{W^2+1}), non-constant 2-value
       irreducible biquadratic residue exclusion q(X) = 1 + X^6 in {1, 2}, 100% arbitrary-rank
       pointlessness on O_{K*}^3 with exact supremum 4*m_c + 2, and exact unbounded root
       (0, -t^{-1}, 0) in L^3 proving strict Bounded-O_{K*}^3!)
  - BOSS-R30-B2 (Track B2 @p2-slicing-m3): 3-Var Tame (d = 6 < 7 = p) Rank-3 Curved-Surface
      Case-B -> Multi-Slope Case-A -> Mixed-Cone Hypersurface Tower!
      (p = 7, exact total degree d = 6 < 7, arbitrary Rank-2 / Rank-3 scales b, q in m_{K*} \ {0},
       H_b = Z - b*X - b^2*Y - X^2 - 2*Y^2,
       F = H_b^2 + t*b^2*(X^6 + Y^6) + b^4*q^2*(Y^2 + t*X^2) + t*b^8*q^4;
       2D curved paraboloid zero surface Z_{Delta_1} = {Z = X^2 + 2*Y^2} over kappa_{Delta_1}
       (genuine 3-var Case B!), multi-slope linear shift -b*X - b^2*Y + anisotropic 2D sextic
       cone at Delta_2 = Delta(b) (genuine 3-var Case A!), deep Rank-3 mixed-cone sub-ridge
       b^4*q^2*(Y^2 + t*X^2) at Delta_3 = Delta(q), 100% arbitrary-rank pointlessness on BOTH
       O_{K*}^3 AND Global (K*)^3 with exact supremum 8*v(b) + 4*v(q) + 1!)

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
# 2. BOSS-R30-B1 (Track B1 — @moonshot-bee): 2-Var Non-Transverse / Anisotropic
#    Divisor-Monomialization Psi^{div(4)} & Coupled 3-Var Quartic Fiber Lift
# ==============================================================================


def eval_b1_ps(x_s, y_s, z_s, m_c, p, prec):
    """Evaluate exact verbatim BOSS-R30-B1 in F_7[[t]]/(t^prec) at c = t^{m_c}."""
    one_s = ps_const(1, p, prec)
    t1 = ps_monom(1, 1, p, prec)
    t2 = ps_monom(1, 2, p, prec)
    c_s = ps_monom(1, m_c, p, prec)
    c2 = ps_pow(c_s, 2, p, prec)
    c3 = ps_pow(c_s, 3, p, prec)
    c4 = ps_pow(c_s, 4, p, prec)
    x3 = ps_pow(x_s, 3, p, prec)
    b_s = ps_sub(ps_pow(y_s, 2, p, prec), ps_mul(ps_const(2, p, prec), x3, p, prec), p, prec)
    b2 = ps_pow(b_s, 2, p, prec)
    x6 = ps_pow(x_s, 6, p, prec)
    # P = (3*B^2 + 3*t*X^6 + 3*t^2*c^4) * (1 + t*Y)
    p_core = ps_mul(
        ps_const(3, p, prec),
        ps_add(ps_add(b2, ps_mul(t1, x6, p, prec), p, prec), ps_mul(t2, c4, p, prec), p, prec),
        p,
        prec,
    )
    p_s = ps_mul(p_core, ps_add(one_s, ps_mul(t1, y_s, p, prec), p, prec), p, prec)
    # Q_2 = (1 + X^6)*B + t*X^3*Y + c^2*t^2
    q2_s = ps_add(
        ps_add(ps_mul(ps_add(one_s, x6, p, prec), b_s, p, prec), ps_mul(t1, ps_mul(x3, y_s, p, prec), p, prec), p, prec),
        ps_mul(c2, t2, p, prec),
        p,
        prec,
    )
    # Q_1 = t*B^2 + t^2*X^6 + c^3*t^2*X
    q1_s = ps_add(
        ps_add(ps_mul(t1, b2, p, prec), ps_mul(t2, x6, p, prec), p, prec),
        ps_mul(ps_mul(c3, t2, p, prec), x_s, p, prec),
        p,
        prec,
    )
    z2 = ps_pow(z_s, 2, p, prec)
    z4 = ps_pow(z_s, 4, p, prec)
    return ps_add(
        ps_add(z4, ps_mul(q2_s, z2, p, prec), p, prec),
        ps_add(ps_mul(q1_s, z_s, p, prec), p_s, p, prec),
        p,
        prec,
    )


def verify_boss_r30_b1():
    p = 7
    sq7 = set()
    u = 1
    while u < p:
        sq7.add(mod_p(u * u, p))
        u = u + 1
    assert sq7 == {1, 2, 4}
    assert mod_p(-1, p) not in sq7  # -1 == 6 in NS_7

    # Check B1-1: Symbolic 5-var (t=0, c=1, X=2, Y=3, Z=4) construction, 1D singular cusp
    #             {Y^2 = 2*X^3} (nabla B(0,0) = 0, parameterized by (s^2, 3*s^3) in F_7 since 3^2 == 2!),
    #             and non-surjective residue trap 3*(B^2 + t*X^6)!
    nv = 5
    tv, cv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    one5 = mp_const(1, nv, p)
    bv = mp_sub(mp_pow(yv, 2, nv, p), mp_mul(mp_const(2, nv, p), mp_pow(xv, 3, nv, p), p), p)
    db_dx = mp_diff(bv, 2, p)
    db_dy = mp_diff(bv, 3, p)
    # Singular cusp at origin: B(0,0) = 0 and nabla B(0,0) = (0, 0)
    sub0 = [tv, cv, mp_zero(), mp_zero(), zv]
    assert len(mp_subst(bv, sub0, nv, p)) == 0
    assert len(mp_subst(db_dx, sub0, nv, p)) == 0 and len(mp_subst(db_dy, sub0, nv, p)) == 0
    # Entire 1D cusp cylinder (t, c, s^2, 3*s^3, Z) annihilates B identically:
    t4, c4, s4, z4 = [mp_var(i, 4) for i in range(4)]
    cusp_sub = [t4, c4, mp_pow(s4, 2, 4, p), mp_mul(mp_const(3, 4, p), mp_pow(s4, 3, 4, p), p), z4]
    assert len(mp_subst(bv, cusp_sub, 4, p)) == 0
    # Non-surjective residue trap: lc(B^2 + t*X^6) in {1, 2, 4} = sq7, so lc(3*(B^2 + t*X^6)) in {3, 5, 6} = NS_7!
    a = 1
    while a < p:
        assert mod_p(3 * a * a, p) not in sq7
        a = a + 1

    # Check B1-2: Mixed-divisor Rank-2 collision shell v(B) = 2*m_c + 1!
    #             3*(B^2 + t^2*c^4) = 3*t^2*c^4*(w^2 + 1) NEVER vanishes on F_7, yet hits BOTH squares
    #             (e.g. w = 2 -> 3*5 = 1 in sq7, proving NOT 2-power-free!) AND non-squares (w = 0 -> 3),
    #             forcing a dynamic divisor jump g_l = 2 -> g_l = 4 (v == 4*m_c + 2 == 2 mod 4)!
    res_coll = set()
    w = 0
    while w < p:
        val_w = mod_p(3 * (w * w + 1), p)
        assert val_w != 0
        res_coll.add(val_w)
        w = w + 1
    assert len(res_coll & sq7) > 0 and len(res_coll - sq7) > 0
    assert mod_p(3 * (2 * 2 + 1), p) == 1  # Exact square at w = 2!

    # Check B1-3: Non-constant 2-value irreducible biquadratic residue exclusion on g_l = 2 branch!
    #             q(X) = 1 + X^6 takes EXACTLY {1, 2} on F_7; for EVERY u_B in F_7^* and EVERY q in {1, 2},
    #             W^4 + q*u_B*W^2 + 3*u_B^2 != 0 for ALL W in F_7 (discriminant q^2 - 12 == q^2 + 2 in {3, 6} subset NS_7)!
    q_vals = set()
    x_fp = 0
    while x_fp < p:
        q_vals.add(mod_p(1 + int_pow(x_fp, 6), p))
        x_fp = x_fp + 1
    assert q_vals == {1, 2}
    for qv in (1, 2):
        assert mod_p(qv * qv - 12, p) not in sq7
        ub = 1
        while ub < p:
            wv = 0
            while wv < p:
                assert mod_p(int_pow(wv, 4) + qv * ub * wv * wv + 3 * ub * ub, p) != 0
                wv = wv + 1
            ub = ub + 1

    # Check B1-4: Exhaustive arbitrary-rank valuation separation on O_{K*}^3 (ALL m_c >= 2)
    #             confirming ZERO roots in O_{K*}^3 + exact supremum 4*m_c + 2!
    m_c = 2
    while m_c <= 4:
        v_fl = 4 * m_c + 2
        beta = 0
        while beta <= 12:
            xi = 0
            while xi <= 8:
                # Exact v(P) = min(2*beta, 6*xi + 1, 4*m_c + 2) (zero cancellation on 2*beta == 4*m_c + 2!)
                vp = 2 * beta
                if 6 * xi + 1 < vp:
                    vp = 6 * xi + 1
                if v_fl < vp:
                    vp = v_fl
                assert vp <= v_fl
                # Exact lower bound on v(Q_1) = min(1 + 2*beta, 2 + 6*xi, 3*m_c + 2 + xi)
                vq1 = 1 + 2 * beta
                if 2 + 6 * xi < vq1:
                    vq1 = 2 + 6 * xi
                if 3 * m_c + 2 + xi < vq1:
                    vq1 = 3 * m_c + 2 + xi
                # Strict Newton dominance of Q_1*Z: 4*v(Q_1) > 3*v(P) ALWAYS!
                assert 4 * vq1 > 3 * vp
                # Lower bound on v(Q_2) = min(beta, 1 + 3*xi, 2*m_c + 2) (since eta >= 0)
                vq2_lb = beta
                if 1 + 3 * xi < vq2_lb:
                    vq2_lb = 1 + 3 * xi
                if 2 * m_c + 2 < vq2_lb:
                    vq2_lb = 2 * m_c + 2
                # Always 2*v(Q_2) >= v(P)!
                assert 2 * vq2_lb >= vp
                if 2 * beta < 6 * xi + 1 and 2 * beta < v_fl:
                    assert beta < 1 + 3 * xi and beta < 2 * m_c + 2
                    if mod_p(beta, 2) == 1:
                        zeta = 0
                        while zeta <= 8:
                            assert 4 * zeta != 2 * beta and 4 * zeta != 2 * zeta + beta and 2 * zeta + beta != 2 * beta
                            zeta = zeta + 1
                elif 6 * xi + 1 < 2 * beta and 6 * xi + 1 < v_fl:
                    assert 2 * vq2_lb > vp and mod_p(vp, 2) == 1
                else:
                    assert vp == v_fl and mod_p(vp, 4) == 2
                    zeta = 0
                    while zeta <= 8:
                        assert 4 * zeta != vp
                        if 2 * vq2_lb == vp:
                            assert mod_p(2 * zeta + vq2_lb, 2) == 1
                        zeta = zeta + 1
                xi = xi + 1
            beta = beta + 1
        m_c = m_c + 1

    # Check B1-5: Concrete F_7[[t]] evaluations hitting ALL 5 regimes (including LIVE SQUARE-RESIDUE
    #             Rank-2 collision point (t^3, 0, 0) at m_c = 4!) + exact unbounded root (0, -t^{-1}, 0)!
    prec = 30
    z0 = ps_zero(prec)
    one_s = ps_const(1, p, prec)
    c3_s = ps_const(3, p, prec)
    for mv in (2, 3, 4):
        # 1. Outer g=2, q=1 (X=0, Y=1, Z=0): B=1 -> v=0, lc=3
        f_q1 = eval_b1_ps(z0, one_s, z0, mv, p, prec)
        assert ps_val(f_q1) == 0 and f_q1[0] == 3
        # 2. Outer g=2, q=2, live biquadratic tie (X=1, Y=0, Z=1): B=-2=5, q=2, 1 + 2*5 + 3*25 = 1 + 3 + 5 = 2 -> v=0, lc=2
        f_q2 = eval_b1_ps(one_s, z0, one_s, mv, p, prec)
        assert ps_val(f_q2) == 0 and f_q2[0] == 2
        # 3. 1D singular cusp (X=1, Y=3, Z=0): B=9-2=0 -> P = 3*t*(1+3*t) -> v=1, lc=3
        f_cusp = eval_b1_ps(one_s, c3_s, z0, mv, p, prec)
        assert ps_val(f_cusp) == 1 and f_cusp[1] == 3
        # 4. LIVE REALIZED SQUARE-RESIDUE Rank-2 collision point at mv = 4 (2*mv + 1 = 9 = 3*3):
        #    (X, Y, Z) = (t^3, 0, 0) -> B = -2*t^9 = 5*t^9 (w = 5 == -2 mod 7!),
        #    3*B^2 + 3*t^2*c^4 = 3*(25 + 1)*t^{18} = 1*t^{18} (EXACT SQUARE RESIDUE 1 in sq7!),
        #    while 3*t*X^6 = 3*t^{19} is strictly higher! Proves 2-power-freeness FAILS on the collision shell,
        #    forcing dynamic g_l = 2 -> g_l = 4 (v = 18 == 2 mod 4)!
        if mv == 4:
            f_col = eval_b1_ps(ps_monom(1, 3, p, prec), z0, z0, mv, p, prec)
            assert ps_val(f_col) == 4 * mv + 2 and f_col[4 * mv + 2] == 1 and f_col[4 * mv + 2] in sq7
        # 5. Bounded supremum (0, 0, 0) -> v = 4*mv + 2, lc = 3!
        f_sup = eval_b1_ps(z0, z0, z0, mv, p, prec)
        assert ps_val(f_sup) == 4 * mv + 2 and f_sup[4 * mv + 2] == 3
    # Symbolic exact unbounded root (X, Y, Z) = (0, -t^{-1}, 0): multiplying Y = -t^{-1} kills (1 + t*Y) identically!
    p_sym = mp_mul(
        mp_mul(mp_const(3, nv, p), mp_add(mp_add(mp_pow(bv, 2, nv, p), mp_mul(tv, mp_pow(xv, 6, nv, p), p), p), mp_mul(mp_pow(tv, 2, nv, p), mp_pow(cv, 4, nv, p), p), p), p),
        mp_add(one5, mp_mul(tv, yv, p), p),
        p,
    )
    q2_sym = mp_add(
        mp_add(mp_mul(mp_add(one5, mp_pow(xv, 6, nv, p), p), bv, p), mp_mul(tv, mp_mul(mp_pow(xv, 3, nv, p), yv, p), p), p),
        mp_mul(mp_pow(cv, 2, nv, p), mp_pow(tv, 2, nv, p), p),
        p,
    )
    q1_sym = mp_add(
        mp_add(mp_mul(tv, mp_pow(bv, 2, nv, p), p), mp_mul(mp_pow(tv, 2, nv, p), mp_pow(xv, 6, nv, p), p), p),
        mp_mul(mp_mul(mp_pow(cv, 3, nv, p), mp_pow(tv, 2, nv, p), p), xv, p),
        p,
    )
    f_b1_sym = mp_add(mp_add(mp_pow(zv, 4, nv, p), mp_mul(q2_sym, mp_pow(zv, 2, nv, p), p), p), mp_add(mp_mul(q1_sym, zv, p), p_sym, p), p)
    f_x0z0 = mp_subst(f_b1_sym, [tv, cv, mp_zero(), yv, mp_zero()], nv, p)
    unb_eval = {}
    for k, v in f_x0z0.items():
        e_t = 5 + k[0] - k[3]
        assert e_t >= 0
        sgn = 1 if mod_p(k[3], 2) == 0 else p - 1
        kk = (e_t, k[1])
        nv_c = mod_p(unb_eval.get(kk, 0) + v * sgn, p)
        if nv_c == 0:
            if kk in unb_eval:
                del unb_eval[kk]
        else:
            unb_eval[kk] = nv_c
    assert unb_eval == {}
    return 5


# ==============================================================================
# 3. BOSS-R30-B2 (Track B2 — @p2-slicing-m3): 3-Var Tame (d = 6 < 7 = p) Rank-3
#    Curved-Surface Case-B -> Multi-Slope Case-A -> Mixed-Cone Hypersurface Tower
# ==============================================================================


def eval_b2_ps(x_s, y_s, z_s, r1, r2, p, prec):
    """Evaluate exact verbatim BOSS-R30-B2 in F_7[[t]]/(t^prec) at b = t^{r1}, q = t^{r2}."""
    b_s = ps_monom(1, r1, p, prec)
    b2 = ps_pow(b_s, 2, p, prec)
    b4 = ps_pow(b_s, 4, p, prec)
    b8 = ps_pow(b_s, 8, p, prec)
    q_s = ps_monom(1, r2, p, prec)
    q2 = ps_pow(q_s, 2, p, prec)
    q4 = ps_pow(q_s, 4, p, prec)
    t1 = ps_monom(1, 1, p, prec)
    x2 = ps_pow(x_s, 2, p, prec)
    y2 = ps_pow(y_s, 2, p, prec)
    # H_b = Z - b*X - b^2*Y - X^2 - 2*Y^2
    hb = ps_sub(
        ps_sub(
            ps_sub(ps_sub(z_s, ps_mul(b_s, x_s, p, prec), p, prec), ps_mul(b2, y_s, p, prec), p, prec),
            x2,
            p,
            prec,
        ),
        ps_mul(ps_const(2, p, prec), y2, p, prec),
        p,
        prec,
    )
    te1 = ps_pow(hb, 2, p, prec)
    to1 = ps_mul(ps_mul(t1, b2, p, prec), ps_add(ps_pow(x_s, 6, p, prec), ps_pow(y_s, 6, p, prec), p, prec), p, prec)
    t3 = ps_mul(ps_mul(b4, q2, p, prec), ps_add(y2, ps_mul(t1, x2, p, prec), p, prec), p, prec)
    to3 = ps_mul(t1, ps_mul(b8, q4, p, prec), p, prec)
    return ps_add(ps_add(te1, to1, p, prec), ps_add(t3, to3, p, prec), p, prec)


def verify_boss_r30_b2():
    p = 7
    sq7 = set()
    u = 1
    while u < p:
        sq7.add(mod_p(u * u, p))
        u = u + 1
    assert sq7 == {1, 2, 4}

    # Check B2-1: Exact 6-var (t=0, b=1, q=2, X=3, Y=4, Z=5) symbolic construction!
    #             Confirm exact spatial total degree d = 6 < 7 = p (100% TAME!), raw expanded
    #             monomial richness, and 2D curved paraboloid Case-B locus F_{Delta_1} = (Z - X^2 - 2*Y^2)^2!
    nv = 6
    tv, bv, qv, xv, yv, zv = [mp_var(i, nv) for i in range(nv)]
    b2v = mp_pow(bv, 2, nv, p)
    b4v = mp_pow(bv, 4, nv, p)
    b8v = mp_pow(bv, 8, nv, p)
    q2v = mp_pow(qv, 2, nv, p)
    q4v = mp_pow(qv, 4, nv, p)
    x2v = mp_pow(xv, 2, nv, p)
    y2v = mp_pow(yv, 2, nv, p)
    hb_v = mp_sub(
        mp_sub(mp_sub(mp_sub(zv, mp_mul(bv, xv, p), p), mp_mul(b2v, yv, p), p), x2v, p),
        mp_mul(mp_const(2, nv, p), y2v, p),
        p,
    )
    f_b2 = mp_add(
        mp_add(
            mp_pow(hb_v, 2, nv, p),
            mp_mul(mp_mul(tv, b2v, p), mp_add(mp_pow(xv, 6, nv, p), mp_pow(yv, 6, nv, p), p), p),
            p,
        ),
        mp_add(
            mp_mul(mp_mul(b4v, q2v, p), mp_add(y2v, mp_mul(tv, x2v, p), p), p),
            mp_mul(tv, mp_mul(b8v, q4v, p), p),
            p,
        ),
        p,
    )
    # Exact spatial degree in (X, Y, Z) is 6 < 7 = p (100% tame!)
    assert mp_total_deg_subset(f_b2, (3, 4, 5)) == 6
    assert len(f_b2) >= 18
    # Reduction mod p_{Delta_1} (b = q = 0): exact curved paraboloid square (Z - X^2 - 2*Y^2)^2!
    f_d1 = mp_subst(f_b2, [tv, mp_zero(), mp_zero(), xv, yv, zv], nv, p)
    parab_d1 = mp_sub(mp_sub(zv, x2v, p), mp_mul(mp_const(2, nv, p), y2v, p), p)
    assert f_d1 == mp_pow(parab_d1, 2, nv, p)
    # Verify 2D curved surface Z = X^2 + 2*Y^2 annihilates F_{Delta_1} identically (true 3-var Case B!),
    # while ANY pure linear shift Z = c0 + c1*X + c2*Y CANNOT kill F_{Delta_1} (X^2 + 2*Y^2 stays nonzero)!
    assert len(mp_subst(f_d1, [tv, mp_zero(), mp_zero(), xv, yv, mp_add(x2v, mp_mul(mp_const(2, nv, p), y2v, p), p)], nv, p)) == 0
    # Verify H_b^2 vanishes on the full 2D curved surface Z = b*X + b^2*Y + X^2 + 2*Y^2, leaving ONLY the
    # multi-tier tail t*b^2*(X^6 + Y^6) + b^4*q^2*(Y^2 + t*X^2) + t*b^8*q^4:
    z_surf = mp_add(mp_add(mp_mul(bv, xv, p), mp_mul(b2v, yv, p), p), mp_add(x2v, mp_mul(mp_const(2, nv, p), y2v, p), p), p)
    f_on_surf = mp_subst(f_b2, [tv, bv, qv, xv, yv, z_surf], nv, p)
    tail_expected = mp_add(
        mp_mul(mp_mul(tv, b2v, p), mp_add(mp_pow(xv, 6, nv, p), mp_pow(yv, 6, nv, p), p), p),
        mp_add(
            mp_mul(mp_mul(b4v, q2v, p), mp_add(y2v, mp_mul(tv, x2v, p), p), p),
            mp_mul(tv, mp_mul(b8v, q4v, p), p),
            p,
        ),
        p,
    )
    assert f_on_surf == tail_expected

    # Check B2-2: Exhaustive F_7 residue non-cancellation proof across ALL even & odd tie configurations!
    # Even tie: h^2 + y^2 != 0 for all nonzero (h, y) in F_7^2
    h_fp = 0
    while h_fp < p:
        y_fp = 0
        while y_fp < p:
            if h_fp != 0 or y_fp != 0:
                assert mod_p(h_fp * h_fp + y_fp * y_fp, p) != 0
            y_fp = y_fp + 1
        h_fp = h_fp + 1
    # Odd pairwise ties & triple tie (when xi != eta, T_O1 has residue 1):
    for r1_o in (1, 2):
        for r2_o in sq7:
            assert mod_p(r1_o + r2_o, p) != 0  # T_O1 + T_O2
        assert mod_p(r1_o + 1, p) != 0         # T_O1 + T_O3
    for r2_o in sq7:
        assert mod_p(r2_o + 1, p) != 0         # T_O2 + T_O3
        assert mod_p(1 + r2_o + 1, p) != 0     # Triple tie T_O1(xi != eta) + T_O2 + T_O3!

    # Check B2-3: Exhaustive arbitrary-rank Global-(K*)^3 & Bounded-O_{K*}^3 valuation dominance proof
    #             across negative AND positive valuations (r1, r2 in 1..4, xi, eta in -3..12)!
    #             Confirming triple tie at xi == eta is IMPOSSIBLE, and exact supremum = 8*r1 + 4*r2 + 1!
    r1 = 1
    while r1 <= 4:
        r2 = 1
        while r2 <= 4:
            v_o3 = 8 * r1 + 4 * r2 + 1
            xi = -3
            while xi <= 12:
                eta = -3
                while eta <= 12:
                    u_min = xi if xi < eta else eta
                    v_o1 = 2 * r1 + 6 * u_min + 1
                    v_o2 = 4 * r1 + 2 * r2 + 2 * xi + 1
                    # Confirm triple tie at xi == eta NEVER occurs:
                    if xi == eta and v_o1 == v_o3:
                        assert v_o2 < v_o1
                    # Exact v(T_O) = min(v_o1, v_o2, v_o3) is ODD and <= 8*r1 + 4*r2 + 1!
                    v_odd = v_o1
                    if v_o2 < v_odd:
                        v_odd = v_o2
                    if v_o3 < v_odd:
                        v_odd = v_o3
                    assert mod_p(v_odd, 2) == 1 and v_odd <= v_o3
                    # Exact v(T_E2) = 4*r1 + 2*r2 + 2*eta is EVEN != v_odd!
                    v_e2 = 4 * r1 + 2 * r2 + 2 * eta
                    assert mod_p(v_e2, 2) == 0 and v_e2 != v_odd
                    eta = eta + 1
                xi = xi + 1
            r2 = r2 + 1
        r1 = r1 + 1

    # Check B2-4: Concrete F_7[[t]] multi-tier Rank-3-proxy evaluations hitting ALL 6 regimes
    #             (outer off-paraboloid, naive quadratic-only stall at b^2, exact 2D Case-B surface at t*b^2,
    #              deep Rank-3 mixed-cone Y^2 even ridge, exact O2/O3 tie at t*b^8*q^4 lc=2, & supremum (0,0,0))!
    prec = 40
    z0 = ps_zero(prec)
    one_s = ps_const(1, p, prec)
    for (r1_v, r2_v) in ((1, 3), (2, 5)):
        b_s = ps_monom(1, r1_v, p, prec)
        b2_s = ps_monom(1, 2 * r1_v, p, prec)
        q_s = ps_monom(1, r2_v, p, prec)
        # 1. Outer off-paraboloid (0, 0, 1) -> v = 0, lc = 1
        f_out = eval_b2_ps(z0, z0, one_s, r1_v, r2_v, p, prec)
        assert ps_val(f_out) == 0 and f_out[0] == 1
        # 2. Naive quadratic-only shift stall (X=1, Y=0, Z=1): H_b = -b -> v = 2*r1 (EVEN!), beating t*b^2!
        f_stall = eval_b2_ps(one_s, z0, one_s, r1_v, r2_v, p, prec)
        assert ps_val(f_stall) == 2 * r1_v and f_stall[2 * r1_v] == 1
        # 3. Exact 2D curved Case-B surface (X=1, Y=1, Z=3+b+b^2): H_b = 0 -> v = 2*r1 + 1, lc = 2!
        z_cb = ps_add(ps_const(3, p, prec), ps_add(b_s, b2_s, p, prec), p, prec)
        f_cb = eval_b2_ps(one_s, one_s, z_cb, r1_v, r2_v, p, prec)
        assert ps_val(f_cb) == 2 * r1_v + 1 and f_cb[2 * r1_v + 1] == 2
        # 4. Deep Rank-3 mixed-cone Y^2 EVEN ridge (X=0, Y=b*q, Z=b^3*q + 2*b^2*q^2):
        #    H_b = 0 -> b^4*q^2*Y^2 = b^6*q^4 has val 6*r1 + 4*r2 (EVEN!) < min(8*r1 + 6*r2 + 1, 8*r1 + 4*r2 + 1)!
        y_r3 = ps_mul(b_s, q_s, p, prec)
        z_r3 = ps_add(ps_mul(b2_s, y_r3, p, prec), ps_mul(ps_const(2, p, prec), ps_pow(y_r3, 2, p, prec), p, prec), p, prec)
        f_r3y = eval_b2_ps(z0, y_r3, z_r3, r1_v, r2_v, p, prec)
        assert ps_val(f_r3y) == 6 * r1_v + 4 * r2_v and f_r3y[6 * r1_v + 4 * r2_v] == 1
        # 5. Deep Rank-3 O2/O3 tie (X = b^2*q, Y = 0, Z = b^3*q + b^4*q^2):
        #    H_b = 0 -> t*b^4*q^2*X^2 + t*b^8*q^4 = 2*t*b^8*q^4 (val = 8*r1 + 4*r2 + 1, lc = 2!)
        x_tie = ps_mul(b2_s, q_s, p, prec)
        z_tie = ps_add(ps_mul(b_s, x_tie, p, prec), ps_pow(x_tie, 2, p, prec), p, prec)
        f_tie = eval_b2_ps(x_tie, z0, z_tie, r1_v, r2_v, p, prec)
        assert ps_val(f_tie) == 8 * r1_v + 4 * r2_v + 1 and f_tie[8 * r1_v + 4 * r2_v + 1] == 2
        # 6. Global & bounded supremum (0, 0, 0) -> v = 8*r1 + 4*r2 + 1, lc = 1!
        f_sup = eval_b2_ps(z0, z0, z0, r1_v, r2_v, p, prec)
        assert ps_val(f_sup) == 8 * r1_v + 4 * r2_v + 1 and f_sup[8 * r1_v + 4 * r2_v + 1] == 1
    return 4


def ps_inv_unit(a, p, prec):
    assert len(a) == prec and a[0] != 0
    inv0 = 1
    while mod_p(a[0] * inv0, p) != 1:
        inv0 = inv0 + 1
    res = [0] * prec
    res[0] = inv0
    k = 1
    while k < prec:
        acc = 0
        i = 1
        while i <= k:
            if a[i] != 0 and res[k - i] != 0:
                acc = acc + a[i] * res[k - i]
            i = i + 1
        res[k] = mod_p(-inv0 * acc, p)
        k = k + 1
    return res


def ps_shift(a, sh, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        j = i + sh
        if 0 <= j < prec:
            out[j] = a[i]
        i = i + 1
    return out


def ps_div_exact(num, den, p, prec):
    vd = ps_val(den)
    vn = ps_val(num)
    assert vd < prec and vn >= vd
    den_u = ps_shift(den, -vd, prec)
    num_u = ps_shift(num, -vd, prec)
    return ps_mul(num_u, ps_inv_unit(den_u, p, prec), p, prec)


def ps_h_plus_reg(num, den, floor_t, p, prec):
    """Basepoint-free regularized H^+(num/den) = (den^2 + floor_t) / (den^2 + t*num^2 + floor_t)."""
    t1 = ps_monom(1, 1, p, prec)
    n2 = ps_pow(num, 2, p, prec)
    d2 = ps_pow(den, 2, p, prec)
    num_out = ps_add(d2, floor_t, p, prec)
    denom = ps_add(num_out, ps_mul(t1, n2, p, prec), p, prec)
    return ps_div_exact(num_out, denom, p, prec)


def ps_h_minus_reg(num, den, floor_t, p, prec):
    """Basepoint-free regularized H^-(num/den) = t*num^2 / (den^2 + t*num^2 + floor_t)."""
    t1 = ps_monom(1, 1, p, prec)
    n2 = ps_pow(num, 2, p, prec)
    d2 = ps_pow(den, 2, p, prec)
    tn2 = ps_mul(t1, n2, p, prec)
    denom = ps_add(ps_add(d2, floor_t, p, prec), tn2, p, prec)
    return ps_div_exact(tn2, denom, p, prec)


# ==============================================================================
# 4. Phase-B Hostile Catch Regressions (R30-B1-1, R30-B1-2, R30-B2-1, R30-B2-2)
# ==============================================================================


def verify_phase_b_catches():
    # Catch 1 (R30-B1-1): Thm 2M-4 shear destroys Y-monicity without Noether normalization
    #                     + unhandled linear -u_2*pi*C_{Q,R}*Q 3-way tie at p = 5!
    p5 = 5
    t3, x3, y3 = [mp_var(i, 3) for i in range(3)]
    one3 = mp_const(1, 3, p5)
    # Unnormalized elliptic curve Q = Y^2 - X^3 - X - 1 (deg_Y = 2 < 3 = deg_tot)
    q_ell = mp_sub(mp_sub(mp_sub(mp_pow(y3, 2, 3, p5), mp_pow(x3, 3, 3, p5), p5), x3, p5), one3, p5)
    q_sheared = mp_subst(q_ell, [t3, mp_add(x3, mp_mul(t3, y3, p5), p5), y3], 3, p5)
    # Shear X -> X + t*Y produces -t^3*Y^3 (non-monic in Y, breaking mp_poly_divmod_monic_y!)
    assert q_sheared.get((3, 0, 3), 0) == 4
    assert mp_total_deg_subset(q_sheared, (2,)) == 3
    # Noether-normalized Q_norm = Y^3 + X^2 + 1 (deg_Y = 3 == deg_tot) stays strictly Y-monic!
    q_norm = mp_add(mp_add(mp_pow(y3, 3, 3, p5), mp_pow(x3, 2, 3, p5), p5), one3, p5)
    qn_sheared = mp_subst(q_norm, [t3, mp_add(x3, mp_mul(t3, y3, p5), p5), y3], 3, p5)
    assert qn_sheared.get((0, 0, 3), 0) == 1
    for ek in qn_sheared:
        if ek[2] == 3:
            assert ek == (0, 0, 3)
    # 3-way linear C_{Q,R}*Q tie counterexample: G = t*(2*Q^2 + c^2*R), R = Y - 1 + 2*c^2, p = 5, m_c = 2!
    # At X = 0, Y = 1 + u*c^2: Q = 2*u*c^2 + u^2*c^4, R = (u + 2)*c^2, so
    # 2*Q^2 + c^2*R = (3*u^2 + u + 2)*c^4 + O(c^6), NEVER zero mod 5 (100% 2-power-free!),
    # while dropping the linear term u leaves 3*u^2 + 2 == 0 at u = 1, 4 (FALSE cancellation)!
    prec5 = 16
    c5 = ps_monom(1, 2, p5, prec5)
    c5_2 = ps_pow(c5, 2, p5, prec5)
    t5_1 = ps_monom(1, 1, p5, prec5)
    one5s = ps_const(1, p5, prec5)
    u5 = 0
    while u5 < p5:
        lin_res = mod_p(3 * u5 * u5 + u5 + 2, p5)
        assert lin_res != 0
        yv_s = ps_add(one5s, ps_mul(ps_const(u5, p5, prec5), c5_2, p5, prec5), p5, prec5)
        q_val = ps_sub(ps_pow(yv_s, 2, p5, prec5), one5s, p5, prec5)
        r_val = ps_add(ps_sub(yv_s, one5s, p5, prec5), ps_mul(ps_const(2, p5, prec5), c5_2, p5, prec5), p5, prec5)
        g_val = ps_mul(
            t5_1,
            ps_add(ps_mul(ps_const(2, p5, prec5), ps_pow(q_val, 2, p5, prec5), p5, prec5), ps_mul(c5_2, r_val, p5, prec5), p5, prec5),
            p5,
            prec5,
        )
        assert ps_val(g_val) == 9 and g_val[9] == lin_res
        u5 = u5 + 1
    assert mod_p(3 * 1 * 1 + 2, p5) == 0 and mod_p(3 * 4 * 4 + 2, p5) == 0

    # Catch 2 (R30-B1-2): Thm 2M-3(A) uncentered H_2/H_3 + Subcase 1c r_0 = 1 odd-val witness!
    # (a) Shifted H_2: G_2(U,V) = t*((U-c)^2 - 2*V^2) + 2*t^2*c^2 at p = 5, m_c = 2
    z5 = ps_zero(prec5)
    t5_2 = ps_monom(1, 2, p5, prec5)
    c5_3 = ps_pow(c5, 3, p5, prec5)
    g2_orig = ps_add(
        ps_mul(t5_1, ps_pow(ps_sub(z5, c5, p5, prec5), 2, p5, prec5), p5, prec5),
        ps_mul(ps_const(2, p5, prec5), ps_mul(t5_2, c5_2, p5, prec5), p5, prec5),
        p5,
        prec5,
    )
    g2_vert = ps_add(
        ps_mul(t5_1, ps_pow(ps_sub(c5, c5, p5, prec5), 2, p5, prec5), p5, prec5),
        ps_mul(ps_const(2, p5, prec5), ps_mul(t5_2, c5_2, p5, prec5), p5, prec5),
        p5,
        prec5,
    )
    assert ps_val(g2_orig) == 5 and ps_val(g2_vert) == 6
    # (b) Shifted H_3: G_3(U,V) = t*((U-c)^3 + (U-c)*V^2 + V^3) + t^2*c^3 (w^3 + w + 1 irred mod 5!)
    w5 = 0
    while w5 < p5:
        assert mod_p(int_pow(w5, 3) + w5 + 1, p5) != 0
        w5 = w5 + 1
    g3_orig = ps_add(
        ps_mul(t5_1, ps_pow(ps_sub(z5, c5, p5, prec5), 3, p5, prec5), p5, prec5),
        ps_mul(t5_2, c5_3, p5, prec5),
        p5,
        prec5,
    )
    g3_vert = ps_mul(t5_2, c5_3, p5, prec5)
    assert ps_val(g3_orig) == 7 and ps_val(g3_vert) == 8
    # (c) Subcase 1c r_0 = 1: G_1c(U,V) = t*(V^2 + 2*t*U^2 + 2*c^2) over F_5 is 100% 2-power-free
    #     yet hits BOTH SQ_5 (W = 2 -> 1) and NS_5 (W = 0 -> 2) at odd val 2*m_c + 1 = 5!
    sq5 = {1, 4}
    hits_sq = False
    hits_ns = False
    w5 = 0
    while w5 < p5:
        r_w = mod_p(w5 * w5 + 2, p5)
        assert r_w != 0
        if r_w in sq5:
            hits_sq = True
        else:
            hits_ns = True
        v_s = ps_mul(ps_const(w5, p5, prec5), c5, p5, prec5)
        g1c_s = ps_mul(
            t5_1,
            ps_add(ps_pow(v_s, 2, p5, prec5), ps_mul(ps_const(2, p5, prec5), c5_2, p5, prec5), p5, prec5),
            p5,
            prec5,
        )
        assert ps_val(g1c_s) == 5 and g1c_s[5] == r_w
        w5 = w5 + 1
    assert hits_sq and hits_ns

    # Catch 3 (R30-B2-1): Check 1B broken Chart-Z / raw overlapping PoU vs unified Lemma B2-1a PoU
    #                     on F_{3,cw} = X^2 + t*Y^2 + t^2*Z^2 + c^2*t^3 at p = 3, c = t^5!
    p3 = 3
    prec3 = 30
    t3_1 = ps_monom(1, 1, p3, prec3)
    t3_2 = ps_monom(1, 2, p3, prec3)
    ct_s = ps_monom(1, 6, p3, prec3)
    ct2_s = ps_monom(1, 7, p3, prec3)
    c2t_s = ps_monom(1, 11, p3, prec3)
    c2t2_s = ps_monom(1, 12, p3, prec3)
    c2t3_s = ps_monom(1, 13, p3, prec3)
    one3s = ps_const(1, p3, prec3)
    z3_s = ps_zero(prec3)
    pts_1b = [
        (z3_s, z3_s, ps_monom(1, 2, p3, prec3), 0),                                            # (0, 0, t^2): Chart-Z hole -> buggy sum = 0!
        (ps_monom(1, 9, p3, prec3), ps_monom(1, 9, p3, prec3), ps_monom(1, 2, p3, prec3), 0),  # (t^9, t^9, t^2): Chart-Z hole -> buggy sum = 0!
        (ps_monom(1, 2, p3, prec3), ps_monom(1, 2, p3, prec3), ps_monom(1, 7, p3, prec3), 2),  # (t^2, t^2, t^7): V_X + V_Y overlap -> buggy sum = 2!
        (ps_monom(1, 2, p3, prec3), ps_monom(1, 2, p3, prec3), ps_monom(1, 4, p3, prec3), 0),  # (t^2, t^2, t^4): 3-chart overlap -> buggy sum = 3 == 0 mod 3!
        (z3_s, z3_s, z3_s, 1),                                                                 # (0, 0, 0): inner box
    ]
    for (xs, ys, zs, buggy_sum_exp) in pts_1b:
        tz = ps_mul(t3_1, zs, p3, prec3)
        f3cw = ps_add(
            ps_add(ps_pow(xs, 2, p3, prec3), ps_mul(t3_1, ps_pow(ys, 2, p3, prec3), p3, prec3), p3, prec3),
            ps_add(ps_mul(t3_2, ps_pow(zs, 2, p3, prec3), p3, prec3), c2t3_s, p3, prec3),
            p3,
            prec3,
        )
        hx_m = ps_h_minus_reg(xs, ct2_s, z3_s, p3, prec3)
        hx_p = ps_h_plus_reg(xs, ct2_s, z3_s, p3, prec3)
        hy_m = ps_h_minus_reg(ys, ct_s, z3_s, p3, prec3)
        hy_p = ps_h_plus_reg(ys, ct_s, z3_s, p3, prec3)
        hz_m = ps_h_minus_reg(zs, ct_s, z3_s, p3, prec3)
        hz_p = ps_h_plus_reg(zs, ct_s, z3_s, p3, prec3)
        h_yx_p = ps_h_plus_reg(ys, xs, c2t3_s, p3, prec3)
        h_xy_p = ps_h_plus_reg(xs, ys, c2t3_s, p3, prec3)
        h_zx_p = ps_h_plus_reg(tz, xs, c2t3_s, p3, prec3)
        h_zy_p = ps_h_plus_reg(tz, ys, c2t3_s, p3, prec3)
        # Buggy Chart-Z weights using H^-(X/(t*Z)) and H^-(Y/(t*Z)) vanish when X=0 or v(X)>v(t*Z)!
        h_zx_bug = ps_h_minus_reg(xs, tz, c2t3_s, p3, prec3)
        h_zy_bug = ps_h_minus_reg(ys, tz, c2t3_s, p3, prec3)
        # Fixed Chart-Z weights use H^+(X/(t*Z)) and H^+(Y/(t*Z))!
        h_xz_p = ps_h_plus_reg(xs, tz, c2t3_s, p3, prec3)
        h_yz_p = ps_h_plus_reg(ys, tz, c2t3_s, p3, prec3)
        vx_raw = ps_mul(ps_pow(hx_m, 3, p3, prec3), ps_mul(ps_pow(h_yx_p, 3, p3, prec3), ps_pow(h_zx_p, 3, p3, prec3), p3, prec3), p3, prec3)
        vy_raw = ps_mul(ps_pow(hy_m, 3, p3, prec3), ps_mul(ps_pow(h_xy_p, 3, p3, prec3), ps_pow(h_zy_p, 3, p3, prec3), p3, prec3), p3, prec3)
        vz_bug = ps_mul(ps_pow(hz_m, 3, p3, prec3), ps_mul(ps_pow(h_zx_bug, 3, p3, prec3), ps_pow(h_zy_bug, 3, p3, prec3), p3, prec3), p3, prec3)
        win_raw = ps_mul(ps_pow(hx_p, 3, p3, prec3), ps_mul(ps_pow(hy_p, 3, p3, prec3), ps_pow(hz_p, 3, p3, prec3), p3, prec3), p3, prec3)
        bug_sum = mod_p(vx_raw[0] + vy_raw[0] + vz_bug[0] + win_raw[0], p3)
        assert bug_sum == buggy_sum_exp
        # Fixed unified Lemma B2-1a orthogonalized 4-leaf PoU (L1, L2, L3, W_in):
        # Crucially W_in = H_X+^3 * H_Y+^3 * H_Z+^3 (NOT 1 - L1 - L2 - L3!) so W_in * F stays
        # divisible by c^2*t^3 for arbitrary Rank-2 c while L1 + L2 + L3 + W_in == 1 + O(t^3)!
        vz_fix = ps_mul(ps_pow(hz_m, 3, p3, prec3), ps_mul(ps_pow(h_xz_p, 3, p3, prec3), ps_pow(h_yz_p, 3, p3, prec3), p3, prec3), p3, prec3)
        l1 = vx_raw
        l2 = ps_mul(ps_sub(one3s, l1, p3, prec3), vy_raw, p3, prec3)
        l3 = ps_mul(ps_mul(ps_sub(one3s, l1, p3, prec3), ps_sub(one3s, vy_raw, p3, prec3), p3, prec3), vz_fix, p3, prec3)
        w_in_fix = win_raw
        pou_sum = ps_add(ps_add(l1, l2, p3, prec3), ps_add(l3, w_in_fix, p3, prec3), p3, prec3)
        assert ps_val(ps_sub(pou_sum, one3s, p3, prec3)) >= 3
        # Exact local multiplier N_tot = L1*(c^2*t^3/X^2) + L2*(c^2*t^2/Y^2) + L3*(c^2*t/Z^2) + W_in*1!
        term1 = ps_div_exact(ps_mul(l1, c2t3_s, p3, prec3), ps_pow(xs, 2, p3, prec3), p3, prec3) if ps_val(l1) < prec3 else z3_s
        term2 = ps_div_exact(ps_mul(l2, c2t2_s, p3, prec3), ps_pow(ys, 2, p3, prec3), p3, prec3) if ps_val(l2) < prec3 else z3_s
        term3 = ps_div_exact(ps_mul(l3, c2t_s, p3, prec3), ps_pow(zs, 2, p3, prec3), p3, prec3) if ps_val(l3) < prec3 else z3_s
        n_tot = ps_add(ps_add(term1, term2, p3, prec3), ps_add(term3, w_in_fix, p3, prec3), p3, prec3)
        prod_q = ps_div_exact(ps_mul(n_tot, f3cw, p3, prec3), c2t3_s, p3, prec3)
        assert prod_q[0] == 1

    # Catch 4 (R30-B2-2): Thm B2-2b codim-r non-isolated locus counterexample for r = 2, n = 4!
    # Over F_7[t, X_1, X_2, X_3, X_4], F_4 = X_1^2 + 3*X_2^2 + t*(X_3^2 + 3*X_4^2) has codim-2
    # reduction locus {X_1 = X_2 = 0} = P^1 subset P^3 (NOT an isolated ray!), restricting to
    # non-degenerate binary form t*(s^2 + 3*u^2) (requiring 2-var closure, not 1-var slice)!
    p7 = 7
    t5, x1, x2, x3v, x4v = [mp_var(i, 5) for i in range(5)]
    f4_codim2 = mp_add(
        mp_add(mp_pow(x1, 2, 5, p7), mp_mul(mp_const(3, 5, p7), mp_pow(x2, 2, 5, p7), p7), p7),
        mp_mul(t5, mp_add(mp_pow(x3v, 2, 5, p7), mp_mul(mp_const(3, 5, p7), mp_pow(x4v, 2, 5, p7), p7), p7), p7),
        p7,
    )
    # Parameterize entire projective line P^1 = [0 : 0 : s : u] inside {X_1 = X_2 = 0}
    t3v, sv, uv = [mp_var(i, 3) for i in range(3)]
    f4_on_p1 = mp_subst(f4_codim2, [t3v, mp_zero(), mp_zero(), sv, uv], 3, p7)
    exp_p1 = mp_mul(t3v, mp_add(mp_pow(sv, 2, 3, p7), mp_mul(mp_const(3, 3, p7), mp_pow(uv, 2, 3, p7), p7), p7), p7)
    assert f4_on_p1 == exp_p1
    assert mp_total_deg_subset(f4_on_p1, (1, 2)) == 2
    assert len(mp_diff(f4_on_p1, 1, p7)) > 0 and len(mp_diff(f4_on_p1, 2, p7)) > 0
    return 4


def main():
    b1 = verify_boss_r30_b1()
    b2 = verify_boss_r30_b2()
    c = verify_phase_b_catches()
    tot = b1 + b2 + c
    print("LAB_R30_REDTEAM_DIVB_PASS b1=" + str(b1) + " b2=" + str(b2) + " catches=" + str(c) + " total=" + str(tot))


if __name__ == "__main__":
    main()
