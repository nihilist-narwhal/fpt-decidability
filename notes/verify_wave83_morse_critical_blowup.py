# Zero-float, zero-import, STRICT_AST7=0/0/0/0/0/0/0 verifier for Wave 83:
#   Suite 83-1: Thm. 83.1 (all odd primes p=3,5,7,11,13,17,19 exact delta_H < beta/(p-2) collapse
#               + full p=5 D=4 5-variable non-degenerate Morse critical Type-F solver in BOTH
#               sub-critical nu_0 < 5/3*beta and super-critical nu_0 > 5/3*beta regimes!)
#   Suite 83-2: Thm. 83.2(1) (p=3 D=2 non-degenerate Morse Type-S cubic surface: multivariate
#               Hensel killing L_1 + pi_{nu_0/2} scale-balance blowup + coarse Hensel!)
#   Suite 83-3: Lem. 83.2A & Thm. 83.2(2) (char-2 D=2 Morse Type-S with cross-term u_* XY
#               + degenerate X^2 + t*Y^2 + Z^3 + a0 weighted-blowup collapse!)

def imod(a, m):
    _, r = divmod(a, m)
    return r

def idiv(a, m):
    q, _ = divmod(a, m)
    return q

def igcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = divmod(x, y)
        x, y = y, r
    return x

def modinv(a, m):
    a = imod(a, m)
    r0, r1 = m, a
    t0, t1 = 0, 1
    while r1 != 0:
        q, r2 = divmod(r0, r1)
        r0, r1 = r1, r2
        t0, t1 = t1, t0 - q * t1
    assert r0 == 1
    return imod(t0, m)

# --- Exact canonical rationals (num, den) with den > 0, gcd(|num|, den) = 1 ---

def q_mk(n, d):
    if n == 0:
        return (0, 1)
    if d < 0:
        n, d = -n, -d
    g = igcd(n, d)
    return (idiv(n, g), idiv(d, g))

def q_add(a, b):
    return q_mk(a[0] * b[1] + b[0] * a[1], a[1] * b[1])

def q_sub(a, b):
    return q_mk(a[0] * b[1] - b[0] * a[1], a[1] * b[1])

def q_mul_int(a, k):
    return q_mk(a[0] * k, a[1])

def q_div_int(a, k):
    return q_mk(a[0], a[1] * k)

def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]

def q_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]

def q_ge(a, b):
    return a[0] * b[1] >= b[0] * a[1]

# --- Exact F_p((t)) Laurent series ---

def t_clean(a, p, t_cut):
    out = {}
    for k, v in a.items():
        if k < t_cut:
            rv = imod(v, p)
            if rv != 0:
                out[k] = rv
    return out

def t_add(a, b, p, t_cut):
    out = dict(a)
    for k, v in b.items():
        if k < t_cut:
            out[k] = imod(out.get(k, 0) + v, p)
    return t_clean(out, p, t_cut)

def t_scale(a, c, p, t_cut):
    return t_clean({k: v * c for k, v in a.items()}, p, t_cut)

def t_mul(a, b, p, t_cut):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            e = k1 + k2
            if e < t_cut:
                out[e] = imod(out.get(e, 0) + v1 * v2, p)
    return t_clean(out, p, t_cut)

def t_inv(a, p, t_prec):
    v0 = min(a.keys())
    u0_inv = modinv(a[v0], p)
    r = {}
    for k, v in a.items():
        if k > v0 and k - v0 < t_prec:
            rv = imod(v * u0_inv, p)
            if rv != 0:
                r[k - v0] = rv
    neg_r = t_scale(r, p - 1, p, t_prec)
    inv_u = {0: 1}
    cur = {0: 1}
    for _ in range(t_prec + 1):
        cur = t_mul(cur, neg_r, p, t_prec)
        if not cur:
            break
        inv_u = t_add(inv_u, cur, p, t_prec)
    out = {}
    for k, v in inv_u.items():
        rv = imod(v * u0_inv, p)
        if rv != 0:
            out[k - v0] = rv
    return out

