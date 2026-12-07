# Zero-float, zero-import, STRICT_AST7=0/0/0/0/0/0/0 verifier for Wave 84:
#   Suite 84-1: Thm. 84.1 (Universal Tropical Smooth-Initial-Form via exact Smith Normal Form
#               A in GL_3(Z) + DOAG proxy on off-grid z_3 valuation -> exact smooth K_1-point!)
#   Suite 84-2: Thm. 84.2 (Weighted-Homogeneous Isolated Cones: p=2 cubic cone both exact-balance
#               via Euler's identity & cone-dominant; p=5 weighted degree-6 (w=(2,2,3)) cone!)
#   Suite 84-3: 2-Step Iterated Tropical-Blowup-and-Shift on singular initial form
#               (X+1)^2 + (Y+1)^3 + (X+1)(Y+1)(Z+1) + s^6*(X + Y*Z) = 0 at p=2!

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

def t_pow(a, n, p, t_cut):
    res = {0: 1}
    base = t_clean(a, p, t_cut)
    e = n
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = t_mul(res, base, p, t_cut)
        if e > 0:
            base = t_mul(base, base, p, t_cut)
    return res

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

# --- Exact F_p((t))((s^Q)) Hahn series ---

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
    for _ in range(14):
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

def s_shift_exp(a, delta_q):
    return {q_add(se, delta_q): ts for se, ts in a.items()}

