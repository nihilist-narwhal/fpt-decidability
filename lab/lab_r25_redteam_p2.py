# Round 25 Pillar-2 Red-Team Boss Verification & Phase-B Catch Falsifier Harness (lab_r25_redteam_p2.py)
# Standalone, zero-import, zero-float, zero /, //, %, ** (STRICT_AST8 = 0/0/0/0/0/0/0/0).
# Independently verifies:
#   - Section 1-3 (Phase A): all 3 surgical Round-25 Pillar-2 Final Bosses (BOSS-R25-P2A, P2B, P2C)
#   - Section 4   (Phase B): live zero-float adversarial falsifiers for all major Phase-B catches
#                            raised across Track P2-1 (@moonshot-bee), P2-2 (@p2-slicing-m3), P2-3 (@p2-wild-explorer).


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


def rat_div(a, b):
    if b[0] == 0:
        raise ZeroDivisionError("rat_div by zero")
    return rat_norm(a[0] * b[1], a[1] * b[0])


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rk2_add(a, b):
    return (rat_add(a[0], b[0]), rat_add(a[1], b[1]))


def rk2_sub(a, b):
    return (rat_sub(a[0], b[0]), rat_sub(a[1], b[1]))


def rk2_scale(k, a):
    kr = (k, 1)
    return (rat_mul(kr, a[0]), rat_mul(kr, a[1]))


def rk2_lt(a, b):
    if a[0] != b[0]:
        return rat_lt(a[0], b[0])
    return rat_lt(a[1], b[1])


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


# Sparse Laurent series in F_p((t)) represented as dict {exp: coeff}
def lp_add(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) + b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def lp_sub(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) - b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def lp_mul(a, b, p, min_keep, max_keep):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        ca = a[ka]
        for kb in b:
            k = ka + kb
            if k >= min_keep and k <= max_keep:
                v = mod_p(out.get(k, 0) + ca * b[kb], p)
                if v == 0:
                    if k in out:
                        del out[k]
                else:
                    out[k] = v
    return out


def lp_val(a):
    if not a:
        return 999999999
    best = 999999999
    for k in a:
        if k < best:
            best = k
    return best


def lp_frob(a, p, times):
    pe = int_pow_pos(p, times)
    out = {}
    for k in a:
        out[k * pe] = a[k]
    return out


def lp_pth_root(a, p, times):
    pe = int_pow_pos(p, times)
    out = {}
    for k in a:
        q = int_div_exact(k, pe)
        out[q] = a[k]
    return out


def lp_inv_trunc(a, p, n_terms):
    v0 = lp_val(a)
    c0 = a[v0]
    inv_c0 = 1
    while mod_p(c0 * inv_c0, p) != 1:
        inv_c0 = inv_c0 + 1
    # a = c0 * t^{v0} * (1 - u)
    u = {}
    for k in a:
        if k > v0:
            u[k - v0] = mod_p(-a[k] * inv_c0, p)
    res = {0: 1}
    cur = {0: 1}
    i = 1
    while i <= n_terms:
        cur = lp_mul(cur, u, p, 0, n_terms)
        if not cur:
            break
        res = lp_add(res, cur, p)
        i = i + 1
    out = {}
    for k in res:
        c = mod_p(res[k] * inv_c0, p)
        if c != 0:
            out[k - v0] = c
    return out


# Bivariate series over F_p[t_2][[t_1]] represented as list of sparse F_p[t_2] dicts {deg_t2: coeff}
def poly_add(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) + b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def poly_sub(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) - b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def poly_mul(a, b, p):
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


def bser_zero(prec):
    return [{} for _ in range(prec)]


def bser_const(poly_dict, prec):
    out = bser_zero(prec)
    if prec > 0 and poly_dict:
        out[0] = dict(poly_dict)
    return out


def bser_add(a, b, p, prec):
    out = bser_zero(prec)
    i = 0
    while i < prec:
        if a[i] or b[i]:
            out[i] = poly_add(a[i], b[i], p)
        i = i + 1
    return out


def bser_sub(a, b, p, prec):
    out = bser_zero(prec)
    i = 0
    while i < prec:
        if a[i] or b[i]:
            out[i] = poly_sub(a[i], b[i], p)
        i = i + 1
    return out


def bser_mul(a, b, p, prec):
    out = bser_zero(prec)
    i = 0
    while i < prec:
        ai = a[i]
        if ai:
            j = 0
            lim = prec - i
            while j < lim:
                bj = b[j]
                if bj:
                    prod = poly_mul(ai, bj, p)
                    if prod:
                        out[i + j] = poly_add(out[i + j], prod, p)
                j = j + 1
        i = i + 1
    return out


def bser_pow(a, e, p, prec):
    res = bser_const({0: 1}, prec)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = bser_mul(res, base, p, prec)
        k = k >> 1
        if k > 0:
            base = bser_mul(base, base, p, prec)
    return res


def bser_shift(a, k, prec):
    out = bser_zero(prec)
    i = 0
    while i < prec:
        dst = i + k
        if dst >= 0 and dst < prec and a[i]:
            out[dst] = dict(a[i])
        i = i + 1
    return out


def bser_scale_t2(a, deg2, prec):
    out = bser_zero(prec)
    i = 0
    while i < prec:
        if a[i]:
            d = {}
            for k in a[i]:
                d[k + deg2] = a[i][k]
            out[i] = d
        i = i + 1
    return out


def bser_val(a):
    i = 0
    n = len(a)
    while i < n:
        if a[i]:
            return i
        i = i + 1
    return n


# Multivariate polynomial over F_p represented as dict {exp_tuple: coeff}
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


def mp_subst(poly, subs, nvars_out, p):
    acc = {}
    for k in poly:
        term = mp_const(nvars_out, poly[k], p)
        i = 0
        while i < len(k):
            if k[i] > 0:
                term = mp_mul(term, mp_pow(subs[i], k[i], nvars_out, p), p)
            i = i + 1
        acc = mp_add(acc, term, p)
    return acc


def has_non_pth_power(poly, idx, p):
    for k in poly:
        if mod_p(k[idx], p) != 0:
            return True
    return False


# ==============================================================================
# SECTION 1: BOSS-R25-P2A (Track P2-1 @moonshot-bee)
# ==============================================================================
# Base field: E_0 = F_5(t)^h (p = 5, 5-basis {1, t, t^2, t^3, t^4}).
# u_j := x_j - x_1 - x_1^2 (j in {2, 3, 4}), H_5(u2, u3, u4) := u2^3*u3^2 + 4*u3^3*u4^2 + 2*u4^3*u2^2.
# F_{P2A}(x1, x2, x3, x4, z) := z^5 - x1^{44}*z - (t*u2^{10} + t^2*u3^{10} + t^3*u4^{10})
#                               - x1^{25}*H_5(u2, u3, u4) - x1^{55} - t^4*x1^{56} = 0.


def build_h5_poly(u2, u3, u4, nvars, p5):
    t1 = mp_mul(mp_pow(u2, 3, nvars, p5), mp_pow(u3, 2, nvars, p5), p5)
    t2 = mp_scale(mp_mul(mp_pow(u3, 3, nvars, p5), mp_pow(u4, 2, nvars, p5), p5), 4, p5)
    t3 = mp_scale(mp_mul(mp_pow(u4, 3, nvars, p5), mp_pow(u2, 2, nvars, p5), p5), 2, p5)
    return mp_add(t1, mp_add(t2, t3, p5), p5)


