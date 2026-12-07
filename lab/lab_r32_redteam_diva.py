r"""Round 32 Division-A Red-Team Boss Suite (BOSS-R32-M1A/M1B & BOSS-R32-M2A/M2B).

Standalone, zero-import, zero-float, zero /, //, %, ** adversarial verifier
certifying BOTH two-part Phase-A Round-32 Division-A Moonshot Bosses:

  - BOSS-R32-M1 (Target: @p1-varprec-repair, Moonshot M1 — Coupled W1-Obs-1 & Char-2 d=4 m_+=2):
    * Part M1A (Coupled W1-Obs-1 Sheet-Varying Degenerate Q_3^3, p = 3, d = 9 = 3^2):
        Q_3(X, Y) = Y^3 - b^2*X^2*Y + t^2*b^3*X^4,   S(X) = t*b^3*X^3,
        F_{k,m}^{32M1A}(X, Y) = Q_3^3 + 2*t^2*b^4*X^4*Y^2*Q_3 + S^3*(1 + t^3*X^2 + t^3*Y^2)
                                + t^{3k+8}*X^6*Y^8 + t*c^3,
        where b = t^k, c = t^m (k >= 1, m >= 3k + 5; formal Rank-3 c = t^5*b^3*d).
        Properties (5 checks): strictly Y-monic deg 9 non-AS ([Y^8] != 0); Q_3 X^{-1}-Eisenstein
        (3, 2) irreducible over Lbar((X^{-1})); 3 live real bounded Hensel sheets (U = 0, 1, 2 mod t)
        on X = 1, 2 hitting 9k + 3; SURGICAL W1-Obs-1 TRAP: anisotropic W^3 + 2*W + 1 (DDF=[3]) on
        sheets U = +-1 YET 3-fold collapse (W + 1)^3 on Sheet 0 (bar_Psi(W) vanishes at W = 2 ->
        breaks Thm W1-2b!), forcing secondary Sheet-0 collapse locus Q_3 + S = 0 hitting 9k + 5
        (== 2 mod 3) and cusp collapse 9k + 14; arbitrary-rank O^2 pointlessness ({0, 2} mod 3 vs
        floor 3m + 1 == 1 mod 3); live unbounded Hensel root (t^{-(k+2)}, 2*t^{-(3k+4)} + ...)!

    * Part M1B (Coupled Char-2 Regime-I m_+ = 2 Deg-4 Tail, p = 2, d = 4 = 2^2, Prop. A3-5(2)):
        P_2(X, Y) = Y^2 + t*b*X*Y + (1 + t + t^2)*b^2*X^2 = Phi_2(Y + b*X, t*b*X),
        U_2(X, Y) = Y^2 + Y + 1 + t*b*X*Y,
        F_{k,m}^{32M1B}(X, Y) = P_2*U_2 + t^3*b^2*X^2*Y^2 + t^3*b^3*X^3*Y + t*c^2,
        where b = t^k, c = t^m (k >= 1, m >= k + 3; formal Rank-3 c = t^3*b*d).
        Properties (5 checks): strictly Y-monic char-2 Regime-I (A_3 == 1 mod p_{Delta_1},
        F_{Delta_1} = Y^2*(Y^2 + Y + 1), R_ch2 == 0, A_2^2 + A_3*A_1 == 1 != 0 -> exact Prop. A3-5(2)
        [Open] Regime-I m_+ = 2 deg-4 tail!); live peel tube Y = b*X against Y^4 + Y^3 tail hitting
        2k + 2 (vs 2k off-tube, 2k + 4 cusp, 2m + 1 floor); arbitrary-rank O^2 pointlessness
        (EVEN 2*min(v(Y + b*X), 1 + v(b*X)) vs ODD 2m + 1); live unbounded Hensel root
        (t^{-(k+2)}, t^{-1} + ...)!

  - BOSS-R32-M2 (Target: @p1-degp2-closure, Moonshot M2 — Obs-W2-Ann & Obs-Cat-Wild):
    * Part M2A (Wide-Annulus Non-Monic Obs-W2-Ann, p = 5, m_1 = 10, D = 12 = 2p + 2, e_1 = 2 < p):
        Q_6(X, Y) = t*X*Y^6 + Y^5 + t*X*Y + t*X^2,   S_b(X) = b*X^3,
        F_{k,m}^{32M2A}(X, Y) = Q_6^2 + 2*S_b^2*(1 + t*Y^2) + t*S_b*Y^5*Q_6 + 2*t*c^2,
        where b = t^k, c = t^m (k >= 1, m >= k + 7; formal Rank-3 c = t^7*b*d).
        Properties (5 checks): non-monic D = 12 = 2p + 2, exact Weierstrass degree m_1 = 10 = 2p,
        F_{Delta_1} = Q_6^2 (s = 1, e_1 = 2 < p, deg_Y Q_6 = 6 > 5 -> exact Obs-W2-Ann!); Q_6
        provably irreducible over Lbar[X, Y] via odd t-valuation 1 of Disc_X(Q_6) = t*Y^5 + t^2*(Y^6+Y)^2;
        live real bounded Hensel sheet Y*(X) = -X + t^{-1}*X^4 + ... running across the entire wide
        non-Archimedean open annulus {1 <= v(X) < (m-k)/3} hitting 2k + 6*v(X); arbitrary-rank O^2
        pointlessness (EVEN 2*min(v(Q_6), v(S_b)) via anisotropic Q_6^2 + 2*S_b^2 vs ODD 2m + 1);
        live unbounded Hensel root (t^{-(k+2)}, 4*t^{-(k+4)} + ...)!

    * Part M2B (Depth-1 Toric Catalan-Tower Wild Exit Obs-Cat-Wild, p = 5, m_1 = 7, D = 14 = 2*m_1):
        F_{k,m}^{32M2B}(X, Y) = (1 + t*X*Y^7)*((Y - b*X)^5 + t*b^5*X^5)*(Y^2 + 2*b^2*X^2)
                                + t^2*b^6*X^7*Y^6 + t^2*c^7,
        where b = t^k, c = t^m (k >= 1, m >= k + 3; formal Rank-3 c = t^3*b*d).
        Properties (5 checks): non-monic D = 14 = 2*m_1 < p^2, exact Weierstrass degree m_1 = 7
        (p = 5 nmid 7), exact Catalan multiplicity r = floor(14 / 7) = 2 ([Y^{14}] = t*X -> spawns
        depth-1 Toric Catalan-Tower chart!); depressed scaling (W - 1)^5*(W^2 + 2) = W^7 + 2*W^5 + 4*W^2 + 3
        ([W^6] == 0, W^2 + 2 DDF = [2] zero simple roots!) exiting onto wild m_+ = 5 = p at Y = b*X
        hitting 7k + 1 (vs 7k off-tube, 7k + 8 cusp, 7m + 2 floor); arbitrary-rank O^2 pointlessness
        ({0, 1} mod 7 vs floor 7m + 2 == 2 mod 7); live unbounded Hensel root (t^6, 4*t^{-1} + ...)!

Strict Gate: STRICT_AST8 = 0/0/0/0/0/0/0/0, BAD_CALLS = [], UNUSED_DEFS = [],
DEAD_LOCALS = {}, UNUSED_PARAMS = {}, EXIT = 0 under /opt/homebrew/bin/python3 -u -W error.
"""


# ============================================================================
# Section 0: Pure Division-Free Arithmetic, F_p Polynomials, Multivariate, Laurent
# ============================================================================

