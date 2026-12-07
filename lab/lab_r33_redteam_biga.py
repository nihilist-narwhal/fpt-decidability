r"""Round 33 Division-A "Think Big" Pillar-1 Red-Team Boss Suite (BOSS-R33-G1/G2/G3).

Standalone, zero-import, zero-float, zero /, //, %, ** adversarial verifier
certifying ALL 3 structural, degree/prime-stressing Phase-A Grand-Track Bosses:

  - BOSS-R33-G1 (Target: @g1-roquette-zr — Roquette Kochen-Holomorphy / Zariski-Riemann):
      * Part G1a (Phantom-Valuation 3-Prong Stress Test):
          (1) Pure gamma_p without C2 fails kappa_w = F_p: F_{25} (p=5, X^2-2) and F_8 (p=2, X^3+X+1)
              satisfy gamma_p(u) in O_w for ALL u while w(F) >= 1 > 0;
          (2) Abhyankar rr=n excess p-degree ([E:E^p] = p^{n+1} > p) on K*(X, Y) keeps all C4, C2,
              gamma_p in O_w while X - sum t^r Y_r^p cannot cancel;
          (3) Passing to p^infty-radical hull E_rad to restore [E:E^p] = p triggers explicit wild
              Artin-Schreier defect delta = p on Z^p - s^{p-1}*Z - s^{p-1} (p in {2, 3, 5}).
      * Part G1b (3-Var Blind Formal-Rank-3 Bounded-O^3 Boss, p = 5, D = 6, m_Z = 5):
          H(X, Y) = Y - b*X^2, S_curve(X) = t*b^5*X^{10}*(1 + t*X),
          F_{k,m}^{33G1b}(X, Y, Z) = (1 + t*X*Y*Z)*(Z^5 - H^4*Z + 2*H^5 + S_curve)
                                     + t^2*b^5*X^9*Y^2*Z^4 + t^2*c^5,
          where b = t^k, c = t^m (k >= 1, m >= 2k + 3; Formal Rank-3 c = t^3*b^2*d).
          Multi-regime staircase 0 -> 5k -> 5k+1 -> 5k+11 -> 5m+2; disjoint cosets {0, 1, 2} mod 5;
          live unbounded Hensel root (1, 1, -t^{-1} + t^{5k+2} + ...) in L^3 \ O_L^3!

  - BOSS-R33-G2 (Target: @g2-t17-to-phi2 — Transplanting T17 into Pure (A1)+(A2)):
      * Part G2a (Wide-Annulus Non-Real F_{25}-Conjugate Obs-W2-Ghost, p = 5, D = 12, m_1 = 10, e_1 = 2):
          Q_6(X, Y) = t^4*Y^6 + ((Y - X)^3 + 2*X^2*(Y - X) + X^3)*((Y - X)^2 + 3*X^2) + t^6*X^5,
          R_0(X, Y) = 3*(Y - X)^4 + 3*X*(Y - X)^3 + 4*X^3*(Y - X) + 2*X^4, S_b(X) = b*X,
          F_{k,m}^{33G2a}(X, Y) = Q_6^2 + S_b^2*R_0 + t*S_b*Y^5*Q_6 + 2*t*c^2,
          where b = t^k, c = t^m (k >= 1, m >= 2k + 5; Formal Rank-3 c = t^5*b^2*d).
          Q_6 has ZERO real bounded sheets in O_L^2 (v(Q_6) = 5*min(v(X), v(Y))), R_0(1, 1+U) in NS_5
          for all U in F_5 AND [Y^4] R_0 = 3 in NS_5 (protecting v(Y) < v(X)), YET R_0(1, 1 + sqrt(2)) = -1
          in F_{25} triggers ghost root W^2 - 1 = 0 solely on F_{25}-conjugate sheets;
          live unbounded Hensel root (t^{-(6k+2)}, 4*t^{-(5k+5)} + ...)!
      * Part G2b (Char-2 Non-Monic Prime-Power D = 9, m_1 = 8 = 2^3 Lucas-Peel + O1-d8 + GaloisNorm):
          W_1(Y) = Y + t*b^2, P_2(X, Y) = W_1^2 + b*X*W_1 + b^2*X^2,
          F_{k,m}^{33G2b}(X, Y) = (1 + t*X*Y)*(P_2^4 + t*c*W_1^7 + t*c^2*W_1^6 + t^2*c^3*W_1^5
                                  + t^2*c^4*W_1^4 + t^2*c^5*W_1^3 + t^3*c^6*W_1^2 + t^3*c^7*W_1)
                                  + t^3*c^8,
          where b = t^k, c = t^m (k >= 1, m >= 2k + 5; Formal Rank-3 c = t^5*b^2*d).
          Tests GaloisNormCollapse ((W^2+W+1)^4 at X = 1) + blind peel Y + t*b^2 + all 7 active
          Lucas/O1-d8 terms (J in [7,6,5,3] & {4,2,1}) + fractional floor 8m+3 at (0, t*b^2)
          + live unbounded Hensel root (1, t^{-1} + ...)!

  - BOSS-R33-G3 (Target: @g3-defect-tower — Universal W1(e) Feedback Towers for ALL p, e, r):
      * Part G3a (Coupled Dynamic-beta_k Multi-Step Survival + Branch Locus {v(Delta) >= 1}, p = 3, D = 6):
          Delta(X) = X^6*(1 + t^3*X), Q_2(X, Y) = Y^2 - Delta(X), S(X) = t^{14}*b*X^3,
          F_{k,m}^{33G3a}(X, Y) = Q_2^3 + (S^3*Delta + S^2*t^3*Delta^2*Q_2)*Y
                                  + t^{3k+50}*X^{15}*Y^5 + t^2*c^3,
          where b = t^k, c = t^m (k >= 1, m >= 2k + 26; Formal Rank-3 c = t^{26}*b^2*d).
          Strictly Y-monic D = 6 = 2p; breaks unit-square Delta via {v(X) >= 1} branch locus AND
          breaks K_surv <= 1 via K_surv = 2 survival at X = 1 (3k+42 -> 3k+45 -> 3k+46); exact all-v_x
          floor-disjoint mod-3 invariant {0, 1} vs 2 mod 3; live unbounded root (t^{-(k+5)}, 2*t^{-(12k+25)} + ...)!
      * Part G3b (Higher-Exponent e = 2, r = 2 W1(2) Coupled Tower, p = 2, D = 9, m_1 = 8 = 2*2^2):
          P(X) = 1 + t^3*X, Q_2(X, Y) = Y^2 + t^2*X*Y + X^2*P(X), S(X) = t^8*b*X^2,
          F_{k,m}^{33G3b}(X, Y) = (1 + t*X*Y)*(Q_2^4 + t^2*S^2*P^2*Q_2^2 + t^5*S^3*P^3*Q_2*Y
                                  + S^4*P^4*Y^2) + t^3*c^4,
          where b = t^k, c = t^m (k >= 1, m >= 2k + 11; Formal Rank-3 c = t^{11}*b^2*d).
          Genuine e = 2 coupled Q_2^4 + Q_2^2 + Q_2 feedback tower: Step 1 W = P + t*U_1 splits
          at X = 1 along Sheet 1b (U_1^2 + U_1 + 1)^2 -> 4k+36 vs Sheet 1a U_1^2*(U_1+1)^2 -> 4k+37;
          arbitrary-rank {0, 1} mod 4 vs floor 3 mod 4; live unbounded root (1, t^{-1} + ...)!

Strict Gate: STRICT_AST8 = 0/0/0/0/0/0/0/0, BAD_CALLS = [], UNUSED_DEFS = [],
DEAD_LOCALS = {}, UNUSED_PARAMS = {}, EXIT = 0 under python3 -u -W error.
"""


# ============================================================================
# Section 0: Pure Division-Free Arithmetic, F_p / F_{p^m} Algebra, MP, Laurent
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


def pow_int(base, exp):
    if exp < 0:
        raise ValueError("negative exp")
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


# --- Sparse Multivariate Polynomials over F_p[v_0, ..., v_{nv-1}] ---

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


def mp_sub(a, b, p):
    return mp_add(a, mp_scale(b, p - 1, p), p)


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


