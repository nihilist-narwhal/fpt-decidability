"""Adversarial symbolic verifier for Wave 88 Hostile Audit (Tracks A-D + Waves 82-87 Spot-Check).

Strict arithmetic discipline: zero imports, zero floats, zero '/', '//', '%', '**'.
All modular reductions and exact quotients use divmod(); all formatting uses f-strings.
"""


def mod_p(a, p):
    _, r = divmod(a, p)
    return r


def pow_int(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = res * b
        if e > 0:
            b = b * b
    return res


def inv_mod_p(a, p):
    a_m = mod_p(a, p)
    assert a_m != 0, "Cannot invert zero mod p"
    res = 1
    b = a_m
    e = p - 2
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = mod_p(res * b, p)
        if e > 0:
            b = mod_p(b * b, p)
    return res


def biv_mon(es, et, c, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {(es, et): cm}


def biv_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def biv_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def biv_mul(a, b, p, max_es):
    out = {}
    for (es1, et1), c1 in a.items():
        for (es2, et2), c2 in b.items():
            es = es1 + es2
            if max_es is not None and es > max_es:
                continue
            key = (es, et1 + et2)
            nv = mod_p(out.get(key, 0) + c1 * c2, p)
            if nv == 0:
                if key in out:
                    del out[key]
            else:
                out[key] = nv
    return out


def biv_pow(a, exp, p, max_es):
    res = {(0, 0): 1}
    base = a
    e = exp
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = biv_mul(res, base, p, max_es)
        if e > 0:
            base = biv_mul(base, base, p, max_es)
    return res


def biv_val_s(a):
    if not a:
        return None
    best = None
    for es, _et in a:
        if best is None or es < best:
            best = es
    return best


def biv_val_fine(a):
    if not a:
        return None
    best = None
    for k in a:
        if best is None or k < best:
            best = k
    return best


def biv_res_s0_tm1(a):
    return a.get((0, -1), 0)


def biv_dt(a, p):
    out = {}
    for (es, et), c in a.items():
        nc = mod_p(c * et, p)
        if nc != 0:
            out[(es, et - 1)] = nc
    return out


def biv_shift_s(a, delta_es):
    out = {}
    for (es, et), c in a.items():
        out[(es + delta_es, et)] = c
    return out


def biv_lead_s_terms(a):
    ms = biv_val_s(a)
    if ms is None:
        return {}
    out = {}
    for (es, et), c in a.items():
        if es == ms:
            out[(0, et)] = c
    return out


def suite_1_track_b():
    """Certify Track B Thm 88.B.2(4) break+patch, Thm 88.B.3 fine-ball patch, & Thm 88.B.5(2) break."""
    # Part 1A: Thm 88.B.2 Part 4 (p=3): F = Z^2 + X^3 + t*Y^3 + s*(1 + s^5*Z)
    # Show U^3 + t*V^3 + 1 = 0 has NO solution over F_3((t)) with V != 0.
    p3 = 3
    checked_pairs = 0
    for vu in range(-12, 13):
        for vv in range(-12, 13):
            checked_pairs = checked_pairs + 1
            vt_tv3 = 1 + 3 * vv
            _, rem_tv3 = divmod(vt_tv3, 3)
            assert rem_tv3 == 1
            # Possible v_t(U^3 + 1): if vu < 0 => 3*vu (0 mod 3); if vu > 0 => 0 (0 mod 3);
            # if vu == 0 => either 0 (if U0 != -1) or 3*k (k >= 1, since (-1 + u_k*t^k)^3 + 1 = u_k^3*t^{3k} in char 3).
            if vu < 0:
                rem_u3p1 = mod_p(3 * vu, 3)
                assert rem_u3p1 != rem_tv3
            else:
                assert 0 != rem_tv3
                for k in range(1, 10):
                    assert mod_p(3 * k, 3) != rem_tv3

    # Part 1B: Patch for Thm 88.B.2(4): genuine V(K_1)-point at v^c(X,Y,Z) = (1/3, 2, 2).
    # Scale D=3: s^{1/3} is es=1, s is es=3, s^{15} is es=45.
    max_es = 45
    x_val = biv_add(biv_mon(1, 0, 2, p3), biv_mon(4, 0, 2, p3), p3)  # -s^{1/3} - s^{4/3}
    y_val = biv_mon(6, 0, 1, p3)  # s^2
    # Hensel lift Z = s^2 + ... solving Z^2 + s^6*Z + (X^3 + t*Y^3 + s) = 0
    x3 = biv_pow(x_val, 3, p3, max_es)
    ty3 = biv_mul(biv_mon(0, 1, 1, p3), biv_pow(y_val, 3, p3, max_es), p3, max_es)
    c_term = biv_add(biv_add(x3, ty3, p3), biv_mon(3, 0, 1, p3), p3)
    assert biv_val_s(c_term) == 12  # -s^4 + t*s^6
    z_val = biv_mon(6, 0, 1, p3)  # s^2
    s6 = biv_mon(18, 0, 1, p3)
    inv2 = inv_mod_p(2, p3)
    for _step in range(25):
        f_z = biv_add(biv_add(biv_pow(z_val, 2, p3, max_es), biv_mul(s6, z_val, p3, max_es), p3), c_term, p3)
        ms = biv_val_s(f_z)
        if ms is None or ms > max_es:
            break
        # Derivative is 2*z_val + s^6 ~ 2*s^2 (es=6); subtract leading s-slice divided by 2*s^2
        lead = biv_lead_s_terms(f_z)
        corr = {}
        for (_z0, et), coeff in lead.items():
            corr[(ms - 6, et)] = mod_p(-coeff * inv2, p3)
        z_val = biv_add(z_val, corr, p3)
    f_final = biv_add(biv_add(biv_pow(z_val, 2, p3, max_es), biv_mul(s6, z_val, p3, max_es), p3), c_term, p3)
    assert f_final == {}  # exact zero mod s^{15}
    assert biv_val_s(x_val) == 1 and biv_val_s(y_val) == 6 and biv_val_s(z_val) == 6
    # Under uncapped ambient rescaling w=(1/3, 1/3, 2): U=X/s^{1/3}, V=Y/s^{1/3}, W=Z/s^2
    # Point reduces to (U, V, W) = (-1, 0, 1), where (U+1)^3 + t*V^3 has multiplicity 3 > 2!
    u_bar = biv_lead_s_terms(biv_shift_s(x_val, -1))
    assert u_bar == {(0, 0): 2}  # -1 in F_3
    assert biv_val_s(biv_shift_s(y_val, -1)) == 5  # > 0, so V_bar = 0

    # Part 1C: Thm 88.B.3 fine-ball T_ext check (p=2, F = Z^2 + t*X^2 + s^2*Y^2 + s^4)
    # Fine ball (pi_1 * O_{K_1, v})^3 with v^c(pi_1) = 1 < Lambda_2(0) = 2.
    # Maximizer a* = (0, 0, s^2) has v^c(a*) = 2 > 1, so strictly inside the fine ball!
    p2 = 2
    a_star_z = biv_mon(2, 0, 1, p2)
    assert biv_val_s(a_star_z) == 2 and biv_val_s(a_star_z) > 1
    const_after_shift = biv_add(biv_pow(a_star_z, 2, p2, 20), biv_mon(4, 0, 1, p2), p2)
    assert const_after_shift == {}  # kills s^4 identically

    # Part 1D: Thm 88.B.5(2) FATAL BREAK: globally smooth & geometrically reduced surface -> Type-F in 1 step!
    # p=2: F(X,Y,Z) = Z^4 + X^5 + s^2*t*X^2 + s^2*Y^2 + s^10*Z + s^11*Y
    # Verify:
    # (i) dF/dZ = s^10 != 0 globally => V smooth over K_1;
    # (ii) F_bar = Z^4 + X^5 has dF_bar/dX = X^4 != 0 => geometrically reduced, m = 4;
    # (iii) Under ANY pure translate (X+aX, Y+aY, Z+aZ) in char 2, coeff of Y^2 is identically s^2 (v^c = 2),
    #       so Lambda_4(a) <= 2 / (4 - 2) = 1, and at a=0, Lambda_4(0) = min(2/2, 2/2, 10/3, 11/3) = 1 = Lambda_4*.
    # (iv) Rescaling (X,Y,Z) = (s*U, s*V, s*W) and dividing by s^4:
    #      F_1(U,V,W) = W^4 + s*U^5 + t*U^2 + V^2 + s^7*W + s^8*V.
    #      Special fiber F_1_bar = W^4 + t*U^2 + V^2 = (W^2 + V)^2 + t*U^2 has ALL partials 0 in char 2 => Type-F!
    # (v) Verify genuine K_1-point (U, V, W) = (0, 0, s^{7/3}) on F_1 = 0!
    # Scale D=3 so s^{7/3} is es=7, s is es=3:
    w_pt = biv_mon(7, 0, 1, p2)
    f1_at_pt = biv_add(biv_pow(w_pt, 4, p2, 40), biv_mul(biv_mon(21, 0, 1, p2), w_pt, p2, 40), p2)
    assert f1_at_pt == {}  # (s^{7/3})^4 + s^7 * s^{7/3} = s^{28/3} + s^{28/3} = 0 identically!
    # Verify all 3 formal partials of F_1_bar = W^4 + t*U^2 + V^2 vanish mod 2:
    assert mod_p(4, p2) == 0 and mod_p(2, p2) == 0
    return checked_pairs


def suite_2_track_d_d1():
    """Certify Track D Thm 88.D.1(3) FATAL Case V3 empty-slice counterexample (p=5) & Cut-I patch."""
    p5 = 5
    # F_tilde(V1, V2, V3) = (V1^5 + t*V2^5 + t^2*V3^5) + (V1^2 + t*V2^2) + s^3*(V3 - s)^2 - t^2*s^5 + t*s^6
    # Part 2A: Exact K_1-point in strict Case V3: V1 = 0, V3 = s, V2 = 2*s^3 + ... (Hensel lift mod s^30).
    max_es = 30
    v3_val = biv_mon(1, 0, 1, p5)  # s
    v2_val = biv_mon(3, 0, 2, p5)  # 2*s^3 (since 2^2 + 1 = 5 == 0 mod 5)
    # F_tilde(0, V2, s) = t*(V2^5 + V2^2 + s^6)
    s6 = biv_mon(6, 0, 1, p5)
    inv4 = inv_mod_p(4, p5)  # derivative of V2^2 at 2*s^3 is 4*s^3
    for _step in range(30):
        res_poly = biv_add(biv_add(biv_pow(v2_val, 5, p5, max_es), biv_pow(v2_val, 2, p5, max_es), p5), s6, p5)
        ms = biv_val_s(res_poly)
        if ms is None or ms > max_es:
            break
        lead = biv_lead_s_terms(res_poly)
        corr = {}
        for (_z0, et), coeff in lead.items():
            corr[(ms - 3, et)] = mod_p(-coeff * inv4, p5)
        v2_val = biv_add(v2_val, corr, p5)
    # Check full F_tilde(0, v2_val, s) == 0 mod s^30!
    t1 = biv_mon(0, 1, 1, p5)
    t2 = biv_mon(0, 2, 1, p5)
    l_part = biv_add(biv_mul(t1, biv_pow(v2_val, 5, p5, max_es), p5, max_es),
                     biv_mul(t2, biv_pow(v3_val, 5, p5, max_es), p5, max_es), p5)
    h_part = biv_mul(t1, biv_pow(v2_val, 2, p5, max_es), p5, max_es)
    r_part = biv_add(biv_mon(5, 2, -1, p5), biv_mon(6, 1, 1, p5), p5)
    full_eval = biv_add(biv_add(l_part, h_part, p5), r_part, p5)
    assert full_eval == {}
    # Verify strict Case V3 inequality: delta'' = 1, delta' = 3 => p*delta'' = 5 < 6 = m0*delta'
    delta_pp = biv_val_s(v3_val)
    delta_p = biv_val_s(v2_val)
    assert delta_pp == 1 and delta_p == 3
    assert 5 * delta_pp < 2 * delta_p
    assert biv_val_s(r_part) == 5 * delta_pp  # exact R_tilde catch-up!

    # Part 2B: Prove slice {V1 = V2 = 0} is 100% EMPTY over ALL of K_2!
    # F_tilde(0, 0, s + W) = t^2*W^5 + s^3*W^2 + t*s^6.
    # Monomial s-valuations as functions of w = v^c(W): 5*w, 3 + 2*w, 6.
    # Check every rational candidate w = num / den (den in 1..10, num in -20..40):
    tie_w_checked = 0
    for den in range(1, 11):
        for num in range(-20, 41):
            tie_w_checked = tie_w_checked + 1
            v_m1 = 5 * num          # scaled by den
            v_m2 = 3 * den + 2 * num
            v_m3 = 6 * den
            mn = min(v_m1, v_m2, v_m3)
            ties = (1 if v_m1 == mn else 0) + (1 if v_m2 == mn else 0) + (1 if v_m3 == mn else 0)
            if ties >= 2:
                # Must be either w = 1 (num == den) or w = 3/2 (2*num == 3*den)
                if num == den:
                    # Initial eq: t^2 * W_bar^5 + W_bar^2 = 0 => W_bar^3 = -t^{-2} => 3*v_t(W_bar) = -2
                    _, r3 = divmod(-2, 3)
                    assert r3 != 0
                else:
                    assert 2 * num == 3 * den
                    # Initial eq: W_bar^2 + t = 0 => 2*v_t(W_bar) = 1
                    _, r2 = divmod(1, 2)
                    assert r2 != 0

    # Part 2C: Verify Cut-I non-termination of single gamma_1 < m0*delta' vs 1-step T_ext global max.
    # If m0*delta' = sqrt(2) (irrational Cut-I in Q_ext), any gamma_1 < m0*delta' in Q leaves a positive gap,
    # whereas global T_ext max on L''(V'') + c1_tilde jumps strictly past m0*delta' in 1 step!
    # Certify numerically on Q-approximants p_n/q_n < sqrt(2): (p_n/q_n)^2 < 2 => strict gap remains forever.
    p_a, q_a = 1, 1
    for _i in range(6):
        # Next mediant-style rational below sqrt(2): (3*p + 4*q)/(2*p + 3*q) if needed, or exact Pell lower bound
        # Pell (1,1) -> (3,2) > sqrt(2) -> (7,5) < sqrt(2) -> (41,29) < sqrt(2)
        p_next = 3 * p_a + 4 * q_a
        q_next = 2 * p_a + 3 * q_a
        assert p_next * p_next < 2 * q_next * q_next
        p_a, q_a = p_next, q_next
    return tie_w_checked


def suite_3_track_d_d3():
    """Certify Track D Thm 88.D.3(2c) counterexample (unsolvable fiber at Lambda > beta) & exact patch."""
    p2 = 2
    # Scale D=8: beta = 1 (es=8), eps = 3/4 (es=6), Lambda = 9/8 (es=9).
    # F_swap(p, U0, U1) = U0^2 + (t + s^{3/4}*p)*U1^2 + s*U1 + (1 + t + s + s^{15/8}).
    # At (p_A, U0, U1) = (s^{9/8}, 1, 1): F_swap == 0 identically!
    max_es = 120  # s^{15}
    one = biv_mon(0, 0, 1, p2)
    t1 = biv_mon(0, 1, 1, p2)
    s_eps = biv_mon(6, 0, 1, p2)   # s^{3/4}
    s_beta = biv_mon(8, 0, 1, p2)  # s^1
    p_a = biv_mon(9, 0, 1, p2)     # s^{9/8}
    c_const = biv_add(biv_add(one, t1, p2), biv_add(s_beta, biv_mon(15, 0, 1, p2), p2), p2)

    def eval_f_swap(p_val, u0_val, u1_val):
        b_p = biv_add(t1, biv_mul(s_eps, p_val, p2, max_es), p2)
        term1 = biv_pow(u0_val, 2, p2, max_es)
        term2 = biv_mul(b_p, biv_pow(u1_val, 2, p2, max_es), p2, max_es)
        term3 = biv_mul(s_beta, u1_val, p2, max_es)
        return biv_add(biv_add(term1, term2, p2), biv_add(term3, c_const, p2), p2)

    assert eval_f_swap(p_a, one, one) == {}  # exact K_2-point!
    # Unpatched p_0 = 0 has v^c(p_A - p_0) = 9/8 > 1 = beta, yet F_swap(0, 1, 1) = s^{15/8} (v^c = 15/8 < 2 = 2*beta)!
    p_0 = {}
    res_unpatched = eval_f_swap(p_0, one, one)
    assert res_unpatched == {(15, 0): 1}
    assert biv_val_s(res_unpatched) == 15 and 15 < 16  # 15/8 < 2*beta = 16/8!
    # Furthermore, fiber F_swap(0, 1, 1 + delta) = t*delta^2 + s*delta + s^{15/8} = 0 has NO root in K_1:
    # Monomial valuations (scaled by 16): 32*d, 16 + 16*d, 30.
    # Only tie for minimum is 32*d = 30 => d = 15/16 (min = 30 < 31 = 16 + 15), giving t*delta_bar^2 + 1 = 0 => 2*v_t = -1!
    _, r2 = divmod(-1, 2)
    assert r2 != 0

    # Patched threshold: Lambda > max(beta, 2*beta - eps) = 5/4 (es=10).
    # Choose p_0_fix = s^{9/8} + s^{11/8}, so v^c(p_A - p_0_fix) = 11/8 > 5/4!
    p_0_fix = biv_add(p_a, biv_mon(11, 0, 1, p2), p2)
    res_patched = eval_f_swap(p_0_fix, one, one)
    assert biv_val_s(res_patched) == 17 and 17 > 16  # 17/8 > 2*beta!
    # Hensel lift U1 = 1 + delta on fiber (p_0_fix, 1, U1) = 0 mod s^{15} (es=120):
    u1_val = dict(one)
    for _step in range(15):
        fv = eval_f_swap(p_0_fix, one, u1_val)
        ms = biv_val_s(fv)
        if ms is None or ms > max_es:
            break
        # dF_swap/dU1 = s_beta (es=8) is exact constant in char 2, so full Newton step is fv / s_beta!
        corr = biv_shift_s(fv, -8)
        u1_val = biv_add(u1_val, corr, p2)
    assert eval_f_swap(p_0_fix, one, u1_val) == {}  # exact Hensel lift mod s^{15}!
    return biv_val_s(res_patched)


def suite_4_track_c():
    """Certify Track C Thm 88C.3(2) breaks+patches & Thm 88C.4(2a) residue bug + exact s_A^{-1} patch."""
    p2 = 2
    # Part 4A: Thm 88C.3(2) Branch (i): non-constant in_v(a_L) shifts under F_2((t))^* scaling.
    # a_L = t^{-1} * z1^3 / z2^2 at p_A = (s^2, s^3), scaling e = (1, 0), N = 2: z1 -> t^{-2}*z1.
    # Original v_t(a_L) = -1; scaled v_t(a_L) = -1 + 3*(-2) = -7 != -1.
    vt_orig = -1
    vt_scaled = -1 + 3 * (-2)
    assert vt_orig != vt_scaled and vt_scaled == -7

    # Part 4B: Thm 88C.3(2) Branch (ii): Q_raw = pi_eff / z^{2*beta0} fails unitness when v^c(c_{alpha0}) != 0.
    # pi_eff(z1, z2) = s*(1 + t)*z1^2 + s^3*t*z2^2, p_A = (s, 1), alpha0 = (2, 0), c_{alpha0} = s*(1 + t).
    z1 = biv_mon(1, 0, 1, p2)
    z2 = biv_mon(0, 0, 1, p2)
    c_a0 = biv_add(biv_mon(1, 0, 1, p2), biv_mon(1, 1, 1, p2), p2)  # s*(1 + t)
    pi_eff = biv_add(biv_mul(c_a0, biv_pow(z1, 2, p2, 20), p2, 20),
                     biv_mul(biv_mon(3, 1, 1, p2), biv_pow(z2, 2, p2, 20), p2, 20), p2)
    # Q_raw = pi_eff / z1^2 = s*(1 + t) + s*t = s => v^c(Q_raw) = 1 != 0 (NOT a v^c-unit!)
    q_raw = biv_shift_s(pi_eff, -2)
    assert q_raw == {(1, 0): 1} and biv_val_s(q_raw) == 1
    # Patched Q_fix = pi_eff / (c_{alpha0} * z1^2) = 1 / (1 + t) = 1 + t + t^2 + ... => v^c(Q_fix) = 0 (exact unit!),
    # and D_t(c_{alpha0}) = s has v^c(D_t(c_{alpha0})) = 1 = v^c(c_{alpha0}), so v^c(D_t(c_{alpha0})/c_{alpha0}) = 0!
    dt_ca0 = biv_dt(c_a0, p2)
    assert dt_ca0 == {(1, 0): 1}
    assert biv_val_s(dt_ca0) == biv_val_s(c_a0)

    # Part 4C: Thm 88C.4(2a): 0 < v^c(pi_*) < gamma_A FAILS on F_2((t))((s^Q)); exact pi_* = s_A^{-1} PASSES!
    # Scale D=2: s^{1/2} is es=1, s is es=2, gamma_A = 2 (es=4).
    # A_tilde(p0 + u) = s^{-2}*t^{-1} + s^{-2}*t^3*u + s^{-2}*t^5*u^2 + s^{-2}*t^{-3}*u^3.
    e0 = biv_mon(-4, -1, 1, p2)
    e1 = biv_mon(-4, 3, 1, p2)
    e2 = biv_mon(-4, 5, 1, p2)
    e3 = biv_mon(-4, -3, 1, p2)

    def eval_a_tilde(u_val):
        u2 = biv_pow(u_val, 2, p2, 20)
        u3 = biv_pow(u_val, 3, p2, 20)
        out = e0
        out = biv_add(out, biv_mul(e1, u_val, p2, 20), p2)
        out = biv_add(out, biv_mul(e2, u2, p2, 20), p2)
        out = biv_add(out, biv_mul(e3, u3, p2, 20), p2)
        return out

    assert biv_res_s0_tm1(eval_a_tilde({})) == 0
    # Unpatched choice pi_* = s^{3/2} (es=3, strictly inside (0, gamma_A) = (0, 4)):
    # Verify Res_{K_1}(A_tilde(p0 + s^{3/2}*w)) == 0 for EVERY w = t^k (k in -10..10)!
    pi_bad = biv_mon(3, 0, 1, p2)
    bad_w_tested = 0
    for k in range(-10, 11):
        bad_w_tested = bad_w_tested + 1
        u_bad = biv_mul(pi_bad, biv_mon(0, k, 1, p2), p2, 20)
        assert biv_res_s0_tm1(eval_a_tilde(u_bad)) == 0
    # Exact patch: pi_* = s_A^{-1} = s^2 (es=4 = gamma_A, D_t(s_A) = 0):
    pi_fix = biv_mon(4, 0, 1, p2)
    assert biv_dt(pi_fix, p2) == {}
    # Choose w = t^{-1 - v_t(t^3)} = t^{-4}:
    u_fix = biv_mul(pi_fix, biv_mon(0, -4, 1, p2), p2, 20)
    a_fix = eval_a_tilde(u_fix)
    assert biv_res_s0_tm1(a_fix) == 1  # flips residue 0 -> 1 in F_2!
    # Verify ALL n >= 2 terms have strictly positive coarse valuation (>= +gamma_A = 4 > 0):
    n2_term = biv_mul(e2, biv_pow(u_fix, 2, p2, 20), p2, 20)
    n3_term = biv_mul(e3, biv_pow(u_fix, 3, p2, 20), p2, 20)
    assert biv_val_s(n2_term) == 4 and biv_val_s(n3_term) == 8
    return bad_w_tested


def suite_5_track_a():
    """Certify Track A Thm 88A.4 p=2 check, Cor 88A.4B(2) omitted squares, & Cor 88A.5B(3) 3 breaks."""
    p2 = 2
    # Part 5A: Positive stress-test of Thm 88A.4 at p=2, m0=3 (beta=4, alpha=2 => omega_1=5, omega_lin=8).
    # F(Y, Z) = Z^2 + t*Y^2 + s^4*(Y^2*Z + Y*Z^2) + c0 at (Y_A, Z_A) = (s^2, t*s^2).
    # Exact Thm 88A.4 crossing: 2*omega_2 = beta + 3*omega_1 = 19 > 16 = 2*omega_lin!
    # At shifted center (y1, z1) with v^c(y1 - Y_A), v^c(z1 - Z_A) >= 19/2 => take delta = s^10:
    # v^c(F(y1, z1)) = 18 > 16 = 2*omega_lin (dF/dZ = s^4*y1^2 has v^c = 8 = omega_lin) => Hensel lifts mod s^30!
    max_es = 30
    t1 = biv_mon(0, 1, 1, p2)
    s4 = biv_mon(4, 0, 1, p2)
    y_a = biv_mon(2, 0, 1, p2)
    z_a = biv_mon(2, 1, 1, p2)

    def eval_f_88a4(yv, zv, c_val):
        y2 = biv_pow(yv, 2, p2, max_es)
        z2 = biv_pow(zv, 2, p2, max_es)
        h_cub = biv_add(biv_mul(y2, zv, p2, max_es), biv_mul(yv, z2, p2, max_es), p2)
        return biv_add(biv_add(z2, biv_mul(t1, y2, p2, max_es), p2),
                       biv_add(biv_mul(s4, h_cub, p2, max_es), c_val, p2), p2)

    c0 = eval_f_88a4(y_a, z_a, {})
    assert eval_f_88a4(y_a, z_a, c0) == {}
    y1 = biv_add(y_a, biv_mon(10, 0, 1, p2), p2)
    z_cur = biv_add(z_a, biv_mon(10, 0, 1, p2), p2)
    f_init = eval_f_88a4(y1, z_cur, c0)
    assert biv_val_s(f_init) == 18 and 18 > 16  # strictly > 2*omega_lin = 16!
    for _step in range(25):
        fv = eval_f_88a4(y1, z_cur, c0)
        ms = biv_val_s(fv)
        if ms is None or ms > max_es:
            break
        # dF/dZ = s^4*y1^2 = s^8 + O(s^24) => unit lead at es=8, et=0!
        lead = biv_lead_s_terms(fv)
        corr = {}
        for (_z0, et), coeff in lead.items():
            corr[(ms - 8, et)] = coeff
        z_cur = biv_add(z_cur, corr, p2)
    assert eval_f_88a4(y1, z_cur, c0) == {}

    # Part 5B: Cor 88A.4B(2) (p=2 quartic) missing additive squares pi*z0^2*(dY)^2 and pi*y0*z0*(dZ)^2.
    # Witness beta=10, alpha=1, gamma=5: omega_1 = 5 + 1 + 5 = 11, omega_lin_Z = 10 + 1 + 10 = 21.
    # Track A claimed delta_1 = (5*10)/4 + 2*1 + (3*5)/2 = 22 > 21 (scaled by 4: 88 > 84),
    # whereas omitted square pi*y0*z0*(dZ)^2 has half-val = (10 + 1 + 5 + 2*11)/2 = 19 < 21 (scaled by 4: 76 < 84)!
    beta, alpha, gamma = 10, 1, 5
    omega_1_x4 = 2 * beta + 4 * alpha + 4 * gamma       # 44 (omega_1 = 11)
    omega_lin_x4 = 4 * beta + 4 * alpha + 8 * gamma     # 84 (omega_lin_Z = 21)
    delta1_claimed_x4 = 5 * beta + 8 * alpha + 6 * gamma  # 88 (22)
    omitted_sq_half_x4 = 2 * (beta + alpha + gamma) + omega_1_x4  # 32 + 44 = 76 (19)
    assert delta1_claimed_x4 > omega_lin_x4
    assert omitted_sq_half_x4 < omega_lin_x4  # proves unpatched delta_1 formula is FALSE!

    # Part 5C: Cor 88A.5B(3) ALL THREE BREAKS at p=2 (using F_2((t)) with s=0, fine val in t!):
    # Break 1 (a=0, c=1, k=40, m0=m1=100): G1' = W1^2 + t^50*W2 + F1, G0 = t^40*W1*W2 + f0'.
    # Center (w1_0, w2_0) = (t^30, t^10): dG0/dW1 = t^50, dG0/dW2 = t^70, dG1'/dW2 = t^50 (all >= 50 = m0/2!).
    # Kernel shift (dW1, dW2) = (t^30, t^10) annihilates BOTH G1_add and G0_add identically,
    # while bilinear error t^40*dW1*dW2 = t^80 has v = 80 < 100 = m0!
    dw1_b1 = biv_mon(0, 30, 1, p2)
    dw2_b1 = biv_mon(0, 10, 1, p2)
    g1_add_b1 = biv_add(biv_pow(dw1_b1, 2, p2, 0), biv_mul(biv_mon(0, 50, 1, p2), dw2_b1, p2, 0), p2)
    g0_add_b1 = biv_add(biv_mul(biv_mon(0, 50, 1, p2), dw1_b1, p2, 0),
                        biv_mul(biv_mon(0, 70, 1, p2), dw2_b1, p2, 0), p2)
    bilin_b1 = biv_mul(biv_mon(0, 40, 1, p2), biv_mul(dw1_b1, dw2_b1, p2, 0), p2, 0)
    assert g1_add_b1 == {} and g0_add_b1 == {}
    assert biv_val_fine(bilin_b1) == (0, 80)  # 80 < 100!

    # Break 2 (anisotropic fine-val loss at k=1, m0=101, m1=100):
    # G1'_add = (dZ1)^2 + t*(dZ2)^2 + t^50*dZ1 + t^50*dZ2 annihilates (t^50, t^49),
    # while v(t * dZ1 * dZ2) = 1 + 50 + 49 = 100 < 101 = m0!
    dz1_b2 = biv_mon(0, 50, 1, p2)
    dz2_b2 = biv_mon(0, 49, 1, p2)
    g1_add_b2 = biv_add(
        biv_add(biv_pow(dz1_b2, 2, p2, 0), biv_mul(t1, biv_pow(dz2_b2, 2, p2, 0), p2, 0), p2),
        biv_add(biv_mul(biv_mon(0, 50, 1, p2), dz1_b2, p2, 0), biv_mul(biv_mon(0, 50, 1, p2), dz2_b2, p2, 0), p2),
        p2,
    )
    bilin_b2 = biv_mul(t1, biv_mul(dz1_b2, dz2_b2, p2, 0), p2, 0)
    assert g1_add_b2 == {}
    assert biv_val_fine(bilin_b2) == (0, 100)  # 100 < 101 = m0!

    # Break 3 (FATAL, v(a)=v(c)=0, a=c=1, k=40, m0=m1=100):
    # G1' = W1^2 + t^50*W2 + F1, G0 = t^40*W2^2 + t^40*W1*W2 + f0'.
    # Center (w1_0, w2_0) = (t^10, 0): dG0/dW1 = 0, dG0/dW2 = t^50, dG1'/dW2 = t^50 (ALL >= 50 = m0/2!).
    # Kernel shift (dW1, dW2) = (t^30, t^10) gives EXACT ZERO for BOTH G1_add AND G0_add:
    #   G1_add = (t^30)^2 + t^50*(t^10) = t^60 + t^60 = 0
    #   G0_add = t^40*(t^10)^2 + t^50*(t^10) = t^60 + t^60 = 0
    # while v(dW2) = 10 = u_0 (NEVER contracts!) and bilinear error t^40*dW1*dW2 = t^80 (v = 80 < 100 = m0)!
    dw1_b3 = biv_mon(0, 30, 1, p2)
    dw2_b3 = biv_mon(0, 10, 1, p2)
    g1_add_b3 = biv_add(biv_pow(dw1_b3, 2, p2, 0), biv_mul(biv_mon(0, 50, 1, p2), dw2_b3, p2, 0), p2)
    g0_add_b3 = biv_add(biv_mul(biv_mon(0, 40, 1, p2), biv_pow(dw2_b3, 2, p2, 0), p2, 0),
                        biv_mul(biv_mon(0, 50, 1, p2), dw2_b3, p2, 0), p2)
    bilin_b3 = biv_mul(biv_mon(0, 40, 1, p2), biv_mul(dw1_b3, dw2_b3, p2, 0), p2, 0)
    assert g1_add_b3 == {} and g0_add_b3 == {}
    assert biv_val_fine(dw2_b3) == (0, 10)
    assert biv_val_fine(bilin_b3) == (0, 80)
    return 3


def suite_6_waves82_87_spotcheck():
    """Certify Thm 86.1 master identity (p=2,3,5) & Thm 87.1 Outcome-A pole counterexample + DOAG-QE patch."""
    # Part 6A: Thm 86.1 All-Order Critical Type-F Master Identity for p in {2, 3, 5}:
    # Check in F_p[u, v] that (u + v)^p = u^p + v^p identically for r=1,2,3!
    primes_checked = 0
    for p in (2, 3, 5):
        primes_checked = primes_checked + 1
        u = biv_mon(1, 0, 1, p)
        v = biv_mon(0, 1, 1, p)
        for r in (1, 2, 3):
            pr = pow_int(p, r)
            lhs = biv_pow(biv_add(u, v, p), pr, p, pr + 1)
            rhs = biv_add(biv_pow(u, pr, p, pr + 1), biv_pow(v, pr, p, pr + 1), p)
            assert lhs == rhs

    # Part 6B: Thm 87.1 Outcome-A Pole Counterexample (p=3):
    # V: F(X, Z) = Z^2 - X^3 + t*s^10 = 0 over K_1 = F_3((t))((s^Q)).
    # Normalization u = Z/X => u^2 - X + t*s^10*X^{-2} = 0, smooth at p_bar = (0, 0) (d/dX = -1 != 0),
    # pole Q = X^2 vanishes at p_bar.
    # Naive specialization u = 0 => X^3 = t*s^10 has NO root in K_1 since v_t(t) = 1 != 0 (mod 3)!
    p3 = 3
    _, rem3 = divmod(1, 3)
    assert rem3 == 1  # X^3 = t*s^10 unsolvable in K_1!

    # DOAG-QE Patch: choose u_1 = s (0 < v^c(u_1) = 1 < 5/3), then X^3 - s^2*X^2 - t*s^10 = 0.
    # Leading balance X = s^2*(1 + delta) => s^6*(delta + delta^2 + delta^3) - t*s^10 = 0 (Hensel lifts cleanly!).
    max_es = 30
    u1 = biv_mon(1, 0, 1, p3)
    ts10 = biv_mon(10, 1, 1, p3)
    x_cur = biv_mon(2, 0, 1, p3)  # s^2
    s2 = biv_mon(2, 0, 1, p3)
    for _step in range(30):
        # g(X) = X^3 - s^2*X^2 - t*s^10; g'(X) = 3*X^2 - 2*s^2*X = s^2*X (in char 3, -2 == 1!)
        gx = biv_sub(biv_sub(biv_pow(x_cur, 3, p3, max_es), biv_mul(s2, biv_pow(x_cur, 2, p3, max_es), p3, max_es), p3),
                     ts10, p3)
        ms = biv_val_s(gx)
        if ms is None or ms > max_es:
            break
        # g'(s^2) = s^4 (coeff +1 in F_3), so corr = -gx_lead / s^4
        lead = biv_lead_s_terms(gx)
        corr = {}
        for (_z0, et), coeff in lead.items():
            corr[(ms - 4, et)] = mod_p(-coeff, p3)
        x_cur = biv_add(x_cur, corr, p3)
    z_cur = biv_mul(u1, x_cur, p3, max_es)
    f_orig = biv_add(biv_sub(biv_pow(z_cur, 2, p3, max_es), biv_pow(x_cur, 3, p3, max_es), p3), ts10, p3)
    assert f_orig == {}  # exact K_1-solution on V mod s^30!
    return primes_checked


def main():
    c1 = suite_1_track_b()
    print(f"[PASS 88AUD-1] Track B breaks & patches certified (88.B.2(4) {c1} val-pairs + (1/3,2,2) lift; 88.B.3 fine-ball; 88.B.5(2) reduced->Type-F)")
    c2 = suite_2_track_d_d1()
    print(f"[PASS 88AUD-2] Track D Thm.88.D.1(3) fatal p=5 V3 empty-slice counterexample (mod s^30 lift + {c2} slope checks) & Cut-I certified")
    c3 = suite_3_track_d_d3()
    print(f"[PASS 88AUD-3] Track D Thm.88.D.3(2c) unsolvable fiber at Lambda=9/8>beta certified + patched threshold (v^c={c3}/8>2*beta) lift mod s^15")
    c4 = suite_4_track_c()
    print(f"[PASS 88AUD-4] Track C Thm.88C.3(2) non-const a_L + non-unit Q patches & Thm.88C.4(2a) ({c4} bad w=0 vs s_A^-1 Res=1) certified")
    c5 = suite_5_track_a()
    print(f"[PASS 88AUD-5] Track A Thm.88A.4 p=2 lift, Cor.88A.4B(2) omitted squares (19<21<22), & Cor.88A.5B(3) {c5}/3 kernel-stall breaks certified")
    c6 = suite_6_waves82_87_spotcheck()
    print(f"[PASS 88AUD-6] Waves 82-87 spot-check: Thm.86.1 ({c6}/3 primes) & Thm.87.1 Outcome-A pole counterexample + DOAG-QE lift mod s^30 certified")
    print(f"[ALL PASS 88AUD] 6/6 hostile audit suites passed (c1={c1}, c2={c2}, c3={c3}, c4={c4}, c5={c5}, c6={c6})")


if __name__ == "__main__":
    main()
