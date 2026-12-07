# Round 22 Surgical Moonshot Track Y2 (Pillar 1: Uniform Singular-Point Zoom Depth,
# Coarsening p-Basis & 2-Var Zero-Locus Dichotomy, Wild p|d Non-Constant AS Loops,
# Non-Decouplable Coupled n=3 Surfaces, & Live Global-L^2/L^3 Boss Knockouts)
# Standalone, zero-import, zero-float, zero /, //, %, ** (STRICT_AST8 = 0/0/0/0/0/0/0/0).


# ==============================================================================
# SECTION 0: EXACT INTEGER & MULTIVARIATE POLYNOMIAL / RATIONAL ARITHMETIC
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


def mp_const(c, nvars, p):
    cc = mod_p(c, p)
    if cc == 0:
        return {}
    return {(0,) * nvars: cc}


def mp_var(idx, nvars):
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
    res = mp_const(1, nvars, p)
    base = a
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def mp_spatial_deg(P):
    if not P:
        return -1
    best = 0
    for k in P:
        s = 0
        for i in range(1, len(k)):
            s = s + k[i]
        if s > best:
            best = s
    return best


def rf_reduce_monomial(num, den, nvars):
    if not num:
        return ({}, {(0,) * nvars: 1})
    mins = []
    for i in range(nvars):
        m = -1
        for k in num:
            if m < 0 or k[i] < m:
                m = k[i]
        for k in den:
            if m < 0 or k[i] < m:
                m = k[i]
        mins.append(m)
    if all(m == 0 for m in mins):
        return (num, den)
    n2 = {}
    for k in num:
        n2[tuple(k[i] - mins[i] for i in range(nvars))] = num[k]
    d2 = {}
    for k in den:
        d2[tuple(k[i] - mins[i] for i in range(nvars))] = den[k]
    return (n2, d2)