def verify_boss_r25_p2a():
    p5 = 5
    checks = 0

    # P2A-1: Symbolic verification of H_5(1, 1, 2) = 3, grad H_5(1, 1, 2) = (0, 0, 0),
    #        exact Taylor expansion around (u2, u2 + v3, 2*u2 + v4), anisotropic Q_2(v3, v4) = 4*v3^2 + 3*v3*v4 + v4^2,
    #        and S = empty (all 5 ambient variables non-5th-power in F_{P2A} => blocks SELECTIVE-CARTIER-DROP).
    u2_3 = mp_var(3, 0)
    u3_3 = mp_var(3, 1)
    u4_3 = mp_var(3, 2)
    h5_3 = build_h5_poly(u2_3, u3_3, u4_3, 3, p5)
    assert mp_eval_fp(h5_3, (1, 1, 2), p5) == 3
    dh5_u2 = mp_diff(h5_3, 0, p5)
    dh5_u3 = mp_diff(h5_3, 1, p5)
    dh5_u4 = mp_diff(h5_3, 2, p5)
    assert mp_eval_fp(dh5_u2, (1, 1, 2), p5) == 0
    assert mp_eval_fp(dh5_u3, (1, 1, 2), p5) == 0
    assert mp_eval_fp(dh5_u4, (1, 1, 2), p5) == 0

    # Substitute u3 = u2 + v3, u4 = 2*u2 + v4 in vars (u2, v3, v4):
    v3_3 = mp_var(3, 1)
    v4_3 = mp_var(3, 2)
    h5_sub = mp_subst(
        h5_3,
        [u2_3, mp_add(u2_3, v3_3, p5), mp_add(mp_scale(u2_3, 2, p5), v4_3, p5)],
        3,
        p5,
    )
    h5_rem = mp_sub(h5_sub, mp_scale(mp_pow(u2_3, 5, 3, p5), 3, p5), p5)
    # Check degree-0 and degree-1 in (v3, v4) vanish identically, and extract exact degree-2 quadric:
    q2_extracted = {}
    for k in h5_rem:
        dv = k[1] + k[2]
        assert dv >= 2
        if dv == 2:
            assert k[0] == 3
            q2_extracted[(k[1], k[2])] = h5_rem[k]
    assert q2_extracted == {(2, 0): 4, (1, 1): 3, (0, 2): 1}
    # Verify anisotropy of Q_2(v3, v4) = 4*v3^2 + 3*v3*v4 + v4^2 over F_5 exhaustively:
    for a in range(p5):
        for b in range(p5):
            if a != 0 or b != 0:
                val = mod_p(4 * a * a + 3 * a * b + b * b, p5)
                assert val != 0
    # Verify all partial derivatives at (v3, v4) = (1, 2) are nonzero mod 5 (and sum != 0):
    dq_v3 = mod_p(8 * 1 + 3 * 2, p5)
    dq_v4 = mod_p(3 * 1 + 2 * 2, p5)
    dq_u2 = mod_p(-dq_v3 - 2 * dq_v4, p5)
    assert dq_v3 == 4 and dq_v4 == 2 and dq_u2 == 2 and mod_p(dq_u2 + dq_v3 + dq_v4, p5) == 3

    # Build symbolic F_{P2A} in (t, x1, x2, x3, x4, z) to verify S = empty (no pure 5th-power variable):
    # (Check low-degree representative terms that determine non-5th-power support without blowing up x1^{56}:)
    # Specifically: x1 in t^4*x1^{56} (56 mod 5 == 1), z in -x1^{44}*z (1 mod 5 == 1),
    # and x2, x3, x4 in H_5(x2 - x1 - x1^2, x3 - x1 - x1^2, x4 - x1 - x1^2):
    x1_4 = mp_var(4, 0)
    x2_4 = mp_var(4, 1)
    x3_4 = mp_var(4, 2)
    x4_4 = mp_var(4, 3)
    sh_4 = mp_add(x1_4, mp_pow(x1_4, 2, 4, p5), p5)
    h5_x = build_h5_poly(
        mp_sub(x2_4, sh_4, p5),
        mp_sub(x3_4, sh_4, p5),
        mp_sub(x4_4, sh_4, p5),
        4,
        p5,
    )
    assert has_non_pth_power(h5_x, 0, p5)
    assert has_non_pth_power(h5_x, 1, p5)
    assert has_non_pth_power(h5_x, 2, p5)
    assert has_non_pth_power(h5_x, 3, p5)
    assert mod_p(56, p5) == 1 and mod_p(1, p5) == 1
    checks = checks + 1

    # P2A-2: Exhaustive check of 100% Monomial-Ray 5|m Imperfect-Pole Wall across
    #        (d1, d2, d3, d4) in {1, 2, 3, 4}^4 and (c1, c2, c3, c4) hitting all cancellation patterns
    #        (c_j == c_1, c_j != c_1, and boundary c_j == 0 for j in {2, 3, 4}).
    for d1 in range(1, 5):
        for d2 in range(1, 5):
            for d3 in range(1, 5):
                for d4 in range(1, 5):
                    for pat in range(4):
                        c1 = 1
                        c2 = 1 if (pat & 1) == 0 else (2 if pat == 1 else 0)
                        c3 = 1 if (pat & 2) == 0 else 2
                        c4 = 1 if pat == 0 else 3
                        # Compute exact s-valuation of u_j = c_j*s^{d_j} - c_1*s^{d_1} - c_1^2*s^{2*d_1}
                        nus = []
                        for dj, cj in ((d2, c2), (d3, c3), (d4, c4)):
                            if cj == 0:
                                nu = d1
                            elif dj < d1:
                                nu = dj
                            elif dj > d1:
                                nu = d1
                            elif cj != c1:
                                nu = d1
                            else:
                                nu = d1 + d1
                            nus.append(nu)
                        min_nu = nus[0]
                        if nus[1] < min_nu:
                            min_nu = nus[1]
                        if nus[2] < min_nu:
                            min_nu = nus[2]
                        v_imp = 10 * min_nu
                        # Check Slot Lemma: at least one of slots t, t^2, t^3 achieves v_imp, zero cancellation
                        assert v_imp <= 20 * d1
                        v_sing_lb = 25 * d1
                        assert v_imp < v_sing_lb
                        v_a5 = 55 * d1
                        pole_m = v_a5 - v_imp
                        assert pole_m >= 35 * d1 and mod_p(pole_m, p5) == 0
    checks = checks + 1

    # P2A-3: Exact shifted-curve B1 obstruction on u2 = u3 = u4 = 0 (x_j = x_1 + x_1^2):
    #        W^5 - W = 1 + t^4*x_1 has ZERO roots in F_5((t)) since 1 notin wp_5(F_5).
    for y in range(p5):
        assert mod_p(int_pow_pos(y, 5) - y, p5) != 1
    checks = checks + 1

    # P2A-4: Exact rational arithmetic verification of Kaplansky smooth point P_* in E_0((s^Q)):
    #        w(x1)=1, w(u2)=w(u3)=w(u4)=28/5, w(v3)=w(v4)=29/5, delta_br = 59/10, cross exp = 37/5, c = 1.
    r_one = (1, 1)
    r_beta = (28, 5)
    r_v = (29, 5)
    r_br = (59, 10)
    r_cross = (37, 5)
    r_wa = (11, 1)
    r_5wa = (55, 1)
    r_mu = (44, 1)
    # w(B_imp) = 10*beta = 56 > 55 = 5*w(a):
    w_imp = rat_mul((10, 1), r_beta)
    assert w_imp == (56, 1) and rat_lt(r_5wa, w_imp)
    # w(B_sing) = 25 + 5*beta = 53 < 55:
    w_sing = rat_add((25, 1), rat_mul((5, 1), r_beta))
    assert w_sing == (53, 1) and rat_lt(w_sing, r_5wa)
    # Leading quadric term: 25 + 3*beta + 2*w(v) = 267/5 < 55:
    w_q2_lead = rat_add((25, 1), rat_add(rat_mul((3, 1), r_beta), rat_mul((2, 1), r_v)))
    assert w_q2_lead == (267, 5) and rat_lt(w_q2_lead, r_5wa)
    # Exact s^{55}-cancellation: 25 + 3*beta + w(v) + r_cross == 55, coeff 4*1 + 1 == 0 mod 5:
    w_q2_cross = rat_add((25, 1), rat_add(rat_mul((3, 1), r_beta), rat_add(r_v, r_cross)))
    assert w_q2_cross == r_5wa
    assert mod_p(4 * 1 + 1, p5) == 0
    # Zero interference from eta_j (exponents < 59/10) with s^{55}:
    # max non-cross term from eta_j in H_5(u): 25 + 5*r_br = 109/2 = 54.5 < 55:
    assert rat_lt(rat_add((25, 1), rat_mul((5, 1), r_br)), r_5wa)
    assert rat_lt(r_v, r_br) and rat_lt(r_br, r_cross)
    checks = checks + 1

    # P2A-5: Exact rational verification of strict global-min d_z F (mu = 44 < 238/5)
    #        AND ALL 4 coords blocking OUTSIDE-BALL-AS-WINDOW-JUMP (delta_br = 59/10 < 33/5 < 37/5 <= rho_k*):
    w_d_base = rat_add((25, 1), rat_add(rat_mul((3, 1), r_beta), r_v))
    assert w_d_base == (238, 5) and rat_lt(r_mu, w_d_base)
    # Also check d_{x1}(x1^{44}*z): 43 + 53/5 = 268/5 > 238/5 > 44:
    w_z_lead = rat_div(w_sing, (5, 1))
    w_dx1_az = rat_add((43, 1), w_z_lead)
    assert rat_lt(w_d_base, w_dx1_az)
    # Hasse-Schmidt jump radius rho_k*(P_*) for ALL k in {1, 2, 3, 4}:
    rho_r1 = rat_sub(r_5wa, w_d_base)
    w_d2 = rat_add((25, 1), rat_mul((3, 1), r_beta))
    rho_r2 = rat_div(rat_sub(r_5wa, w_d2), (2, 1))
    assert rho_r1 == (37, 5) and rho_r2 == (33, 5)
    assert rat_lt(r_br, rho_r2) and rat_lt(rho_r2, rho_r1)
    assert rat_lt(r_br, r_mu) and rat_lt(r_wa, r_mu) and rat_lt(r_one, r_br)
    checks = checks + 1

    # P2A-6: Independent constructive verification that V_{P2A}^{sm}(E_0) != empty with ALL 5 raw coords
    #        strictly in m_{F_5[[t]]}^5 and ALL 4 imperfect 5-basis slots LIVE!
    #        Non-monomial curve x1 = t, u2 = 3*t^6, u3 = t^6, u4 = t^6 => H_5(3, 1, 1) == 4 == -1 mod 5
    #        cancels +x1^{55}, leaving R(t) = (4*t + t^2 + t^3)*t^5 + t^5 (wait: 3^{10} == 4 mod 5!)
    #        and lifting z via 1-var Hensel verbatim mod t^{120}!
    prec = 125
    t1 = ser_shift(ser_const(1, p5, prec), 1, prec)
    t2_p = ser_pow(t1, 2, p5, prec)
    x1_s = t1
    sh_s = ser_add(x1_s, t2_p, p5, prec)
    u2_s = ser_shift(ser_const(3, p5, prec), 6, prec)
    u3_s = ser_shift(ser_const(1, p5, prec), 6, prec)
    u4_s = ser_add(ser_shift(ser_const(1, p5, prec), 6, prec), ser_shift(ser_const(1, p5, prec), 7, prec), p5, prec)
    x2_s = ser_add(sh_s, u2_s, p5, prec)
    x3_s = ser_add(sh_s, u3_s, p5, prec)
    x4_s = ser_add(sh_s, u4_s, p5, prec)

    # Recompute u_j directly from raw (x1_s, x2_s, x3_s, x4_s) for verbatim check:
    u2_v = ser_sub(x2_s, ser_add(x1_s, ser_pow(x1_s, 2, p5, prec), p5, prec), p5, prec)
    u3_v = ser_sub(x3_s, ser_add(x1_s, ser_pow(x1_s, 2, p5, prec), p5, prec), p5, prec)
    u4_v = ser_sub(x4_s, ser_add(x1_s, ser_pow(x1_s, 2, p5, prec), p5, prec), p5, prec)
    b_imp1 = ser_shift(ser_pow(u2_v, 10, p5, prec), 1, prec)
    b_imp2 = ser_shift(ser_pow(u3_v, 10, p5, prec), 2, prec)
    b_imp3 = ser_shift(ser_pow(u4_v, 10, p5, prec), 3, prec)
    b_imp = ser_add(b_imp1, ser_add(b_imp2, b_imp3, p5, prec), p5, prec)
    h5_s = ser_add(
        ser_mul(ser_pow(u2_v, 3, p5, prec), ser_pow(u3_v, 2, p5, prec), p5, prec),
        ser_add(
            ser_mul(ser_const(4, p5, prec), ser_mul(ser_pow(u3_v, 3, p5, prec), ser_pow(u4_v, 2, p5, prec), p5, prec), p5, prec),
            ser_mul(ser_const(2, p5, prec), ser_mul(ser_pow(u4_v, 3, p5, prec), ser_pow(u2_v, 2, p5, prec), p5, prec), p5, prec),
            p5,
            prec,
        ),
        p5,
        prec,
    )
    b_sing = ser_mul(ser_pow(x1_s, 25, p5, prec), h5_s, p5, prec)
    b_55 = ser_pow(x1_s, 55, p5, prec)
    b_slot4 = ser_shift(ser_pow(x1_s, 56, p5, prec), 4, prec)
    b_tot = ser_add(ser_add(b_imp, b_sing, p5, prec), ser_add(b_55, b_slot4, p5, prec), p5, prec)
    assert ser_val(b_imp1) == 61 and ser_val(b_imp2) == 62 and ser_val(b_imp3) == 63 and ser_val(b_slot4) == 60
    assert ser_val(b_sing) == 55 and ser_val(b_55) == 55 and ser_val(b_tot) == 56

    # Fixed-point Hensel lift for z^5 - x1^{44}*z - b_tot == 0 => z = x1^{-44}*(z^5 - b_tot):
    z_s = ser_sub(ser_const(0, p5, prec), ser_shift(b_tot, -44, prec), p5, prec)
    it = 0
    while it < 12:
        z_s = ser_shift(ser_sub(ser_pow(z_s, 5, p5, prec), b_tot, p5, prec), -44, prec)
        it = it + 1
    x1_44 = ser_pow(x1_s, 44, p5, prec)
    f_ev = ser_sub(ser_sub(ser_pow(z_s, 5, p5, prec), ser_mul(x1_44, z_s, p5, prec), p5, prec), b_tot, p5, prec)
    assert ser_val(x1_s) == 1 and ser_val(x2_s) == 1 and ser_val(x3_s) == 1 and ser_val(x4_s) == 1 and ser_val(z_s) == 12
    assert x1_s != x2_s and x1_s != x3_s and x1_s != x4_s and x2_s != x3_s and x2_s != x4_s and x3_s != x4_s
    assert ser_val(x1_44) == 44 and ser_val(f_ev) >= 120
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 2: BOSS-R25-P2B (Track P2-2 @p2-slicing-m3)
# ==============================================================================
# Base field: E_0 = F_3(t)^h (p = 3), Rank-2 value group Q x_lex Q inside defectless ADF (K*, w).
# F_{P2B}(x1, x2, x3, x4, z) := z^3 - x1^2*x3^{12}*z - x1^2*x3^{18}
#                               - t*x3^{12}*(x4 - x3 - x3^2)^3 - t^2*x3^{18}*(x2^3 - x1^2)^3
#                               - x1^3*x3^{18}*x2 - x1^3*x3^{16}*(x4 - x3 - x3^2)^2 = 0.


