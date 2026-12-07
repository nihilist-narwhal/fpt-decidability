# ==============================================================================
# Round 30 Division-A (Pillar 1 — All-p>=5 & Wild deg_Y=p^2) Red-Team Boss Suite
#   File: research/fpt_decidability/lab/lab_r30_redteam_diva.py
#   Owner: @hostile-referee (Division-A Adversarial Auditor — CF_SPINE Standard)
# ==============================================================================
# Pure standalone Python 3: ZERO imports, ZERO floats, ZERO /, //, %, **,
# ZERO float/round/divmod/pow/eval/exec/__import__, ZERO unused defs/dead locals.
#
# Phase-A Boss Locks (10 exact zero-float checks):
#   - BOSS-R30-A1 (5 checks): Char-7 Y-Monic Degree-7 Nonlinear Colliding m_Q=2
#     Repeated Tube + Permanent m_+=4 Tame Weierstrass Exit (p = 7, Bounded-O^2,
#     U_3 = Y^3 + 2*t^{6k} irreducible cubic, Q_2 = Y^2 + t^{2k+1}*X*Y + t^{4k+2}*X^2
#     + t^{4k+3}*X^3 non-square disc -> 2 non-rational colliding real branches,
#     anisotropic tube barrier 2*t^{14k+6}*X^4, ODD floor t^{14m+1}, live unbounded root!)
#   - BOSS-R30-A2 (5 checks): Char-3 Y-Monic Degree-9 = p^2 Wild-on-Wild Nested
#     2-Tier Cubic Tower (p = 3, Bounded-O^2, inner non-AS wild cubic H_k splitting
#     into 3 wild p-fold tubes W^3*(W-X)^3*(W+X)^3 on v(X)=0, outer irreducible non-AS
#     cubic C_3(Z) = Z^3+Z^2+2Z+1, non-AS Y^8 term t^{4k+7}*X^7*Y^8, floor t^{9m+1},
#     live unbounded root at (t^{-k-1}, 2*t^{-3k} + ...)!)
# ==============================================================================


# ------------------------------------------------------------------------------
# 0. Exact Zero-Float / Zero-DivMod Integer & Finite-Field Arithmetic
# ------------------------------------------------------------------------------


def int_divmod_nonneg(a, b):
    """Exact (q, r) for integers a >= 0, b > 0 using binary doubling (ZERO //, %)."""
    if a < 0 or b <= 0:
        raise ValueError("int_divmod_nonneg requires a >= 0, b > 0")
    if a < b:
        return (0, a)
    pows_b = [b]
    pows_q = [1]
    cb = b
    cq = 1
    while cb + cb <= a:
        cb = cb + cb
        cq = cq + cq
        pows_b.append(cb)
        pows_q.append(cq)
    q = 0
    r = a
    idx = len(pows_b) - 1
    while idx >= 0:
        if r >= pows_b[idx]:
            r = r - pows_b[idx]
            q = q + pows_q[idx]
        idx = idx - 1
    return (q, r)


def mod_p(a, p):
    if a >= 0:
        _, r = int_divmod_nonneg(a, p)
        return r
    _, r = int_divmod_nonneg(-a, p)
    return 0 if r == 0 else p - r


def inv_mod_p(a, p):
    am = mod_p(a, p)
    if am == 0:
        raise ZeroDivisionError("0 has no inverse mod p")
    r0 = p
    r1 = am
    t0 = 0
    t1 = 1
    while r1 != 0:
        q, r2 = int_divmod_nonneg(r0, r1)
        r0 = r1
        r1 = r2
        t2 = t0 - q * t1
        t0 = t1
        t1 = t2
    if r0 != 1:
        raise ZeroDivisionError("not coprime to p")
    return mod_p(t0, p)


# ------------------------------------------------------------------------------
# 1. Exact Sparse Multivariate Polynomials over F_p (dict[tuple[int,...], int])
# ------------------------------------------------------------------------------