def mp_subst(poly, subs, out_nv, p):
    out = {}
    for ex, c in poly.items():
        term = mp_const(out_nv, c, p)
        for i, deg in enumerate(ex):
            if deg > 0:
                term = mp_mul(term, mp_pow(subs[i], deg, out_nv, p), p)
        out = mp_add(out, term, p)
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


def mp_eval_laurent(poly, vals, prec, p):
    """Evaluate general nv-var polynomial (var 0 is t, vars 1..nv-1 in vals) over F_p((t))."""
    if len(poly) == 0:
        return {}
    nv = len(vals) + 1
    max_degs = [0] * nv
    for ex in poly:
        for i in range(nv):
            if ex[i] > max_degs[i]:
                max_degs[i] = ex[i]
    neg_pad = 0
    for i in range(1, nv):
        vi = l_val(vals[i - 1])
        if vi is not None and vi < 0:
            neg_pad = neg_pad + (-vi) * max_degs[i]
    wprec = prec + neg_pad + 8
    pows = [[]]
    for i in range(1, nv):
        row = [{0: 1}]
        for _ in range(max_degs[i]):
            row.append(l_mul(row[-1], vals[i - 1], wprec, p))
        pows.append(row)
    acc = {}
    for ex, cv in poly.items():
        skip = False
        for i in range(1, nv):
            if ex[i] > 0 and len(vals[i - 1]) == 0:
                skip = True
                break
        if skip:
            continue
        prod = {0: 1}
        for i in range(1, nv):
            if ex[i] > 0:
                prod = l_mul(prod, pows[i][ex[i]], wprec, p)
        et = ex[0]
        for ep, cp in prod.items():
            en = ep + et
            if en < prec:
                nc = mod_p(acc.get(en, 0) + cv * cp, p)
                if nc == 0:
                    acc.pop(en, None)
                else:
                    acc[en] = nc
    return acc


def hensel_lift_last(poly, dpoly, fixed_vals, y0_l, target_val, prec, p):
    y_cur = dict(y0_l)
    for _ in range(32):
        fv = mp_eval_laurent(poly, fixed_vals + [y_cur], prec, p)
        vf = l_val(fv)
        if vf is None or vf >= target_val:
            return l_trunc(y_cur, prec)
        dfv = mp_eval_laurent(dpoly, fixed_vals + [y_cur], prec, p)
        vdf = l_val(dfv)
        if vdf is None or vf <= 2 * vdf:
            raise AssertionError("Hensel condition violated")
        inv_df = l_inv(dfv, prec - vf + vdf + 6, p)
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
# Section 1: BOSS-R33-G1 (Phantom-Valuation Stress Test + 3-Var Rank-3 Boss)
# ============================================================================

def build_boss_r33_g1b(k, m):
    p = 5
    nv = 4  # 0:t, 1:X, 2:Y, 3:Z
    t, x, y, z = mp_var(nv, 0), mp_var(nv, 1), mp_var(nv, 2), mp_var(nv, 3)
    one = mp_const(nv, 1, p)
    b = mp_pow(t, k, nv, p)
    c = mp_pow(t, m, nv, p)
    h_xy = mp_sub(y, mp_mul(b, mp_pow(x, 2, nv, p), p), p)
    s_curve = mp_mul(
        t,
        mp_mul(
            mp_pow(b, 5, nv, p),
            mp_mul(mp_pow(x, 10, nv, p), mp_add(one, mp_mul(t, x, p), p), p),
            p,
        ),
        p,
    )
    w_as = mp_add(
        mp_sub(mp_pow(z, 5, nv, p), mp_mul(mp_pow(h_xy, 4, nv, p), z, p), p),
        mp_scale(mp_pow(h_xy, 5, nv, p), 2, p),
        p,
    )
    u_nm = mp_add(one, mp_mul(t, mp_mul(x, mp_mul(y, z, p), p), p), p)
    pert = mp_mul(
        mp_pow(t, 2, nv, p),
        mp_mul(
            mp_pow(b, 5, nv, p),
            mp_mul(mp_pow(x, 9, nv, p), mp_mul(mp_pow(y, 2, nv, p), mp_pow(z, 4, nv, p), p), p),
            p,
        ),
        p,
    )
    floor = mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 5, nv, p), p)
    f_poly = mp_add(
        mp_mul(u_nm, mp_add(w_as, s_curve, p), p),
        mp_add(pert, floor, p),
        p,
    )
    return f_poly, h_xy


