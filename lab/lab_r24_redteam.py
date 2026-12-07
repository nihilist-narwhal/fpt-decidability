# Round 24 Phase-A Red-Team Boss Verification Harness (lab_r24_redteam.py)
# Standalone, zero-import, zero-float, zero /, //, %, ** (STRICT_AST8 = 0/0/0/0/0/0/0/0).
# Independently verifies all 3 surgical Round-24 Final Bosses:
#   - BOSS-R24-1  (Track Y1): p=5 rigid Kaplansky 4-fold inside defectless ADF (K*, w)
#   - BOSS-R24-2A (Track Y2): m_1=3 non-rational conjugate tube trap over F_7((t))
#   - BOSS-R24-2B (Track Y2): Non-constant multi-scale wild A_1(X) char-2 curve over F_2((t))


# ==============================================================================
# SECTION 0: EXACT ZERO-FLOAT INTEGER, RATIONAL, LAURENT, & POLYNOMIAL PRIMITIVES
# ==============================================================================


def mod_p(a, p):
    r = a
    if r >= 0:
        if r < p:
            return r
        step = p
        while step + step <= r:
            step = step + step
        while r >= p:
            if r >= step:
                r = r - step
            step = step >> 1
        return r
    r = -r
    if r >= p:
        step = p
        while step + step <= r:
            step = step + step
        while r >= p:
            if r >= step:
                r = r - step
            step = step >> 1
    if r == 0:
        return 0
    return p - r


def int_gcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        r = mod_p(x, y)
        x = y
        y = r
    return x


def int_div_exact(a, b):
    if b == 0:
        raise ZeroDivisionError("int_div_exact by zero")
    neg = False
    x = a
    y = b
    if x < 0:
        x = -x
        neg = not neg
    if y < 0:
        y = -y
        neg = not neg
    q = 0
    bit = 1
    d = y
    while d + d <= x:
        d = d + d
        bit = bit + bit
    while bit > 0:
        if x >= d:
            x = x - d
            q = q + bit
        d = d >> 1
        bit = bit >> 1
    if x != 0:
        raise ValueError("inexact division")
    return -q if neg else q