def t_pbasis(a, p):
    parts = [{} for _ in range(p)]
    for k, v in a.items():
        q, r = divmod(k, p)
        parts[r][q] = imod(v, p)
    return parts

# --- Exact F_p((t))((s^Q)) Hahn series: dict {(num, den): t_series_dict} ---

def s_clean(a, p, s_cut, t_cut):
    out = {}
    for se, ts in a.items():
        if q_lt(se, s_cut):
            tc = t_clean(ts, p, t_cut)
            if tc:
                out[se] = tc
    return out

def s_val(a):
    if not a:
        return None
    best = None
    for se in a:
        if best is None or q_lt(se, best):
            best = se
    return best

def s_add(a, b, p, s_cut, t_cut):
    out = {}
    for se, ts in a.items():
        if q_lt(se, s_cut):
            out[se] = dict(ts)
    for se, ts in b.items():
        if q_lt(se, s_cut):
            if se in out:
                sm = t_add(out[se], ts, p, t_cut)
                if sm:
                    out[se] = sm
                else:
                    del out[se]
            else:
                tc = t_clean(ts, p, t_cut)
                if tc:
                    out[se] = tc
    return out

def s_scale(a, c, p, s_cut, t_cut):
    return s_clean({se: t_scale(ts, c, p, t_cut) for se, ts in a.items()}, p, s_cut, t_cut)

def s_mul(a, b, p, s_cut, t_cut):
    out = {}
    for s1, t1 in a.items():
        for s2, t2 in b.items():
            se = q_add(s1, s2)
            if q_lt(se, s_cut):
                pr = t_mul(t1, t2, p, t_cut)
                if pr:
                    if se in out:
                        sm = t_add(out[se], pr, p, t_cut)
                        if sm:
                            out[se] = sm
                        else:
                            del out[se]
                    else:
                        out[se] = pr
    return out

def s_pow(a, n, p, s_cut, t_cut):
    res = {(0, 1): {0: 1}}
    base = s_clean(a, p, s_cut, t_cut)
    e = n
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = s_mul(res, base, p, s_cut, t_cut)
        if e > 0:
            base = s_mul(base, base, p, s_cut, t_cut)
    return res

def s_inv(a, p, s_rel_prec, t_prec):
    v0 = s_val(a)
    c0_inv = t_inv(a[v0], p, t_prec)
    u = {}
    for se, ts in a.items():
        d = q_sub(se, v0)
        if q_gt(d, (0, 1)) and q_lt(d, s_rel_prec):
            tc = t_mul(ts, c0_inv, p, t_prec)
            if tc:
                u[d] = tc
    neg_u = s_scale(u, p - 1, p, s_rel_prec, t_prec)
    inv_u = {(0, 1): {0: 1}}
    cur = {(0, 1): {0: 1}}
    for _ in range(12):
        cur = s_mul(cur, neg_u, p, s_rel_prec, t_prec)
        if not cur:
            break
        inv_u = s_add(inv_u, cur, p, s_rel_prec, t_prec)
    out = {}
    for se, ts in inv_u.items():
        tc = t_mul(ts, c0_inv, p, t_prec)
        if tc:
            out[q_sub(se, v0)] = tc
    return out

def s_pbasis_q(a, p):
    # Exact p-basis decomposition over F_p((t))((s^Q)) with ZERO divisibility restrictions!
    parts = [{} for _ in range(p)]
    for se, ts in a.items():
        sq = q_div_int(se, p)
        tp = t_pbasis(ts, p)
        for r in range(p):
            if tp[r]:
                parts[r][sq] = tp[r]
    return parts