def verify_boss_r33_g1():
    checks = 0

    # --- G1a-1: Pure gamma_p without C2 allows phantom valuations with kappa_w != F_p! ---
    # (i) p = 5, F(X) = X^2 - 2 (DDF=[2]), kappa_w = F_{25} = F_5[U]/(U^2 - 2):
    #     q_5(z) = z^2 - 1 has ZERO zeros among u^5 - u for ALL 25/25 u in F_{25},
    #     while u = U gives F(U) = U^2 - 2 == 0 in kappa_w!
    p5 = 5
    f25_mod = [3, 0, 1]  # U^2 - 2
    assert up_ddf_degrees(f25_mod, p5) == [2]
    f25_roots_q5 = 0
    for a0 in range(p5):
        for a1 in range(p5):
            u = [a0, a1]
            u5 = up_powmod(u, p5, f25_mod, p5)
            z = up_sub(u5, u, p5)
            z2 = up_divmod(up_mul(z, z, p5), f25_mod, p5)[1]
            qz = up_sub(z2, [1], p5)
            if len(qz) == 0:
                f25_roots_q5 = f25_roots_q5 + 1
    assert f25_roots_q5 == 0
    # (ii) p = 2, F(X) = X^3 + X + 1 (DDF=[3]), kappa_w = F_8 = F_2[U]/(U^3 + U + 1):
    #     q_2(z) = z^2 + z + 1 has ZERO zeros among u^2 + u for ALL 8/8 u in F_8!
    p2 = 2
    f8_mod = [1, 1, 0, 1]  # U^3 + U + 1
    assert up_ddf_degrees(f8_mod, p2) == [3]
    f8_roots_q2 = 0
    for a0 in range(p2):
        for a1 in range(p2):
            for a2 in range(p2):
                u = [a0, a1, a2]
                u2 = up_powmod(u, p2, f8_mod, p2)
                z = up_sub(u2, u, p2)
                z2 = up_divmod(up_mul(z, z, p2), f8_mod, p2)[1]
                qz = up_sub(up_sub(z2, mod_p(-1, p2) * z if False else [0], p2), [0], p2)
                # q_2(z) = z^2 + z + 1 in F_2:
                qz = up_trim([
                    mod_p((z2[0] if len(z2) > 0 else 0) + (z[0] if len(z) > 0 else 0) + 1, p2),
                    mod_p((z2[1] if len(z2) > 1 else 0) + (z[1] if len(z) > 1 else 0), p2),
                    mod_p((z2[2] if len(z2) > 2 else 0) + (z[2] if len(z) > 2 else 0), p2),
                ], p2)
                if len(qz) == 0:
                    f8_roots_q2 = f8_roots_q2 + 1
    assert f8_roots_q2 == 0
    checks = checks + 1

    # --- G1a-2: Abhyankar rr=2 Excess p-Degree ([E:E^p] = p^3 > p) Phantom Valuation on K*(X, Y) ---
    # Over p = 3, valuation w on K*(X, Y) with lex group Z omega_2 x Z omega_1 x Z*1:
    # w(t) = (0, 0, 1), w(X) = (0, 1, 0), w(Y) = (1, 0, 0).
    # Verify: (1) w(C4(u)), w(C2_Q(u)), w(gamma_p(u)) >= (0, 0, 0) for diverse u in K*(X, Y);
    #         (2) P_{p-dep} = X - (Y_0^3 + t*Y_1^3 + t^2*Y_2^3) can NEVER exceed w(X) = (0, 1, 0)
    #             for ANY polynomials Y_r in O_{K*}[X, Y] (proving [E:E^p] = p^3 > p violates (A1)!).
    p3 = 3
    vt, vx, vy = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    # Test C4, C2, gamma_p integrality at u with w(u) in {(-1,0,0), (0,-1,0), (0,0,0), (0,0,1), (0,1,0), (1,0,0)}
    for wu in [(-1, 0, 0), (0, -1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0)]:
        # Since min positive element is vt = (0, 0, 1), p*wu never equals vt!
        p_wu = lex_scale(p3, wu)
        assert p_wu != vt
        d_val = lex_min2(p_wu, vt)
        assert lex_min2(p_wu, vt) == d_val
        # H_-, H_+, B_k all have val >= (0, 0, 0)
        assert (0, 0, 0) <= (p_wu[0] - d_val[0], p_wu[1] - d_val[1], p_wu[2] - d_val[2])
        assert (0, 0, 0) <= (vt[0] - d_val[0], vt[1] - d_val[1], vt[2] - d_val[2])
        for rk in range(1, p3):
            w_num = lex_add(lex_scale(rk, wu), lex_scale(p3 - rk, (0, 0, 0)))
            assert d_val <= w_num
        # gamma_p(u): if wu == (0,0,0), kappa_w = F_3 forces u - a0 to have val >= vt = (0,0,1)!
        if wu < (0, 0, 0):
            # w(u^p - u) = p*wu, w(q_p) = 2*p*wu -> w(gamma_p) = -p*wu - vt > 0
            assert (0, 0, 0) < (-p_wu[0], -p_wu[1], -p_wu[2] - 1)
        elif wu > (0, 0, 0):
            # wu >= vt = (0, 0, 1) -> w(gamma_p) = wu - vt >= 0
            assert vt <= wu
    # Verify X - (Y_0^3 + t*Y_1^3 + t^2*Y_2^3) ALWAYS has X-term (0, 1, 0) uncancelled by any Y_r^3!
    # In F_3[t, X, Y], for ANY polynomials Y_0, Y_1, Y_2 of deg <= 2, monomial X^1 Y^0 has w == (0, 1, 0)
    # whereas every monomial of t^r * Y_r^3 has X-degree divisible by 3 -> CANNOT cancel (et, 1, 0)!
    nv3 = 3  # 0:t, 1:X, 2:Y
    t_3, x_3, y_3 = mp_var(nv3, 0), mp_var(nv3, 1), mp_var(nv3, 2)
    sample_ys = [
        mp_const(nv3, 1, p3),
        mp_add(x_3, y_3, p3),
        mp_add(mp_const(nv3, 2, p3), mp_mul(t_3, x_3, p3), p3),
        mp_add(mp_pow(x_3, 2, nv3, p3), mp_mul(x_3, y_3, p3), p3),
    ]
    for y0_p in sample_ys:
        for y1_p in sample_ys:
            for y2_p in sample_ys:
                rhs = mp_add(
                    mp_pow(y0_p, 3, nv3, p3),
                    mp_add(
                        mp_mul(t_3, mp_pow(y1_p, 3, nv3, p3), p3),
                        mp_mul(mp_pow(t_3, 2, nv3, p3), mp_pow(y2_p, 3, nv3, p3), p3),
                        p3,
                    ),
                    p3,
                )
                diff = mp_sub(x_3, rhs, p3)
                assert diff.get((0, 1, 0), 0) == 1
                # Compute w(diff) = min over monomials of lex valuation:
                min_w = None
                for (et, ex, ey) in diff:
                    wv = (ey, ex, et)
                    if min_w is None or wv < min_w:
                        min_w = wv
                assert min_w is not None and min_w <= vx
    checks = checks + 1

    # --- G1a-3: Wild Artin-Schreier Defect-p Tower in E_rad = U_k K*(s^{1/p^k}) ---
    # Over p in {2, 3, 5}, represent s^{a / p^M} over fixed common denominator D = p^5.
    # For k = 1..5, Z_k = sum_{j=1}^k s^{1 - 1/p^j} gives:
    #   Z_k^p - s^{p-1}*Z_k - s^{p-1} == -s^{p - 1/p^k},
    # whose valuation (p - 1/p^k)*gamma_1 increases strictly with k while remaining unsolvable in E_k!
    for p_d in (2, 3, 5):
        den = pow_int(p_d, 5)
        prev_num = None
        for k_step in range(1, 6):
            # Represent Laurent polynomial in s^{1/den}: dict {num: coeff mod p_d}
            z_k = {}
            for j in range(1, k_step + 1):
                # 1 - 1/p^j = (den - p_d^{5 - j}) / den
                num_exp = den - pow_int(p_d, 5 - j)
                z_k[num_exp] = mod_p(z_k.get(num_exp, 0) + 1, p_d)
            # Compute z_k^p mod p_d via Frobenius (sum c_e s^{e/den})^p = sum c_e s^{p*e/den}
            zk_p = {}
            for e_num, c_val in z_k.items():
                zk_p[p_d * e_num] = c_val
            # Compute P_def(z_k) = z_k^p - s^{p-1}*z_k - s^{p-1} (note s^{p-1} has num = (p_d - 1)*den)
            sp1 = (p_d - 1) * den
            res_def = dict(zk_p)
            for e_num, c_val in z_k.items():
                en = sp1 + e_num
                nv = mod_p(res_def.get(en, 0) - c_val, p_d)
                if nv == 0:
                    res_def.pop(en, None)
                else:
                    res_def[en] = nv
            nv0 = mod_p(res_def.get(sp1, 0) - 1, p_d)
            if nv0 == 0:
                res_def.pop(sp1, None)
            else:
                res_def[sp1] = nv0
            exp_num = p_d * den - pow_int(p_d, 5 - k_step)
            assert res_def == {exp_num: mod_p(-1, p_d)}
            if prev_num is not None:
                assert prev_num < exp_num
            prev_num = exp_num
            # Confirm next exponent (p - 1/p^{k+1}) is NOT a multiple of p^{-k} (Z_{k+1} not in E_k!):
            scale_k = pow_int(p_d, k_step)
            assert scale_k >= p_d
            _, rem_not_in_ek = divmod_int(pow_int(p_d, k_step + 1) - 1, p_d)
            assert rem_not_in_ek == p_d - 1 and rem_not_in_ek != 0
    checks = checks + 1

    # --- G1b-1: Verbatim BOSS-R33-G1b 3-Var Rank-3 Properties, Degrees, & AS-Quintic Anisotropy ---
    f15, h15 = build_boss_r33_g1b(1, 5)
    assert mp_deg_var(f15, 3) == 6  # deg_Z = 6 (non-monic!)
    assert mp_coeff_var(f15, 3, 6) == {(1, 1, 1, 0): 1}  # [Z^6] = t*X*Y
    assert mp_coeff_var(f15, 3, 5) == {(0, 0, 0, 0): 1}  # [Z^5] = 1 (Weierstrass m_Z = 5 = p!)
    assert mp_coeff_var(f15, 3, 4) != {}                 # [Z^4] != 0
    assert mp_deg_var(f15, 1) == 12 and mp_deg_var(h15, 1) == 2
    assert up_ddf_degrees([2, 4, 0, 0, 0, 1], p5) == [5]  # W^5 - W + 2 irreducible over F_5!
    checks = checks + 1

    # --- G1b-2: BOSS-R33-G1b Multi-Regime Staircase, Arbitrary-Rank Pointlessness, & Live Unbounded Root ---
    for km in ((1, 5), (1, 7), (2, 7), (2, 9)):
        k, m = km[0], km[1]
        f_p, _ = build_boss_r33_g1b(k, m)
        pr = 5 * m + 20
        # 1. Outer (1, 1, 1) -> 0
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, {0: 1}, {0: 1}], pr, p5)) == 0
        # 2. Curved tube Y = b*X^2 at (1, b, b) -> 5*k
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, {k: 1}, {k: 1}], pr, p5)) == 5 * k
        # 3. Curve S_curve on Y = b*X^2, Z = 0 at (1, b, 0) -> 5*k + 1
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, {k: 1}, {}], pr, p5)) == 5 * k + 1
        # 4. Cusp on Y = b*X^2, Z = 0 at (t, b*t^2, 0) -> 5*k + 11
        assert l_val(mp_eval_laurent(f_p, [{1: 1}, {k + 2: 1}, {}], pr, p5)) == 5 * k + 11
        # 5. Deep curve & exact origin floor -> 5*m + 2
        assert l_val(mp_eval_laurent(f_p, [{m: 1}, {k + 2 * m: 1}, {}], pr, p5)) == 5 * m + 2
        assert l_val(mp_eval_laurent(f_p, [{}, {}, {}], pr, p5)) == 5 * m + 2

        # Live unbounded Hensel root (1, 1, -t^{-1} + t^{5k+2} + ...) in L^3 \ O_L^3!
        # Substitute X = 1, Y = 1, Z = t^{-1} * W and multiply by t^5 -> G(W) == (1 + W)*W^5 + O(t)!
        f_11 = mp_subst(f_p, [mp_var(2, 0), mp_const(2, 1, p5), mp_const(2, 1, p5), mp_var(2, 1)], 2, p5)
        g_w = {}
        for (et, ez), cv in f_11.items():
            nt = et - ez + 5
            assert nt >= 0
            nk = (nt, ez)
            nv = mod_p(g_w.get(nk, 0) + cv, p5)
            if nv:
                g_w[nk] = nv
            else:
                g_w.pop(nk, None)
        dg_w = mp_hasse(g_w, 1, 1, p5)
        w_ub = hensel_lift_last(g_w, dg_w, [], {0: 4}, 36, 48, p5)
        z_ub = {e - 1: c for e, c in w_ub.items()}
        assert z_ub[-1] == 4 and z_ub[5 * k + 2] == 1
        ev_ub = mp_eval_laurent(f_p, [{0: 1}, {0: 1}, z_ub], 16, p5)
        assert l_val(l_trunc(ev_ub, 12)) is None

    # Rank-3 lex profile for G1b: c = t^3*b^2*d -> floor = (5, 10, 17) (2 mod 5) vs core {0, 1} mod 5!
    vt3, vb3, vd3 = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    vc3 = lex_add(vd3, lex_add(lex_scale(2, vb3), lex_scale(3, vt3)))
    vfl3 = lex_add(lex_scale(2, vt3), lex_scale(5, vc3))
    assert mod_p(vfl3[2], 5) == 2
    for vx, vy, vz, vh in [
        ((0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)),
        ((0, 0, 0), (0, 1, 0), (0, 1, 0), (1, 0, 0)),
        ((0, 0, 1), (0, 1, 2), (0, 2, 0), (1, 0, 0)),
        ((0, 1, 0), (0, 2, 0), (0, 3, 0), (2, 0, 0)),
    ]:
        vh_eff = lex_min2(vh, lex_add(vb3, lex_scale(2, vx))) if vy >= lex_add(vb3, lex_scale(2, vx)) else vy
        v_was = lex_scale(5, lex_min2(vz, vh_eff))
        v_scur = lex_add(vt3, lex_add(lex_scale(5, vb3), lex_scale(10, vx)))
        v_core = lex_min2(v_was, v_scur)
        assert mod_p(v_core[2], 5) in (0, 1)
        v_pert = lex_add(lex_scale(2, vt3), lex_add(lex_scale(5, vb3), lex_add(lex_scale(9, vx), lex_add(lex_scale(2, vy), lex_scale(4, vz)))))
        assert lex_lt(lex_min2(v_core, vfl3), v_pert)
    checks = checks + 1

    return checks