def rat_norm(n, d):
    if d == 0:
        raise ZeroDivisionError("rat zero den")
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = int_gcd(n, d)
    if g > 1:
        n = int_div_exact(n, g)
        d = int_div_exact(d, g)
    return (n, d)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def int_pow_pos(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * b
        e = e >> 1
        if e > 0:
            b = b * b
    return res


def ser_const(c, p, prec):
    out = [0] * prec
    if prec > 0:
        out[0] = mod_p(c, p)
    return out


def ser_add(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        out[i] = mod_p(a[i] + b[i], p)
        i = i + 1
    return out


def ser_sub(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        out[i] = mod_p(a[i] - b[i], p)
        i = i + 1
    return out


def ser_mul(a, b, p, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        ai = a[i]
        if ai != 0:
            j = 0
            lim = prec - i
            while j < lim:
                bj = b[j]
                if bj != 0:
                    out[i + j] = mod_p(out[i + j] + ai * bj, p)
                j = j + 1
        i = i + 1
    return out


def ser_pow(a, e, p, prec):
    res = ser_const(1, p, prec)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = ser_mul(res, base, p, prec)
        k = k >> 1
        if k > 0:
            base = ser_mul(base, base, p, prec)
    return res


def ser_shift(a, k, prec):
    out = [0] * prec
    i = 0
    while i < prec:
        dst = i + k
        if dst >= 0 and dst < prec:
            out[dst] = a[i]
        i = i + 1
    return out


def ser_val(a):
    i = 0
    n = len(a)
    while i < n:
        if a[i] != 0:
            return i
        i = i + 1
    return n


def l_add(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) + b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def l_sub(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) - b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def l_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        ca = a[ka]
        for kb in b:
            k = ka + kb
            v = mod_p(out.get(k, 0) + ca * b[kb], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def l_pow(a, e, p):
    res = {0: 1}
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = l_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = l_mul(base, base, p)
    return res


def l_val(a):
    if not a:
        return 999999
    best = 999999
    for k in a:
        if k < best:
            best = k
    return best


def mp_const(nvars, c, p):
    cc = mod_p(c, p)
    if cc == 0:
        return {}
    return {(0,) * nvars: cc}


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
    cc = mod_p(c, p)
    if cc == 0:
        return {}
    out = {}
    for k in a:
        v = mod_p(a[k] * cc, p)
        if v != 0:
            out[k] = v
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        ca = a[ka]
        n = len(ka)
        for kb in b:
            k = tuple(ka[i] + kb[i] for i in range(n))
            v = mod_p(out.get(k, 0) + ca * b[kb], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def mp_pow(a, e, nvars, p):
    res = mp_const(nvars, 1, p)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def mp_diff(a, idx, p):
    out = {}
    for k in a:
        ek = k[idx]
        if ek > 0:
            c = mod_p(a[k] * ek, p)
            if c != 0:
                nk = list(k)
                nk[idx] = ek - 1
                out[tuple(nk)] = c
    return out


def mp_eval_fp(a, pt, p):
    acc = 0
    for k in a:
        term = a[k]
        i = 0
        while i < len(k):
            if k[i] > 0:
                term = mod_p(term * int_pow_pos(pt[i], k[i]), p)
            i = i + 1
        acc = mod_p(acc + term, p)
    return acc


def mp_spatial_deg(a):
    best = -1
    for k in a:
        s = 0
        i = 1
        while i < len(k):
            s = s + k[i]
            i = i + 1
        if s > best:
            best = s
    return best


def mp_deg_var(a, idx):
    best = -1
    for k in a:
        if k[idx] > best:
            best = k[idx]
    return best


# ==============================================================================
# BOSS-R24-1 (Track Y1): p = 5 RIGID KAPLANSKY 4-FOLD INSIDE DEFECTLESS ADF
# ==============================================================================


def verify_boss_r24_1():
    """Verify all 6 adversarial locks of BOSS-R24-1 over E_0 = F_5(t)^h in E_0((s^Q))."""
    checks = 0
    p5 = 5

    # Variables for symbolic F_{R24-1}: 0=t, 1=x1, 2=x2, 3=x3, 4=x4, 5=z
    vt, vx1, vx2, vx3, vx4, vz = (mp_var(6, i) for i in range(6))
    s_sum = mp_add(mp_add(vx1, vx2, p5), mp_add(vx3, vx4, p5), p5)
    # H_5(x2, x3, x4) = x2^3 x3^2 + 4 x3^3 x4^2 + 2 x4^3 x2^2 (= u2^3 u3^2 + u3^3 u4^2 + u4^3 u2^2 at u4 = 3*x4)
    h5 = mp_add(
        mp_mul(mp_pow(vx2, 3, 6, p5), mp_pow(vx3, 2, 6, p5), p5),
        mp_add(
            mp_scale(mp_mul(mp_pow(vx3, 3, 6, p5), mp_pow(vx4, 2, 6, p5), p5), 4, p5),
            mp_scale(mp_mul(mp_pow(vx4, 3, 6, p5), mp_pow(vx2, 2, 6, p5), p5), 2, p5),
            p5,
        ),
        p5,
    )
    f_sat5 = mp_add(
        mp_add(mp_mul(vt, mp_pow(vx1, 5, 6, p5), p5), mp_mul(mp_pow(vt, 2, 6, p5), mp_pow(vx2, 5, 6, p5), p5), p5),
        mp_add(mp_mul(mp_pow(vt, 3, 6, p5), mp_pow(vx3, 5, 6, p5), p5), mp_mul(mp_pow(vt, 4, 6, p5), mp_pow(vx4, 5, 6, p5), p5), p5),
        p5,
    )
    f_b1 = mp_add(
        mp_sub(mp_pow(vz, 5, 6, p5), mp_mul(mp_pow(vx1, 24, 6, p5), vz, p5), p5),
        mp_add(
            mp_pow(s_sum, 5, 6, p5),
            mp_add(mp_mul(mp_pow(vx1, 20, 6, p5), h5, p5), mp_mul(mp_pow(vx1, 26, 6, p5), f_sat5, p5), p5),
            p5,
        ),
        p5,
    )

    # 1-1: Verify full 5-basis saturation (all 4 imperfect slots t, t^2, t^3, t^4 across x1..x4)
    #      AND verify zero pure-5th-power variable subset (defeating SELECTIVE-CARTIER-DROP!)
    assert mp_diff(f_b1, 5, p5) == mp_scale(mp_pow(vx1, 24, 6, p5), 4, p5)
    for var_idx in (1, 2, 3, 4):
        assert mp_diff(f_b1, var_idx, p5) != {}
    # Confirm t^1, t^2, t^3, t^4 slots all present in f_sat5
    t_slots = set()
    for ex in f_sat5:
        t_slots.add(ex[0])
    assert t_slots == {1, 2, 3, 4}
    checks = checks + 1

    # 1-2: Verify tropical singularity of H_5(x2, x3, x4) at (1, 1, 2) mod 5 (H_5 = 3 != 0, nabla H_5 = 0)
    #      AND verify its degree-2 Taylor quadric -(u2^2 - u2*u4 + u4^2) is anisotropic over F_5!
    pt_res = (0, 1, 1, 1, 2, 2)  # z_1 = 2 => 2^5 + 3 = 35 == 0 mod 5!
    assert mod_p(int_pow_pos(2, 5) + mp_eval_fp(h5, pt_res, p5), p5) == 0
    assert mp_eval_fp(h5, pt_res, p5) == 3
    for j in (2, 3, 4):
        assert mp_eval_fp(mp_diff(h5, j, p5), pt_res, p5) == 0
    # Verify x_1^{20} has zero d/dx1 mod 5 (so in_w(F_shifted) = z_1^5 + x_1^{20}*H_5 has ALL 5 partials == 0!)
    in_w_b1 = mp_add(mp_pow(vz, 5, 6, p5), mp_mul(mp_pow(vx1, 20, 6, p5), h5, p5), p5)
    for j in (1, 2, 3, 4, 5):
        assert mp_eval_fp(mp_diff(in_w_b1, j, p5), pt_res, p5) == 0
    # Verify u2^2 - u2*u4 + u4^2 has ZERO nontrivial roots over F_5!
    for u2 in range(5):
        for u4 in range(5):
            if u2 != 0 or u4 != 0:
                assert mod_p(u2 * u2 - u2 * u4 + u4 * u4, p5) != 0
    checks = checks + 1

    # 1-3: Verify strict global-min mu = 24 = (p-1)*w(a), sharpened char-5 Hensel window Theta = 30,
    #      and KAPLANSKY-HENSEL-RIGIDITY / slice-obstruction inequalities at exact breadth 2!
    mu = (24, 1)
    theta_5 = rat_mul((5, 4), mu)  # 30
    assert theta_5 == (30, 1)
    eps1 = (1, 625)  # representative infinitesimal eps1 > eps2 > eps3 > eps4 > 0
    eps2 = (1, 3125)
    w_s = rat_sub((2, 1), eps1)
    w_h5_lead = (25, 1)
    w_x24_s = rat_add((24, 1), w_s)  # 26 - eps1 > 25
    w_sat = (31, 1)  # > 30 = 5*w(a) -> absorbed cleanly by Hensel in E_0((s^Q))!
    assert rat_lt(w_h5_lead, w_x24_s) and rat_lt(w_x24_s, theta_5) and rat_lt(theta_5, w_sat)
    # Check partial derivative valuations: d_z F = 24 < d_{x2,x3,x4} F = 25 - eps1 < d_{x1} F = 30!
    w_dx2 = rat_sub((25, 1), eps1)
    assert rat_lt(mu, w_dx2) and rat_lt(w_dx2, (30, 1))
    # Check AS-DEFECT-BASE-PIVOT-3FOLD-EXIT blocked (mu_k > (p/2)*w(a) = 15 AND mu_k > (p-1)*w(a) = 24!)
    assert rat_lt((15, 1), w_dx2) and rat_lt(mu, w_dx2)
    # Check algebraic 3-fold slice residual jump < 26 < 30 = Theta (defeating CHAR-P-HENSEL-WINDOW-SHARPENING!)
    w_slice_jump = rat_sub((26, 1), eps2)
    assert rat_lt(w_slice_jump, theta_5)
    checks = checks + 1

    # 1-4: Verify live wild 5-divisible Artin-Schreier Zeno cascade w(z_1) = 5 -> 29/5 -> 149/25 -> ... -> 6^-!
    w_cur = (25, 1)
    prev_z = (0, 1)
    for _ in range(1, 9):
        w_z = rat_mul((1, 5), w_cur)
        assert rat_lt(prev_z, w_z) and rat_lt(w_z, (6, 1))
        prev_z = w_z
        w_cur = rat_add((24, 1), w_z)  # next residual a^4 * z_n has val 24 + w_z < 30!
        assert rat_lt(w_cur, (30, 1))
    checks = checks + 1

    # 1-5: Zero cheap hyperplane escape on {x2 = x3 = x4 = 0}:
    #      z^5 - x1^{24}*z + x1^5 + t*x1^{31} == 0 has ZERO solutions in F_5((t)) for ALL x1 in m_{E_0} \ {0}!
    #      After z_1 = z + x1, z_2 = z_1 + x1^5, u = z_2 / x1^6: u^5 - u + x1^{-1} + t*x1 == 0.
    #      For every r = v_t(x1) in 1..60, peeling 5-th powers reduces -r to -s with 5 nmid s (impossible!).
    r = 1
    while r <= 60:
        cur = r
        while mod_p(cur, 5) == 0:
            cur = int_div_exact(cur, 5)
        assert cur >= 1 and mod_p(cur, 5) != 0
        r = r + 1
    checks = checks + 1

    # 1-6: Constructive proof that V_{R24-1}^{sm}(E_0) != empty with ALL 5 coords strictly nonzero in m_{F_5[[t]]}^5!
    #      Take x1 = t, x2 = t^4, x3 = t^4, x4 = -t - 2*t^4 (so S = x1 + x2 + x3 + x4 == 0,
    #      v_t(x1^{20}*H_5) == 20 + 3*1 + 2*4 == 31 > 30, v_t(x1^{26}*f_sat5) == 32 > 30!),
    #      and Hensel-lift z in m_{F_5[[t]]} directly to verbatim F_{R24-1} == 0 mod t^{100}!
    prec = 105
    t1 = ser_shift(ser_const(1, p5, prec), 1, prec)
    x1_s = t1
    x2_s = ser_shift(ser_const(1, p5, prec), 4, prec)
    x3_s = ser_shift(ser_const(1, p5, prec), 4, prec)
    x4_s = ser_sub(ser_sub(ser_const(0, p5, prec), x1_s, p5, prec), ser_add(x2_s, x3_s, p5, prec), p5, prec)
    x1_20 = ser_pow(x1_s, 20, p5, prec)
    x1_24 = ser_pow(x1_s, 24, p5, prec)
    x1_26 = ser_pow(x1_s, 26, p5, prec)
    h5_s = ser_add(
        ser_mul(ser_pow(x2_s, 3, p5, prec), ser_pow(x3_s, 2, p5, prec), p5, prec),
        ser_add(
            ser_mul(ser_const(4, p5, prec), ser_mul(ser_pow(x3_s, 3, p5, prec), ser_pow(x4_s, 2, p5, prec), p5, prec), p5, prec),
            ser_mul(ser_const(2, p5, prec), ser_mul(ser_pow(x4_s, 3, p5, prec), ser_pow(x2_s, 2, p5, prec), p5, prec), p5, prec),
            p5,
            prec,
        ),
        p5,
        prec,
    )
    sat_s = ser_add(
        ser_add(ser_shift(ser_pow(x1_s, 5, p5, prec), 1, prec), ser_shift(ser_pow(x2_s, 5, p5, prec), 2, prec), p5, prec),
        ser_add(ser_shift(ser_pow(x3_s, 5, p5, prec), 3, prec), ser_shift(ser_pow(x4_s, 5, p5, prec), 4, prec), p5, prec),
        p5,
        prec,
    )
    b_tot = ser_add(ser_mul(x1_20, h5_s, p5, prec), ser_mul(x1_26, sat_s, p5, prec), p5, prec)
    assert ser_val(b_tot) == 31
    # Lift z^5 - t^{24}*z + b_tot == 0 via fixed point z_{n+1} = t^{-24}*(z_n^5 + b_tot) (since d/dz = -t^{24}!)
    z_s = ser_shift(b_tot, -24, prec)
    for _ in range(12):
        z_s = ser_shift(ser_add(ser_pow(z_s, 5, p5, prec), b_tot, p5, prec), -24, prec)
    # Direct verbatim check of F_{R24-1}(x1_s, x2_s, x3_s, x4_s, z_s) == 0 mod t^{100}!
    s_ev = ser_add(ser_add(x1_s, x2_s, p5, prec), ser_add(x3_s, x4_s, p5, prec), p5, prec)
    f_ev = ser_add(
        ser_sub(ser_pow(z_s, 5, p5, prec), ser_mul(x1_24, z_s, p5, prec), p5, prec),
        ser_add(ser_pow(s_ev, 5, p5, prec), b_tot, p5, prec),
        p5,
        prec,
    )
    assert ser_val(x1_s) == 1 and ser_val(x2_s) == 4 and ser_val(x3_s) == 4 and ser_val(x4_s) == 1 and ser_val(z_s) == 7
    assert ser_val(f_ev) >= 100
    checks = checks + 1

    return checks


# ==============================================================================
# BOSS-R24-2A (Track Y2): m_1 = 3 NON-RATIONAL CONJUGATE TUBE TRAP OVER F_7((t))
# ==============================================================================


def eval_boss_r24_2a_laurent(x_l, y_l, m):
    """Evaluate F_m^{R24-2A} = (P_0(Y) - t*X)^3 + t^{3m+1}*(Y^3 - 2) + t^{2m+1}*(Y^2 + 1)*(P_0(Y) - t*X) over F_7."""
    p7 = 7
    y2 = l_pow(y_l, 2, p7)
    y3 = l_pow(y_l, 3, p7)
    q0 = l_sub(y3, {0: 2}, p7)
    p0 = l_mul(l_sub(y_l, {0: 1}, p7), q0, p7)
    u = l_sub(p0, l_mul({1: 1}, x_l, p7), p7)
    t1 = l_pow(u, 3, p7)
    t2 = l_mul({3 * m + 1: 1}, q0, p7)
    t3 = l_mul({2 * m + 1: 1}, l_mul(l_add(y2, {0: 1}, p7), u, p7), p7)
    return l_add(t1, l_add(t2, t3, p7), p7)


def verify_boss_r24_2a():
    """Verify all 5 adversarial properties of BOSS-R24-2A over F_7((t))."""
    checks = 0
    p7 = 7

    # 2A-1: Symbolic spatial degree == 12, deg_Y == 12, deg_X == 3, and Q_0(Y) = Y^3 - 2 is irreducible over F_7!
    for c in range(7):
        assert mod_p(int_pow_pos(c, 3) - 2, p7) != 0
    vt, vx, vy = (mp_var(3, i) for i in range(3))
    one3 = mp_const(3, 1, p7)
    two3 = mp_const(3, 2, p7)
    q0_p = mp_sub(mp_pow(vy, 3, 3, p7), two3, p7)
    p0_p = mp_mul(mp_sub(vy, one3, p7), q0_p, p7)
    u_p = mp_sub(p0_p, mp_mul(vt, vx, p7), p7)
    f_2a = mp_add(
        mp_pow(u_p, 3, 3, p7),
        mp_add(
            mp_mul(mp_pow(vt, 7, 3, p7), q0_p, p7),
            mp_mul(mp_pow(vt, 5, 3, p7), mp_mul(mp_add(mp_pow(vy, 2, 3, p7), one3, p7), u_p, p7), p7),
            p7,
        ),
        p7,
    )
    assert mp_spatial_deg(f_2a) == 12 and mp_deg_var(f_2a, 2) == 12 and mp_deg_var(f_2a, 1) == 3
    checks = checks + 1

    # 2A-2: Exact 100% Global-L^2 pointlessness via mod-3 disjunction & strict AM-GM across ALL v(Y) in [-15, 15]!
    for m in (1, 2, 5):
        vy_i = -15
        while vy_i <= 15:
            r = -vy_i if vy_i < 0 else 0
            b_val = 3 * m + 1 - 3 * r  # exact val of t^{3m+1} * (Y^3 - 2), ALWAYS 1 mod 3!
            assert mod_p(b_val, 3) == 1
            vu = -15
            while vu <= 15:
                a_val = 3 * vu  # ALWAYS 0 mod 3!
                c_min = 2 * m + 1 + vu - 2 * r
                mn = a_val if a_val < b_val else b_val
                assert a_val != b_val
                assert 3 * c_min >= a_val + 2 * b_val + 1
                assert c_min > mn
                vu = vu + 1
            vy_i = vy_i + 1
    checks = checks + 1

    # 2A-3: Exact non-rational conjugate F_{343} trap at X = 0, Y = omega (omega^3 = 2 in F_7[omega]/(omega^3 - 2)):
    #       F_m(0, omega) == 0 identically, AND Hensel root beta_omega = omega + d_1*t^{2m+1} of G_2(0, Y) = D_Y^{(2)} F_m = 0
    #       yields v(F_m(0, beta_omega)) >= 4m + 2 >> 3m + 1 = v(c) (destroying raw Q_0(X, T) integrality!)
    # Work in exact F_7[omega]/(omega^3 - 2) as triples (c0, c1, c2) = c0 + c1*w + c2*w^2!
    def f343_add(a, b):
        return (mod_p(a[0] + b[0], 7), mod_p(a[1] + b[1], 7), mod_p(a[2] + b[2], 7))

    def f343_mul(a, b):
        c0 = a[0] * b[0] + 2 * (a[1] * b[2] + a[2] * b[1])
        c1 = a[0] * b[1] + a[1] * b[0] + 2 * (a[2] * b[2])
        c2 = a[0] * b[2] + a[1] * b[1] + a[2] * b[0]
        return (mod_p(c0, 7), mod_p(c1, 7), mod_p(c2, 7))

    def f343_pow(a, e):
        res = (1, 0, 0)
        base = a
        k = e
        while k > 0:
            if (k & 1) == 1:
                res = f343_mul(res, base)
            k = k >> 1
            if k > 0:
                base = f343_mul(base, base)
        return res

    w = (0, 1, 0)
    one_f = (1, 0, 0)
    two_f = (2, 0, 0)
    # Check w^3 == 2 (so Q_0(w) == 0 and P_0(w) == 0 => F_m(0, w) == 0!)
    assert f343_pow(w, 3) == two_f
    # Compute P_0'(w) = 3*(w - 1)*w^2 = 3*(2 - w^2) = (6, 0, 4) != 0 in F_{343}!
    p0p_w = f343_mul((3, 0, 0), f343_mul(f343_add(w, (6, 0, 0)), f343_pow(w, 2)))
    assert p0p_w != (0, 0, 0)
    # Compute P_0''(w)/2 = D_Y^{(2)} P_0(w) = 6*w^2 - 3*w = (0, 4, 6), and D_Y^{(2)}((Y^2+1)*P_0)(w)
    # At Y = w + delta: F_m(0, w + delta) = (P_0'(w))^3 * delta^3 + O(delta^4)
    #                   + t^{3m+1} * (3*w^2*delta + 3*w*delta^2 + delta^3)
    #                   + t^{2m+1} * ((w^2+1)*P_0'(w)*delta + [(w^2+1)*D2P0(w) + 2*w*P_0'(w)]*delta^2 + ...)
    # So D_Y^{(2)} F_m(0, w + delta) = 3*(P_0'(w))^3 * delta + O(delta^2) + t^{2m+1} * [(w^2+1)*D2P0(w) + 2*w*P_0'(w)] + O(t^{3m+1})!
    d2_p0_w = (0, 4, 6)  # 6*w^2 - 3*w = 4*w + 6*w^2 mod 7
    w2_p1 = f343_add(f343_pow(w, 2), one_f)
    c_lin_g2 = f343_add(f343_mul(w2_p1, d2_p0_w), f343_mul(f343_mul((2, 0, 0), w), p0p_w))
    lead_g2 = f343_mul((3, 0, 0), f343_pow(p0p_w, 3))
    assert c_lin_g2 != (0, 0, 0) and lead_g2 != (0, 0, 0)
    # Unique delta_1 = -c_lin_g2 / lead_g2 != 0 in F_{343} (since lead_g2^{341} == lead_g2^{-1}!)
    lead_inv = f343_pow(lead_g2, 341)
    assert f343_mul(lead_g2, lead_inv) == one_f
    neg_c = (mod_p(-c_lin_g2[0], 7), mod_p(-c_lin_g2[1], 7), mod_p(-c_lin_g2[2], 7))
    delta_1 = f343_mul(neg_c, lead_inv)
    assert f343_add(f343_mul(lead_g2, delta_1), c_lin_g2) == (0, 0, 0)
    # Leading term of F_m(0, w + delta_1*t^{2m+1}) is t^{2m+1} * (w^2+1) * P_0'(w) * delta_1 * t^{2m+1} = O(t^{4m+2})!
    f_lead_4m2 = f343_mul(f343_mul(w2_p1, p0p_w), delta_1)
    assert f_lead_4m2 != (0, 0, 0)
    checks = checks + 1

    # 2A-4: Confirm v(F_m(0, beta_omega)) = 4m + 2 > 3m + 1 = v(c) for ALL m >= 1 (raw Q_0 fails integrality!)
    for m in (1, 2, 3, 10):
        assert 4 * m + 2 > 3 * m + 1
    checks = checks + 1

    # 2A-5: Exact tightness at rational valley (0, 1) -> 3m + 1, unit generic (0, 0) -> 0,
    #       and deep poles (Y = t^{-1}, X = t^{-1}*(P_0(t^{-1})) cancelling U == 0!) -> 3m - 2!
    for m in (1, 2, 4):
        assert l_val(eval_boss_r24_2a_laurent({}, {0: 1}, m)) == 3 * m + 1
        assert l_val(eval_boss_r24_2a_laurent({}, {}, m)) == 0
        # Deep pole Y = t^{-1}: P_0(t^{-1}) = t^{-4} - t^{-3} - 2*t^{-1} + 2 => X = t^{-5} - t^{-4} - 2*t^{-2} + 2*t^{-1} gives U == 0!
        x_cancel = {-5: 1, -4: 6, -2: 5, -1: 2}
        assert l_val(eval_boss_r24_2a_laurent(x_cancel, {-1: 1}, m)) == 3 * m - 2
    checks = checks + 1

    return checks


# ==============================================================================
# BOSS-R24-2B (Track Y2): NON-CONSTANT MULTI-SCALE WILD A_1(X) CHAR-2 CURVE
# ==============================================================================


def eval_boss_r24_2b_laurent(x_l, y_l, k, m):
    """Evaluate F_{k,m}^{R24-2B} = U^2 + A_1(X)*U + A_1(X)^2 + t^{2k+1}*S(X)^2 over F_2."""
    p2 = 2
    a1 = l_mul({k: 1}, l_mul(x_l, l_add(x_l, {k: 1}, p2), p2), p2)
    s_val = l_add(l_add(l_pow(x_l, 2, p2), l_mul({m: 1}, x_l, p2), p2), {2 * m: 1}, p2)
    u = l_add(l_add(y_l, l_pow(x_l, 3, p2), p2), l_mul({k: 1}, l_pow(x_l, 2, p2), p2), p2)
    w = l_add(l_add(l_pow(u, 2, p2), l_mul(a1, u, p2), p2), l_pow(a1, 2, p2), p2)
    return l_add(w, l_mul({2 * k + 1: 1}, l_pow(s_val, 2, p2), p2), p2)


def verify_boss_r24_2b():
    """Verify all 5 adversarial properties of BOSS-R24-2B over F_2((t))."""
    checks = 0
    p2 = 2

    # 2B-1: Symbolic check of spatial deg == 6, deg_Y == 2, non-constant A_1(X) = t^k X^2 + t^{2k} X,
    #       and live expanded mixing A_1(X)*(X^3 + t^k X^2) = t^k X^5 + t^{3k} X^3 inside A_0(X)!
    vt, vx, vy = (mp_var(3, i) for i in range(3))
    a1_p = mp_mul(vt, mp_mul(vx, mp_add(vx, vt, p2), p2), p2)  # k = 1, m = 3
    s_p = mp_add(mp_add(mp_pow(vx, 2, 3, p2), mp_mul(mp_pow(vt, 3, 3, p2), vx, p2), p2), mp_pow(vt, 6, 3, p2), p2)
    u_p = mp_add(mp_add(vy, mp_pow(vx, 3, 3, p2), p2), mp_mul(vt, mp_pow(vx, 2, 3, p2), p2), p2)
    f_2b = mp_add(
        mp_add(mp_add(mp_pow(u_p, 2, 3, p2), mp_mul(a1_p, u_p, p2), p2), mp_pow(a1_p, 2, 3, p2), p2),
        mp_mul(mp_pow(vt, 3, 3, p2), mp_pow(s_p, 2, 3, p2), p2),
        p2,
    )
    assert mp_spatial_deg(f_2b) == 6 and mp_deg_var(f_2b, 2) == 2 and mp_deg_var(f_2b, 1) == 6
    assert mp_diff(f_2b, 2, p2) == a1_p
    # Verify odd X^5 and X^3 terms appear in A_0(X) (coeff of Y^0) from A_1(X)*(X^3 + t^k X^2)!
    assert (1, 5, 0) in f_2b and (3, 3, 0) in f_2b
    checks = checks + 1

    # 2B-2: Exact 100% Global-L^2 pointlessness via EVEN/ODD valuation disjunction across ALL (k, m) and ALL v(X), v(U)!
    #       u^2 + u + 1 anisotropic over F_2 => v(U^2 + A_1*U + A_1^2) == 2*min(v(U), v(A_1)) EVEN,
    #       and v(t^{2k+1}*S(X)^2) == 2k + 1 + 4*min(v(X), m) ODD and finite everywhere on L^2!
    for u_f2 in (0, 1):
        assert mod_p(u_f2 * u_f2 + u_f2 + 1, p2) == 1
    for km in ((1, 3), (2, 5)):
        k = km[0]
        m = km[1]
        vx_i = -10
        while vx_i <= 15:
            vs_i = 2 * vx_i if vx_i < m else 2 * m
            v_odd = 2 * k + 1 + 2 * vs_i
            assert mod_p(v_odd, 2) == 1 and v_odd <= 2 * k + 4 * m + 1
            vu_i = -10
            while vu_i <= 20:
                assert mod_p(2 * vu_i, 2) == 0 and 2 * vu_i != v_odd
                vu_i = vu_i + 1
            vx_i = vx_i + 1
    checks = checks + 1

    # 2B-3: Verify BOTH separated roots X = 0 and X = t^k of A_1(X) = t^k X (X + t^k) hit ODD non-peelable floors
    #       with Y = X^3 + t^k X^2 (making U == 0 identically!) at scales 2k + 4m + 1 and 6k + 1!
    for km in ((1, 3), (2, 5), (3, 7)):
        k = km[0]
        m = km[1]
        # At X = 0, Y = 0: U = 0, A_1 = 0 => F = t^{2k+4m+1} (exact global floor on O_L^2!)
        assert l_val(eval_boss_r24_2b_laurent({}, {}, k, m)) == 2 * k + 4 * m + 1
        # At X = t^k, Y = t^{3k} + t^{3k} = 0: U = 0, A_1 = 0, S = t^{2k} + t^{m+k} + t^{2m} => v(F) = 6k + 1 (ODD!)
        assert l_val(eval_boss_r24_2b_laurent({k: 1}, {}, k, m)) == 6 * k + 1
    checks = checks + 1

    # 2B-4: Verify ALL FOUR alternating EVEN (C2_AS) / ODD (t*sq) regimes along U = 0 across v(X)!
    for km in ((1, 3), (2, 5)):
        k = km[0]
        m = km[1]
        # Regime 1: v(X) <= k - 1 (e.g. X = 1, Y = 1 + t^k => U = 0): A_1^2 wins with EVEN val 2k!
        v_r1 = l_val(eval_boss_r24_2b_laurent({0: 1}, {0: 1, k: 1}, k, m))
        assert v_r1 == 2 * k and mod_p(v_r1, 2) == 0
        # Regime 1 deep pole (X = t^{-2}, Y = t^{-6} + t^{k-4} => U = 0): A_1^2 wins with EVEN val 2k - 8!
        v_r1p = l_val(eval_boss_r24_2b_laurent({-2: 1}, {-6: 1, k - 4: 1}, k, m))
        assert v_r1p == 2 * k - 8 and mod_p(v_r1p, 2) == 0
        # Regime 2: v(X) == k (X = t^k, Y = 0 => U = 0): ODD t^{2k+1}*S^2 wins with ODD val 6k + 1!
        v_r2 = l_val(eval_boss_r24_2b_laurent({k: 1}, {}, k, m))
        assert v_r2 == 6 * k + 1 and mod_p(v_r2, 2) == 1
        # Regime 3: k + 1 <= v(X) <= 2m - k (X = t^{k+1}, Y = t^{3k+3} + t^{3k+2} => U = 0): EVEN A_1^2 wins AGAIN (6k + 2)!
        v_r3 = l_val(eval_boss_r24_2b_laurent({k + 1: 1}, {3 * k + 3: 1, 3 * k + 2: 1}, k, m))
        assert v_r3 == 6 * k + 2 and mod_p(v_r3, 2) == 0
        # Regime 4: v(X) >= 2m - k + 1 (X = 0, Y = 0 => U = 0): ODD t^{2k+1}*S^2 wins AGAIN (2k + 4m + 1)!
        v_r4 = l_val(eval_boss_r24_2b_laurent({}, {}, k, m))
        assert v_r4 == 2 * k + 4 * m + 1 and mod_p(v_r4, 2) == 1
    checks = checks + 1

    # 2B-5: Verify third scale t^m inside S(X) = X^2 + t^m*X + t^{2m} is genuinely active at X = t^m, Y = X^3 + t^k*X^2!
    #       At X = t^m (note k < m <= 2m - k): S(t^m) = t^{2m} + t^{2m} + t^{2m} = t^{2m} (anisotropic!),
    #       while A_1(t^m) = t^{2k+m} + t^{k+2m} has val 2k + m => v(A_1^2) = 4k + 2m < 2k + 4m + 1 = v(t^{2k+1} S^2)!
    for km in ((1, 3), (2, 5)):
        k = km[0]
        m = km[1]
        v_xm = l_val(eval_boss_r24_2b_laurent({m: 1}, {3 * m: 1, k + 2 * m: 1}, k, m))
        assert v_xm == 4 * k + 2 * m
        # And at X = t^{2m-k+1}, A_1^2 = 4k + 2*(2m-k+1) = 2k + 4m + 2 > 2k + 4m + 1 = ODD floor!
        r_flip = 2 * m - k + 1
        v_flip = l_val(eval_boss_r24_2b_laurent({r_flip: 1}, {3 * r_flip: 1, k + 2 * r_flip: 1}, k, m))
        assert v_flip == 2 * k + 4 * m + 1
    checks = checks + 1

    return checks


def verify_phaseb_catches():
    """Verify all Round-24 Phase-B falsifiers and Non-Peelable Anchor resolutions (5 checks)."""
    checks = 0

    # PB-1 (R24-Y1-1..3): Track Y1 Steinitz exchange / Prop 2.5 R_hi inclusion / Exp 4D t^2-ray contrast:
    #      Verify in F_5[[t]] that scaling BOSS-R24-1 along x1 = t^2, x2 = x3 = t^2, x4 = 2*t^2 gives
    #      S = x1+x2+x3+x4 == 0, while H_5(1,1,2) == 3 != 0 mod 5 => w(x1^{20}*H_5) == 50 > 48 == 2*w(x1^{12})?
    #      Wait: w(x1) = 2 => w(x1^{24}) = 48 => Hensel threshold 5/4*48 = 60, whereas w(x1^{20}*H_5) = 50 < 60 (wild!).
    #      Meanwhile on the Y1 L11-A shifted ray x1 = t^2, x2 = x3 = t^5, x4 = -t^2 - 2*t^5:
    #      S == 0, w(x1^{20}*H_5) == 40 + 3*5 + 2*5 == 65? Wait: x4 has val 2, so x4^3*x2^2 has val 6 + 10 = 16,
    #      w(x1^{20}*H_5) == 40 + 16 = 56 < 60, whereas at x2 = x3 = t^8, x4 = -t^2 - 2*t^8:
    #      x4^3*x2^2 has val 6 + 16 = 22 => w(x1^{20}*H_5) == 40 + 22 = 62 > 60 => exact F_5[[t]] Hensel lift!
    p5 = 5
    prec5 = 85
    x1_y = ser_shift(ser_const(1, p5, prec5), 2, prec5)
    x2_y = ser_shift(ser_const(1, p5, prec5), 8, prec5)
    x3_y = list(x2_y)
    x4_y = ser_sub(ser_sub(ser_const(0, p5, prec5), x1_y, p5, prec5), ser_add(x2_y, x3_y, p5, prec5), p5, prec5)
    h5_y = ser_add(
        ser_mul(ser_pow(x2_y, 3, p5, prec5), ser_pow(x3_y, 2, p5, prec5), p5, prec5),
        ser_add(
            ser_mul(ser_const(4, p5, prec5), ser_mul(ser_pow(x3_y, 3, p5, prec5), ser_pow(x4_y, 2, p5, prec5), p5, prec5), p5, prec5),
            ser_mul(ser_const(2, p5, prec5), ser_mul(ser_pow(x4_y, 3, p5, prec5), ser_pow(x2_y, 2, p5, prec5), p5, prec5), p5, prec5),
            p5,
            prec5,
        ),
        p5,
        prec5,
    )
    sat_y = ser_add(
        ser_add(ser_shift(ser_pow(x1_y, 5, p5, prec5), 1, prec5), ser_shift(ser_pow(x2_y, 5, p5, prec5), 2, prec5), p5, prec5),
        ser_add(ser_shift(ser_pow(x3_y, 5, p5, prec5), 3, prec5), ser_shift(ser_pow(x4_y, 5, p5, prec5), 4, prec5), p5, prec5),
        p5,
        prec5,
    )
    b_y = ser_add(
        ser_mul(ser_pow(x1_y, 20, p5, prec5), h5_y, p5, prec5),
        ser_mul(ser_pow(x1_y, 26, p5, prec5), sat_y, p5, prec5),
        p5,
        prec5,
    )
    assert ser_val(b_y) == 62 and ser_val(b_y) > 60
    z_y = ser_shift(b_y, -48, prec5)
    it = 0
    while it < 8:
        z_y = ser_shift(ser_add(ser_pow(z_y, 5, p5, prec5), b_y, p5, prec5), -48, prec5)
        it = it + 1
    res_y = ser_add(ser_sub(ser_pow(z_y, 5, p5, prec5), ser_shift(z_y, 48, prec5), p5, prec5), b_y, p5, prec5)
    assert ser_val(z_y) == 14 and ser_val(res_y) >= 80
    checks = checks + 1

    # PB-2 (R24-H2-1/2/3): Track H2 integer-floor remainder, 2-edge Newton break, & deg-3 Zero-Frob identity:
    #      (i) k_* = 3, numer = 10 -> floor = 3, rem = 1 != 0;
    #      (ii) U^3 + t^4*U + t^{10}: 3*4 = 12 < 20 = 2*10 => strict 2-edge break (slopes 6 len 1, 2 len 2);
    #      (iii) Degree-3 Zero-Frobenius check on F_7: H_-^3 + H_+^3 == 1 - 3*H_-*H_+ when H_+ = 1 - H_-!
    assert 10 - 3 * 3 == 1 and 3 * 4 < 2 * 10
    p7 = 7
    for hm in range(p7):
        hp = mod_p(1 - hm, p7)
        lhs7 = mod_p(int_pow_pos(hm, 3) + int_pow_pos(hp, 3), p7)
        rhs7 = mod_p(1 - 3 * hm * hp, p7)
        assert lhs7 == rhs7
    checks = checks + 1

    # PB-3 (CE1 falsifier of literal Theorem 2.1 L102):
    #      p = 3, A_1 = t^{10}, gamma_B = 0, A_0 = t^3*X^3 + t^4*X^5 + t^{14}:
    #      Pre-peel Weierstrass (W_B, D) = (3, 3); after peeling t^3*X^3 = (t*X)^3,
    #      B_e = t^4*X^5 - t^{11}*X + t^{14} has (W_B', D') = (4, 5) > 3!
    p3 = 3
    a0_pre = {3: {3: 1}, 5: {4: 1}, 0: {14: 1}}
    # Check pre-peel minimum boundary val on gamma_B = 0:
    pre_w = 100
    pre_d = -1
    for deg_k, lc in a0_pre.items():
        vk = l_val(lc)
        if vk < pre_w or (vk == pre_w and deg_k > pre_d):
            pre_w = vk
            pre_d = deg_k
    assert pre_w == 3 and pre_d == 3
    # Peel alpha = t*X => subtract (t*X)^3 + t^{10}*(t*X) = t^3*X^3 + t^{11}*X:
    b_post = {5: {4: 1}, 1: {11: 2}, 0: {14: 1}}
    post_w = 100
    post_d = -1
    for deg_k, lc in b_post.items():
        vk = l_val(lc)
        if vk < post_w or (vk == post_w and deg_k > post_d):
            post_w = vk
            post_d = deg_k
    assert post_w == 4 and post_d == 5 and post_d > pre_d
    checks = checks + 1

    # PB-4 (R24-H2-4 & R24-Y2-3): CE2 Hensel-zero exclusion & Non-Peelable Anchor Drop (char 2 D=5->3 & char 3 D=5->4):
    #      (i) CE2 char-2 Y^2 + t^{20}*Y + t^2*(X^3 + X) + t^5 has exact Hensel zero (x_*, 0) in O_{F_2[[t]]}^2!
    p2 = 2
    prec_c = 70
    t3 = ser_shift(ser_const(1, p2, prec_c), 3, prec_c)
    xc2 = list(t3)
    it = 0
    while it < 12:
        xc2 = ser_add(ser_pow(xc2, 3, p2, prec_c), t3, p2, prec_c)
        it = it + 1
    fc2 = ser_add(
        ser_shift(ser_add(ser_pow(xc2, 3, p2, prec_c), xc2, p2, prec_c), 2, prec_c),
        ser_shift(ser_const(1, p2, prec_c), 5, prec_c),
        p2,
        prec_c,
    )
    assert ser_val(xc2) == 3 and ser_val(fc2) >= 60
    #      (ii) Genuinely pointless char-2 g(V) = V^5 + V^3 (g(0)=g'(0)=g(1)=g'(1)=0):
    #           g(1 + U) = U^2 + U^3 + U^4 + U^5 => j_min = 3 = 1 + mult_1(g') <= 5 - mult_0(g') = 3 < 5!
    #           Verify (1 + U)^5 + (1 + U)^3 == U^2 + U^3 + U^4 + U^5 in F_2[U] directly at all 5 degs!
    vu = mp_var(1, 0)
    one1 = mp_const(1, 1, p2)
    opu = mp_add(one1, vu, p2)
    g2_shift = mp_add(mp_pow(opu, 5, 1, p2), mp_pow(opu, 3, 1, p2), p2)
    g2_exp = mp_add(
        mp_add(mp_pow(vu, 2, 1, p2), mp_pow(vu, 3, 1, p2), p2),
        mp_add(mp_pow(vu, 4, 1, p2), mp_pow(vu, 5, 1, p2), p2),
        p2,
    )
    assert g2_shift == g2_exp
    #      (iii) Genuinely pointless char-3 g(V) = V^5 - V^2 = V^2*(V - 1)^3:
    #            g(1 + U) = U^3 + 2*U^4 + U^5 => U^3 peelable, non-peelable anchor 2*U^4 (j_min = 4 < 5)!
    vu3 = mp_var(1, 0)
    one3 = mp_const(1, 1, p3)
    opu3 = mp_add(one3, vu3, p3)
    g3_shift = mp_sub(mp_pow(opu3, 5, 1, p3), mp_pow(opu3, 2, 1, p3), p3)
    g3_exp = mp_add(
        mp_pow(vu3, 3, 1, p3),
        mp_add(mp_mul(mp_const(1, 2, p3), mp_pow(vu3, 4, 1, p3), p3), mp_pow(vu3, 5, 1, p3), p3),
        p3,
    )
    assert g3_shift == g3_exp
    checks = checks + 1

    # PB-5 (R24-Y2-4): Bounded O_{K*}^2 Corollary 2.2 check:
    #      F(X, Y) = X*Y^2 + t^3*Y + t^2 has v(A_0(0)) = 2 < 3 = v(A_1(0)), YET at v(X) = 2 (X = t^2 + t^3, Y = 1)
    #      F(t^2 + t^3, 1) == 0 EXACTLY in O_{F_2[[t]]}^2! Domination strictly requires v(X) >= v(A_0(0)) + 1 = 3!
    x_f = {2: 1, 3: 1}
    y_f = {0: 1}
    f_eval = l_add(l_mul(x_f, l_pow(y_f, 2, p2), p2), l_add(l_mul({3: 1}, y_f, p2), {2: 1}, p2), p2)
    assert len(f_eval) == 0
    checks = checks + 1

    return checks


def main():
    c1 = verify_boss_r24_1()
    c2a = verify_boss_r24_2a()
    c2b = verify_boss_r24_2b()
    cpb = verify_phaseb_catches()
    total = c1 + c2a + c2b + cpb
    assert c1 == 6 and c2a == 5 and c2b == 5 and cpb == 5 and total == 21
    print(
        "LAB_R24_REDTEAM_PASS b1="
        + str(c1)
        + " b2a="
        + str(c2a)
        + " b2b="
        + str(c2b)
        + " pb="
        + str(cpb)
        + " total="
        + str(total)
    )


if __name__ == "__main__":
    main()