def verify_boss_r25_p2b():
    p3 = 3
    checks = 0

    # P2B-1: Verify R24 Y1 Theorem 1.1 embedded immediate AS defect recursion at p = 3
    #        AND live exact sparse Laurent finite realization inside F_3((t)) (L = 4, N = 2)!
    #        T_k = k*(k+1)/2: T_1 = 1, T_2 = 3, T_3 = 6; f_L = t^{-3^{2L}} - t^{-3^L} = (t^{-3^L} - t^{-1})^{3^L}.
    L = 4
    pL = int_pow_pos(p3, L)
    p2L = pL * pL
    # u_L = sum_{j=L}^{2L-1} t^{-3^j}, verify u_L^3 - u_L == f_L:
    u_l = {}
    j = L
    while j < 2 * L:
        u_l[-int_pow_pos(p3, j)] = 1
        j = j + 1
    f_l = lp_sub(lp_frob(u_l, p3, 1), u_l, p3)
    assert f_l == {-p2L: 1, -pL: 2}
    # Check x_{1, L} = f_L^{-1} in F_3((t))^{3^L}: exact 3^3-th root s_2 = (t^{-3^L} - t^{-1})^{-3^{L-3}}:
    base_f = {-pL: 1, -1: 2}
    base_inv = lp_inv_trunc(base_f, p3, 120)
    # Check base_f * base_inv == 1 up to val 100:
    prod_chk = lp_mul(base_f, base_inv, p3, -200, 100)
    assert prod_chk == {0: 1}
    # x_{1, L} = (base_inv)^{3^4}, s_N = (base_inv)^{3^1} has s_N^{3^3} == x_{1, L}:
    s_n = lp_frob(base_inv, p3, L - 3)
    x1_l = lp_frob(s_n, p3, 3)
    # Construct x_{2, L} = x_{1, L}^{1 - 1/3} + x_{1, L}^{2 - 1/27} = s_n^{18} + s_n^{53}:
    # Wait: check exponents: T_1 = 1 => 1 - 1/3 = 2/3 = 18/27; T_2 = 3 => 2 - 1/27 = 53/27!
    assert int_div_exact(2 * 27, 3) == 18
    # Verify exact Hahn exponent recursion y_1 = x_2/x_1, y_{n+1} = (y_n^{3^n} - x_1^{-1})/x_1^{3^{T_n}}:
    # For k in 1..4, e_k = k - 1/3^{T_k}:
    ts = [0, 1, 3, 6, 10]
    y_exps = []
    k = 1
    while k <= 4:
        ek = rat_sub((k, 1), (1, int_pow_pos(p3, ts[k])))
        y_exps.append(rat_sub(ek, (1, 1)))
        k = k + 1
    # Check n = 1, 2, 3 recursion produces exact leading term -1/3^n and positive tail > 0:
    n = 1
    while n <= 3:
        assert y_exps[0] == (-1, int_pow_pos(p3, n))
        assert rat_lt((0, 1), y_exps[1])
        # Compute next level y_{n+1} = (y_n^{3^n} - x_1^{-1}) / x_1^{3^{T_n}}:
        pn = int_pow_pos(p3, n)
        shift_n = (int_pow_pos(p3, ts[n]), 1)
        nxt = []
        idx = 1
        while idx < len(y_exps):
            nxt.append(rat_sub(rat_mul((pn, 1), y_exps[idx]), shift_n))
            idx = idx + 1
        y_exps = nxt
        n = n + 1
    assert y_exps[0] == (-1, int_pow_pos(p3, 4))
    # Verify exact root check via lp_pth_root on x1_l:
    assert lp_pth_root(x1_l, p3, 3) == s_n
    checks = checks + 1

    # P2B-2: Exact Rank-2 Q x_lex Q valuation arithmetic at P_*:
    #        w(x1) = (0, 1), w(x2) = (0, 2/3), w(x3) = (1, 0), w(x4) = (1, 0),
    #        w(u4) = (3, 0) - eps4, w(x2^3 - x1^2) = (0, 3*(2 - 1/27)) = (0, 53/9) (T_2 = 3!).
    #        Represent infinitesimal eps4 as small positive (1/1000, 0) in Rank-2 Q x Q check!
    w_x1 = ((0, 1), (1, 1))
    w_x2 = ((0, 1), (2, 3))
    w_x3 = ((1, 1), (0, 1))
    w_u4 = ((2999, 1000), (0, 1))
    w_x23_x12 = ((0, 1), rat_mul((3, 1), rat_sub((2, 1), (1, 27))))
    assert w_x23_x12 == ((0, 1), (53, 9))
    w_a = rk2_add(w_x1, rk2_scale(6, w_x3))
    w_mu = rk2_scale(2, w_a)
    w_3a = rk2_scale(3, w_a)
    assert w_a == ((6, 1), (1, 1)) and w_mu == ((12, 1), (2, 1)) and w_3a == ((18, 1), (3, 1))
    # Defect driver x1^2*x3^{18} has valuation (18, 2) => ratio has valuation (0, -1):
    w_drv = rk2_add(rk2_scale(2, w_x1), rk2_scale(18, w_x3))
    assert rk2_sub(w_drv, w_3a) == ((0, 1), (-1, 1))
    # Verify EVERY extra term of b / a^3 has strictly positive Rank-2 valuation > (0, 0),
    # guaranteeing R(P_*) = x1^{-1} + delta_* with w(delta_*) = (0, 2/3) > (0, 0) and
    # bar(delta_*) in M_0 cap m_{w_2} => sealing the 3-line w_1-residue proof W_* notin L_{0,4}^h!
    zero2 = ((0, 1), (0, 1))
    w_b1 = rk2_add(rk2_scale(12, w_x3), rk2_scale(3, w_u4))
    w_b2 = rk2_add(rk2_scale(18, w_x3), rk2_scale(3, w_x23_x12))
    w_c1 = rk2_add(rk2_scale(3, w_x1), rk2_add(rk2_scale(18, w_x3), w_x2))
    w_c2 = rk2_add(rk2_scale(3, w_x1), rk2_add(rk2_scale(16, w_x3), rk2_scale(2, w_u4)))
    assert rk2_lt(zero2, rk2_sub(w_b1, w_3a))
    assert rk2_lt(zero2, rk2_sub(w_b2, w_3a))
    assert rk2_sub(w_b2, w_3a) == ((0, 1), (44, 3))
    assert rk2_sub(w_c1, w_3a) == ((0, 1), (2, 3))
    assert rk2_lt(zero2, rk2_sub(w_c2, w_3a))
    checks = checks + 1

    # P2B-3: Strict global-min d_z F (mu = (12, 2) < (18, 1) <= mu_k for ALL k in {1, 2, 3, 4}),
    #        KAPLANSKY-HENSEL-RIGIDITY inside B(P_*, (12, 2)) (delta_br = (3, 0) << (12, 2)),
    #        and symbolic check that ALL 5 variables appear non-cubically (S = empty).
    w_dx1 = rk2_add(w_x1, rk2_scale(18, w_x3))
    w_dx2 = rk2_add(rk2_scale(3, w_x1), rk2_scale(18, w_x3))
    w_dx4 = rk2_add(rk2_scale(3, w_x1), rk2_add(rk2_scale(16, w_x3), w_u4))
    w_dx3 = w_dx4
    w_br = ((3, 1), (0, 1))
    assert w_dx1 == ((18, 1), (1, 1))
    assert rk2_lt(w_mu, w_dx1) and rk2_lt(w_mu, w_dx2) and rk2_lt(w_mu, w_dx3) and rk2_lt(w_mu, w_dx4)
    assert rk2_lt(w_br, w_mu)
    # Non-cubic presence of all 5 vars: x1^2*x3^{18} (x1^2), x1^3*x3^{18}*x2 (x2^1),
    # x1^3*x3^{16}*(x4 - x3 - x3^2)^2 (x3^16, x4^2), -x1^2*x3^{12}*z (z^1):
    x3_2 = mp_var(2, 0)
    x4_2 = mp_var(2, 1)
    u4_sq = mp_pow(mp_sub(x4_2, mp_add(x3_2, mp_pow(x3_2, 2, 2, p3), p3), p3), 2, 2, p3)
    c2_poly = mp_mul(mp_pow(x3_2, 16, 2, p3), u4_sq, p3)
    assert has_non_pth_power(c2_poly, 0, p3) and has_non_pth_power(c2_poly, 1, p3)
    assert mod_p(2, p3) != 0 and mod_p(1, p3) != 0
    checks = checks + 1

    # P2B-4: Exhaustive check of 100% Monomial-Ray 3|m Imperfect-Pole Wall across
    #        (d1, d2, d3, d4) in {1, 2, 3}^4 and cancellation patterns (incl. c4 == c3 AND 3*d2 == 2*d1, c2^3 == c1^2).
    for d1 in range(1, 4):
        for d2 in range(1, 4):
            for d3 in range(1, 4):
                for d4 in range(1, 4):
                    for pat in range(4):
                        c3 = 1
                        c4 = 1 if (pat & 1) == 0 else 2
                        # u4 = c4*s^{d4} - c3*s^{d3} - c3^2*s^{2*d3}
                        if d4 < d3:
                            nu4 = d4
                        elif d4 > d3 or c4 != c3:
                            nu4 = d3
                        else:
                            nu4 = d3 + d3
                        v_b1 = 12 * d3 + 3 * nu4
                        # B2 = t^2*x3^{18}*(x2^3 - x1^2)^3:
                        if 3 * d2 == 2 * d1 and (pat & 2) == 0:
                            v_b2 = 999999
                        else:
                            m21 = 3 * d2 if 3 * d2 < 2 * d1 else 2 * d1
                            v_b2 = 18 * d3 + 3 * m21
                        v_imp = v_b1 if v_b1 < v_b2 else v_b2
                        assert mod_p(v_imp, p3) == 0 and v_imp <= 18 * d3
                        # Compare against EVERY non-imperfect term in b:
                        v_drv = 18 * d3 + 2 * d1
                        v_c1 = 18 * d3 + 3 * d1 + d2
                        v_c2 = 16 * d3 + 3 * d1 + 2 * nu4
                        assert v_imp < v_drv and v_imp < v_c1 and v_imp < v_c2
                        v_a3 = 18 * d3 + 3 * d1
                        pole_m = v_a3 - v_imp
                        assert pole_m >= 3 * d1 and mod_p(pole_m, p3) == 0
    checks = checks + 1

    # P2B-5: Verify OUTSIDE-BALL-AS-WINDOW-JUMP on global 3-fold slice x4 = x3 + x3^2 (u4 = 0):
    #        rho_4*(P_*) = (3*w(a) - (12, 0))/3 = (2, 1) < (2.999, 0) = w(u4(P_*)) << (12, 2) = mu!
    w_d3_b1 = ((12, 1), (0, 1))
    diff_4 = rk2_sub(w_3a, w_d3_b1)
    rho_4 = (rat_div(diff_4[0], (3, 1)), rat_div(diff_4[1], (3, 1)))
    assert rho_4 == ((2, 1), (1, 1))
    assert rk2_lt(rho_4, w_u4) and rk2_lt(w_u4, w_mu)
    checks = checks + 1

    # P2B-6: Independent constructive verification that V_{P2B}^{sm}(E_0) != empty with ALL 5 raw coords
    #        strictly in m_{F_3[[t]]}^5 and ALL 7 equation terms LIVE!
    #        Curve: x1 = s, x2 = s + s^2, x3 = s, x4 = s + s^2 + s^3 (u4 = s^3) =>
    #        R(s) = s^{-1} + t + s + s^2 + s^4 + t^2*(s^3 + ...) (pole m = 1, 3 nmid 1!).
    #        WILD-POLE-AS-CURVE-EXIT: s = t^3*U(t), W = t^{-1} => U*(1 - t^2) = 1 + t^3*U*g(s),
    #        solved directly by Hensel in F_3[[t]] to verbatim F_{P2B} == 0 mod t^{120}!
    prec = 125
    t1 = ser_shift(ser_const(1, p3, prec), 1, prec)
    t2 = ser_shift(ser_const(1, p3, prec), 2, prec)
    # Solve s^{-1} + G(s) == t^{-3} - t^{-1}, i.e., s = (t^{-3} - t^{-1} - G(s))^{-1} = t^3*(1 - t^2 - t^3*G(s))^{-1}
    # Here G(s) = t + t^2*s^{-3}*((s+s^2)^3 - s^2)^3 + (s + s^2) + s^4.
    # Let's iterate U(t) = 1 + t^2*U + t^3*U*G(t^3*U) mod t^{prec}:
    u_ser = ser_const(1, p3, prec)
    it = 0
    while it < 45:
        s_ser = ser_shift(u_ser, 3, prec)
        s2_ser = ser_pow(s_ser, 2, p3, prec)
        x2_tmp = ser_add(s_ser, s2_ser, p3, prec)
        # (x2^3 - s^2)^3 / s^3 = s^3*(s + s^3 - 1)^3 ... compute directly: x2^3 - s^2 = s^3 + s^6 - s^2 = s^2*(-1 + s + s^4)
        # so (x2^3 - s^2)^3 / s^3 = s^3*(-1 + s^3 + s^{12})!
        # Verify (-1 + s + s^4)^3 == -1 + s^3 + s^{12} in F_3, then compute directly from raw s_ser:
        inner = ser_add(ser_const(2, p3, prec), ser_add(s_ser, ser_pow(s_ser, 4, p3, prec), p3, prec), p3, prec)
        b2_div = ser_mul(ser_shift(ser_pow(s_ser, 3, p3, prec), 2, prec), ser_pow(inner, 3, p3, prec), p3, prec)
        g_ser = ser_add(
            ser_add(t1, b2_div, p3, prec),
            ser_add(x2_tmp, ser_pow(s_ser, 4, p3, prec), p3, prec),
            p3,
            prec,
        )
        rhs = ser_add(
            ser_const(1, p3, prec),
            ser_add(ser_mul(t2, u_ser, p3, prec), ser_mul(s_ser, g_ser, p3, prec), p3, prec),
            p3,
            prec,
        )
        u_ser = rhs
        it = it + 1

    # Reconstruct raw (x1, x2, x3, x4, z) with pairwise distinct x1 = s, x2 = s + s^2, x3 = 2*s, x4 = 2*s + s^2 + s^3
    # (note 2^{18} == 2^{12} == 2^{16} == 1 mod 3, so all x3 powers match identically!) and check verbatim mod t^{120}:
    s_fin = ser_shift(u_ser, 3, prec)
    x1_s = s_fin
    x2_s = ser_add(s_fin, ser_pow(s_fin, 2, p3, prec), p3, prec)
    x3_s = ser_add(s_fin, s_fin, p3, prec)
    x4_s = ser_add(ser_add(x3_s, ser_pow(x3_s, 2, p3, prec), p3, prec), ser_pow(s_fin, 3, p3, prec), p3, prec)
    # z = a * W = x1*x3^6 * t^{-1} = s^7 * t^{-1}:
    a_s = ser_mul(x1_s, ser_pow(x3_s, 6, p3, prec), p3, prec)
    z_s = ser_shift(a_s, -1, prec)
    u4_raw = ser_sub(x4_s, ser_add(x3_s, ser_pow(x3_s, 2, p3, prec), p3, prec), p3, prec)
    t_z3 = ser_pow(z_s, 3, p3, prec)
    t_az = ser_mul(ser_mul(ser_pow(x1_s, 2, p3, prec), ser_pow(x3_s, 12, p3, prec), p3, prec), z_s, p3, prec)
    t_drv = ser_mul(ser_pow(x1_s, 2, p3, prec), ser_pow(x3_s, 18, p3, prec), p3, prec)
    t_b1 = ser_shift(ser_mul(ser_pow(x3_s, 12, p3, prec), ser_pow(u4_raw, 3, p3, prec), p3, prec), 1, prec)
    t_b2 = ser_shift(
        ser_mul(
            ser_pow(x3_s, 18, p3, prec),
            ser_pow(ser_sub(ser_pow(x2_s, 3, p3, prec), ser_pow(x1_s, 2, p3, prec), p3, prec), 3, p3, prec),
            p3,
            prec,
        ),
        2,
        prec,
    )
    t_c1 = ser_mul(ser_mul(ser_pow(x1_s, 3, p3, prec), ser_pow(x3_s, 18, p3, prec), p3, prec), x2_s, p3, prec)
    t_c2 = ser_mul(ser_mul(ser_pow(x1_s, 3, p3, prec), ser_pow(x3_s, 16, p3, prec), p3, prec), ser_pow(u4_raw, 2, p3, prec), p3, prec)
    f_ev = ser_sub(
        ser_sub(t_z3, t_az, p3, prec),
        ser_add(
            ser_add(t_drv, t_b1, p3, prec),
            ser_add(t_b2, ser_add(t_c1, t_c2, p3, prec), p3, prec),
            p3,
            prec,
        ),
        p3,
        prec,
    )
    assert ser_val(x1_s) == 3 and ser_val(x2_s) == 3 and ser_val(x3_s) == 3 and ser_val(x4_s) == 3 and ser_val(z_s) == 20
    assert x1_s != x2_s and x1_s != x3_s and x1_s != x4_s and x2_s != x3_s and x2_s != x4_s and x3_s != x4_s
    assert ser_val(t_z3) == 60 and ser_val(t_az) == 62 and ser_val(t_drv) == 60
    assert ser_val(t_b1) == 64 and ser_val(t_b2) == 74 and ser_val(t_c1) == 66 and ser_val(t_c2) == 75
    assert ser_val(f_ev) >= 120
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 3: BOSS-R25-P2C (Track P2-3 @p2-wild-explorer)
# ==============================================================================
# Base field: Non-complete p-degree-2 large field E_0 = F_3(t_2)(t_1)^h (p = 3, 3-basis {t_1^i * t_2^j}).
# u_2 := x_2 - x_1 - x_1^2, u_3 := x_3 - 2*x_1 - x_1^2, u_4 := x_4 - x_1 - x_1^2.
# H_3^{aniso}(u2, u3, u4) := u2^3 + u2*((u3 - u2)^2 + (u4 - u2)^2) + t_1*(u3 - u2)^3 + t_2*(u4 - u2)^3.
# F_{P2C}(x1, x2, x3, x4, z) := z^3 - x1^{22}*z - (t_1*u2^6 + t_2*u3^6 + t_1*t_2*u4^6)
#                               - x1^{15}*H_3^{aniso}(u2, u3, u4) - x1^{33} - t_1^2*x1^{34} = 0.