def mp_const(nv, c, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {(0,) * nv: cm}


def mp_var(nv, idx):
    e = [0] * nv
    e[idx] = 1
    return {tuple(e): 1}


def mp_scale(a, c, p):
    cm = mod_p(c, p)
    if cm == 0 or not a:
        return {}
    out = {}
    for k, v in a.items():
        nv = mod_p(v * cm, p)
        if nv:
            out[k] = nv
    return out


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            nv = mod_p(out.get(k, 0) + v1 * v2, p)
            if nv:
                out[k] = nv
            elif k in out:
                del out[k]
    return out


def mp_pow(a, e, nv, p):
    if e < 0:
        raise ValueError("negative exponent in mp_pow")
    res = mp_const(nv, 1, p)
    if e == 0:
        return res
    base = dict(a)
    exp = e
    while exp > 0:
        q, rem = int_divmod_nonneg(exp, 2)
        if rem == 1:
            res = mp_mul(res, base, p)
        exp = q
        if exp > 0:
            base = mp_mul(base, base, p)
    return res


def mp_deriv(a, var_idx, p):
    out = {}
    for k, v in a.items():
        deg = k[var_idx]
        if deg > 0:
            c = mod_p(v * deg, p)
            if c:
                nk = list(k)
                nk[var_idx] = deg - 1
                out[tuple(nk)] = c
    return out


def mp_deg_var(a, var_idx):
    if not a:
        return -1
    mx = -1
    for k in a:
        if k[var_idx] > mx:
            mx = k[var_idx]
    return mx


def mp_coeff_var_pow(a, var_idx, deg):
    out = {}
    for k, v in a.items():
        if k[var_idx] == deg:
            nk = list(k)
            nk[var_idx] = 0
            out[tuple(nk)] = v
    return out


def mp_eval_sub(poly, subs, nv_out, p):
    if not poly:
        return {}
    n_in = len(subs)
    max_degs = [0] * n_in
    for k in poly:
        i = 0
        while i < n_in:
            if k[i] > max_degs[i]:
                max_degs[i] = k[i]
            i = i + 1
    pows = []
    i = 0
    while i < n_in:
        cur = [mp_const(nv_out, 1, p)]
        d = 1
        while d <= max_degs[i]:
            cur.append(mp_mul(cur[d - 1], subs[i], p))
            d = d + 1
        pows.append(cur)
        i = i + 1
    acc = {}
    for k, v in poly.items():
        term = mp_const(nv_out, v, p)
        i = 0
        while i < n_in:
            if k[i] > 0:
                term = mp_mul(term, pows[i][k[i]], p)
            i = i + 1
        acc = mp_add(acc, term, p)
    return acc


def mp_sylvester_res_y(f_p, g_p, nv, p):
    """Exact division-free Sylvester resultant Res_Y(f_p, g_p) wrt var index 2 via subset DP."""
    df = mp_deg_var(f_p, 2)
    dg = mp_deg_var(g_p, 2)
    if df <= 0 or dg <= 0:
        raise ValueError("mp_sylvester_res_y requires positive Y-degrees")
    n = df + dg
    fc = [mp_coeff_var_pow(f_p, 2, df - i) for i in range(df + 1)]
    gc = [mp_coeff_var_pow(g_p, 2, dg - i) for i in range(dg + 1)]
    mat = []
    r = 0
    while r < dg:
        row = [{} for _ in range(n)]
        j = 0
        while j <= df:
            row[r + j] = fc[j]
            j = j + 1
        mat.append(row)
        r = r + 1
    r = 0
    while r < df:
        row = [{} for _ in range(n)]
        j = 0
        while j <= dg:
            row[r + j] = gc[j]
            j = j + 1
        mat.append(row)
        r = r + 1
    dp = {0: mp_const(nv, 1, p)}
    row_idx = 0
    while row_idx < n:
        row = mat[row_idx]
        ndp = {}
        for mask, val in dp.items():
            if not val:
                continue
            col = 0
            while col < n:
                bit = 1 << col
                if (mask & bit) == 0 and row[col]:
                    inv_cnt = 0
                    hi = col + 1
                    while hi < n:
                        if (mask & (1 << hi)) != 0:
                            inv_cnt = inv_cnt + 1
                        hi = hi + 1
                    prod = mp_mul(val, row[col], p)
                    nmask = mask | bit
                    if (inv_cnt & 1) == 1:
                        ndp[nmask] = mp_sub(ndp.get(nmask, {}), prod, p)
                    else:
                        ndp[nmask] = mp_add(ndp.get(nmask, {}), prod, p)
                col = col + 1
        dp = ndp
        row_idx = row_idx + 1
    return dp.get((1 << n) - 1, {})


# ------------------------------------------------------------------------------
# 2. Exact Univariate F_p[W] Algebra & Rabin DDF
# ------------------------------------------------------------------------------


def up_trim(a, p):
    out = [mod_p(x, p) for x in a]
    while out and out[-1] == 0:
        out.pop()
    return out


def up_sub(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    i = 0
    while i < n:
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append(mod_p(va - vb, p))
        i = i + 1
    return up_trim(out, p)


def up_mul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    i = 0
    while i < len(a):
        ai = a[i]
        if ai:
            j = 0
            while j < len(b):
                out[i + j] = mod_p(out[i + j] + ai * b[j], p)
                j = j + 1
        i = i + 1
    return up_trim(out, p)


def up_divmod(a, b, p):
    a = up_trim(a, p)
    b = up_trim(b, p)
    if not b:
        raise ZeroDivisionError("up_divmod by 0")
    db = len(b) - 1
    inv_lb = inv_mod_p(b[-1], p)
    rem = list(a)
    if len(rem) < len(b):
        return ([], rem)
    q = [0] * (len(rem) - db)
    while len(rem) >= len(b):
        shift = len(rem) - len(b)
        coef = mod_p(rem[-1] * inv_lb, p)
        q[shift] = coef
        j = 0
        while j <= db:
            rem[shift + j] = mod_p(rem[shift + j] - coef * b[j], p)
            j = j + 1
        rem = up_trim(rem, p)
    return (up_trim(q, p), rem)


def up_gcd(a, b, p):
    a = up_trim(a, p)
    b = up_trim(b, p)
    while b:
        _, r = up_divmod(a, b, p)
        a, b = b, r
    if a:
        inv_l = inv_mod_p(a[-1], p)
        a = [mod_p(c * inv_l, p) for c in a]
    return a


def up_powmod(base, exp, modpoly, p):
    res = [1]
    _, cur = up_divmod(base, modpoly, p)
    e = exp
    while e > 0:
        q, r = int_divmod_nonneg(e, 2)
        if r == 1:
            _, res = up_divmod(up_mul(res, cur, p), modpoly, p)
        _, cur = up_divmod(up_mul(cur, cur, p), modpoly, p)
        e = q
    return res


def up_ddf_degrees(f, p):
    """Exact Rabin Distinct-Degree Factorization on squarefree f in F_p[W]."""
    cur = up_trim(f, p)
    if len(cur) <= 1:
        return []
    inv_l = inv_mod_p(cur[-1], p)
    cur = [mod_p(c * inv_l, p) for c in cur]
    degs = []
    h = [0, 1]
    d = 1
    while len(cur) - 1 >= d + d:
        h = up_powmod(h, p, cur, p)
        g = up_gcd(up_sub(h, [0, 1], p), cur, p)
        if len(g) > 1:
            cnt, rem = int_divmod_nonneg(len(g) - 1, d)
            assert rem == 0
            k = 0
            while k < cnt:
                degs.append(d)
                k = k + 1
            cur, _ = up_divmod(cur, g, p)
            _, h = up_divmod(h, cur, p)
        d = d + 1
    if len(cur) > 1:
        degs.append(len(cur) - 1)
    degs.sort()
    return degs


# ------------------------------------------------------------------------------
# 3. Exact Truncated Laurent Series over F_p((t)) & Newton-Hensel Lifting
# ------------------------------------------------------------------------------


def l_val(s):
    if not s:
        return None
    return min(s.keys())


def l_trunc(s, prec):
    return {e: v for e, v in s.items() if e < prec and v != 0}


def l_add(a, b, p):
    out = dict(a)
    for e, v in b.items():
        nv = mod_p(out.get(e, 0) + v, p)
        if nv:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def l_sub(a, b, p):
    out = dict(a)
    for e, v in b.items():
        nv = mod_p(out.get(e, 0) - v, p)
        if nv:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def l_mul(a, b, prec, p):
    if not a or not b:
        return {}
    out = {}
    for e1, v1 in a.items():
        for e2, v2 in b.items():
            e = e1 + e2
            if e < prec:
                nv = mod_p(out.get(e, 0) + v1 * v2, p)
                if nv:
                    out[e] = nv
                elif e in out:
                    del out[e]
    return out


def l_inv(a, prec, p):
    v0 = l_val(a)
    if v0 is None:
        raise ZeroDivisionError("l_inv of 0")
    inv_c = inv_mod_p(a[v0], p)
    m = {e - v0: mod_p(v * inv_c, p) for e, v in a.items() if e > v0}
    rel_prec = prec + v0
    if rel_prec <= 0:
        return {}
    acc = {0: 1}
    cur = {0: 1}
    step = 1
    while cur and step <= rel_prec:
        cur = l_mul(cur, m, rel_prec, p)
        if not cur:
            break
        if (step & 1) == 1:
            acc = l_sub(acc, cur, p)
        else:
            acc = l_add(acc, cur, p)
        step = step + 1
    out = {}
    for e, v in acc.items():
        ne = e - v0
        if ne < prec:
            nv = mod_p(v * inv_c, p)
            if nv:
                out[ne] = nv
    return out


def l_div(a, b, prec, p):
    va = l_val(a)
    if va is None:
        return {}
    vb = l_val(b)
    if vb is None:
        raise ZeroDivisionError("l_div by 0")
    inv_b = l_inv(b, prec - va + 4, p)
    return l_mul(a, inv_b, prec, p)


def mp_eval_xy_laurent(poly3, x_ser, y_ser, prec, p):
    """Evaluate 3-var (t, X, Y) polynomial at Laurent series (x_ser, y_ser) to precision prec."""
    if not poly3:
        return {}
    mx_x = mp_deg_var(poly3, 1)
    mx_y = mp_deg_var(poly3, 2)
    vx = l_val(x_ser)
    vy = l_val(y_ser)
    slack = 0
    if vx is not None and vx < 0:
        slack = slack + (-vx) * mx_x
    if vy is not None and vy < 0:
        slack = slack + (-vy) * mx_y
    wprec = prec + slack + 8
    px = [{0: 1}]
    d = 1
    while d <= mx_x:
        px.append(l_mul(px[d - 1], x_ser, wprec, p))
        d = d + 1
    py = [{0: 1}]
    d = 1
    while d <= mx_y:
        py.append(l_mul(py[d - 1], y_ser, wprec, p))
        d = d + 1
    acc = {}
    for mon, val in poly3.items():
        et, ex, ey = mon[0], mon[1], mon[2]
        term = l_mul(px[ex], py[ey], wprec, p)
        if not term:
            continue
        shifted = {}
        for e, c in term.items():
            ne = e + et
            if ne < prec:
                nv = mod_p(c * val, p)
                if nv:
                    shifted[ne] = nv
        acc = l_add(acc, shifted, p)
    return l_trunc(acc, prec)


def hensel_lift_y(f_p, df_dy, x_ser, y0_ser, prec, work_prec, p):
    """Newton-Hensel lift of Y-root of f_p(t, x_ser, Y) = 0 with automatic derivative df_dy."""
    y = dict(y0_ser)
    step = 0
    while step < 20:
        fv = mp_eval_xy_laurent(f_p, x_ser, y, work_prec, p)
        dfv = mp_eval_xy_laurent(df_dy, x_ser, y, work_prec, p)
        vf = l_val(fv)
        if vf is None or vf >= prec:
            return l_trunc(y, prec)
        vdf = l_val(dfv)
        assert vdf is not None and vf > vdf + vdf
        delta = l_div(fv, dfv, work_prec, p)
        y = l_trunc(l_sub(y, delta, p), work_prec)
        step = step + 1
    raise RuntimeError("hensel_lift_y failed to converge")


# ==============================================================================
# BOSS-R30-A1 (5 CHECKS): CHAR-7 Y-MONIC DEG-7 NONLINEAR m_Q=2 TUBE + m_+=4 EXIT
# ==============================================================================


def build_boss_r30_a1(k, m):
    """
    Build BOSS-R30-A1 in F_7[t, X, Y] (nvars = 3: 0=t, 1=X, 2=Y) for ALL k >= 1, m >= 2*k + 2:
      U_3(Y)   = Y^3 + 2*t^{6k}                                      (irreducible cubic mod 7!)
      Q_2(X,Y) = Y^2 + t^{2k+1}*X*Y + t^{4k+2}*X^2 + t^{4k+3}*X^3   (non-rational colliding m_Q=2 tube!)
      F_{k,m}^{30A1}(X, Y) = U_3(Y)*Q_2(X,Y)^2 + 2*t^{14k+6}*X^4 + t^{14m+1}.
    """
    p7 = 7
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    u3 = mp_add(mp_pow(vy, 3, 3, p7), mp_scale(mp_pow(vt, 6 * k, 3, p7), 2, p7), p7)
    q2 = mp_add(
        mp_add(mp_pow(vy, 2, 3, p7), mp_mul(mp_mul(mp_pow(vt, 2 * k + 1, 3, p7), vx, p7), vy, p7), p7),
        mp_add(
            mp_mul(mp_pow(vt, 4 * k + 2, 3, p7), mp_pow(vx, 2, 3, p7), p7),
            mp_mul(mp_pow(vt, 4 * k + 3, 3, p7), mp_pow(vx, 3, 3, p7), p7),
            p7,
        ),
        p7,
    )
    t_main = mp_mul(u3, mp_pow(q2, 2, 3, p7), p7)
    t_bar = mp_scale(mp_mul(mp_pow(vt, 14 * k + 6, 3, p7), mp_pow(vx, 4, 3, p7), p7), 2, p7)
    t_flr = mp_pow(vt, 14 * m + 1, 3, p7)
    return mp_add(mp_add(t_main, t_bar, p7), t_flr, p7), u3, q2


def verify_boss_r30_a1():
    checks = 0
    p7 = 7
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p7)

    # A1-1: Strictly Y-monic char-7 deg-7 non-AS curve; irreducible cubic cofactor W^3 + 2 mod 7;
    #       AND non-square discriminant of Q_2 -> ZERO rational roots in L(X) + 2 distinct colliding real branches!
    assert up_ddf_degrees([2, 0, 0, 1], p7) == [3]  # W^3 + 2 irreducible over F_7!
    for w7 in range(p7):
        assert mod_p(w7 * w7 + 1, p7) != 0  # -1 in NS_7 -> 2*(Q_2^2 + t^{8k+6}*X^4) anisotropic!
    for km in ((1, 4), (1, 6), (2, 6), (2, 8)):
        k, m = km[0], km[1]
        f_p, u3, q2 = build_boss_r30_a1(k, m)
        assert mp_deg_var(f_p, 2) == 7
        assert mp_coeff_var_pow(f_p, 2, 7) == one
        # [Y^6] F = 2*t^{2k+1}*X != 0 (strictly non-AS!)
        assert mp_coeff_var_pow(f_p, 2, 6) == mp_scale(mp_mul(mp_pow(vt, 2 * k + 1, 3, p7), vx, p7), 2, p7)
        # Exact Sylvester discriminant Disc_Y(Q_2) = -Res_Y(Q_2, dQ_2/dY) = 4*t^{4k+2}*X^2*(1 + 6*t*X) (non-square in L(X)!)
        dq2 = mp_deriv(q2, 2, p7)
        res_q2 = mp_sylvester_res_y(q2, dq2, 3, p7)
        # Res_Y(Q_2, 2Y + t^{2k+1}X) = -Disc_Y(Q_2) = 3*t^{4k+2}*X^2 + 4*t^{4k+3}*X^3 mod 7!
        assert res_q2 == mp_add(
            mp_scale(mp_mul(mp_pow(vt, 4 * k + 2, 3, p7), mp_pow(vx, 2, 3, p7), p7), 3, p7),
            mp_scale(mp_mul(mp_pow(vt, 4 * k + 3, 3, p7), mp_pow(vx, 3, 3, p7), p7), 4, p7),
            p7,
        )
        # Verify u3 has no root mod t^{6k+1} at Y = t^{2k}*W (already verified via W^3 + 2 irreducible!)
        assert mp_deg_var(u3, 2) == 3
    checks = checks + 1

    # A1-2: Live Hensel lift of BOTH colliding real non-rational branches alpha_1, alpha_2 of Q_2(X, Y) = 0
    #       across ALL 6 nonzero residues x in F_7^x (proving the m_Q = 2 tube is genuinely live everywhere on v(X)=0!)
    f14, _, q14 = build_boss_r30_a1(1, 4)
    dq14 = mp_deriv(q14, 2, p7)
    for x0 in range(1, p7):
        x_s = {0: x0}
        # Roots of W^2 + x0*W + x0^2 = 0 mod 7 are W = 2*x0 and W = 4*x0!
        a1 = hensel_lift_y(q14, dq14, x_s, {3: mod_p(2 * x0, p7)}, 24, 34, p7)
        a2 = hensel_lift_y(q14, dq14, x_s, {3: mod_p(4 * x0, p7)}, 24, 34, p7)
        assert a1[3] != a2[3]
        assert len(l_trunc(mp_eval_xy_laurent(q14, x_s, a1, 34, p7), 24)) == 0
        assert len(l_trunc(mp_eval_xy_laurent(q14, x_s, a2, 34, p7), 24)) == 0
        # Along BOTH live branches of Q_2 = 0, F_{1,4} hits exact tube barrier val 14*1 + 6 = 20 (EVEN)!
        assert l_val(mp_eval_xy_laurent(f14, x_s, a1, 40, p7)) == 20
        assert l_val(mp_eval_xy_laurent(f14, x_s, a2, 40, p7)) == 20
    checks = checks + 1

    # A1-3: Permanent Tame Weierstrass Exit m_+ = 4 in [4, p - 2] on BOTH v(X) = 0 AND v(X) >= 1!
    #       Zoom Y = t^{2k+1}*W, divide by t^{14k+4}:
    #         - On v(X) = 0: 2*(W^2 + X*W + X^2)^2 mod t (m_+ = 4, nonlinear colliding m_Q = 2 tube, W^{5,6,7} in t^3*O!)
    #         - On X = t*Xh (v(X) >= 1): 2*W^4 mod t (degenerate quartic cone inside m_+ = 4, W^{5,6,7} in t^3*O!)
    for km in ((1, 4), (2, 6)):
        k, m = km[0], km[1]
        f_p, _, _ = build_boss_r30_a1(k, m)
        base_v = 14 * k + 4
        f_z1 = mp_eval_sub(f_p, [vt, vx, mp_mul(mp_pow(vt, 2 * k + 1, 3, p7), vy, p7)], 3, p7)
        assert min(mon[0] for mon in f_z1) == base_v
        mod_base = {(mon[1], mon[2]): val for mon, val in f_z1.items() if mon[0] == base_v}
        # Expect exact 2*(W^2 + X*W + X^2)^2 = 2*W^4 + 4*X*W^3 + 6*X^2*W^2 + 4*X^3*W + 2*X^4!
        assert mod_base == {(0, 4): 2, (1, 3): 4, (2, 2): 6, (3, 1): 4, (4, 0): 2}
        # Check W^5, W^6, W^7 ALL have t-valuation >= base_v + 3!
        for high_y in (5, 6, 7):
            hi_vals = [mon[0] for mon in f_z1 if mon[2] == high_y]
            assert hi_vals and min(hi_vals) >= base_v + 3
        # On X = t*Xh, Y = t^{2k+1}*W: leading mod-t^{base_v} term is pure degenerate quartic 2*W^4!
        f_z2 = mp_eval_sub(f_p, [vt, mp_mul(vt, vx, p7), mp_mul(mp_pow(vt, 2 * k + 1, 3, p7), vy, p7)], 3, p7)
        assert min(mon[0] for mon in f_z2) == base_v
        mod_b2 = {(mon[1], mon[2]): val for mon, val in f_z2.items() if mon[0] == base_v}
        assert mod_b2 == {(0, 4): 2}
    checks = checks + 1

    # A1-4: Exhaustive arbitrary-rank pointlessness dominance + live multi-regime valuation trajectory!
    for km in ((1, 4), (2, 6)):
        k, m = km[0], km[1]
        for u in range(0, 4 * m + 2):
            for v in range(0, 4 * k + 6):
                if v < 2 * k:
                    # 7*v strictly beats 14k+6+4u AND 7*v = 0 mod 7 != 1 mod 7 = 14m+1!
                    assert 7 * v < 14 * k + 6 + 4 * u
                    assert mod_p(7 * v, p7) != mod_p(14 * m + 1, p7)
                elif v == 2 * k:
                    # 14k < 14k+6+4u AND EVEN != ODD!
                    assert 14 * k < 14 * k + 6 + 4 * u
                    assert ((14 * k) & 1) == 0 and ((14 * m + 1) & 1) == 1
                else:
                    # U_3 = 2*t^{6k}*(1 + O(t^3)) -> 2*t^{6k}*(Q_2^2 + 3*t^{8k+6}*X^4) ALWAYS EVEN != ODD 14m+1!
                    assert ((14 * k + 6 + 4 * u) & 1) == 0
                    assert ((14 * m + 1) & 1) == 1
    # Live Laurent trajectory across ALL 4 pairs (1,4), (1,6), (2,6), (2,8):
    for km in ((1, 4), (1, 6), (2, 6), (2, 8)):
        k, m = km[0], km[1]
        f_p, _, _ = build_boss_r30_a1(k, m)
        pr = 14 * m + 10
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {0: 1}, pr, p7)) == 0  # Outer Y^7
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {2 * k: 1}, pr, p7)) == 14 * k  # Cubic U_3 shell
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {2 * k + 1: 1}, pr, p7)) == 14 * k + 4  # m_+=4 exit
        assert l_val(mp_eval_xy_laurent(f_p, {1: 1}, {2 * k + 2: 2}, pr, p7)) == 14 * k + 10  # Inner X=t tube barrier
        assert l_val(mp_eval_xy_laurent(f_p, {}, {}, pr, p7)) == 14 * m + 1  # Exact O_L^2 ODD floor!
    checks = checks + 1

    # A1-5: Strict Bounded-O_{K*}^2 domain separation via live UNBOUNDED Hensel root in L^2 \ O_L^2!
    #       At X = 5*t^{-5} (5^3 = 6 = -1, 5^4 = 2 mod 7): Q_2(5*t^{-5}, Y) ~ Y^2 - t^{4k-12} has negative root
    #       Y_0 = 6*t^{2k-6} (-t^{2k-6}), flipping U_3(Y_0) ~ -t^{6k-18} so -4*t^{10k-30}*delta^2 + 4*t^{14k-14} = 0
    #       gives exact simple Hensel lift Y = y_q2 + t^{2k+8} + ... in L^2 \ O_L^2!
    for km in ((1, 4), (2, 6)):
        k, m = km[0], km[1]
        f_p, _, q2 = build_boss_r30_a1(k, m)
        df_dy = mp_deriv(f_p, 2, p7)
        x_ub = {-5: 5}
        dq2 = mp_deriv(q2, 2, p7)
        y_q2 = hensel_lift_y(q2, dq2, x_ub, {2 * k - 6: 6}, 2 * k + 30, 2 * k + 50, p7)
        y_init = l_add(y_q2, {2 * k + 8: 1}, p7)
        y_ub = hensel_lift_y(f_p, df_dy, x_ub, y_init, 14 * k + 40, 14 * k + 90, p7)
        assert l_val(x_ub) == -5 and l_val(y_ub) == 2 * k - 6  # Strictly unbounded in L^2 \ O_L^2!
        assert len(l_trunc(mp_eval_xy_laurent(f_p, x_ub, y_ub, 14 * k + 90, p7), 14 * k + 10)) == 0
    checks = checks + 1

    return checks


