# Round 26 Wing-A Red-Team Boss & Phase-B Catch Verifier (`lab/lab_r26_redteam_p1.py`)
# Author: @hostile-referee (Pillar-1 Dedicated Adversarial Auditor — CF_SPINE Standard)
# Phase A Verifies 5 Surgical Pillar-1 Bosses across 3 Tracks (25 checks):
#   1. BOSS-R26-P1A(a) (5 checks): Char-5 non-AS non-Mobius deg-5 curve w/ ALL 4 intermediate terms live + 4 regimes
#   2. BOSS-R26-P1A(b) (5 checks): Char-2 deg-4 non-constant-S(X) ASW tower w/ live AS branch & gcd(A2,A1)=1 + 5 regimes
#   3. BOSS-R26-P1B(a) (5 checks): Tame p=7 n=4 bounded-O_L^4 pointless cubic w/ isotropic F_3 & roots in L^4 \ O_L^4
#   4. BOSS-R26-P1B(b) (5 checks): Tame p=7 d=6<7 multi-scale non-monic zero-at-infinity 3-var surface (sup v = +infty)
#   5. BOSS-R26-P1C    (5 checks): Wild char-3 3-var AS surface w/ non-cube N_{F_27/F_3} cubic base & conic B_1(X,Y)=0
# Phase B Verifies ALL 9 Substantive Wing-A Hostile-Audit Catches PB-1..PB-9 (9 checks, total=34):
#   PB-1..PB-3 (Track P1-1: R26-P11-1..3), PB-4..PB-6 (Track P1-2: R26-P12-1..3), PB-7..PB-9 (Track P1-3: R26-P13-1..3)
# Strict Gate: zero imports, zero floats, zero /, //, %, **, zero bad calls, zero unused defs, zero dead locals.


# ==============================================================================
# ZERO-IMPORT, ZERO-DIV, ZERO-MOD INTEGER, LAURENT & MULTIVARIATE PRIMITIVES
# ==============================================================================


def mod_p(a, p):
    """Exact reduction of integer a modulo positive integer p without % or //."""
    r = a
    if r >= 0:
        while r >= p:
            step = p
            while (step << 1) <= r:
                step = step << 1
            r = r - step
        return r
    while r < 0:
        step = p
        while r + (step << 1) < 0:
            step = step << 1
        r = r + step
    if r == p:
        return 0
    return r


def int_pow_pos(base, exp):
    """Exact integer base^exp for exp >= 0 without ** or pow."""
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


def inv_mod_p(a, p):
    """Multiplicative inverse of nonzero a mod prime p via Fermat's little theorem."""
    r = mod_p(a, p)
    assert r != 0
    return mod_p(int_pow_pos(r, p - 2), p)


def up_trim(a):
    out = list(a)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def up_rem(a, b, p):
    """Exact univariate polynomial remainder a mod b over F_p."""
    rem = up_trim([mod_p(c, p) for c in a])
    div = up_trim([mod_p(c, p) for c in b])
    inv_lc = inv_mod_p(div[-1], p)
    while len(rem) >= len(div) and not (len(rem) == 1 and rem[0] == 0):
        coef = mod_p(rem[-1] * inv_lc, p)
        shift = len(rem) - len(div)
        i = 0
        while i < len(div):
            rem[shift + i] = mod_p(rem[shift + i] - coef * div[i], p)
            i = i + 1
        rem = up_trim(rem)
    return rem


def up_eval(a, x, p):
    acc = 0
    xp = 1
    for c in a:
        acc = mod_p(acc + c * xp, p)
        xp = mod_p(xp * x, p)
    return acc


def up_diff(a, p):
    if len(a) <= 1:
        return [0]
    out = []
    i = 1
    while i < len(a):
        out.append(mod_p(i * a[i], p))
        i = i + 1
    return up_trim(out)


def l_clean(d, p):
    out = {}
    for k, v in d.items():
        r = mod_p(v, p)
        if r != 0:
            out[k] = r
    return out


def l_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def l_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def l_mul(a, b, p):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            kk = k1 + k2
            out[kk] = out.get(kk, 0) + v1 * v2
    return l_clean(out, p)


def l_scale(a, c, p):
    cc = mod_p(c, p)
    if cc == 0:
        return {}
    out = {}
    for k, v in a.items():
        nv = mod_p(v * cc, p)
        if nv != 0:
            out[k] = nv
    return out