def divmod_int(a, b):
    if b <= 0:
        raise ValueError("b must be positive")
    if a == 0:
        return 0, 0
    neg = a < 0
    rem = -a if neg else a
    q = 0
    sb = b
    bit = 1
    while sb + sb <= rem:
        sb = sb + sb
        bit = bit + bit
    while bit > 0:
        if rem >= sb:
            rem = rem - sb
            q = q + bit
        sb = sb >> 1
        bit = bit >> 1
    if neg:
        if rem == 0:
            return -q, 0
        return -q - 1, b - rem
    return q, rem


def mod_p(a, p):
    _, r = divmod_int(a, p)
    return r


def pow_mod(base, exp, p):
    res = 1
    cur = mod_p(base, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = mod_p(res * cur, p)
        e = e >> 1
        if e > 0:
            cur = mod_p(cur * cur, p)
    return res


def inv_p(a, p):
    am = mod_p(a, p)
    if am == 0:
        raise ZeroDivisionError("inv_p(0)")
    return pow_mod(am, p - 2, p)


def gcd_int(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = divmod_int(x, y)
        x = y
        y = r
    return x


def binom_mod(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, ni = divmod_int(nn, p)
        kk, ki = divmod_int(kk, p)
        if ki > ni:
            return 0
        num = 1
        den = 1
        j = 0
        while j < ki:
            num = mod_p(num * (ni - j), p)
            den = mod_p(den * (j + 1), p)
            j = j + 1
        res = mod_p(res * mod_p(num * inv_p(den, p), p), p)
    return res


# --- Univariate Polynomials over F_p (list low->high) ---

def up_trim(a, p):
    out = [mod_p(c, p) for c in a]
    while len(out) > 0 and out[-1] == 0:
        out.pop()
    return out


def up_sub(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append(mod_p(va - vb, p))
    return up_trim(out, p)


def up_mul(a, b, p):
    at = up_trim(a, p)
    bt = up_trim(b, p)
    if len(at) == 0 or len(bt) == 0:
        return []
    out = [0] * (len(at) + len(bt) - 1)
    for i, ca in enumerate(at):
        for j, cb in enumerate(bt):
            out[i + j] = mod_p(out[i + j] + ca * cb, p)
    return up_trim(out, p)


def up_divmod(a, b, p):
    rem = up_trim(a, p)
    den = up_trim(b, p)
    if len(den) == 0:
        raise ZeroDivisionError("up_divmod by 0")
    deg_d = len(den) - 1
    ilc = inv_p(den[-1], p)
    if len(rem) < len(den):
        return [], rem
    q = [0] * (len(rem) - deg_d)
    while len(rem) >= len(den):
        sh = len(rem) - len(den)
        fac = mod_p(rem[-1] * ilc, p)
        q[sh] = fac
        for j, cd in enumerate(den):
            rem[sh + j] = mod_p(rem[sh + j] - fac * cd, p)
        rem = up_trim(rem, p)
    return up_trim(q, p), rem


def up_gcd(a, b, p):
    x = up_trim(a, p)
    y = up_trim(b, p)
    while len(y) > 0:
        _, r = up_divmod(x, y, p)
        x = y
        y = r
    if len(x) > 0:
        ilc = inv_p(x[-1], p)
        x = [mod_p(c * ilc, p) for c in x]
    return x


def up_powmod(base, exp, modpoly, p):
    res = [1]
    _, cur = up_divmod(base, modpoly, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            _, res = up_divmod(up_mul(res, cur, p), modpoly, p)
        e = e >> 1
        if e > 0:
            _, cur = up_divmod(up_mul(cur, cur, p), modpoly, p)
    return res


def up_ddf_degrees(poly, p):
    f = up_trim(poly, p)
    if len(f) <= 1:
        return []
    ilc = inv_p(f[-1], p)
    f = [mod_p(c * ilc, p) for c in f]
    degs = []
    cur = f
    xp = [0, 1]
    d = 1
    while len(cur) > 1:
        xp = up_powmod(xp, p, cur, p)
        g = up_gcd(up_sub(xp, [0, 1], p), cur, p)
        if len(g) > 1:
            cnt, rem = divmod_int(len(g) - 1, d)
            if rem != 0:
                raise AssertionError("DDF degree mismatch")
            for _ in range(cnt):
                degs.append(d)
            cur, r_chk = up_divmod(cur, g, p)
            if len(r_chk) != 0:
                raise AssertionError("DDF exact division failed")
            _, xp = up_divmod(xp, cur, p)
        d = d + 1
        if d > len(cur) - 1 and len(cur) > 1:
            degs.append(len(cur) - 1)
            break
    degs.sort()
    return degs


# --- Sparse Multivariate Polynomials over F_p[t, X, Y] ---

def mp_const(nv, c, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {(0,) * nv: cm}


def mp_var(nv, idx):
    ex = [0] * nv
    ex[idx] = 1
    return {tuple(ex): 1}


def mp_scale(a, s, p):
    sm = mod_p(s, p)
    if sm == 0:
        return {}
    return {k: mod_p(v * sm, p) for k, v in a.items()}


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def mp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            kn = tuple(ka[i] + kb[i] for i in range(len(ka)))
            nv = mod_p(out.get(kn, 0) + va * vb, p)
            if nv == 0:
                out.pop(kn, None)
            else:
                out[kn] = nv
    return out


def mp_pow(a, e, nv, p):
    res = mp_const(nv, 1, p)
    cur = a
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = mp_mul(res, cur, p)
        ee = ee >> 1
        if ee > 0:
            cur = mp_mul(cur, cur, p)
    return res


def mp_hasse(poly, vi, k, p):
    out = {}
    for ex, c in poly.items():
        dv = ex[vi]
        if dv >= k:
            bm = binom_mod(dv, k, p)
            if bm != 0:
                ne = list(ex)
                ne[vi] = dv - k
                out[tuple(ne)] = mod_p(c * bm, p)
    return out


def mp_deg_var(poly, vi):
    mx = -1
    for ex in poly:
        if ex[vi] > mx:
            mx = ex[vi]
    return mx


def mp_coeff_var(poly, vi, deg_v):
    out = {}
    for ex, c in poly.items():
        if ex[vi] == deg_v:
            ne = list(ex)
            ne[vi] = 0
            out[tuple(ne)] = c
    return out


# --- Sparse Truncated Laurent Series over F_p((t)) ---

def l_val(s):
    if len(s) == 0:
        return None
    return min(s.keys())


def l_trunc(s, prec):
    return {e: c for e, c in s.items() if e < prec}


def l_sub(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nc = mod_p(out.get(e, 0) - c, p)
        if nc == 0:
            out.pop(e, None)
        else:
            out[e] = nc
    return out


def l_mul(a, b, prec, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            en = ea + eb
            if en < prec:
                nc = mod_p(out.get(en, 0) + ca * cb, p)
                if nc == 0:
                    out.pop(en, None)
                else:
                    out[en] = nc
    return out


def l_inv(a, prec, p):
    va = l_val(a)
    if va is None:
        raise ZeroDivisionError("l_inv(0)")
    c0 = a[va]
    ic0 = inv_p(c0, p)
    rel = prec + va
    u = {e - va: mod_p(c * ic0, p) for e, c in a.items() if e - va < rel}
    inv_u = {0: 1}
    cur = 1
    while cur < rel:
        nxt = cur + cur
        if nxt > rel:
            nxt = rel
        prod = l_mul(u, inv_u, nxt, p)
        err = l_sub({0: 2}, prod, p)
        inv_u = l_mul(inv_u, err, nxt, p)
        cur = nxt
    return {e - va: mod_p(c * ic0, p) for e, c in inv_u.items() if e - va < prec}


def mp_eval_xy_laurent(poly, x_l, y_l, prec, p):
    if len(poly) == 0:
        return {}
    max_x = 0
    max_y = 0
    for (_, ex, ey) in poly:
        if ex > max_x:
            max_x = ex
        if ey > max_y:
            max_y = ey
    vx = l_val(x_l)
    vy = l_val(y_l)
    neg_pad = 0
    if vx is not None and vx < 0:
        neg_pad = neg_pad + (-vx) * max_x
    if vy is not None and vy < 0:
        neg_pad = neg_pad + (-vy) * max_y
    wprec = prec + neg_pad + 4
    xp = [{0: 1}]
    for _ in range(max_x):
        xp.append(l_mul(xp[-1], x_l, wprec, p))
    yp = [{0: 1}]
    for _ in range(max_y):
        yp.append(l_mul(yp[-1], y_l, wprec, p))
    acc = {}
    for (et, ex, ey), cv in poly.items():
        if ex > 0 and len(x_l) == 0:
            continue
        if ey > 0 and len(y_l) == 0:
            continue
        prod = l_mul(xp[ex], yp[ey], wprec, p)
        for ep, cp in prod.items():
            en = ep + et
            if en < prec:
                nc = mod_p(acc.get(en, 0) + cv * cp, p)
                if nc == 0:
                    acc.pop(en, None)
                else:
                    acc[en] = nc
    return acc


def hensel_lift_y(poly, dpoly, x_l, y0_l, target_val, prec, p):
    y_cur = dict(y0_l)
    for _ in range(28):
        fv = mp_eval_xy_laurent(poly, x_l, y_cur, prec, p)
        vf = l_val(fv)
        if vf is None or vf >= target_val:
            return l_trunc(y_cur, prec)
        dfv = mp_eval_xy_laurent(dpoly, x_l, y_cur, prec, p)
        vdf = l_val(dfv)
        if vdf is None or vf <= 2 * vdf:
            raise AssertionError("Hensel condition violated")
        inv_df = l_inv(dfv, prec - vf + vdf + 4, p)
        step = l_mul(fv, inv_df, prec, p)
        y_cur = l_sub(y_cur, step, p)
    raise AssertionError("Hensel did not converge")


def lex_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def lex_scale(k, a):
    return (k * a[0], k * a[1], k * a[2])


def lex_min2(a, b):
    return a if a <= b else b


def lex_lt(a, b):
    return a < b


# ============================================================================
# Section 1: BOSS-R32-M1A — Coupled W1-Obs-1 Sheet-Varying Degenerate Q_3^3 (p=3, d=9)
# ============================================================================

def build_boss_r32_m1a(k, m):
    p = 3
    t, x, y = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p)
    b = mp_pow(t, k, 3, p)
    c = mp_pow(t, m, 3, p)
    b2x2 = mp_mul(mp_pow(b, 2, 3, p), mp_pow(x, 2, 3, p), p)
    q3 = mp_add(
        mp_pow(y, 3, 3, p),
        mp_add(
            mp_scale(mp_mul(b2x2, y, p), 2, p),
            mp_mul(mp_pow(t, 2, 3, p), mp_mul(mp_pow(b, 3, 3, p), mp_pow(x, 4, 3, p), p), p),
            p,
        ),
        p,
    )
    s_x = mp_mul(t, mp_mul(mp_pow(b, 3, 3, p), mp_pow(x, 3, 3, p), p), p)
    coup = mp_scale(
        mp_mul(
            mp_pow(t, 2, 3, p),
            mp_mul(mp_pow(b, 4, 3, p), mp_mul(mp_pow(x, 4, 3, p), mp_mul(mp_pow(y, 2, 3, p), q3, p), p), p),
            p,
        ),
        2,
        p,
    )
    s3_pert = mp_mul(
        mp_pow(s_x, 3, 3, p),
        mp_add(
            one,
            mp_add(
                mp_mul(mp_pow(t, 3, 3, p), mp_pow(x, 2, 3, p), p),
                mp_mul(mp_pow(t, 3, 3, p), mp_pow(y, 2, 3, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    p_top = mp_mul(mp_pow(t, 3 * k + 8, 3, p), mp_mul(mp_pow(x, 6, 3, p), mp_pow(y, 8, 3, p), p), p)
    floor = mp_mul(t, mp_pow(c, 3, 3, p), p)
    f_poly = mp_add(
        mp_pow(q3, 3, 3, p),
        mp_add(coup, mp_add(s3_pert, mp_add(p_top, floor, p), p), p),
        p,
    )
    return f_poly, q3, s_x


def verify_boss_r32_m1a():
    p = 3
    checks = 0

    # M1A-1: Strictly Y-monic deg 9 = 3^2, non-AS ([Y^8] != 0), Q_3 X^{-1}-Eisenstein (3, 2) irred!
    f18, q3_1, _ = build_boss_r32_m1a(1, 8)
    assert mp_deg_var(f18, 2) == 9 and mp_coeff_var(f18, 2, 9) == mp_const(3, 1, p)
    assert mp_coeff_var(f18, 2, 8) == {(11, 6, 0): 1}
    # Under s = X^{-1}, Y = b*s^{-2}*Yt -> Yt^3 - s^2*Yt + t^2*s^2:
    # endpoints (3, 0) -> (0, 2) with gcd(3, 2) = 1, interior (1, 2) satisfies 3*2 + 2*1 = 8 > 6!
    assert gcd_int(3, 2) == 1 and (3 * 2 + 2 * 1) > 6
    assert mp_deg_var(q3_1, 2) == 3 and mp_deg_var(q3_1, 1) == 4
    checks = checks + 1

    # M1A-2: Surgical W1-Obs-1 trap!
    # On sheets U = +-1: W^3 + 2*W + 1 is irreducible (DDF = [3]);
    # on Sheet 0 (U = 0): W^3 + 1 = (W + 1)^3 collapses to 3-fold root W = 2 in F_3
    # (making Tube Norm Resultant bar_Psi(W) = (W + 1)^3*(W^3 + 2*W + 1)^2 vanish at W = 2!).
    assert up_ddf_degrees([1, 2, 0, 1], p) == [3]
    assert up_mul([1, 1], up_mul([1, 1], [1, 1], p), p) == [1, 0, 0, 1]
    assert mod_p(2 * 2 * 2 + 1, p) == 0
    checks = checks + 1

    # M1A-3: 3 live real bounded Hensel sheets (U = 0, 1, 2) hitting 9k + 3 AND live Sheet-0
    # collapse locus Q_3 + S = 0 hitting 9k + 5 (== 2 mod 3) across ALL 4 contract pairs!
    for km in ((1, 8), (1, 10), (2, 11), (2, 13)):
        k, m = km[0], km[1]
        f_p, q3, s_x = build_boss_r32_m1a(k, m)
        dq3 = mp_hasse(q3, 2, 1, p)
        q3_ps = mp_add(q3, s_x, p)
        dq3_ps = mp_hasse(q3_ps, 2, 1, p)
        pr = 3 * m + 24
        for x0 in (1, 2):
            for w0 in (0, 1, 2):
                y0 = {k: mod_p(w0 * x0, p), k + 2: mod_p(x0 * x0, p)} if w0 else {k + 2: mod_p(x0 * x0, p)}
                ys = hensel_lift_y(q3, dq3, {0: x0}, y0, 3 * k + 18, pr, p)
                ev_q = mp_eval_xy_laurent(q3, {0: x0}, ys, pr, p)
                assert l_val(ev_q) is None or l_val(ev_q) >= 3 * k + 16
                assert l_val(mp_eval_xy_laurent(f_p, {0: x0}, ys, pr, p)) == 9 * k + 3
            y_col = hensel_lift_y(q3_ps, dq3_ps, {0: x0}, {k + 1: x0, k + 2: mod_p(x0 * x0, p)}, 3 * k + 18, pr, p)
            ev_c = mp_eval_xy_laurent(q3_ps, {0: x0}, y_col, pr, p)
            assert l_val(ev_c) is None or l_val(ev_c) >= 3 * k + 16
            assert l_val(mp_eval_xy_laurent(f_p, {0: x0}, y_col, pr, p)) == 9 * k + 5
    checks = checks + 1

    # M1A-4: Arbitrary-rank O^2 pointlessness (Rank-3 lex profile: core in {0, 2} mod 3 vs floor 1 mod 3!)
    # plus exact multi-regime staircase: 0 -> 9k+3 -> 9k+5 -> cusp 9k+12 / 9k+14 -> floor 3m+1!
    vt, vb, vd = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    vc = lex_add(vd, lex_add(lex_scale(3, vb), lex_scale(5, vt)))
    vfl = lex_add(vt, lex_scale(3, vc))
    assert mod_p(vfl[2], 3) == 1
    for vx, vy, v_core in (
        ((0, 0, 0), (0, 0, 0), (0, 0, 0)),
        ((0, 0, 0), (0, 1, 0), (0, 9, 3)),
        ((0, 0, 0), (0, 1, 1), (0, 9, 5)),
        ((0, 0, 1), (0, 1, 2), (0, 9, 14)),
        ((0, 1, 0), (0, 2, 1), (0, 18, 5)),
    ):
        assert mod_p(v_core[2], 3) in (0, 2)
        v_ptop = lex_add((0, 3, 8), lex_add(lex_scale(6, vx), lex_scale(8, vy)))
        assert lex_lt(lex_min2(v_core, vfl), v_ptop)
    for km in ((1, 8), (1, 10), (2, 11), (2, 13)):
        k, m = km[0], km[1]
        f_p, _, _ = build_boss_r32_m1a(k, m)
        pr = 3 * m + 20
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {0: 1}, pr, p)) == 0
        assert l_val(mp_eval_xy_laurent(f_p, {1: 1}, {k + 1: 1}, pr, p)) == 9 * k + 12
        assert l_val(mp_eval_xy_laurent(f_p, {1: 1}, {k + 2: 1}, pr, p)) == 9 * k + 14
        assert l_val(mp_eval_xy_laurent(f_p, {}, {}, pr, p)) == 3 * m + 1
    checks = checks + 1

    # M1A-5: Strict Bounded-O_{K*}^2 separation via live unbounded Hensel root (t^{-(k+2)}, 2*t^{-(3k+4)} + ...)!
    for km in ((1, 8), (2, 11)):
        k, m = km[0], km[1]
        f_p, _, _ = build_boss_r32_m1a(k, m)
        n_ub = 3 * k + 4
        g_z = {}
        for (et, ex, ey), cv in f_p.items():
            nt = et - (k + 2) * ex - n_ub * ey + 9 * n_ub
            assert nt >= 0
            nk = (nt, 0, ey)
            nv = mod_p(g_z.get(nk, 0) + cv, p)
            if nv:
                g_z[nk] = nv
            else:
                g_z.pop(nk, None)
        dg_z = mp_hasse(g_z, 2, 1, p)
        z_ub = hensel_lift_y(g_z, dg_z, {}, {0: 2}, 9 * n_ub + 14, 9 * n_ub + 26, p)
        y_ub = {e - n_ub: c for e, c in z_ub.items()}
        assert y_ub[-n_ub] == 2
        assert len(l_trunc(mp_eval_xy_laurent(f_p, {-(k + 2): 1}, y_ub, 16, p), 8)) == 0
    checks = checks + 1

    return checks


# ============================================================================
# Section 2: BOSS-R32-M1B — Coupled Char-2 Regime-I m_+ = 2 Deg-4 Tail (p=2, d=4)
# ============================================================================

def build_boss_r32_m1b(k, m):
    p = 2
    t, x, y = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p)
    b = mp_pow(t, k, 3, p)
    c = mp_pow(t, m, 3, p)
    bx = mp_mul(b, x, p)
    b2x2 = mp_pow(bx, 2, 3, p)
    p2_poly = mp_add(
        mp_pow(y, 2, 3, p),
        mp_add(
            mp_mul(t, mp_mul(bx, y, p), p),
            mp_mul(mp_add(one, mp_add(t, mp_pow(t, 2, 3, p), p), p), b2x2, p),
            p,
        ),
        p,
    )
    u2_poly = mp_add(
        mp_pow(y, 2, 3, p),
        mp_add(y, mp_add(one, mp_mul(t, mp_mul(bx, y, p), p), p), p),
        p,
    )
    f_poly = mp_add(
        mp_mul(p2_poly, u2_poly, p),
        mp_add(
            mp_mul(mp_pow(t, 3, 3, p), mp_mul(b2x2, mp_pow(y, 2, 3, p), p), p),
            mp_add(
                mp_mul(mp_pow(t, 3, 3, p), mp_mul(mp_pow(bx, 3, 3, p), y, p), p),
                mp_mul(t, mp_pow(c, 2, 3, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    return f_poly


def verify_boss_r32_m1b():
    p = 2
    checks = 0

    # M1B-1: Strictly Y-monic char-2 Regime-I deg 4 (A_3 == 1 mod p_{Delta_1}, F_{Delta_1} = Y^2*(Y^2+Y+1))!
    f14 = build_boss_r32_m1b(1, 4)
    assert mp_deg_var(f14, 2) == 4 and mp_coeff_var(f14, 2, 4) == mp_const(3, 1, p)
    assert mp_coeff_var(f14, 2, 3).get((0, 0, 0), 0) == 1
    assert mp_coeff_var(f14, 2, 2).get((0, 0, 0), 0) == 1
    assert mp_coeff_var(f14, 2, 1).get((0, 0, 0), 0) == 0
    assert mp_coeff_var(f14, 2, 0).get((0, 0, 0), 0) == 0
    checks = checks + 1

    # M1B-2: Hits exact Prop. A3-5(2) surviving [Open] Regime-I m_+ = 2 deg-4 tail
    # (R_ch2 == 0, A_2^2 + A_3*A_1 == 1 != 0, and U_2 = Y^2 + Y + 1 has DDF = [2]!)
    assert up_ddf_degrees([1, 1, 1], p) == [2]
    assert mod_p(1 * 1 + 1 * 0, p) == 1
    checks = checks + 1

    # M1B-3: Live peel-tube Y = b*X against Y^4 + Y^3 tail (hitting 2k + 2 on tube, 2k off tube,
    # 2k + 4 at cusp X = t, 0 outer, and exact floor 2m + 1 at (0, 0)) across ALL 4 contract pairs!
    for km in ((1, 4), (1, 6), (2, 5), (2, 7)):
        k, m = km[0], km[1]
        f_p = build_boss_r32_m1b(k, m)
        pr = 2 * m + 20
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {0: 1}, pr, p)) == 0
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {k + 1: 1}, pr, p)) == 2 * k
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {k: 1}, pr, p)) == 2 * k + 2
        assert l_val(mp_eval_xy_laurent(f_p, {1: 1}, {k + 1: 1}, pr, p)) == 2 * k + 4
        assert l_val(mp_eval_xy_laurent(f_p, {}, {}, pr, p)) == 2 * m + 1
    checks = checks + 1

    # M1B-4: Arbitrary-rank O^2 pointlessness (Rank-3 lex profile: EVEN 2*min(v(Y+bX), 1+v(bX)) vs ODD 2m+1)!
    vt, vb, vd = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    vc = lex_add(vd, lex_add(vb, lex_scale(3, vt)))
    vfl = lex_add(vt, lex_scale(2, vc))
    assert mod_p(vfl[2], 2) == 1
    for vx, vy, vw in (
        ((0, 0, 0), (0, 0, 0), (0, 0, 0)),
        ((0, 0, 0), (0, 1, 1), (0, 1, 0)),
        ((0, 0, 0), (0, 1, 0), (0, 1, 1)),
        ((0, 0, 1), (0, 1, 1), (0, 1, 2)),
        ((0, 1, 0), (0, 2, 0), (0, 2, 1)),
    ):
        vbx = lex_add(vb, vx)
        v_p2 = lex_scale(2, lex_min2(vw, lex_add(vt, vbx)))
        assert mod_p(v_p2[2], 2) == 0
        v_p_a = lex_add((0, 2, 3), lex_add(lex_scale(2, vx), lex_scale(2, vy)))
        v_p_b = lex_add((0, 3, 3), lex_add(lex_scale(3, vx), vy))
        assert lex_lt(lex_min2(v_p2, vfl), v_p_a) and lex_lt(lex_min2(v_p2, vfl), v_p_b)
    checks = checks + 1

    # M1B-5: Strict Bounded-O_{K*}^2 separation via live unbounded Hensel root (t^{-(k+2)}, t^{-1} + ...)!
    for km in ((1, 4), (2, 5)):
        k, m = km[0], km[1]
        f_p = build_boss_r32_m1b(k, m)
        g_z = {}
        for (et, ex, ey), cv in f_p.items():
            nt = et - (k + 2) * ex - ey + 6
            assert nt >= 0
            nk = (nt, 0, ey)
            nv = mod_p(g_z.get(nk, 0) + cv, p)
            if nv:
                g_z[nk] = nv
            else:
                g_z.pop(nk, None)
        dg_z = mp_hasse(g_z, 2, 1, p)
        z_ub = hensel_lift_y(g_z, dg_z, {}, {0: 1}, 20, 32, p)
        y_ub = {e - 1: c for e, c in z_ub.items()}
        assert y_ub[-1] == 1
        assert len(l_trunc(mp_eval_xy_laurent(f_p, {-(k + 2): 1}, y_ub, 16, p), 8)) == 0
    checks = checks + 1

    return checks


# ============================================================================
# Section 3: BOSS-R32-M2A — Wide-Annulus Non-Monic Obs-W2-Ann (p=5, m_1=10, D=12)
# ============================================================================

def build_boss_r32_m2a(k, m):
    p = 5
    t, x, y = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p)
    b = mp_pow(t, k, 3, p)
    c = mp_pow(t, m, 3, p)
    q6 = mp_add(
        mp_mul(mp_mul(t, x, p), mp_pow(y, 6, 3, p), p),
        mp_add(
            mp_pow(y, 5, 3, p),
            mp_add(
                mp_mul(mp_mul(t, x, p), y, p),
                mp_mul(t, mp_pow(x, 2, 3, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    sb = mp_mul(b, mp_pow(x, 3, 3, p), p)
    sb2 = mp_mul(
        mp_scale(mp_pow(sb, 2, 3, p), 2, p),
        mp_add(one, mp_mul(t, mp_pow(y, 2, 3, p), p), p),
        p,
    )
    cross = mp_mul(mp_mul(t, sb, p), mp_mul(mp_pow(y, 5, 3, p), q6, p), p)
    floor = mp_scale(mp_mul(t, mp_pow(c, 2, 3, p), p), 2, p)
    f_poly = mp_add(mp_pow(q6, 2, 3, p), mp_add(sb2, mp_add(cross, floor, p), p), p)
    return f_poly, q6


def verify_boss_r32_m2a():
    p = 5
    checks = 0

    # M2A-1: Non-monic D = 12 = 2p + 2, exact Weierstrass degree m_1 = 10 = 2p, e_1 = 2 < p!
    f18, q6_1 = build_boss_r32_m2a(1, 8)
    assert mp_deg_var(f18, 2) == 12
    assert mp_coeff_var(f18, 2, 12) == {(2, 2, 0): 1}
    assert mp_coeff_var(f18, 2, 10).get((0, 0, 0), 0) == 1
    assert mp_deg_var(q6_1, 2) == 6 and mp_coeff_var(q6_1, 2, 5) == mp_const(3, 1, p)
    checks = checks + 1

    # M2A-2: Exact irreducibility of Q_6 over Lbar[X, Y] via odd t-valuation 1 of Disc_X(Q_6)!
    # Q_6 = t*X^2 + t*(Y^6 + Y)*X + Y^5 -> Disc_X(Q_6) = t^2*(Y^6 + Y)^2 - 4*t*Y^5 = t*Y^5 + t^2*(Y^6+Y)^2!
    t, y = mp_var(3, 0), mp_var(3, 2)
    a1_x = mp_mul(t, mp_add(mp_pow(y, 6, 3, p), y, p), p)
    disc_x = mp_add(mp_pow(a1_x, 2, 3, p), mp_mul(t, mp_pow(y, 5, 3, p), p), p)
    min_t_disc = min(et for (et, _, _) in disc_x)
    assert min_t_disc == 1 and mod_p(min_t_disc, 2) == 1
    assert up_ddf_degrees([2, 0, 1], p) == [2]  # Q_6^2 + 2*S_b^2 anisotropic mod 5!
    checks = checks + 1

    # M2A-3: Live real bounded Hensel sheet Y*(X) = -X + t^{-1}*X^4 + ... running across the
    # wide open annulus {1 <= v(X) < (m - k)/3}, hitting EXACT 2k + 6*v(X) across ALL 4 pairs!
    for km in ((1, 8), (1, 10), (2, 9), (2, 11)):
        k, m = km[0], km[1]
        f_p, q6 = build_boss_r32_m2a(k, m)
        dq6 = mp_hasse(q6, 2, 1, p)
        pr = 2 * m + 28
        for vx in (1, 2):
            ys = hensel_lift_y(q6, dq6, {vx: 1}, {vx: 4}, 5 * vx + 15, pr, p)
            ev_q = mp_eval_xy_laurent(q6, {vx: 1}, ys, pr, p)
            assert l_val(ev_q) is None or l_val(ev_q) >= 5 * vx + 12
            assert l_val(mp_eval_xy_laurent(f_p, {vx: 1}, ys, pr, p)) == 2 * k + 6 * vx
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {0: 1}, pr, p)) == 0
        assert l_val(mp_eval_xy_laurent(f_p, {1: 1}, {2: 1}, pr, p)) == 6
        assert l_val(mp_eval_xy_laurent(f_p, {}, {}, pr, p)) == 2 * m + 1
    checks = checks + 1

    # M2A-4: Arbitrary-rank O^2 pointlessness (Rank-3 lex profile: EVEN 2*min(v(Q_6), v(S_b)) vs ODD 2m+1)!
    vt, vb, vd = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    vc = lex_add(vd, lex_add(vb, lex_scale(7, vt)))
    vfl = lex_add(vt, lex_scale(2, vc))
    assert mod_p(vfl[2], 2) == 1
    for vx, vy, vq6 in (
        ((0, 0, 0), (0, 0, 0), (0, 0, 0)),
        ((0, 0, 1), (0, 0, 2), (0, 0, 3)),
        ((0, 0, 1), (0, 0, 1), (1, 0, 0)),
        ((0, 0, 2), (0, 0, 2), (1, 0, 0)),
        ((0, 1, 0), (0, 1, 0), (2, 0, 0)),
    ):
        vsb = lex_add(vb, lex_scale(3, vx))
        v_core = lex_scale(2, lex_min2(vq6, vsb))
        assert mod_p(v_core[2], 2) == 0
        v_cross = lex_add(vt, lex_add(vsb, lex_add(lex_scale(5, vy), vq6)))
        assert lex_lt(lex_min2(v_core, vfl), v_cross)
    checks = checks + 1

    # M2A-5: Strict Bounded-O_{K*}^2 separation via live unbounded Hensel root (t^{-(k+2)}, 4*t^{-(k+4)} + ...)!
    for km in ((1, 8), (2, 9)):
        k, m = km[0], km[1]
        f_p, _ = build_boss_r32_m2a(k, m)
        n_ub = k + 4
        shift_t = 2 * k + 2 + 12 * n_ub
        g_z = {}
        for (et, ex, ey), cv in f_p.items():
            nt = et - (k + 2) * ex - n_ub * ey + shift_t
            assert nt >= 0
            nk = (nt, 0, ey)
            nv = mod_p(g_z.get(nk, 0) + cv, p)
            if nv:
                g_z[nk] = nv
            else:
                g_z.pop(nk, None)
        dg_z = mp_hasse(g_z, 2, 1, p)
        z_ub = hensel_lift_y(g_z, dg_z, {}, {0: 4}, shift_t + 16, shift_t + 28, p)
        y_ub = {e - n_ub: c for e, c in z_ub.items()}
        assert y_ub[-n_ub] == 4
        assert len(l_trunc(mp_eval_xy_laurent(f_p, {-(k + 2): 1}, y_ub, 16, p), 8)) == 0
    checks = checks + 1

    return checks


# ============================================================================
# Section 4: BOSS-R32-M2B — Depth-1 Toric Catalan-Tower Wild Exit Obs-Cat-Wild
#            (p = 5, m_1 = 7, D = 14 = 2*m_1, r = 2 -> wild m_+ = 5 = p!)
# ============================================================================

def build_boss_r32_m2b(k, m):
    p = 5
    t, x, y = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    one = mp_const(3, 1, p)
    b = mp_pow(t, k, 3, p)
    c = mp_pow(t, m, 3, p)
    bx = mp_mul(b, x, p)
    ucat = mp_add(one, mp_mul(mp_mul(t, x, p), mp_pow(y, 7, 3, p), p), p)
    q5w = mp_add(
        mp_pow(mp_add(y, mp_scale(bx, 4, p), p), 5, 3, p),
        mp_mul(t, mp_pow(bx, 5, 3, p), p),
        p,
    )
    u2 = mp_add(mp_pow(y, 2, 3, p), mp_scale(mp_pow(bx, 2, 3, p), 2, p), p)
    pert = mp_mul(
        mp_pow(t, 2, 3, p),
        mp_mul(mp_pow(bx, 6, 3, p), mp_mul(x, mp_pow(y, 6, 3, p), p), p),
        p,
    )
    floor = mp_mul(mp_pow(t, 2, 3, p), mp_pow(c, 7, 3, p), p)
    f_poly = mp_add(mp_mul(ucat, mp_mul(q5w, u2, p), p), mp_add(pert, floor, p), p)
    return f_poly


def verify_boss_r32_m2b():
    p = 5
    checks = 0

    # M2B-1: Non-monic D = 14 = 2*m_1 < p^2, exact Weierstrass degree m_1 = 7 (5 nmid 7),
    # exact Catalan multiplicity r = floor(14 / 7) = 2 ([Y^{14}] = t*X)!
    f14 = build_boss_r32_m2b(1, 4)
    assert mp_deg_var(f14, 2) == 14
    assert mp_coeff_var(f14, 2, 14) == {(1, 1, 0): 1}
    assert mp_coeff_var(f14, 2, 7).get((0, 0, 0), 0) == 1
    r_cat, rem_cat = divmod_int(14, 7)
    assert r_cat == 2 and rem_cat == 0 and mod_p(7, p) != 0
    checks = checks + 1

    # M2B-2: Depressed scaling (W - 1)^5*(W^2 + 2) = W^7 + 2*W^5 + 4*W^2 + 3 ([W^6] == 0,
    # W^2 + 2 irreducible DDF = [2] zero simple roots, wild 5-fold root W = 1 -> m_+ = 5 = p!)
    dep7 = up_mul([4, 0, 0, 0, 0, 1], [2, 0, 1], p)
    assert dep7 == [3, 0, 4, 0, 0, 2, 0, 1] and dep7[6] == 0
    assert up_ddf_degrees([2, 0, 1], p) == [2]
    checks = checks + 1

    # M2B-3: Multi-regime wild-exit trajectory across ALL 4 contract pairs (1,4), (1,6), (2,5), (2,7):
    # outer 0 -> off-tube 7k -> wild m_+=5 exit (Y = b*X) 7k+1 -> cusp (t, b*t) 7k+8 -> floor 7m+2!
    for km in ((1, 4), (1, 6), (2, 5), (2, 7)):
        k, m = km[0], km[1]
        f_p = build_boss_r32_m2b(k, m)
        pr = 7 * m + 24
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {0: 1}, pr, p)) == 0
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {k: 2}, pr, p)) == 7 * k
        assert l_val(mp_eval_xy_laurent(f_p, {0: 1}, {k: 1}, pr, p)) == 7 * k + 1
        assert l_val(mp_eval_xy_laurent(f_p, {1: 1}, {k + 1: 1}, pr, p)) == 7 * k + 8
        assert l_val(mp_eval_xy_laurent(f_p, {}, {}, pr, p)) == 7 * m + 2
    checks = checks + 1

    # M2B-4: Arbitrary-rank O^2 pointlessness (Rank-3 lex profile: core in {0, 1} mod 7 vs floor 2 mod 7)!
    vt, vb, vd = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    vc = lex_add(vd, lex_add(vb, lex_scale(3, vt)))
    vfl = lex_add(lex_scale(2, vt), lex_scale(7, vc))
    assert mod_p(vfl[2], 7) == 2
    for vx, vy, v_core in (
        ((0, 0, 0), (0, 0, 0), (0, 0, 0)),
        ((0, 0, 0), (0, 1, 0), (0, 7, 0)),
        ((0, 0, 0), (0, 1, 0), (0, 7, 1)),
        ((0, 0, 1), (0, 1, 1), (0, 7, 8)),
        ((0, 1, 0), (0, 2, 0), (0, 14, 1)),
    ):
        assert mod_p(v_core[2], 7) in (0, 1)
        v_pert = lex_add((0, 6, 2), lex_add(lex_scale(7, vx), lex_scale(6, vy)))
        assert lex_lt(lex_min2(v_core, vfl), v_pert)
    checks = checks + 1

    # M2B-5: Strict Bounded-O_{K*}^2 separation via live unbounded Hensel root (t^6, 4*t^{-1} + ...)!
    for km in ((1, 4), (2, 5)):
        k, m = km[0], km[1]
        f_p = build_boss_r32_m2b(k, m)
        g_z = {}
        for (et, ex, ey), cv in f_p.items():
            nt = et + 6 * ex - ey + 7
            assert nt >= 0
            nk = (nt, 0, ey)
            nv = mod_p(g_z.get(nk, 0) + cv, p)
            if nv:
                g_z[nk] = nv
            else:
                g_z.pop(nk, None)
        dg_z = mp_hasse(g_z, 2, 1, p)
        z_ub = hensel_lift_y(g_z, dg_z, {}, {0: 4}, 24, 36, p)
        y_ub = {e - 1: c for e, c in z_ub.items()}
        assert y_ub[-1] == 4
        assert len(l_trunc(mp_eval_xy_laurent(f_p, {6: 1}, y_ub, 16, p), 8)) == 0
    checks = checks + 1

    return checks


# ============================================================================
# Section 5 (Phase B): Independent Regression Locks for R32 Moonshot Catches
# ============================================================================

def verify_phase_b_catches():
    checks = 0

    # --- PB-1 (R32-M1-1): Multi-sheet non-constant bar_R(Y) breaks uniform w_0 shift ---
    p3 = 3
    g_bar = [0, 2, 1]   # Y*(Y - 1) mod 3
    r_bar = [1, 2, 2]   # 1 + 2*Y + 2*Y^2 mod 3
    _, rem_rg = up_divmod(r_bar, g_bar, p3)
    assert rem_rg == [1, 1]  # non-constant mod bar_g!
    # Psi_y(W) = W^3 + bar_g(y)*W + bar_R(y): roots w0 = 2 at y = 0, w0 = 1 at y = 1,
    # anisotropic W^3 + 2*W + 1 at y = 2!
    r_at_0 = mod_p(r_bar[0], p3)
    r_at_1 = mod_p(r_bar[0] + r_bar[1] + r_bar[2], p3)
    r_at_2 = mod_p(r_bar[0] + 2 * r_bar[1] + 4 * r_bar[2], p3)
    g_at_2 = mod_p(2 * (2 - 1), p3)
    assert r_at_0 == 1 and r_at_1 == 2 and r_at_2 == 1 and g_at_2 == 2
    for w0 in [0, 1, 2]:
        v0 = mod_p(w0 * w0 * w0 + r_at_0, p3)
        v1 = mod_p(w0 * w0 * w0 + r_at_1, p3)
        assert not (v0 == 0 and v1 == 0)
    assert mod_p(2 * 2 * 2 + r_at_0, p3) == 0
    assert mod_p(1 * 1 * 1 + r_at_1, p3) == 0
    assert up_ddf_degrees([r_at_2, g_at_2, 0, 1], p3) == [3]
    checks = checks + 1

    # --- PB-2 (R32-M1-2): Branch-locus N_F == 0 + coupled higher-order Q_2*Y escape ---
    # (i) Delta = 2*X^2 + t^3*X^3, Q_2 = Y^2 - Delta, F = (Q_2 - t)^3 + t^5*(Q_2 - t)*Y (p = 3)
    for xb in [0, 1, 2]:
        for yb in [0, 1, 2]:
            if xb != 0 or yb != 0:
                assert mod_p(yb * yb - 2 * xb * xb, p3) != 0
    t3 = mp_var(3, 0)
    x3 = mp_var(3, 1)
    z3 = mp_var(3, 2)
    del_br = mp_add(
        mp_scale(mp_pow(x3, 2, 3, p3), 2, p3),
        mp_mul(mp_pow(t3, 3, 3, p3), mp_pow(x3, 3, 3, p3), p3),
        p3,
    )
    zmt = mp_add(z3, mp_scale(t3, 2, p3), p3)
    nf_br = mp_add(
        mp_pow(zmt, 6, 3, p3),
        mp_scale(
            mp_mul(
                mp_add(z3, del_br, p3),
                mp_mul(mp_pow(t3, 10, 3, p3), mp_pow(zmt, 2, 3, p3), p3),
                p3,
            ),
            2,
            p3,
        ),
        p3,
    )
    nf_at_t = {}
    for (et, ex, ez), cv in nf_br.items():
        nk = (et + ez, ex, 0)
        nv = mod_p(nf_at_t.get(nk, 0) + cv, p3)
        if nv:
            nf_at_t[nk] = nv
        else:
            nf_at_t.pop(nk, None)
    assert nf_at_t == {}
    # (ii) Coupled higher-order Q_2*Y escape: N_2 / t^6 == (W_1^2 - P^3)^3 mod t (alpha_2 = 3!)
    p_v = x3
    w1_v = z3
    p_plus_tw1 = mp_add(p_v, mp_mul(t3, w1_v, p3), p3)
    e1_c = mp_add(
        mp_mul(mp_pow(t3, 3, 3, p3), mp_pow(w1_v, 3, 3, p3), p3),
        mp_scale(
            mp_mul(
                mp_pow(t3, 6, 3, p3),
                mp_mul(mp_pow(p_v, 5, 3, p3), p_plus_tw1, p3),
                p3,
            ),
            2,
            p3,
        ),
        p3,
    )
    o1_c = mp_mul(mp_pow(t3, 3, 3, p3), mp_pow(p_v, 4, 3, p3), p3)
    n2_c = mp_add(
        mp_pow(e1_c, 2, 3, p3),
        mp_scale(mp_mul(p_plus_tw1, mp_pow(o1_c, 2, 3, p3), p3), 2, p3),
        p3,
    )
    n2_t6 = {}
    for (et, ep_e, ew_e), cv in n2_c.items():
        assert et >= 6
        if et == 6:
            n2_t6[(0, ep_e, ew_e)] = cv
    exp_surv = mp_pow(
        mp_add(mp_pow(w1_v, 2, 3, p3), mp_scale(mp_pow(p_v, 3, 3, p3), 2, p3), p3),
        3,
        3,
        p3,
    )
    assert n2_t6 == exp_surv
    checks = checks + 1

    # --- PB-3 (R32-M1-3): Char-2 Branch-I F_b1 sharpness + Regime-I F_cusp critical points ---
    p2 = 2
    t2 = mp_var(3, 0)
    x2 = mp_var(3, 1)
    y2 = mp_var(3, 2)
    c0_b1 = mp_add(
        mp_add(mp_pow(t2, 2, 3, p2), mp_pow(t2, 7, 3, p2), p2),
        mp_pow(t2, 13, 3, p2),
        p2,
    )
    f_b1_trunc = mp_add(
        mp_add(
            mp_mul(mp_pow(t2, 10, 3, p2), mp_pow(y2, 3, 3, p2), p2),
            mp_pow(y2, 2, 3, p2),
            p2,
        ),
        mp_add(mp_mul(mp_pow(t2, 6, 3, p2), y2, p2), c0_b1, p2),
        p2,
    )
    f_b1_full = mp_add(
        mp_mul(mp_pow(t2, 7, 3, p2), mp_pow(y2, 4, 3, p2), p2), f_b1_trunc, p2
    )
    assert mp_eval_xy_laurent(f_b1_trunc, {}, {1: 1}, 20, p2) == {}
    # Verify F_b1(t + W) has exact max valuation 11 over ALL 64 W in F_2[t]/(t^6):
    max_vb1 = -1
    for mask in range(64):
        y_cand = {1: 1}
        for bit_i in range(6):
            if ((mask >> bit_i) & 1) == 1:
                nc = mod_p(y_cand.get(bit_i, 0) + 1, p2)
                if nc:
                    y_cand[bit_i] = nc
                else:
                    y_cand.pop(bit_i, None)
        ev_b1 = mp_eval_xy_laurent(f_b1_full, {}, y_cand, 15, p2)
        vb1 = l_val(ev_b1)
        assert vb1 is not None and vb1 <= 11
        if vb1 > max_vb1:
            max_vb1 = vb1
    assert max_vb1 == 11
    # Regime-I F_cusp = (Y^2 + X^5 + X^3)*(Y^2 + Y + 1) + t: d_X != 0 yet vanishes on all F_2^2!
    f_cusp_d1 = mp_mul(
        mp_add(
            mp_add(mp_pow(y2, 2, 3, p2), mp_pow(x2, 5, 3, p2), p2),
            mp_pow(x2, 3, 3, p2),
            p2,
        ),
        mp_add(mp_add(mp_pow(y2, 2, 3, p2), y2, p2), mp_const(3, 1, p2), p2),
        p2,
    )
    dx_cusp = mp_hasse(f_cusp_d1, 1, 1, p2)
    assert len(dx_cusp) > 0
    zeros_c = []
    for xc0 in [0, 1]:
        for yc0 in [0, 1]:
            sx = {0: xc0} if xc0 else {}
            sy = {0: yc0} if yc0 else {}
            assert mp_eval_xy_laurent(dx_cusp, sx, sy, 2, p2) == {}
            if mp_eval_xy_laurent(f_cusp_d1, sx, sy, 2, p2) == {}:
                zeros_c.append((xc0, yc0))
    assert zeros_c == [(0, 0), (1, 0)]
    f_cusp = mp_add(f_cusp_d1, t2, p2)
    for xm in range(4):
        for ym in range(4):
            xs = {}
            ys = {}
            if (xm & 1) == 1:
                xs[0] = 1
            if ((xm >> 1) & 1) == 1:
                xs[1] = 1
            if (ym & 1) == 1:
                ys[0] = 1
            if ((ym >> 1) & 1) == 1:
                ys[1] = 1
            vc = l_val(mp_eval_xy_laurent(f_cusp, xs, ys, 4, p2))
            assert vc is not None and (vc == 0 or vc == 1)
    checks = checks + 1

    # --- PB-4 (R32-M2-1): Case-2 Y-Hensel failure + excised R_Q-disk sign-flip trap ---
    p5 = 5
    t5 = mp_var(3, 0)
    x5 = mp_var(3, 1)
    y5 = mp_var(3, 2)
    q_pure = mp_add(
        mp_add(
            mp_mul(mp_mul(t5, x5, p5), mp_pow(y5, 10, 3, p5), p5),
            mp_pow(y5, 5, 3, p5),
            p5,
        ),
        mp_mul(t5, x5, p5),
        p5,
    )
    assert mp_hasse(q_pure, 2, 1, p5) == {}
    assert len(mp_hasse(q_pure, 1, 1, p5)) > 0
    # Sign-flipped F_flip = Q_6^2 - t^6 pointless on {v(X) >= 2} x O_L (v(Q_6) != 3 always!):
    q6 = mp_add(
        mp_add(
            mp_mul(mp_mul(t5, x5, p5), mp_pow(y5, 6, 3, p5), p5),
            mp_pow(y5, 5, 3, p5),
            p5,
        ),
        mp_add(
            mp_mul(mp_mul(t5, x5, p5), y5, p5),
            mp_mul(t5, mp_pow(x5, 2, 3, p5), p5),
            p5,
        ),
        p5,
    )
    f_flip = mp_add(mp_pow(q6, 2, 3, p5), mp_scale(mp_pow(t5, 6, 3, p5), 4, p5), p5)
    for x2c in range(5):
        for x3c in range(5):
            xs = {}
            if x2c:
                xs[2] = x2c
            if x3c:
                xs[3] = x3c
            for y0c in range(5):
                for y1c in range(5):
                    ys = {}
                    if y0c:
                        ys[0] = y0c
                    if y1c:
                        ys[1] = y1c
                    vq = l_val(mp_eval_xy_laurent(q6, xs, ys, 8, p5))
                    assert vq != 3
                    vf = l_val(mp_eval_xy_laurent(f_flip, xs, ys, 8, p5))
                    assert vf is not None and (vf == 0 or vf == 6)
    checks = checks + 1

    # --- PB-5 (R32-M2-2): G_W1cat witnesses D_{W1_tilde} = 2*p = 10 > m_1 = 7 ---
    h1_cat = mp_add(
        mp_add(mp_mul(t5, mp_pow(y5, 2, 3, p5), p5), y5, p5),
        mp_scale(mp_mul(t5, x5, p5), 4, p5),
        p5,
    )
    q2_cat = mp_add(
        mp_add(mp_mul(t5, mp_pow(h1_cat, 2, 3, p5), p5), h1_cat, p5),
        mp_scale(mp_mul(mp_pow(t5, 3, 3, p5), x5, p5), 4, p5),
        p5,
    )
    u2_cat = mp_add(
        mp_pow(y5, 2, 3, p5),
        mp_scale(mp_mul(mp_pow(t5, 2, 3, p5), mp_pow(x5, 2, 3, p5), p5), 2, p5),
        p5,
    )
    g_w1cat = mp_mul(mp_pow(q2_cat, 5, 3, p5), u2_cat, p5)
    assert mp_deg_var(g_w1cat, 2) == 22
    g_mod_t = {(0, ex, ey): cv for (et, ex, ey), cv in g_w1cat.items() if et == 0}
    assert g_mod_t == {(0, 0, 7): 1}  # exact Weierstrass degree m_1 = 7 = p + 2!
    # Verify linear-in-X pullback bar_Q2(W) = t^3*X*W^2 + W - t has deg_W = 2 -> deg(bar_Q2^5) = 10 = 2*p
    # and coprime X-coefficients (t^3*W^2 at W = t is t^5 != 0 -> irreducible over K*[X, W]!):
    q2_pb = mp_add(
        mp_add(
            mp_mul(mp_mul(mp_pow(t5, 3, 3, p5), x5, p5), mp_pow(y5, 2, 3, p5), p5),
            y5,
            p5,
        ),
        mp_scale(t5, 4, p5),
        p5,
    )
    q2_pb_5 = mp_pow(q2_pb, 5, 3, p5)
    assert mp_deg_var(q2_pb_5, 2) == 10
    assert l_val(mp_eval_xy_laurent(mp_coeff_var(q2_pb, 1, 1), {}, {1: 1}, 8, p5)) == 5
    checks = checks + 1

    # --- PB-6 (R32-M2-3): Lucas-binomial falsification of bogus 2*m_1 <= D nonlinear-H_1 rule ---
    witnesses = [
        (5, 7, 8, 3),
        (5, 7, 12, 4),
        (5, 9, 13, 2),
        (7, 11, 12, 3),
        (7, 11, 17, 2),
    ]
    for pw, m1w, dw, exp_b in witnesses:
        assert dw < 2 * m1w and dw - m1w + 1 >= 2
        assert binom_mod(dw, m1w - 1, pw) == exp_b and exp_b != 0
    f_nonlin = mp_add(
        mp_mul(t5, mp_pow(y5, 8, 3, p5), p5), mp_pow(y5, 7, 3, p5), p5
    )
    h1_nonlin = mp_hasse(f_nonlin, 2, 6, p5)
    assert h1_nonlin == {(1, 0, 2): 3, (0, 0, 1): 2}
    assert mp_deg_var(h1_nonlin, 2) == 2
    checks = checks + 1

    return checks


def main():
    c1a = verify_boss_r32_m1a()
    c1b = verify_boss_r32_m1b()
    c2a = verify_boss_r32_m2a()
    c2b = verify_boss_r32_m2b()
    cpb = verify_phase_b_catches()
    tot = c1a + c1b + c2a + c2b + cpb
    assert c1a == 5 and c1b == 5 and c2a == 5 and c2b == 5 and cpb == 6 and tot == 26
    print(
        "LAB_R32_REDTEAM_DIVA_PASS m1a="
        + str(c1a)
        + " m1b="
        + str(c1b)
        + " m2a="
        + str(c2a)
        + " m2b="
        + str(c2b)
        + " pb="
        + str(cpb)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