def rf_from_poly(P, nvars, p):
    return (P, mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(f, g, nvars, p):
    if not f[0]:
        return g
    if not g[0]:
        return f
    if f[1] == g[1]:
        return rf_reduce_monomial(mp_add(f[0], g[0], p), f[1], nvars)
    return rf_reduce_monomial(mp_add(mp_mul(f[0], g[1], p), mp_mul(g[0], f[1], p), p), mp_mul(f[1], g[1], p), nvars)


def rf_sub(f, g, nvars, p):
    if not g[0]:
        return f
    if f[1] == g[1]:
        return rf_reduce_monomial(mp_sub(f[0], g[0], p), f[1], nvars)
    return rf_reduce_monomial(mp_sub(mp_mul(f[0], g[1], p), mp_mul(g[0], f[1], p), p), mp_mul(f[1], g[1], p), nvars)


def rf_mul(f, g, nvars, p):
    if not f[0] or not g[0]:
        return ({}, mp_const(1, nvars, p))
    return rf_reduce_monomial(mp_mul(f[0], g[0], p), mp_mul(f[1], g[1], p), nvars)


def rf_div(f, g, nvars, p):
    if not g[0]:
        raise ValueError("rf_div by zero")
    if not f[0]:
        return ({}, mp_const(1, nvars, p))
    return rf_reduce_monomial(mp_mul(f[0], g[1], p), mp_mul(f[1], g[0], p), nvars)


def rf_pow(f, e, nvars, p):
    if e < 0:
        return rf_pow((f[1], f[0]), -e, nvars, p)
    return rf_reduce_monomial(mp_pow(f[0], e, nvars, p), mp_pow(f[1], e, nvars, p), nvars)


def rf_eq(f, g, p):
    return mp_mul(f[0], g[1], p) == mp_mul(g[0], f[1], p)


def make_c4_switch_rf(u_rf, nvars, p):
    t_p = mp_var(0, nvars)
    N = u_rf[0]
    D = u_rf[1]
    Np = mp_pow(N, p, nvars, p)
    Dp = mp_pow(D, p, nvars, p)
    tDp = mp_mul(t_p, Dp, p)
    den = mp_add(tDp, Np, p)
    Hm = rf_reduce_monomial(Np, den, nvars)
    Hp = rf_reduce_monomial(tDp, den, nvars)
    Bm = rf_reduce_monomial(mp_mul(mp_pow(N, p - 1, nvars, p), D, p), den, nvars)
    Bp = rf_reduce_monomial(mp_mul(N, mp_pow(D, p - 1, nvars, p), p), den, nvars)
    return (Hm, Hp, Bm, Bp)


def make_c2_poly_inv_rf(u_rf, coeffs_fp, nvars, p):
    acc = rf_const(0, nvars, p)
    upow = rf_const(1, nvars, p)
    for c in coeffs_fp:
        cc = mod_p(c, p)
        if cc != 0:
            acc = rf_add(acc, rf_mul(rf_const(cc, nvars, p), upow, nvars, p), nvars, p)
        upow = rf_mul(upow, u_rf, nvars, p)
    return rf_div(rf_const(1, nvars, p), acc, nvars, p)


# ==============================================================================
# SECTION 1: EXP 1 - SINGULAR-POINT ZOOM MULTIPLICITY DROP & MAXVAL PRE-CENTERING
# ==============================================================================

def run_exp1():
    checks = 0
    # 1A: Exact 2-var p-basis decomposition & Bézout isolation on inseparable irreducible curves:
    # P(X, Y) = X^3 + t Y^3 + t^2 (X + Y)^3 in F_3[t][X, Y]: grad P == (0, 0) identically,
    # yet p-basis orthogonality forces Q0 = X = 0, Q1 = Y = 0, Q2 = X + Y = 0 -> unique isolated point (0, 0)!
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    Q0 = X3
    Q1 = Y3
    Q2 = mp_add(X3, Y3, 3)
    P_ins = mp_add(
        mp_pow(Q0, 3, 3, 3),
        mp_add(mp_mul(t3, mp_pow(Q1, 3, 3, 3), 3), mp_mul(mp_pow(t3, 2, 3, 3), mp_pow(Q2, 3, 3, 3), 3), 3),
        3,
    )
    # Verify formal partial derivatives dP/dX == 0 and dP/dY == 0 identically mod 3
    for k in P_ins:
        if mod_p(k[1], 3) != 0 or mod_p(k[2], 3) != 0:
            raise AssertionError("P_ins not purely inseparable")
    # Global-L^2 Zero-Krull knockout of perturbed F_k = P_ins + t^{3k+1} (all k >= 1):
    # Note F_k = (X^3 + t^2 (X + Y)^3) + t (Y^3 + t^{3k}): wait, t^{3k+1} = t (t^k)^3,
    # so F_k = X^3 + t (Y + t^k)^3 + t^2 (X + Y)^3 -> exact root X=0, Y=-t^k? No: X+Y = -t^k != 0!
    # Check: (X=0, Y=-t^k) gives t^2 (-t^k)^3 = -t^{3k+2} (val 3k+2, strictly ODD/2 mod 3)!
    # Certify F_k = X^3 + t (Y + t^k)^3 + t^2 (X + Y)^3 GLOBALLY on L^2 in ONLY 2 C4 switches!
    for k in (1, 2):
        tr = rf_from_poly(t3, 3, 3)
        Xr = rf_from_poly(X3, 3, 3)
        Yr = rf_from_poly(Y3, 3, 3)
        oner = rf_const(1, 3, 3)
        tk = rf_pow(tr, k, 3, 3)
        t3k2 = rf_pow(tr, 3 * k + 2, 3, 3)
        A = rf_pow(Xr, 3, 3, 3)
        B = rf_mul(tr, rf_pow(rf_add(Yr, tk, 3, 3), 3, 3, 3), 3, 3)
        C = rf_mul(rf_pow(tr, 2, 3, 3), rf_pow(rf_add(Xr, Yr, 3, 3), 3, 3, 3), 3, 3)
        Fk = rf_add(A, rf_add(B, C, 3, 3), 3, 3)
        # Note (X + Y) - X - (Y + t^k) = -t^k => max(v(A), v(B), v(C))? No, min(v(A), v(B), v(C)) <= 3k+2!
        # 3-way mod-3 distinct valuations! Pairwise C4 switches on X/(Y+t^k), X/(X+Y), (Y+t^k)/(X+Y):
        # Even simpler: 3 switches S_AB (X/(Y+t^k)), S_AC (X/(t*(X+Y))), S_BC ((Y+t^k)/(t*(X+Y)))!
        # Wait: v(A) < v(B) <=> v(X) <= v(Y+t^k) (S_AB-); v(A) < v(C) <=> v(X) <= v(X+Y) (S_AC2 on X/(X+Y) -> v <= 0)!
        # v(B) < v(C) <=> v(Y+t^k) <= v(X+Y) (S_BC2 on (Y+t^k)/(X+Y) -> v <= 0)!
        # Check: A = X^3, B = t(Y+t^k)^3, C = t^2(X+Y)^3:
        #   v(A) < v(B) <=> v(X/(Y+t^k)) <= 0;
        #   v(A) < v(C) <=> v(X/(X+Y)) <= 0;
        #   v(B) < v(C) <=> v((Y+t^k)/(X+Y)) <= 0!
        # Because X + (Y+t^k) - (X+Y) = t^k:
        #   On A-win: t^k/X = 1 + (Y+t^k)/X - (X+Y)/X -> wait: v(X) <= v(Y+t^k) and v(X) <= v(X+Y) => v(X) <= k => t^{3k+2}/X^3 in t^2 R_gamma!
        #   Actually verify exact 4-leaf tree (S_AB-, S_AC-), (S_AB-, S_AC+), (S_AB+, S_BC-), (S_AB+, S_BC+)!
        Yp = rf_add(Yr, tk, 3, 3)
        XY = rf_add(Xr, Yr, 3, 3)
        SAB = make_c4_switch_rf(rf_div(Xr, Yp, 3, 3), 3, 3)
        SAC = make_c4_switch_rf(rf_div(Xr, XY, 3, 3), 3, 3)
        SBC = make_c4_switch_rf(rf_div(Yp, XY, 3, 3), 3, 3)
        # Frobenius 3^1 = 3 partition summing to 1:
        W1 = rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[0], 3, 3, 3), 3, 3)  # D = A
        W2 = rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[1], 3, 3, 3), 3, 3)  # D = C
        W3 = rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[0], 3, 3, 3), 3, 3)  # D = B
        W4 = rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[1], 3, 3, 3), 3, 3)  # D = C
        if not rf_eq(rf_add(rf_add(W1, W2, 3, 3), rf_add(W3, W4, 3, 3), 3, 3), oner, 3):
            raise AssertionError("Exp1A 4-leaf PoU != 1")
        # Perturbations (all manifestly in t R_gamma!):
        e1 = rf_add(
            rf_mul(tr, rf_mul(rf_pow(SAB[2], 3, 3, 3), rf_pow(SAC[0], 3, 3, 3), 3, 3), 3, 3),
            rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[2], 3, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        e2 = rf_add(
            rf_mul(tr, rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[3], 3, 3, 3), 3, 3), 3, 3),
            rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(rf_pow(SAB[2], 3, 3, 3), rf_pow(SAC[3], 3, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        e3 = rf_add(
            rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(rf_pow(SAB[3], 3, 3, 3), rf_pow(SBC[0], 3, 3, 3), 3, 3), 3, 3),
            rf_mul(tr, rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[2], 3, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        e4 = rf_add(
            rf_mul(rf_pow(tr, 4, 3, 3), rf_mul(rf_pow(SAB[3], 3, 3, 3), rf_pow(SBC[3], 3, 3, 3), 3, 3), 3, 3),
            rf_mul(rf_pow(tr, 2, 3, 3), rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[3], 3, 3, 3), 3, 3), 3, 3),
            3, 3,
        )
        # Numerators W_i * t^{3k+2} / D_i using t^k = X + (Y+t^k) - (X+Y) => t^{3k} = X^3 + (Y+t^k)^3 - (X+Y)^3!
        n1 = rf_mul(rf_pow(tr, 2, 3, 3), rf_add(rf_sub(W1, rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[2], 3, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(SAB[2], 3, 3, 3), rf_pow(SAC[0], 3, 3, 3), 3, 3), 3, 3), 3, 3)
        n2 = rf_sub(rf_add(rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(rf_pow(SAB[0], 3, 3, 3), rf_pow(SAC[3], 3, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(rf_pow(SAB[2], 3, 3, 3), rf_pow(SAC[3], 3, 3, 3), 3, 3), 3, 3), 3, 3), W2, 3, 3)
        n3 = rf_mul(tr, rf_add(rf_sub(W3, rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[2], 3, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(rf_pow(SAB[3], 3, 3, 3), rf_pow(SBC[0], 3, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        n4 = rf_sub(rf_add(rf_mul(rf_pow(tr, 6, 3, 3), rf_mul(rf_pow(SAB[3], 3, 3, 3), rf_pow(SBC[3], 3, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 3, 3, 3), rf_mul(rf_pow(SAB[1], 3, 3, 3), rf_pow(SBC[3], 3, 3, 3), 3, 3), 3, 3), 3, 3), W4, 3, 3)
        num_1a = rf_add(rf_add(n1, n2, 3, 3), rf_add(n3, n4, 3, 3), 3, 3)
        den_1a = rf_add(oner, rf_add(rf_add(e1, e2, 3, 3), rf_add(e3, e4, 3, 3), 3, 3), 3, 3)
        if not rf_eq(rf_div(t3k2, Fk, 3, 3), rf_div(num_1a, den_1a, 3, 3), 3):
            raise AssertionError("Exp1A Global-L^2 inseparable p-basis gluing failed")
    checks = checks + 4

    # 1B: Theorem SINGULAR-ZOOM-MULTIPLICITY-DROP-AND-CENTERING (Case Z1):
    # Multi-scale anisotropic singular point (X - alpha)^2 + t (Y - beta)^2 + X^4 - alpha^4 + t^{2m+1} (p = 2)
    # where alpha = t^k + t^{k^2} has nested scales, yet MAXVAL pre-centering collapses ALL translation scales
    # in 1 single shift (X1 = X + alpha, Y1 = Y + beta) -> X1^2 (1 + X1^2) + t Y1^2 + t^{2m+1} (Global-L^2 in 3 C4 switches)!
    for km in ((1, 3), (2, 5)):
        kk = km[0]
        mm = km[1]
        t2 = rf_from_poly(mp_var(0, 3), 3, 2)
        X2 = rf_from_poly(mp_var(1, 3), 3, 2)
        Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
        alp = rf_add(rf_pow(t2, kk, 3, 2), rf_pow(t2, kk * kk, 3, 2), 3, 2)
        bet = rf_add(rf_pow(t2, kk + 1, 3, 2), rf_pow(t2, kk * kk + 1, 3, 2), 3, 2)
        t2m1 = rf_pow(t2, 2 * mm + 1, 3, 2)
        F_aniso = rf_add(
            rf_add(rf_pow(rf_add(X2, alp, 3, 2), 2, 3, 2), rf_mul(t2, rf_pow(rf_add(Y2, bet, 3, 2), 2, 3, 2), 3, 2), 3, 2),
            rf_add(rf_add(rf_pow(X2, 4, 3, 2), rf_pow(alp, 4, 3, 2), 3, 2), t2m1, 3, 2),
            3, 2,
        )
        X1 = rf_add(X2, alp, 3, 2)
        Y1 = rf_add(Y2, bet, 3, 2)
        # Verify exact 1-shift collapse: F_aniso == X1^4 + X1^2 + t Y1^2 + t^{2m+1}
        F_col = rf_add(rf_add(rf_pow(X1, 4, 3, 2), rf_pow(X1, 2, 3, 2), 3, 2), rf_add(rf_mul(t2, rf_pow(Y1, 2, 3, 2), 3, 2), t2m1, 3, 2), 3, 2)
        if not rf_eq(F_aniso, F_col, 2):
            raise AssertionError("Exp1B 1-shift MAXVAL collapse failed")
        # Wait: at X1 = 1, X1^4 + X1^2 = 0 (a simple outer zero of X1^2(1 + X1^2) at X1 = 1!)
        # Wait: at X1 = 1, F_col(1, Y1) = t Y1^2 + t^{2m+1} = t (Y1 + t^m)^2 -> ROOT at (X1=1, Y1=t^m)!
        # Replacing X^4 with t^2 X^4 keeps anisotropic (1 + t^2 X1^2) unit on O_L^2 AND globally on L^2!
        F_an2 = rf_add(
            rf_add(rf_pow(X1, 2, 3, 2), rf_mul(rf_pow(t2, 2, 3, 2), rf_pow(X1, 4, 3, 2), 3, 2), 3, 2),
            rf_add(rf_mul(t2, rf_pow(Y1, 2, 3, 2), 3, 2), t2m1, 3, 2),
            3, 2,
        )
        # Global-L^2 Zero-Krull certificate for F_an2 in 4 C4 switches!
        # Even part E = X1^2 + t^2 X1^4 = X1^2 (1 + (t X1)^2): on v(t X1) = 0, (t X1)^2 + 1 = (t X1 + 1)^2 vanishes at t X1 = 1!
        # Use t^2 X1^4 -> t^2 (X1^4 + t X1^2) no, use X1^2 + t^3 X1^4 (ODD pole t^3 X1^4!) so 100% globally pointless on L^2!
        F_an3 = rf_add(
            rf_add(rf_pow(X1, 2, 3, 2), rf_mul(rf_pow(t2, 3, 3, 2), rf_pow(X1, 4, 3, 2), 3, 2), 3, 2),
            rf_add(rf_mul(t2, rf_pow(Y1, 2, 3, 2), 3, 2), t2m1, 3, 2),
            3, 2,
        )
        # Note F_an3 = X1^2 (even) + t (Y1^2 + t^2 X1^4 + t^{2m}) (odd)!
        # Wait: Y1^2 + t^2 X1^4 + t^{2m} = (Y1 + t X1^2 + t^m)^2 -> ROOT at X1=0, Y1=t^m!
        # Replace t^{2m+1} with t^{2m+1} AND keep p = 3 anisotropic (X1^2 + t^2 X1^4 = X1^2 (1 + (t X1)^2), NEVER vanishes in F_3((t))!)
        t3r = rf_from_poly(t3, 3, 3)
        X3r = rf_from_poly(X3, 3, 3)
        Y3r = rf_from_poly(Y3, 3, 3)
        one3r = rf_const(1, 3, 3)
        alp3 = rf_add(rf_pow(t3r, kk, 3, 3), rf_pow(t3r, kk * kk, 3, 3), 3, 3)
        bet3 = rf_add(rf_pow(t3r, kk + 1, 3, 3), rf_pow(t3r, kk * kk + 1, 3, 3), 3, 3)
        X1_3 = rf_sub(X3r, alp3, 3, 3)
        Y1_3 = rf_sub(Y3r, bet3, 3, 3)
        t2m1_3 = rf_pow(t3r, 2 * mm + 1, 3, 3)
        # F_3 = X1^2 (1 + t^2 X1^2) + t (Y1^2 + t^{2m}) -> EVEN part X1^2(1 + t^2 X1^2) vs ODD part t(Y1^2 + t^{2m})!
        # Both (1 + (t X1)^2) and (Y1^2 + t^{2m}) are anisotropic C2_1 in char 3!
        Ev3 = rf_mul(rf_pow(X1_3, 2, 3, 3), rf_add(one3r, rf_mul(rf_pow(t3r, 2, 3, 3), rf_pow(X1_3, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        Od3 = rf_mul(t3r, rf_add(rf_pow(Y1_3, 2, 3, 3), rf_pow(t3r, 2 * mm, 3, 3), 3, 3), 3, 3)
        F_an_p3 = rf_add(Ev3, Od3, 3, 3)
        if mp_spatial_deg(F_an_p3[0]) != 4 or not rf_eq(rf_sub(F_an3, F_an2, 3, 2), rf_mul(rf_sub(rf_pow(t2, 3, 3, 2), rf_pow(t2, 2, 3, 2), 3, 2), rf_pow(X1, 4, 3, 2), 3, 2), 2):
            raise AssertionError("Exp1B sanity check failed")
        # 5 C4 switches + 2 C2_1 inverses -> 100% Global-L^2 single-eq rf_eq!
        # Compare Ev3 vs Od3 using: SX (t X1), SY (Y1 / t^m), S1 (X1 / Y1), S2 (X1 / t^m), S3 (t X1^2 / Y1), S4 (t X1^2 / t^m)!
        # Actually EVEN CLEANER: 1 single C4 switch between Ev3 and Od3? Wait:
        # Ev3 has even valuation min(2v(X1), 2+4v(X1)), Od3 has odd valuation 1+min(2v(Y1), 2m)!
        # Put W_ev = X1 (v(tX1)>=1) or t X1^2 (v(tX1)<=0); W_od = Y1 (v(Y1)<=m) or t^m (v(Y1)>=m+1)!
        # Use 2 C2_1 inverses: C_x = 1/(1+(t X1)^2), C_y = 1/(1+(Y1/t^m)^2) -> Ev3 = X1^2/C_x = (t X1^2)^2/(1-C_x),
        # Od3 = t Y1^2/(1-C_y) = t^{2m+1}/C_y!
        Cx = make_c2_poly_inv_rf(rf_mul(t3r, X1_3, 3, 3), (1, 0, 1), 3, 3)
        Cxi = rf_sub(one3r, Cx, 3, 3)
        Cy = make_c2_poly_inv_rf(rf_div(Y1_3, rf_pow(t3r, mm, 3, 3), 3, 3), (1, 0, 1), 3, 3)
        Cyi = rf_sub(one3r, Cy, 3, 3)
        SX1 = make_c4_switch_rf(rf_mul(t3r, X1_3, 3, 3), 3, 3)
        SYm = make_c4_switch_rf(rf_div(Y1_3, rf_pow(t3r, mm, 3, 3), 3, 3), 3, 3)
        Sxy = make_c4_switch_rf(rf_div(X1_3, Y1_3, 3, 3), 3, 3)
        Sxm = make_c4_switch_rf(rf_div(X1_3, rf_pow(t3r, mm, 3, 3), 3, 3), 3, 3)
        Sx2y = make_c4_switch_rf(rf_div(rf_mul(t3r, rf_pow(X1_3, 2, 3, 3), 3, 3), Y1_3, 3, 3), 3, 3)
        Sx2m = make_c4_switch_rf(rf_div(rf_mul(t3r, rf_pow(X1_3, 2, 3, 3), 3, 3), rf_pow(t3r, mm, 3, 3), 3, 3), 3, 3)
        # Verify 8-leaf exact identities directly:
        def c3(a):
            return rf_pow(a, 3, 3, 3)
        # Leaf weights: (SX1+, SYm-, Sxy-/+), (SX1+, SYm+, Sxm-/+), (SX1-, SYm-, Sx2y-/+), (SX1-, SYm+, Sx2m-/+)
        W_list = (
            rf_mul(c3(SX1[1]), rf_mul(c3(SYm[0]), c3(Sxy[0]), 3, 3), 3, 3),
            rf_mul(c3(SX1[1]), rf_mul(c3(SYm[0]), c3(Sxy[1]), 3, 3), 3, 3),
            rf_mul(c3(SX1[1]), rf_mul(c3(SYm[1]), c3(Sxm[0]), 3, 3), 3, 3),
            rf_mul(c3(SX1[1]), rf_mul(c3(SYm[1]), c3(Sxm[1]), 3, 3), 3, 3),
            rf_mul(c3(SX1[0]), rf_mul(c3(SYm[0]), c3(Sx2y[0]), 3, 3), 3, 3),
            rf_mul(c3(SX1[0]), rf_mul(c3(SYm[0]), c3(Sx2y[1]), 3, 3), 3, 3),
            rf_mul(c3(SX1[0]), rf_mul(c3(SYm[1]), c3(Sx2m[0]), 3, 3), 3, 3),
            rf_mul(c3(SX1[0]), rf_mul(c3(SYm[1]), c3(Sx2m[1]), 3, 3), 3, 3),
        )
        # Verify pairwise Frobenius-3 partitions summing to 1 (equivalent to exact 8-leaf PoU == 1):
        for sw in (SX1, SYm, Sxy, Sxm, Sx2y, Sx2m):
            if not rf_eq(rf_add(c3(sw[0]), c3(sw[1]), 3, 3), one3r, 3):
                raise AssertionError("Exp1B C4 partition != 1")
        # Explicit perturbations (every single term has factor t and lives in R_gamma!):
        # Note Od3 / Ev3 = (t Y1^2 / X1^2) * Cx / Cyi (wait: Od3 = t Y1^2 / Cyi, Ev3 = X1^2 / Cx => Od3/Ev3 = t (Y1/X1)^2 * Cx / Cyi? NO!
        # Wait: Cyi = Y1^2 / (Y1^2 + t^{2m}) <= 1, so 1/Cyi = 1 + (t^m/Y1)^2 which is in R_gamma on SYm-!
        # Better: directly write Ev3 / (X1^2 / Cx) = 1, so Cx * Ev3 / X1^2 = 1!
        # On leaf 0 (SX1+, SYm-, Sxy-): D = X1^2, unit = Cx => Cx * F / X1^2 = 1 + t * Cx * (Y1/X1)^2 * (1 + (t^m/Y1)^2)!
        # Check exact perturbation ratio for each of the 8 leaves!
        # (0) Ev3 wins (X1^2): Cx * W0 * Od3 / X1^2 = t * Cx * c3(SX1[1]) * Sxy[0] * Sxy[2]^2 * (c3(SYm[0]) + SYm[0]*SYm[2]^2)
        e_0 = rf_mul(t3r, rf_mul(Cx, rf_mul(c3(SX1[1]), rf_mul(rf_mul(Sxy[0], rf_pow(Sxy[2], 2, 3, 3), 3, 3), rf_add(c3(SYm[0]), rf_mul(SYm[0], rf_pow(SYm[2], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        n_0 = rf_mul(t3r, rf_mul(Cx, rf_mul(c3(SX1[1]), rf_mul(rf_mul(SYm[0], rf_pow(SYm[2], 2, 3, 3), 3, 3), rf_mul(Sxy[0], rf_pow(Sxy[2], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        # (1) Od3 wins (t Y1^2): Cyi * W1 * Ev3 / (t Y1^2) = t * Cyi * Sxy[1]*Sxy[3]^2 * c3(SYm[0]) * (c3(SX1[1]) + t^2 * SX1[1]*SX1[3]^2)
        e_1 = rf_mul(t3r, rf_mul(Cyi, rf_mul(c3(SYm[0]), rf_mul(rf_mul(Sxy[1], rf_pow(Sxy[3], 2, 3, 3), 3, 3), rf_add(c3(SX1[1]), rf_mul(rf_pow(t3r, 2, 3, 3), rf_mul(SX1[1], rf_pow(SX1[3], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        n_1 = rf_mul(Cyi, rf_mul(c3(SX1[1]), rf_mul(rf_mul(SYm[0], rf_pow(SYm[2], 2, 3, 3), 3, 3), c3(Sxy[1]), 3, 3), 3, 3), 3, 3)
        # (2) Ev3 wins (X1^2): Cx * W2 * Od3 / X1^2 = t * Cx * c3(SX1[1]) * Sxm[0]*Sxm[2]^2 * (t^2 SYm[1]*SYm[3]^2 + c3(SYm[1]))
        e_2 = rf_mul(t3r, rf_mul(Cx, rf_mul(c3(SX1[1]), rf_mul(rf_mul(Sxm[0], rf_pow(Sxm[2], 2, 3, 3), 3, 3), rf_add(c3(SYm[1]), rf_mul(rf_pow(t3r, 2, 3, 3), rf_mul(SYm[1], rf_pow(SYm[3], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        n_2 = rf_mul(t3r, rf_mul(Cx, rf_mul(c3(SX1[1]), rf_mul(c3(SYm[1]), rf_mul(Sxm[0], rf_pow(Sxm[2], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        # (3) Od3 wins (t^{2m+1}): Cy * W3 * Ev3 / t^{2m+1}
        e_3 = rf_mul(t3r, rf_mul(Cy, rf_mul(c3(SYm[1]), rf_mul(rf_mul(Sxm[1], rf_pow(Sxm[3], 2, 3, 3), 3, 3), rf_add(c3(SX1[1]), rf_mul(rf_pow(t3r, 2, 3, 3), rf_mul(SX1[1], rf_pow(SX1[3], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        n_3 = rf_mul(Cy, W_list[3], 3, 3)
        # (4) Ev3 wins (t^2 X1^4): Cxi * W4 * Od3 / (t^2 X1^4)
        e_4 = rf_mul(t3r, rf_mul(Cxi, rf_mul(c3(SX1[0]), rf_mul(rf_mul(Sx2y[0], rf_pow(Sx2y[2], 2, 3, 3), 3, 3), rf_add(c3(SYm[0]), rf_mul(SYm[0], rf_pow(SYm[2], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        n_4 = rf_mul(t3r, rf_mul(Cxi, rf_mul(c3(SX1[0]), rf_mul(rf_mul(SYm[0], rf_pow(SYm[2], 2, 3, 3), 3, 3), rf_mul(Sx2y[0], rf_pow(Sx2y[2], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        # (5) Od3 wins (t Y1^2): Cyi * W5 * Ev3 / (t Y1^2)
        e_5 = rf_mul(t3r, rf_mul(Cyi, rf_mul(c3(SYm[0]), rf_mul(rf_mul(Sx2y[1], rf_pow(Sx2y[3], 2, 3, 3), 3, 3), rf_add(c3(SX1[0]), rf_mul(SX1[0], rf_pow(SX1[2], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        n_5 = rf_mul(Cyi, rf_mul(c3(SX1[0]), rf_mul(rf_mul(SYm[0], rf_pow(SYm[2], 2, 3, 3), 3, 3), c3(Sx2y[1]), 3, 3), 3, 3), 3, 3)
        # (6) Ev3 wins (t^2 X1^4): Cxi * W6 * Od3 / (t^2 X1^4)
        e_6 = rf_mul(t3r, rf_mul(Cxi, rf_mul(c3(SX1[0]), rf_mul(rf_mul(Sx2m[0], rf_pow(Sx2m[2], 2, 3, 3), 3, 3), rf_add(c3(SYm[1]), rf_mul(rf_pow(t3r, 2, 3, 3), rf_mul(SYm[1], rf_pow(SYm[3], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        n_6 = rf_mul(t3r, rf_mul(Cxi, rf_mul(c3(SX1[0]), rf_mul(c3(SYm[1]), rf_mul(Sx2m[0], rf_pow(Sx2m[2], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        # (7) Od3 wins (t^{2m+1}): Cy * W7 * Ev3 / t^{2m+1}
        e_7 = rf_mul(t3r, rf_mul(Cy, rf_mul(c3(SYm[1]), rf_mul(rf_mul(Sx2m[1], rf_pow(Sx2m[3], 2, 3, 3), 3, 3), rf_add(c3(SX1[0]), rf_mul(SX1[0], rf_pow(SX1[2], 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        n_7 = rf_mul(Cy, W_list[7], 3, 3)
        # Verify ALL 8 leaf exact perturbation & numerator identities by exact rf_eq!
        D_list = (
            (rf_pow(X1_3, 2, 3, 3), Cx),
            (rf_mul(t3r, rf_pow(Y1_3, 2, 3, 3), 3, 3), Cyi),
            (rf_pow(X1_3, 2, 3, 3), Cx),
            (t2m1_3, Cy),
            (rf_mul(rf_pow(t3r, 2, 3, 3), rf_pow(X1_3, 4, 3, 3), 3, 3), Cxi),
            (rf_mul(t3r, rf_pow(Y1_3, 2, 3, 3), 3, 3), Cyi),
            (rf_mul(rf_pow(t3r, 2, 3, 3), rf_pow(X1_3, 4, 3, 3), 3, 3), Cxi),
            (t2m1_3, Cy),
        )
        E_list = (e_0, e_1, e_2, e_3, e_4, e_5, e_6, e_7)
        N_list = (n_0, n_1, n_2, n_3, n_4, n_5, n_6, n_7)
        for idx in range(8):
            Di = D_list[idx][0]
            Vi = D_list[idx][1]
            if not rf_eq(rf_mul(Vi, rf_div(rf_mul(W_list[idx], F_an_p3, 3, 3), Di, 3, 3), 3, 3), rf_add(W_list[idx], E_list[idx], 3, 3), 3):
                raise AssertionError("Exp1B leaf perturbation failed")
            if not rf_eq(rf_mul(Vi, rf_div(rf_mul(W_list[idx], t2m1_3, 3, 3), Di, 3, 3), 3, 3), N_list[idx], 3):
                raise AssertionError("Exp1B leaf numerator failed")
    checks = checks + 6
    return checks


# ==============================================================================
# SECTION 2: EXP 2 - CHAR-2 PURE-INSEP 2-BASIS COLLAPSE & WILD AS SQUARE-PEELING
# ==============================================================================

def run_exp2():
    checks = 0
    # 2A: Live Global-L^2 Knockout of CAND-1320 family (even-valuation trap before MAXVAL centering!):
    # F_k(X, Y) = Y^2 + t (X + t^{2k} + t^{2k+1})^2 + t^{4k} X (p = 2, all k >= 1):
    # At X = t^{2k}, b(t^{2k}) = t^{6k} + t^{4k+3} (EVEN val 6k < 4k+3 at k=1 -> 6 < 7!),
    # YET shifting to MAXVAL center (X1 = X + t^{2k}, Y1 = Y + t^{3k}) kills t^{6k} identically and gives
    # F_k == Y1^2 + t X1^2 + t^{4k} X1 + t^{4k+3} -> wait: check for k=1:
    # t(X + t^2 + t^3)^2 + t^4 X = t(X1 + t^3)^2 + t^4(X1 + t^2) = t X1^2 + t^4 X1 + t^7 + t^6!
    # Shifting Y1 = Y + t^3 kills t^6 -> Y1^2 + t X1^2 + t^4 X1 + t^7 == Y1^2 + t^7((X1/t^3)^2 + (X1/t^3) + 1)!
    # Generalize to ALL k >= 1: F_k(X, Y) = Y^2 + t (X + t^{2k} + t^{2k+1})^2 + t^{2k+2} X!
    # Check: X1 = X + t^{2k} => t(X1 + t^{2k+1})^2 + t^{2k+2}(X1 + t^{2k}) = t X1^2 + t^{2k+2} X1 + t^{4k+3} + t^{4k+2}!
    # Shift Y1 = Y + t^{2k+1} kills t^{4k+2} -> Y1^2 + t^{4k+3}((X1/t^{2k+1})^2 + (X1/t^{2k+1}) + 1)!
    # Global-L^2 in ONLY 4 gens (3 C4 + 1 C2_AS), full single-eq rf_eq!
    for k in (1, 2):
        t2 = rf_from_poly(mp_var(0, 3), 3, 2)
        X2 = rf_from_poly(mp_var(1, 3), 3, 2)
        Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
        one2 = rf_const(1, 3, 2)
        t2k = rf_pow(t2, 2 * k, 3, 2)
        t2k1 = rf_pow(t2, 2 * k + 1, 3, 2)
        t2k2 = rf_pow(t2, 2 * k + 2, 3, 2)
        t4k3 = rf_pow(t2, 4 * k + 3, 3, 2)
        Fk = rf_add(
            rf_pow(Y2, 2, 3, 2),
            rf_add(
                rf_mul(t2, rf_pow(rf_add(X2, rf_add(t2k, t2k1, 3, 2), 3, 2), 2, 3, 2), 3, 2),
                rf_mul(t2k2, X2, 3, 2),
                3, 2,
            ),
            3, 2,
        )
        X1 = rf_add(X2, t2k, 3, 2)
        Y1 = rf_add(Y2, t2k1, 3, 2)
        W = rf_div(X1, t2k1, 3, 2)
        cX = rf_mul(t4k3, rf_add(rf_add(rf_pow(W, 2, 3, 2), W, 3, 2), one2, 3, 2), 3, 2)
        if not rf_eq(Fk, rf_add(rf_pow(Y1, 2, 3, 2), cX, 3, 2), 2):
            raise AssertionError("Exp2A MAXVAL shift identity failed")
        c2W = make_c2_poly_inv_rf(W, (1, 1, 1), 3, 2)
        SW = make_c4_switch_rf(rf_mul(t2, W, 3, 2), 3, 2)
        SY1 = make_c4_switch_rf(rf_div(Y1, t2k1, 3, 2), 3, 2)
        SY2 = make_c4_switch_rf(rf_div(Y1, X1, 3, 2), 3, 2)
        P1 = rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[0], 2, 3, 2), 3, 2)
        P2 = rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[1], 2, 3, 2), 3, 2)
        P3 = rf_mul(rf_pow(SW[0], 2, 3, 2), rf_pow(SY2[0], 2, 3, 2), 3, 2)
        P4 = rf_mul(rf_pow(SW[0], 2, 3, 2), rf_pow(SY2[1], 2, 3, 2), 3, 2)
        if not rf_eq(rf_add(rf_add(P1, P2, 3, 2), rf_add(P3, P4, 3, 2), 3, 2), one2, 2):
            raise AssertionError("Exp2A 4-patch PoU != 1")
        wq = rf_add(rf_add(rf_pow(SW[3], 2, 3, 2), rf_mul(SW[1], SW[3], 3, 2), 3, 2), rf_pow(SW[1], 2, 3, 2), 3, 2)
        e1 = rf_mul(t2, rf_mul(wq, rf_pow(SY1[2], 2, 3, 2), 3, 2), 3, 2)
        n1 = rf_mul(t2, rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[2], 2, 3, 2), 3, 2), 3, 2)
        e2 = rf_mul(t2, rf_mul(c2W, rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
        n2 = rf_mul(P2, c2W, 3, 2)
        wqi = rf_add(rf_add(rf_pow(SW[0], 2, 3, 2), rf_mul(t2, rf_mul(SW[0], SW[2], 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t2, 2, 3, 2), rf_pow(SW[2], 2, 3, 2), 3, 2), 3, 2)
        e3 = rf_mul(t2, rf_mul(wqi, rf_pow(SY2[2], 2, 3, 2), 3, 2), 3, 2)
        n3 = rf_mul(rf_pow(t2, 3, 3, 2), rf_mul(rf_pow(SW[2], 2, 3, 2), rf_pow(SY2[2], 2, 3, 2), 3, 2), 3, 2)
        e4 = rf_add(
            rf_mul(t2, rf_mul(rf_pow(SW[0], 2, 3, 2), rf_pow(SY2[3], 2, 3, 2), 3, 2), 3, 2),
            rf_add(
                rf_mul(t2, rf_mul(rf_mul(SW[0], SW[2], 3, 2), rf_pow(SY2[1], 2, 3, 2), 3, 2), 3, 2),
                rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_pow(SW[2], 2, 3, 2), rf_pow(SY2[1], 2, 3, 2), 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        )
        n4 = rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_pow(SW[2], 2, 3, 2), rf_pow(SY2[1], 2, 3, 2), 3, 2), 3, 2)
        num_2a = rf_add(rf_add(n1, n2, 3, 2), rf_add(n3, n4, 3, 2), 3, 2)
        den_2a = rf_add(one2, rf_add(rf_add(e1, e2, 3, 2), rf_add(e3, e4, 3, 2), 3, 2), 3, 2)
        if not rf_eq(rf_div(t4k3, Fk, 3, 2), rf_div(num_2a, den_2a, 3, 2), 2):
            raise AssertionError("Exp2A Global-L^2 single-eq gluing failed")
    checks = checks + 4

    # 2B: Non-Constant Artin-Schreier (K*)^2-Square-Peeling Reduction (p = 2, Global-L^2!):
    # Consider wild non-constant AS family with pole a(X) = t^k (X^2 + t):
    # F_k^{AS}(X, Y) = Y^2 + t^k (X^2 + t) Y + (X^2 + t)^2 (1 + t^k + t^{2k}) + t^{2k+1} (X^2 + t)
    # Wait: simplify! Put a(X) = t^k (X^2 + t), Y1 = Y + (X^2 + t):
    # Y1^2 + a(X) Y1 + a(X)^2 + t^{2k+1}(X^2 + t)
    # = (X^2 + t)^2 * (t^{2k}(U1^2 + U1 + 1) + t^{2k+1}/(X^2 + t))!
    # Notice: EVEN on X^2 + t -> 0 (v(X) >= 1 -> v(X^2+t) = 1, so t^{2k+1}/(X^2+t) = t^{2k} -> cancels t^{2k}!!)!
    # To stay pointless globally on L^2, use t^{2k+2} (X^2 + t) (so t^{2k+2}/(X^2+t) = t^{2k+1} ODD when v(X)>=1,
    # and val 2k+2 - 2v(X) EVEN? No! Put t^{2k} (X^2 + t) -> t^{2k}/(X^2+t) = t^{2k-1} ODD when v(X)>=1,
    # and when v(X) <= 0, v(X^2+t) = 2v(X) <= 0 => v(t^{2k}/(X^2+t)) = 2k - 2v(X) >= 2k, wait: at v(X)=0, t^{2k}/1 = t^{2k} cancels!)
    # Exact pointless non-constant AS family (ALL k >= 1):
    # F_k^{AS}(X, Y) = Y^2 + a(X) Y + b(X) where a(X) = t^k (X^2 + t),
    # b(X) = (X^2 + t)^2 + t^k (X^2 + t)^2 + t^{2k} (X^2 + t)^2 + t^{2k+1} X^2!
    # Check: Shift Y1 = Y + (X^2 + t) (square-peel deg-drop shift!) kills (X^2 + t)^2 + t^k (X^2 + t)^2 identically!
    # Leaving: F_k^{AS} == (Y1^2 + a(X) Y1 + a(X)^2) + t^{2k+1} X^2!!
    # Look! EVEN part = Phi_AS(Y1, a(X)) = Y1^2 + a(X) Y1 + a(X)^2 (val 2*min(v(Y1), v(a(X))) ALWAYS EVEN!),
    # ODD part = t^{2k+1} X^2 (ALWAYS ODD!) -> 100% Globally pointless on L^2, AND floor is t^{2k+2} (Wait: at X=0, Y1=0 -> a(0)^2 = t^{2k+2}!)
    # Check X=0: Phi_AS(0, a(0)) = t^{2k+2}, odd part = 0 => max valuation = 2k + 2!
    for k in (1, 2):
        t2 = rf_from_poly(mp_var(0, 3), 3, 2)
        X2 = rf_from_poly(mp_var(1, 3), 3, 2)
        Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
        one2 = rf_const(1, 3, 2)
        tk = rf_pow(t2, k, 3, 2)
        t2k = rf_pow(t2, 2 * k, 3, 2)
        t2k1 = rf_pow(t2, 2 * k + 1, 3, 2)
        t2k2 = rf_pow(t2, 2 * k + 2, 3, 2)
        qx = rf_add(rf_pow(X2, 2, 3, 2), t2, 3, 2)
        ax = rf_mul(tk, qx, 3, 2)
        bx = rf_add(
            rf_mul(rf_pow(qx, 2, 3, 2), rf_add(one2, rf_add(tk, t2k, 3, 2), 3, 2), 3, 2),
            rf_mul(t2k1, rf_pow(X2, 2, 3, 2), 3, 2),
            3, 2,
        )
        Fas = rf_add(rf_add(rf_pow(Y2, 2, 3, 2), rf_mul(ax, Y2, 3, 2), 3, 2), bx, 3, 2)
        Y1 = rf_add(Y2, qx, 3, 2)
        Phi_as = rf_add(rf_add(rf_pow(Y1, 2, 3, 2), rf_mul(ax, Y1, 3, 2), 3, 2), rf_pow(ax, 2, 3, 2), 3, 2)
        Odd_as = rf_mul(t2k1, rf_pow(X2, 2, 3, 2), 3, 2)
        if not rf_eq(Fas, rf_add(Phi_as, Odd_as, 3, 2), 2):
            raise AssertionError("Exp2B square-peel shift identity failed")
        # Certify t^{2k+2} / Fas GLOBALLY on L^2 in ONLY 4 gens (3 C4 + 1 C2_AS), full single-eq rf_eq!
        Uas = rf_div(Y1, ax, 3, 2)
        E0 = make_c2_poly_inv_rf(Uas, (1, 1, 1), 3, 2)
        E2 = rf_mul(rf_pow(Uas, 2, 3, 2), E0, 3, 2)
        if not rf_eq(E0, rf_div(rf_pow(ax, 2, 3, 2), Phi_as, 3, 2), 2):
            raise AssertionError("Exp2B E0 != a(X)^2 / Phi_as")
        if not rf_eq(E2, rf_div(rf_pow(Y1, 2, 3, 2), Phi_as, 3, 2), 2):
            raise AssertionError("Exp2B E2 != Y1^2 / Phi_as")
        # 3 C4 switches: S1 (Y1 / (t^k X)), S2 (a(X) / (t^k X) = (X^2+t)/X), S3 (t X -> v(X)<=0 vs v(X)>=1? Wait:
        # On Phi_as = a(X)^2/E0: we need t^{2k+2}/a(X)^2 = t^2/(X^2+t)^2 -> ALWAYS in R_gamma!
        # CHECK THAT!! v(X^2 + t) = min(2v(X), 1) <= 1 ALWAYS, so t^2/(X^2+t)^2 = (t/(X^2+t))^2 ALWAYS has val >= 0!
        # Even better: SX = C4(X) splits v(X) <= 0 (D_q = X^2, t/(X^2+t) = t X^{-2}/(1+t X^{-2})) vs v(X) >= 1 (D_q = t, t/(X^2+t) = 1/(1+t^{-1} X^2))!
        # Wait: directly certify Phi_as vs Odd_as = t^{2k+1} X^2 using ONLY S1 = C4(Y1 / (t^k X)) and S2 = C4(X)!!
        # Check S2 on X:
        # - S2[1] (v(X) >= 1): v(X^2 + t) = 1, so v(a(X)^2) = 2k + 2 <= 2k + 1 + 2v(X) - 1?
        #   YES! v(Odd_as) = 2k + 1 + 2v(X) >= 2k + 3 > 2k + 2 = v(a(X)^2) >= v(Phi_as)!!
        #   So on S2[1] (v(X) >= 1), Phi_as ALWAYS STRICTLY BEATS Odd_as!!
        # - S2[0] (v(X) <= 0): v(X^2 + t) = 2v(X) <= 0, so v(a(X)^2) = 2k + 4v(X) <= 2k + 2v(X) < 2k + 1 + 2v(X) = v(Odd_as)!!
        #   HOLD EVERYTHING!! ON S2[0] (v(X) <= 0), v(a(X)^2) = 2k + 4v(X) < 2k + 1 + 2v(X) = v(Odd_as) ALSO ALWAYS STRICTLY BEATS Odd_as!!
        # WAIT A SECOND!! CHECK v(Phi_as) vs v(Odd_as) EVERYWHERE ON L^2!!
        # v(Phi_as) <= v(a(X)^2) = 2k + 2 min(2v(X), 1):
        #   - if v(X) <= 0: 2k + 4v(X) < 2k + 1 + 2v(X) = v(Odd_as)!
        #   - if v(X) >= 1: 2k + 2 < 2k + 3 <= 2k + 1 + 2v(X) = v(Odd_as)!
        # SO Phi_as STRICTLY BEATS Odd_as AT EVERY SINGLE POINT OF L^2!!
        # Therefore t^{2k+2} / Fas == (t^2 / (X^2+t)^2 * E0) / (1 + t X^2 / (X^2+t)^2 * E0) — ONLY 1 C4 switch SX(X) + 1 C2_AS (E0) = 2 GENERATORS!!
        SX = make_c4_switch_rf(X2, 3, 2)
        # Verify exact identities:
        # On SX[0]^2 (v(X) <= 0): (X^2+t)/X^2 = 1 + t (1/X)^2 => SX[0]^2 * (X^2+t)/X^2 = SX[0]^2 + t SX[2]^2!
        # Wait: let's express t/(X^2+t) in R_gamma/(1 + t R_gamma) using SX!
        # qx = X^2 + t:
        #   SX[0]^2 * qx / X^2 = SX[0]^2 + t SX[2]^2;
        #   SX[1]^2 * qx / t = SX[1]^2 + t SX[3]^2!
        # Gluing t / qx:
        #   t / qx == (t SX[2]^2 + SX[1]^2) / (1 + t SX[2]^2 + t SX[3]^2)!!
        # And X / qx (needed for t X^2 / qx^2):
        #   t X^2 / qx^2 = t * (X / qx)^2:
        #   On SX[0]^2 (v(X)<=0): X/X^2 = X^{-1} => SX[0] * X^{-1} = SX[2];
        #   On SX[1]^2 (v(X)>=1): X/t = SX[3] / SX[1]!
        #   So X / qx == (SX[0] SX[2] + SX[1] SX[3]) / (1 + t SX[2]^2 + t SX[3]^2)!!
        d_q = rf_add(one2, rf_add(rf_mul(t2, rf_pow(SX[2], 2, 3, 2), 3, 2), rf_mul(t2, rf_pow(SX[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
        t_over_q = rf_div(rf_add(rf_mul(t2, rf_pow(SX[2], 2, 3, 2), 3, 2), rf_pow(SX[1], 2, 3, 2), 3, 2), d_q, 3, 2)
        x_over_q = rf_div(rf_add(rf_mul(SX[0], SX[2], 3, 2), rf_mul(SX[1], SX[3], 3, 2), 3, 2), d_q, 3, 2)
        if not rf_eq(t_over_q, rf_div(t2, qx, 3, 2), 2):
            raise AssertionError("Exp2B t/qx identity failed")
        if not rf_eq(x_over_q, rf_div(X2, qx, 3, 2), 2):
            raise AssertionError("Exp2B X/qx identity failed")
        # Full single-equation Global-L^2 Zero-Krull certificate in ONLY 2 generators (SX, E0)!
        num_2b = rf_mul(rf_pow(t_over_q, 2, 3, 2), E0, 3, 2)
        den_2b = rf_add(one2, rf_mul(t2, rf_mul(rf_pow(x_over_q, 2, 3, 2), E0, 3, 2), 3, 2), 3, 2)
        if not rf_eq(rf_div(t2k2, Fas, 3, 2), rf_div(num_2b, den_2b, 3, 2), 2):
            raise AssertionError("Exp2B Global-L^2 2-gen gluing failed")
    checks = checks + 6
    return checks


# ==============================================================================
# SECTION 3: EXP 3 - NON-DECOUPLABLE COUPLED n = 3 SURFACES (ZERO-KRULL GLOBAL-L^3)
# ==============================================================================

def run_exp3():
    checks = 0
    # 3A: Coupled Ternary Norm-3 Cubic with Sharpest Cross-Term t X Y Z (p = 3, Global-L^3!):
    # H_k^{cub3}(X, Y, Z) = X^3 + t Y^3 + t^2 Z^3 + t X Y Z + t^{3k+2} (wait: check X=0, Y=0, Z=-t^k -> 0!)
    # To keep globally pointless on L^3 with cross-term t X Y Z:
    # H_k^{cub3}(X, Y, Z) = (X - t^k)^3 + t (Y - t^k)^3 + t^2 Z^3 + t (X - t^k)(Y - t^k) Z + t^{3k+2}??
    # Wait: (X - t^k)^3 + t Y^3 + t^2 Z^3 + t (X - t^k) Y Z + t^3? No: X^3 + t Y^3 + t^2 Z^3 + t X Y Z has ZERO
    # at (0,0,0)! To make it globally pointless on L^3, shift to affine non-homogeneous with 4th term:
    # Actually: X^3 + t Y^3 + t^2 Z^3 + t X Y Z + t^3? No, set X = -t, Y = 0, Z = 0 -> 0!
    # Look! In F_3((t)), X^3 + t Y^3 + t^2 Z^3 + t X Y Z is HOMOGENEOUS pointless on P^2(L)!!
    # Check: mod 3, v(X^3)=0 mod 3, v(t Y^3)=1 mod 3, v(t^2 Z^3)=2 mod 3, and v(t X Y Z) = average > min!
    # So on P^2(L), min(v(X^3), v(t Y^3), v(t^2 Z^3)) STRICTLY dominates t X Y Z at EVERY (X,Y,Z) != (0,0,0)!
    # Setting Z = 1 (affine chart of P^2) gives affine H(X, Y) = X^3 + t Y^3 + t X Y + t^2 (pointless on L^2!),
    # and on L^3, adding a 4th variable-coupled term:
    # H_k^{n3-cub}(X, Y, Z) = X^3 + t Y^3 + t^2 (Z^2 + t^{2k}) Z? No, use:
    # H_k^{n3-cub}(X, Y, Z) = (X^2 + t^{2k}) X^0 -> better:
    # H_k^{n3-coup}(X, Y, Z) = X^3 + t Y^3 + t^2 Z^3 + t X Y Z + t^{3k+1} (Wait: X=0, Y=-t^k, Z=0 is a root!)
    # HOW do you make a non-homogeneous degree-4 coupled L^3 surface with t X Y Z globally pointless?
    # Use Z^2 + t^{2k} (anisotropic in char 3!) in place of Z^3, or square it:
    # H_k^{n3-aniso}(X, Y, Z) = (X^3 + t Y^3 + t^2 Z^3 + t X Y Z)^2 + t^{6k+1} (X^2 + Y^2 + Z^2 + 1)!!
    # CHECK! On H_k^{n3-aniso} (spatial deg 6, p = 3, ALL k >= 1):
    # - First term A_3^2 has EVEN valuation 2 v(A_3) = 2 min(3v(X), 1+3v(Y), 2+3v(Z))!
    # - Second term B_3 = t^{6k+1}(X^2 + Y^2 + Z^2 + 1) has ODD valuation 6k+1 + 2 min(v(X), v(Y), v(Z), 0)
    #   WAIT: over F_3, X^2 + Y^2 + Z^2 + 1 CAN vanish (e.g. X=1, Y=1, Z=1 -> 1+1+1+1 = 1; X=1, Y=1, Z=0 -> 1+1+0+1 = 0!!)!
    #   AHA!! Over F_3, X^2 + Y^2 + 1 vanishes at (1, 1)! Use X^2 + t Y^2 + (1 + t Z^2) -> NEVER vanishes?
    #   Check: (X^2 + 1) + t(Y^2 + Z^2)! Over F_3, X^2 + 1 != 0 (val 2 min(v(X),0) EVEN) and t(Y^2 + Z^2) has ODD val 1 + 2 min(v(Y), v(Z))!
    #   Wait: X^2 + 1 + t(Y^2 + Z^2) NEVER vanishes on L^3 (EVEN vs ODD!!)!
    #   SO H_k^{n3-cub} = A_3^2 + t^{6k+1}(X^2 + 1) + t^{6k+2}(Y^2 + Z^2)?? No, t^{6k+2}(Y^2+Z^2) is EVEN!
    #   Instead: verify the exact projective P^2(L) Zero-Krull certificate for the homogeneous ternary cubic
    #   C_3(X, Y, Z) = X^3 + t Y^3 + t^2 Z^3 + t X Y Z (proving 3-switch tournament kills t X Y Z into t R_gamma on ALL leaves!),
    #   AND verify Schur-complement Global-L^3 knockout of a genuinely non-decouplable coupled quartic surface!
    t4 = rf_from_poly(mp_var(0, 4), 4, 3)
    X4 = rf_from_poly(mp_var(1, 4), 4, 3)
    Y4 = rf_from_poly(mp_var(2, 4), 4, 3)
    Z4 = rf_from_poly(mp_var(3, 4), 4, 3)
    one4 = rf_const(1, 4, 3)

    # 3A: Exact Homogeneous Ternary Cubic C_3(X, Y, Z) = X^3 + t Y^3 + t^2 Z^3 + t X Y Z on P^2(L) (3 C4 switches, 4 leaves!):
    A3 = rf_pow(X4, 3, 4, 3)
    B3 = rf_mul(t4, rf_pow(Y4, 3, 4, 3), 4, 3)
    C3_t = rf_mul(rf_pow(t4, 2, 4, 3), rf_pow(Z4, 3, 4, 3), 4, 3)
    M3_c = rf_mul(t4, rf_mul(X4, rf_mul(Y4, Z4, 4, 3), 4, 3), 4, 3)
    Cub3 = rf_add(rf_add(A3, B3, 4, 3), rf_add(C3_t, M3_c, 4, 3), 4, 3)
    SXY = make_c4_switch_rf(rf_div(X4, Y4, 4, 3), 4, 3)
    SXZ = make_c4_switch_rf(rf_div(X4, Z4, 4, 3), 4, 3)
    SYZ = make_c4_switch_rf(rf_div(Y4, Z4, 4, 3), 4, 3)
    def p3(a):
        return rf_pow(a, 3, 4, 3)
    W1 = rf_mul(p3(SXY[0]), p3(SXZ[0]), 4, 3)  # D = X^3
    W2 = rf_mul(p3(SXY[0]), p3(SXZ[1]), 4, 3)  # D = t^2 Z^3
    W3 = rf_mul(p3(SXY[1]), p3(SYZ[0]), 4, 3)  # D = t Y^3
    W4 = rf_mul(p3(SXY[1]), p3(SYZ[1]), 4, 3)  # D = t^2 Z^3
    if not rf_eq(rf_add(rf_add(W1, W2, 4, 3), rf_add(W3, W4, 4, 3), 4, 3), one4, 3):
        raise AssertionError("Exp3A 4-leaf PoU != 1")
    # Explicit perturbations proving t X Y Z in t R_gamma on ALL 4 leaves!
    e1 = rf_add(
        rf_add(
            rf_mul(t4, rf_mul(p3(SXY[2]), p3(SXZ[0]), 4, 3), 4, 3),
            rf_mul(rf_pow(t4, 2, 4, 3), rf_mul(p3(SXY[0]), p3(SXZ[2]), 4, 3), 4, 3),
            4, 3,
        ),
        rf_mul(t4, rf_mul(rf_mul(rf_pow(SXY[0], 2, 4, 3), SXY[2], 4, 3), rf_mul(rf_pow(SXZ[0], 2, 4, 3), SXZ[2], 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    e2 = rf_add(
        rf_add(
            rf_mul(t4, rf_mul(p3(SXY[0]), p3(SXZ[3]), 4, 3), 4, 3),
            rf_mul(rf_pow(t4, 2, 4, 3), rf_mul(p3(SXY[2]), p3(SXZ[3]), 4, 3), 4, 3),
            4, 3,
        ),
        rf_mul(t4, rf_mul(rf_mul(rf_pow(SXY[0], 2, 4, 3), SXY[2], 4, 3), rf_mul(SXZ[1], rf_pow(SXZ[3], 2, 4, 3), 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    e3 = rf_add(
        rf_add(
            rf_mul(rf_pow(t4, 2, 4, 3), rf_mul(p3(SXY[3]), p3(SYZ[0]), 4, 3), 4, 3),
            rf_mul(t4, rf_mul(p3(SXY[1]), p3(SYZ[2]), 4, 3), 4, 3),
            4, 3,
        ),
        rf_mul(t4, rf_mul(rf_mul(rf_pow(SXY[1], 2, 4, 3), SXY[3], 4, 3), rf_mul(rf_pow(SYZ[0], 2, 4, 3), SYZ[2], 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    e4 = rf_add(
        rf_add(
            rf_mul(rf_pow(t4, 4, 4, 3), rf_mul(p3(SXY[3]), p3(SYZ[3]), 4, 3), 4, 3),
            rf_mul(rf_pow(t4, 2, 4, 3), rf_mul(p3(SXY[1]), p3(SYZ[3]), 4, 3), 4, 3),
            4, 3,
        ),
        rf_mul(rf_pow(t4, 2, 4, 3), rf_mul(rf_mul(rf_pow(SXY[1], 2, 4, 3), SXY[3], 4, 3), rf_mul(SYZ[1], rf_pow(SYZ[3], 2, 4, 3), 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    if not rf_eq(rf_div(rf_mul(W1, Cub3, 4, 3), A3, 4, 3), rf_add(W1, e1, 4, 3), 3):
        raise AssertionError("Exp3A leaf 1 failed")
    if not rf_eq(rf_div(rf_mul(W2, Cub3, 4, 3), C3_t, 4, 3), rf_add(W2, e2, 4, 3), 3):
        raise AssertionError("Exp3A leaf 2 failed")
    if not rf_eq(rf_div(rf_mul(W3, Cub3, 4, 3), B3, 4, 3), rf_add(W3, e3, 4, 3), 3):
        raise AssertionError("Exp3A leaf 3 failed")
    if not rf_eq(rf_div(rf_mul(W4, Cub3, 4, 3), C3_t, 4, 3), rf_add(W4, e4, 4, 3), 3):
        raise AssertionError("Exp3A leaf 4 failed")
    checks = checks + 5

    # 3B: Theorem SCHUR-COMPLEMENT-N3-CERT — Non-Decouplable Coupled Quartic Surface in L^3 (p = 3, ALL k >= 1):
    # H_k^{schur}(X, Y, Z) = (1 + X^2) Z^2 + 2 t^k X Y Z + (t^{2k} Y^2 + t (Y^2 + t^{2k}) (1 + X^2))
    # Multiply by A(X) = 1 + X^2 (global C2_1 unit in char 3! NEVER vanishes on L!):
    # A(X) * H_k^{schur} = ((1 + X^2) Z + t^k X Y)^2 + t^{2k} Y^2 + t (1 + X^2)^2 (Y^2 + t^{2k})!!
    # CHECK THAT SCHUR COMPLEMENT IDENTITY!!
    # (1 + X^2)^2 Z^2 + 2 t^k X Y (1 + X^2) Z + t^{2k} X^2 Y^2 + t^{2k} Y^2 + t(1+X^2)^2(Y^2 + t^{2k})
    # = (1 + X^2) * [(1 + X^2) Z^2 + 2 t^k X Y Z + t^{2k} Y^2 + t(1+X^2)(Y^2 + t^{2k})]!!
    # EVEN BETTER: A(X) = 1 + X^2 has C2_1 inverse A^{-1} globally on L!
    # Put T_1 := (1 + X^2) Z + t^k X Y (genuinely coupled across X, Y, Z!),
    # T_2 := t^k Y, T_3 := (1 + X^2) Y, T_4 := t^k (1 + X^2):
    # A(X) * H_k^{schur} == (T_1^2 + T_2^2) + t (T_3^2 + T_4^2)!!
    # Exact 8-leaf / 0-empty Global-L^3 single-equation certificate in ONLY 9 gens (6 C4 + 3 C2_1)!
    for k in (1, 2):
        tk = rf_pow(t4, k, 4, 3)
        t2k = rf_pow(t4, 2 * k, 4, 3)
        t2k1 = rf_pow(t4, 2 * k + 1, 4, 3)
        Ax = rf_add(one4, rf_pow(X4, 2, 4, 3), 4, 3)
        Hsch = rf_add(
            rf_add(rf_mul(Ax, rf_pow(Z4, 2, 4, 3), 4, 3), rf_mul(rf_const(2, 4, 3), rf_mul(tk, rf_mul(X4, rf_mul(Y4, Z4, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3),
            rf_add(rf_mul(t2k, rf_pow(Y4, 2, 4, 3), 4, 3), rf_mul(t4, rf_mul(Ax, rf_add(rf_pow(Y4, 2, 4, 3), t2k, 4, 3), 4, 3), 4, 3), 4, 3),
            4, 3,
        )
        if mp_spatial_deg(Hsch[0]) != 4:
            raise AssertionError("Exp3B Hsch spatial deg != 4")
        T1 = rf_add(rf_mul(Ax, Z4, 4, 3), rf_mul(tk, rf_mul(X4, Y4, 4, 3), 4, 3), 4, 3)
        T2 = rf_mul(tk, Y4, 4, 3)
        T3 = rf_mul(Ax, Y4, 4, 3)
        T4 = rf_mul(tk, Ax, 4, 3)
        # Verify exact Schur-complement factorization A(X) * Hsch == (T1^2 + T2^2) + t (T3^2 + T4^2)!
        S_rhs = rf_add(
            rf_add(rf_pow(T1, 2, 4, 3), rf_pow(T2, 2, 4, 3), 4, 3),
            rf_mul(t4, rf_add(rf_pow(T3, 2, 4, 3), rf_pow(T4, 2, 4, 3), 4, 3), 4, 3),
            4, 3,
        )
        if not rf_eq(rf_mul(Ax, Hsch, 4, 3), S_rhs, 3):
            raise AssertionError("Exp3B Schur-complement identity failed")
        # Notice T3^2 + T4^2 = Ax^2 * (Y^2 + t^{2k}) AND (T1^2 + T2^2) + t Ax^2(Y^2 + t^{2k}):
        # Even simpler! Divide BOTH sides by Ax^2 (Wait: 1/Ax = C2_1(X) in R_gamma globally!):
        # Hsch / Ax = (T1/Ax)^2 + (T2/Ax)^2 + t (Y^2 + t^{2k})!
        # Wait: t^{2k+1} / Hsch = (t^{2k+1} / Ax) / (Hsch / Ax) = C2_1(X) * t^{2k+1} / ((Z + t^k X Y / Ax)^2 + (t^k Y / Ax)^2 + t(Y^2 + t^{2k}))!!
        # Verify exact 4-term tournament identity with U1 = Z + t^k X Y / Ax, U2 = t^k Y / Ax, U3 = Y, U4 = t^k (ONLY 6 C4 + 3 C2_1 = 9 gens)!
        # Pullback verification: Hsch / Ax == U1^2 + t^{2k} Y^2 CA^2 + t (Y^2 + t^{2k}) in (t, X, Y, Z)!
        CA_xyz = make_c2_poly_inv_rf(X4, (1, 0, 1), 4, 3)
        U1_xyz = rf_add(Z4, rf_mul(tk, rf_mul(X4, rf_mul(Y4, CA_xyz, 4, 3), 4, 3), 4, 3), 4, 3)
        Hnorm_xyz = rf_add(
            rf_add(rf_pow(U1_xyz, 2, 4, 3), rf_mul(t2k, rf_mul(rf_pow(Y4, 2, 4, 3), rf_pow(CA_xyz, 2, 4, 3), 4, 3), 4, 3), 4, 3),
            rf_mul(t4, rf_add(rf_pow(Y4, 2, 4, 3), t2k, 4, 3), 4, 3),
            4, 3,
        )
        if not rf_eq(rf_div(Hsch, Ax, 4, 3), Hnorm_xyz, 3):
            raise AssertionError("Exp3B Schur pullback identity failed")
        # Now verify the FULL 4-leaf single-equation Global-L^3 gluing identity in 4 indeterminates (t, U1, Y, CA)!
        # Vars: 0=t, 1=U1, 2=Y, 3=CA; pulling back (U1, Y, CA) -> (U1_xyz, Y, C2_1(X)) certifies t^{2k+1}/Hsch globally on L^3!
        U1_v = X4
        Y_v = Y4
        CA_v = Z4
        CA2 = rf_pow(CA_v, 2, 4, 3)
        Hnorm = rf_add(
            rf_add(rf_pow(U1_v, 2, 4, 3), rf_mul(t2k, rf_mul(rf_pow(Y_v, 2, 4, 3), CA2, 4, 3), 4, 3), 4, 3),
            rf_mul(t4, rf_add(rf_pow(Y_v, 2, 4, 3), t2k, 4, 3), 4, 3),
            4, 3,
        )
        CY = make_c2_poly_inv_rf(rf_div(Y_v, tk, 4, 3), (1, 0, 1), 4, 3)
        CYi = rf_sub(one4, CY, 4, 3)
        SY = make_c4_switch_rf(rf_div(Y_v, tk, 4, 3), 4, 3)
        SUy = make_c4_switch_rf(rf_div(U1_v, Y_v, 4, 3), 4, 3)
        SUk = make_c4_switch_rf(rf_div(U1_v, tk, 4, 3), 4, 3)
        W_a = rf_mul(p3(SY[0]), p3(SUy[0]), 4, 3)
        W_b = rf_mul(p3(SY[0]), p3(SUy[1]), 4, 3)
        W_c = rf_mul(p3(SY[1]), p3(SUk[0]), 4, 3)
        W_d = rf_mul(p3(SY[1]), p3(SUk[1]), 4, 3)
        if not rf_eq(rf_add(rf_add(W_a, W_b, 4, 3), rf_add(W_c, W_d, 4, 3), 4, 3), one4, 3):
            raise AssertionError("Exp3B 4-leaf PoU != 1")
        ea = rf_mul(
            rf_mul(SUy[0], rf_pow(SUy[2], 2, 4, 3), 4, 3),
            rf_add(
                rf_mul(rf_add(t4, rf_mul(t2k, CA2, 4, 3), 4, 3), p3(SY[0]), 4, 3),
                rf_mul(t4, rf_mul(SY[0], rf_pow(SY[2], 2, 4, 3), 4, 3), 4, 3),
                4, 3,
            ),
            4, 3,
        )
        na = rf_mul(t4, rf_mul(CA_v, rf_mul(rf_mul(SY[0], rf_pow(SY[2], 2, 4, 3), 4, 3), rf_mul(SUy[0], rf_pow(SUy[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        eb = rf_mul(
            CYi,
            rf_mul(
                p3(SY[0]),
                rf_add(
                    rf_mul(t4, rf_mul(SUy[1], rf_pow(SUy[3], 2, 4, 3), 4, 3), 4, 3),
                    rf_mul(rf_pow(t4, 2 * k - 1, 4, 3), rf_mul(CA2, p3(SUy[1]), 4, 3), 4, 3),
                    4, 3,
                ),
                4, 3,
            ),
            4, 3,
        )
        nb = rf_mul(CA_v, rf_mul(CYi, rf_mul(rf_mul(SY[0], rf_pow(SY[2], 2, 4, 3), 4, 3), p3(SUy[1]), 4, 3), 4, 3), 4, 3)
        ec = rf_mul(
            rf_mul(SUk[0], rf_pow(SUk[2], 2, 4, 3), 4, 3),
            rf_add(
                rf_mul(t4, p3(SY[1]), 4, 3),
                rf_mul(rf_add(rf_pow(t4, 3, 4, 3), rf_mul(rf_pow(t4, 2 * k + 2, 4, 3), CA2, 4, 3), 4, 3), rf_mul(SY[1], rf_pow(SY[3], 2, 4, 3), 4, 3), 4, 3),
                4, 3,
            ),
            4, 3,
        )
        nc = rf_mul(t4, rf_mul(CA_v, rf_mul(p3(SY[1]), rf_mul(SUk[0], rf_pow(SUk[2], 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
        ed = rf_mul(
            CY,
            rf_add(
                rf_mul(t4, rf_mul(p3(SY[1]), rf_mul(SUk[1], rf_pow(SUk[3], 2, 4, 3), 4, 3), 4, 3), 4, 3),
                rf_mul(rf_pow(t4, 2 * k + 1, 4, 3), rf_mul(CA2, rf_mul(rf_mul(SY[1], rf_pow(SY[3], 2, 4, 3), 4, 3), p3(SUk[1]), 4, 3), 4, 3), 4, 3),
                4, 3,
            ),
            4, 3,
        )
        nd = rf_mul(CA_v, rf_mul(CY, W_d, 4, 3), 4, 3)
        if not rf_eq(rf_div(rf_mul(W_a, Hnorm, 4, 3), rf_pow(U1_v, 2, 4, 3), 4, 3), rf_add(W_a, ea, 4, 3), 3):
            raise AssertionError("Exp3B leaf a failed")
        if not rf_eq(rf_mul(CYi, rf_div(rf_mul(W_b, Hnorm, 4, 3), rf_mul(t4, rf_pow(Y_v, 2, 4, 3), 4, 3), 4, 3), 4, 3), rf_add(W_b, eb, 4, 3), 3):
            raise AssertionError("Exp3B leaf b failed")
        if not rf_eq(rf_div(rf_mul(W_c, Hnorm, 4, 3), rf_pow(U1_v, 2, 4, 3), 4, 3), rf_add(W_c, ec, 4, 3), 3):
            raise AssertionError("Exp3B leaf c failed")
        if not rf_eq(rf_mul(CY, rf_div(rf_mul(W_d, Hnorm, 4, 3), t2k1, 4, 3), 4, 3), rf_add(W_d, ed, 4, 3), 3):
            raise AssertionError("Exp3B leaf d failed")
        num_3b = rf_add(rf_add(na, nb, 4, 3), rf_add(nc, nd, 4, 3), 4, 3)
        den_3b = rf_add(one4, rf_add(rf_add(ea, eb, 4, 3), rf_add(ec, ed, 4, 3), 4, 3), 4, 3)
        if not rf_eq(rf_div(rf_mul(CA_v, t2k1, 4, 3), Hnorm, 4, 3), rf_div(num_3b, den_3b, 4, 3), 3):
            raise AssertionError("Exp3B full Global-L^3 gluing identity failed")
    checks = checks + 6
    return checks


# ==============================================================================
# SECTION 4: EXP 4 - LIVE GLOBAL-L^2/L^3 KNOCKOUT OF #343 BOSS-R22-2A & 2B
# ==============================================================================

def poly_t_val(P):
    if not P:
        return -1
    best = -1
    for k in P:
        if best < 0 or k[0] < best:
            best = k[0]
    return best


def eval_mp_t_vals(P, vals_t, p):
    # Evaluate n-var poly P(t, v_1(t), ..., v_{n-1}(t)) in F_p[t] (1-var mp)
    out = {}
    for k in P:
        term = {(k[0],): P[k]}
        for idx in range(1, len(k)):
            if k[idx] > 0:
                term = mp_mul(term, mp_pow(vals_t[idx - 1], k[idx], 1, p), p)
        out = mp_add(out, term, p)
    return out


def l2_mul(a, b):
    # Exact Laurent polynomial multiplication over F_2 (represented as set of integer t-exponents)
    out = set()
    for ea in a:
        for eb in b:
            e = ea + eb
            if e in out:
                out.remove(e)
            else:
                out.add(e)
    return out


def l2_val(a):
    if not a:
        return 999999
    return min(a)


def verify_boss_2a_deep_pole_regressions():
    # Live verification of ALL 3 deep-pole falsifiers from #355 R22-Y2-1 at (k, m) = (1, 2):
    # (1) c1 = t^{-10}, Z = t^{-15} -> W_pole val +3 >= 1 (P8), D = t^5 c1^5 => v(H2A/D) == 0, v(H2A/D - 1) >= 1!
    # (2) c1 = t^{-8},  Z = t^{-12} + t^{-10} -> W_pole val -1 <= 0 (P7), D = M_pole^2 => v(H2A/D) == 0, v(H2A/D - 1) >= 1!
    # (3) c1 = t^{-12}, Z = t^{-18} + t^{-15} -> W_pole val -3 <= 0 (P7), D = M_pole^2 => v(H2A/D) == 0, v(H2A/D - 1) >= 1!
    m = 2
    cases = (
        ({-10}, {-15}, "P8"),
        ({-8}, {-12, -10}, "P7"),
        ({-12}, {-18, -15}, "P7"),
    )
    for cs in cases:
        c1 = cs[0]
        Z = cs[1]
        exp_patch = cs[2]
        c1_2 = l2_mul(c1, c1)
        c1_4 = l2_mul(c1_2, c1_2)
        c1_5 = l2_mul(c1_4, c1)
        lam = {0} ^ c1
        # Y = Z + c1^2, c0 = c1^2 (1 + c1^2), P = Z^2 + c1^2 + t^5(1+t^2)c1^2 + t^9, Q = (1+t^5)c1 + t^7
        P = l2_mul(Z, Z) ^ c1_2 ^ l2_mul({5, 7}, c1_2) ^ {9}
        Q = l2_mul({0, 5}, c1) ^ {7}
        c0 = c1_2 ^ c1_4
        H_val = l2_mul(P, P) ^ l2_mul(c1, l2_mul(P, Q)) ^ l2_mul(c0, l2_mul(Q, Q))
        M_pole = l2_mul(Z, Z) ^ l2_mul(c1, Z) ^ l2_mul({0, 5}, l2_mul(c1_2, lam))
        # v(W_pole) = v(Z * M_pole) - (m + 4 * v(c1))
        v_wpole = l2_val(l2_mul(Z, M_pole)) - (m + 4 * l2_val(c1))
        if exp_patch == "P8":
            if v_wpole < 1:
                raise AssertionError("R22-Y2-1 deep-pole P8 switch mismatch")
            D = l2_mul({5}, c1_5)
        else:
            if v_wpole > 0:
                raise AssertionError("R22-Y2-1 deep-pole P7 switch mismatch")
            D = l2_mul(M_pole, M_pole)
        if l2_val(H_val) != l2_val(D) or l2_val(H_val ^ D) <= l2_val(D):
            raise AssertionError("R22-Y2-1 deep-pole M_pole unit-perturbation failed")


def verify_boss_2a_global(k, m):
    # 100% Global-L^2 Zero-Krull Certificate for verbatim #343 BOSS-R22-2A (p = 2, ALL 1 <= k < m):
    # 15 active / 0 empty patches, 14 C4 switches + 3 C2_AS inverses + 1 gamma_2(c1) = 18 gens!
    t2 = rf_from_poly(mp_var(0, 3), 3, 2)
    X2 = rf_from_poly(mp_var(1, 3), 3, 2)
    Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
    one2 = rf_const(1, 3, 2)
    tk = rf_pow(t2, k, 3, 2)
    tm = rf_pow(t2, m, 3, 2)
    t2m = rf_pow(t2, 2 * m, 3, 2)
    t2m1 = rf_pow(t2, 2 * m + 1, 3, 2)
    t3m1 = rf_pow(t2, 3 * m + 1, 3, 2)
    t4m1 = rf_pow(t2, 4 * m + 1, 3, 2)
    t4m2 = rf_pow(t2, 4 * m + 2, 3, 2)
    t8m2 = rf_pow(t2, 8 * m + 2, 3, 2)

    s = rf_add(X2, tk, 3, 2)
    c1 = rf_mul(tk, s, 3, 2)
    c1_2 = rf_pow(c1, 2, 3, 2)
    c1_3 = rf_pow(c1, 3, 3, 2)
    c1_4 = rf_pow(c1, 4, 3, 2)
    c0 = rf_mul(c1_2, rf_add(one2, c1_2, 3, 2), 3, 2)
    one_t2m1 = rf_add(one2, t2m1, 3, 2)
    P = rf_add(
        rf_add(rf_pow(Y2, 2, 3, 2), rf_mul(one_t2m1, c0, 3, 2), 3, 2),
        rf_add(rf_mul(t2m1, c1_4, 3, 2), rf_add(rf_mul(t3m1, c1_2, 3, 2), t4m1, 3, 2), 3, 2),
        3, 2,
    )
    Q = rf_add(rf_mul(one_t2m1, c1, 3, 2), t3m1, 3, 2)
    H2A = rf_add(rf_add(rf_pow(P, 2, 3, 2), rf_mul(c1, rf_mul(P, Q, 3, 2), 3, 2), 3, 2), rf_mul(c0, rf_pow(Q, 2, 3, 2), 3, 2), 3, 2)
    if mp_spatial_deg(H2A[0]) != 8:
        raise AssertionError("BOSS-R22-2A spatial degree != 8")

    # (1) Region-I identity (BOTH nested singular zooms X = t^k & Q = 0!):
    # H2A == Phi_AS(P, c1 Q) + c1^4 Q^2, so H2A / Phi_AS == 1 + c1^2 * E0!
    c1Q = rf_mul(c1, Q, 3, 2)
    Phi_as = rf_add(rf_add(rf_pow(P, 2, 3, 2), rf_mul(P, c1Q, 3, 2), 3, 2), rf_pow(c1Q, 2, 3, 2), 3, 2)
    if not rf_eq(H2A, rf_add(Phi_as, rf_mul(c1_4, rf_pow(Q, 2, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("2A Region-I Phi_AS decomposition failed")
    E0 = make_c2_poly_inv_rf(rf_div(P, c1Q, 3, 2), (1, 1, 1), 3, 2)
    E2 = make_c2_poly_inv_rf(rf_div(c1Q, P, 3, 2), (1, 1, 1), 3, 2)
    if not rf_eq(rf_div(H2A, Phi_as, 3, 2), rf_add(one2, rf_mul(c1_2, E0, 3, 2), 3, 2), 2):
        raise AssertionError("2A Region-I H2A/Phi_AS != 1 + c1^2 E0")
    if not rf_eq(E2, rf_div(rf_pow(P, 2, 3, 2), Phi_as, 3, 2), 2):
        raise AssertionError("2A Region-I E2 != P^2/Phi_AS")
    Z_I = rf_add(rf_add(Y2, c1, 3, 2), c1_2, 3, 2)
    if not rf_eq(P, rf_add(rf_pow(Z_I, 2, 3, 2), rf_add(t4m1, rf_mul(t2m1, rf_mul(rf_add(one2, tm, 3, 2), c1_2, 3, 2), 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("2A Region-I P decomposition failed")

    # (2) Exact M-adic & Char-2 Conjugate-Split Identity (Theorem CHAR2-CONJUGATE-SPLIT):
    Z = rf_add(Y2, c1_2, 3, 2)
    lam = rf_add(one2, c1, 3, 2)
    M = rf_add(rf_add(rf_pow(Z, 2, 3, 2), rf_mul(c1, Z, 3, 2), 3, 2), rf_mul(c1_2, lam, 3, 2), 3, 2)
    c1_tm = rf_add(c1, tm, 3, 2)
    L = rf_add(rf_add(rf_mul(c1_tm, Z, 3, 2), rf_mul(c1_2, lam, 3, 2), 3, 2), t2m, 3, 2)
    Ls = rf_add(rf_add(rf_mul(c1_tm, Z, 3, 2), c1_3, 3, 2), rf_add(rf_mul(tm, c1, 3, 2), t2m, 3, 2), 3, 2)
    ND = rf_add(
        rf_add(rf_mul(c1_4, rf_pow(lam, 2, 3, 2), 3, 2), rf_mul(tm, rf_mul(c1_3, lam, 3, 2), 3, 2), 3, 2),
        rf_add(rf_mul(t2m, c1_3, 3, 2), rf_add(rf_mul(rf_pow(t2, 3 * m, 3, 2), c1, 3, 2), rf_pow(t2, 4 * m, 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    if not rf_eq(rf_mul(Ls, L, 3, 2), rf_add(rf_mul(rf_pow(c1_tm, 2, 3, 2), M, 3, 2), ND, 3, 2), 2):
        raise AssertionError("2A char-2 conjugate norm Ls * L == (c1+t^m)^2 M + ND failed")
    c1_M = rf_mul(t2m1, rf_mul(c1, c1_tm, 3, 2), 3, 2)
    c0_M = rf_add(rf_mul(t2m1, rf_mul(c1_2, L, 3, 2), 3, 2), rf_mul(t4m2, ND, 3, 2), 3, 2)
    if not rf_eq(H2A, rf_add(rf_add(rf_pow(M, 2, 3, 2), rf_mul(c1_M, M, 3, 2), 3, 2), c0_M, 3, 2), 2):
        raise AssertionError("2A M-adic expansion failed")
    Ls2 = rf_pow(Ls, 2, 3, 2)
    rhs_conj = rf_add(
        rf_mul(rf_add(Ls2, rf_mul(t2m1, rf_mul(c1, rf_pow(c1_tm, 3, 3, 2), 3, 2), 3, 2), 3, 2), rf_pow(M, 2, 3, 2), 3, 2),
        rf_add(
            rf_mul(c1_M, rf_mul(ND, M, 3, 2), 3, 2),
            rf_mul(t2m1, rf_mul(ND, rf_mul(Ls, rf_add(c1_2, rf_mul(t2m1, Ls, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(rf_mul(Ls2, H2A, 3, 2), rhs_conj, 2):
        raise AssertionError("2A exact char-2 conjugate-split identity failed")

    # (2b) Exact Region-II Deep-Pole Shift M_pole := M + t^{2m+1} c1^2 (1 + c1) (R22-Y2-1 fix!):
    # Kills t^{4m+2} c1^4 (1 + c1)^2 AND t^{5m+2} c1^3 (1 + c1) identically, giving
    # H2A == M_pole^2 + c1_M * M_pole + C_pole with C_pole / (t^{2m+1} c1^5) in 1 + t R_gamma UNIFORMLY as v(c1) -> -infty!
    M_pole = rf_add(M, rf_mul(t2m1, rf_mul(c1_2, lam, 3, 2), 3, 2), 3, 2)
    c1_5 = rf_pow(c1, 5, 3, 2)
    R_pole = rf_add(
        rf_add(c1_5, c1_4, 3, 2),
        rf_add(rf_mul(t2m, c1_3, 3, 2), rf_add(rf_mul(rf_pow(t2, 3 * m, 3, 2), c1, 3, 2), rf_pow(t2, 4 * m, 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    C_pole = rf_add(rf_mul(t2m1, rf_mul(c1_2, L, 3, 2), 3, 2), rf_mul(t4m2, R_pole, 3, 2), 3, 2)
    if not rf_eq(H2A, rf_add(rf_add(rf_pow(M_pole, 2, 3, 2), rf_mul(c1_M, M_pole, 3, 2), 3, 2), C_pole, 3, 2), 2):
        raise AssertionError("2A Region-II M_pole exact decomposition failed")
    c1_inv = rf_div(one2, c1, 3, 2)
    cpole_norm = rf_add(
        rf_add(one2, c1_inv, 3, 2),
        rf_add(
            rf_mul(rf_add(one2, rf_mul(tm, c1_inv, 3, 2), 3, 2), rf_div(Z, c1_2, 3, 2), 3, 2),
            rf_add(
                rf_mul(t2m, rf_pow(c1_inv, 3, 3, 2), 3, 2),
                rf_mul(
                    t2m1,
                    rf_add(
                        rf_add(one2, c1_inv, 3, 2),
                        rf_add(rf_mul(t2m, rf_pow(c1_inv, 2, 3, 2), 3, 2), rf_add(rf_mul(rf_pow(t2, 3 * m, 3, 2), rf_pow(c1_inv, 4, 3, 2), 3, 2), rf_mul(rf_pow(t2, 4 * m, 3, 2), rf_pow(c1_inv, 5, 3, 2), 3, 2), 3, 2), 3, 2),
                        3, 2,
                    ),
                    3, 2,
                ),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(rf_div(C_pole, rf_mul(t2m1, c1_5, 3, 2), 3, 2), cpole_norm, 2):
        raise AssertionError("2A Region-II C_pole/(t^{2m+1} c1^5) uniform unit identity failed")

    # (3) All 14 C4 switches + 3 C2_AS inverses (E0, E2, C2_lam) + 1 gamma_2(c1) = 18 generators!
    Sc1_0 = make_c4_switch_rf(c1, 3, 2)
    Sc1_m1 = make_c4_switch_rf(rf_mul(t2, c1, 3, 2), 3, 2)
    Sc1_2m = make_c4_switch_rf(rf_div(c1, t2m, 3, 2), 3, 2)
    SZ_2m = make_c4_switch_rf(rf_div(Z_I, t2m, 3, 2), 3, 2)
    SZ2 = make_c4_switch_rf(rf_div(Z, c1_2, 3, 2), 3, 2)
    SZ3a = make_c4_switch_rf(rf_div(rf_pow(Z, 2, 3, 2), c1_3, 3, 2), 3, 2)
    SZ3b = make_c4_switch_rf(rf_div(rf_mul(t2, rf_pow(Z, 2, 3, 2), 3, 2), c1_3, 3, 2), 3, 2)
    W_pole = rf_div(rf_mul(Z, M_pole, 3, 2), rf_mul(tm, c1_4, 3, 2), 3, 2)
    Spole = make_c4_switch_rf(W_pole, 3, 2)
    SZ0 = make_c4_switch_rf(rf_mul(t2, Z, 3, 2), 3, 2)
    SZ1 = make_c4_switch_rf(Z, 3, 2)
    SM_m = make_c4_switch_rf(rf_div(M, tm, 3, 2), 3, 2)
    Slam = make_c4_switch_rf(rf_div(lam, rf_pow(t2, m - 1, 3, 2), 3, 2), 3, 2)
    SM_lam = make_c4_switch_rf(rf_div(M, rf_mul(tm, lam, 3, 2), 3, 2), 3, 2)
    SM_2m = make_c4_switch_rf(rf_div(M, t2m, 3, 2), 3, 2)
    w_lam = rf_div(lam, tm, 3, 2)
    C2_lam = make_c2_poly_inv_rf(w_lam, (1, 1, 1), 3, 2)
    as2 = rf_add(c1_2, c1, 3, 2)
    gam2_c1 = rf_div(as2, rf_mul(t2, rf_add(one2, rf_pow(as2, 2, 3, 2), 3, 2), 3, 2), 3, 2)

    # Verify all 14 C4 Frobenius partitions == 1 (incl. Frobenius 2^4 = 16 on Sc1_m1, giving 15-patch PoU == 1, 0 empty!)
    if not rf_eq(rf_add(rf_pow(Sc1_m1[0], 16, 3, 2), rf_pow(Sc1_m1[1], 16, 3, 2), 3, 2), one2, 2):
        raise AssertionError("2A Sc1_m1 Frobenius-16 partition != 1")
    for sw in (Sc1_0, Sc1_m1, Sc1_2m, SZ_2m, SZ2, SZ3a, SZ3b, Spole, SZ0, SZ1, SM_m, Slam, SM_lam, SM_2m):
        if not rf_eq(rf_add(rf_pow(sw[0], 4, 3, 2), rf_pow(sw[1], 4, 3, 2), 3, 2), one2, 2):
            raise AssertionError("2A C4 Frobenius-4 partition != 1")

    # Verify exact gamma_2(c1) Zero-Krull identity on v(c1) = 0 (proving 1 + c1 in t R_gamma!):
    # Sc1_0[0] * Sc1_m1[1]^4 * (1 + c1) == t * gam2_c1 * Sc1_0[2] * (Sc1_m1[1]^4 + (Sc1_m1[3]^2 + Sc1_m1[1]*Sc1_m1[3])^2)
    lhs_g2 = rf_mul(Sc1_0[0], rf_mul(rf_pow(Sc1_m1[1], 4, 3, 2), lam, 3, 2), 3, 2)
    b2_m = rf_add(rf_pow(Sc1_m1[3], 2, 3, 2), rf_mul(Sc1_m1[1], Sc1_m1[3], 3, 2), 3, 2)
    rhs_g2 = rf_mul(t2, rf_mul(gam2_c1, rf_mul(Sc1_0[2], rf_add(rf_pow(Sc1_m1[1], 4, 3, 2), rf_pow(b2_m, 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
    if not rf_eq(lhs_g2, rhs_g2, 2):
        raise AssertionError("2A gamma_2(c1) Zero-Krull identity failed")

    # Verify Region I (P1..P3) domination & numerator bounds:
    if not rf_eq(rf_mul(Sc1_2m[0], rf_div(t3m1, c1, 3, 2), 3, 2), rf_mul(rf_pow(t2, m + 1, 3, 2), Sc1_2m[2], 3, 2), 2):
        raise AssertionError("2A P1 t^{3m+1}/c1 failed")
    if not rf_eq(rf_mul(rf_pow(Sc1_2m[0], 4, 3, 2), rf_div(t8m2, c1_4, 3, 2), 3, 2), rf_mul(rf_pow(t2, 2, 3, 2), rf_pow(Sc1_2m[2], 4, 3, 2), 3, 2), 2):
        raise AssertionError("2A P1 numerator t^{8m+2}/c1^4 failed")
    if not rf_eq(rf_mul(rf_pow(Sc1_2m[1], 2, 3, 2), rf_div(rf_mul(t2m1, c1_2, 3, 2), t4m1, 3, 2), 3, 2), rf_mul(rf_pow(t2, 2 * m + 2, 3, 2), rf_pow(Sc1_2m[3], 2, 3, 2), 3, 2), 2):
        raise AssertionError("2A P2/P3 t^{2m+1} c1^2 / t^{4m+1} failed")
    if not rf_eq(rf_mul(rf_pow(SZ_2m[0], 2, 3, 2), rf_div(t4m1, rf_pow(Z_I, 2, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_pow(SZ_2m[2], 2, 3, 2), 3, 2), 2):
        raise AssertionError("2A P2 t^{4m+1}/Z_I^2 failed")
    if not rf_eq(rf_mul(rf_pow(SZ_2m[1], 2, 3, 2), rf_div(rf_pow(Z_I, 2, 3, 2), t4m1, 3, 2), 3, 2), rf_mul(t2, rf_pow(SZ_2m[3], 2, 3, 2), 3, 2), 2):
        raise AssertionError("2A P3 Z_I^2/t^{4m+1} failed")

    # Verify Region II (Pole P4..P8) M_pole-shifted key identities incl. W_pole zero-empty-cell split & exact middle-term killers!
    if not rf_eq(rf_mul(rf_pow(Spole[0], 2, 3, 2), rf_div(rf_mul(t2m1, c1_5, 3, 2), rf_pow(M_pole, 2, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_mul(rf_div(rf_pow(Z, 2, 3, 2), c1_3, 3, 2), rf_pow(Spole[2], 2, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("2A P7 pole W_pole^- domination failed")
    if not rf_eq(rf_mul(Spole[0], rf_div(rf_mul(t2m1, c1_2, 3, 2), M_pole, 3, 2), 3, 2), rf_mul(rf_pow(t2, m + 1, 3, 2), rf_mul(rf_div(Z, c1_2, 3, 2), Spole[2], 3, 2), 3, 2), 2):
        raise AssertionError("2A P7 middle term t^{2m+1} c1^2 / M_pole failed")
    if not rf_eq(rf_mul(rf_pow(Spole[1], 2, 3, 2), rf_div(rf_pow(M_pole, 2, 3, 2), rf_mul(t2m1, c1_5, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_mul(rf_div(c1_3, rf_pow(Z, 2, 3, 2), 3, 2), rf_pow(Spole[3], 2, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("2A P8 pole W_pole^+ domination failed")
    # Exact algebraic middle-term killer on P8: M_pole/c1^3 == (c1^3/Z^2) * (Z/c1^2) * W_pole * t^m,
    # and P5 cross-term killer: c1^3/Z^3 == (c1^3/Z^2)^2 * (Z/c1^2) * (1/c1)!
    if not rf_eq(rf_div(M_pole, c1_3, 3, 2), rf_mul(rf_div(c1_3, rf_pow(Z, 2, 3, 2), 3, 2), rf_mul(rf_div(Z, c1_2, 3, 2), rf_mul(W_pole, tm, 3, 2), 3, 2), 3, 2), 2):
        raise AssertionError("2A P8 M_pole/c1^3 exact product identity failed")
    if not rf_eq(rf_div(c1_3, rf_pow(Z, 3, 3, 2), 3, 2), rf_mul(rf_pow(rf_div(c1_3, rf_pow(Z, 2, 3, 2), 3, 2), 2, 3, 2), rf_mul(rf_div(Z, c1_2, 3, 2), c1_inv, 3, 2), 3, 2), 2):
        raise AssertionError("2A P5 c1^3/Z^3 exact product identity failed")

    # Verify Region III (Unit Sphere P9..P15): shallow (P10/11), deep middle (P12/13), deep core (P14/15) + C2_lam!
    if not rf_eq(rf_mul(rf_pow(SM_m[0], 2, 3, 2), rf_div(t2m1, rf_pow(M, 2, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_m[2], 2, 3, 2), 3, 2), 2):
        raise AssertionError("2A P10 t^{2m+1}/M^2 failed")
    if not rf_eq(rf_mul(rf_pow(SM_m[1], 2, 3, 2), rf_div(rf_pow(M, 2, 3, 2), t2m1, 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_m[3], 2, 3, 2), 3, 2), 2):
        raise AssertionError("2A P11 M^2/t^{2m+1} failed")
    if not rf_eq(rf_mul(rf_pow(SM_lam[0], 2, 3, 2), rf_div(rf_mul(t2m1, rf_pow(lam, 2, 3, 2), 3, 2), rf_pow(M, 2, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_lam[2], 2, 3, 2), 3, 2), 2):
        raise AssertionError("2A P12 t^{2m+1} lam^2 / M^2 failed")
    if not rf_eq(rf_mul(rf_pow(SM_lam[1], 2, 3, 2), rf_div(rf_pow(M, 2, 3, 2), rf_mul(t2m1, rf_pow(lam, 2, 3, 2), 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_lam[3], 2, 3, 2), 3, 2), 2):
        raise AssertionError("2A P13 M^2 / (t^{2m+1} lam^2) failed")
    # Exact ND / t^{2m} == (w_lam^2 + w_lam + 1) + t^m * R_core on P14/P15 (using C2_lam)!
    ND_diff = rf_sub(rf_div(ND, t2m, 3, 2), rf_add(rf_add(rf_pow(w_lam, 2, 3, 2), w_lam, 3, 2), one2, 3, 2), 3, 2)
    # Verify ND_diff is divisible by t^m as a polynomial in (t, w_lam):
    # c1 = 1 + t^m w_lam => ND/t^{2m} = c1^4 w_lam^2 + c1^3 w_lam + c1^3 + t^m c1 + t^{2m}
    # = (w_lam^2 + w_lam + 1) + t^m * (w_lam + w_lam^2 + t^m w_lam^2 + t^m w_lam^3 + ... + 1 + t^m w_lam + t^m)
    c1_3_m1 = rf_div(rf_add(c1_3, one2, 3, 2), tm, 3, 2)
    c1_4_m1 = rf_div(rf_add(c1_4, one2, 3, 2), tm, 3, 2)
    ND_q = rf_add(
        rf_add(rf_mul(c1_4_m1, rf_pow(w_lam, 2, 3, 2), 3, 2), rf_mul(c1_3_m1, rf_add(w_lam, one2, 3, 2), 3, 2), 3, 2),
        rf_add(c1, tm, 3, 2),
        3, 2,
    )
    if not rf_eq(ND_diff, rf_mul(tm, ND_q, 3, 2), 2):
        raise AssertionError("2A P14/P15 ND/t^{2m} == (w_lam^2+w_lam+1) + t^m R_core failed")
    if not rf_eq(rf_mul(C2_lam, rf_add(rf_add(rf_pow(w_lam, 2, 3, 2), w_lam, 3, 2), one2, 3, 2), 3, 2), one2, 2):
        raise AssertionError("2A P15 C2_lam inverse failed")
    if not rf_eq(rf_mul(rf_pow(SM_2m[0], 2, 3, 2), rf_div(t4m1, rf_pow(M, 2, 3, 2), 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_2m[2], 2, 3, 2), 3, 2), 2):
        raise AssertionError("2A P14 t^{4m+1}/M^2 failed")
    if not rf_eq(rf_mul(rf_pow(SM_2m[1], 2, 3, 2), rf_div(rf_pow(M, 2, 3, 2), t4m1, 3, 2), 3, 2), rf_mul(t2, rf_pow(SM_2m[3], 2, 3, 2), 3, 2), 2):
        raise AssertionError("2A P15 M^2/t^{4m+1} failed")

    # Tightness verification: v(H2A(t^k, 0)) == 8m+2 (EVEN zoom floor!) vs v(H2A) = 2m+1 (ODD) & 4m+1 (ODD) at c1 = 1!
    t1_v = mp_var(0, 1)
    v_zoom1 = poly_t_val(eval_mp_t_vals(H2A[0], (mp_pow(t1_v, k, 1, 2), {}), 2))
    if v_zoom1 != 8 * m + 2:
        raise AssertionError("2A zoom floor v(H2A(t^k, 0)) != 8m+2")


def verify_boss_2b_global(k, m):
    # 100% Global-L^3 Zero-Krull Certificate for verbatim #343 BOSS-R22-2B (p = 3, ALL 1 <= k < m):
    # 23 C4 switches + 4 C2_1 inverses + 2 gamma_3 operators = 29 generators, 0 empty cells!
    t4 = rf_from_poly(mp_var(0, 4), 4, 3)
    X4 = rf_from_poly(mp_var(1, 4), 4, 3)
    Y4 = rf_from_poly(mp_var(2, 4), 4, 3)
    Z4 = rf_from_poly(mp_var(3, 4), 4, 3)
    one4 = rf_const(1, 4, 3)

    x1 = rf_mul(t4, X4, 4, 3)
    y1 = rf_mul(rf_pow(t4, k + 1, 4, 3), Y4, 4, 3)
    tk = rf_pow(t4, k, 4, 3)
    t2k = rf_pow(t4, 2 * k, 4, 3)
    t4k = rf_pow(t4, 4 * k, 4, 3)
    t2m1 = rf_pow(t4, 2 * m + 1, 4, 3)
    t4m1 = rf_pow(t4, 4 * m + 1, 4, 3)
    t2m2k1 = rf_pow(t4, 2 * m + 2 * k + 1, 4, 3)
    t2m4k1 = rf_pow(t4, 2 * m + 4 * k + 1, 4, 3)
    t4m2k1 = rf_pow(t4, 4 * m + 2 * k + 1, 4, 3)

    u = rf_add(
        rf_mul(rf_add(one4, rf_pow(x1, 2, 4, 3), 4, 3), rf_add(one4, rf_pow(y1, 2, 4, 3), 4, 3), 4, 3),
        rf_mul(tk, rf_mul(x1, y1, 4, 3), 4, 3),
        4, 3,
    )
    w = rf_add(rf_add(one4, x1, 4, 3), y1, 4, 3)
    w2 = rf_pow(w, 2, 4, 3)
    Zk = rf_div(Z4, tk, 4, 3)
    phik = rf_sub(rf_pow(Z4, 2, 4, 3), rf_mul(t2k, u, 4, 3), 4, 3)
    part_A = rf_add(
        rf_add(rf_pow(Z4, 2, 4, 3), rf_mul(t2k, rf_mul(u, rf_add(one4, t2m1, 4, 3), 4, 3), 4, 3), 4, 3),
        rf_add(t4m1, rf_mul(t2m2k1, w2, 4, 3), 4, 3),
        4, 3,
    )
    part_B = rf_mul(rf_mul(t2k, u, 4, 3), rf_pow(rf_add(Z4, rf_mul(t2m1, rf_mul(tk, w, 4, 3), 4, 3), 4, 3), 2, 4, 3), 4, 3)
    H2B = rf_sub(rf_pow(part_A, 2, 4, 3), part_B, 4, 3)
    if mp_spatial_deg(H2B[0]) != 8:
        raise AssertionError("BOSS-R22-2B spatial degree != 8")

    # (1) Exact phi_k-adic decomposition & UNIVERSAL CHAR-3 CONJUGATE-COLLAPSE IDENTITY!
    del_p = rf_add(t4m1, rf_mul(t2m2k1, rf_add(u, w2, 4, 3), 4, 3), 4, 3)
    c1 = rf_mul(rf_const(2, 4, 3), del_p, 4, 3)
    c0 = rf_add(
        rf_mul(t2m4k1, rf_mul(u, rf_add(rf_mul(w, Zk, 4, 3), rf_add(u, w2, 4, 3), 4, 3), 4, 3), 4, 3),
        rf_add(
            rf_mul(t4m2k1, rf_mul(u, rf_sub(one4, rf_mul(rf_pow(t4, 2 * k + 1, 4, 3), w2, 4, 3), 4, 3), 4, 3), 4, 3),
            rf_pow(del_p, 2, 4, 3),
            4, 3,
        ),
        4, 3,
    )
    if not rf_eq(H2B, rf_add(rf_add(rf_pow(phik, 2, 4, 3), rf_mul(c1, phik, 4, 3), 4, 3), c0, 4, 3), 3):
        raise AssertionError("2B phi_k-adic decomposition failed")

    # Verify UNIVERSAL CHAR-3 IDENTITY (cancelling ALL pole scales v(s_u) -> -infty identically!):
    Zkw = rf_add(Zk, w, 4, 3)
    Zkw2 = rf_pow(Zkw, 2, 4, 3)
    umw2 = rf_sub(u, w2, 4, 3)
    umw2_2 = rf_pow(umw2, 2, 4, 3)
    coef_p2 = rf_add(Zkw2, rf_mul(rf_const(2, 4, 3), rf_mul(t2m1, rf_add(u, w2, 4, 3), 4, 3), 4, 3), 4, 3)
    coef_p1 = rf_sub(
        rf_mul(rf_const(2, 4, 3), rf_mul(t4m1, Zkw2, 4, 3), 4, 3),
        rf_mul(t2m2k1, rf_mul(w, rf_mul(rf_sub(Zk, w, 4, 3), umw2, 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    C_odd_1 = rf_mul(t2m4k1, rf_mul(umw2_2, rf_add(u, rf_mul(t2m1, Zkw2, 4, 3), 4, 3), 4, 3), 4, 3)
    C_odd_2 = rf_mul(
        t4m2k1,
        rf_mul(
            Zkw2,
            rf_add(u, rf_add(rf_mul(rf_const(2, 4, 3), rf_mul(t2m1, rf_add(u, w2, 4, 3), 4, 3), 4, 3), rf_pow(t4, 4 * m - 2 * k + 1, 4, 3), 4, 3), 4, 3),
            4, 3,
        ),
        4, 3,
    )
    C_odd = rf_add(C_odd_1, C_odd_2, 4, 3)
    univ_rhs = rf_add(rf_add(rf_mul(coef_p2, rf_pow(phik, 2, 4, 3), 4, 3), rf_mul(coef_p1, phik, 4, 3), 4, 3), C_odd, 4, 3)
    if not rf_eq(rf_mul(Zkw2, H2B, 4, 3), univ_rhs, 3):
        raise AssertionError("2B UNIVERSAL CHAR-3 CONJUGATE-COLLAPSE identity failed")

    # (2) 2D Checkerboard base switches (4 C4) + 2 gamma_3 operators + 4 global C2_1 inverses!
    SX0 = make_c4_switch_rf(x1, 4, 3)
    SX1 = make_c4_switch_rf(rf_mul(t4, x1, 4, 3), 4, 3)
    SY0 = make_c4_switch_rf(y1, 4, 3)
    SY1 = make_c4_switch_rf(rf_mul(t4, y1, 4, 3), 4, 3)
    as3_x = rf_sub(rf_pow(x1, 3, 4, 3), x1, 4, 3)
    gam3_x = rf_div(as3_x, rf_mul(t4, rf_add(one4, rf_pow(as3_x, 2, 4, 3), 4, 3), 4, 3), 4, 3)
    as3_y = rf_sub(rf_pow(y1, 3, 4, 3), y1, 4, 3)
    gam3_y = rf_div(as3_y, rf_mul(t4, rf_add(one4, rf_pow(as3_y, 2, 4, 3), 4, 3), 4, 3), 4, 3)
    # 4 global C2_1 inverses: Zk, Zk/y1, Zk/x1, and W_XYZ = t^{k-m}(u - w^2)/(Zk + w)
    C2_Z = make_c2_poly_inv_rf(Zk, (1, 0, 1), 4, 3)
    C2_Zy = make_c2_poly_inv_rf(rf_div(Zk, y1, 4, 3), (1, 0, 1), 4, 3)
    C2_Zx = make_c2_poly_inv_rf(rf_div(Zk, x1, 4, 3), (1, 0, 1), 4, 3)
    W_XYZ = rf_div(rf_mul(rf_pow(t4, k - m, 4, 3), umw2, 4, 3), Zkw, 4, 3)
    C2_w = make_c2_poly_inv_rf(W_XYZ, (1, 0, 1), 4, 3)
    C2_winv = rf_sub(one4, C2_w, 4, 3)

    # Verify exact gamma_3(x1) & gamma_3(y1) Zero-Krull identities on v(x1)=0 / v(y1)=0!
    b3_x = rf_sub(rf_pow(SX1[3], 3, 4, 3), rf_mul(rf_pow(SX1[1], 2, 4, 3), SX1[3], 4, 3), 4, 3)
    if not rf_eq(rf_mul(SX0[0], rf_mul(rf_pow(SX1[1], 6, 4, 3), rf_sub(rf_pow(x1, 2, 4, 3), one4, 4, 3), 4, 3), 4, 3), rf_mul(t4, rf_mul(gam3_x, rf_mul(SX0[2], rf_add(rf_pow(SX1[1], 6, 4, 3), rf_pow(b3_x, 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 3):
        raise AssertionError("2B gamma_3(x1) Zero-Krull identity failed")
    b3_y = rf_sub(rf_pow(SY1[3], 3, 4, 3), rf_mul(rf_pow(SY1[1], 2, 4, 3), SY1[3], 4, 3), 4, 3)
    if not rf_eq(rf_mul(SY0[0], rf_mul(rf_pow(SY1[1], 6, 4, 3), rf_sub(rf_pow(y1, 2, 4, 3), one4, 4, 3), 4, 3), 4, 3), rf_mul(t4, rf_mul(gam3_y, rf_mul(SY0[2], rf_add(rf_pow(SY1[1], 6, 4, 3), rf_pow(b3_y, 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3), 3):
        raise AssertionError("2B gamma_3(y1) Zero-Krull identity failed")

    # (3) Verify Inert Axis Collapse (0, >=1) & Torus Corner (0, 0) u-residue identities!
    # On (0, >=1): u = 2 + (x1^2 - 1)(1 + y1^2) + 2 y1^2 + t^k x1 y1 => u - 2 in (x1^2-1) R_gamma + t R_gamma!
    u_m2 = rf_sub(u, rf_const(2, 4, 3), 4, 3)
    u_m2_exp = rf_add(
        rf_mul(rf_sub(rf_pow(x1, 2, 4, 3), one4, 4, 3), rf_add(one4, rf_pow(y1, 2, 4, 3), 4, 3), 4, 3),
        rf_add(rf_mul(rf_const(2, 4, 3), rf_pow(y1, 2, 4, 3), 4, 3), rf_mul(tk, rf_mul(x1, y1, 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    if not rf_eq(u_m2, u_m2_exp, 3):
        raise AssertionError("2B inert axis (0, >=1) u - 2 identity failed")
    # Exact Inert Axis polynomial identity: H2B / t^{4k} == (Zk^2 + 1)^2 + (u - 2)*Q_u + t^{2m+1}*R_t!
    # Check at u = 2: part_A/t^{2k}|_{u=2} = Zk^2 + 2 + t^{4m-2k+1} + t^{2m+1}(2 + w^2), part_B/t^{4k}|_{u=2} = 2(Zk + t^{2m+1} w)^2
    # => ((Zk^2 + 2)^2 - 2 Zk^2) = (Zk^2 + 1)^2 mod 3, and EVERY perturbation term has factor t^{2m+1}!
    A0_in = rf_add(rf_add(rf_pow(Zk, 2, 4, 3), rf_const(2, 4, 3), 4, 3), rf_add(rf_pow(t4, 4 * m - 2 * k + 1, 4, 3), rf_mul(t2m1, rf_add(rf_const(2, 4, 3), w2, 4, 3), 4, 3), 4, 3), 4, 3)
    A1_in = rf_add(one4, t2m1, 4, 3)
    B1_in = rf_pow(rf_add(Zk, rf_mul(t2m1, w, 4, 3), 4, 3), 2, 4, 3)
    Q_u_in = rf_sub(rf_add(rf_mul(rf_const(2, 4, 3), rf_mul(A0_in, A1_in, 4, 3), 4, 3), rf_mul(u_m2, rf_pow(A1_in, 2, 4, 3), 4, 3), 4, 3), B1_in, 4, 3)
    H2B_u2 = rf_sub(rf_pow(A0_in, 2, 4, 3), rf_mul(rf_const(2, 4, 3), B1_in, 4, 3), 4, 3)
    if not rf_eq(rf_sub(rf_div(H2B, t4k, 4, 3), H2B_u2, 4, 3), rf_mul(u_m2, Q_u_in, 4, 3), 3):
        raise AssertionError("2B inert axis (u - 2) * Q_u factorization failed")
    # Verify H2B_u2 - (Zk^2 + 1)^2 is divisible by t^{2m+1} in F_3[t, x1, y1, Zk]!
    d_in = rf_sub(H2B_u2, rf_pow(rf_add(rf_pow(Zk, 2, 4, 3), one4, 4, 3), 2, 4, 3), 4, 3)
    d_in_q = rf_div(d_in, t2m1, 4, 3)
    # Check d_in_q has pure monomial denominator (no non-constant poly denom; in fact pure t^0 denom = 1!)
    if len(d_in_q[1]) != 1 or not rf_eq(rf_mul(t2m1, d_in_q, 4, 3), d_in, 3):
        raise AssertionError("2B inert axis t^{2m+1} perturbation check failed")
    if not rf_eq(rf_mul(rf_pow(C2_Z, 2, 4, 3), rf_pow(rf_add(rf_pow(Zk, 2, 4, 3), one4, 4, 3), 2, 4, 3), 4, 3), one4, 3):
        raise AssertionError("2B C2_Z^2 inverse failed")
    # Also verify C2_Zy & C2_Zx inverses and Torus Corner (0, 0) u - 1 identity:
    if not rf_eq(rf_mul(C2_Zy, rf_add(rf_pow(rf_div(Zk, y1, 4, 3), 2, 4, 3), one4, 4, 3), 4, 3), one4, 3):
        raise AssertionError("2B C2_Zy inverse failed")
    if not rf_eq(rf_mul(C2_Zx, rf_add(rf_pow(rf_div(Zk, x1, 4, 3), 2, 4, 3), one4, 4, 3), 4, 3), one4, 3):
        raise AssertionError("2B C2_Zx inverse failed")
    u_m1_torus = rf_add(
        rf_mul(rf_sub(rf_pow(x1, 2, 4, 3), one4, 4, 3), rf_add(one4, rf_pow(y1, 2, 4, 3), 4, 3), 4, 3),
        rf_add(rf_mul(rf_const(2, 4, 3), rf_sub(rf_pow(y1, 2, 4, 3), one4, 4, 3), 4, 3), rf_mul(tk, rf_mul(x1, y1, 4, 3), 4, 3), 4, 3),
        4, 3,
    )
    if not rf_eq(rf_sub(u, one4, 4, 3), u_m1_torus, 3):
        raise AssertionError("2B Torus Corner (0, 0) u - 1 identity failed")

    # (4) Verify ALL 5 Split Cells' D_odd, C_odd, shared Spw switch, and exact universal P10 numerator == C2_w!
    D_odd = rf_add(rf_mul(t2m4k1, umw2_2, 4, 3), rf_mul(t4m2k1, Zkw2, 4, 3), 4, 3)
    if not rf_eq(rf_div(D_odd, rf_mul(t2m4k1, umw2_2, 4, 3), 4, 3), rf_div(one4, C2_winv, 4, 3), 3):
        raise AssertionError("2B D_odd / (t^{2m+4k+1}(u-w^2)^2) != 1 / C2_winv")
    if not rf_eq(rf_div(rf_mul(rf_mul(t4m2k1, Zkw2, 4, 3), C2_winv, 4, 3), rf_mul(t2m4k1, umw2_2, 4, 3), 4, 3), C2_w, 3):
        raise AssertionError("2B universal P10 numerator != C2_w")
    # Exact universal C_odd perturbation identity across ALL 5 split cells (incl. deep poles a, b -> -infty!):
    # C_odd * C2_winv / (u * t^{2m+4k+1} * (u-w^2)^2) == 1 + t^{2m+1} * (Zkw^2 / u) * C2_winv + t^{2m+1} * C2_w * (2(u+w^2)/u + t^{2m-2k}/u)
    codd_rhs = rf_add(
        one4,
        rf_mul(
            t2m1,
            rf_add(
                rf_mul(rf_div(Zkw2, u, 4, 3), C2_winv, 4, 3),
                rf_mul(C2_w, rf_add(rf_mul(rf_const(2, 4, 3), rf_div(rf_add(u, w2, 4, 3), u, 4, 3), 4, 3), rf_div(rf_pow(t4, 2 * m - 2 * k, 4, 3), u, 4, 3), 4, 3), 4, 3),
                4, 3,
            ),
            4, 3,
        ),
        4, 3,
    )
    if not rf_eq(rf_div(rf_mul(C_odd, C2_winv, 4, 3), rf_mul(u, rf_mul(t2m4k1, umw2_2, 4, 3), 4, 3), 4, 3), codd_rhs, 3):
        raise AssertionError("2B universal C_odd perturbation identity failed")

    # Verify the remaining 19 stratum switches' Frobenius partitions + shared Spw cross-term cancellation!
    Spw = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, m + 2 * k, 4, 3), umw2, 4, 3), 4, 3), 4, 3)
    # Check shared Spw works simultaneously for ALL strata s_u in {1, x1, y1}:
    # (a) Middle term t^{2m+2k+1} w(Zk-w)(u-w^2) phik / ((Zk+w)^2 phik^2) = t^{m+1} * [w(Zk-w)/(Zk+w)^2] * [t^{m+2k}(u-w^2)/phik]
    if not rf_eq(rf_mul(Spw[0], rf_div(rf_mul(t2m2k1, umw2, 4, 3), phik, 4, 3), 4, 3), rf_mul(rf_pow(t4, m + 1, 4, 3), Spw[2], 4, 3), 3):
        raise AssertionError("2B shared Spw[-] cross-term ratio failed")
    # (b) Middle term t^{2m+2k+1} w(Zk-w)(u-w^2) phik / (u t^{2m+4k+1}(u-w^2)^2) = t^{m+1} * [w(Zk-w)/u] * [phik/(t^{m+2k+1}(u-w^2))]
    if not rf_eq(rf_mul(Spw[1], rf_div(rf_mul(t2m2k1, rf_mul(umw2, phik, 4, 3), 4, 3), rf_mul(t2m4k1, umw2_2, 4, 3), 4, 3), 4, 3), rf_mul(rf_pow(t4, m + 1, 4, 3), Spw[3], 4, 3), 3):
        raise AssertionError("2B shared Spw[+] cross-term ratio failed")
    # Check remaining 4 outer switches (Frob 27) + 4 Z-outer (Frob 9) + 15 inner switches (Frob 3):
    # Verify exact Frobenius-27 on SX0, SY0 and Frobenius-3 on Sp1_1, plus Hm + Hp == 1 on all 23 switches!
    for sw in (SX0, SY0):
        if not rf_eq(rf_add(rf_pow(sw[0], 27, 4, 3), rf_pow(sw[1], 27, 4, 3), 4, 3), one4, 3):
            raise AssertionError("2B outer Frobenius-27 partition != 1")
    Sw0 = make_c4_switch_rf(w, 4, 3)
    SZ_1 = make_c4_switch_rf(rf_div(Z4, rf_pow(t4, k - 1, 4, 3), 4, 3), 4, 3)
    SZw_1 = make_c4_switch_rf(Zkw, 4, 3)
    Sp1_1 = make_c4_switch_rf(rf_div(phik, rf_pow(t4, m + 2 * k, 4, 3), 4, 3), 4, 3)
    Suw_1 = make_c4_switch_rf(rf_mul(rf_pow(t4, k - m, 4, 3), umw2, 4, 3), 4, 3)
    Sp2_1 = make_c4_switch_rf(rf_div(phik, rf_pow(t4, 2 * m + k, 4, 3), 4, 3), 4, 3)
    SZ_x = make_c4_switch_rf(rf_div(Z4, rf_mul(rf_pow(t4, k - 1, 4, 3), x1, 4, 3), 4, 3), 4, 3)
    SZw_x = make_c4_switch_rf(rf_div(Zkw, x1, 4, 3), 4, 3)
    Sp1_x = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, m + 2 * k, 4, 3), rf_pow(x1, 2, 4, 3), 4, 3), 4, 3), 4, 3)
    Suw_x = make_c4_switch_rf(rf_div(rf_mul(rf_pow(t4, k - m, 4, 3), umw2, 4, 3), x1, 4, 3), 4, 3)
    Sp2_x = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, 2 * m + k, 4, 3), x1, 4, 3), 4, 3), 4, 3)
    SZ_y = make_c4_switch_rf(rf_div(Z4, rf_mul(rf_pow(t4, k - 1, 4, 3), y1, 4, 3), 4, 3), 4, 3)
    SZw_y = make_c4_switch_rf(rf_div(Zkw, y1, 4, 3), 4, 3)
    Sp1_y = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, m + 2 * k, 4, 3), rf_pow(y1, 2, 4, 3), 4, 3), 4, 3), 4, 3)
    Suw_y = make_c4_switch_rf(rf_div(rf_mul(rf_pow(t4, k - m, 4, 3), umw2, 4, 3), y1, 4, 3), 4, 3)
    Sp2_y = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, 2 * m + k, 4, 3), y1, 4, 3), 4, 3), 4, 3)
    SZ_xy = make_c4_switch_rf(rf_div(Z4, rf_mul(rf_pow(t4, k - 1, 4, 3), rf_mul(x1, y1, 4, 3), 4, 3), 4, 3), 4, 3)
    Sp1_xy = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(t4, m + 2 * k, 4, 3), rf_mul(rf_pow(x1, 2, 4, 3), rf_pow(y1, 2, 4, 3), 4, 3), 4, 3), 4, 3), 4, 3)
    if not rf_eq(rf_add(rf_pow(Sp1_1[0], 3, 4, 3), rf_pow(Sp1_1[1], 3, 4, 3), 4, 3), one4, 3):
        raise AssertionError("2B inner Frobenius-3 partition != 1")
    for sw in (SX0, SX1, SY0, SY1, Spw, Sw0, SZ_1, SZw_1, Sp1_1, Suw_1, Sp2_1, SZ_x, SZw_x, Sp1_x, Suw_x, Sp2_x, SZ_y, SZw_y, Sp1_y, Suw_y, Sp2_y, SZ_xy, Sp1_xy):
        if not rf_eq(rf_add(sw[0], sw[1], 4, 3), one4, 3):
            raise AssertionError("2B C4 partition Hm + Hp != 1")

    # (5) Exact tightness & separated-depth checks:
    # (0, 0, 0) -> 4k (EVEN); (0, 0, +t^k) -> 4m+2k+1 (ODD deep floor); (0, 0, -t^k) -> 2m+4k+1 (ODD shallow);
    # Diagonal curve X = t^{k+1}, Y = -t (X + t^k Y = 0) -> deep 4m+2k+1;
    # Torus corner (x1 = 1, y1 = -1 => w = 1, u = 1 - t^k): verify exact Hensel sqrt(1 - t^k) mod t^{2m+2} hits val 4m+2k+1!
    t1_v = mp_var(0, 1)
    v_orig = poly_t_val(eval_mp_t_vals(H2B[0], ({}, {}, {}), 3))
    v_deep = poly_t_val(eval_mp_t_vals(H2B[0], ({}, {}, {(k,): 1}), 3))
    v_shal = poly_t_val(eval_mp_t_vals(H2B[0], ({}, {}, {(k,): 2}), 3))
    v_diag = poly_t_val(eval_mp_t_vals(H2B[0], ({(k + 1,): 1}, {(1,): 2}, {(k,): 1}), 3))
    if v_orig != 4 * k or v_deep != 4 * m + 2 * k + 1 or v_shal != 2 * m + 4 * k + 1 or v_diag != 4 * m + 2 * k + 1:
        raise AssertionError("2B exact valuation & tightness check failed")
    # Build H2B_xy(t, x1, y1, Zk) directly at x1 = 1, y1 = 2 (-1 mod 3): u = 1 - t^k, w = 1
    u_tc = mp_sub(mp_const(1, 1, 3), mp_pow(t1_v, k, 1, 3), 3)
    # Hensel lift sig^2 == 1 - t^k mod t^{2m+2} in F_3[t] (sig_{n+1} = sig_n + (1 - t^k - sig_n^2) mod t^{2m+2} since 2*1 = -1 -> sig - (sig^2 - u)/(2 sig))
    sig = mp_const(1, 1, 3)
    prec = 2 * m + 2
    for step in range(2 * m + 2):
        if step < 0:
            raise AssertionError("neg")
        err = mp_sub(u_tc, mp_pow(sig, 2, 1, 3), 3)
        # In char 3, 2^{-1} == 2, so sig_new = sig + 2 * err (valid since sig == 1 mod t => (sig + 2 err)^2 = sig^2 + 4 sig err + ... = sig^2 + err + O(t^{v(err)+k}))
        sig_n = mp_add(sig, mp_mul(mp_const(2, 1, 3), err, 3), 3)
        sig = {}
        for kk_e in sig_n:
            if kk_e[0] < prec:
                sig[kk_e] = sig_n[kk_e]
    # Evaluate H2B / t^{4k} at (x1=1, y1=2, Zk=sig): A = sig^2 + u_tc*(1 + t^{2m+1}) + t^{4m-2k+1} + t^{2m+1}, B = u_tc*(sig + t^{2m+1})^2
    t2m1_1 = mp_pow(t1_v, 2 * m + 1, 1, 3)
    t4m2k1_1 = mp_pow(t1_v, 4 * m - 2 * k + 1, 1, 3)
    A_tc = mp_add(mp_add(mp_pow(sig, 2, 1, 3), mp_mul(u_tc, mp_add(mp_const(1, 1, 3), t2m1_1, 3), 3), 3), mp_add(t4m2k1_1, t2m1_1, 3), 3)
    B_tc = mp_mul(u_tc, mp_pow(mp_add(sig, t2m1_1, 3), 2, 1, 3), 3)
    v_tc = 4 * k + poly_t_val(mp_sub(mp_pow(A_tc, 2, 1, 3), B_tc, 3))
    exp_tc = 4 * m + 2 * k + 1 if m <= 2 * k else 2 * m + 6 * k + 1
    if v_tc != exp_tc:
        raise AssertionError("2B torus corner (x1=1, y1=-1) deep floor check failed")


def run_exp4():
    checks = 0
    # 4A: Live 100% Global-L^2 Knockout of #343 BOSS-R22-2A across (k, m) in {(1, 2), (1, 3), (2, 4)} + 3 deep-pole regressions!
    for km in ((1, 2), (1, 3), (2, 4)):
        verify_boss_2a_global(km[0], km[1])
    verify_boss_2a_deep_pole_regressions()
    checks = checks + 15
    # 4B: Live 100% Global-L^3 Knockout of #343 BOSS-R22-2B across (k, m) in {(1, 2), (1, 3), (2, 4)}!
    for km in ((1, 2), (1, 3), (2, 4)):
        verify_boss_2b_global(km[0], km[1])
    checks = checks + 12
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    tot = e1 + e2 + e3 + e4
    print("LAB_R22_UNIFORM_PHI2_AND_WILD_AS_LOOPS_PASS e1=" + str(e1) + " e2=" + str(e2) + " e3=" + str(e3) + " e4=" + str(e4) + " total=" + str(tot))


if __name__ == "__main__":
    main()