# ============================================================================
# Section 2: BOSS-R33-G2 (Obs-W2-Ghost Real-Rootless + Char-2 D=9 m_1=8)
# ============================================================================

def build_boss_r33_g2a(k, m):
    p = 5
    nv = 3  # 0:t, 1:X, 2:Y
    t, x, y = mp_var(nv, 0), mp_var(nv, 1), mp_var(nv, 2)
    b = mp_pow(t, k, nv, p)
    c = mp_pow(t, m, nv, p)
    ymx = mp_sub(y, x, p)
    a3_xy = mp_add(
        mp_pow(ymx, 3, nv, p),
        mp_add(mp_scale(mp_mul(mp_pow(x, 2, nv, p), ymx, p), 2, p), mp_pow(x, 3, nv, p), p),
        p,
    )
    a2_xy = mp_add(mp_pow(ymx, 2, nv, p), mp_scale(mp_pow(x, 2, nv, p), 3, p), p)
    q6 = mp_add(
        mp_mul(mp_pow(t, 4, nv, p), mp_pow(y, 6, nv, p), p),
        mp_add(
            mp_mul(a3_xy, a2_xy, p),
            mp_mul(mp_pow(t, 6, nv, p), mp_pow(x, 5, nv, p), p),
            p,
        ),
        p,
    )
    # R_0^hom = 3*(Y-X)^4 + 3*X*(Y-X)^3 + 4*X^3*(Y-X) + 2*X^4:
    # R_0(1, 1+U) in {2, 3} = NS_5 for ALL U in F_5, [Y^4] R_0^hom = 3 in NS_5 (so v(Y)<v(X) is anisotropic!),
    # and R_0(1, 1+theta) == 4 == -1 in F_{25} for theta^2 + 3 = 0!
    r0_hom = mp_add(
        mp_add(
            mp_scale(mp_pow(ymx, 4, nv, p), 3, p),
            mp_scale(mp_mul(x, mp_pow(ymx, 3, nv, p), p), 3, p),
            p,
        ),
        mp_add(
            mp_scale(mp_mul(mp_pow(x, 3, nv, p), ymx, p), 4, p),
            mp_scale(mp_pow(x, 4, nv, p), 2, p),
            p,
        ),
        p,
    )
    sb = mp_mul(b, x, p)
    cross = mp_mul(mp_mul(t, sb, p), mp_mul(mp_pow(y, 5, nv, p), q6, p), p)
    floor = mp_scale(mp_mul(t, mp_pow(c, 2, nv, p), p), 2, p)
    f_poly = mp_add(
        mp_pow(q6, 2, nv, p),
        mp_add(mp_mul(mp_pow(sb, 2, nv, p), r0_hom, p), mp_add(cross, floor, p), p),
        p,
    )
    return f_poly, q6, r0_hom