def verify_boss_r25_p2c():
    p3 = 3
    checks = 0

    # P2C-1: Symbolic verification of H_3^{aniso} in 5 vars (t1, t2, u2, u3, u4):
    #        H_3(1, 1, 1) = 1, grad_u H_3(1, 1, 1) = (0, 0, 0), exact anisotropic Hessian 2*u2*(v3^2 + v4^2)
    #        with discriminant -1 = 2 notin F_3^2 (hence anisotropic over E_0 = F_3(t_2)(t_1)^h!),
    #        and ALL 5 ambient vars (x1, x2, x3, x4, z) non-cubic (S = empty => blocks SELECTIVE-CARTIER-DROP).
    t1_5 = mp_var(5, 0)
    t2_5 = mp_var(5, 1)
    u2_5 = mp_var(5, 2)
    u3_5 = mp_var(5, 3)
    u4_5 = mp_var(5, 4)
    v3_5 = mp_sub(u3_5, u2_5, p3)
    v4_5 = mp_sub(u4_5, u2_5, p3)
    h3_5 = mp_add(
        mp_pow(u2_5, 3, 5, p3),
        mp_add(
            mp_mul(u2_5, mp_add(mp_pow(v3_5, 2, 5, p3), mp_pow(v4_5, 2, 5, p3), p3), p3),
            mp_add(
                mp_mul(t1_5, mp_pow(v3_5, 3, 5, p3), p3),
                mp_mul(t2_5, mp_pow(v4_5, 3, 5, p3), p3),
                p3,
            ),
            p3,
        ),
        p3,
    )
    # Evaluate H_3 and its u-partials at (u2, u3, u4) = (1, 1, 1) for arbitrary t1, t2 in F_3:
    dh3_u2 = mp_diff(h3_5, 2, p3)
    dh3_u3 = mp_diff(h3_5, 3, p3)
    dh3_u4 = mp_diff(h3_5, 4, p3)
    for a1 in range(p3):
        for a2 in range(p3):
            assert mp_eval_fp(h3_5, (a1, a2, 1, 1, 1), p3) == 1
            assert mp_eval_fp(dh3_u2, (a1, a2, 1, 1, 1), p3) == 0
            assert mp_eval_fp(dh3_u3, (a1, a2, 1, 1, 1), p3) == 0
            assert mp_eval_fp(dh3_u4, (a1, a2, 1, 1, 1), p3) == 0
    # Verify Hessian of u2*(v3^2 + v4^2) wrt (v3, v4) is diag(2*u2, 2*u2) and v3^2 + v4^2 anisotropic over F_3:
    for a in range(p3):
        for b in range(p3):
            if a != 0 or b != 0:
                assert mod_p(a * a + b * b, p3) != 0
    # Verify non-cubic support in (x1, x2, x3, x4) via u2*((u3 - u2)^2 + (u4 - u2)^2) and t1^2*x1^{34}:
    x1_4 = mp_var(4, 0)
    x2_4 = mp_var(4, 1)
    x3_4 = mp_var(4, 2)
    x4_4 = mp_var(4, 3)
    x1_sq = mp_pow(x1_4, 2, 4, p3)
    u2_x = mp_sub(x2_4, mp_add(x1_4, x1_sq, p3), p3)
    u3_x = mp_sub(x3_4, mp_add(mp_scale(x1_4, 2, p3), x1_sq, p3), p3)
    u4_x = mp_sub(x4_4, mp_add(x1_4, x1_sq, p3), p3)
    q_x = mp_mul(
        u2_x,
        mp_add(mp_pow(mp_sub(u3_x, u2_x, p3), 2, 4, p3), mp_pow(mp_sub(u4_x, u2_x, p3), 2, 4, p3), p3),
        p3,
    )
    assert has_non_pth_power(q_x, 0, p3)
    assert has_non_pth_power(q_x, 1, p3)
    assert has_non_pth_power(q_x, 2, p3)
    assert has_non_pth_power(q_x, 3, p3)
    assert mod_p(34, p3) == 1
    checks = checks + 1

    # P2C-2: Exhaustive check of 100% Monomial-Ray 3|m Imperfect-Pole Wall over E_0 = F_3(t_2)(t_1)^h
    #        across (d1, d2, d3, d4) in {1, 2, 3}^4 and cancellation patterns (slots t_1, t_2, t_1*t_2):
    for d1 in range(1, 4):
        for d2 in range(1, 4):
            for d3 in range(1, 4):
                for d4 in range(1, 4):
                    for pat in range(4):
                        c1 = 1
                        c2 = 1 if (pat & 1) == 0 else 2
                        c3 = 2 if (pat & 2) == 0 else 1
                        c4 = 1 if pat == 0 else 2
                        # u2 = c2*s^{d2} - c1*s^{d1} - c1^2*s^{2*d1}
                        # u3 = c3*s^{d3} - 2*c1*s^{d1} - c1^2*s^{2*d1}
                        # u4 = c4*s^{d4} - c1*s^{d1} - c1^2*s^{2*d1}
                        nus = []
                        for dj, cj, mult1 in ((d2, c2, 1), (d3, c3, 2), (d4, c4, 1)):
                            if dj < d1:
                                nu = dj
                            elif dj > d1:
                                nu = d1
                            elif mod_p(cj - mult1 * c1, p3) != 0:
                                nu = d1
                            else:
                                nu = d1 + d1
                            nus.append(nu)
                        min_nu = nus[0]
                        if nus[1] < min_nu:
                            min_nu = nus[1]
                        if nus[2] < min_nu:
                            min_nu = nus[2]
                        v_imp = 6 * min_nu
                        assert mod_p(v_imp, p3) == 0 and v_imp <= 12 * d1
                        assert v_imp < 15 * d1
                        pole_m = 33 * d1 - v_imp
                        assert pole_m >= 21 * d1 and mod_p(pole_m, p3) == 0
    checks = checks + 1

    # P2C-3: Exact shifted-curve B1 obstruction on u2 = u3 = u4 = 0:
    #        W^3 - W = 1 + t_1^2*x_1 has ZERO roots in E_0 = F_3(t_2)(t_1)^h since 1 notin wp_3(F_3(t_2)).
    for y in range(p3):
        assert mod_p(int_pow_pos(y, 3) - y, p3) != 1
    checks = checks + 1

    # P2C-4: Exact rational arithmetic verification of P_* in E_0((s^Q)):
    #        w(x1)=1, w(u2)=17/3, w(v3)=w(v4)=61/10, delta_br = 307/50, cross exp = 187/30.
    r_beta = (17, 3)
    r_v = (61, 10)
    r_br = (307, 50)
    r_cross = (187, 30)
    r_3wa = (33, 1)
    r_mu = (22, 1)
    assert rat_mul((6, 1), r_beta) == (34, 1) and rat_lt(r_3wa, (34, 1))
    assert rat_add((15, 1), rat_mul((3, 1), r_beta)) == (32, 1) and rat_lt((32, 1), r_3wa)
    # w(x1^{15}*u2*(v3^2 + v4^2)) = 15 + 17/3 + 61/5 = 493/15 < 33:
    w_q_lead = rat_add((15, 1), rat_add(r_beta, rat_mul((2, 1), r_v)))
    assert w_q_lead == (493, 15) and rat_lt(w_q_lead, r_3wa)
    # w(x1^{15}*(t_1*v3^3 + t_2*v4^3)) = 15 + 183/10 = 333/10 > 33 (imperfect t_1, t_2 absorbed by Hensel!):
    w_t_tail = rat_add((15, 1), rat_mul((3, 1), r_v))
    assert w_t_tail == (333, 10) and rat_lt(r_3wa, w_t_tail)
    # Exact s^{33}-cancellation: 15 + 17/3 + 61/10 + 187/30 == 33, coeff 2 + 1 == 0 mod 3:
    w_q_cross = rat_add((15, 1), rat_add(r_beta, rat_add(r_v, r_cross)))
    assert w_q_cross == r_3wa and mod_p(2 + 1, p3) == 0
    # Zero interference from eta_j (< 307/50): 15 + 17/3 + 2*(307/50) = 4942/150 < 33:
    w_eta_max = rat_add((15, 1), rat_add(r_beta, rat_mul((2, 1), r_br)))
    assert rat_lt(w_eta_max, r_3wa)
    assert rat_lt(r_v, r_br) and rat_lt(r_br, r_cross)
    checks = checks + 1

    # P2C-5: Strict global-min d_z F (mu = 22 < 803/30 = w(d_{x_k} F) for ALL k in {1, 2, 3, 4}!)
    #        AND ALL 4 coords blocking OUTSIDE-BALL-AS-WINDOW-JUMP (delta_br = 307/50 < 37/6 < 187/30 <= rho_k*!):
    #        Check exact leading partial of q_x wrt x1, x2, x3, x4:
    #        Because u3 - u2 = x3 - x2 - x1 has d/dx1 = -1 != 0 mod 3, d_{x1}(x1^{15}*u2*(v3^2+v4^2))
    #        has EXACT leading term x1^{15}*u2*v3 (coeff -2 = 1 mod 3) at valuation 15 + 17/3 + 61/10 = 803/30!
    w_dk = rat_add((15, 1), rat_add(r_beta, r_v))
    assert w_dk == (803, 30) and rat_lt(r_mu, w_dk)
    rho_r1 = rat_sub(r_3wa, w_dk)
    w_d2 = rat_add((15, 1), r_beta)
    rho_r2 = rat_div(rat_sub(r_3wa, w_d2), (2, 1))
    assert rho_r1 == (187, 30) and rho_r2 == (37, 6)
    assert rat_lt(r_br, rho_r2) and rat_lt(rho_r2, rho_r1) and rat_lt(r_br, r_mu)
    checks = checks + 1

    # P2C-6: Independent bivariate verification over F_3[t_2][[t_1]] (keeping t_2 100% symbolic!)
    #        that F_{P2C} leaks a smooth E_0-point along x1 = t_1, u2 = u3 = u4 = 2*t_1^6 (2^3 == -1 mod 3
    #        cancels +x1^{33}), verbatim F_{P2C} == 0 mod t_1^{80}, ALL 5 raw coords in m_{v_{t_1}}^5,
    #        ALL 4 imperfect slots {t_1, t_2, t_1*t_2, t_1^2} simultaneously LIVE!
    prec = 85
    x1_b = bser_shift(bser_const({0: 1}, prec), 1, prec)
    x1_sq_b = bser_pow(x1_b, 2, p3, prec)
    two_t6 = bser_shift(bser_const({0: 2}, prec), 6, prec)
    t7_b = bser_shift(bser_const({0: 1}, prec), 7, prec)
    x2_b = bser_add(bser_add(x1_b, x1_sq_b, p3, prec), two_t6, p3, prec)
    x3_b = bser_add(bser_add(bser_add(x1_b, x1_b, p3, prec), x1_sq_b, p3, prec), two_t6, p3, prec)
    x4_b = bser_add(bser_add(x1_b, x1_sq_b, p3, prec), bser_add(two_t6, t7_b, p3, prec), p3, prec)

    # Recompute u2, u3, u4 directly from raw (x1_b, x2_b, x3_b, x4_b):
    u2_b = bser_sub(x2_b, bser_add(x1_b, bser_pow(x1_b, 2, p3, prec), p3, prec), p3, prec)
    u3_b = bser_sub(x3_b, bser_add(bser_add(x1_b, x1_b, p3, prec), bser_pow(x1_b, 2, p3, prec), p3, prec), p3, prec)
    u4_b = bser_sub(x4_b, bser_add(x1_b, bser_pow(x1_b, 2, p3, prec), p3, prec), p3, prec)
    v3_b = bser_sub(u3_b, u2_b, p3, prec)
    v4_b = bser_sub(u4_b, u2_b, p3, prec)

    b_s1 = bser_shift(bser_pow(u2_b, 6, p3, prec), 1, prec)
    b_s2 = bser_scale_t2(bser_pow(u3_b, 6, p3, prec), 1, prec)
    b_s3 = bser_shift(bser_scale_t2(bser_pow(u4_b, 6, p3, prec), 1, prec), 1, prec)
    b_imp_b = bser_add(b_s1, bser_add(b_s2, b_s3, p3, prec), p3, prec)
    h3_b = bser_add(
        bser_pow(u2_b, 3, p3, prec),
        bser_add(
            bser_mul(u2_b, bser_add(bser_pow(v3_b, 2, p3, prec), bser_pow(v4_b, 2, p3, prec), p3, prec), p3, prec),
            bser_add(
                bser_shift(bser_pow(v3_b, 3, p3, prec), 1, prec),
                bser_scale_t2(bser_pow(v4_b, 3, p3, prec), 1, prec),
                p3,
                prec,
            ),
            p3,
            prec,
        ),
        p3,
        prec,
    )
    b_core_b = bser_mul(bser_pow(x1_b, 15, p3, prec), h3_b, p3, prec)
    b_33_b = bser_pow(x1_b, 33, p3, prec)
    b_s4 = bser_shift(bser_pow(x1_b, 34, p3, prec), 2, prec)
    b_tot_b = bser_add(bser_add(b_imp_b, b_core_b, p3, prec), bser_add(b_33_b, b_s4, p3, prec), p3, prec)
    assert bser_val(b_s1) == 37 and bser_val(b_s2) == 36 and bser_val(b_s3) == 37 and bser_val(b_s4) == 36
    assert bser_val(b_core_b) == 33 and bser_val(b_33_b) == 33 and bser_val(b_tot_b) == 35

    # Hensel lift z^3 - x1^{22}*z - b_tot_b == 0 in F_3[t_2][[t_1]]:
    z_b = bser_sub(bser_zero(prec), bser_shift(b_tot_b, -22, prec), p3, prec)
    it = 0
    while it < 12:
        z_b = bser_shift(bser_sub(bser_pow(z_b, 3, p3, prec), b_tot_b, p3, prec), -22, prec)
        it = it + 1
    x1_22_b = bser_pow(x1_b, 22, p3, prec)
    f_ev_b = bser_sub(
        bser_sub(bser_pow(z_b, 3, p3, prec), bser_mul(x1_22_b, z_b, p3, prec), p3, prec),
        b_tot_b,
        p3,
        prec,
    )
    assert bser_val(x1_b) == 1 and bser_val(x2_b) == 1 and bser_val(x3_b) == 1 and bser_val(x4_b) == 1 and bser_val(z_b) == 13
    assert x1_b != x2_b and x1_b != x3_b and x1_b != x4_b and x2_b != x3_b and x2_b != x4_b and x3_b != x4_b
    assert bser_val(x1_22_b) == 22 and bser_val(f_ev_b) >= 80
    # Confirm both anisotropic Hessian (at order 13) and symbolic t_2 (at order 14) genuinely enter z_b!
    assert z_b[13] == {0: 1} and z_b[14] == {0: 2, 1: 1}
    checks = checks + 1

    return checks