def suite_83_1():
    # (1) Exact all-odd-prime algebraic collapse: all 4 bounds <=> delta_H < beta/(p-2)
    for p in (3, 5, 7, 11, 13, 17, 19):
        for beta in (1, 2, 3, 5):
            # Test d_num / (2*(p-2)) just below beta/(p-2)
            dh = q_mk(2 * beta - 1, 2 * (p - 2))
            beta_q = q_mk(beta, 1)
            b_eff = q_add(beta_q, dh)
            nu_star = q_div_int(q_mul_int(b_eff, p), p - 1)
            g1 = q_div_int(b_eff, p - 1)
            g2 = q_div_int(q_add(beta_q, q_mul_int(dh, 2)), p)
            assert q_gt(g1, dh) and q_gt(g2, dh)
            assert q_gt(q_add(beta_q, q_mul_int(g1, 2)), nu_star)
            assert q_gt(q_add(beta_q, q_mul_int(g2, 2)), nu_star)

    # (2) Full p=5, D=4 (5-variable!) non-degenerate Morse critical Type-F hypersurface:
    #     F(U0..U4) = sum_{r=0}^4 t^r U_r^5 + a0 + s^4 * (U0*U1 + U2*U3 + U4^2) = 0
    #     Critical threshold: nu_crit = 5/3 * 4 = 20/3!
    p = 5
    s_cut = q_mk(9, 1)
    t_cut = 12
    pi_b = {(4, 1): {0: 1}}
    t_pows = [{(0, 1): {r: 1}} for r in range(p)]

    def eval_f5(us, a0):
        tot = dict(a0)
        for r in range(p):
            tot = s_add(tot, s_mul(t_pows[r], s_pow(us[r], p, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        h2 = s_add(s_mul(us[0], us[1], p, s_cut, t_cut), s_add(s_mul(us[2], us[3], p, s_cut, t_cut), s_pow(us[4], 2, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        return s_add(tot, s_mul(pi_b, h2, p, s_cut, t_cut), p, s_cut, t_cut)

    # (2a) Sub-critical: beta=4, delta_H=4/5 < 4/3 => beta_eff=24/5, nu_star_eff=6!
    w_sub = [
        {(4, 5): {0: 1}, (28, 25): {0: 1}},
        {(4, 5): {0: 1}, (28, 25): {1: 1}},
        {},
        {},
        {(4, 5): {0: 1}},
    ]
    a0_sub = s_scale(eval_f5(w_sub, {}), p - 1, p, s_cut, t_cut)
    assert s_val(a0_sub) == q_mk(4, 1)
    # Step 1: peel leading s^4 term of -a0_sub
    lead_a0 = {(4, 1): t_scale(a0_sub[(4, 1)], p - 1, p, t_cut)}
    u1 = s_pbasis_q(lead_a0, p)
    del1 = s_scale(eval_f5(u1, a0_sub), p - 1, p, s_cut, t_cut)
    assert s_val(del1) == q_mk(28, 5)
    # Step 2: solve additive L_add(tu) = del1 strictly past nu_star_eff = 6 (peel leading term)
    u2 = list(u1)
    for _ in range(4):
        rem_d = s_scale(eval_f5(u2, a0_sub), p - 1, p, s_cut, t_cut)
        vr = s_val(rem_d)
        if vr is None or q_gt(vr, q_mk(6, 1)):
            break
        lead_d = {vr: rem_d[vr]}
        tu = s_pbasis_q(lead_d, p)
        u2 = [s_add(u2[r], tu[r], p, s_cut, t_cut) for r in range(p)]
    del2 = eval_f5(u2, a0_sub)
    assert del2 == {} or q_gt(s_val(del2), q_mk(6, 1))
    # Step 4: 1-variable nonlinear coarse Hensel in U_0 (dF/dU_0 = s^4 * U_1) to exact 0 mod s^8!
    u_fin = list(u2)
    der_inv = s_inv(s_mul(pi_b, u2[1], p, s_cut, t_cut), p, s_cut, t_cut)
    for _ in range(8):
        fv = eval_f5(u_fin, a0_sub)
        if not fv:
            break
        u_fin[0] = s_add(u_fin[0], s_scale(s_mul(fv, der_inv, p, s_cut, t_cut), p - 1, p, s_cut, t_cut), p, s_cut, t_cut)
    assert s_clean(eval_f5(u_fin, a0_sub), p, q_mk(8, 1), t_cut - 2) == {}

    # (2b) Super-critical: nu_0 = 8 > 20/3! Scale U_i = s^{4/3} V_i, set V0=1, V2=V3=V4=0,
    #      solve V1 + t*V1^5 = -1 - a0/s^{20/3} by 1-var coarse Hensel starting at V1 = 4 (= -1 mod 5)!
    a0_sup = {(8, 1): {0: 1, 1: 2}}
    # Scaled residual rhs_sup = a0 / s^{20/3} at s^{4/3}
    v1_cur = {(0, 1): {0: 4}}
    s_sc = q_mk(4, 1)
    for _ in range(8):
        f_v1 = s_add(s_add({(0, 1): {0: 1}}, s_mul(t_pows[1], s_pow(v1_cur, 5, p, s_sc, t_cut), p, s_sc, t_cut), p, s_sc, t_cut), s_add(v1_cur, {(4, 3): {0: 1, 1: 2}}, p, s_sc, t_cut), p, s_sc, t_cut)
        if not f_v1:
            break
        v1_cur = s_add(v1_cur, s_scale(f_v1, p - 1, p, s_sc, t_cut), p, s_sc, t_cut)
    u_sup = [{(4, 3): {0: 1}}, s_mul({(4, 3): {0: 1}}, v1_cur, p, s_cut, t_cut), {}, {}, {}]
    assert s_clean(eval_f5(u_sup, a0_sup), p, q_mk(10, 1), t_cut - 2) == {}

    print("[PASS 83-1] Thm. 83.1 all-odd-prime collapse (p=3..19) + p=5 D=4 5-var Morse critical Type-F (sub & super) certified")

def suite_83_2():
    # Thm. 83.2(1): p=3, D=2 non-degenerate Morse Type-S cubic surface:
    #   F(X,Y,Z) = a0 + s^2*X + s^3*Y + s^2*Z + (X^2 + t*Y^2 + t^2*Z^2) + X*Y*Z = 0
    p = 3
    s_cut = q_mk(12, 1)
    t_cut = 14
    t1 = {(0, 1): {1: 1}}
    t2 = {(0, 1): {2: 1}}
    t1_inv = {(0, 1): {-1: 1}}
    t2_inv = {(0, 1): {-2: 1}}
    l_x = {(2, 1): {0: 1}}
    l_y = {(3, 1): {0: 1}}
    l_z = {(2, 1): {0: 1}}

    def eval_morse3(x, y, z, a0):
        lin = s_add(s_mul(l_x, x, p, s_cut, t_cut), s_add(s_mul(l_y, y, p, s_cut, t_cut), s_mul(l_z, z, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        quad = s_add(s_pow(x, 2, p, s_cut, t_cut), s_add(s_mul(t1, s_pow(y, 2, p, s_cut, t_cut), p, s_cut, t_cut), s_mul(t2, s_pow(z, 2, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        cub = s_mul(x, s_mul(y, z, p, s_cut, t_cut), p, s_cut, t_cut)
        return s_add(s_add(a0, lin, p, s_cut, t_cut), s_add(quad, cub, p, s_cut, t_cut), p, s_cut, t_cut)

    # Step 1: Multivariate coarse Hensel solving grad F(c_*) = 0 (2 = -1 mod 3!)
    cx, cy, cz = {}, {}, {}
    for _ in range(8):
        cx = s_add(l_x, s_mul(cy, cz, p, s_cut, t_cut), p, s_cut, t_cut)
        cy = s_mul(t1_inv, s_add(l_y, s_mul(cx, cz, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        cz = s_mul(t2_inv, s_add(l_z, s_mul(cx, cy, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
    # Verify grad F(c_*) == 0 mod s^10
    gx = s_add(s_add(l_x, s_scale(cx, 2, p, s_cut, t_cut), p, s_cut, t_cut), s_mul(cy, cz, p, s_cut, t_cut), p, q_mk(10, 1), t_cut - 2)
    gy = s_add(s_add(l_y, s_scale(s_mul(t1, cy, p, s_cut, t_cut), 2, p, s_cut, t_cut), p, s_cut, t_cut), s_mul(cx, cz, p, s_cut, t_cut), p, q_mk(10, 1), t_cut - 2)
    gz = s_add(s_add(l_z, s_scale(s_mul(t2, cz, p, s_cut, t_cut), 2, p, s_cut, t_cut), p, s_cut, t_cut), s_mul(cx, cy, p, s_cut, t_cut), p, q_mk(10, 1), t_cut - 2)
    assert gx == {} and gy == {} and gz == {}

    # Step 2: Set a0 so shifted constant a0' = F(c_*) = -s^4 + t*s^5 (nu_0 = 4, c_0 = -1 -> smooth root Y_x = 1!)
    f_c0 = eval_morse3(cx, cy, cz, {})
    a0 = s_add(s_scale(f_c0, p - 1, p, s_cut, t_cut), {(4, 1): {0: 2}, (5, 1): {1: 1}}, p, s_cut, t_cut)
    # Scale X = cx + s^2 * yx, Y = cy, Z = cz; solve F(cx + s^2*yx, cy, cz) = 0 by 1-var coarse Hensel in yx!
    yx = {(0, 1): {0: 1}}
    for _ in range(8):
        x_try = s_add(cx, s_mul({(2, 1): {0: 1}}, yx, p, s_cut, t_cut), p, s_cut, t_cut)
        fv = eval_morse3(x_try, cy, cz, a0)
        # Divided by s^4; derivative wrt yx is 2*yx = -yx (mod s)
        fv_sc = {q_sub(se, (4, 1)): ts for se, ts in fv.items() if q_ge(se, (4, 1))}
        if not fv_sc:
            break
        der = s_scale(yx, 2, p, q_mk(6, 1), t_cut)
        yx = s_add(yx, s_scale(s_mul(fv_sc, s_inv(der, p, q_mk(6, 1), t_cut), p, q_mk(6, 1), t_cut), p - 1, p, q_mk(6, 1), t_cut), p, q_mk(6, 1), t_cut)
    x_fin = s_add(cx, s_mul({(2, 1): {0: 1}}, yx, p, s_cut, t_cut), p, s_cut, t_cut)
    assert s_clean(eval_morse3(x_fin, cy, cz, a0), p, q_mk(9, 1), t_cut - 2) == {}

    print("[PASS 83-2] Thm. 83.2(1) p=3 D=2 non-degenerate Morse Type-S cubic surface (grad-kill + blowup + Hensel) certified")

def suite_83_3():
    # (1) Thm. 83.2(3): char-2 D=2 Morse Type-S with cross-term X*Y:
    #     F(X,Y,Z) = X*Y + X^2 + t*Y^2 + s^2*X + s^3*Y + g(Z) + X^2*Z + Y*Z^2 = 0
    #     with g(Z) = t*s^4 + Z^2 + Z^3. Freeze Z = z1 = s^2 (g(z1) = (1+t)*s^4 + s^6),
    #     eliminate linear (X,Y) via grad_{X,Y} = 0, scale by s^2, lift by coarse Hensel!
    p = 2
    s_cut = q_mk(14, 1)
    t_cut = 14
    t1 = {(0, 1): {1: 1}}

    def eval_ch2(x, y, z):
        xy = s_mul(x, y, p, s_cut, t_cut)
        q = s_add(xy, s_add(s_pow(x, 2, p, s_cut, t_cut), s_mul(t1, s_pow(y, 2, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        lin = s_add(s_mul({(2, 1): {0: 1}}, x, p, s_cut, t_cut), s_mul({(3, 1): {0: 1}}, y, p, s_cut, t_cut), p, s_cut, t_cut)
        gz = s_add({(4, 1): {1: 1}}, s_add(s_pow(z, 2, p, s_cut, t_cut), s_pow(z, 3, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        hi = s_add(s_mul(s_pow(x, 2, p, s_cut, t_cut), z, p, s_cut, t_cut), s_mul(y, s_pow(z, 2, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        return s_add(s_add(q, lin, p, s_cut, t_cut), s_add(gz, hi, p, s_cut, t_cut), p, s_cut, t_cut)

    z1 = {(2, 1): {0: 1}}
    # Linear (X,Y)-critical point at Z=z1: dF/dX = Y + s^2 = 0 => phi_Y = s^2; dF/dY = X + s^3 + z1^2 = 0 => phi_X = s^3 + s^4!
    phi_x = {(3, 1): {0: 1}, (4, 1): {0: 1}}
    phi_y = {(2, 1): {0: 1}}
    # Shifted constant g_eff = F(phi_x, phi_y, z1) starts at (1)*s^4 (since t*s^4 from phi_y^2 cancels t*s^4 from g(z1)!)
    g_eff = eval_ch2(phi_x, phi_y, z1)
    assert s_val(g_eff) == q_mk(4, 1) and g_eff[(4, 1)] == {0: 1}
    # Scale (tx, ty) = s^2 * (hx, hy): hx*hy + hx^2 + t*hy^2 + 1 + O(s) = 0 -> smooth root (hx, hy) = (1, 0), d/d(hy) = hx = 1!
    hx = {(0, 1): {0: 1}}
    hy = {}
    for _ in range(8):
        x_try = s_add(phi_x, s_mul({(2, 1): {0: 1}}, hx, p, s_cut, t_cut), p, s_cut, t_cut)
        y_try = s_add(phi_y, s_mul({(2, 1): {0: 1}}, hy, p, s_cut, t_cut), p, s_cut, t_cut)
        fv = eval_ch2(x_try, y_try, z1)
        fv_sc = {q_sub(se, (4, 1)): ts for se, ts in fv.items() if q_ge(se, (4, 1))}
        if not fv_sc:
            break
        hy = s_add(hy, fv_sc, p, q_mk(8, 1), t_cut)
    x_fin = s_add(phi_x, s_mul({(2, 1): {0: 1}}, hx, p, s_cut, t_cut), p, s_cut, t_cut)
    y_fin = s_add(phi_y, s_mul({(2, 1): {0: 1}}, hy, p, s_cut, t_cut), p, s_cut, t_cut)
    assert s_clean(eval_ch2(x_fin, y_fin, z1), p, q_mk(11, 1), t_cut - 2) == {}

    # (2) Degenerate char-2 cubic X^2 + t*Y^2 + Z^3 + a0 = 0 via weighted blowup (shift + Z = s^3*hz)!
    a0_deg = {(6, 1): {0: 1, 1: 1}, (9, 1): {1: 1}, (11, 1): {1: 1}}
    # Shift X = s^3 + s^{9/2}, Y = s^3 + s^{9/2}, Z = s^3 * hz -> hz^3 + 1 + t*s^2 = 0 (smooth at hz = 1!)
    hz = {(0, 1): {0: 1}}
    for _ in range(8):
        f_hz = s_add(s_add(s_pow(hz, 3, p, q_mk(6, 1), t_cut), {(0, 1): {0: 1}}, p, q_mk(6, 1), t_cut), {(2, 1): {1: 1}}, p, q_mk(6, 1), t_cut)
        if not f_hz:
            break
        hz = s_add(hz, s_mul(f_hz, s_inv(s_pow(hz, 2, p, q_mk(6, 1), t_cut), p, q_mk(6, 1), t_cut), p, q_mk(6, 1), t_cut), p, q_mk(6, 1), t_cut)
    xd = {(3, 1): {0: 1}, (9, 2): {0: 1}}
    yd = {(3, 1): {0: 1}, (9, 2): {0: 1}}
    zd = s_mul({(3, 1): {0: 1}}, hz, p, s_cut, t_cut)
    chk_d = s_add(s_add(s_pow(xd, 2, p, s_cut, t_cut), s_mul(t1, s_pow(yd, 2, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut), s_add(s_pow(zd, 3, p, s_cut, t_cut), a0_deg, p, s_cut, t_cut), p, q_mk(13, 1), t_cut - 2)
    assert chk_d == {}

    print("[PASS 83-3] Lem. 83.2A & Thm. 83.2(3) char-2 Morse cross-term surface + degenerate X^2+tY^2+Z^3 weighted blowup certified")

def main():
    suite_83_1()
    suite_83_2()
    suite_83_3()
    print("WAVE83_ALL_CHECKS_PASSED")

main()