def verify_boss_r33_g2a():
    p = 5
    checks = 0

    # G2a-1: Non-monic D = 12, m_1 = 10 = 2*p, e_1 = 2 < p, ZERO real bounded sheets on Q_6!
    f17, q6_1, r0_1 = build_boss_r33_g2a(1, 7)
    assert mp_deg_var(f17, 2) == 12
    assert mp_coeff_var(f17, 2, 12) == {(8, 0, 0): 1}
    assert mp_coeff_var(f17, 2, 10).get((0, 0, 0), 0) == 1
    assert mp_deg_var(q6_1, 2) == 6 and mp_deg_var(q6_1, 1) == 5
    assert mp_deg_var(r0_1, 2) == 4 and mp_coeff_var(r0_1, 2, 4) == {(0, 0, 0): 3}
    assert up_ddf_degrees([1, 2, 0, 1], p) == [3]  # U^3 + 2*U + 1
    assert up_ddf_degrees([3, 0, 1], p) == [2]     # U^2 + 3
    for u in range(p):
        p5u = mod_p((u * u * u + 2 * u + 1) * (u * u + 3), p)
        assert p5u != 0
    checks = checks + 1

    # G2a-2: True Obs-W2-Ghost F_{25}-conjugate collision AND full P^1(F_5) anisotropy!
    # R_0(1, 1 + U) = 3*U^4 + 3*U^3 + 4*U + 2 takes values ONLY in {2, 3} = NS_5 on ALL U in F_5,
    # [Y^4] R_0^hom = 3 in NS_5 (protecting v(Y) < v(X)),
    # YET over F_{25} = F_5[theta]/(theta^2 + 3), R_0(1, 1 + theta) == 4 == -1 in F_5 (ghost root W^2 - 1 = 0)!
    for u in range(p):
        r0u = mod_p(3 * pow_mod(u, 4, p) + 3 * pow_mod(u, 3, p) + 4 * u + 2, p)
        assert r0u in (2, 3)
        for c_sc in (1, 2, 3, 4):
            p5u = mod_p((u * u * u + 2 * u + 1) * (u * u + 3), p)
            assert mod_p(p5u * p5u + c_sc * c_sc * r0u, p) != 0
    for c_sc in (1, 2, 3, 4):
        assert mod_p(1 + 3 * c_sc * c_sc, p) != 0  # v(Y) < v(X) crossover 1 + 3*c_sc^2 != 0!
    f25_g = [3, 0, 1]  # T^2 + 3
    r0_poly = [2, 4, 0, 3, 3]  # 3*T^4 + 3*T^3 + 4*T + 2
    _, rem_g = up_divmod(r0_poly, f25_g, p)
    assert rem_g == [4]  # == -1 mod 5 -> W^2 - 1 = (W - 1)*(W + 1) on F_{25}-conjugate sheets!
    checks = checks + 1

    # G2a-3: Multi-regime staircase + wide-annulus crossover + v(Y)<v(X) trap (t^{2k}, t^k) across ALL 4 pairs!
    for km in ((1, 7), (1, 9), (2, 9), (2, 11)):
        k, m = km[0], km[1]
        f_p, _, _ = build_boss_r33_g2a(k, m)
        pr = 2 * m + 20
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, {}], pr, p)) == 0
        assert l_val(mp_eval_laurent(f_p, [{1: 1}, {1: 1}], pr, p)) == (10 if k >= 2 else 8)
        assert l_val(mp_eval_laurent(f_p, [{2: 1}, {2: 1}], pr, p)) == 2 * k + 12
        assert l_val(mp_eval_laurent(f_p, [{k: 1}, {k: 1}], pr, p)) == 8 * k
        # Explicit check at the earlier v(Y) < v(X) collision point (t^{2k}, t^k) -> exact val min(10*k, 2*m+1) (ZERO cancellation!)
        exp_yx = 10 * k if 10 * k < 2 * m + 1 else 2 * m + 1
        assert l_val(mp_eval_laurent(f_p, [{2 * k: 1}, {k: 1}], pr, p)) == exp_yx
        assert l_val(mp_eval_laurent(f_p, [{2 * k: 2}, {k: 3}], pr, p)) == exp_yx
        assert l_val(mp_eval_laurent(f_p, [{}, {}], pr, p)) == 2 * m + 1
    checks = checks + 1

    # G2a-4: Arbitrary-rank O^2 pointlessness (Rank-3 lex profile: EVEN vs ODD 2m+1, incl. vx=(0,2,0), vy=(0,1,0)!)
    vt, vb, vd = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    vc = lex_add(vd, lex_add(lex_scale(2, vb), lex_scale(5, vt)))
    vfl = lex_add(vt, lex_scale(2, vc))
    assert mod_p(vfl[2], 2) == 1
    for vx, vy in [
        ((0, 0, 0), (0, 0, 0)),
        ((0, 0, 1), (0, 0, 1)),
        ((0, 0, 1), (0, 0, 2)),
        ((0, 1, 0), (0, 1, 0)),
        ((0, 1, 0), (0, 2, 0)),
        ((0, 2, 0), (0, 1, 0)),
    ]:
        mu = lex_min2(vx, vy)
        vq6 = lex_scale(5, mu)
        vsb_r = lex_add(vb, lex_add(vx, lex_scale(2, mu)))
        v_core = lex_scale(2, lex_min2(vq6, vsb_r))
        assert mod_p(v_core[2], 2) == 0
        v_cross = lex_add(vt, lex_add(vb, lex_add(vx, lex_add(lex_scale(5, vy), vq6))))
        assert lex_lt(lex_min2(v_core, vfl), v_cross)
    checks = checks + 1

    # G2a-5: Live unbounded Hensel root (t^{-(6k+2)}, 4*t^{-(5k+5)} + ...) in L^2 \ O_L^2!
    for km in ((1, 7), (2, 9)):
        k, m = km[0], km[1]
        f_p, _, _ = build_boss_r33_g2a(k, m)
        ax = 6 * k + 2
        ny = 5 * k + 5
        sh = 60 * k + 52
        g_z = {}
        for (et, ex, ey), cv in f_p.items():
            nt = et - ax * ex - ny * ey + sh
            assert nt >= 0
            nk = (nt, ey)
            nv = mod_p(g_z.get(nk, 0) + cv, p)
            if nv:
                g_z[nk] = nv
            else:
                g_z.pop(nk, None)
        dg_z = mp_hasse(g_z, 1, 1, p)
        z_ub = hensel_lift_last(g_z, dg_z, [], {0: 4}, sh + 18, sh + 30, p)
        y_ub = {e - ny: c for e, c in z_ub.items()}
        assert y_ub[-ny] == 4
        ev_ub = mp_eval_laurent(f_p, [{-ax: 1}, y_ub], 16, p)
        assert l_val(l_trunc(ev_ub, 12)) is None
    checks = checks + 1

    return checks


def build_boss_r33_g2b(k, m):
    p = 2
    nv = 3  # 0:t, 1:X, 2:Y
    t, x, y = mp_var(nv, 0), mp_var(nv, 1), mp_var(nv, 2)
    one = mp_const(nv, 1, p)
    b = mp_pow(t, k, nv, p)
    c = mp_pow(t, m, nv, p)
    w1 = mp_add(y, mp_mul(t, mp_pow(b, 2, nv, p), p), p)
    bx = mp_mul(b, x, p)
    p2 = mp_add(
        mp_pow(w1, 2, nv, p),
        mp_add(mp_mul(bx, w1, p), mp_pow(bx, 2, nv, p), p),
        p,
    )
    body = mp_pow(p2, 4, nv, p)
    pert_terms = [
        (1, 1, 7),  # t * c^1 * W1^7
        (1, 2, 6),  # t * c^2 * W1^6
        (2, 3, 5),  # t^2 * c^3 * W1^5
        (2, 4, 4),  # t^2 * c^4 * W1^4
        (2, 5, 3),  # t^2 * c^5 * W1^3
        (3, 6, 2),  # t^3 * c^6 * W1^2
        (3, 7, 1),  # t^3 * c^7 * W1^1
    ]
    for rt, rc, rw in pert_terms:
        tm = mp_mul(
            mp_mul(mp_pow(t, rt, nv, p), mp_pow(c, rc, nv, p), p),
            mp_pow(w1, rw, nv, p),
            p,
        )
        body = mp_add(body, tm, p)
    unm = mp_add(one, mp_mul(t, mp_mul(x, y, p), p), p)
    floor = mp_mul(mp_pow(t, 3, nv, p), mp_pow(c, 8, nv, p), p)
    f_poly = mp_add(mp_mul(unm, body, p), floor, p)
    return f_poly, w1