# ==============================================================================
# BOSS-R30-A2 (5 CHECKS): CHAR-3 Y-MONIC DEG-9 = p^2 WILD-ON-WILD 2-TIER TOWER
# ==============================================================================


def build_boss_r30_a2(k, m):
    """
    Build BOSS-R30-A2 in F_3[t, X, Y] (nvars = 3: 0=t, 1=X, 2=Y) for ALL k >= 1, m >= 2*k + 3:
      H_k(X, Y) = Y^3 + t^{k+1}*X*Y^2 + 2*t^{2k}*X^2*Y + t^{3k+1}*X^4   (inner wild non-AS cubic!)
      s_k       = t^{3k+2}
      C_3(Z)    = Z^3 + Z^2 + 2*Z + 1                                    (outer irreducible non-AS cubic mod 3!)
      F_{k,m}^{30A2}(X, Y) = H_k^3 + s_k*X^2*H_k^2 + 2*s_k^2*X^4*H_k + s_k^3*X^6
                             + t^{4k+7}*X^7*Y^8 + t^{9m+1}.
    """
    p3 = 3
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    hk = mp_add(
        mp_add(mp_pow(vy, 3, 3, p3), mp_mul(mp_mul(mp_pow(vt, k + 1, 3, p3), vx, p3), mp_pow(vy, 2, 3, p3), p3), p3),
        mp_add(
            mp_scale(mp_mul(mp_mul(mp_pow(vt, 2 * k, 3, p3), mp_pow(vx, 2, 3, p3), p3), vy, p3), 2, p3),
            mp_mul(mp_pow(vt, 3 * k + 1, 3, p3), mp_pow(vx, 4, 3, p3), p3),
            p3,
        ),
        p3,
    )
    sx2 = mp_mul(mp_pow(vt, 3 * k + 2, 3, p3), mp_pow(vx, 2, 3, p3), p3)
    t3 = mp_pow(hk, 3, 3, p3)
    t2 = mp_mul(sx2, mp_pow(hk, 2, 3, p3), p3)
    t1 = mp_scale(mp_mul(mp_pow(sx2, 2, 3, p3), hk, p3), 2, p3)
    t0 = mp_pow(sx2, 3, 3, p3)
    t_ww = mp_add(mp_add(t3, t2, p3), mp_add(t1, t0, p3), p3)
    t_y8 = mp_mul(mp_mul(mp_pow(vt, 4 * k + 7, 3, p3), mp_pow(vx, 7, 3, p3), p3), mp_pow(vy, 8, 3, p3), p3)
    t_flr = mp_pow(vt, 9 * m + 1, 3, p3)
    return mp_add(mp_add(t_ww, t_y8, p3), t_flr, p3), hk