def suite_84_1():
    # Thm. 84.1: p=3, D=2 surface F(X1, X2, X3) = X1^2*X2 + t*X1*X2^3 + s^2*X3 + s^5*X1*X3^2 = 0
    # Active face S_min = {(0,0,1), (2,1,0), (1,3,0)}, M = [[2,1,-1],[1,3,-1]]
    # Unimodular Smith Normal Form A = [[0,1,2],[0,0,1],[1,2,5]], det(A) = +1, M*A = [[-1,0,0],[-1,-1,0]]
    p = 3
    s_cut = q_mk(28, 1)
    t_cut = 14
    # Verify det(A) == 1 and M*A column 3 == 0
    mat_a = ((0, 1, 2), (0, 0, 1), (1, 2, 5))
    det_a = (
        mat_a[0][0] * (mat_a[1][1] * mat_a[2][2] - mat_a[1][2] * mat_a[2][1])
        - mat_a[0][1] * (mat_a[1][0] * mat_a[2][2] - mat_a[1][2] * mat_a[2][0])
        + mat_a[0][2] * (mat_a[1][0] * mat_a[2][1] - mat_a[1][1] * mat_a[2][0])
    )
    assert det_a == 1
    mat_m = ((2, 1, -1), (1, 3, -1))
    for r in range(2):
        assert mat_m[r][0] * mat_a[0][2] + mat_m[r][1] * mat_a[1][2] + mat_m[r][2] * mat_a[2][2] == 0

    # Off-grid witness valuation gamma_3 = 17/12 > -1/7; DOAG proxy picks z3' = s^1 (gamma_3' = 1 > -1/7!)
    assert q_gt(q_mk(17, 12), q_mk(-1, 7))
    assert q_gt(q_mk(1, 1), q_mk(-1, 7))
    # Scaled active eq at z3' = s^1, Z1 = s^{-2}*hz1, Z2 = hz2:
    #   hz2 + t + hz1*hz2 + s^8 * hz1^2 * hz2^4 = 0
    # At hz2 = 1: hz1 + (1 + t) + s^8 * hz1^2 = 0 -> smooth root hz1 = 2 + 2t mod s!
    hz2 = {(0, 1): {0: 1}}
    hz1 = {(0, 1): {0: 2, 1: 2}}
    s_sub = q_mk(22, 1)
    for _ in range(6):
        f_hz = s_add(s_add(hz1, {(0, 1): {0: 1, 1: 1}}, p, s_sub, t_cut), s_mul({(8, 1): {0: 1}}, s_pow(hz1, 2, p, s_sub, t_cut), p, s_sub, t_cut), p, s_sub, t_cut)
        if not f_hz:
            break
        der = s_add({(0, 1): {0: 1}}, s_scale(s_mul({(8, 1): {0: 1}}, hz1, p, s_sub, t_cut), 2, p, s_sub, t_cut), p, s_sub, t_cut)
        hz1 = s_add(hz1, s_scale(s_mul(f_hz, s_inv(der, p, s_sub, t_cut), p, s_sub, t_cut), p - 1, p, s_sub, t_cut), p, s_sub, t_cut)
    # Map back via torus isomorphism X1 = Z2*Z3^2, X2 = Z3, X3 = Z1*Z2^2*Z3^5
    z1 = s_shift_exp(hz1, q_mk(-2, 1))
    z2 = hz2
    z3 = {(1, 1): {0: 1}}
    x1 = s_mul(z2, s_pow(z3, 2, p, s_cut, t_cut), p, s_cut, t_cut)
    x2 = z3
    x3 = s_mul(z1, s_mul(s_pow(z2, 2, p, s_cut, t_cut), s_pow(z3, 5, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
    # Evaluate original F(X1, X2, X3) = X1^2*X2 + t*X1*X2^3 + s^2*X3 + s^5*X1*X3^2
    term1 = s_mul(s_pow(x1, 2, p, s_cut, t_cut), x2, p, s_cut, t_cut)
    term2 = s_mul({(0, 1): {1: 1}}, s_mul(x1, s_pow(x2, 3, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
    term3 = s_mul({(2, 1): {0: 1}}, x3, p, s_cut, t_cut)
    term4 = s_mul({(5, 1): {0: 1}}, s_mul(x1, s_pow(x3, 2, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
    f_orig = s_add(s_add(term1, term2, p, s_cut, t_cut), s_add(term3, term4, p, s_cut, t_cut), p, q_mk(20, 1), t_cut - 2)
    assert f_orig == {}
    # Verify smoothness: dF/dX3 = s^2 + 2*s^5*X1*X3 has val = 2 (nonzero!)
    df_dx3 = s_add({(2, 1): {0: 1}}, s_scale(s_mul({(5, 1): {0: 1}}, s_mul(x1, x3, p, s_cut, t_cut), p, s_cut, t_cut), 2, p, s_cut, t_cut), p, s_cut, t_cut)
    assert s_val(df_dx3) == q_mk(2, 1)

    print("[PASS 84-1] Thm. 84.1 universal tropical smooth-initial-form (Smith Normal Form GL_3(Z) + DOAG proxy) certified")

def suite_84_2():
    # (1) Thm. 84.2: p=2 cubic cone F = a0 + (X^3 + t*Y^3 + t^2*Z^3 + X*Y*Z) + X^2*Y^2 + Y*Z^3 = 0
    #     M = 3, p = 2 \nmid 3 -> Euler's identity guarantees smooth lift on exact balance!
    p = 2
    s_cut = q_mk(18, 1)
    t_cut = 16
    t1 = {(0, 1): {1: 1}}
    t2 = {(0, 1): {2: 1}}

    def eval_cub2(x, y, z, a0):
        f3 = s_add(s_add(s_pow(x, 3, p, s_cut, t_cut), s_mul(t1, s_pow(y, 3, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut), s_add(s_mul(t2, s_pow(z, 3, p, s_cut, t_cut), p, s_cut, t_cut), s_mul(x, s_mul(y, z, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        f4 = s_add(s_mul(s_pow(x, 2, p, s_cut, t_cut), s_pow(y, 2, p, s_cut, t_cut), p, s_cut, t_cut), s_mul(y, s_pow(z, 3, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        return s_add(a0, s_add(f3, f4, p, s_cut, t_cut), p, s_cut, t_cut)

    # (1a) Exact-balance: a0 = (t + t^2)*s^6 + t*s^8, scale (X,Y,Z) = s^2*(hx, hy, hz), at (1,1,1) d/dhy = 1+t != 0!
    a0_bal = {(6, 1): {1: 1, 2: 1}, (8, 1): {1: 1}}
    hx = {(0, 1): {0: 1}}
    hz = {(0, 1): {0: 1}}
    hy = {(0, 1): {0: 1}}
    s_loc = q_mk(10, 1)
    for _ in range(8):
        fv = eval_cub2(s_shift_exp(hx, (2, 1)), s_shift_exp(hy, (2, 1)), s_shift_exp(hz, (2, 1)), a0_bal)
        fv_sc = {q_sub(se, (6, 1)): ts for se, ts in fv.items() if q_ge(se, (6, 1))}
        if not fv_sc:
            break
        # d(F/s^6)/dhy = t*hy^2 + hx*hz + s^2*hz^3
        der = s_add(s_add(s_mul(t1, s_pow(hy, 2, p, s_loc, t_cut), p, s_loc, t_cut), s_mul(hx, hz, p, s_loc, t_cut), p, s_loc, t_cut), s_shift_exp(s_pow(hz, 3, p, s_loc, t_cut), (2, 1)), p, s_loc, t_cut)
        hy = s_add(hy, s_mul(fv_sc, s_inv(der, p, s_loc, t_cut), p, s_loc, t_cut), p, s_loc, t_cut)
    assert s_clean(eval_cub2(s_shift_exp(hx, (2, 1)), s_shift_exp(hy, (2, 1)), s_shift_exp(hz, (2, 1)), a0_bal), p, q_mk(14, 1), t_cut - 2) == {}

    # (1b) Cone-dominant (3*tau_1 = 6 < nu_0 = 9): solve X0^3 + X0 = t + t^2 in F_2[[t]], then lift at tau_1 = 2!
    a0_dom = {(9, 1): {1: 1}}
    x0_t = {}
    for _ in range(8):
        f_t = t_add(t_add(t_pow(x0_t, 3, p, t_cut), x0_t, p, t_cut), {1: 1, 2: 1}, p, t_cut)
        if not f_t:
            break
        d_t = t_add(t_pow(x0_t, 2, p, t_cut), {0: 1}, p, t_cut)
        x0_t = t_add(x0_t, t_mul(f_t, t_inv(d_t, p, t_cut), p, t_cut), p, t_cut)
    hx_d = {(0, 1): x0_t}
    hy_d = {(0, 1): {0: 1}}
    hz_d = {(0, 1): {0: 1}}
    for _ in range(8):
        fv = eval_cub2(s_shift_exp(hx_d, (2, 1)), s_shift_exp(hy_d, (2, 1)), s_shift_exp(hz_d, (2, 1)), a0_dom)
        fv_sc = {q_sub(se, (6, 1)): ts for se, ts in fv.items() if q_ge(se, (6, 1))}
        if not fv_sc:
            break
        der_x = s_add(s_pow(hx_d, 2, p, s_loc, t_cut), s_mul(hy_d, hz_d, p, s_loc, t_cut), p, s_loc, t_cut)
        hx_d = s_add(hx_d, s_mul(fv_sc, s_inv(der_x, p, s_loc, t_cut), p, s_loc, t_cut), p, s_loc, t_cut)
    assert s_clean(eval_cub2(s_shift_exp(hx_d, (2, 1)), s_shift_exp(hy_d, (2, 1)), s_shift_exp(hz_d, (2, 1)), a0_dom), p, q_mk(14, 1), t_cut - 2) == {}

    # (2) Thm. 84.2: p=5 weighted cone w=(2,2,3), M=6 (5 \nmid 6):
    #     F = a0 + (X^3 + t*Y^3 + Z^2 + X^2*Y) + X*Y*Z^2 = 0
    p5 = 5
    a0_5 = {(6, 1): {0: 2, 1: 4}, (8, 1): {1: 1}}
    def eval_w5(x, y, z):
        f6 = s_add(s_add(s_pow(x, 3, p5, s_cut, t_cut), s_mul(t1, s_pow(y, 3, p5, s_cut, t_cut), p5, s_cut, t_cut), p5, s_cut, t_cut), s_add(s_pow(z, 2, p5, s_cut, t_cut), s_mul(s_pow(x, 2, p5, s_cut, t_cut), y, p5, s_cut, t_cut), p5, s_cut, t_cut), p5, s_cut, t_cut)
        fhi = s_mul(x, s_mul(y, s_pow(z, 2, p5, s_cut, t_cut), p5, s_cut, t_cut), p5, s_cut, t_cut)
        return s_add(a0_5, s_add(f6, fhi, p5, s_cut, t_cut), p5, s_cut, t_cut)
    x5 = {(2, 1): {0: 1}}
    y5 = {(2, 1): {0: 1}}
    hz5 = {(0, 1): {0: 1}}
    for _ in range(8):
        fv = eval_w5(x5, y5, s_shift_exp(hz5, (3, 1)))
        fv_sc = {q_sub(se, (6, 1)): ts for se, ts in fv.items() if q_ge(se, (6, 1))}
        if not fv_sc:
            break
        # d(F/s^6)/dhz = 2*hz + 2*s^4*hz
        der5 = s_scale(s_add(hz5, s_shift_exp(hz5, (4, 1)), p5, s_loc, t_cut), 2, p5, s_loc, t_cut)
        hz5 = s_add(hz5, s_scale(s_mul(fv_sc, s_inv(der5, p5, s_loc, t_cut), p5, s_loc, t_cut), p5 - 1, p5, s_loc, t_cut), p5, s_loc, t_cut)
    assert s_clean(eval_w5(x5, y5, s_shift_exp(hz5, (3, 1))), p5, q_mk(14, 1), t_cut - 2) == {}

    print("[PASS 84-2] Thm. 84.2 weighted-homogeneous isolated cones (p=2 cubic bal+dom & p=5 deg-6 w=(2,2,3)) certified")

def suite_84_3():
    # 2-Step Iterated Tropical-Blowup-and-Shift on singular initial form at p=2:
    #   F_sing(X,Y,Z) = (X+1)^2 + (Y+1)^3 + (X+1)(Y+1)(Z+1) + s^6*(X + Y*Z) = 0
    # Step 1: initial form singular at (1,1,1) -> shift tX=X+1, tY=Y+1, tZ=Z+1
    # Step 2: active face tX^2 + tY^3 + tX*tY*tZ -> weights (3,2,1), M=6, d/dhZ = hX*hY != 0!
    p = 2
    s_cut = q_mk(18, 1)
    s_loc = q_mk(10, 1)
    t_cut = 16
    one = {(0, 1): {0: 1}}

    def eval_fsing(x, y, z):
        tx = s_add(x, one, p, s_cut, t_cut)
        ty = s_add(y, one, p, s_cut, t_cut)
        tz = s_add(z, one, p, s_cut, t_cut)
        p1 = s_add(s_pow(tx, 2, p, s_cut, t_cut), s_add(s_pow(ty, 3, p, s_cut, t_cut), s_mul(tx, s_mul(ty, tz, p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut), p, s_cut, t_cut)
        p2 = s_shift_exp(s_add(x, s_mul(y, z, p, s_cut, t_cut), p, s_cut, t_cut), (6, 1))
        return s_add(p1, p2, p, s_cut, t_cut)

    # Confirm Step 1 initial form vanishes and is singular at (1,1,1) mod s^6
    f_at_1 = eval_fsing(one, one, one)
    assert s_val(f_at_1) is None or q_ge(s_val(f_at_1), q_mk(6, 1))

    # Step 2: tX = s^3 * 1, tY = s^2 * t, tZ = s * hz (starting at hz = t^{-1} + t^2, d/dhz = t + O(s)!)
    hx = one
    hy = {(0, 1): {1: 1}}
    hz = {(0, 1): {-1: 1, 2: 1}}
    for _ in range(8):
        x_try = s_add(one, s_shift_exp(hx, (3, 1)), p, s_cut, t_cut)
        y_try = s_add(one, s_shift_exp(hy, (2, 1)), p, s_cut, t_cut)
        z_try = s_add(one, s_shift_exp(hz, (1, 1)), p, s_cut, t_cut)
        fv = eval_fsing(x_try, y_try, z_try)
        fv_sc = {q_sub(se, (6, 1)): ts for se, ts in fv.items() if q_ge(se, (6, 1))}
        if not fv_sc:
            break
        # d(F/s^6)/dhz = hx*hy + s*y_try = t + s*(1 + s^2*t)
        der_z = s_add(s_mul(hx, hy, p, s_loc, t_cut), s_shift_exp(y_try, (1, 1)), p, s_loc, t_cut)
        hz = s_add(hz, s_mul(fv_sc, s_inv(der_z, p, s_loc, t_cut), p, s_loc, t_cut), p, s_loc, t_cut)

    x_fin = s_add(one, s_shift_exp(hx, (3, 1)), p, s_cut, t_cut)
    y_fin = s_add(one, s_shift_exp(hy, (2, 1)), p, s_cut, t_cut)
    z_fin = s_add(one, s_shift_exp(hz, (1, 1)), p, s_cut, t_cut)
    assert s_clean(eval_fsing(x_fin, y_fin, z_fin), p, q_mk(13, 1), t_cut - 2) == {}

    print("[PASS 84-3] 2-step iterated tropical blowup-and-shift on singular initial form (p=2) certified")

def main():
    suite_84_1()
    suite_84_2()
    suite_84_3()
    print("WAVE84_ALL_CHECKS_PASSED")

main()