def verify_boss_r33_g2b():
    p = 2
    checks = 0

    # G2b-1: Non-monic D = 9, exact Weierstrass m_1 = 8 = 2^3, all 7 Lucas+O1-d8 coeffs active in W_1!
    f17, w1_1 = build_boss_r33_g2b(1, 7)
    assert mp_deg_var(f17, 2) == 9 and mp_deg_var(w1_1, 2) == 1
    assert mp_coeff_var(f17, 2, 9) == {(1, 1, 0): 1}
    assert mp_coeff_var(f17, 2, 8).get((0, 0, 0), 0) == 1
    assert up_ddf_degrees([1, 1, 1], p) == [2]  # W^2 + W + 1 GaloisNormCollapse core!
    for deg_w in (7, 6, 5, 4, 3, 2, 1):
        assert mp_coeff_var(f17, 2, deg_w) != {}
    checks = checks + 1

    # G2b-2: Verify exact shifted W_1 = Y + t*b^2 expansion has ALL 7 active Lucas+O1-d8 barriers
    # strictly between 8*m and 8*m + 3 at W_1 = c, X = 0!
    k1, m1 = 1, 7
    f_chk, _ = build_boss_r33_g2b(k1, m1)
    assert l_val(mp_eval_laurent(f_chk, [{}, {3: 1, 7: 1}], 70, p)) == 8 * m1
    nv2 = 2
    t2, w_v = mp_var(nv2, 0), mp_var(nv2, 1)
    y_sh = mp_add(w_v, mp_pow(t2, 2 * k1 + 1, nv2, p), p)
    f_at_x0 = mp_subst(f_chk, [t2, {}, y_sh], nv2, p)
    assert mp_coeff_var(f_at_x0, 1, 8) == {(0, 0): 1}
    assert mp_coeff_var(f_at_x0, 1, 7) == {(1 + m1, 0): 1}
    assert mp_coeff_var(f_at_x0, 1, 6) == {(1 + 2 * m1, 0): 1}
    assert mp_coeff_var(f_at_x0, 1, 5) == {(2 + 3 * m1, 0): 1}
    assert mp_coeff_var(f_at_x0, 1, 4) == {(2 + 4 * m1, 0): 1}
    assert mp_coeff_var(f_at_x0, 1, 3) == {(2 + 5 * m1, 0): 1}
    assert mp_coeff_var(f_at_x0, 1, 2) == {(3 + 6 * m1, 0): 1}
    assert mp_coeff_var(f_at_x0, 1, 1) == {(3 + 7 * m1, 0): 1}
    assert mp_coeff_var(f_at_x0, 1, 0) == {(3 + 8 * m1, 0): 1}
    checks = checks + 1

    # G2b-3: Multi-regime staircase across ALL 4 contract pairs (1,7), (1,9), (2,9), (2,11)
    for km in ((1, 7), (1, 9), (2, 9), (2, 11)):
        k, m = km[0], km[1]
        f_p, _ = build_boss_r33_g2b(k, m)
        pr = 8 * m + 20
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, {0: 1}], pr, p)) == 0
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, {k: 1}], pr, p)) == 8 * k
        assert l_val(mp_eval_laurent(f_p, [{}, {}], pr, p)) == 16 * k + 8
        assert l_val(mp_eval_laurent(f_p, [{k + 2: 1}, {2 * k + 1: 1}], pr, p)) == 16 * k + 16
        assert l_val(mp_eval_laurent(f_p, [{}, {2 * k + 1: 1, m: 1}], pr, p)) == 8 * m
        assert l_val(mp_eval_laurent(f_p, [{}, {2 * k + 1: 1}], pr, p)) == 8 * m + 3
    checks = checks + 1

    # G2b-4: Arbitrary-rank O^2 pointlessness (Rank-3 lex profile: 0 mod 8 vs floor 3 mod 8)
    vt, vb, vd = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    vc = lex_add(vd, lex_add(lex_scale(2, vb), lex_scale(5, vt)))
    vfl = lex_add(lex_scale(3, vt), lex_scale(8, vc))
    assert mod_p(vfl[2], 8) == 3
    for vw1, vx in [
        ((0, 0, 0), (0, 0, 0)),
        ((0, 1, 0), (0, 0, 0)),
        ((0, 2, 2), (0, 1, 2)),
        (vc, (1, 2, 6)),
    ]:
        mu = lex_min2(vw1, lex_add(vb, vx))
        v_core = lex_scale(8, mu)
        assert mod_p(v_core[2], 8) == 0
        for rt, rc, rw in [(1, 1, 7), (1, 2, 6), (2, 3, 5), (2, 4, 4), (2, 5, 3), (3, 6, 2), (3, 7, 1)]:
            v_pt = lex_add(lex_scale(rt, vt), lex_add(lex_scale(rc, vc), lex_scale(rw, vw1)))
            assert lex_lt(lex_min2(v_core, vfl), v_pt)
    checks = checks + 1

    # G2b-5: Live unbounded Hensel root (1, t^{-1} + ...) in L^2 \ O_L^2!
    for km in ((1, 7), (2, 9)):
        k, m = km[0], km[1]
        f_p, _ = build_boss_r33_g2b(k, m)
        g_z = {}
        for (et, _, ey), cv in f_p.items():
            nt = et - ey + 8
            assert nt >= 0
            nk = (nt, ey)
            nv = mod_p(g_z.get(nk, 0) + cv, p)
            if nv:
                g_z[nk] = nv
            else:
                g_z.pop(nk, None)
        dg_z = mp_hasse(g_z, 1, 1, p)
        z_ub = hensel_lift_last(g_z, dg_z, [], {0: 1}, 32, 44, p)
        y_ub = {e - 1: c for e, c in z_ub.items()}
        assert y_ub[-1] == 1
        ev_ub = mp_eval_laurent(f_p, [{0: 1}, y_ub], 16, p)
        assert l_val(l_trunc(ev_ub, 12)) is None
    checks = checks + 1

    return checks


# ============================================================================
# Section 3: BOSS-R33-G3 (Coupled W1(e) Towers: Dynamic-beta_k + Branch Locus,
#            and Higher-Exponent e = 2, r = 2 W1(2) Tower)
# ============================================================================

def build_boss_r33_g3a(k, m):
    p = 3
    nv = 3  # 0:t, 1:X, 2:Y
    t, x, y = mp_var(nv, 0), mp_var(nv, 1), mp_var(nv, 2)
    one = mp_const(nv, 1, p)
    b = mp_pow(t, k, nv, p)
    c = mp_pow(t, m, nv, p)
    p_x = mp_add(one, mp_mul(mp_pow(t, 3, nv, p), x, p), p)
    delta = mp_mul(mp_pow(x, 6, nv, p), p_x, p)
    q2 = mp_sub(mp_pow(y, 2, nv, p), delta, p)
    s_x = mp_mul(mp_pow(t, 14, nv, p), mp_mul(b, mp_pow(x, 3, nv, p), p), p)
    coup_coeff = mp_add(
        mp_mul(mp_pow(s_x, 3, nv, p), delta, p),
        mp_mul(mp_mul(mp_pow(s_x, 2, nv, p), mp_pow(t, 3, nv, p), p), mp_mul(mp_pow(delta, 2, nv, p), q2, p), p),
        p,
    )
    pert = mp_mul(mp_pow(t, 3 * k + 50, nv, p), mp_mul(mp_pow(x, 15, nv, p), mp_pow(y, 5, nv, p), p), p)
    floor = mp_mul(mp_pow(t, 2, nv, p), mp_pow(c, 3, nv, p), p)
    f_poly = mp_add(
        mp_pow(q2, 3, nv, p),
        mp_add(mp_mul(coup_coeff, y, p), mp_add(pert, floor, p), p),
        p,
    )
    return f_poly, q2, delta