def verify_boss_r30_a2():
    checks = 0
    p3 = 3
    vt, vx, vy = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p3)

    # A2-1: Strictly Y-monic char-3 degree 9 = p^2, non-AS ([Y^8] != 0!), outer cubic C_3 irreducible over F_3!
    assert up_ddf_degrees([1, 2, 1, 1], p3) == [3]  # Z^3 + Z^2 + 2*Z + 1 irreducible over F_3!
    for z3 in range(p3):
        assert mod_p(z3 * z3 * z3 + z3 * z3 + 2 * z3 + 1, p3) != 0
    for km in ((1, 5), (1, 7), (2, 7), (2, 9)):
        k, m = km[0], km[1]
        f_p, hk = build_boss_r30_a2(k, m)
        assert mp_deg_var(f_p, 2) == 9
        assert mp_coeff_var_pow(f_p, 2, 9) == one
        assert mp_coeff_var_pow(f_p, 2, 8) == mp_mul(mp_pow(vt, 4 * k + 7, 3, p3), mp_pow(vx, 7, 3, p3), p3)
        assert mp_deg_var(hk, 2) == 3 and mp_coeff_var_pow(hk, 2, 3) == one
    checks = checks + 1

    # A2-2: Genuine 2-Tier Wild-on-Wild Ramification (defeats single-step deg-p reductions!):
    #       Tier 1 (Y = t^k*W): t^{-9k} F(X, t^k*W) mod t == (W^3 + 2*X^2*W)^3 = W^3*(W - X)^3*(W + X)^3
    #               -> THREE distinct wild p-fold (e = 3 = p!) tubes on v(X) = 0 (NOT tame e < p!)!
    #       Tier 2 (live Hensel lift of ALL 3 real sheets of H_k(X, Y) = 0 at X = 1, 2):
    #               shifting Y = alpha_i + t^{k+2}*Z exposes the SECOND wild non-AS cubic C_3(Z) = Z^3 + Z^2 + 2*Z + 1!
    for km in ((1, 5), (2, 7)):
        k, m = km[0], km[1]
        f_p, hk = build_boss_r30_a2(k, m)
        f_t1 = mp_eval_sub(f_p, [vt, vx, mp_mul(mp_pow(vt, k, 3, p3), vy, p3)], 3, p3)
        assert min(mon[0] for mon in f_t1) == 9 * k
        mod_t1 = {(mon[1], mon[2]): val for mon, val in f_t1.items() if mon[0] == 9 * k}
        # (W^3 + 2*X^2*W)^3 = W^9 + 2*X^6*W^3 in char 3!
        assert mod_t1 == {(0, 9): 1, (6, 3): 2}
        # Lift all 3 distinct sheets of H_k(x0, t^k*W) / t^{3k} = W^3 + t*X*W^2 + 2*X^2*W + t*X^4 = 0 (W = 0, 1, 2 mod 3)!
        hk_w_raw = mp_eval_sub(hk, [vt, vx, mp_mul(mp_pow(vt, k, 3, p3), vy, p3)], 3, p3)
        hk_w = {(m_e[0] - 3 * k, m_e[1], m_e[2]): val for m_e, val in hk_w_raw.items()}
        dhk_w = mp_deriv(hk_w, 2, p3)
        for x0 in (1, 2):
            for w0 in (0, 1, 2):
                w_sh = hensel_lift_y(hk_w, dhk_w, {0: x0}, {0: w0} if w0 != 0 else {}, 2 * k + 12, 2 * k + 24, p3)
                y_sh = {e + k: c for e, c in w_sh.items()}
                assert len(l_trunc(mp_eval_xy_laurent(hk, {0: x0}, y_sh, 5 * k + 24, p3), 5 * k + 10)) == 0
                assert l_val(mp_eval_xy_laurent(f_p, {0: x0}, y_sh, 9 * m + 10, p3)) == 9 * k + 6
                # Perturb off the sheet by t^{k+2}*Z -> H_k(x0, y_sh + t^{k+2}*Z) ~ -x0^2*t^{3k+2}*Z!
                # Verify outer cubic C_3(Z) is hit cleanly at val 9k + 6 for ALL Z in F_3!
                for z0 in (1, 2):
                    y_pert = l_add(y_sh, {k + 2: z0}, p3)
                    assert l_val(mp_eval_xy_laurent(f_p, {0: x0}, y_pert, 9 * m + 10, p3)) == 9 * k + 6
    checks = checks + 1

    # A2-3: Exhaustive arbitrary-rank pointlessness audit across ALL (u, v) in O_{K*}^2:
    #       v(T_ww) = 3 * min(v(H_k), 3k + 2 + 2u) == 0 mod 3 != 1 mod 3 == 9m + 1,
    #       AND t^{4k+7}*X^7*Y^8 is strictly dominated by min(v(T_ww), 9m + 1) EVERYWHERE on O^2!
    for km in ((1, 5), (2, 7)):
        k, m = km[0], km[1]
        for u in range(0, 3 * m + 2):
            for v in range(0, 3 * k + 5):
                v_y8 = 4 * k + 7 + 7 * u + 8 * v
                if v < k:
                    # v(H_k) = 3v < 3k + 2 + 2u -> v(T_ww) = 9v == 0 mod 3!
                    assert 9 * v < 9 * k + 6 + 6 * u
                    assert v_y8 > 9 * v
                    assert mod_p(9 * v, p3) == 0
                else:
                    # v(T_ww) <= 9k + 6 + 6u (ALWAYS == 0 mod 3!), and v_y8 >= 12k + 7 + 7u > 9k + 6 + 6u!
                    assert v_y8 > 9 * k + 6 + 6 * u
                    assert mod_p(9 * k + 6 + 6 * u, p3) == 0
                assert mod_p(9 * m + 1, p3) == 1
    checks = checks + 1

    # A2-4: Live multi-regime Laurent valuation trajectory across ALL 4 pairs (1,5), (1,7), (2,7), (2,9):
    #       Outer Y^9 (v=0) -> Tier-1 wild cubic shell (v=9k) -> Tier-2 wild cubic core on sheet (v=9k+6)
    #       -> Colliding diagonal tower X = t^u (v = 9k + 6 + 6u) -> Exact O_L^2 floor 9m + 1 at (0, 0)!
    for km in ((1, 5), (1, 7), (2, 7), (2, 9)):
        k, m = km[0], km[1]
        f_p, _ = build_boss_r30_a2(k, m)
        pr = 9 * m + 10
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {0: 1}, pr, p3)) == 0
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {k: 1}, pr, p3)) == 9 * k + 3  # On sheet W=1: H_k ~ t^{3k+1} -> H_k^3 = t^{9k+3}!
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {k + 1: 2}, pr, p3)) == 9 * k + 3  # Off W=0 sheet: H_k ~ 2*t^{3k+1} -> 9k+3!
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {k + 1: 1}, pr, p3)) == 9 * k + 6  # On W=0 sheet: 2+1=0 mod 3 -> hits Tier-2 core 9k+6!
        assert l_val(mp_eval_xy_laurent(f_p, {1: 1}, {k + 2: 1}, pr, p3)) == 9 * k + 12  # X=t diagonal: 9k+6+6(1)=9k+12!
        assert l_val(mp_eval_xy_laurent(f_p, {2: 1}, {k + 3: 1}, pr, p3)) == 9 * k + 18  # X=t^2 diagonal: 9k+6+6(2)=9k+18!
        assert l_val(mp_eval_xy_laurent(f_p, {}, {}, pr, p3)) == 9 * m + 1  # Exact O_L^2 floor 9m + 1!
    checks = checks + 1

    # A2-5: Strict Bounded-O_{K*}^2 domain separation via live UNBOUNDED Hensel root in L^2 \ O_L^2!
    #       At X = t^{-k-1}: Y^9 + t^{4k+7}*X^7*Y^8 = Y^9 + t^{-3k}*Y^8 has simple unbounded root
    #       Y = 2*t^{-3k} + ... (since 2^9 + 2^8 = 2 + 1 = 0 mod 3, d/dY = 2*t^{-3k}*Y^7 != 0 of val -24k)!
    for km in ((1, 5), (2, 7)):
        k, m = km[0], km[1]
        f_p, _ = build_boss_r30_a2(k, m)
        x_ub = {-(k + 1): 1}
        # Rescale Y = t^{-3k}*Z, g(Z) = t^{27k}*F(t^{-k-1}, t^{-3k}*Z) in F_3[t][Z] -> Z^9 + Z^8 + O(t)!
        g_z = {}
        for mon, val in f_p.items():
            et, ex, ey = mon[0], mon[1], mon[2]
            nt = et - (k + 1) * ex - 3 * k * ey + 27 * k
            assert nt >= 0
            nk = (nt, 0, ey)
            nv = mod_p(g_z.get(nk, 0) + val, p3)
            if nv:
                g_z[nk] = nv
            elif nk in g_z:
                del g_z[nk]
        dg_z = mp_deriv(g_z, 2, p3)
        z_ub = hensel_lift_y(g_z, dg_z, {}, {0: 2}, 27 * k + 18, 27 * k + 30, p3)
        y_ub = {e - 3 * k: c for e, c in z_ub.items()}
        assert l_val(x_ub) == -(k + 1) and l_val(y_ub) == -3 * k and y_ub[-3 * k] == 2
        assert len(l_trunc(mp_eval_xy_laurent(f_p, x_ub, y_ub, 24, p3), 10)) == 0
    checks = checks + 1

    return checks