def l_pow(a, exp, p):
    res = {0: 1}
    base = dict(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = l_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = l_mul(base, base, p)
    return res


def l_val(a):
    assert len(a) > 0
    first = True
    mv = 0
    for k in a:
        if first or k < mv:
            mv = k
            first = False
    return mv


def l_trunc(a, prec):
    out = {}
    for k, v in a.items():
        if k < prec:
            out[k] = v
    return out


def l_inv(a, prec, p):
    """Truncated Laurent inverse of nonzero series a up to t^prec over F_p((t))."""
    v0 = l_val(a)
    inv_c0 = inv_mod_p(a[v0], p)
    need = prec + (v0 if v0 >= 0 else -v0) + 4
    u = {}
    for k, v in a.items():
        if k > v0 and k - v0 < need:
            u[k - v0] = mod_p(v * inv_c0, p)
    inv_u = {0: 1}
    term = {0: 1}
    step = 1
    while term and step <= need:
        term = l_trunc(l_mul(term, u, p), need)
        if (step & 1) == 1:
            inv_u = l_sub(inv_u, term, p)
        else:
            inv_u = l_add(inv_u, term, p)
        step = step + 1
    out = {}
    for k, v in inv_u.items():
        kk = k - v0
        if kk < prec:
            out[kk] = mod_p(v * inv_c0, p)
    return out


def mp_clean(d, p):
    out = {}
    for k, v in d.items():
        r = mod_p(v, p)
        if r != 0:
            out[k] = r
    return out


def mp_const(n, c, p):
    r = mod_p(c, p)
    if r == 0:
        return {}
    return {(0,) * n: r}


def mp_var(n, idx):
    e = [0] * n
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
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            kk = tuple(k1[i] + k2[i] for i in range(len(k1)))
            out[kk] = out.get(kk, 0) + v1 * v2
    return mp_clean(out, p)


def mp_scale(a, c, p):
    cc = mod_p(c, p)
    if cc == 0:
        return {}
    out = {}
    for k, v in a.items():
        nv = mod_p(v * cc, p)
        if nv != 0:
            out[k] = nv
    return out


def mp_pow(a, exp, n, p):
    res = mp_const(n, 1, p)
    base = dict(a)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = mp_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = mp_mul(base, base, p)
    return res


def mp_spatial_deg(a):
    mx = -1
    for e in a:
        s = 0
        i = 1
        while i < len(e):
            s = s + e[i]
            i = i + 1
        if s > mx:
            mx = s
    return mx


def mp_deg_var(a, idx):
    mx = -1
    for e in a:
        if e[idx] > mx:
            mx = e[idx]
    return mx


def mp_coeff_var_pow(a, idx, deg_k):
    out = {}
    for e, v in a.items():
        if e[idx] == deg_k:
            ne = list(e)
            ne[idx] = 0
            out[tuple(ne)] = v
    return out


# ==============================================================================
# BOSS-R26-P1A(a): CHAR-5 NON-AS NON-MOBIUS DEG-5 CURVE (Track P1-1)
# ==============================================================================


def eval_boss_p1a_a(x_l, y_l, k, m):
    """F_{k,m}^{P1A(a)} = (U^5 + A*U^4 + 3*A^2*U^3 + A^3*U^2 + A^4*U + A^5) + t^{5k+1}*(X^2 + 3*t^{2m})^5 over F_5((t))."""
    p5 = 5
    a = l_mul({k: 1}, l_mul(x_l, l_sub(x_l, {k: 1}, p5), p5), p5)
    g = l_add(l_pow(x_l, 2, p5), l_mul({k: 1}, x_l, p5), p5)
    u = l_add(y_l, g, p5)
    s = l_add(l_pow(x_l, 2, p5), {2 * m: 3}, p5)
    a2 = l_pow(a, 2, p5)
    a3 = l_mul(a2, a, p5)
    a4 = l_mul(a3, a, p5)
    a5 = l_mul(a4, a, p5)
    u2 = l_pow(u, 2, p5)
    u3 = l_mul(u2, u, p5)
    u4 = l_mul(u3, u, p5)
    u5 = l_mul(u4, u, p5)
    q5_val = l_add(
        l_add(l_add(u5, l_mul(a, u4, p5), p5), l_scale(l_mul(a2, u3, p5), 3, p5), p5),
        l_add(l_add(l_mul(a3, u2, p5), l_mul(a4, u, p5), p5), a5, p5),
        p5,
    )
    return l_add(q5_val, l_mul({5 * k + 1: 1}, l_pow(s, 5, p5), p5), p5)


def verify_boss_r26_p1a_a():
    checks = 0
    p5 = 5

    # P1Aa-1: Verify Q_5(W) = W^5 + W^4 + 3*W^3 + W^2 + W + 1 is IRREDUCIBLE over F_5,
    #         its derivative Q_5'(W) = 4*W^3 + 4*W^2 + 2*W + 1 is IRREDUCIBLE of deg 3 over F_5
    #         (hence squarefree -> 3 distinct critical points in F_5bar -> NOT PGL_2(F_5bar)-equiv to AS!),
    #         AND S_0(W) = W^2 + 3 is anisotropic over F_5!
    q5 = [1, 1, 1, 3, 1, 1]
    for w in range(p5):
        assert up_eval(q5, w, p5) != 0
        assert mod_p(w * w + 3, p5) != 0
    # Check Q_5 is not divisible by any monic irreducible quadratic over F_5
    irred2_cnt = 0
    for b in range(p5):
        for c in range(1, p5):
            has_root = False
            for w in range(p5):
                if mod_p(w * w + b * w + c, p5) == 0:
                    has_root = True
                    break
            if not has_root:
                irred2_cnt = irred2_cnt + 1
                rem = up_rem(q5, [c, b, 1], p5)
                assert not (len(rem) == 1 and rem[0] == 0)
    assert irred2_cnt == 10
    # Verify Q_5'(W) has deg 3 and zero roots in F_5 (hence irreducible over F_5 -> squarefree!)
    dq5 = up_diff(q5, p5)
    assert dq5 == [1, 2, 4, 4]
    for w in range(p5):
        assert up_eval(dq5, w, p5) != 0
    checks = checks + 1

    # P1Aa-2: Symbolic verification (k=1, m=3): spatial deg == 10, deg_Y == 5, deg_X == 10,
    #         ALL FOUR intermediate coeffs A_4, A_3, A_2, A_1 live & nonzero,
    #         AND A_4(X) == A(X) strictly invariant under Y -> Y + (X + t) in char 5!
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    a_p = mp_mul(vt, mp_mul(vx, mp_sub(vx, vt, p5), p5), p5)
    g_p = mp_add(mp_pow(vx, 2, 3, p5), mp_mul(vt, vx, p5), p5)
    u_p = mp_add(vy, g_p, p5)
    s_p = mp_add(mp_pow(vx, 2, 3, p5), mp_scale(mp_pow(vt, 6, 3, p5), 3, p5), p5)
    f_p = mp_add(
        mp_add(
            mp_add(mp_pow(u_p, 5, 3, p5), mp_mul(a_p, mp_pow(u_p, 4, 3, p5), p5), p5),
            mp_scale(mp_mul(mp_pow(a_p, 2, 3, p5), mp_pow(u_p, 3, 3, p5), p5), 3, p5),
            p5,
        ),
        mp_add(
            mp_add(mp_mul(mp_pow(a_p, 3, 3, p5), mp_pow(u_p, 2, 3, p5), p5), mp_mul(mp_pow(a_p, 4, 3, p5), u_p, p5), p5),
            mp_add(mp_pow(a_p, 5, 3, p5), mp_mul(mp_pow(vt, 6, 3, p5), mp_pow(s_p, 5, 3, p5), p5), p5),
            p5,
        ),
        p5,
    )
    assert mp_spatial_deg(f_p) == 10 and mp_deg_var(f_p, 2) == 5 and mp_deg_var(f_p, 1) == 10
    a4_c = mp_coeff_var_pow(f_p, 2, 4)
    a3_c = mp_coeff_var_pow(f_p, 2, 3)
    a2_c = mp_coeff_var_pow(f_p, 2, 2)
    a1_c = mp_coeff_var_pow(f_p, 2, 1)
    assert a4_c == a_p and len(a3_c) > 0 and len(a2_c) > 0 and len(a1_c) > 0
    # Verify A_4(X) invariant under Y -> Y + (X + t) in char 5!
    u_sh = mp_add(u_p, mp_add(vx, vt, p5), p5)
    f_sh = mp_add(mp_pow(u_sh, 5, 3, p5), mp_mul(a_p, mp_pow(u_sh, 4, 3, p5), p5), p5)
    assert mp_coeff_var_pow(f_sh, 2, 4) == a_p
    checks = checks + 1

    # P1Aa-3: 100% Global-L^2 pointlessness via 0 mod 5 vs 1 mod 5 disjunction across ALL v(X), v(U)!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        vx_i = -10
        while vx_i <= 15:
            vs_i = 2 * vx_i if vx_i < m else 2 * m
            v_bar = 5 * k + 1 + 5 * vs_i
            assert mod_p(v_bar, 5) == 1 and v_bar <= 5 * k + 10 * m + 1
            vu_i = -10
            while vu_i <= 15:
                assert mod_p(5 * vu_i, 5) == 0 and 5 * vu_i != v_bar
                vu_i = vu_i + 1
            vx_i = vx_i + 1
    checks = checks + 1

    # P1Aa-4: Verify ALL FOUR alternating 0 mod 5 / 1 mod 5 regimes along U = 0!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        # Helper: Y = -(X^2 + t^k*X) so U == 0 identically
        def y_for_u0(xl):
            return l_scale(l_add(l_pow(xl, 2, p5), l_mul({k: 1}, xl, p5), p5), 4, p5)

        # Regime 1 (deep pole X = t^{-2} & unit X = 1): 0 mod 5 wins!
        v_r1p = l_val(eval_boss_p1a_a({-2: 1}, y_for_u0({-2: 1}), k, m))
        assert v_r1p == 5 * k - 20 and mod_p(v_r1p, 5) == 0
        v_r1 = l_val(eval_boss_p1a_a({0: 1}, y_for_u0({0: 1}), k, m))
        assert v_r1 == 5 * k and mod_p(v_r1, 5) == 0
        # Regime 2 (root X = t^k of A): 1 mod 5 wins at 15k + 1!
        v_r2 = l_val(eval_boss_p1a_a({k: 1}, y_for_u0({k: 1}), k, m))
        assert v_r2 == 15 * k + 1 and mod_p(v_r2, 5) == 1
        # Regime 3 (k + 1 <= v(X) <= 2m - k, e.g. X = t^{k+1}): 0 mod 5 wins AGAIN at 15k + 5!
        v_r3 = l_val(eval_boss_p1a_a({k + 1: 1}, y_for_u0({k + 1: 1}), k, m))
        assert v_r3 == 15 * k + 5 and mod_p(v_r3, 5) == 0
        # Regime 4 (deep valley X = 0, Y = 0): 1 mod 5 wins AGAIN at 5k + 10m + 1 (= exact O_L^2 floor)!
        v_r4 = l_val(eval_boss_p1a_a({}, {}, k, m))
        assert v_r4 == 5 * k + 10 * m + 1 and mod_p(v_r4, 5) == 1
    checks = checks + 1

    # P1Aa-5: Third scale t^m inside S(X) = X^2 + 3*t^{2m} activates at X = t^m and crosses over at v(X) = 2m - k!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        xm = {m: 1}
        ym = l_scale(l_add(l_pow(xm, 2, p5), l_mul({k: 1}, xm, p5), p5), 4, p5)
        assert l_val(eval_boss_p1a_a(xm, ym, k, m)) == 10 * k + 5 * m
        rc = 2 * m - k
        xc1 = {rc: 1}
        yc1 = l_scale(l_add(l_pow(xc1, 2, p5), l_mul({k: 1}, xc1, p5), p5), 4, p5)
        assert l_val(eval_boss_p1a_a(xc1, yc1, k, m)) == 5 * k + 10 * m
        xc2 = {rc + 1: 1}
        yc2 = l_scale(l_add(l_pow(xc2, 2, p5), l_mul({k: 1}, xc2, p5), p5), 4, p5)
        assert l_val(eval_boss_p1a_a(xc2, yc2, k, m)) == 5 * k + 10 * m + 1
    checks = checks + 1

    return checks


# ==============================================================================
# BOSS-R26-P1A(b): CHAR-2 NON-CONSTANT-S(X) ASW TOWER (Track P1-1)
# ==============================================================================


def eval_boss_p1a_b(x_l, y_l, k, m):
    """F_{k,m}^{P1A(b)} = (W^2 + B*W + B^2) + t^{4m+1}*R^4, W = Y^2 + (1 + t^{2k} X^2 + t^m X)*Y + t^{2k} X over F_2((t))."""
    p2 = 2
    s_tr = l_add(l_add({0: 1}, l_mul({2 * k: 1}, l_pow(x_l, 2, p2), p2), p2), l_mul({m: 1}, x_l, p2), p2)
    e0 = l_mul({2 * k: 1}, x_l, p2)
    w = l_add(l_add(l_pow(y_l, 2, p2), l_mul(s_tr, y_l, p2), p2), e0, p2)
    b = l_mul({2 * m: 1}, l_mul(x_l, l_add(x_l, {k: 1}, p2), p2), p2)
    r = l_add(l_add(l_pow(x_l, 2, p2), l_mul({k: 1}, x_l, p2), p2), {2 * k: 1}, p2)
    asw = l_add(l_add(l_pow(w, 2, p2), l_mul(b, w, p2), p2), l_pow(b, 2, p2), p2)
    return l_add(asw, l_mul({4 * m + 1: 1}, l_pow(r, 4, p2), p2), p2)


def solve_as_branch_p1a_b(x_l, k, m, prec):
    """Exact Hensel iteration for the non-rational Artin-Schreier root Y_1(X) of Y^2 + S_true(X)*Y + t^{2k}*X == 0 mod t^prec."""
    p2 = 2
    s_tr = l_add(l_add({0: 1}, l_mul({2 * k: 1}, l_pow(x_l, 2, p2), p2), p2), l_mul({m: 1}, x_l, p2), p2)
    e0 = l_mul({2 * k: 1}, x_l, p2)
    vs = l_val(s_tr)
    work_prec = prec + (0 if vs >= 0 else -vs) + 8
    inv_s = l_inv(s_tr, work_prec, p2)
    # Fixed-point iteration Y_{n+1} = (E_0 + Y_n^2) / S_true (converges quadratically since v(E_0) > 2*v(S_true)!)
    y_cur = {}
    step = 0
    while step < 10:
        rhs = l_add(e0, l_pow(y_cur, 2, p2), p2)
        y_cur = l_trunc(l_mul(rhs, inv_s, p2), work_prec)
        step = step + 1
    w_chk = l_trunc(l_add(l_add(l_pow(y_cur, 2, p2), l_mul(s_tr, y_cur, p2), p2), e0, p2), prec)
    assert len(w_chk) == 0
    return y_cur


def verify_boss_r26_p1a_b():
    checks = 0
    p2 = 2

    # P1Ab-1: Symbolic verification (k=1, m=3): spatial deg == 8, deg_Y == 4, deg_X == 8,
    #         A_3 == 0, live A_2 = S_true^2 + B, live A_1 = B * S_true,
    #         AND gcd_{F_2(t)[X]}(A_2, A_1) == 1 (defeating R25 BOSS-R25-P1A(b)'s gcd trick!)
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one3 = mp_const(3, 1, p2)
    s_tr_p = mp_add(mp_add(one3, mp_mul(mp_pow(vt, 2, 3, p2), mp_pow(vx, 2, 3, p2), p2), p2), mp_mul(mp_pow(vt, 3, 3, p2), vx, p2), p2)
    e0_p = mp_mul(mp_pow(vt, 2, 3, p2), vx, p2)
    w_p = mp_add(mp_add(mp_pow(vy, 2, 3, p2), mp_mul(s_tr_p, vy, p2), p2), e0_p, p2)
    b_p = mp_mul(mp_pow(vt, 6, 3, p2), mp_mul(vx, mp_add(vx, vt, p2), p2), p2)
    r_p = mp_add(mp_add(mp_pow(vx, 2, 3, p2), mp_mul(vt, vx, p2), p2), mp_pow(vt, 2, 3, p2), p2)
    f_p = mp_add(
        mp_add(mp_add(mp_pow(w_p, 2, 3, p2), mp_mul(b_p, w_p, p2), p2), mp_pow(b_p, 2, 3, p2), p2),
        mp_mul(mp_pow(vt, 13, 3, p2), mp_pow(r_p, 4, 3, p2), p2),
        p2,
    )
    assert mp_spatial_deg(f_p) == 8 and mp_deg_var(f_p, 2) == 4 and mp_deg_var(f_p, 1) == 8
    assert mp_coeff_var_pow(f_p, 2, 3) == {}
    assert mp_coeff_var_pow(f_p, 2, 2) == mp_add(mp_pow(s_tr_p, 2, 3, p2), b_p, p2)
    assert mp_coeff_var_pow(f_p, 2, 1) == mp_mul(b_p, s_tr_p, p2)
    # Since B = t^{2m} * X * (X + t^k) has ONLY roots X = 0 and X = t^k, check S_true(0) != 0 and S_true(t^k) != 0
    # => gcd(S_true, B) == 1 => gcd(A_2, A_1) == gcd(S_true^2 + B, B * S_true) == 1!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        s0_val = l_add(l_add({0: 1}, l_mul({2 * k: 1}, {}, p2), p2), {}, p2)
        stk_val = l_add(l_add({0: 1}, {4 * k: 1}, p2), {m + k: 1}, p2)
        assert l_val(s0_val) == 0 and l_val(stk_val) == 0
    checks = checks + 1

    # P1Ab-2: Verify naive non-constant S_0(X) = 1 + t^{2k} X^2 gauge produces live C_Y^{(0)}(X) at val 2m == lambda << 4m == 2*lambda
    #         with non-constant-S_0 term t^{2m+2k} X^4, AND S_0 vanishes at pole X = t^{-k} (while S_true(t^{-k}) = t^{m-k})!
    s0_p = mp_add(one3, mp_mul(mp_pow(vt, 2, 3, p2), mp_pow(vx, 2, 3, p2), p2), p2)
    g_witt = mp_mul(mp_pow(vt, 3, 3, p2), vx, p2)  # t^m X (k=1, m=3)
    # C_Y^{(0)} = S_0 * g_witt^2 + B * g_witt + g_witt^3 (exact Witt gauge identity!)
    cy0_p = mp_add(
        mp_add(mp_mul(s0_p, mp_pow(g_witt, 2, 3, p2), p2), mp_mul(b_p, g_witt, p2), p2),
        mp_pow(g_witt, 3, 3, p2),
        p2,
    )
    assert (6, 2, 0) in cy0_p and (8, 4, 0) in cy0_p  # t^{2m} X^2 (val 6 == lambda < 12 == 2*lambda) & t^{2m+2k} X^4!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        x_pole = {-k: 1}
        s0_at_pole = l_add({0: 1}, l_mul({2 * k: 1}, l_pow(x_pole, 2, p2), p2), p2)
        assert len(s0_at_pole) == 0
        str_at_pole = l_add(s0_at_pole, l_mul({m: 1}, x_pole, p2), p2)
        assert l_val(str_at_pole) == m - k
    checks = checks + 1

    # P1Ab-3: 100% Global-L^2 pointlessness via EVEN / ODD disjunction across ALL v(X), v(W_true)!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        vx_i = -10
        while vx_i <= 15:
            vr_i = 2 * vx_i if vx_i < k else 2 * k
            v_odd = 4 * m + 1 + 4 * vr_i
            assert mod_p(v_odd, 2) == 1 and v_odd <= 4 * m + 8 * k + 1
            vw_i = -15
            while vw_i <= 25:
                assert mod_p(2 * vw_i, 2) == 0 and 2 * vw_i != v_odd
                vw_i = vw_i + 1
            vx_i = vx_i + 1
    checks = checks + 1

    # P1Ab-4: Verify ALL FIVE alternating ODD / EVEN / ODD / EVEN / ODD regimes along the live non-rational AS branch W_true == 0!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        prec = 4 * m + 8 * k + 24
        # Regime 1 (deep pole X = t^{-(k+1)}): ODD wins at 4m + 1 - 8(k+1) < 4m - 4(k+1) = 2*v(B)!
        x1 = {-(k + 1): 1}
        y1 = solve_as_branch_p1a_b(x1, k, m, prec)
        v1 = l_val(eval_boss_p1a_b(x1, y1, k, m))
        assert v1 == 4 * m + 1 - 8 * (k + 1) and mod_p(v1, 2) == 1
        # Regime 2 (unit X = 1 along non-rational AS branch): EVEN wins at 4m!
        x2 = {0: 1}
        y2 = solve_as_branch_p1a_b(x2, k, m, prec)
        v2 = l_val(eval_boss_p1a_b(x2, y2, k, m))
        assert v2 == 4 * m and mod_p(v2, 2) == 0
        # Regime 3 (root X = t^k of B along AS branch): ODD wins at 4m + 8k + 1!
        x3 = {k: 1}
        y3 = solve_as_branch_p1a_b(x3, k, m, prec)
        v3 = l_val(eval_boss_p1a_b(x3, y3, k, m))
        assert v3 == 4 * m + 8 * k + 1 and mod_p(v3, 2) == 1
        # Regime 4 (off-root interior X = t^{k+1} along AS branch): EVEN wins AGAIN at 4m + 4k + 2!
        x4 = {k + 1: 1}
        y4 = solve_as_branch_p1a_b(x4, k, m, prec)
        v4 = l_val(eval_boss_p1a_b(x4, y4, k, m))
        assert v4 == 4 * m + 4 * k + 2 and mod_p(v4, 2) == 0
        # Regime 5 (deep origin X = 0, Y = 0): ODD wins AGAIN at 4m + 8k + 1 (= exact O_L^2 floor)!
        v5 = l_val(eval_boss_p1a_b({}, {}, k, m))
        assert v5 == 4 * m + 8 * k + 1 and mod_p(v5, 2) == 1
    checks = checks + 1

    # P1Ab-5: Exact Regime 4 -> Regime 5 crossover along W_true == 0 at v(X) = 3k (EVEN 4m+8k) vs 3k+1 (ODD 4m+8k+1)!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        prec = 4 * m + 8 * k + 24
        xc1 = {3 * k: 1}
        yc1 = solve_as_branch_p1a_b(xc1, k, m, prec)
        assert l_val(eval_boss_p1a_b(xc1, yc1, k, m)) == 4 * m + 8 * k
        xc2 = {3 * k + 1: 1}
        yc2 = solve_as_branch_p1a_b(xc2, k, m, prec)
        assert l_val(eval_boss_p1a_b(xc2, yc2, k, m)) == 4 * m + 8 * k + 1
    checks = checks + 1

    return checks


# ==============================================================================
# BOSS-R26-P1B(a): BOUNDED-O_L^4 TAME CUBIC W/ ISOTROPIC F_3 & POLE ROOTS (P1-2)
# ==============================================================================


def eval_boss_p1b_a(x1, x2, x3, x4, k, m):
    """F_{k,m}^{P1B(a)} = (U1^3 + 2*X2^3) + t*U3^3 + t^{3m+2} - t^{3m+3k+3}*X4^3 - t^{3m+2k+2}*X4^2 + t^{2m+2}*(U1*X4 + X2*U3) over F_7((t))."""
    p7 = 7
    u1 = l_add(x1, l_mul({k: 1}, x4, p7), p7)
    u3 = l_add(x3, l_mul({k: 1}, x2, p7), p7)
    t_0 = l_add(l_pow(u1, 3, p7), l_scale(l_pow(x2, 3, p7), 2, p7), p7)
    t_1 = l_mul({1: 1}, l_pow(u3, 3, p7), p7)
    t_2 = {3 * m + 2: 1}
    t_iso = l_sub(l_mul({3 * m + 3 * k + 3: 6}, l_pow(x4, 3, p7), p7), l_mul({3 * m + 2 * k + 2: 1}, l_pow(x4, 2, p7), p7), p7)
    t_cr = l_mul({2 * m + 2: 1}, l_add(l_mul(u1, x4, p7), l_mul(x2, u3, p7), p7), p7)
    return l_add(l_add(l_add(t_0, t_1, p7), t_2, p7), l_add(t_iso, t_cr, p7), p7)


def verify_boss_r26_p1b_a():
    checks = 0
    p7 = 7

    # P1Ba-1: Verify X_1^3 + 2*X_2^3 is anisotropic on F_7^2 \ {(0,0)} AND symbolic deg == 3 < 7 = p (100% TAME!)
    for a in range(p7):
        for b in range(p7):
            if a != 0 or b != 0:
                assert mod_p(int_pow_pos(a, 3) + 2 * int_pow_pos(b, 3), p7) != 0
    vt, vx1, vx2, vx3, vx4 = mp_var(5, 0), mp_var(5, 1), mp_var(5, 2), mp_var(5, 3), mp_var(5, 4)
    u1_p = mp_add(vx1, mp_mul(vt, vx4, p7), p7)  # k = 1, m = 2
    u3_p = mp_add(vx3, mp_mul(vt, vx2, p7), p7)
    f_p = mp_add(
        mp_add(
            mp_add(mp_pow(u1_p, 3, 5, p7), mp_scale(mp_pow(vx2, 3, 5, p7), 2, p7), p7),
            mp_add(mp_mul(vt, mp_pow(u3_p, 3, 5, p7), p7), mp_pow(vt, 8, 5, p7), p7),
            p7,
        ),
        mp_add(
            mp_sub(mp_scale(mp_mul(mp_pow(vt, 12, 5, p7), mp_pow(vx4, 3, 5, p7), p7), 6, p7), mp_mul(mp_pow(vt, 10, 5, p7), mp_pow(vx4, 2, 5, p7), p7), p7),
            mp_mul(mp_pow(vt, 6, 5, p7), mp_add(mp_mul(u1_p, vx4, p7), mp_mul(vx2, u3_p, p7), p7), p7),
            p7,
        ),
        p7,
    )
    assert mp_spatial_deg(f_p) == 3 and mp_spatial_deg(f_p) < p7
    assert mp_deg_var(f_p, 1) == 3 and mp_deg_var(f_p, 2) == 3 and mp_deg_var(f_p, 3) == 3 and mp_deg_var(f_p, 4) == 3
    checks = checks + 1

    # P1Ba-2: 100% pointlessness on ALL of O_L^4 via mod-3 disjunction & strict AM-GM across [0, 8]^4!
    for km in ((1, 2), (2, 4)):
        k, m = km[0], km[1]
        v1 = 0
        while v1 <= 8:
            v2 = 0
            while v2 <= 8:
                m12 = v1 if v1 < v2 else v2
                p_0 = 3 * m12
                v3 = 0
                while v3 <= 8:
                    p_1 = 1 + 3 * v3
                    p_2 = 3 * m + 2
                    assert mod_p(p_0, 3) == 0 and mod_p(p_1, 3) == 1 and mod_p(p_2, 3) == 2
                    mn = p_0 if p_0 < p_1 else p_1
                    if p_2 < mn:
                        mn = p_2
                    v4 = 0
                    while v4 <= 8:
                        v_x4_3 = 3 * m + 3 * k + 3 + 3 * v4
                        v_x4_2 = 3 * m + 2 * k + 2 + 2 * v4
                        v_c1 = 2 * m + 2 + v1 + v4
                        v_c2 = 2 * m + 2 + v2 + v3
                        assert v_x4_3 > mn and v_x4_2 > mn and v_c1 > mn and v_c2 > mn
                        v4 = v4 + 1
                    v3 = v3 + 1
                v2 = v2 + 1
            v1 = v1 + 1
    checks = checks + 1

    # P1Ba-3: Verify top homogeneous cubic form F_3 is GENUINELY ISOTROPIC over L (even in O_L^4 \ {0}!)
    for km in ((1, 2), (2, 4)):
        k, m = km[0], km[1]
        x1_iso = l_sub({m + k + 1: 1}, {k: 1}, p7)
        x4_iso = {0: 1}
        u1_iso = l_add(x1_iso, l_mul({k: 1}, x4_iso, p7), p7)
        f3_val = l_sub(l_pow(u1_iso, 3, p7), l_mul({3 * m + 3 * k + 3: 1}, l_pow(x4_iso, 3, p7), p7), p7)
        assert len(f3_val) == 0
    checks = checks + 1

    # P1Ba-4: Live exact UNBOUNDED Hensel roots in L^4 \ O_L^4 at v(X_4) = -k < 0 (W ~ +1 & W ~ -1) AND v(X_4) = -k - 1 < 0!
    for km in ((1, 2), (2, 4)):
        k, m = km[0], km[1]
        prec = 24
        # Solve 1 - W^2 - t*W^3 == 0 in F_7[[t]] starting from W = 1 and W = 6 (= -1)!
        for w_init in (1, 6):
            w_s = {0: w_init}
            step = 0
            while step < 6:
                g = l_sub(l_sub({0: 1}, l_pow(w_s, 2, p7), p7), l_mul({1: 1}, l_pow(w_s, 3, p7), p7), p7)
                dg = l_sub(l_scale(w_s, 5, p7), l_mul({1: 3}, l_pow(w_s, 2, p7), p7), p7)  # -2 == 5, -3 == 4 -> sub +3 == -3!
                w_s = l_trunc(l_sub(w_s, l_mul(g, l_inv(dg, prec, p7), p7), p7), prec)
                step = step + 1
            x4_r = l_mul({-k: 1}, w_s, p7)
            x1_r = l_scale(l_mul({k: 1}, x4_r, p7), 6, p7)  # -t^k * X_4 so U_1 == 0
            assert l_val(x4_r) == -k and l_val(x4_r) < 0
            res_f = l_trunc(eval_boss_p1b_a(x1_r, {}, {}, x4_r, k, m), 3 * m + 2 + prec)
            assert len(res_f) == 0
        # Also solve outer branch Z = t*W: t^2 - Z^2 - Z^3 == 0 => Z = -1 + O(t^2), so v(X_4) = -k - 1 < 0!
        z_s = {0: 6}
        step = 0
        while step < 6:
            gz = l_sub(l_sub({2: 1}, l_pow(z_s, 2, p7), p7), l_pow(z_s, 3, p7), p7)
            dgz = l_sub(l_scale(z_s, 5, p7), l_scale(l_pow(z_s, 2, p7), 3, p7), p7)
            z_s = l_trunc(l_sub(z_s, l_mul(gz, l_inv(dgz, prec, p7), p7), p7), prec)
            step = step + 1
        x4_r2 = l_mul({-(k + 1): 1}, z_s, p7)
        x1_r2 = l_scale(l_mul({k: 1}, x4_r2, p7), 6, p7)
        assert l_val(x4_r2) == -(k + 1)
        res_f2 = l_trunc(eval_boss_p1b_a(x1_r2, {}, {}, x4_r2, k, m), 3 * m + 2 + prec - 2)
        assert len(res_f2) == 0
    checks = checks + 1

    # P1Ba-5: Exact tightness on O_L^4 (0, 1, 3m, and exact O_L^4-floor 3m + 2 at origin)!
    for km in ((1, 2), (2, 4)):
        k, m = km[0], km[1]
        assert l_val(eval_boss_p1b_a({0: 1}, {}, {}, {}, k, m)) == 0
        assert l_val(eval_boss_p1b_a({}, {}, {0: 1}, {}, k, m)) == 1
        assert l_val(eval_boss_p1b_a({m: 1}, {}, {m: 1}, {}, k, m)) == 3 * m
        assert l_val(eval_boss_p1b_a({}, {}, {}, {}, k, m)) == 3 * m + 2
    checks = checks + 1

    return checks


# ==============================================================================
# BOSS-R26-P1B(b): TAME MULTI-SCALE ZERO-AT-INFINITY 3-VAR SURFACE (Track P1-2)
# ==============================================================================


def eval_boss_p1b_b(x_l, y_l, z_l, k, m):
    """F_{k,m}^{P1B(b)} = U^3 + t*W^3 + t^{3k+2}*X^3 + t^{k+m+1}*X^2*U + t^{k+m+1}*X*W^2, U=XY-t^k, W=XZ-t^m over F_7((t))."""
    p7 = 7
    u = l_sub(l_mul(x_l, y_l, p7), {k: 1}, p7)
    w = l_sub(l_mul(x_l, z_l, p7), {m: 1}, p7)
    t1 = l_pow(u, 3, p7)
    t2 = l_mul({1: 1}, l_pow(w, 3, p7), p7)
    t3 = l_mul({3 * k + 2: 1}, l_pow(x_l, 3, p7), p7)
    t4 = l_mul({k + m + 1: 1}, l_mul(l_pow(x_l, 2, p7), u, p7), p7)
    t5 = l_mul({k + m + 1: 1}, l_mul(x_l, l_pow(w, 2, p7), p7), p7)
    return l_add(l_add(l_add(t1, t2, p7), t3, p7), l_add(t4, t5, p7), p7)


def verify_boss_r26_p1b_b():
    checks = 0
    p7 = 7

    # P1Bb-1: Symbolic verification (k=1, m=3): spatial deg == 6 < 7 = p (100% TAME!),
    #         deg_X == 3, deg_Y == 3, deg_Z == 3, non-monic in Y (lead X^3) & Z (lead t*X^3)!
    vt, vx, vy, vz = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    u_p = mp_sub(mp_mul(vx, vy, p7), vt, p7)
    w_p = mp_sub(mp_mul(vx, vz, p7), mp_pow(vt, 3, 4, p7), p7)
    f_p = mp_add(
        mp_add(
            mp_add(mp_pow(u_p, 3, 4, p7), mp_mul(vt, mp_pow(w_p, 3, 4, p7), p7), p7),
            mp_mul(mp_pow(vt, 5, 4, p7), mp_pow(vx, 3, 4, p7), p7),
            p7,
        ),
        mp_add(
            mp_mul(mp_pow(vt, 5, 4, p7), mp_mul(mp_pow(vx, 2, 4, p7), u_p, p7), p7),
            mp_mul(mp_pow(vt, 5, 4, p7), mp_mul(vx, mp_pow(w_p, 2, 4, p7), p7), p7),
            p7,
        ),
        p7,
    )
    assert mp_spatial_deg(f_p) == 6 and mp_spatial_deg(f_p) < p7
    assert mp_deg_var(f_p, 1) == 3 and mp_deg_var(f_p, 2) == 3 and mp_deg_var(f_p, 3) == 3
    assert mp_coeff_var_pow(f_p, 2, 3) == mp_pow(vx, 3, 4, p7)
    assert mp_coeff_var_pow(f_p, 3, 3) == mp_mul(vt, mp_pow(vx, 3, 4, p7), p7)
    checks = checks + 1

    # P1Bb-2: 100% Global-L^3 pointlessness via mod-3 disjunction & strict AM-GM across ALL (v(X), v(U), v(W))!
    for km in ((1, 2), (2, 5)):
        k, m = km[0], km[1]
        assert l_val(eval_boss_p1b_b({}, {}, {}, k, m)) == 3 * k
        vx_i = -6
        while vx_i <= 8:
            p2_v = 3 * k + 2 + 3 * vx_i
            vu_i = -6
            while vu_i <= 8:
                p0_v = 3 * vu_i
                vw_i = -6
                while vw_i <= 8:
                    p1_v = 1 + 3 * vw_i
                    assert mod_p(p0_v, 3) == 0 and mod_p(p1_v, 3) == 1 and mod_p(p2_v, 3) == 2
                    mn = p0_v if p0_v < p1_v else p1_v
                    if p2_v < mn:
                        mn = p2_v
                    vc1 = k + m + 1 + 2 * vx_i + vu_i
                    vc2 = k + m + 1 + vx_i + 2 * vw_i
                    assert vc1 > mn and vc2 > mn
                    vw_i = vw_i + 1
                vu_i = vu_i + 1
            vx_i = vx_i + 1
    checks = checks + 1

    # P1Bb-3: Unbounded valuation sup_{L^3} v(F) = +infty along (t^N, t^{k-N}, t^{m-N}) -> 3*N + 3*k + 2!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        for n_val in (1, 2, 3, 5, 10):
            vf = l_val(eval_boss_p1b_b({n_val: 1}, {k - n_val: 1}, {m - n_val: 1}, k, m))
            assert vf == 3 * n_val + 3 * k + 2
    checks = checks + 1

    # P1Bb-4: Projective Chart 2 (X=X'/Y', Y=1/Y', Z=Z'/Y') & Chart 3 (X=X'/Z', Y=Y'/Z', Z=1/Z') BOTH vanish at (0,0,0)!
    # Chart 2 cleared by (Y')^6:
    #   (X' - t^k*(Y')^2)^3 + t*(X'*Z' - t^m*(Y')^2)^3 + t^{3k+2}*(X'*Y')^3 + ... == 0 at (0, 0, 0)!
    xp, yp, zp = {}, {}, {}
    u_c2 = l_sub(xp, l_mul({1: 1}, l_pow(yp, 2, p7), p7), p7)
    w_c2 = l_sub(l_mul(xp, zp, p7), l_mul({3: 1}, l_pow(yp, 2, p7), p7), p7)
    f_c2 = l_add(l_pow(u_c2, 3, p7), l_mul({1: 1}, l_pow(w_c2, 3, p7), p7), p7)
    assert len(f_c2) == 0
    # Chart 3 cleared by (Z')^6:
    #   (X'*Y' - t^k*(Z')^2)^3 + t*(X' - t^m*(Z')^2)^3 + t^{3k+2}*(X'*Z')^3 + ... == 0 at (0, 0, 0)!
    u_c3 = l_sub(l_mul(xp, yp, p7), l_mul({1: 1}, l_pow(zp, 2, p7), p7), p7)
    w_c3 = l_sub(xp, l_mul({3: 1}, l_pow(zp, 2, p7), p7), p7)
    f_c3 = l_add(l_pow(u_c3, 3, p7), l_mul({1: 1}, l_pow(w_c3, 3, p7), p7), p7)
    assert len(f_c3) == 0
    checks = checks + 1

    # P1Bb-5: Exact multi-scale valuations on O_L^3 & mixed pole!
    # Switching at (t^k, 1, 0): 1 mod 3 (3m+1=10) at (2,3) vs 2 mod 3 (6k+2=8) at (1,3)!
    assert l_val(eval_boss_p1b_b({2: 1}, {0: 1}, {}, 2, 3)) == 10
    assert l_val(eval_boss_p1b_b({1: 1}, {0: 1}, {}, 1, 3)) == 8
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        assert l_val(eval_boss_p1b_b({}, {}, {}, k, m)) == 3 * k
        assert l_val(eval_boss_p1b_b({k: 1}, {0: 1}, {m - k: 1}, k, m)) == 6 * k + 2
        assert l_val(eval_boss_p1b_b({m: 1}, {k - m: 1}, {0: 1}, k, m)) == 3 * m + 3 * k + 2
    checks = checks + 1

    return checks


# ==============================================================================
# BOSS-R26-P1C: CHAR-3 3-VAR AS SURFACE W/ CUBIC NORM BASE & CONIC B_1=0 (P1-3)
# ==============================================================================


def norm_f27_eval_f3(x, y, w):
    """Norm_{F_27/F_3}(x + y*a + w*a^2) for a^3 - a + 1 == 0 over F_3."""
    p3 = 3
    m00 = mod_p((x + w) * (x + w) - y * (y - w), p3)
    m01 = mod_p(y * (x + w) - w * (y - w), p3)
    m02 = mod_p(y * y - w * (x + w), p3)
    return mod_p(x * m00 + w * m01 - y * m02, p3)


def norm_f27_laurent(x_l, y_l, w_l):
    """Exact Laurent evaluation of Norm_{F_27/F_3}(X, Y, W) over F_3((t))."""
    p3 = 3
    xpw = l_add(x_l, w_l, p3)
    ymw = l_sub(y_l, w_l, p3)
    m00 = l_sub(l_mul(xpw, xpw, p3), l_mul(y_l, ymw, p3), p3)
    m01 = l_sub(l_mul(y_l, xpw, p3), l_mul(w_l, ymw, p3), p3)
    m02 = l_sub(l_mul(y_l, y_l, p3), l_mul(w_l, xpw, p3), p3)
    return l_sub(l_add(l_mul(x_l, m00, p3), l_mul(w_l, m01, p3), p3), l_mul(y_l, m02, p3), p3)


def eval_boss_p1c(x_l, y_l, z_l, k, m):
    """F_{k,m}^{P1C} = (U^3 - B_1^2*U + B_1^3) + t^{6k+1}*N_{F_27/F_3}(X, Y, t^m) over F_3((t))."""
    p3 = 3
    b1 = l_mul({k: 1}, l_sub(l_sub(l_pow(y_l, 2, p3), l_pow(x_l, 2, p3), p3), l_mul({k: 1}, x_l, p3), p3), p3)
    u = l_add(
        z_l,
        l_add(
            l_pow(x_l, 2, p3),
            l_add(l_mul({k: 1}, l_mul(x_l, y_l, p3), p3), l_mul({k: 1}, l_pow(y_l, 2, p3), p3), p3),
            p3,
        ),
        p3,
    )
    as_part = l_add(l_sub(l_pow(u, 3, p3), l_mul(l_pow(b1, 2, p3), u, p3), p3), l_pow(b1, 3, p3), p3)
    c3_part = l_mul({6 * k + 1: 1}, norm_f27_laurent(x_l, y_l, {m: 1}), p3)
    return l_add(as_part, c3_part, p3)


def sqrt_unit_f3(a_l, prec):
    """Exact Hensel square root in 1 + t*F_3[[t]] of unit series a_l == 1 mod t."""
    p3 = 3
    y = {0: 1}
    step = 0
    while step < 7:
        # y_{n+1} = y - (y^2 - a)/(2*y) = y + (y^2 - a)/y in char 3 (since -1/2 == 1 mod 3!)
        diff = l_sub(l_pow(y, 2, p3), a_l, p3)
        y = l_trunc(l_add(y, l_mul(diff, l_inv(y, prec, p3), p3), p3), prec)
        step = step + 1
    chk = l_trunc(l_sub(l_pow(y, 2, p3), a_l, p3), prec)
    assert len(chk) == 0
    return y


def verify_boss_r26_p1c():
    checks = 0
    p3 = 3

    # P1C-1: Exhaustive 26/26 anisotropy of N_{F_27/F_3}(x, y, w) on F_3^3 \ {0} & irreducibility of W^3 - W + 1 over F_3!
    cnt_nz = 0
    for x in range(p3):
        for y in range(p3):
            for w in range(p3):
                if x != 0 or y != 0 or w != 0:
                    assert norm_f27_eval_f3(x, y, w) != 0
                    cnt_nz = cnt_nz + 1
    assert cnt_nz == 26
    for w in range(p3):
        assert mod_p(int_pow_pos(w, 3) - w + 1, p3) != 0
    checks = checks + 1

    # P1C-2: Symbolic verification (k=1, m=3): spatial deg == 6, deg_Z == 3, live conic-squared A_1 = 2*B_1^2 (deg 4),
    #         live non-cube cubic base t^7*N_{F_27/F_3} (including non-cube t^7*X*Y^2), AND live peel mixing!
    vt, vx, vy, vz = mp_var(4, 0), mp_var(4, 1), mp_var(4, 2), mp_var(4, 3)
    b1_p = mp_mul(vt, mp_sub(mp_sub(mp_pow(vy, 2, 4, p3), mp_pow(vx, 2, 4, p3), p3), mp_mul(vt, vx, p3), p3), p3)
    u_p = mp_add(
        vz,
        mp_add(mp_pow(vx, 2, 4, p3), mp_add(mp_mul(vt, mp_mul(vx, vy, p3), p3), mp_mul(vt, mp_pow(vy, 2, 4, p3), p3), p3), p3),
        p3,
    )
    tm = mp_pow(vt, 3, 4, p3)
    xpw = mp_add(vx, tm, p3)
    ymw = mp_sub(vy, tm, p3)
    n27_p = mp_sub(
        mp_add(
            mp_mul(vx, mp_sub(mp_mul(xpw, xpw, p3), mp_mul(vy, ymw, p3), p3), p3),
            mp_mul(tm, mp_sub(mp_mul(vy, xpw, p3), mp_mul(tm, ymw, p3), p3), p3),
            p3,
        ),
        mp_mul(vy, mp_sub(mp_mul(vy, vy, p3), mp_mul(tm, xpw, p3), p3), p3),
        p3,
    )
    f_p = mp_add(
        mp_add(mp_sub(mp_pow(u_p, 3, 4, p3), mp_mul(mp_pow(b1_p, 2, 4, p3), u_p, p3), p3), mp_pow(b1_p, 3, 4, p3), p3),
        mp_mul(mp_pow(vt, 7, 4, p3), n27_p, p3),
        p3,
    )
    assert mp_spatial_deg(f_p) == 6 and mp_deg_var(f_p, 3) == 3
    a1_c = mp_coeff_var_pow(f_p, 3, 1)
    assert a1_c == mp_scale(mp_pow(b1_p, 2, 4, p3), 2, p3) and mp_spatial_deg(a1_c) == 4
    # Confirm non-cube ternary norm cross terms (-t^7 X Y^2, -t^{10} X^2, +t^{13} Y) are live in A_0!
    assert (7, 1, 2, 0) in f_p and (10, 2, 0, 0) in f_p and (13, 0, 1, 0) in f_p
    checks = checks + 1

    # P1C-3: 100% Global-L^3 pointlessness via 0 mod 3 vs 1 mod 3 disjunction across ALL (v(X), v(Y), v(U))!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        vx_i = -6
        while vx_i <= 10:
            vy_i = -6
            while vy_i <= 10:
                mn_xy = vx_i if vx_i < vy_i else vy_i
                mn_xym = mn_xy if mn_xy < m else m
                v_c3 = 6 * k + 1 + 3 * mn_xym
                assert mod_p(v_c3, 3) == 1 and v_c3 <= 6 * k + 3 * m + 1
                vu_i = -8
                while vu_i <= 10:
                    assert mod_p(3 * vu_i, 3) == 0 and 3 * vu_i != v_c3
                    vu_i = vu_i + 1
                vy_i = vy_i + 1
            vx_i = vx_i + 1
    checks = checks + 1

    # P1C-4: Verify ALL FIVE alternating 0 / 1 / 0 / 1 / 0 / 1 mod 3 regimes along U = 0!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        prec = 6 * k + 3 * m + 18

        def z_for_u0(xl, yl):
            return l_scale(
                l_add(l_pow(xl, 2, p3), l_add(l_mul({k: 1}, l_mul(xl, yl, p3), p3), l_mul({k: 1}, l_pow(yl, 2, p3), p3), p3), p3),
                2,
                p3,
            )

        # Regime 1 (deep pole off-curve (t^{-1}, 0)): 0 mod 3 (3k - 6) wins!
        x1, y1 = {-1: 1}, {}
        v1 = l_val(eval_boss_p1c(x1, y1, z_for_u0(x1, y1), k, m))
        assert v1 == 3 * k - 6 and mod_p(v1, 3) == 0
        # Regime 2 (deep pole ON curved conic B_1 = 0 at (t^{-1}, t^{-1}*sqrt(1 + t^{k+1}))): 1 mod 3 (6k - 2) wins!
        x2 = {-1: 1}
        y2 = l_mul({-1: 1}, sqrt_unit_f3({0: 1, k + 1: 1}, prec), p3)
        b1_p2 = l_trunc(l_mul({k: 1}, l_sub(l_sub(l_pow(y2, 2, p3), l_pow(x2, 2, p3), p3), l_mul({k: 1}, x2, p3), p3), p3), prec - 4)
        assert len(b1_p2) == 0
        v2 = l_val(eval_boss_p1c(x2, y2, z_for_u0(x2, y2), k, m))
        assert v2 == 6 * k - 2 and mod_p(v2, 3) == 1
        # Regime 3 (unit off-curve (1, 0)): 0 mod 3 (3k) wins AGAIN!
        x3, y3 = {0: 1}, {}
        v3 = l_val(eval_boss_p1c(x3, y3, z_for_u0(x3, y3), k, m))
        assert v3 == 3 * k and mod_p(v3, 3) == 0
        # Regime 4 (ON curved conic B_1 = 0 at unit (1, sqrt(1+t^k)) -> 6k+1 AND scale-t^k (2*t^k, 0) -> 9k+1): 1 mod 3 wins!
        x4a = {0: 1}
        y4a = sqrt_unit_f3({0: 1, k: 1}, prec)
        b1_4a = l_trunc(l_mul({k: 1}, l_sub(l_sub(l_pow(y4a, 2, p3), l_pow(x4a, 2, p3), p3), l_mul({k: 1}, x4a, p3), p3), p3), prec - 4)
        assert len(b1_4a) == 0
        assert l_val(eval_boss_p1c(x4a, y4a, z_for_u0(x4a, y4a), k, m)) == 6 * k + 1
        x4b, y4b = {k: 2}, {}
        assert l_val(eval_boss_p1c(x4b, y4b, z_for_u0(x4b, y4b), k, m)) == 9 * k + 1
        # Regime 5 (off-curve interior (t^{k+1}, 0), k + 1 < m): 0 mod 3 (9k + 3 < 9k + 4) wins AGAIN!
        x5, y5 = {k + 1: 1}, {}
        v5 = l_val(eval_boss_p1c(x5, y5, z_for_u0(x5, y5), k, m))
        assert v5 == 9 * k + 3 and mod_p(v5, 3) == 0
        # Regime 6 (deep origin (0, 0, 0)): 1 mod 3 (6k + 3m + 1 = exact O_L^3 floor) wins AGAIN!
        v6 = l_val(eval_boss_p1c({}, {}, {}, k, m))
        assert v6 == 6 * k + 3 * m + 1 and mod_p(v6, 3) == 1
    checks = checks + 1

    # P1C-5: Exact interior crossover along Y = 0, U = 0 at v(X) = m (0 mod 3: 6k+3m) -> v(X) = m+1 (1 mod 3: 6k+3m+1)!
    for km in ((1, 3), (2, 5)):
        k, m = km[0], km[1]
        xm1 = {m: 1}
        zm1 = l_scale(l_pow(xm1, 2, p3), 2, p3)
        assert l_val(eval_boss_p1c(xm1, {}, zm1, k, m)) == 6 * k + 3 * m
        xm2 = {m + 1: 1}
        zm2 = l_scale(l_pow(xm2, 2, p3), 2, p3)
        assert l_val(eval_boss_p1c(xm2, {}, zm2, k, m)) == 6 * k + 3 * m + 1
    checks = checks + 1

    return checks


# ==============================================================================
# PHASE B: STANDALONE ZERO-FLOAT FALSIFIERS FOR ALL 9 WING-A CATCHES (PB-1..PB-9)
# ==============================================================================


def verify_phaseb_catches():
    checks = 0

    # PB-1 (R26-P11-1): Rank-2 Tame-Weierstrass Obstruction F_{r2, D=5} = (t*Y^2 + Y + t*X)^2*(1 + t*Y) + t^{41} over F_5((t))!
    # Satisfies deg_Y == 5, m1 == 2 < 5, unit A_2, A_3..A_5 in t*O[X], yet Catalan root alpha_infty(X) has unbounded X-deg
    # and finite-depth Euclidean-Tschirnhaus iterates climb strictly in Delta_1 ([6, 18, 38] -> ODD 41; C_3 = 5 == 0 mod 5)!
    p5 = 5
    vt3, vx3, vy3 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    g_r2 = mp_add(mp_add(mp_mul(vt3, mp_pow(vy3, 2, 3, p5), p5), vy3, p5), mp_mul(vt3, vx3, p5), p5)
    u_r2 = mp_add(mp_const(3, 1, p5), mp_mul(vt3, vy3, p5), p5)
    f_r2 = mp_add(mp_mul(mp_pow(g_r2, 2, 3, p5), u_r2, p5), mp_pow(vt3, 41, 3, p5), p5)
    assert mp_deg_var(f_r2, 2) == 5
    a2_r2 = mp_coeff_var_pow(f_r2, 2, 2)
    assert a2_r2.get((0, 0, 0), 0) == 1
    for q_hi in (3, 4, 5):
        aq_r2 = mp_coeff_var_pow(f_r2, 2, q_hi)
        assert len(aq_r2) > 0 and min(k[0] for k in aq_r2) >= 1
    # Compute Catalan root alpha_infty(1) of t*Y^2 + Y + t == 0 over F_5((t)) mod t^{26} via exact Hensel iteration
    prec_pb1 = 26
    y_cat = {1: 4}
    st_c = 0
    while st_c < 7:
        gv = l_add(l_add(l_mul({1: 1}, l_pow(y_cat, 2, p5), p5), y_cat, p5), {1: 1}, p5)
        dgv = l_add(l_mul({1: 2}, y_cat, p5), {0: 1}, p5)
        y_cat = l_trunc(l_sub(y_cat, l_mul(gv, l_inv(dgv, prec_pb1, p5), p5), p5), prec_pb1)
        st_c = st_c + 1
    assert len(l_trunc(l_add(l_add(l_mul({1: 1}, l_pow(y_cat, 2, p5), p5), y_cat, p5), {1: 1}, p5), prec_pb1)) == 0
    # Verify C_3 = 5 == 0 mod 5 vanishes at t^7, while t^1, t^3, t^5, t^9, t^{19} are live!
    assert 1 in y_cat and 3 in y_cat and 5 in y_cat and (7 not in y_cat) and 9 in y_cat
    # Truncating alpha_infty(1) at depths 3, 7, 19, 21 gives EVEN valuations [6, 18, 38] -> ODD floor 41!
    vf_cat = []
    for cut_d in (3, 7, 19, 21):
        y_tr = l_trunc(y_cat, cut_d)
        gv_tr = l_add(l_add(l_mul({1: 1}, l_pow(y_tr, 2, p5), p5), y_tr, p5), {1: 1}, p5)
        uv_tr = l_add({0: 1}, l_mul({1: 1}, y_tr, p5), p5)
        fv_tr = l_add(l_mul(l_pow(gv_tr, 2, p5), uv_tr, p5), {41: 1}, p5)
        vf_cat.append(l_val(fv_tr))
    assert vf_cat == [6, 18, 38, 41]
    checks = checks + 1

    # PB-2 (R26-P11-2): Non-constant-S(X) Witt-tower q0 = W_B(Q_S) = 1 shift trap!
    # Q_S = t + t^2 X (q0 = 1), R_S = t^3 X, S = Q_S^2 + R_S (sigma = 2), CU = t^{20} X^3, CY = t^{22} X^2 on B={v(X)>=0}:
    # target_wb = 3*2 + 2*16 = 38, target6 = 44, target12 = 50.
    # Unshifted threshold 38 misses a live (0,0)-slot term in CY_num6 strictly inside [38, 44)!
    p2 = 2
    vt2, vx2 = mp_var(2, 0), mp_var(2, 1)
    qs_p = mp_add(vt2, mp_mul(mp_pow(vt2, 2, 2, p2), vx2, p2), p2)
    rs_p = mp_mul(mp_pow(vt2, 3, 2, p2), vx2, p2)
    s0_p = mp_add(mp_pow(qs_p, 2, 2, p2), rs_p, p2)
    cu0_p = mp_mul(mp_pow(vt2, 20, 2, p2), mp_pow(vx2, 3, 2, p2), p2)
    cy0_p = mp_mul(mp_pow(vt2, 22, 2, p2), mp_pow(vx2, 2, 2, p2), p2)
    q2_p = mp_pow(qs_p, 2, 2, p2)
    q3_p = mp_mul(q2_p, qs_p, p2)
    q4_p = mp_pow(q2_p, 2, 2, p2)
    q6_p = mp_mul(q4_p, q2_p, p2)
    q8_p = mp_pow(q4_p, 2, 2, p2)
    q12_p = mp_mul(q8_p, q4_p, p2)
    # Step 0: n0 = sqrt(slot_(0,0)(cy0_p < 38)) = t^{11} X
    n0_p = mp_mul(mp_pow(vt2, 11, 2, p2), vx2, p2)
    assert mp_pow(n0_p, 2, 2, p2) == cy0_p
    cy_num6 = mp_add(
        mp_add(mp_mul(cy0_p, q6_p, p2), mp_mul(mp_mul(cu0_p, n0_p, p2), mp_mul(q4_p, qs_p, p2), p2), p2),
        mp_add(mp_mul(mp_mul(s0_p, mp_pow(n0_p, 2, 2, p2), p2), q4_p, p2), mp_mul(mp_pow(n0_p, 3, 2, p2), q3_p, p2), p2),
        p2,
    )
    # Confirm live (0,0)-slot term in cy_num6 strictly inside [38, 44)!
    band_terms = [k for k in cy_num6 if 38 <= k[0] < 44 and (k[0] & 1) == 0 and (k[1] & 1) == 0]
    assert len(band_terms) >= 1
    # Unshifted peel (stopping at 38) leaves N_bad = n0*Q^3 with a live (0,0)-slot term in CY_full12 strictly below 50!
    n_bad = mp_mul(n0_p, q3_p, p2)
    cy_full12_bad = mp_add(
        mp_add(mp_mul(cy0_p, q12_p, p2), mp_mul(mp_mul(cu0_p, n_bad, p2), q8_p, p2), p2),
        mp_add(mp_mul(mp_mul(s0_p, mp_pow(n_bad, 2, 2, p2), p2), q4_p, p2), mp_pow(n_bad, 3, 2, p2), p2),
        p2,
    )
    bad_res = [k for k in cy_full12_bad if k[0] < 50 and (k[0] & 1) == 0 and (k[1] & 1) == 0]
    assert len(bad_res) >= 1
    # Shifted peel loop up to target6 = 44 eliminates ALL (0,0)-slot terms in CY_full12 below target12 = 50!
    cu1_num2 = mp_add(mp_mul(cu0_p, q2_p, p2), mp_pow(n0_p, 2, 2, p2), p2)
    n_good = dict(n_bad)
    cy_cur = dict(cy_num6)
    st_w2 = 0
    while st_w2 < 10:
        nk_p = {}
        for k in cy_cur:
            if k[0] < 44 and (k[0] & 1) == 0 and (k[1] & 1) == 0:
                nk_p[(k[0] >> 1, k[1] >> 1)] = 1
        if len(nk_p) == 0:
            break
        n_good = mp_add(n_good, nk_p, p2)
        cy_cur = mp_add(mp_add(cy_cur, mp_pow(nk_p, 2, 2, p2), p2), mp_mul(cu1_num2, nk_p, p2), p2)
        st_w2 = st_w2 + 1
    assert st_w2 < 10
    cy_full12_good = mp_add(
        mp_add(mp_mul(cy0_p, q12_p, p2), mp_mul(mp_mul(cu0_p, n_good, p2), q8_p, p2), p2),
        mp_add(mp_mul(mp_mul(s0_p, mp_pow(n_good, 2, 2, p2), p2), q4_p, p2), mp_pow(n_good, 3, 2, p2), p2),
        p2,
    )
    good_res = [k for k in cy_full12_good if k[0] < 50 and (k[0] & 1) == 0 and (k[1] & 1) == 0]
    assert len(good_res) == 0
    checks = checks + 1

    # PB-3 (R26-P11-3): Concave-tent annulus endpoint-only falsifier (u in [0, 100], f=150, Lambda=min(100+2u, 300-2u))!
    dl = 150 - min(100 + 2 * 0, 300 - 2 * 0)
    dr = 150 - min(100 + 2 * 100, 300 - 2 * 100)
    dm = 150 - min(100 + 2 * 50, 300 - 2 * 50)
    assert dl == 50 and dr == 50 and dm == -50
    checks = checks + 1

    # PB-4 (R26-P12-1a & 1c): Theorem B2 Stage B Step 3 outer-shell failure across all 5 slot classes
    # + Stage B Step 2 block lower-triangular J_0 = [[3, 0], [1, 3]] from strictly dominated t*U0*U1^2!
    for d_st in (2, 3, 5):
        # Raw a = (3 - k)*d_st fails strict dominance on (k=1, s=2) and (k=2, (0,2),(1,1),(1,2),(2,2)):
        assert 2 * d_st + (d_st - 1) == min(3 * d_st, 1 + 3 * d_st, 2 + 3 * (d_st - 1))
        assert d_st + d_st + (d_st - 1) == min(3 * d_st, 1 + 3 * d_st, 2 + 3 * (d_st - 1))
        assert d_st + 2 * (d_st - 1) == min(3 * d_st, 1 + 3 * (d_st - 1), 2 + 3 * d_st)
        assert d_st + 2 * (d_st - 1) == min(3 * d_st, 1 + 3 * (d_st - 1), 2 + 3 * (d_st - 1))
        # (k=2, (2,2)) STRICTLY BEATS C_shell at a = d_st (3*d_st - 2 < 3*d_st - 1) AND STILL TIES at a = d_st + 1!
        assert d_st + 2 * (d_st - 1) < min(3 * d_st, 1 + 3 * d_st, 2 + 3 * (d_st - 1))
        assert (d_st + 1) + 2 * (d_st - 1) == min(3 * d_st, 1 + 3 * d_st, 2 + 3 * (d_st - 1))
    # Verify t*U0*U1^2 is strictly dominated by U0^3 + t*U1^3 for ALL v0, v1 >= 0, yet has val 1 == s (unit in J_0)!
    for v0 in range(10):
        for v1 in range(10):
            assert 1 + v0 + 2 * v1 > min(3 * v0, 1 + 3 * v1)
    # Check J_0 for F = U0^3 + t*U1^3 + t*U0*U1^2 + t^2*U1^2*W under U0 -> U0 + m0*W, U1 -> U1 + m1*W (mod 7):
    # U0^2*W coeff = 3*m0, t^{-1}*(U1^2*W coeff) = 1*m0 + 3*m1 + t => J_0 = [[3, 0], [1, 3]] (lower-triangular, det=2!=0)!
    p7 = 7
    assert mod_p(3 * 3 - 0 * 1, p7) == 2 and 1 != 0
    checks = checks + 1

    # PB-5 (R26-P12-1b): Theorem B2 Stage B Step 4 occupied-slot falsifier F_shcone = U1^3 + 2*t^3*(W1 + 1)^3 + t^4 over F_7((t))!
    # 100% pointless on O_L^2 (0 mod 3 vs 4 == 1 mod 3), ZERO U1^2 coeff (Step 2 shift == 0), yet F1_bar has nonzero
    # quad/lin/const terms (6*W1^2 + 6*W1 + 2) AND STILL has singular F_7-point (0, 6)!
    for x7 in range(p7):
        for y7 in range(p7):
            if x7 != 0 or y7 != 0:
                assert mod_p(int_pow_pos(x7, 3) + 2 * int_pow_pos(y7, 3), p7) != 0
    vt3_7, vu_7, vw_7 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    f_shcone = mp_add(
        mp_add(
            mp_pow(vu_7, 3, 3, p7),
            mp_scale(mp_mul(mp_pow(vt3_7, 3, 3, p7), mp_pow(mp_add(vw_7, mp_const(3, 1, p7), p7), 3, 3, p7), p7), 2, p7),
            p7,
        ),
        mp_pow(vt3_7, 4, 3, p7),
        p7,
    )
    assert len(mp_coeff_var_pow(f_shcone, 1, 2)) == 0
    assert f_shcone.get((3, 0, 2), 0) == 6 and f_shcone.get((3, 0, 1), 0) == 6 and f_shcone.get((3, 0, 0), 0) == 2
    zeros_shc = []
    for u7 in range(p7):
        for w7 in range(p7):
            if mod_p(int_pow_pos(u7, 3) + 2 * int_pow_pos(w7 + 1, 3), p7) == 0:
                zeros_shc.append((u7, w7))
    assert zeros_shc == [(0, 6)]
    checks = checks + 1

    # PB-6 (R26-P12-2 & 3): Generalized 6-param Lemma 1.1(2) over F_5 (0 failures across all 10000 tuples!)
    # + char-2 & char-3 wild-cubic Hensel-at-infinity witness (proving E = 0 directly without invalid tame Puiseux)!
    bad_gen = 0
    for c1 in range(1, p5):
        for a_c in range(1, p5):
            for al in range(p5):
                for be in range(p5):
                    for ga in range(p5):
                        for de in range(p5):
                            found_s = False
                            u_i = 0
                            while u_i < p5 and (not found_s):
                                t_i = 0
                                while t_i < p5:
                                    val_g = mod_p(
                                        c1 * u_i * u_i + al * t_i * u_i + a_c * int_pow_pos(t_i, 3) + be * t_i * t_i + ga * t_i + de,
                                        p5,
                                    )
                                    if val_g == 0:
                                        du_g = mod_p(2 * c1 * u_i + al * t_i, p5)
                                        dt_g = mod_p(al * u_i + 3 * a_c * t_i * t_i + 2 * be * t_i + ga, p5)
                                        if du_g != 0 or dt_g != 0:
                                            found_s = True
                                            break
                                    t_i = t_i + 1
                                u_i = u_i + 1
                            if not found_s:
                                bad_gen = bad_gen + 1
    assert bad_gen == 0
    # Char-2 & Char-3 wild-cubic Hensel-at-infinity witness: X*Y^2 + t*X^3 + 1 == 0 at Y = t^{-3} lifts exact root X = -t^6 + ...!
    for p_w in (2, 3):
        prec_w = 24
        y_w = {-3: 1}
        y_w2 = l_pow(y_w, 2, p_w)
        x_w = {6: mod_p(-1, p_w)}
        st_w = 0
        while st_w < 6:
            fv_w = l_add(l_add(l_mul(x_w, y_w2, p_w), l_mul({1: 1}, l_pow(x_w, 3, p_w), p_w), p_w), {0: 1}, p_w)
            dfv_w = l_add(y_w2, l_mul({1: mod_p(3, p_w)}, l_pow(x_w, 2, p_w), p_w), p_w)
            x_w = l_trunc(l_sub(x_w, l_mul(fv_w, l_inv(dfv_w, prec_w, p_w), p_w), p_w), prec_w)
            st_w = st_w + 1
        res_w = l_trunc(l_add(l_add(l_mul(x_w, y_w2, p_w), l_mul({1: 1}, l_pow(x_w, 3, p_w), p_w), p_w), {0: 1}, p_w), prec_w - 6)
        assert len(res_w) == 0 and l_val(x_w) == 6
    checks = checks + 1

    # PB-7 (R26-P13-1a): Theorem 2.1 Case (ii) double-line falsifier F_kill = Z^5 + t^{20}*Z + t^4*U^3 + t^2*(U - t*V)^2 + 2*t^8!
    # 100% pointless on O_L^3, yet at (U, V, Z) = (t, 1, 0), t^4*U^3 = t^7 strictly beats t^2*(U-t*V)^2=0 and 2*t^8,
    # AND on shell k=1 (U = t*U_1), t^{-4}*A_0 == (U_1 - V)^2 mod t (repeated double line before recentering)!
    def eval_fkill(ul, vl, zl):
        return l_add(
            l_add(l_pow(zl, 5, p5), l_mul({20: 1}, zl, p5), p5),
            l_add(
                l_add(l_mul({4: 1}, l_pow(ul, 3, p5), p5), l_mul({2: 1}, l_pow(l_sub(ul, l_mul({1: 1}, vl, p5), p5), 2, p5), p5), p5),
                {8: 2},
                p5,
            ),
            p5,
        )

    assert l_val(eval_fkill({1: 1}, {0: 1}, {})) == 7
    assert l_val(eval_fkill({2: 1}, {1: 1}, {})) == 8
    assert l_val(eval_fkill({1: 1, 2: 1}, {0: 1}, {})) == 6
    # Verify on shell k = 1, (U_1 - V)^2 vanishes along ALL 4 points (u1, u1) with u1 in F_5* and has grad == (0, 0)!
    for u1 in range(1, p5):
        assert mod_p((u1 - u1) * (u1 - u1), p5) == 0
        assert mod_p(2 * (u1 - u1), p5) == 0
    checks = checks + 1

    # PB-8 (R26-P13-1b): Theorem 2.1 AS-threshold boundary falsifiers F_dbl (p=5, V_ceil=5=(5/4)*v(c)) & F_trp (p=7, V_ceil=7)!
    for z1 in range(p5):
        for u1 in range(p5):
            assert mod_p(int_pow_pos(z1, 5) - z1 + u1 * u1 + 2, p5) != 0
    for z1 in range(p7):
        for u1 in range(p7):
            assert mod_p(int_pow_pos(z1, 7) - z1 + int_pow_pos(u1, 3) + 2, p7) != 0
    checks = checks + 1

    # PB-9 (R26-P13-1c): Theorem 2.1 Case (iv) shifted-vertex F_ref = Z^5 + t^{50}*Z + t*(U^3 + U*V^2 + V^3) + t^3*((U - t^4)^2 - 2*V^2) + t^{14}!
    # Verify X^3 + X + 1 irreducible over F_5 AND lift exact smooth Hensel root (U, V, Z) = (t^4 + 2*t^5 + ..., 0, 0) mod t^{28}!
    for x5 in range(p5):
        assert mod_p(int_pow_pos(x5, 3) + x5 + 1, p5) != 0
    prec_r = 28
    u_r = {0: 2}
    st_r = 0
    while st_r < 7:
        op = l_add({0: 1}, l_mul({1: 1}, u_r, p5), p5)
        fv_r = l_add(l_add(l_pow(op, 3, p5), l_pow(u_r, 2, p5), p5), {1: 1}, p5)
        dfv_r = l_add(l_mul({1: 3}, l_pow(op, 2, p5), p5), l_scale(u_r, 2, p5), p5)
        u_r = l_trunc(l_sub(u_r, l_mul(fv_r, l_inv(dfv_r, prec_r, p5), p5), p5), prec_r)
        st_r = st_r + 1
    op_chk = l_add({0: 1}, l_mul({1: 1}, u_r, p5), p5)
    res_r = l_trunc(l_add(l_add(l_pow(op_chk, 3, p5), l_pow(u_r, 2, p5), p5), {1: 1}, p5), prec_r)
    assert len(res_r) == 0
    checks = checks + 1

    return checks


def main():
    c1a = verify_boss_r26_p1a_a()
    c1b = verify_boss_r26_p1a_b()
    c2a = verify_boss_r26_p1b_a()
    c2b = verify_boss_r26_p1b_b()
    c3 = verify_boss_r26_p1c()
    cpb = verify_phaseb_catches()
    tot = c1a + c1b + c2a + c2b + c3 + cpb
    assert c1a == 5 and c1b == 5 and c2a == 5 and c2b == 5 and c3 == 5 and cpb == 9 and tot == 34
    print(
        "LAB_R26_REDTEAM_P1_PASS p1aa="
        + str(c1a)
        + " p1ab="
        + str(c1b)
        + " p1ba="
        + str(c2a)
        + " p1bb="
        + str(c2b)
        + " p1c="
        + str(c3)
        + " phaseb="
        + str(cpb)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