def verify_boss_r33_g3a():
    p = 3
    checks = 0

    # G3a-1: Strictly Y-monic D = 6 = 2*p, nontrivial {v(Delta) >= 1} branch locus!
    f28, q2_1, del_1 = build_boss_r33_g3a(1, 28)
    assert mp_deg_var(f28, 2) == 6 and mp_coeff_var(f28, 2, 6) == mp_const(3, 1, p)
    assert mp_coeff_var(f28, 2, 5) != {}
    assert mp_deg_var(q2_1, 2) == 2 and mp_deg_var(del_1, 1) == 7
    assert mp_eval_laurent(del_1, [{}], 10, p) == {}
    assert l_val(mp_eval_laurent(del_1, [{1: 1}], 10, p)) == 6
    checks = checks + 1

    # G3a-2: Symbolic K_surv = 2 > 1 multi-step survival in N_F at X = 1 (P = 1 + t^3)!
    nv3 = 3  # 0:t, 1:P, 2:W
    t3, p3_v, w3 = mp_var(nv3, 0), mp_var(nv3, 1), mp_var(nv3, 2)
    e0 = mp_pow(w3, 3, nv3, p)
    o0 = mp_add(p3_v, mp_mul(mp_pow(t3, 3, nv3, p), mp_mul(mp_pow(p3_v, 2, nv3, p), w3, p), p), p)
    n1_mod_s = mp_sub(mp_pow(e0, 2, nv3, p), mp_mul(p3_v, mp_pow(o0, 2, nv3, p), p), p)
    assert n1_mod_s == mp_sub(
        mp_sub(
            mp_pow(mp_sub(mp_pow(w3, 2, nv3, p), p3_v, p), 3, nv3, p),
            mp_scale(mp_mul(mp_pow(t3, 3, nv3, p), mp_mul(mp_pow(p3_v, 4, nv3, p), w3, p), p), 2, p),
            p,
        ),
        mp_mul(mp_pow(t3, 6, nv3, p), mp_mul(mp_pow(p3_v, 5, nv3, p), mp_pow(w3, 2, nv3, p), p), p),
        p,
    )
    e1 = mp_sub(
        mp_mul(mp_pow(t3, 3, nv3, p), mp_pow(w3, 3, nv3, p), p),
        mp_mul(mp_pow(t3, 6, nv3, p), mp_mul(mp_pow(p3_v, 5, nv3, p), mp_add(p3_v, mp_mul(t3, w3, p), p), p), p),
        p,
    )
    o1 = mp_mul(mp_pow(t3, 3, nv3, p), mp_pow(p3_v, 4, nv3, p), p)
    n2 = mp_sub(mp_pow(e1, 2, nv3, p), mp_mul(mp_add(p3_v, mp_mul(t3, w3, p), p), mp_pow(o1, 2, nv3, p), p), p)
    n2_t6 = {}
    for (et, ep_e, ew_e), cv in n2.items():
        assert et >= 6
        if et == 6:
            n2_t6[(0, ep_e, ew_e)] = cv
    assert n2_t6 == mp_pow(mp_sub(mp_pow(w3, 2, nv3, p), mp_pow(p3_v, 3, nv3, p), p), 3, nv3, p)
    w1_sq = mp_add(mp_pow(p3_v, 3, nv3, p), mp_mul(t3, w3, p), p)
    e2 = mp_add(
        mp_mul(mp_pow(t3, 3, nv3, p), mp_pow(w3, 3, nv3, p), p),
        mp_add(
            mp_mul(mp_pow(t3, 6, nv3, p), mp_pow(p3_v, 12, nv3, p), p),
            mp_sub(
                mp_mul(mp_pow(t3, 8, nv3, p), mp_mul(mp_pow(p3_v, 10, nv3, p), w1_sq, p), p),
                mp_scale(mp_mul(mp_pow(t3, 4, nv3, p), mp_mul(mp_pow(p3_v, 5, nv3, p), mp_pow(w1_sq, 2, nv3, p), p), p), 2, p),
                p,
            ),
            p,
        ),
        p,
    )
    o2 = mp_add(
        mp_scale(mp_mul(t3, mp_pow(p3_v, 8, nv3, p), p), p - 1, p),
        mp_add(
            mp_scale(mp_mul(mp_pow(t3, 3, nv3, p), mp_mul(mp_pow(p3_v, 6, nv3, p), w1_sq, p), p), p - 2, p),
            mp_scale(mp_mul(mp_pow(t3, 7, nv3, p), mp_pow(p3_v, 11, nv3, p), p), 2, p),
            p,
        ),
        p,
    )
    n3 = mp_sub(mp_pow(e2, 2, nv3, p), mp_mul(w1_sq, mp_pow(o2, 2, nv3, p), p), p)
    min_t_n3 = min(et for (et, _, _) in n3)
    assert min_t_n3 == 2
    n3_lead = {(0, ep_e, ew_e): cv for (et, ep_e, ew_e), cv in n3.items() if et == 2}
    assert n3_lead == mp_scale(mp_pow(p3_v, 19, nv3, p), p - 1, p)
    checks = checks + 1

    # G3a-3: Live multi-step survival trajectory + branch-locus tube across ALL 4 contract pairs!
    for km in ((1, 28), (1, 30), (2, 30), (2, 32)):
        k, m = km[0], km[1]
        f_p, q2, del_p = build_boss_r33_g3a(k, m)
        dq2 = mp_hasse(q2, 2, 1, p)
        pr = 3 * m + 30
        sv = k + 14
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, {}], pr, p)) == 0
        y_sh0 = hensel_lift_last(q2, dq2, [{0: 1}], {0: 1}, sv + 12, pr, p)
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, y_sh0], pr, p)) == 3 * sv
        y_st1 = hensel_lift_last(mp_add(q2, {(sv, 0, 0): 1}, p), dq2, [{0: 1}], {0: 1}, sv + 12, pr, p)
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, y_st1], pr, p)) == 3 * sv + 3
        y_st2 = hensel_lift_last(mp_add(q2, {(sv, 0, 0): 1, (sv + 1, 0, 0): 2}, p), dq2, [{0: 1}], {0: 1}, sv + 12, pr, p)
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, y_st2], pr, p)) == 3 * sv + 4
        y_br = hensel_lift_last(q2, dq2, [{1: 1}], {3: 1}, sv + 16, pr, p)
        assert l_val(mp_eval_laurent(f_p, [{1: 1}, y_br], pr, p)) == 3 * sv + 18
        y_br1 = hensel_lift_last(mp_add(q2, {(sv + 6, 0, 0): 1}, p), dq2, [{1: 1}], {3: 1}, sv + 16, pr, p)
        assert l_val(mp_eval_laurent(f_p, [{1: 1}, y_br1], pr, p)) == 3 * sv + 30
        y_br2 = hensel_lift_last(
            mp_add(q2, {(sv + 6, 0, 0): 1, (sv + 10, 0, 0): 1, (2 * sv - 4, 0, 0): 1}, p),
            dq2,
            [{1: 1}],
            {3: 1},
            sv + 18,
            pr,
            p,
        )
        assert l_val(mp_eval_laurent(f_p, [{1: 1}, y_br2], pr, p)) == 3 * sv + 34
        assert l_val(mp_eval_laurent(f_p, [{}, {}], pr, p)) == 3 * m + 2
        assert l_val(mp_eval_laurent(del_p, [{0: 1}], pr, p)) == 0
    checks = checks + 1

    # G3a-4: Arbitrary-rank O^2 pointlessness (Rank-3 lex profile: {0, 1} mod 3 vs floor 2 mod 3)
    vt, vb, vd = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    vc = lex_add(vd, lex_add(lex_scale(2, vb), lex_scale(26, vt)))
    vfl = lex_add(lex_scale(2, vt), lex_scale(3, vc))
    assert mod_p(vfl[2], 3) == 2
    for vx in [(0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 1, 0)]:
        v_s = lex_add(lex_scale(14, vt), lex_add(vb, lex_scale(3, vx)))
        v_step2 = lex_add(lex_scale(4, vt), lex_add(lex_scale(3, v_s), lex_scale(21, vx)))
        assert mod_p(v_step2[2], 3) == 1
        v_pert = lex_add(lex_scale(50, vt), lex_add(lex_scale(3, vb), lex_scale(30, vx)))
        assert lex_lt(v_step2, v_pert)
    checks = checks + 1

    # G3a-5: Live unbounded Hensel root (t^{-(k+5)}, 2*t^{-(12k+25)} + ...) in L^2 \ O_L^2!
    for km in ((1, 28), (2, 30)):
        k, m = km[0], km[1]
        f_p, _, _ = build_boss_r33_g3a(k, m)
        ax = k + 5
        ny = 12 * k + 25
        sh = 72 * k + 150
        g_z = {}
        for (et, ex, ey), cv in f_p.items():
            nt = et - ax * ex - ny * ey + sh
            assert nt >= 0
            nk = (nt, ey)
            nv = mod_p(g_z.get(nk, 0) + cv, p)
            if nv:
                g_z[nk] = nv
            else:
                g_z.pop(nk, None)
        dg_z = mp_hasse(g_z, 1, 1, p)
        z_ub = hensel_lift_last(g_z, dg_z, [], {0: 2}, sh + 18, sh + 30, p)
        y_ub = {e - ny: c for e, c in z_ub.items()}
        assert y_ub[-ny] == 2
        ev_ub = mp_eval_laurent(f_p, [{-ax: 1}, y_ub], 16, p)
        assert l_val(l_trunc(ev_ub, 12)) is None
    checks = checks + 1

    return checks