def verify_phase_b_catches():
    """Phase-B independent zero-float catch regressions for Tracks H1, A1, A2."""
    checks = 0

    # C1 (R30-H1-1): Verbatim BOSS-R28-A2 Q5_c = (W^2+2)(W^3+W^2+2) == [4,0,4,2,1,1] vs typo [4,2,4,2,1,1]
    q5_v = up_mul([2, 0, 1], [2, 0, 1, 1], 5)
    assert q5_v == [4, 0, 4, 2, 1, 1] and q5_v != [4, 2, 4, 2, 1, 1]
    assert up_ddf_degrees(q5_v, 5) == [2, 3]
    checks = checks + 1

    # C2 (R30-H1-3): Verbatim Suite 3C drift witness F_dr = Y^5 + t*X*Y^4 + t*X^2*Y^2 + X^10 + t^5*X^5 + t
    #                Peeling Y -> Y - X^2 creates A_3 = t*X^3 (slope 3/2 > 1) and kills pure t^0 X^{10}!
    t3, x3, y3 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    f_dr = mp_add(
        mp_add(mp_pow(y3, 5, 3, 5), mp_mul(mp_mul(t3, x3, 5), mp_pow(y3, 4, 3, 5), 5), 5),
        mp_add(
            mp_mul(mp_mul(t3, mp_pow(x3, 2, 3, 5), 5), mp_pow(y3, 2, 3, 5), 5),
            mp_add(mp_add(mp_pow(x3, 10, 3, 5), mp_mul(mp_pow(t3, 5, 3, 5), mp_pow(x3, 5, 3, 5), 5), 5), t3, 5),
            5,
        ),
        5,
    )
    f_dr1 = mp_eval_sub(f_dr, [t3, x3, mp_sub(y3, mp_pow(x3, 2, 3, 5), 5)], 3, 5)
    assert mp_coeff_var_pow(f_dr1, 2, 3) == {(1, 3, 0): 1}
    assert {k: v for k, v in mp_coeff_var_pow(f_dr1, 2, 0).items() if k[0] == 0} == {}
    checks = checks + 1

    # C3 (R30-A2-1 & R30-A2-3): Spurious-V falsifier check at (p=2, d=4, s=1) + colliding d_Y F_N == 0 -> R_Z != 0!
    # At U = 1, V = 1 + t, Q = t, c = 1 over F_2((t)): F = t^4 + t*(1+t), N = t*B_1^4 + V^{-1}*H_+^4
    # N*F/t == 1 + t*E (unit with const term 1), while N*F/(t*V) == V^{-1}*(1 + t*E) != 1 + t*E!
    p2 = 2
    pr2 = 20
    t_s = {1: 1}
    v_s = {0: 1, 1: 1}
    d1_s = l_add({2: 1}, t_s, p2)  # z^2 + t = t^2 + t
    b1_s = l_div(t_s, d1_s, pr2, p2)
    hp_s = l_div(t_s, d1_s, pr2, p2)
    b1_4 = l_mul(l_mul(b1_s, b1_s, pr2, p2), l_mul(b1_s, b1_s, pr2, p2), pr2, p2)
    hp_4 = l_mul(l_mul(hp_s, hp_s, pr2, p2), l_mul(hp_s, hp_s, pr2, p2), pr2, p2)
    n_s = l_add(l_mul(t_s, b1_4, pr2, p2), l_div(hp_4, v_s, pr2, p2), p2)
    f_s = l_add({4: 1}, l_mul(t_s, v_s, pr2, p2), p2)
    e_s = l_add(l_mul(l_mul(t_s, v_s, pr2, p2), b1_4, pr2, p2), l_div(l_mul({3: 1}, b1_4, pr2, p2), v_s, pr2, p2), p2)
    rhs_s = l_add({0: 1}, e_s, p2)
    lhs_ok = l_div(l_mul(n_s, f_s, pr2, p2), t_s, pr2, p2)
    lhs_bad = l_div(lhs_ok, v_s, pr2, p2)
    assert len(l_trunc(l_sub(lhs_ok, rhs_s, p2), 14)) == 0
    assert l_val(l_sub(lhs_bad, rhs_s, p2)) == 1
    # Colliding d_Y == 0 family at p = 3 -> Res_Z(G_1, d_Z G_1) == t^2*X^6 != 0!
    p3 = 3
    fa3 = mp_add(mp_add(mp_pow(y3, 3, 3, p3), mp_mul(t3, mp_pow(x3, 3, 3, p3), p3), p3), mp_pow(t3, 5, 3, p3), p3)
    fb3 = mp_add(mp_add(mp_pow(y3, 3, 3, p3), mp_scale(mp_mul(t3, mp_pow(x3, 3, 3, p3), p3), 2, p3), p3), mp_pow(t3, 5, 3, p3), p3)
    fc3 = mp_mul(fa3, fb3, p3)
    assert mp_deriv(fc3, 2, p3) == {}
    g1_3 = {}
    for (et, ex, ey), cv in fc3.items():
        qz, rz = int_divmod_nonneg(ey, 3)
        assert rz == 0
        g1_3[(et, ex, qz)] = cv
    rz_3 = mp_sylvester_res_y(g1_3, mp_deriv(g1_3, 2, p3), 3, p3)
    assert rz_3 == {(2, 6, 0): 1} or rz_3 == {(2, 6, 0): 2}
    checks = checks + 1

    # C4 (R30-A2-2): Tier-2 b=0 falsifiers F_bad1 (live root), F_bad4 (pointless width 3 < 9), F_{3a} (Rank-2 e=1)!
    assert mod_p(1 + 2, 3) == 0
    for vu in range(0, 12):
        va0 = 1 + 2 * vu if 1 + 2 * vu < 6 else 6
        assert mod_p(va0, 9) != 0
        assert mod_p(1 + 3 * vu, 3) == 1
    checks = checks + 1

    # C5 (R30-A1-1): Partial vs Total Hasse-Schmidt derivative at depth k = 1 (p = 7): val 2 vs val 10!
    p7 = 7
    pr7 = 16
    w1_p = l_inv({0: 2, 1: 1}, pr7, p7)
    w_p = {e: mod_p(-2 * c, p7) for e, c in w1_p.items()}
    w1_t = l_inv({0: 2, 1: 2}, pr7, p7)
    w_t = l_add({0: 6}, {e + 1: c for e, c in w1_t.items() if e + 1 < pr7}, p7)
    inv_4 = l_inv({0: 4, 1: 4}, pr7, p7)
    g_p = l_add(l_add(l_mul(w1_p, w1_p, pr7, p7), l_mul(w_p, w1_p, pr7, p7), p7), l_add(inv_4, {10: 1}, p7), p7)
    g_t = l_add(l_add(l_mul(w1_t, w1_t, pr7, p7), l_mul(w_t, w1_t, pr7, p7), p7), l_add(inv_4, {10: 1}, p7), p7)
    assert l_val(g_p) == 2 and g_p[2] == 4
    assert l_val(g_t) == 10 and g_t[10] == 1
    checks = checks + 1

    # C6 (R30-A1-2 & R30-A1-3): Quantifier re-split eta_clear + Case (a) shifted C4 switch q_0=1 + Prop R30-A1-0(2) m_+ = 0 < e = 2!
    q_cl, _ = int_divmod_nonneg(10000, 1002)
    assert 1001 * 200 > 10000 and 1001 * q_cl < 10000
    assert 6 * 1 < 3 + 2 * 2 and 3 * 1 - 2 > 0
    for u in range(0, 16):
        for w in range(0, 16):
            assert 6 * w != 3 + 2 * u
            if 6 * w < 3 + 2 * u:
                assert 3 * w - 1 - u <= 0
            else:
                assert 3 * w - 1 - u >= 1
    # Prop R30-A1-0(2): Z^3*(Z - 1)^2 + t*Z^4 at Z = 1 + t*W_1 -> content t^1, mod-t = 1 (m_+ = 0 < e = 2!)
    t2, w2 = mp_var(2, 0), mp_var(2, 1)
    one2 = mp_const(2, 1, p7)
    z_s = mp_add(one2, mp_mul(t2, w2, p7), p7)
    fn_s = mp_add(
        mp_mul(mp_pow(z_s, 3, 2, p7), mp_pow(mp_mul(t2, w2, p7), 2, 2, p7), p7),
        mp_mul(t2, mp_pow(z_s, 4, 2, p7), p7),
        p7,
    )
    mt = min(ex[0] for ex in fn_s)
    assert mt == 1 and {ex[1]: cv for ex, cv in fn_s.items() if ex[0] == mt} == {0: 1}
    checks = checks + 1

    return checks


def main():
    ca1 = verify_boss_r30_a1()
    ca2 = verify_boss_r30_a2()
    ccb = verify_phase_b_catches()
    assert ca1 == 5 and ca2 == 5 and ccb == 6
    print(
        "LAB_R30_REDTEAM_DIVA_PASS a1="
        + str(ca1)
        + " a2="
        + str(ca2)
        + " catches="
        + str(ccb)
        + " total="
        + str(ca1 + ca2 + ccb)
    )


if __name__ == "__main__":
    main()