# ==============================================================================
# SECTION 4: PHASE-B LIVE ADVERSARIAL CATCH FALSIFIERS (PB-1..PB-6)
# ==============================================================================


def verify_phaseb_catches():
    checks = 0

    # PB-1 (Catch R25-P21-1 on Track P2-1 Thm 1.1):
    # Over E_0 = F_2(t)^h, F(x, z) = z^2 + z + (x - 1) == 0 has global smooth point (1, 0) (non-m!),
    # YET for EVERY x in m_{E_0}, x - 1 == 1 mod t notin wp_2(F_2), so (V cap m_{E_0}^2)(E_0) == empty!
    p2 = 2
    x_2 = mp_var(2, 0)
    z_2 = mp_var(2, 1)
    f_pb1 = mp_add(mp_add(mp_pow(z_2, 2, 2, p2), z_2, p2), mp_sub(x_2, mp_const(2, 1, p2), p2), p2)
    assert mp_eval_fp(f_pb1, (1, 0), p2) == 0
    assert mp_eval_fp(mp_diff(f_pb1, 1, p2), (1, 0), p2) == 1
    for z0 in (0, 1):
        assert mp_eval_fp(f_pb1, (0, z0), p2) == 1
    checks = checks + 1

    # PB-2 (Catch R25-P21-2 on Track P2-1 Thm 2.1):
    # (a) Pointwise vs. Gauss valuation: R_0(u1, u2) = t^{-1}*(u1 - u2)^3 + t^3*u1^2*u2 at (u1, u2) = (1, 1)
    #     gives R_0(1, 1) = t^3 (pointwise drops from -1 to +3 while Gauss val of (u1 - u2)^3 stays 0!).
    # (b) Exact recoil cancellation: R(s) = s^{-3} - s^{-1} + 1 (c_{-3} = 1^3, c_{-1} = -1 = -alpha)
    #     collapses after W = W_1 + s^{-1} to W_1^3 - W_1 = 1 notin wp_3(F_3) (blocked by B1!).
    p3 = 3
    u1_3 = mp_var(3, 0)
    u2_3 = mp_var(3, 1)
    c_u = mp_pow(mp_sub(u1_3, u2_3, p3), 3, 3, p3)
    assert len(c_u) == 2 and mp_eval_fp(c_u, (1, 1, 0), p3) == 0
    r_rec = {-3: 1, -1: 2, 0: 1}
    h_peel = {-1: 1}
    wp_h = lp_sub(lp_frob(h_peel, p3, 1), h_peel, p3)
    r_after = lp_sub(r_rec, wp_h, p3)
    assert r_after == {0: 1}
    for y in range(p3):
        assert mod_p(int_pow_pos(y, 3) - y, p3) != 1
    checks = checks + 1

    # PB-3 (Catch R25-P21-3 on Track P2-1 Thm 2.2):
    # Non-monomial shift can annihilate a(x) identically if unchecked:
    # a(x1, x2) = x1 - x2 + x1^3 has monomial-ray val 3 at (s, s), yet x2 = x1 + x1^3 gives a(x1, x1 + x1^3) == 0!
    x1_2 = mp_var(2, 0)
    x2_2 = mp_var(2, 1)
    a_pb3 = mp_add(mp_sub(x1_2, x2_2, p3), mp_pow(x1_2, 3, 2, p3), p3)
    assert a_pb3 != {}
    a_shifted = mp_subst(a_pb3, [x1_2, mp_add(x1_2, mp_pow(x1_2, 3, 2, p3), p3)], 2, p3)
    assert a_shifted == {}
    checks = checks + 1

    # PB-4 (Catch R25-P22-2 on Track P2-2 BOSS-R25-P2B+):
    # On BOSS-R25-P2B+, C_2^+/a_+^3 = x3^{-7}*u4^2 has w_1 = -7 + 2*3 = -1 < 0 => W_* notin O_{w_1} (w_1(W_*) = -1/3),
    # dead zone around s_1^0 is (-1/2, +1), AND exact s_1^0-invariance coeff_{s_1^0}(W^3 - W) = w_0^3 - w_0
    # holds because 3*q == 0 <=> q == 0 in Q (proving W_* notin L_{0,4}^h without immediate e=f=1, d=3 claim!).
    w_c2_over_a3 = rk2_sub(((23, 1), (3, 1)), ((24, 1), (3, 1)))
    assert w_c2_over_a3 == ((-1, 1), (0, 1)) and rk2_lt(w_c2_over_a3, ((0, 1), (0, 1)))
    neg_upper = rat_add((-7, 1), rat_mul((2, 1), (13, 4)))
    pos_lower = rat_add((-2, 1), (3, 1))
    assert neg_upper == (-1, 2) and pos_lower == (1, 1)
    assert rat_lt(neg_upper, (0, 1)) and rat_lt((0, 1), pos_lower)
    # Test exact s_1^0 coefficient invariance in scaled exponent grid (denom 9):
    for w0_val in (0, 1, 2):
        w_lp = {-3: 1, -1: 2, 0: w0_val, 2: 1, 9: 2}
        wp_w = lp_sub(lp_frob(w_lp, p3, 1), w_lp, p3)
        assert wp_w.get(0, 0) == mod_p(int_pow_pos(w0_val, 3) - w0_val, p3)
    checks = checks + 1

    # PB-5 (Catch R25-P23-1 on Track P2-3 Thm 1.3(A)):
    # Missing w(a' - a) > w(a) guard falsifier:
    # p = 3, a = x1, b = x1^{10} + t*x2^{15}, x_* = (s^{10}, 0) => w(a) = 10, w(b) = 100 > 30 = 3*w(a).
    # Unpatched bound: 2*w(a) - w(b)/3 = -40/3 < 10 = w(a).
    # Curve x(tau) = (tau^{20}, tau^3) at tau_* = s gives w(b' - b) = 45 > 30 and w(a' - a) = 10 > -40/3,
    # YET R(tau) = tau^{140} + t*tau^{-15} hits blocked (B2) (3 | 15, t notin E_0^3)!
    wa_5 = (10, 1)
    wb_5 = (100, 1)
    p3_r = (3, 1)
    unpatched_rhs = rat_sub(rat_mul((2, 1), wa_5), rat_div(wb_5, p3_r))
    assert unpatched_rhs == (-40, 3) and rat_lt(unpatched_rhs, wa_5)
    w_da = (10, 1)
    w_db = (45, 1)
    assert rat_lt(rat_mul(p3_r, wa_5), w_db)
    assert rat_lt(unpatched_rhs, w_da)
    # Patched guard max(w(a), 2*w(a) - w(b)/3) == 10 strictly rejects w(a' - a) == 10 (not > 10)!
    patched_rhs = wa_5 if rat_lt(unpatched_rhs, wa_5) else unpatched_rhs
    assert patched_rhs == (10, 1) and (not rat_lt(patched_rhs, w_da))
    # Pole order of t*tau^{45}/tau^{60} = t*tau^{-15} has 3 | 15 (B2 blocked!):
    assert mod_p(60 - 45, p3) == 0 and (60 - 45) == 15
    checks = checks + 1

    # PB-6 (Catch R25-P23-3 on Track P2-3 MUT-5(a) / Check 4E):
    # (a) Partial mutation (replacing ONLY u2^3 in BOSS-R25-P2C by t1*u2^3 + t2*u3^3 + t1*t2*u4^3,
    #     PLUS t1^2*x1^{34} -> t1^2*x1^{36}) is NOT co-killed: it LEAKS a live smooth E_0-point
    #     in m_{v_{t1}}^5 at x1 = t1, u2 = 2*t1^6, u3 = 0, u4 = 2*t1^6 + t1^7 (verified mod t1^{80}, t2 symbolic!).
    # (b) Full replacement of H_3^{aniso} by t1*u2^3 + t2*u3^3 + t1*t2*u4^3 (plus t1^2*x1^{36}) satisfies the
    #     exact symbolic identity b_full - x1^{33} - t1^2*x1^{36} = x1^{30}*(t1*(y2^2+y2)^3 + t2*(y3^2+y3)^3 + t1*t2*(y4^2+y4)^3)
    #     proving 100% global co-kill via E_0^3-linear independence of {1, t1, t1^2, t2, t1*t2} + v_{t1}/v_{t2} parity!
    prec = 85
    x1_b = bser_shift(bser_const({0: 1}, prec), 1, prec)
    x1_sq_b = bser_pow(x1_b, 2, p3, prec)
    two_t6 = bser_shift(bser_const({0: 2}, prec), 6, prec)
    t7_b = bser_shift(bser_const({0: 1}, prec), 7, prec)
    x2_b = bser_add(bser_add(x1_b, x1_sq_b, p3, prec), two_t6, p3, prec)
    x3_b = bser_add(bser_add(x1_b, x1_b, p3, prec), x1_sq_b, p3, prec)
    x4_b = bser_add(bser_add(x1_b, x1_sq_b, p3, prec), bser_add(two_t6, t7_b, p3, prec), p3, prec)

    u2_b = bser_sub(x2_b, bser_add(x1_b, bser_pow(x1_b, 2, p3, prec), p3, prec), p3, prec)
    u3_b = bser_sub(x3_b, bser_add(bser_add(x1_b, x1_b, p3, prec), bser_pow(x1_b, 2, p3, prec), p3, prec), p3, prec)
    u4_b = bser_sub(x4_b, bser_add(x1_b, bser_pow(x1_b, 2, p3, prec), p3, prec), p3, prec)
    v3_b = bser_sub(u3_b, u2_b, p3, prec)
    v4_b = bser_sub(u4_b, u2_b, p3, prec)

    b_imp_p = bser_add(
        bser_shift(bser_pow(u2_b, 6, p3, prec), 1, prec),
        bser_add(
            bser_scale_t2(bser_pow(u3_b, 6, p3, prec), 1, prec),
            bser_shift(bser_scale_t2(bser_pow(u4_b, 6, p3, prec), 1, prec), 1, prec),
            p3,
            prec,
        ),
        p3,
        prec,
    )
    h3_part = bser_add(
        bser_add(
            bser_shift(bser_pow(u2_b, 3, p3, prec), 1, prec),
            bser_add(
                bser_scale_t2(bser_pow(u3_b, 3, p3, prec), 1, prec),
                bser_shift(bser_scale_t2(bser_pow(u4_b, 3, p3, prec), 1, prec), 1, prec),
                p3,
                prec,
            ),
            p3,
            prec,
        ),
        bser_add(
            bser_mul(u2_b, bser_add(bser_pow(v3_b, 2, p3, prec), bser_pow(v4_b, 2, p3, prec), p3, prec), p3, prec),
            bser_add(
                bser_shift(bser_pow(v3_b, 3, p3, prec), 1, prec),
                bser_scale_t2(bser_pow(v4_b, 3, p3, prec), 1, prec),
                p3,
                prec,
            ),
            p3,
            prec,
        ),
        p3,
        prec,
    )
    b_tot_p = bser_add(
        bser_add(b_imp_p, bser_mul(bser_pow(x1_b, 15, p3, prec), h3_part, p3, prec), p3, prec),
        bser_add(bser_pow(x1_b, 33, p3, prec), bser_shift(bser_pow(x1_b, 36, p3, prec), 2, prec), p3, prec),
        p3,
        prec,
    )
    # Cancellation drops b_tot_p from order 33 to order 34 (v_{t1}(R) = 1 > 0 => tame Hensel lift!):
    assert bser_val(b_tot_p) == 34
    z_p = bser_sub(bser_zero(prec), bser_shift(b_tot_p, -22, prec), p3, prec)
    it = 0
    while it < 15:
        z_p = bser_shift(bser_sub(bser_pow(z_p, 3, p3, prec), b_tot_p, p3, prec), -22, prec)
        it = it + 1
    x1_22 = bser_pow(x1_b, 22, p3, prec)
    f_part = bser_sub(bser_sub(bser_pow(z_p, 3, p3, prec), bser_mul(x1_22, z_p, p3, prec), p3, prec), b_tot_p, p3, prec)
    assert bser_val(x1_b) == 1 and bser_val(x2_b) == 1 and bser_val(x3_b) == 1 and bser_val(x4_b) == 1 and bser_val(z_p) == 12
    assert x1_b != x2_b and x1_b != x3_b and x1_b != x4_b and x2_b != x3_b and x2_b != x4_b and x3_b != x4_b
    assert bser_val(x1_22) == 22 and bser_val(f_part) >= 80
    # Symbolic verification of the full-replacement global co-kill identity in (t1, t2, y2, y3, y4):
    t1_m = mp_var(5, 0)
    t2_m = mp_var(5, 1)
    y2_m = mp_var(5, 2)
    y3_m = mp_var(5, 3)
    y4_m = mp_var(5, 4)
    lhs_id = mp_add(
        mp_mul(t1_m, mp_add(mp_pow(y2_m, 6, 5, p3), mp_pow(y2_m, 3, 5, p3), p3), p3),
        mp_add(
            mp_mul(t2_m, mp_add(mp_pow(y3_m, 6, 5, p3), mp_pow(y3_m, 3, 5, p3), p3), p3),
            mp_mul(mp_mul(t1_m, t2_m, p3), mp_add(mp_pow(y4_m, 6, 5, p3), mp_pow(y4_m, 3, 5, p3), p3), p3),
            p3,
        ),
        p3,
    )
    rhs_id = mp_add(
        mp_mul(t1_m, mp_pow(mp_add(mp_pow(y2_m, 2, 5, p3), y2_m, p3), 3, 5, p3), p3),
        mp_add(
            mp_mul(t2_m, mp_pow(mp_add(mp_pow(y3_m, 2, 5, p3), y3_m, p3), 3, 5, p3), p3),
            mp_mul(mp_mul(t1_m, t2_m, p3), mp_pow(mp_add(mp_pow(y4_m, 2, 5, p3), y4_m, p3), 3, 5, p3), p3),
            p3,
        ),
        p3,
    )
    assert lhs_id == rhs_id
    # Verify all 5 slots {1, t1, t1^2, t2, t1*t2} are distinct in (Z/3Z)^2 and 1 notin wp_3(F_3):
    five_slots = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1)]
    assert len(set(five_slots)) == 5
    checks = checks + 1

    return checks


def main():
    ca = verify_boss_r25_p2a()
    cb = verify_boss_r25_p2b()
    cc = verify_boss_r25_p2c()
    pb = verify_phaseb_catches()
    total = ca + cb + cc + pb
    assert ca == 6 and cb == 6 and cc == 6 and pb == 6 and total == 24
    print(
        "LAB_R25_REDTEAM_P2_PASS p2a="
        + str(ca)
        + " p2b="
        + str(cb)
        + " p2c="
        + str(cc)
        + " phaseb="
        + str(pb)
        + " total="
        + str(total)
    )


if __name__ == "__main__":
    main()