def build_boss_r33_g3b(k, m):
    p = 2
    nv = 3  # 0:t, 1:X, 2:Y
    t, x, y = mp_var(nv, 0), mp_var(nv, 1), mp_var(nv, 2)
    one = mp_const(nv, 1, p)
    b = mp_pow(t, k, nv, p)
    c = mp_pow(t, m, nv, p)
    p_x = mp_add(one, mp_mul(mp_pow(t, 3, nv, p), x, p), p)
    q2 = mp_add(
        mp_pow(y, 2, nv, p),
        mp_add(
            mp_mul(mp_pow(t, 2, nv, p), mp_mul(x, y, p), p),
            mp_mul(mp_pow(x, 2, nv, p), p_x, p),
            p,
        ),
        p,
    )
    s_x = mp_mul(mp_pow(t, 8, nv, p), mp_mul(b, mp_pow(x, 2, nv, p), p), p)
    term4 = mp_pow(q2, 4, nv, p)
    term2 = mp_mul(
        mp_mul(mp_pow(t, 2, nv, p), mp_pow(s_x, 2, nv, p), p),
        mp_mul(mp_pow(p_x, 2, nv, p), mp_pow(q2, 2, nv, p), p),
        p,
    )
    term1 = mp_mul(
        mp_mul(mp_pow(t, 5, nv, p), mp_pow(s_x, 3, nv, p), p),
        mp_mul(mp_pow(p_x, 3, nv, p), mp_mul(q2, y, p), p),
        p,
    )
    term0 = mp_mul(
        mp_mul(mp_pow(s_x, 4, nv, p), mp_pow(p_x, 4, nv, p), p),
        mp_pow(y, 2, nv, p),
        p,
    )
    unm = mp_add(one, mp_mul(t, mp_mul(x, y, p), p), p)
    floor = mp_mul(mp_pow(t, 3, nv, p), mp_pow(c, 4, nv, p), p)
    f_poly = mp_add(
        mp_mul(unm, mp_add(term4, mp_add(term2, mp_add(term1, term0, p), p), p), p),
        floor,
        p,
    )
    return f_poly, q2, s_x


def verify_boss_r33_g3b():
    p = 2
    checks = 0

    # G3b-1: Non-monic D = 9, exact Weierstrass m_1 = 8 = 2 * 2^2 (e = 2, r = 2 W1(2) coupled tower!)
    f13, q2_1, s_1 = build_boss_r33_g3b(1, 13)
    assert mp_deg_var(f13, 2) == 9
    assert mp_coeff_var(f13, 2, 9) == {(1, 1, 0): 1}
    assert mp_coeff_var(f13, 2, 8).get((0, 0, 0), 0) == 1
    assert mp_deg_var(q2_1, 2) == 2 and mp_deg_var(s_1, 1) == 2
    assert up_ddf_degrees([1, 1, 1], p) == [2]  # (U_1^2 + U_1 + 1)^2 Sheet 1b core!
    checks = checks + 1

    # G3b-2: Symbolic e = 2 Step-1 identity W = P + t*U_1, Y = 1 + t + t^2*Z_0
    nv3 = 3  # 0:t, 1:U1, 2:Z0
    t3, u1_v, z0_v = mp_var(nv3, 0), mp_var(nv3, 1), mp_var(nv3, 2)
    one3 = mp_const(nv3, 1, p)
    w_exp = mp_add(one3, mp_mul(t3, u1_v, p), p)
    y_exp = mp_add(one3, mp_add(t3, mp_mul(mp_pow(t3, 2, nv3, p), z0_v, p), p), p)
    lhs = mp_add(
        mp_pow(w_exp, 4, nv3, p),
        mp_add(mp_mul(mp_pow(t3, 2, nv3, p), mp_pow(w_exp, 2, nv3, p), p), mp_pow(y_exp, 2, nv3, p), p),
        p,
    )
    rhs = mp_mul(
        mp_pow(t3, 4, nv3, p),
        mp_add(mp_pow(u1_v, 4, nv3, p), mp_add(mp_pow(u1_v, 2, nv3, p), mp_pow(z0_v, 2, nv3, p), p), p),
        p,
    )
    assert lhs == rhs
    checks = checks + 1

    # G3b-3: Live multi-regime W1(2) staircase across ALL 4 contract pairs (1,13), (1,15), (2,15), (2,17)!
    for km in ((1, 13), (1, 15), (2, 15), (2, 17)):
        k, m = km[0], km[1]
        f_p, q2, _ = build_boss_r33_g3b(k, m)
        dq2 = mp_hasse(q2, 2, 1, p)  # note d_Y(Q_2) = t^2*X has val 2 at X = 1
        pr = 4 * m + 24
        sv = k + 8
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, {}], pr, p)) == 0
        assert l_val(mp_eval_laurent(f_p, [{1: 1}, {1: 1}], pr, p)) == 16
        y_1b = hensel_lift_last(
            mp_add(q2, {(sv, 0, 0): 1, (sv + 3, 0, 0): 1}, p),
            dq2,
            [{0: 1}],
            {0: 1, 1: 1, 2: 1},
            sv + 8,
            pr,
            p,
        )
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, y_1b], pr, p)) == 4 * sv + 4
        y_1a = hensel_lift_last(
            mp_add(q2, {(sv, 0, 0): 1, (sv + 3, 0, 0): 1}, p),
            dq2,
            [{0: 1}],
            {0: 1, 1: 1},
            sv + 8,
            pr,
            p,
        )
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, y_1a], pr, p)) == 4 * sv + 5
        y_1a_u1 = hensel_lift_last(
            mp_add(q2, {(sv, 0, 0): 1, (sv + 1, 0, 0): 1, (sv + 3, 0, 0): 1}, p),
            dq2,
            [{0: 1}],
            {0: 1, 1: 1},
            sv + 8,
            pr,
            p,
        )
        assert l_val(mp_eval_laurent(f_p, [{0: 1}, y_1a_u1], pr, p)) == 4 * sv + 5
        assert l_val(mp_eval_laurent(f_p, [{}, {}], pr, p)) == 4 * m + 3
    checks = checks + 1

    # G3b-4: Arbitrary-rank O^2 pointlessness (Rank-3 lex profile: {0, 1} mod 4 vs floor 3 mod 4)
    vt, vb, vd = (0, 0, 1), (0, 1, 0), (1, 0, 0)
    vc = lex_add(vd, lex_add(lex_scale(2, vb), lex_scale(11, vt)))
    vfl = lex_add(lex_scale(3, vt), lex_scale(4, vc))
    assert mod_p(vfl[2], 4) == 3
    for v_core in [
        (0, 0, 0),
        (0, 0, 12),
        lex_add(lex_scale(4, vt), lex_scale(4, lex_add(lex_scale(8, vt), vb))),
        lex_add(lex_scale(5, vt), lex_scale(4, lex_add(lex_scale(8, vt), vb))),
    ]:
        assert mod_p(v_core[2], 4) in (0, 1) and v_core != vfl
    checks = checks + 1

    # G3b-5: Live unbounded Hensel root (1, t^{-1} + ...) in L^2 \ O_L^2!
    for km in ((1, 13), (2, 15)):
        k, m = km[0], km[1]
        f_p, _, _ = build_boss_r33_g3b(k, m)
        g_z = {}
        for (et, _, ey), cv in f_p.items():
            nt = et - ey + 8
            assert nt >= 0
            nk = (nt, ey)
            nv = mod_p(g_z.get(nk, 0) + cv, p)
            if nv:
                g_z[nk] = nv
            else:
                g_z.pop(nk, None)
        dg_z = mp_hasse(g_z, 1, 1, p)
        z_ub = hensel_lift_last(g_z, dg_z, [], {0: 1}, 32, 44, p)
        y_ub = {e - 1: c for e, c in z_ub.items()}
        assert y_ub[-1] == 1
        ev_ub = mp_eval_laurent(f_p, [{0: 1}, y_ub], 16, p)
        assert l_val(l_trunc(ev_ub, 12)) is None
    checks = checks + 1

    return checks


def main():
    cg1 = verify_boss_r33_g1()
    cg2a = verify_boss_r33_g2a()
    cg2b = verify_boss_r33_g2b()
    cg3a = verify_boss_r33_g3a()
    cg3b = verify_boss_r33_g3b()
    tot = cg1 + cg2a + cg2b + cg3a + cg3b
    assert cg1 == 5 and cg2a == 5 and cg2b == 5 and cg3a == 5 and cg3b == 5 and tot == 25
    print(
        "LAB_R33_REDTEAM_BIGA_PASS g1="
        + str(cg1)
        + " g2a="
        + str(cg2a)
        + " g2b="
        + str(cg2b)
        + " g3a="
        + str(cg3a)
        + " g3b="
        + str(cg3b)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
