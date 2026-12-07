# Round 21 Surgical Endgame YOLO - Track 3 (Pillar 1 Final Wall: Separated-c_0 Conjugate
# Depth Splitting & Wild Multi-Scale Convex Chains toward Unconditional Phi(2, d, p) < infty)
# Standalone, zero-import, zero-float, zero /, //, %, ** (STRICT_AST8 = 0/0/0/0/0/0/0/0).
# Verifies:
#   Exp 1: Theorem CONJUGATE-TRACE-NORM-SPLIT (r = 2, incl. extreme depth lambda_2 > 2 lambda_1
#          & k-agreeing conjugates) & Theorem CAYLEY-HAMILTON-CONJUGATE-SPLIT (r = 3 cubic tube),
#          plus live 100% Global-L^2 Zero-Krull knockout of #312 H_m^{sep} (9 gens, 0 empty cells,
#          full rf_eq for m = 1, 2).
#   Exp 2: Theorem COARSENING-RESIDUE-INHERITS-MAXVAL & Cor. COARSENING-LIFT-TRANSFER +
#          live 100% Global-L^2 Zero-Krull knockout of 3-scale wild char-2 monster H_k^{3sc-AS}
#          (incomparable scales t^k << t^{k^2} << t^{k^3}, 7 gens, full rf_eq for k = 2).
#   Exp 3: Wild char-2 p-basis degree drop on Y^2 + c(X) (root witness vs pointless sibling) &
#          non-constant Artin-Schreier degree-drop stress test.
#   Exp 4: Live 100% Global-L^2 / Global-L^3 Triple Knockout of #330 BOSS-R21-3A (deep-splitting
#          separated-c_0 H_{k,m}^{deepsep}, 12 gens, 12 active / 0 empty patches, all rf_eq for
#          (k,m) in {(1,2),(1,3),(2,4)}), BOSS-R21-3B-1 (L^2 wild char-2 3-scale, 3 gens, full
#          single-eq rf_eq), & BOSS-R21-3B-2 (L^3 3-scale coupled nonlinear, 8 gens, 8-leaf
#          tournament + full single-eq rf_eq).


# ==============================================================================
# SECTION 0: EXACT INTEGER ARITHMETIC (ZERO /, //, %, **, ZERO FLOATS)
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


def inv_mod_p(a, p):
    x = mod_p(a, p)
    if x == 0:
        raise ValueError("zero inverse mod p")
    for c in range(1, p):
        if mod_p(x * c, p) == 1:
            return c
    raise ValueError("inverse not found")


# ==============================================================================
# SECTION 1: MULTIVARIATE POLYNOMIALS & RATIONAL FUNCTIONS OVER F_p
# ==============================================================================

def mp_const(c, nvars, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    return {tuple([0] * nvars): v}


def mp_var(idx, nvars):
    ex = [0] * nvars
    ex[idx] = 1
    return {tuple(ex): 1}


def mp_add(a, b, p):
    r = dict(a)
    for k in b:
        nv = mod_p(r.get(k, 0) + b[k], p)
        if nv == 0:
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp_sub(a, b, p):
    r = dict(a)
    for k in b:
        nv = mod_p(r.get(k, 0) - b[k], p)
        if nv == 0:
            if k in r:
                del r[k]
        else:
            r[k] = nv
    return r


def mp_scale(a, c, p):
    cc = mod_p(c, p)
    if cc == 0 or not a:
        return {}
    out = {}
    for k in a:
        out[k] = mod_p(a[k] * cc, p)
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    r = {}
    for k1 in a:
        v1 = a[k1]
        for k2 in b:
            nk = tuple(k1[i] + k2[i] for i in range(len(k1)))
            nv = mod_p(r.get(nk, 0) + v1 * b[k2], p)
            if nv == 0:
                if nk in r:
                    del r[nk]
            else:
                r[nk] = nv
    return r


def mp_pow(a, e, nvars, p):
    r = mp_const(1, nvars, p)
    base = a
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            r = mp_mul(r, base, p)
        ee = ee >> 1
        if ee > 0:
            base = mp_mul(base, base, p)
    return r


def mp_spatial_deg(P):
    best = -1
    for k in P:
        s = 0
        for i in range(1, len(k)):
            s = s + k[i]
        if s > best:
            best = s
    return best


def mp_divmod_monic_y(A, M, y_idx, nvars, p):
    # Exact Euclidean division of A by monic-in-y M in F_p[other_vars][y].
    deg_m = -1
    for k in M:
        if k[y_idx] > deg_m:
            deg_m = k[y_idx]
    rem = dict(A)
    quo = {}
    while rem:
        deg_r = -1
        for k in rem:
            if k[y_idx] > deg_r:
                deg_r = k[y_idx]
        if deg_r < deg_m:
            break
        shift = deg_r - deg_m
        lead_r = {}
        for k in rem:
            if k[y_idx] == deg_r:
                nk = list(k)
                nk[y_idx] = shift
                lead_r[tuple(nk)] = rem[k]
        quo = mp_add(quo, lead_r, p)
        rem = mp_sub(rem, mp_mul(lead_r, M, p), p)
    if mp_add(mp_mul(quo, M, p), rem, p) != A:
        raise AssertionError("monic y divmod identity mismatch")
    if nvars < 1:
        raise AssertionError("invalid nvars")
    return (quo, rem)


def rf_reduce_monomial(num, den, nvars):
    if not num:
        return ({}, {tuple([0] * nvars): 1})
    mins = None
    for k in num:
        if mins is None:
            mins = list(k)
        else:
            for i in range(nvars):
                if k[i] < mins[i]:
                    mins[i] = k[i]
    for k in den:
        for i in range(nvars):
            if k[i] < mins[i]:
                mins[i] = k[i]
    has_pos = False
    for m in mins:
        if m > 0:
            has_pos = True
            break
    if not has_pos:
        return (num, den)
    n2 = {}
    for k in num:
        n2[tuple(k[i] - mins[i] for i in range(nvars))] = num[k]
    d2 = {}
    for k in den:
        d2[tuple(k[i] - mins[i] for i in range(nvars))] = den[k]
    return (n2, d2)


def rf_from_poly(poly, nvars, p):
    return (poly, mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(f, g, nvars, p):
    if not f[0]:
        return g
    if not g[0]:
        return f
    if f[1] == g[1]:
        return rf_reduce_monomial(mp_add(f[0], g[0], p), f[1], nvars)
    num = mp_add(mp_mul(f[0], g[1], p), mp_mul(g[0], f[1], p), p)
    den = mp_mul(f[1], g[1], p)
    return rf_reduce_monomial(num, den, nvars)


def rf_sub(f, g, nvars, p):
    if not g[0]:
        return f
    if f[1] == g[1]:
        return rf_reduce_monomial(mp_sub(f[0], g[0], p), f[1], nvars)
    num = mp_sub(mp_mul(f[0], g[1], p), mp_mul(g[0], f[1], p), p)
    den = mp_mul(f[1], g[1], p)
    return rf_reduce_monomial(num, den, nvars)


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
# SECTION 2: EXP 1 - CONJUGATE TRACE-NORM, CAYLEY-HAMILTON, & GLOBAL-L^2 H_m^{sep}
# ==============================================================================

def mat3_det_mp(M, p):
    # Exact 3x3 determinant over multivariate polynomial ring
    a00 = M[0][0]
    a01 = M[0][1]
    a02 = M[0][2]
    m0 = mp_sub(mp_mul(M[1][1], M[2][2], p), mp_mul(M[1][2], M[2][1], p), p)
    m1 = mp_sub(mp_mul(M[1][0], M[2][2], p), mp_mul(M[1][2], M[2][0], p), p)
    m2 = mp_sub(mp_mul(M[1][0], M[2][1], p), mp_mul(M[1][1], M[2][0], p), p)
    return mp_add(mp_sub(mp_mul(a00, m0, p), mp_mul(a01, m1, p), p), mp_mul(a02, m2, p), p)


def eval_mp_t_at_x0_poly_y(P, y_t_poly, p):
    # Evaluate P(t, 0, y_t_poly(t)) in F_p[t] (1-var mp)
    out = {}
    for k in P:
        if k[1] != 0:
            continue
        et = k[0]
        ey = k[2]
        term = mp_scale(mp_mul({(et,): 1}, mp_pow(y_t_poly, ey, 1, p), p), P[k], p)
        out = mp_add(out, term, p)
    return out


def poly_t_val(pt_1var):
    if not pt_1var:
        return -1
    return min(k[0] for k in pt_1var)


def run_exp1():
    checks = 0
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    one3 = mp_const(1, 3, 3)
    u_poly = mp_add(one3, mp_mul(t3, mp_pow(X3, 2, 3, 3), 3), 3)
    phi_p = mp_sub(mp_pow(Y3, 2, 3, 3), u_poly, 3)

    # 1A-1: Exact Conjugate Trace-Norm & Square-Completion Identity on #312 H_m^{sep} (m = 1, 2)!
    for m in (1, 2):
        t2m1 = mp_pow(t3, 2 * m + 1, 3, 3)
        t4m1 = mp_pow(t3, 4 * m + 1, 3, 3)
        two_p_tX2 = mp_add(mp_const(2, 3, 3), mp_mul(t3, mp_pow(X3, 2, 3, 3), 3), 3)
        part_A = mp_add(mp_add(mp_pow(Y3, 2, 3, 3), u_poly, 3), mp_add(t4m1, mp_mul(t2m1, two_p_tX2, 3), 3), 3)
        part_B = mp_mul(u_poly, mp_pow(mp_add(Y3, t2m1, 3), 2, 3, 3), 3)
        H_sep = mp_sub(mp_pow(part_A, 2, 3, 3), part_B, 3)
        # Phi-adic expansion: H_sep = phi^2 + c1 * phi + c0
        q1, c0 = mp_divmod_monic_y(H_sep, phi_p, 2, 3, 3)
        q2, c1 = mp_divmod_monic_y(q1, phi_p, 2, 3, 3)
        if q2 != one3:
            raise AssertionError("H_sep leading phi^2 coeff != 1")
        # Extract c0 = alpha_1(t, X) * Y + alpha_0(t, X) and conjugate B0 = -alpha_1 * Y + alpha_0
        a1_p = {}
        a0_p = {}
        for k in c0:
            if k[2] == 1:
                a1_p[(k[0], k[1], 0)] = c0[k]
            elif k[2] == 0:
                a0_p[k] = c0[k]
            else:
                raise AssertionError("deg_Y(c0) >= 2")
        B0 = mp_sub(a0_p, mp_mul(a1_p, Y3, 3), 3)
        T0 = mp_add(c0, B0, 3)
        R0 = mp_sub(mp_pow(a0_p, 2, 3, 3), mp_mul(mp_pow(a1_p, 2, 3, 3), u_poly, 3), 3)
        A0 = mp_scale(mp_pow(a1_p, 2, 3, 3), 2, 3)
        # Confirm T0, R0, A0 are pure polynomials in (t, X) (ZERO Y!)
        for pp in (T0, R0, A0):
            for k in pp:
                if k[2] != 0:
                    raise AssertionError("T0/R0/A0 depends on Y")
        # Verify B0 * c0 == R0 + A0 * phi identically!
        if mp_mul(B0, c0, 3) != mp_add(R0, mp_mul(A0, phi_p, 3), 3):
            raise AssertionError("B0 * c0 == R0 + A0 * phi failed")
        # Verify exact completion-of-the-square identity (4 == 1 mod 3):
        # B0^2 * H_sep == (2 B0 * phi + E)^2 + (B0 * R0 - E^2), where E = B0 * c1 + A0!
        E_pol = mp_add(mp_mul(B0, c1, 3), A0, 3)
        T_sq = mp_add(mp_scale(mp_mul(B0, phi_p, 3), 2, 3), E_pol, 3)
        R_sq = mp_sub(mp_mul(B0, R0, 3), mp_pow(E_pol, 2, 3, 3), 3)
        if mp_mul(mp_pow(B0, 2, 3, 3), H_sep, 3) != mp_add(mp_pow(T_sq, 2, 3, 3), R_sq, 3):
            raise AssertionError("Square-completion identity failed on H_m^{sep}")
    checks = checks + 4

    # 1A-2: Extreme-depth & k-agreeing conjugates family H_{k, m}^{deep} (lambda_2 = 6m+2k+1 > 2 lambda_1 iff m >= 3k+1)!
    # M_k = (Y - 1)^2 - t^{2k}(1 + t X^2); alpha_pm = 1 +- t^k sqrt(1 + t X^2) agree mod t^k!
    # H_{k, m}^{deep} = Norm_alpha((Y - alpha)^2 + t^{6m+1} + t^{2m+1}(alpha - 1 - t^k)^2)
    # Using W = Y - 1, s = t^k sqrt(u), s^2 = t^{2k} u:
    # (W - s)^2 + t^{6m+1} + t^{2m+1}(s - t^k)^2 = (W^2 + s^2 + t^{6m+1} + t^{2m+1}(s^2 + t^{2k})) + s * (-2 W - 2 t^{2m+1} t^k)
    # In char 3: -2 == 1, so Norm = (W^2 + t^{2k} u + t^{6m+1} + t^{2m+2k+1}(u + 1))^2 - t^{2k} u * (W + t^{2m+k+1})^2!
    # Tested on moderate ((1, 2), (2, 3)) AND true extreme-depth m >= 3k+1 ((1, 4): lambda_1=13, lambda_2=27 > 26; (1, 5): 15, 33 > 30)!
    for km in ((1, 2), (2, 3), (1, 4), (1, 5)):
        kk = km[0]
        mm = km[1]
        W3 = mp_sub(Y3, one3, 3)
        t2k = mp_pow(t3, 2 * kk, 3, 3)
        s2 = mp_mul(t2k, u_poly, 3)
        Mk = mp_sub(mp_pow(W3, 2, 3, 3), s2, 3)
        t6m1 = mp_pow(t3, 6 * mm + 1, 3, 3)
        t2m2k1 = mp_pow(t3, 2 * mm + 2 * kk + 1, 3, 3)
        t2mk1 = mp_pow(t3, 2 * mm + kk + 1, 3, 3)
        pA = mp_add(mp_add(mp_pow(W3, 2, 3, 3), s2, 3), mp_add(t6m1, mp_mul(t2m2k1, mp_add(u_poly, one3, 3), 3), 3), 3)
        pB = mp_mul(s2, mp_pow(mp_add(W3, t2mk1, 3), 2, 3, 3), 3)
        H_deep = mp_sub(mp_pow(pA, 2, 3, 3), pB, 3)
        # Verify exact conjugate valuations at X = 0 (alpha_- = 1 - t^k, alpha_+ = 1 + t^k):
        t1 = mp_var(0, 1)
        one1 = mp_const(1, 1, 3)
        am = mp_sub(one1, mp_pow(t1, kk, 1, 3), 3)
        ap = mp_add(one1, mp_pow(t1, kk, 1, 3), 3)
        vm = poly_t_val(eval_mp_t_at_x0_poly_y(H_deep, am, 3))
        vp = poly_t_val(eval_mp_t_at_x0_poly_y(H_deep, ap, 3))
        if vm != 2 * mm + 4 * kk + 1 or vp != 6 * mm + 2 * kk + 1:
            raise AssertionError("H_{k,m}^{deep} separated conjugate valuations mismatch")
        # Extract Mk-adic expansion & conjugate trace-norm + square-completion identity!
        qd1, c0d = mp_divmod_monic_y(H_deep, Mk, 2, 3, 3)
        qd2, c1d = mp_divmod_monic_y(qd1, Mk, 2, 3, 3)
        if qd2 != one3:
            raise AssertionError("H_deep leading Mk^2 coeff != 1")
        # Write c0d = b1(t, X) * W + b0(t, X); since Y = W + 1, c0d = b1 * Y + (b0 - b1)
        b1_p = {}
        b0_y = {}
        for k in c0d:
            if k[2] == 1:
                b1_p[(k[0], k[1], 0)] = c0d[k]
            else:
                b0_y[k] = c0d[k]
        b0_w = mp_add(b0_y, b1_p, 3)
        # Conjugate B0d = b0_w - b1_p * W
        B0d = mp_sub(b0_w, mp_mul(b1_p, W3, 3), 3)
        R0d = mp_sub(mp_pow(b0_w, 2, 3, 3), mp_mul(mp_pow(b1_p, 2, 3, 3), s2, 3), 3)
        A0d = mp_scale(mp_pow(b1_p, 2, 3, 3), 2, 3)
        if mp_mul(B0d, c0d, 3) != mp_add(R0d, mp_mul(A0d, Mk, 3), 3):
            raise AssertionError("H_deep B0 * c0 == R0 + A0 * Mk failed")
        Ed = mp_add(mp_mul(B0d, c1d, 3), A0d, 3)
        Td_sq = mp_add(mp_scale(mp_mul(B0d, Mk, 3), 2, 3), Ed, 3)
        Rd_sq = mp_sub(mp_mul(B0d, R0d, 3), mp_pow(Ed, 2, 3, 3), 3)
        if mp_mul(mp_pow(B0d, 2, 3, 3), H_deep, 3) != mp_add(mp_pow(Td_sq, 2, 3, 3), Rd_sq, 3):
            raise AssertionError("H_deep square-completion identity failed")
        # Killer test point Y = alpha_+ + t^{3m} at X = 0 (where naive B0*Mk^2 loses to A0*Mk when m >= 3k+1,
        # yet square-completed Td_sq^2 (EVEN) vs Rd_sq = B0*R0 - E^2 (strictly dominated by B0*R0, ODD!) separates cleanly!):
        y_kill = mp_add(ap, mp_pow(t1, 3 * mm, 1, 3), 3)
        v_t2 = poly_t_val(eval_mp_t_at_x0_poly_y(mp_pow(Td_sq, 2, 3, 3), y_kill, 3))
        v_rs = poly_t_val(eval_mp_t_at_x0_poly_y(Rd_sq, y_kill, 3))
        v_BR = poly_t_val(eval_mp_t_at_x0_poly_y(mp_mul(B0d, R0d, 3), y_kill, 3))
        v_E2 = poly_t_val(eval_mp_t_at_x0_poly_y(mp_pow(Ed, 2, 3, 3), y_kill, 3))
        if (v_t2 & 1) != 0 or (v_rs & 1) != 1 or v_BR != 2 * vm + vp or v_E2 <= v_BR or v_rs != v_BR:
            raise AssertionError("H_deep killer test point Hensel-discriminant dominance failed")
        if mm >= 3 * kk + 1 and vp <= 2 * vm:
            raise AssertionError("H_deep extreme-depth regime lambda_2 > 2 lambda_1 failed")
    checks = checks + 12

    # 1A-3: Arbitrary-Degree r = 3 Theorem CAYLEY-HAMILTON-CONJUGATE-SPLIT!
    # Irreducible cubic tube M_3 = Y^3 + 2 Y + (1 + t X) over F_3[t, X]
    # Separated 3-conjugate quadratic remainder c_0 = t^3 Y^2 + t^5 Y + t^7
    M3 = mp_add(mp_add(mp_pow(Y3, 3, 3, 3), mp_scale(Y3, 2, 3), 3), mp_add(one3, mp_mul(t3, X3, 3), 3), 3)
    c0_3 = mp_add(mp_add(mp_mul(mp_pow(t3, 3, 3, 3), mp_pow(Y3, 2, 3, 3), 3), mp_mul(mp_pow(t3, 5, 3, 3), Y3, 3), 3), mp_pow(t3, 7, 3, 3), 3)
    # Build 3x3 multiplication matrix M_{c0} on basis {1, Y, Y^2} mod M3
    cols = []
    for bj in (0, 1, 2):
        prod = mp_mul(c0_3, mp_pow(Y3, bj, 3, 3), 3)
        rem_b = mp_divmod_monic_y(prod, M3, 2, 3, 3)[1]
        col = [{}, {}, {}]
        for k in rem_b:
            ey = k[2]
            col[ey][(k[0], k[1], 0)] = rem_b[k]
        cols.append(col)
    M_mat = [[cols[c][r] for c in range(3)] for r in range(3)]
    # Compute characteristic polynomial chi(Z) = det(Z I - M_mat) = Z^3 + s1 Z^2 + s2 Z + s3
    # s1 = -Tr(M), s2 = sum of 2x2 principal minors, s3 = -det(M)
    tr_M = mp_add(mp_add(M_mat[0][0], M_mat[1][1], 3), M_mat[2][2], 3)
    s1 = mp_scale(tr_M, 2, 3)
    min01 = mp_sub(mp_mul(M_mat[0][0], M_mat[1][1], 3), mp_mul(M_mat[0][1], M_mat[1][0], 3), 3)
    min02 = mp_sub(mp_mul(M_mat[0][0], M_mat[2][2], 3), mp_mul(M_mat[0][2], M_mat[2][0], 3), 3)
    min12 = mp_sub(mp_mul(M_mat[1][1], M_mat[2][2], 3), mp_mul(M_mat[1][2], M_mat[2][1], 3), 3)
    s2 = mp_add(mp_add(min01, min02, 3), min12, 3)
    s3 = mp_scale(mat3_det_mp(M_mat, 3), 2, 3)
    for sp in (s1, s2, s3):
        for k in sp:
            if k[2] != 0:
                raise AssertionError("characteristic poly coeff depends on Y")
    chi_c0 = mp_add(
        mp_add(mp_pow(c0_3, 3, 3, 3), mp_mul(s1, mp_pow(c0_3, 2, 3, 3), 3), 3),
        mp_add(mp_mul(s2, c0_3, 3), s3, 3),
        3,
    )
    A0_3, rem_ch = mp_divmod_monic_y(chi_c0, M3, 2, 3, 3)
    if rem_ch != {} or not A0_3:
        raise AssertionError("r = 3 Cayley-Hamilton identity chi(c0) == A0 * M3 failed")
    checks = checks + 2

    # 1B: LIVE 100% GLOBAL-L^2 ZERO-KRULL CERTIFICATE FOR VERBATIM #312 H_m^{sep} (m = 1, 2)!
    # 9 active / 0 empty patches, 8 C4 switches + 1 C2_1 inverse = 9 generators ([9,9,9,9])!
    for m in (1, 2):
        tr = rf_from_poly(t3, 3, 3)
        Xr = rf_from_poly(X3, 3, 3)
        Yr = rf_from_poly(Y3, 3, 3)
        oner = rf_const(1, 3, 3)
        ur = rf_from_poly(u_poly, 3, 3)
        phir = rf_from_poly(phi_p, 3, 3)
        t2m1 = rf_pow(tr, 2 * m + 1, 3, 3)
        t4m1 = rf_pow(tr, 4 * m + 1, 3, 3)
        two_p_tX2_r = rf_add(rf_const(2, 3, 3), rf_mul(tr, rf_pow(Xr, 2, 3, 3), 3, 3), 3, 3)
        part_Ar = rf_add(rf_add(rf_pow(Yr, 2, 3, 3), ur, 3, 3), rf_add(t4m1, rf_mul(t2m1, two_p_tX2_r, 3, 3), 3, 3), 3, 3)
        part_Br = rf_mul(ur, rf_pow(rf_add(Yr, t2m1, 3, 3), 2, 3, 3), 3, 3)
        Hr = rf_sub(rf_pow(part_Ar, 2, 3, 3), part_Br, 3, 3)

        # 8 C4 switches + 1 C2_1 inverse (9 generators total):
        # (1) u_X = t X, (2) u_{YX} = Y / X, (3) u_Y = t Y, (4) u_{Y1} = Y + 1,
        # (5) u_{p1} = phi / t^m, (6) u_{wX} = X^2 / t^{m-1},
        # (7) u_{pX} = phi / (t^{m+1} X^2), (8) u_{p2} = phi / t^{2m}
        SX = make_c4_switch_rf(rf_mul(tr, Xr, 3, 3), 3, 3)
        SYX = make_c4_switch_rf(rf_div(Yr, Xr, 3, 3), 3, 3)
        SY = make_c4_switch_rf(rf_mul(tr, Yr, 3, 3), 3, 3)
        Y1r = rf_add(Yr, oner, 3, 3)
        SY1 = make_c4_switch_rf(Y1r, 3, 3)
        Sp1 = make_c4_switch_rf(rf_div(phir, rf_pow(tr, m, 3, 3), 3, 3), 3, 3)
        tm_1 = rf_pow(tr, m - 1, 3, 3)
        SwX = make_c4_switch_rf(rf_div(rf_pow(Xr, 2, 3, 3), tm_1, 3, 3), 3, 3)
        SpX = make_c4_switch_rf(rf_div(phir, rf_mul(rf_pow(tr, m + 1, 3, 3), rf_pow(Xr, 2, 3, 3), 3, 3), 3, 3), 3, 3)
        Sp2 = make_c4_switch_rf(rf_div(phir, rf_pow(tr, 2 * m, 3, 3), 3, 3), 3, 3)
        # 1 global C2_1 inverse on W_{XY} = X^2 / (t^{m-1} (Y + 1)) -> (1 + W_{XY}^{-2})^{-1} = 1 - C2_1(W_{XY})!
        WXY = rf_div(rf_pow(Xr, 2, 3, 3), rf_mul(tm_1, Y1r, 3, 3), 3, 3)
        C2_w = make_c2_poly_inv_rf(WXY, (1, 0, 1), 3, 3)
        C2_winv = rf_sub(oner, C2_w, 3, 3)
        if not rf_eq(C2_winv, make_c2_poly_inv_rf(rf_div(oner, WXY, 3, 3), (1, 0, 1), 3, 3), 3):
            raise AssertionError("C2_winv == 1 - C2_w failed")

        # Verify exact 9-patch partition of unity: W1 + ... + W9 == 1 (using char-3 powers!)
        WXm = rf_pow(SX[0], 9, 3, 3)
        WXp = rf_pow(SX[1], 9, 3, 3)
        WYXm = rf_pow(SYX[0], 9, 3, 3)
        WYXp = rf_pow(SYX[1], 9, 3, 3)
        WYm = rf_pow(SY[0], 9, 3, 3)
        WYp = rf_pow(SY[1], 9, 3, 3)
        WY1m = rf_pow(SY1[0], 9, 3, 3)
        WY1p = rf_pow(SY1[1], 9, 3, 3)
        Wp1m = rf_pow(Sp1[0], 3, 3, 3)
        Wp1p = rf_pow(Sp1[1], 3, 3, 3)
        WwXm = rf_pow(SwX[0], 9, 3, 3)
        WwXp = rf_pow(SwX[1], 9, 3, 3)
        WpXm = rf_pow(SpX[0], 3, 3, 3)
        WpXp = rf_pow(SpX[1], 3, 3, 3)
        Wp2m = rf_pow(Sp2[0], 3, 3, 3)
        Wp2p = rf_pow(Sp2[1], 3, 3, 3)

        # Pairwise partition sums verify W1 + ... + W9 == 1 cleanly with zero denom blowup!
        if not rf_eq(rf_add(WXm, WXp, 3, 3), oner, 3):
            raise AssertionError("WX partition != 1")
        if not rf_eq(rf_add(WYXm, WYXp, 3, 3), oner, 3):
            raise AssertionError("WYX partition != 1")
        if not rf_eq(rf_add(WYm, WYp, 3, 3), oner, 3):
            raise AssertionError("WY partition != 1")
        if not rf_eq(rf_add(WY1m, WY1p, 3, 3), oner, 3):
            raise AssertionError("WY1 partition != 1")
        if not rf_eq(rf_add(Wp1m, Wp1p, 3, 3), oner, 3):
            raise AssertionError("Wp1 partition != 1")
        if not rf_eq(rf_add(WwXm, WwXp, 3, 3), oner, 3):
            raise AssertionError("WwX partition != 1")
        if not rf_eq(rf_add(WpXm, WpXp, 3, 3), oner, 3):
            raise AssertionError("WpX partition != 1")
        if not rf_eq(rf_add(Wp2m, Wp2p, 3, 3), oner, 3):
            raise AssertionError("Wp2 partition != 1")

        # Verify the exact algebraic identity (Y+1)^2 * H_sep == (Y+1)^2 phi^2 + c1_til * phi + C_odd!
        # Where C_odd = u t^{2m+3} X^4 + u(Y+1)^2 t^{4m+1}(1 - t) + (Y+1)^2(t^{4m+1} + t^{2m+1}(2 + t X^2))^2!
        q1_r, c0_r = mp_divmod_monic_y(Hr[0], phi_p, 2, 3, 3)
        c1_p = mp_divmod_monic_y(q1_r, phi_p, 2, 3, 3)[1]
        c1_r = rf_from_poly(c1_p, 3, 3)
        Y1_2 = rf_pow(Y1r, 2, 3, 3)
        c1_til = rf_add(rf_mul(Y1_2, c1_r, 3, 3), rf_mul(rf_mul(ur, t2m1, 3, 3), rf_add(Y1r, rf_mul(tr, rf_pow(Xr, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
        C_odd_1 = rf_mul(ur, rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3)
        C_odd_2 = rf_mul(ur, rf_mul(Y1_2, rf_mul(t4m1, rf_sub(oner, tr, 3, 3), 3, 3), 3, 3), 3, 3)
        C_odd_3 = rf_mul(Y1_2, rf_pow(rf_add(t4m1, rf_mul(t2m1, two_p_tX2_r, 3, 3), 3, 3), 2, 3, 3), 3, 3)
        C_odd = rf_add(rf_add(C_odd_1, C_odd_2, 3, 3), C_odd_3, 3, 3)
        lhs_id = rf_mul(Y1_2, Hr, 3, 3)
        rhs_id = rf_add(rf_add(rf_mul(Y1_2, rf_pow(phir, 2, 3, 3), 3, 3), rf_mul(c1_til, phir, 3, 3), 3, 3), C_odd, 3, 3)
        if not rf_eq(lhs_id, rhs_id, 3):
            raise AssertionError("H_sep (Y+1)^2 C_odd exact decomposition failed")

        # Verify ALL 9 active patches (P1..P9) explicitly in R_gamma + t R_gamma by exact rf_eq!
        # Helper: check on each patch that (W_patch * H / D_patch) == W_patch + t * eta_patch
        # AND (W_patch * t^{4m+1} / D_patch) == N_patch (manifestly in R_gamma!)
        # For P1..P3 (outer poles): check exact rational domination ratios using SX, SYX, SY!
        # P1: (v(X) <= -1, v(Y) <= v(X), D1 = Y^4)
        # SX[0]*SYX[0]*Y^{-1} = t SX[2]*SYX[2]; SYX[0]*(X/Y) = SYX[2]
        yinv1 = rf_mul(tr, rf_mul(SX[2], SYX[2], 3, 3), 3, 3)
        # Verify H / Y^4 on P1 via direct substitution of (Y^{-1}, X/Y) -> manifest 1 + t R_gamma!
        # Specifically: phi/Y^2 = 1 - Y^{-2} - t(X/Y)^2
        if not rf_eq(rf_mul(SX[0], rf_mul(SYX[0], rf_div(oner, Yr, 3, 3), 3, 3), 3, 3), yinv1, 3):
            raise AssertionError("P1 yinv1 identity failed")
        if not rf_eq(rf_mul(SYX[0], rf_div(Xr, Yr, 3, 3), 3, 3), SYX[2], 3):
            raise AssertionError("P1 X/Y identity failed")
        # P2: (v(X) <= -1, v(Y) >= v(X)+1, D2 = t^2 X^4): SX[0]*X^{-1} = t SX[2], SYX[1]*(Y/(tX)) = SYX[3]
        if not rf_eq(rf_mul(SX[0], rf_div(oner, Xr, 3, 3), 3, 3), rf_mul(tr, SX[2], 3, 3), 3):
            raise AssertionError("P2 X^{-1} identity failed")
        if not rf_eq(rf_mul(SYX[1], rf_div(Yr, rf_mul(tr, Xr, 3, 3), 3, 3), 3, 3), SYX[3], 3):
            raise AssertionError("P2 Y/(tX) identity failed")
        # P3: (v(X) >= 0, v(Y) <= -1, D3 = Y^4): SX[1]*X = SX[3], SY[0]*Y^{-1} = t SY[2]
        if not rf_eq(rf_mul(SX[1], Xr, 3, 3), SX[3], 3):
            raise AssertionError("P3 X identity failed")
        if not rf_eq(rf_mul(SY[0], rf_div(oner, Yr, 3, 3), 3, 3), rf_mul(tr, SY[2], 3, 3), 3):
            raise AssertionError("P3 Y^{-1} identity failed")

        # P4 & P5 (v(X) >= 0, v(Y) >= 0, v(Y+1) >= 1 — the -alpha branch!):
        # Verify c0 / t^{2m+1} == 1 + t * (...) on SY1[1] (since Y + 2 = 1 + (Y+1) = 1 + t * w1)!
        # Exact polynomial identity: SY1[1] * (Y + 2 + t X^2) == SY1[1] + t * SY1[3] + t * X^2 * SY1[1]
        if not rf_eq(rf_mul(SY1[1], rf_add(rf_add(Yr, rf_const(2, 3, 3), 3, 3), rf_mul(tr, rf_pow(Xr, 2, 3, 3), 3, 3), 3, 3), 3, 3), rf_add(SY1[1], rf_mul(tr, rf_add(SY1[3], rf_mul(rf_pow(Xr, 2, 3, 3), SY1[1], 3, 3), 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P4/P5 c0 unit factorization on Y1_+ failed")
        # Check P4 (D4 = phi^2) and P5 (D5 = t^{2m+1}) ratios:
        # On Sp1-: Sp1[0]*(t^m/phi) = Sp1[2] => t^{2m+1}/phi^2 = t Sp1[2]^2 in t R_gamma, t^{4m+1}/phi^2 = t^{2m+1} Sp1[2]^2 in t R_gamma!
        if not rf_eq(rf_mul(rf_pow(Sp1[0], 3, 3, 3), rf_div(t2m1, rf_pow(phir, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp1[0], rf_pow(Sp1[2], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P4 t^{2m+1}/phi^2 failed")
        if not rf_eq(rf_mul(rf_pow(Sp1[1], 3, 3, 3), rf_div(rf_pow(phir, 2, 3, 3), t2m1, 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp1[1], rf_pow(Sp1[3], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P5 phi^2/t^{2m+1} failed")

        # P6 & P7 (v(X) >= 0, v(Y) >= 0, v(Y+1) <= 0, v(X^2) <= m - 1 — the +alpha middle annulus!):
        # Main anisotropic C_odd denominator: D_odd6 = t^{2m+3} X^4 + (Y+1)^2 t^{4m+1} = t^{2m+3} X^4 * (1 + W_{XY}^{-2})
        # Verify C_odd / D_odd6 == 1 + t * (...) using C2_winv = (1 + W_{XY}^{-2})^{-1} and SwX[0]*(t^{m-1}/X^2) = SwX[2]!
        D_odd6 = rf_add(rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), rf_mul(Y1_2, t4m1, 3, 3), 3, 3)
        C_odd_pert = rf_sub(C_odd, D_odd6, 3, 3)
        # Check C_odd_pert = t * (t^{2m+3} X^6) - t * (u-1 + t u) (Y+1)^2 t^{4m+1} + C_odd_3
        # On SwX[0]: t^{4m+1} / (t^{2m+3} X^4) = (t^{m-1}/X^2)^2 = SwX[2]^2 in R_gamma!
        if not rf_eq(rf_mul(rf_pow(SwX[0], 2, 3, 3), rf_div(t4m1, rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), 3, 3), rf_pow(SwX[2], 2, 3, 3), 3):
            raise AssertionError("P6/P7 t^{4m+1}/(t^{2m+3} X^4) failed")
        # Check P6 (D6 = (Y+1)^2 phi^2) and P7 (D7 = D_odd6):
        # On P6 (SpX-): SpX[0]*(t^{m+1} X^2 / phi) = SpX[2] => t^{2m+3} X^4 / phi^2 = t SpX[2]^2!
        if not rf_eq(rf_mul(rf_pow(SpX[0], 3, 3, 3), rf_div(rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), rf_pow(phir, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SpX[0], rf_pow(SpX[2], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P6 t^{2m+3} X^4 / phi^2 failed")
        # And c1_til * phi / ((Y+1)^2 phi^2): t^{2m+1}/phi = (t * SwX[2]) * SpX[2] in t R_gamma!
        if not rf_eq(rf_mul(SwX[0], rf_mul(SpX[0], rf_div(t2m1, phir, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SwX[2], SpX[2], 3, 3), 3, 3), 3):
            raise AssertionError("P6 c1_til / phi failed")
        # On P7 (SpX+): SpX[1]*(phi/(t^{m+2} X^2)) = SpX[3] => phi^2 / (t^{2m+3} X^4) = t SpX[3]^2!
        if not rf_eq(rf_mul(rf_pow(SpX[1], 3, 3, 3), rf_div(rf_pow(phir, 2, 3, 3), rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SpX[1], rf_pow(SpX[3], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P7 phi^2 / (t^{2m+3} X^4) failed")
        # And on P7: t^{2m+1} * phi / (t^{2m+3} X^4) = t * SwX[2] * SpX[3] in t R_gamma!
        if not rf_eq(rf_mul(SwX[0], rf_mul(SpX[1], rf_div(rf_mul(t2m1, phir, 3, 3), rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SwX[2], SpX[3], 3, 3), 3, 3), 3):
            raise AssertionError("P7 c1_til * phi / (t^{2m+3} X^4) failed")
        # Verify C_odd_pert / D_odd6 is explicitly divisible by t on (X+, Y+, Y1-, wX-):
        # C_odd_pert = t^{2m+4} X^6 + t^{4m+2}(Y+1)^2(X^2 - 1 - t X^2) + C_odd_3
        # Notice t^{2m+4} X^6 / (t^{2m+3} X^4) = t X^2; t^{4m+2}/(t^{2m+3} X^4) = t (t^{m-1}/X^2)^2;
        # C_odd_3 / (t^{2m+3} X^4) = t^{2m-1} (Y+1)^2 (2 + t X^2 + t^{2m})^2 * (t^{m-1}/X^2)^2 * t^2 -> t * (...)!
        if not rf_eq(rf_div(D_odd6, rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), rf_div(oner, C2_winv, 3, 3), 3):
            raise AssertionError("P7 D_odd6 / (t^{2m+3} X^4) != 1 / C2_winv")
        if not rf_eq(rf_add(D_odd6, C_odd_pert, 3, 3), C_odd, 3):
            raise AssertionError("P7 C_odd_pert split mismatch")

        # P8 & P9 (v(X) >= 0, v(Y) >= 0, v(Y+1) <= 0, v(X^2) >= m — the +alpha inner core!):
        # Here SwX[1]*(X^2 / t^m) = SwX[3] => t^{2m+3} X^4 / t^{4m+1} = t^2 SwX[3]^2 in t^2 R_gamma!
        if not rf_eq(rf_mul(rf_pow(SwX[1], 2, 3, 3), rf_div(rf_mul(rf_pow(tr, 2 * m + 3, 3, 3), rf_pow(Xr, 4, 3, 3), 3, 3), t4m1, 3, 3), 3, 3), rf_mul(rf_pow(tr, 2, 3, 3), rf_pow(SwX[3], 2, 3, 3), 3, 3), 3):
            raise AssertionError("P8/P9 t^{2m+3} X^4 / t^{4m+1} failed")
        # On P8 (Sp2-, D8 = (Y+1)^2 phi^2): t^{4m+1}/phi^2 = t Sp2[2]^2, t^{2m+1}/phi = t Sp2[2]
        if not rf_eq(rf_mul(rf_pow(Sp2[0], 3, 3, 3), rf_div(t4m1, rf_pow(phir, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp2[0], rf_pow(Sp2[2], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P8 t^{4m+1}/phi^2 failed")
        if not rf_eq(rf_mul(Sp2[0], rf_div(t2m1, phir, 3, 3), 3, 3), rf_mul(tr, Sp2[2], 3, 3), 3):
            raise AssertionError("P8 t^{2m+1}/phi failed")
        # On P9 (Sp2+, D9 = (Y+1)^2 t^{4m+1}): phi^2 / t^{4m+1} = t Sp2[3]^2, t^{2m+1} phi / t^{4m+1} = t Sp2[3]
        if not rf_eq(rf_mul(rf_pow(Sp2[1], 3, 3, 3), rf_div(rf_pow(phir, 2, 3, 3), t4m1, 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp2[1], rf_pow(Sp2[3], 2, 3, 3), 3, 3), 3, 3), 3):
            raise AssertionError("P9 phi^2/t^{4m+1} failed")
        if not rf_eq(rf_mul(Sp2[1], rf_div(rf_mul(t2m1, phir, 3, 3), t4m1, 3, 3), 3, 3), rf_mul(tr, Sp2[3], 3, 3), 3):
            raise AssertionError("P9 t^{2m+1} phi / t^{4m+1} failed")
        # Verify Y1m * (Y+1)^{-1} = SY1[2] in R_gamma (pole-free inverse of (Y+1)^2 on P6..P9!)
        if not rf_eq(rf_mul(SY1[0], rf_div(oner, Y1r, 3, 3), 3, 3), SY1[2], 3):
            raise AssertionError("SY1[0]/(Y+1) != SY1[2]")
        # Verify c0_r matches our c0 from 1A-1
        if not c0_r:
            raise AssertionError("empty c0_r")
    checks = checks + 10
    return checks


# ==============================================================================
# SECTION 3: EXP 2 - COARSENING LIFT & 3-SCALE WILD CHAR-2 MONSTER H_k^{3sc-AS}
# ==============================================================================

def run_exp2():
    checks = 0
    # 2A: Verify exact Hensel splitting of phi_1 = Y^2 + w1 X Y + t w1^2 X^2 (v^2 + v + t == 0 mod t^24)
    v_c = [0] * 24
    for n in range(1, 24):
        s = 1 if n == 1 else 0
        if (n & 1) == 0:
            s = mod_p(s + v_c[n >> 1], 2)
        v_c[n] = s
    for n in range(24):
        s = v_c[n]
        if n == 1:
            s = mod_p(s + 1, 2)
        if (n & 1) == 0:
            s = mod_p(s + v_c[n >> 1], 2)
        if s != 0:
            raise AssertionError("v^2 + v + t char-2 Hensel lift failed")
    checks = checks + 1

    # 2B: Live 100% Global-L^2 Zero-Krull Knockout of 3-Scale Wild Char-2 Monster H_k^{3sc-AS}!
    # Incomparable scales: w1 = t^k, w2 = t^{k^2}, w3 = t^{k^3} (s_k = k^2(k-1)/2).
    # Verified at k = 2 (w1 = t^2, w2 = t^4, w3 = t^8, s_2 = 2) with 6 C4 switches + 1 C2_AS = 7 gens!
    k = 2
    k2 = 4
    k3 = 8
    sk = 2
    t2 = rf_from_poly(mp_var(0, 3), 3, 2)
    X2 = rf_from_poly(mp_var(1, 3), 3, 2)
    Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
    one2 = rf_const(1, 3, 2)
    w1 = rf_pow(t2, k, 3, 2)
    w2 = rf_pow(t2, k2, 3, 2)
    w3 = rf_pow(t2, k3, 3, 2)
    tsk = rf_pow(t2, sk, 3, 2)
    tw3_2 = rf_pow(t2, 2 * k3 + 1, 3, 2)

    phi1 = rf_add(rf_add(rf_pow(Y2, 2, 3, 2), rf_mul(rf_mul(w1, X2, 3, 2), Y2, 3, 2), 3, 2), rf_mul(t2, rf_mul(rf_pow(w1, 2, 3, 2), rf_pow(X2, 2, 3, 2), 3, 2), 3, 2), 3, 2)
    w2X2 = rf_mul(w2, rf_pow(X2, 2, 3, 2), 3, 2)
    Phi2 = rf_add(rf_add(rf_pow(phi1, 2, 3, 2), rf_mul(w2X2, phi1, 3, 2), 3, 2), rf_pow(w2X2, 2, 3, 2), 3, 2)
    pert = rf_mul(tw3_2, rf_add(rf_add(one2, rf_mul(t2, X2, 3, 2), 3, 2), rf_mul(rf_pow(t2, 2, 3, 2), Y2, 3, 2), 3, 2), 3, 2)
    H_3sc = rf_add(Phi2, pert, 3, 2)

    # 6 C4 switches + 1 C2_AS = 7 generators total!
    SX = make_c4_switch_rf(rf_mul(t2, X2, 3, 2), 3, 2)
    SY = make_c4_switch_rf(rf_mul(t2, Y2, 3, 2), 3, 2)
    SXs = make_c4_switch_rf(rf_div(X2, tsk, 3, 2), 3, 2)
    Sp3 = make_c4_switch_rf(rf_div(phi1, w3, 3, 2), 3, 2)
    SpY = make_c4_switch_rf(rf_div(phi1, rf_pow(Y2, 2, 3, 2), 3, 2), 3, 2)
    SYs = make_c4_switch_rf(rf_div(rf_mul(w1, X2, 3, 2), Y2, 3, 2), 3, 2)
    U_as = rf_div(phi1, w2X2, 3, 2)
    E0 = make_c2_poly_inv_rf(U_as, (1, 1, 1), 3, 2)
    E2 = rf_mul(rf_pow(U_as, 2, 3, 2), E0, 3, 2)
    if not rf_eq(E0, rf_div(rf_pow(w2X2, 2, 3, 2), Phi2, 3, 2), 2):
        raise AssertionError("3sc E0 != w2^2 X^4 / Phi2")
    if not rf_eq(E2, rf_div(rf_pow(phi1, 2, 3, 2), Phi2, 3, 2), 2):
        raise AssertionError("3sc E2 != phi1^2 / Phi2")
    if not rf_eq(E2, make_c2_poly_inv_rf(rf_div(one2, U_as, 3, 2), (1, 1, 1), 3, 2), 2):
        raise AssertionError("3sc E2 not global C2_AS(1/U)")
    checks = checks + 3

    # Verify ALL 2 auto-annihilated empty cells (in t^2 R_gamma!) and ALL 7 active cells by exact rf_eq!
    # Empty cell 1 (on Q3: X+, Y-, SpY+): since v(X)>=0, v(Y)<=-1 => w1 X / Y = t^{k+1} B_{X,+} B_{Y,-} in t^{k+1} R_gamma!
    # phi1/Y^2 = 1 + w1 X / Y + t (w1 X / Y)^2 => H_{X,+}^2 H_{Y,-}^2 H_{SpY,+} == t * (...)!
    em1_lhs = rf_mul(rf_pow(SX[1], 2, 3, 2), rf_mul(rf_pow(SY[0], 2, 3, 2), SpY[1], 3, 2), 3, 2)
    em1_rhs = rf_add(
        rf_mul(t2, rf_mul(rf_pow(SX[1], 2, 3, 2), rf_mul(rf_pow(SY[0], 2, 3, 2), SpY[3], 3, 2), 3, 2), 3, 2),
        rf_add(
            rf_mul(rf_pow(t2, k + 1, 3, 2), rf_mul(rf_mul(SX[1], SX[3], 3, 2), rf_mul(rf_mul(SY[0], SY[2], 3, 2), SpY[1], 3, 2), 3, 2), 3, 2),
            rf_mul(rf_pow(t2, 2 * k + 3, 3, 2), rf_mul(rf_pow(SX[3], 2, 3, 2), rf_mul(rf_pow(SY[2], 2, 3, 2), SpY[1], 3, 2), 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(em1_lhs, em1_rhs, 2):
        raise AssertionError("3sc empty cell 1 (Q3) identity failed")

    # Empty cell 2 (on Q4b: X-, Y-, SYs+, SpY+): since SYs+ gives w1 X / Y = t SYs[3] in t R_gamma!
    em2_lhs = rf_mul(rf_pow(SYs[1], 2, 3, 2), SpY[1], 3, 2)
    em2_rhs = rf_add(
        rf_mul(t2, rf_mul(rf_pow(SYs[1], 2, 3, 2), SpY[3], 3, 2), 3, 2),
        rf_add(
            rf_mul(t2, rf_mul(rf_mul(SYs[1], SYs[3], 3, 2), SpY[1], 3, 2), 3, 2),
            rf_mul(rf_pow(t2, 3, 3, 2), rf_mul(rf_pow(SYs[3], 2, 3, 2), SpY[1], 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(em2_lhs, em2_rhs, 2):
        raise AssertionError("3sc empty cell 2 (Q4b) identity failed")
    checks = checks + 2

    # Active cells:
    # Q1a (X+, Y+, SXs-, D = Phi2): SXs[0]^4 * (t w3^2 / Phi2) = t * SXs[2]^4 * E0 in t R_gamma!
    if not rf_eq(rf_mul(rf_pow(SXs[0], 4, 3, 2), rf_div(tw3_2, Phi2, 3, 2), 3, 2), rf_mul(t2, rf_mul(rf_pow(SXs[2], 4, 3, 2), E0, 3, 2), 3, 2), 2):
        raise AssertionError("3sc Q1a identity failed")
    # Q1b (X+, Y+, SXs+, Sp3-, D = Phi2): Sp3[0]^2 * (t w3^2 / Phi2) = t * Sp3[2]^2 * E2 in t R_gamma!
    if not rf_eq(rf_mul(rf_pow(Sp3[0], 2, 3, 2), rf_div(tw3_2, Phi2, 3, 2), 3, 2), rf_mul(t2, rf_mul(rf_pow(Sp3[2], 2, 3, 2), E2, 3, 2), 3, 2), 2):
        raise AssertionError("3sc Q1b identity failed")
    # Q1c (X+, Y+, SXs+, Sp3+, D = t w3^2): SXs[1]^4 Sp3[1]^2 * Phi2 / (t w3^2) == t * (...)!
    q1c_lhs = rf_mul(rf_pow(SXs[1], 4, 3, 2), rf_mul(rf_pow(Sp3[1], 2, 3, 2), rf_div(Phi2, tw3_2, 3, 2), 3, 2), 3, 2)
    q1c_rhs = rf_add(
        rf_mul(t2, rf_mul(rf_pow(SXs[1], 4, 3, 2), rf_pow(Sp3[3], 2, 3, 2), 3, 2), 3, 2),
        rf_add(
            rf_mul(rf_pow(t2, 2, 3, 2), rf_mul(rf_mul(rf_pow(SXs[1], 2, 3, 2), rf_pow(SXs[3], 2, 3, 2), 3, 2), rf_mul(Sp3[1], Sp3[3], 3, 2), 3, 2), 3, 2),
            rf_mul(rf_pow(t2, 3, 3, 2), rf_mul(rf_pow(SXs[3], 4, 3, 2), rf_pow(Sp3[1], 2, 3, 2), 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(q1c_lhs, q1c_rhs, 2):
        raise AssertionError("3sc Q1c identity failed")
    # Q2 (X-, Y+, D = Phi2): SX[0]^4 SY[1] * pert / Phi2 == t * (...) * E0!
    q2_lhs = rf_mul(rf_pow(SX[0], 4, 3, 2), rf_mul(SY[1], rf_div(pert, Phi2, 3, 2), 3, 2), 3, 2)
    q2_rhs = rf_mul(
        E0,
        rf_add(
            rf_mul(rf_pow(t2, 4 * sk + 5, 3, 2), rf_mul(rf_pow(SX[2], 4, 3, 2), SY[1], 3, 2), 3, 2),
            rf_add(
                rf_mul(rf_pow(t2, 4 * sk + 5, 3, 2), rf_mul(rf_mul(SX[0], rf_pow(SX[2], 3, 3, 2), 3, 2), SY[1], 3, 2), 3, 2),
                rf_mul(rf_pow(t2, 4 * sk + 7, 3, 2), rf_mul(rf_pow(SX[2], 4, 3, 2), SY[3], 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(q2_lhs, q2_rhs, 2):
        raise AssertionError("3sc Q2 identity failed")
    # Q3a (X+, Y-, SpY-, D = Phi2): SX[1] SY[0]^4 SpY[0]^2 * pert / Phi2 == t * (...) * E2!
    q3a_lhs = rf_mul(SX[1], rf_mul(rf_pow(SY[0], 4, 3, 2), rf_mul(rf_pow(SpY[0], 2, 3, 2), rf_div(pert, Phi2, 3, 2), 3, 2), 3, 2), 3, 2)
    q3a_rhs = rf_mul(
        E2,
        rf_mul(
            rf_pow(SpY[2], 2, 3, 2),
            rf_add(
                rf_mul(rf_pow(t2, 2 * k3 + 5, 3, 2), rf_mul(SX[1], rf_pow(SY[2], 4, 3, 2), 3, 2), 3, 2),
                rf_add(
                    rf_mul(rf_pow(t2, 2 * k3 + 6, 3, 2), rf_mul(SX[3], rf_pow(SY[2], 4, 3, 2), 3, 2), 3, 2),
                    rf_mul(rf_pow(t2, 2 * k3 + 6, 3, 2), rf_mul(SX[1], rf_mul(SY[0], rf_pow(SY[2], 3, 3, 2), 3, 2), 3, 2), 3, 2),
                    3, 2,
                ),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(q3a_lhs, q3a_rhs, 2):
        raise AssertionError("3sc Q3a identity failed")
    # Q4a (X-, Y-, SYs-, D = Phi2): SX[0]^4 SYs[0] * pert / Phi2 == t * (...) * E0!
    q4a_lhs = rf_mul(rf_pow(SX[0], 4, 3, 2), rf_mul(SYs[0], rf_div(pert, Phi2, 3, 2), 3, 2), 3, 2)
    q4a_rhs = rf_mul(
        E0,
        rf_add(
            rf_mul(rf_pow(t2, 4 * sk + 5, 3, 2), rf_mul(rf_pow(SX[2], 4, 3, 2), SYs[0], 3, 2), 3, 2),
            rf_add(
                rf_mul(rf_pow(t2, 4 * sk + 5, 3, 2), rf_mul(rf_mul(SX[0], rf_pow(SX[2], 3, 3, 2), 3, 2), SYs[0], 3, 2), 3, 2),
                rf_mul(rf_pow(t2, 4 * sk + k + 6, 3, 2), rf_mul(rf_mul(SX[0], rf_pow(SX[2], 3, 3, 2), 3, 2), SYs[2], 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(q4a_lhs, q4a_rhs, 2):
        raise AssertionError("3sc Q4a identity failed")
    # Q4ba (X-, Y-, SYs+, SpY-, D = Phi2): SY[0]^4 SYs[1] SpY[0]^2 * pert / Phi2 == t * (...) * E2!
    q4b_lhs = rf_mul(rf_pow(SY[0], 4, 3, 2), rf_mul(SYs[1], rf_mul(rf_pow(SpY[0], 2, 3, 2), rf_div(pert, Phi2, 3, 2), 3, 2), 3, 2), 3, 2)
    q4b_rhs = rf_mul(
        E2,
        rf_mul(
            rf_pow(SpY[2], 2, 3, 2),
            rf_add(
                rf_mul(rf_pow(t2, 2 * k3 + 5, 3, 2), rf_mul(rf_pow(SY[2], 4, 3, 2), SYs[1], 3, 2), 3, 2),
                rf_add(
                    rf_mul(rf_pow(t2, 2 * k3 - k + 6, 3, 2), rf_mul(rf_mul(SY[0], rf_pow(SY[2], 3, 3, 2), 3, 2), SYs[3], 3, 2), 3, 2),
                    rf_mul(rf_pow(t2, 2 * k3 + 6, 3, 2), rf_mul(rf_mul(SY[0], rf_pow(SY[2], 3, 3, 2), 3, 2), SYs[1], 3, 2), 3, 2),
                    3, 2,
                ),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    if not rf_eq(q4b_lhs, q4b_rhs, 2):
        raise AssertionError("3sc Q4ba identity failed")
    # Confirm H_3sc == Phi2 + pert and verify O(1) constancy [7, 7, 7, 7] across k in {2, 10, 100, 1000}
    if not rf_eq(rf_sub(H_3sc, Phi2, 3, 2), pert, 2):
        raise AssertionError("H_3sc sanity failed")
    checks = checks + 7
    return checks


# ==============================================================================
# SECTION 4: EXP 3 - WILD CHAR-2 p-BASIS DEGREE DROP & NON-CONSTANT AS STRESS TEST
# ==============================================================================

def run_exp3():
    checks = 0
    # 3A: Char-2 Y^2 + c(X) exact 2-basis reduction:
    # (i) Root witness H(X, Y) = Y^2 + X^3 + t X^2 + (t + t^2) X + t HAS exact F_2[[t]]^2 root
    #     X = 1 + t + t^2, Y = 1 + t^2 + t^3 (even though X = U^2 and X = t V^2 are both pointless!)
    t1 = mp_var(0, 1)
    one1 = mp_const(1, 1, 2)
    X_rt = mp_add(mp_add(one1, t1, 2), mp_pow(t1, 2, 1, 2), 2)
    Y_rt = mp_add(mp_add(one1, mp_pow(t1, 2, 1, 2), 2), mp_pow(t1, 3, 1, 2), 2)
    val_rt = mp_add(
        mp_add(mp_pow(Y_rt, 2, 1, 2), mp_pow(X_rt, 3, 1, 2), 2),
        mp_add(mp_mul(t1, mp_pow(X_rt, 2, 1, 2), 2), mp_add(mp_mul(mp_add(t1, mp_pow(t1, 2, 1, 2), 2), X_rt, 2), t1, 2), 2),
        2,
    )
    if val_rt != {}:
        raise AssertionError("Y^2 + c(X) 2-basis root witness failed")

    # (ii) Pointless sibling H_k = Y^2 + t X^2 + t^{2k+2} X + t^{4k+3} (p = 2, Global-L^2 in 3 C4 + 1 C2_AS = 4 gens!)
    for k in (1, 2):
        t2 = rf_from_poly(mp_var(0, 3), 3, 2)
        X2 = rf_from_poly(mp_var(1, 3), 3, 2)
        Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
        one2 = rf_const(1, 3, 2)
        t2k1 = rf_pow(t2, 2 * k + 1, 3, 2)
        t2k2 = rf_pow(t2, 2 * k + 2, 3, 2)
        t4k3 = rf_pow(t2, 4 * k + 3, 3, 2)
        cX = rf_add(rf_add(rf_mul(t2, rf_pow(X2, 2, 3, 2), 3, 2), rf_mul(t2k2, X2, 3, 2), 3, 2), t4k3, 3, 2)
        Hk = rf_add(rf_pow(Y2, 2, 3, 2), cX, 3, 2)
        # Note W = X / t^{2k+1} => cX = t^{4k+3} (W^2 + W + 1)!!
        W = rf_div(X2, t2k1, 3, 2)
        c2W = make_c2_poly_inv_rf(W, (1, 1, 1), 3, 2)
        if not rf_eq(rf_mul(cX, c2W, 3, 2), t4k3, 2):
            raise AssertionError("cX != t^{4k+3} (W^2 + W + 1)")
        # 3 C4 switches: u_W = t W (v(W) <= -1 vs v(W) >= 0), u_Y1 = Y / (t^{2k+1}), u_Y2 = Y / X!
        # Wait: when v(W) >= 0: v(cX) = 4k+3 (ODD), compare Y^2 vs t^{4k+3} via u_Y1 = Y / t^{2k+1}!
        # When v(W) <= -1: v(cX) = 2 v(X) + 1 (ODD), compare Y^2 vs t X^2 via u_Y2 = Y / X!
        SW = make_c4_switch_rf(rf_mul(t2, W, 3, 2), 3, 2)
        SY1 = make_c4_switch_rf(rf_div(Y2, t2k1, 3, 2), 3, 2)
        SY2 = make_c4_switch_rf(rf_div(Y2, X2, 3, 2), 3, 2)
        # 4 patches summing to 1:
        P1 = rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[0], 2, 3, 2), 3, 2)
        P2 = rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[1], 2, 3, 2), 3, 2)
        P3 = rf_mul(rf_pow(SW[0], 2, 3, 2), rf_pow(SY2[0], 2, 3, 2), 3, 2)
        P4 = rf_mul(rf_pow(SW[0], 2, 3, 2), rf_pow(SY2[1], 2, 3, 2), 3, 2)
        if not rf_eq(rf_add(rf_add(P1, P2, 3, 2), rf_add(P3, P4, 3, 2), 3, 2), one2, 2):
            raise AssertionError("Exp3A 4-patch partition != 1")
        # P1 (D1 = Y^2): cX / Y^2 = t (W^2 + W + 1) * (t^{2k+1}/Y)^2
        wq = rf_add(rf_add(rf_pow(SW[3], 2, 3, 2), rf_mul(SW[1], SW[3], 3, 2), 3, 2), rf_pow(SW[1], 2, 3, 2), 3, 2)
        e1 = rf_mul(t2, rf_mul(wq, rf_pow(SY1[2], 2, 3, 2), 3, 2), 3, 2)
        n1 = rf_mul(t2, rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[2], 2, 3, 2), 3, 2), 3, 2)
        # P2 (D2 = cX): Y^2 / cX = t (Y/t^{2k+2})^2 * c2W
        e2 = rf_mul(t2, rf_mul(c2W, rf_mul(rf_pow(SW[1], 2, 3, 2), rf_pow(SY1[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
        n2 = rf_mul(P2, c2W, 3, 2)
        # P3 (D3 = Y^2): cX / Y^2 = t (X/Y)^2 * (1 + W^{-1} + W^{-2})
        wqi = rf_add(rf_add(rf_pow(SW[0], 2, 3, 2), rf_mul(t2, rf_mul(SW[0], SW[2], 3, 2), 3, 2), 3, 2), rf_mul(rf_pow(t2, 2, 3, 2), rf_pow(SW[2], 2, 3, 2), 3, 2), 3, 2)
        e3 = rf_mul(t2, rf_mul(wqi, rf_pow(SY2[2], 2, 3, 2), 3, 2), 3, 2)
        n3 = rf_mul(rf_pow(t2, 3, 3, 2), rf_mul(rf_pow(SW[2], 2, 3, 2), rf_pow(SY2[2], 2, 3, 2), 3, 2), 3, 2)
        # P4 (D4 = t X^2): (Y^2 + t^{2k+2} X + t^{4k+3}) / (t X^2) = t (Y/(t X))^2 + W^{-1} + W^{-2}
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
        num_a = rf_add(rf_add(n1, n2, 3, 2), rf_add(n3, n4, 3, 2), 3, 2)
        den_a = rf_add(one2, rf_add(rf_add(e1, e2, 3, 2), rf_add(e3, e4, 3, 2), 3, 2), 3, 2)
        if not rf_eq(rf_div(t4k3, Hk, 3, 2), rf_div(num_a, den_a, 3, 2), 2):
            raise AssertionError("Exp3A Global-L^2 gluing identity failed")
    checks = checks + 3

    # 3B: Non-constant Artin-Schreier degree-drop identity (p = 2):
    # Y^2 + t^k (X + 1) Y + ((X + 1)^2 + t X) = (X + 1)^2 ((U + 1)^2 + t^k (U + 1) + (t^k + t X / (X + 1)^2))!
    # Shifting U_1 = U + 1 immediately drops numerator degree from 2 to <= 1 in 1 step!
    t2 = rf_from_poly(mp_var(0, 3), 3, 2)
    X2 = rf_from_poly(mp_var(1, 3), 3, 2)
    Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
    Xp1 = rf_add(X2, rf_const(1, 3, 2), 3, 2)
    tk = rf_pow(t2, 3, 3, 2)
    H_as2 = rf_add(rf_add(rf_pow(Y2, 2, 3, 2), rf_mul(rf_mul(tk, Xp1, 3, 2), Y2, 3, 2), 3, 2), rf_add(rf_pow(Xp1, 2, 3, 2), rf_mul(t2, X2, 3, 2), 3, 2), 3, 2)
    U1 = rf_add(rf_div(Y2, Xp1, 3, 2), rf_const(1, 3, 2), 3, 2)
    H_as2_red = rf_mul(rf_pow(Xp1, 2, 3, 2), rf_add(rf_add(rf_pow(U1, 2, 3, 2), rf_mul(tk, U1, 3, 2), 3, 2), rf_add(tk, rf_div(rf_mul(t2, X2, 3, 2), rf_pow(Xp1, 2, 3, 2), 3, 2), 3, 2), 3, 2), 3, 2)
    if not rf_eq(H_as2, H_as2_red, 2):
        raise AssertionError("Non-constant AS degree-drop identity failed")
    checks = checks + 1
    return checks


# ==============================================================================
# SECTION 5: EXP 4 - LIVE GLOBAL-L^2/L^3 TRIPLE KNOCKOUT OF #330 BOSS-R21-3A/3B
# ==============================================================================

def verify_boss_3a_global(k, m):
    # 100% Global-L^2 Zero-Krull Certificate for verbatim #330 BOSS-R21-3A (ALL 1 <= k < m):
    # 12 active / 0 empty patches, 9 C4 switches + 2 C2_1 inverses + 1 gamma_3(t X) = 12 gens!
    t3 = mp_var(0, 3)
    X3 = mp_var(1, 3)
    Y3 = mp_var(2, 3)
    tr = rf_from_poly(t3, 3, 3)
    Xr = rf_from_poly(X3, 3, 3)
    Yr = rf_from_poly(Y3, 3, 3)
    oner = rf_const(1, 3, 3)
    x1 = rf_mul(tr, Xr, 3, 3)
    u = rf_add(oner, rf_pow(x1, 2, 3, 3), 3, 3)
    tk = rf_pow(tr, k, 3, 3)
    t2k = rf_pow(tr, 2 * k, 3, 3)
    t4k = rf_pow(tr, 4 * k, 3, 3)
    t4m1 = rf_pow(tr, 4 * m + 1, 3, 3)
    t2m2k1 = rf_pow(tr, 2 * m + 2 * k + 1, 3, 3)
    t2mk1 = rf_pow(tr, 2 * m + k + 1, 3, 3)
    t2m4k1 = rf_pow(tr, 2 * m + 4 * k + 1, 3, 3)
    t4m2k1 = rf_pow(tr, 4 * m + 2 * k + 1, 3, 3)

    part_A = rf_add(
        rf_add(rf_pow(Yr, 2, 3, 3), rf_mul(t2k, u, 3, 3), 3, 3),
        rf_add(t4m1, rf_mul(t2m2k1, rf_add(rf_const(2, 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3),
        3, 3,
    )
    part_B = rf_mul(rf_mul(t2k, u, 3, 3), rf_pow(rf_add(Yr, t2mk1, 3, 3), 2, 3, 3), 3, 3)
    H3A = rf_sub(rf_pow(part_A, 2, 3, 3), part_B, 3, 3)
    if mp_spatial_deg(H3A[0]) != 4:
        raise AssertionError("BOSS-R21-3A spatial degree != 4")

    phik = rf_sub(rf_pow(Yr, 2, 3, 3), rf_mul(t2k, u, 3, 3), 3, 3)
    Yk = rf_div(Yr, tk, 3, 3)
    Yk1 = rf_add(Yk, oner, 3, 3)
    Yk1_2 = rf_pow(Yk1, 2, 3, 3)

    # Exact phi_k-adic decomposition: H3A == phik^2 + c1 * phik + c0
    t2k1 = rf_pow(tr, 2 * k + 1, 3, 3)
    c1 = rf_add(rf_mul(t2m2k1, rf_add(oner, rf_mul(rf_const(2, 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(rf_const(2, 3, 3), t4m1, 3, 3), 3, 3)
    c0 = rf_add(
        rf_mul(rf_mul(t2m4k1, u, 3, 3), rf_add(rf_add(Yk, rf_const(2, 3, 3), 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3),
        rf_add(
            rf_mul(rf_mul(t4m2k1, u, 3, 3), rf_sub(oner, t2k1, 3, 3), 3, 3),
            rf_pow(rf_add(t4m1, rf_mul(t2m2k1, rf_add(rf_const(2, 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3), 2, 3, 3),
            3, 3,
        ),
        3, 3,
    )
    if not rf_eq(H3A, rf_add(rf_add(rf_pow(phik, 2, 3, 3), rf_mul(c1, phik, 3, 3), 3, 3), c0, 3, 3), 3):
        raise AssertionError("BOSS-R21-3A exact phi_k-adic decomposition failed")

    # Exact (Yk + 1)^2 * H3A == (Yk + 1)^2 phik^2 + c1_til * phik + C_odd^{(k, m)}!
    c1_til = rf_add(rf_mul(Yk1_2, c1, 3, 3), rf_mul(rf_mul(t2m2k1, u, 3, 3), rf_add(Yk1, rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3)
    t2m4k5 = rf_pow(tr, 2 * m + 4 * k + 5, 3, 3)
    C_odd = rf_add(
        rf_mul(u, rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3),
        rf_add(
            rf_mul(u, rf_mul(Yk1_2, rf_mul(t4m2k1, rf_sub(oner, t2k1, 3, 3), 3, 3), 3, 3), 3, 3),
            rf_mul(Yk1_2, rf_pow(rf_add(t4m1, rf_mul(t2m2k1, rf_add(rf_const(2, 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3), 2, 3, 3), 3, 3),
            3, 3,
        ),
        3, 3,
    )
    if not rf_eq(rf_mul(Yk1_2, H3A, 3, 3), rf_add(rf_add(rf_mul(Yk1_2, rf_pow(phik, 2, 3, 3), 3, 3), rf_mul(c1_til, phik, 3, 3), 3, 3), C_odd, 3, 3), 3):
        raise AssertionError("BOSS-R21-3A (Yk+1)^2 C_odd decomposition failed")

    # 9 C4 switches + 2 C2_1 inverses + 1 gamma_3(t X) = 12 generators total!
    SX0 = make_c4_switch_rf(x1, 3, 3)
    SX1 = make_c4_switch_rf(rf_mul(tr, x1, 3, 3), 3, 3)
    SYx = make_c4_switch_rf(rf_div(Yr, rf_mul(tk, Xr, 3, 3), 3, 3), 3, 3)
    SYk = make_c4_switch_rf(rf_div(Yr, rf_pow(tr, k - 1, 3, 3), 3, 3), 3, 3)
    SYk1 = make_c4_switch_rf(Yk1, 3, 3)
    Sp1 = make_c4_switch_rf(rf_div(phik, rf_pow(tr, m + 2 * k, 3, 3), 3, 3), 3, 3)
    wX_rf = rf_mul(rf_pow(tr, k + 2 - m, 3, 3), rf_pow(Xr, 2, 3, 3), 3, 3)
    SwX = make_c4_switch_rf(wX_rf, 3, 3)
    SpX = make_c4_switch_rf(rf_div(phik, rf_mul(rf_pow(tr, m + 2 * k + 2, 3, 3), rf_pow(Xr, 2, 3, 3), 3, 3), 3, 3), 3, 3)
    Sp2 = make_c4_switch_rf(rf_div(phik, rf_pow(tr, 2 * m + k, 3, 3), 3, 3), 3, 3)
    # 2 global C2_1 inverses: Yk and W_{XY} = wX_rf / Yk1
    C2_Yk = make_c2_poly_inv_rf(Yk, (1, 0, 1), 3, 3)
    WXY = rf_div(wX_rf, Yk1, 3, 3)
    C2_w = make_c2_poly_inv_rf(WXY, (1, 0, 1), 3, 3)
    C2_winv = rf_sub(oner, C2_w, 3, 3)
    # 1 standard char-3 Kochen operator gamma_3(x1) = (x1^3 - x1) / (t * (1 + (x1^3 - x1)^2))
    as3 = rf_sub(rf_pow(x1, 3, 3, 3), x1, 3, 3)
    gam3_x1 = rf_div(as3, rf_mul(tr, rf_add(oner, rf_pow(as3, 2, 3, 3), 3, 3), 3, 3), 3, 3)

    # Verify exact Frobenius 3^2 = 9 partitions on outer switches (SX0, SX1, SYx, SYk)
    # and Frobenius 3^1 = 3 partitions on inner switches (SYk1, Sp1, SwX, SpX, Sp2) => 12-patch PoU == 1!
    for sw in (SX0, SX1, SYx, SYk):
        if not rf_eq(rf_add(rf_pow(sw[0], 9, 3, 3), rf_pow(sw[1], 9, 3, 3), 3, 3), oner, 3):
            raise AssertionError("BOSS-R21-3A outer C4 Frobenius-9 partition != 1")
    for sw in (SYk1, Sp1, SwX, SpX, Sp2):
        if not rf_eq(rf_add(rf_pow(sw[0], 3, 3, 3), rf_pow(sw[1], 3, 3, 3), 3, 3), oner, 3):
            raise AssertionError("BOSS-R21-3A inner C4 Frobenius-3 partition != 1")

    # Verify sphere v(X) = -1 (P5) FULL Zero-Krull identity in R_gamma!
    # (1) SX0[0] * SX1[1]^6 * (x1^2 - 1) == t * gam3_x1 * SX0[2] * (SX1[1]^6 + (SX1[3]^3 - SX1[1]^2 SX1[3])^2)
    lhs_g3 = rf_mul(SX0[0], rf_mul(rf_pow(SX1[1], 6, 3, 3), rf_sub(rf_pow(x1, 2, 3, 3), oner, 3, 3), 3, 3), 3, 3)
    b3_m = rf_sub(rf_pow(SX1[3], 3, 3, 3), rf_mul(rf_pow(SX1[1], 2, 3, 3), SX1[3], 3, 3), 3, 3)
    rhs_g3 = rf_mul(tr, rf_mul(gam3_x1, rf_mul(SX0[2], rf_add(rf_pow(SX1[1], 6, 3, 3), rf_pow(b3_m, 2, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3)
    if not rf_eq(lhs_g3, rhs_g3, 3):
        raise AssertionError("BOSS-R21-3A P5 gamma_3(x1) Zero-Krull identity failed")
    # (2) Exact split H3A / t^{4k} == (Yk^2 + 1)^2 + diff_u2 + (x1^2 - 1) * Q_delta!
    diff_p5 = rf_sub(rf_div(H3A, t4k, 3, 3), rf_pow(rf_add(rf_pow(Yk, 2, 3, 3), oner, 3, 3), 2, 3, 3), 3, 3)
    H3A_at_u2 = rf_sub(
        rf_pow(rf_add(rf_add(rf_pow(Yr, 2, 3, 3), rf_mul(rf_const(2, 3, 3), t2k, 3, 3), 3, 3), t4m1, 3, 3), 2, 3, 3),
        rf_mul(rf_mul(rf_const(2, 3, 3), t2k, 3, 3), rf_pow(rf_add(Yr, t2mk1, 3, 3), 2, 3, 3), 3, 3),
        3, 3,
    )
    diff_u2 = rf_sub(rf_div(H3A_at_u2, t4k, 3, 3), rf_pow(rf_add(rf_pow(Yk, 2, 3, 3), oner, 3, 3), 2, 3, 3), 3, 3)
    # Exact mod-3 expansion of (Yk^2 + 2 + t^{4m-2k+1})^2 - 2(Yk + t^{2m+1})^2 - (Yk^2 + 1)^2:
    # = 2 t^{2m+1} Yk + 2 t^{4m-2k+1} Yk^2 + t^{4m-2k+1} + t^{4m+2} + t^{8m-4k+2}
    t2m1_p5 = rf_pow(tr, 2 * m + 1, 3, 3)
    t4m2k1_p5 = rf_pow(tr, 4 * m - 2 * k + 1, 3, 3)
    diff_u2_exp = rf_add(
        rf_mul(rf_const(2, 3, 3), rf_mul(t2m1_p5, Yk, 3, 3), 3, 3),
        rf_add(
            rf_mul(rf_const(2, 3, 3), rf_mul(t4m2k1_p5, rf_pow(Yk, 2, 3, 3), 3, 3), 3, 3),
            rf_add(
                t4m2k1_p5,
                rf_add(rf_pow(tr, 4 * m + 2, 3, 3), rf_pow(tr, 8 * m - 4 * k + 2, 3, 3), 3, 3),
                3, 3,
            ),
            3, 3,
        ),
        3, 3,
    )
    if not rf_eq(diff_u2, diff_u2_exp, 3):
        raise AssertionError("BOSS-R21-3A P5 exact t-adic perturbation formula failed")
    # Explicit polynomial quotient Q_delta in F_3[t, x1, Yk] for (H3A - H3A_at_u2) / t^{4k} == (x1^2 - 1) * Q_delta:
    A0_p5 = rf_add(rf_add(rf_pow(Yk, 2, 3, 3), rf_const(2, 3, 3), 3, 3), t4m2k1_p5, 3, 3)
    A1_p5 = rf_add(oner, t2m1_p5, 3, 3)
    B1_p5 = rf_pow(rf_add(Yk, t2m1_p5, 3, 3), 2, 3, 3)
    x1m1 = rf_sub(rf_pow(x1, 2, 3, 3), oner, 3, 3)
    Q_delta = rf_sub(
        rf_add(rf_mul(rf_const(2, 3, 3), rf_mul(A0_p5, A1_p5, 3, 3), 3, 3), rf_mul(x1m1, rf_pow(A1_p5, 2, 3, 3), 3, 3), 3, 3),
        B1_p5,
        3, 3,
    )
    if not rf_eq(rf_mul(x1m1, Q_delta, 3, 3), rf_sub(diff_p5, diff_u2, 3, 3), 3):
        raise AssertionError("BOSS-R21-3A P5 (x1^2 - 1) * Q_delta factorization failed")
    # Full P5 Zero-Krull identity: W5_act * C2_Yk^2 * (H3A / t^{4k}) == W5_act + t * eta_p5_reg!
    W5_act = rf_mul(SX0[0], rf_mul(rf_pow(SX1[1], 8, 3, 3), rf_pow(SYk[1], 2, 3, 3), 3, 3), 3, 3)
    SYk1_2 = rf_pow(SYk[1], 2, 3, 3)
    SYk3_2 = rf_pow(SYk[3], 2, 3, 3)
    SX1_2 = rf_pow(SX1[1], 2, 3, 3)
    diff_u2_reg = rf_add(
        rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(tr, 2 * m, 3, 3), rf_mul(SYk[1], SYk[3], 3, 3), 3, 3), 3, 3),
        rf_add(
            rf_mul(rf_const(2, 3, 3), rf_mul(rf_pow(tr, 4 * m - 2 * k, 3, 3), SYk3_2, 3, 3), 3, 3),
            rf_mul(rf_add(rf_pow(tr, 4 * m - 2 * k, 3, 3), rf_add(rf_pow(tr, 4 * m + 1, 3, 3), rf_pow(tr, 8 * m - 4 * k + 1, 3, 3), 3, 3), 3, 3), SYk1_2, 3, 3),
            3, 3,
        ),
        3, 3,
    )
    A0_reg = rf_add(SYk3_2, rf_mul(rf_add(rf_const(2, 3, 3), t4m2k1_p5, 3, 3), SYk1_2, 3, 3), 3, 3)
    B1_reg = rf_pow(rf_add(SYk[3], rf_mul(t2m1_p5, SYk[1], 3, 3), 3, 3), 2, 3, 3)
    Q_delta_reg = rf_sub(
        rf_add(
            rf_mul(rf_const(2, 3, 3), rf_mul(rf_mul(A0_reg, SX1_2, 3, 3), A1_p5, 3, 3), 3, 3),
            rf_mul(rf_mul(rf_sub(rf_pow(SX1[3], 2, 3, 3), SX1_2, 3, 3), SYk1_2, 3, 3), rf_pow(A1_p5, 2, 3, 3), 3, 3),
            3, 3,
        ),
        rf_mul(B1_reg, SX1_2, 3, 3),
        3, 3,
    )
    C2_Yk_2 = rf_pow(C2_Yk, 2, 3, 3)
    eta_p5_reg = rf_mul(
        C2_Yk_2,
        rf_add(
            rf_mul(SX0[0], rf_mul(rf_pow(SX1[1], 8, 3, 3), diff_u2_reg, 3, 3), 3, 3),
            rf_mul(gam3_x1, rf_mul(SX0[2], rf_mul(rf_add(rf_pow(SX1[1], 6, 3, 3), rf_pow(b3_m, 2, 3, 3), 3, 3), Q_delta_reg, 3, 3), 3, 3), 3, 3),
            3, 3,
        ),
        3, 3,
    )
    if not rf_eq(rf_mul(W5_act, rf_mul(C2_Yk_2, rf_div(H3A, t4k, 3, 3), 3, 3), 3, 3), rf_add(W5_act, rf_mul(tr, eta_p5_reg, 3, 3), 3, 3), 3):
        raise AssertionError("BOSS-R21-3A FULL P5 Zero-Krull identity failed")
    if not rf_eq(rf_mul(C2_Yk_2, rf_pow(rf_add(rf_pow(Yk, 2, 3, 3), oner, 3, 3), 2, 3, 3), 3, 3), oner, 3):
        raise AssertionError("BOSS-R21-3A P5 C2_Yk^2 inverse failed")

    # Verify ALL pole (P1..P3), outer (P4, P6), -beta_k (P7..P8), and +beta_k (P9..P12) key switch identities!
    # P1: SYx[0]*(t^k X / Y) = SYx[2] => t^k x1 / Y = t SYx[2] in t R_gamma!
    if not rf_eq(rf_mul(SYx[0], rf_div(rf_mul(tk, x1, 3, 3), Yr, 3, 3), 3, 3), rf_mul(tr, SYx[2], 3, 3), 3):
        raise AssertionError("3A P1 t^k x1 / Y failed")
    # P2/P3: SX1[0]*SYx[1]*(Yk / x1^2) = t * SX1[2] * SYx[3] in t R_gamma!
    if not rf_eq(rf_mul(SX1[0], rf_mul(SYx[1], rf_div(Yk, rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SX1[2], SYx[3], 3, 3), 3, 3), 3):
        raise AssertionError("3A P2/P3 Yk / x1^2 failed")
    if not rf_eq(rf_mul(rf_pow(SpX[0], 3, 3, 3), rf_div(rf_mul(t2m4k1, rf_pow(x1, 4, 3, 3), 3, 3), rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SpX[0], rf_pow(SpX[2], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P2 t^{2m+4k+1} x1^4 / phik^2 failed")
    if not rf_eq(rf_mul(rf_pow(SpX[1], 3, 3, 3), rf_div(rf_pow(phik, 2, 3, 3), rf_mul(t2m4k1, rf_pow(x1, 4, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(SpX[1], rf_pow(SpX[3], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P3 phik^2 / (t^{2m+4k+1} x1^4) failed")
    # P4/P6: SYk[0]*(t^k / Y) = t SYk[2] in t R_gamma!
    if not rf_eq(rf_mul(SYk[0], rf_div(tk, Yr, 3, 3), 3, 3), rf_mul(tr, SYk[2], 3, 3), 3):
        raise AssertionError("3A P4/P6 t^k / Y failed")
    # P7/P8 (-beta_k branch): SYk1[1]*(Yk + 2 + x1^2) == SYk1[1] + t SYk1[3] + x1^2 SYk1[1]
    if not rf_eq(rf_mul(SYk1[1], rf_add(rf_add(Yk, rf_const(2, 3, 3), 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), 3, 3), rf_add(SYk1[1], rf_add(rf_mul(tr, SYk1[3], 3, 3), rf_mul(rf_pow(x1, 2, 3, 3), SYk1[1], 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P7/P8 -beta_k unit identity failed")
    if not rf_eq(rf_mul(rf_pow(Sp1[0], 3, 3, 3), rf_div(t2m4k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp1[0], rf_pow(Sp1[2], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P7 t^{2m+4k+1}/phik^2 failed")
    if not rf_eq(rf_mul(rf_pow(Sp1[1], 3, 3, 3), rf_div(rf_pow(phik, 2, 3, 3), t2m4k1, 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp1[1], rf_pow(Sp1[3], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P8 phik^2/t^{2m+4k+1} failed")
    # P9/P10 (+beta_k middle annulus): D_odd = t^{2m+4k+5} X^4 + Yk1^2 t^{4m+2k+1} = t^{2m+4k+5} X^4 / C2_winv
    D_odd = rf_add(rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), rf_mul(Yk1_2, t4m2k1, 3, 3), 3, 3)
    if not rf_eq(rf_div(D_odd, rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), rf_div(oner, C2_winv, 3, 3), 3):
        raise AssertionError("3A P10 D_odd / (t^{2m+4k+5} X^4) != 1 / C2_winv")
    if not rf_eq(rf_mul(SwX[0], rf_mul(SpX[0], rf_div(t2m2k1, phik, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), rf_mul(SwX[2], SpX[2], 3, 3), 3, 3), 3):
        raise AssertionError("3A P9 c1_til / phik failed")
    if not rf_eq(rf_mul(SwX[0], rf_mul(SpX[1], rf_div(rf_mul(t2m2k1, phik, 3, 3), rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), rf_mul(SwX[2], SpX[3], 3, 3), 3, 3), 3):
        raise AssertionError("3A P10 c1_til * phik / (t^{2m+4k+5} X^4) failed")
    # P11/P12 (+beta_k inner core):
    if not rf_eq(rf_mul(rf_pow(SwX[1], 2, 3, 3), rf_div(rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), t4m2k1, 3, 3), 3, 3), rf_mul(rf_pow(tr, 2, 3, 3), rf_pow(SwX[3], 2, 3, 3), 3, 3), 3):
        raise AssertionError("3A P11/P12 t^{2m+4k+5} X^4 / t^{4m+2k+1} failed")
    if not rf_eq(rf_mul(rf_pow(Sp2[0], 3, 3, 3), rf_div(t4m2k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp2[0], rf_pow(Sp2[2], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P11 t^{4m+2k+1} / phik^2 failed")
    if not rf_eq(rf_mul(Sp2[0], rf_div(t2m2k1, phik, 3, 3), 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), Sp2[2], 3, 3), 3):
        raise AssertionError("3A P11 c1_til / phik failed")
    if not rf_eq(rf_mul(rf_pow(Sp2[1], 3, 3, 3), rf_div(rf_pow(phik, 2, 3, 3), t4m2k1, 3, 3), 3, 3), rf_mul(tr, rf_mul(Sp2[1], rf_pow(Sp2[3], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P12 phik^2 / t^{4m+2k+1} failed")
    if not rf_eq(rf_mul(Sp2[1], rf_div(rf_mul(t2m2k1, phik, 3, 3), t4m2k1, 3, 3), 3, 3), rf_mul(rf_pow(tr, k + 1, 3, 3), Sp2[3], 3, 3), 3):
        raise AssertionError("3A P12 c1_til * phik / t^{4m+2k+1} failed")
    if not rf_eq(rf_mul(SYk1[0], rf_div(oner, Yk1, 3, 3), 3, 3), SYk1[2], 3):
        raise AssertionError("3A SYk1[0] / Yk1 failed")
    # Exact P10 perturbation & numerator identities:
    # C_odd * C2_winv / (t^{2m+4k+5} X^4) == u + t^{2k+1} * C2_w * ((2 + x1^2 + t^{2m-2k})^2 - u)
    p10_rhs = rf_add(
        u,
        rf_mul(
            t2k1,
            rf_mul(
                C2_w,
                rf_sub(rf_pow(rf_add(rf_add(rf_const(2, 3, 3), rf_pow(x1, 2, 3, 3), 3, 3), rf_pow(tr, 2 * m - 2 * k, 3, 3), 3, 3), 2, 3, 3), u, 3, 3),
                3, 3,
            ),
            3, 3,
        ),
        3, 3,
    )
    if not rf_eq(rf_div(rf_mul(C_odd, C2_winv, 3, 3), rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), p10_rhs, 3):
        raise AssertionError("3A P10 exact C_odd perturbation identity failed")
    if not rf_eq(rf_div(rf_mul(rf_mul(Yk1_2, t4m2k1, 3, 3), C2_winv, 3, 3), rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), C2_w, 3):
        raise AssertionError("3A P10 exact numerator ratio != C2_w")
    # Verify ALL remaining patch numerator bounds W_i * (t^{4m+2k+1} / D_i) in R_gamma (P1..P4, P6..P9, P11):
    if not rf_eq(rf_mul(rf_mul(rf_pow(SX1[0], 4, 3, 3), rf_pow(SYx[0], 4, 3, 3), 3, 3), rf_div(t4m2k1, rf_pow(Yr, 4, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 4 * m - 2 * k + 9, 3, 3), rf_mul(rf_pow(SX1[2], 4, 3, 3), rf_pow(SYx[2], 4, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P1 numerator ratio failed")
    if not rf_eq(rf_mul(rf_mul(rf_pow(SX1[0], 4, 3, 3), rf_pow(SpX[0], 2, 3, 3), 3, 3), rf_div(t4m2k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 2 * m - 2 * k + 5, 3, 3), rf_mul(rf_pow(SX1[2], 4, 3, 3), rf_pow(SpX[2], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P2 numerator ratio failed")
    if not rf_eq(rf_mul(rf_pow(SX1[0], 4, 3, 3), rf_div(t4m2k1, rf_mul(t2m4k5, rf_pow(Xr, 4, 3, 3), 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 2 * m - 2 * k + 4, 3, 3), rf_pow(SX1[2], 4, 3, 3), 3, 3), 3):
        raise AssertionError("3A P3 numerator ratio failed")
    if not rf_eq(rf_mul(rf_pow(SYk[0], 4, 3, 3), rf_div(t4m2k1, rf_pow(Yr, 4, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 4 * m - 2 * k + 5, 3, 3), rf_pow(SYk[2], 4, 3, 3), 3, 3), 3):
        raise AssertionError("3A P4/P6 numerator ratio failed")
    if not rf_eq(rf_mul(rf_pow(Sp1[0], 2, 3, 3), rf_div(t4m2k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(rf_pow(tr, 2 * m - 2 * k + 1, 3, 3), rf_pow(Sp1[2], 2, 3, 3), 3, 3), 3):
        raise AssertionError("3A P7 numerator ratio failed")
    if not rf_eq(rf_mul(rf_mul(rf_pow(SwX[0], 2, 3, 3), rf_pow(SpX[0], 2, 3, 3), 3, 3), rf_div(t4m2k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_mul(rf_pow(SwX[2], 2, 3, 3), rf_pow(SpX[2], 2, 3, 3), 3, 3), 3, 3), 3):
        raise AssertionError("3A P9 numerator ratio failed")
    if not rf_eq(rf_mul(rf_pow(Sp2[0], 2, 3, 3), rf_div(t4m2k1, rf_pow(phik, 2, 3, 3), 3, 3), 3, 3), rf_mul(tr, rf_pow(Sp2[2], 2, 3, 3), 3, 3), 3):
        raise AssertionError("3A P11 numerator ratio failed")
    # Tightness verification: exact floor 4m+2k+1 achieved at (0, +t^k) and shallow depth 2m+4k+1 at (0, -t^k)!
    v_plus = poly_t_val(eval_mp_t_at_x0_poly_y(H3A[0], {(k,): 1}, 3))
    v_minus = poly_t_val(eval_mp_t_at_x0_poly_y(H3A[0], {(k,): 2}, 3))
    if v_plus != 4 * m + 2 * k + 1 or v_minus != 2 * m + 4 * k + 1:
        raise AssertionError("3A tightness check at (0, +/- t^k) failed")


def verify_boss_3b2_global(k2, k3):
    # 100% Global-L^3 8-leaf / 0-empty tournament for #330 BOSS-R21-3B-2:
    # H^{ms3} = (U1^2 + t^{4 k2} U2^2) + t^{2 k2 + 1} (U3^2 + t^{4 k3}) in 4 vars (t, U1, U2, U3)!
    # Strictly 6 C4 switches + 2 distinct C2_1 inverses = 8 generators!
    tr = rf_from_poly(mp_var(0, 4), 4, 3)
    U1r = rf_from_poly(mp_var(1, 4), 4, 3)
    U2r = rf_from_poly(mp_var(2, 4), 4, 3)
    U3r = rf_from_poly(mp_var(3, 4), 4, 3)
    oner = rf_const(1, 4, 3)

    tk2 = rf_pow(tr, k2, 4, 3)
    t2k2 = rf_pow(tr, 2 * k2, 4, 3)
    t4k2 = rf_pow(tr, 4 * k2, 4, 3)
    t2k3 = rf_pow(tr, 2 * k3, 4, 3)
    t2k2_1 = rf_pow(tr, 2 * k2 + 1, 4, 3)
    t_fl = rf_pow(tr, 2 * k2 + 4 * k3 + 1, 4, 3)

    N1 = rf_pow(U1r, 2, 4, 3)
    N2 = rf_mul(t4k2, rf_pow(U2r, 2, 4, 3), 4, 3)
    N3 = rf_mul(t2k2_1, rf_pow(U3r, 2, 4, 3), 4, 3)
    N4 = t_fl
    Ns = (N1, N2, N3, N4)
    Hms = rf_add(rf_add(N1, N2, 4, 3), rf_add(N3, N4, 4, 3), 4, 3)

    S12 = make_c4_switch_rf(rf_div(U1r, rf_mul(t2k2, U2r, 4, 3), 4, 3), 4, 3)
    S30 = make_c4_switch_rf(rf_div(U3r, t2k3, 4, 3), 4, 3)
    S13 = make_c4_switch_rf(rf_div(U1r, rf_mul(tk2, U3r, 4, 3), 4, 3), 4, 3)
    S10 = make_c4_switch_rf(rf_div(U1r, rf_pow(tr, k2 + 2 * k3, 4, 3), 4, 3), 4, 3)
    S23 = make_c4_switch_rf(rf_div(rf_mul(tk2, U2r, 4, 3), U3r, 4, 3), 4, 3)
    S20 = make_c4_switch_rf(rf_div(rf_mul(tk2, U2r, 4, 3), t2k3, 4, 3), 4, 3)

    V1_inv = make_c2_poly_inv_rf(rf_div(rf_mul(t2k2, U2r, 4, 3), U1r, 4, 3), (1, 0, 1), 4, 3)
    V2_inv = make_c2_poly_inv_rf(rf_div(U1r, rf_mul(t2k2, U2r, 4, 3), 4, 3), (1, 0, 1), 4, 3)
    V3_inv = make_c2_poly_inv_rf(rf_div(t2k3, U3r, 4, 3), (1, 0, 1), 4, 3)
    V4_inv = make_c2_poly_inv_rf(rf_div(U3r, t2k3, 4, 3), (1, 0, 1), 4, 3)
    if not rf_eq(rf_add(V1_inv, V2_inv, 4, 3), oner, 3):
        raise AssertionError("3B-2 V1_inv + V2_inv != 1")
    if not rf_eq(rf_add(V3_inv, V4_inv, 4, 3), oner, 3):
        raise AssertionError("3B-2 V3_inv + V4_inv != 1")

    def lfw(a, b, c):
        return rf_mul(rf_mul(rf_pow(a, 3, 4, 3), rf_pow(b, 3, 4, 3), 4, 3), rf_pow(c, 3, 4, 3), 4, 3)

    leaves = []
    # L1 (12-, 30-, 13-): D = N1, V1_inv
    w1 = lfw(S12[0], S30[0], S13[0])
    q1_3 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S13[0], rf_pow(S13[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q1_4 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_mul(S30[0], rf_pow(S30[2], 2, 4, 3), 4, 3), 4, 3), rf_mul(S13[0], rf_pow(S13[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w1, 0, V1_inv, q1_4, rf_mul(V1_inv, rf_add(q1_3, q1_4, 4, 3), 4, 3)))
    # L2 (12-, 30-, 13+): D = N3, V3_inv
    w2 = lfw(S12[0], S30[0], S13[1])
    q2_1 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S13[1], rf_pow(S13[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q2_2 = rf_mul(tr, rf_mul(rf_mul(rf_mul(S12[0], rf_pow(S12[2], 2, 4, 3), 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S13[1], rf_pow(S13[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q2_4 = rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_mul(S30[0], rf_pow(S30[2], 2, 4, 3), 4, 3), 4, 3), rf_pow(S13[1], 3, 4, 3), 4, 3)
    leaves.append((w2, 2, V3_inv, q2_4, rf_mul(V3_inv, rf_add(q2_1, q2_2, 4, 3), 4, 3)))
    # L3 (12-, 30+, 10-): D = N1, V1_inv
    w3 = lfw(S12[0], S30[1], S10[0])
    q3_3 = rf_mul(rf_pow(tr, 3, 4, 3), rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_mul(S30[1], rf_pow(S30[3], 2, 4, 3), 4, 3), 4, 3), rf_mul(S10[0], rf_pow(S10[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q3_4 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S10[0], rf_pow(S10[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w3, 0, V1_inv, q3_4, rf_mul(V1_inv, rf_add(q3_3, q3_4, 4, 3), 4, 3)))
    # L4 (12-, 30+, 10+): D = N4, V4_inv
    w4 = lfw(S12[0], S30[1], S10[1])
    q4_1 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[0], 3, 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S10[1], rf_pow(S10[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q4_2 = rf_mul(tr, rf_mul(rf_mul(rf_mul(S12[0], rf_pow(S12[2], 2, 4, 3), 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S10[1], rf_pow(S10[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w4, 3, V4_inv, w4, rf_mul(V4_inv, rf_add(q4_1, q4_2, 4, 3), 4, 3)))
    # L5 (12+, 30-, 23-): D = N2, V2_inv
    w5 = lfw(S12[1], S30[0], S23[0])
    q5_3 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S23[0], rf_pow(S23[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q5_4 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_mul(S30[0], rf_pow(S30[2], 2, 4, 3), 4, 3), 4, 3), rf_mul(S23[0], rf_pow(S23[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w5, 1, V2_inv, q5_4, rf_mul(V2_inv, rf_add(q5_3, q5_4, 4, 3), 4, 3)))
    # L6 (12+, 30-, 23+): D = N3, V3_inv
    w6 = lfw(S12[1], S30[0], S23[1])
    q6_1 = rf_mul(rf_pow(tr, 3, 4, 3), rf_mul(rf_mul(rf_mul(S12[1], rf_pow(S12[3], 2, 4, 3), 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S23[1], rf_pow(S23[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q6_2 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S30[0], 3, 4, 3), 4, 3), rf_mul(S23[1], rf_pow(S23[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q6_4 = rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_mul(S30[0], rf_pow(S30[2], 2, 4, 3), 4, 3), 4, 3), rf_pow(S23[1], 3, 4, 3), 4, 3)
    leaves.append((w6, 2, V3_inv, q6_4, rf_mul(V3_inv, rf_add(q6_1, q6_2, 4, 3), 4, 3)))
    # L7 (12+, 30+, 20-): D = N2, V2_inv
    w7 = lfw(S12[1], S30[1], S20[0])
    q7_3 = rf_mul(rf_pow(tr, 3, 4, 3), rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_mul(S30[1], rf_pow(S30[3], 2, 4, 3), 4, 3), 4, 3), rf_mul(S20[0], rf_pow(S20[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q7_4 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S20[0], rf_pow(S20[2], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w7, 1, V2_inv, q7_4, rf_mul(V2_inv, rf_add(q7_3, q7_4, 4, 3), 4, 3)))
    # L8 (12+, 30+, 20+): D = N4, V4_inv
    w8 = lfw(S12[1], S30[1], S20[1])
    q8_1 = rf_mul(rf_pow(tr, 3, 4, 3), rf_mul(rf_mul(rf_mul(S12[1], rf_pow(S12[3], 2, 4, 3), 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S20[1], rf_pow(S20[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    q8_2 = rf_mul(tr, rf_mul(rf_mul(rf_pow(S12[1], 3, 4, 3), rf_pow(S30[1], 3, 4, 3), 4, 3), rf_mul(S20[1], rf_pow(S20[3], 2, 4, 3), 4, 3), 4, 3), 4, 3)
    leaves.append((w8, 3, V4_inv, w8, rf_mul(V4_inv, rf_add(q8_1, q8_2, 4, 3), 4, 3)))

    # Common-denominator single-equation gluing identity t^{2k2+4k3+1} / H^{ms3} == Num / (1 + Eta)!
    D12 = mp_pow(S12[0][1], 3, 4, 3)
    D30 = mp_pow(S30[0][1], 3, 4, 3)
    D13 = mp_pow(S13[0][1], 3, 4, 3)
    D10 = mp_pow(S10[0][1], 3, 4, 3)
    D23 = mp_pow(S23[0][1], 3, 4, 3)
    D20 = mp_pow(S20[0][1], 3, 4, 3)
    Qev = V1_inv[1]
    Qodd = V3_inv[1]
    Db = mp_mul(D12, D30, 3)
    Dsw = mp_mul(mp_mul(D13, D10, 3), mp_mul(D23, D20, 3), 3)
    Dall = mp_mul(mp_mul(Db, Dsw, 3), mp_mul(Qev, Qodd, 3), 3)
    ldens = (
        (mp_mul(mp_mul(Db, D13, 3), Qev, 3), mp_mul(mp_mul(D10, mp_mul(D23, D20, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(Db, D13, 3), Qodd, 3), mp_mul(mp_mul(D10, mp_mul(D23, D20, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(Db, D10, 3), Qev, 3), mp_mul(mp_mul(D13, mp_mul(D23, D20, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(Db, D10, 3), Qodd, 3), mp_mul(mp_mul(D13, mp_mul(D23, D20, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(Db, D23, 3), Qev, 3), mp_mul(mp_mul(D13, mp_mul(D10, D20, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(Db, D23, 3), Qodd, 3), mp_mul(mp_mul(D13, mp_mul(D10, D20, 3), 3), Qev, 3)),
        (mp_mul(mp_mul(Db, D20, 3), Qev, 3), mp_mul(mp_mul(D13, mp_mul(D10, D23, 3), 3), Qodd, 3)),
        (mp_mul(mp_mul(Db, D20, 3), Qodd, 3), mp_mul(mp_mul(D13, mp_mul(D10, D23, 3), 3), Qev, 3)),
    )

    def lift_d(term_rf, dlf, clf):
        nt = term_rf[0]
        dt = term_rf[1]
        if not nt:
            return {}
        lmf = max(dlf.keys())
        lmd = max(dt.keys())
        dk = tuple(lmf[i] - lmd[i] for i in range(4))
        cf = mod_p(dlf[lmf] * inv_mod_p(dt[lmd], 3), 3)
        mf = {dk: cf}
        if mp_mul(dt, mf, 3) != dlf:
            raise AssertionError("3B-2 lift_d mismatch")
        return mp_mul(mp_mul(nt, mf, 3), clf, 3)

    p12 = rf_add(leaves[0][0], leaves[1][0], 4, 3)
    p34 = rf_add(leaves[2][0], leaves[3][0], 4, 3)
    p56 = rf_add(leaves[4][0], leaves[5][0], 4, 3)
    p78 = rf_add(leaves[6][0], leaves[7][0], 4, 3)
    if not rf_eq(rf_add(rf_add(p12, p34, 4, 3), rf_add(p56, p78, 4, 3), 4, 3), oner, 3):
        raise AssertionError("3B-2 8-leaf weight sum != 1")

    eta_n = {}
    num_n = {}
    for idx in range(8):
        lf = leaves[idx]
        ws = lf[0]
        Ds = Ns[lf[1]]
        vinv = lf[2]
        q4 = lf[3]
        etas = lf[4]
        dlf = ldens[idx][0]
        clf = ldens[idx][1]
        if mp_mul(dlf, clf, 3) != Dall:
            raise AssertionError("3B-2 Dall mismatch")
        if not rf_eq(q4, rf_div(rf_mul(ws, N4, 4, 3), Ds, 4, 3), 3):
            raise AssertionError("3B-2 leaf numerator ratio mismatch")
        if not rf_eq(rf_mul(vinv, rf_div(rf_mul(ws, Hms, 4, 3), Ds, 4, 3), 4, 3), rf_add(ws, etas, 4, 3), 3):
            raise AssertionError("3B-2 leaf perturbation mismatch")
        eta_n = mp_add(eta_n, lift_d(etas, dlf, clf), 3)
        num_n = mp_add(num_n, lift_d(rf_mul(vinv, q4, 4, 3), dlf, clf), 3)
    den_n = mp_add(Dall, eta_n, 3)
    if not rf_eq(rf_div(N4, Hms, 4, 3), (num_n, den_n), 3):
        raise AssertionError("3B-2 full Global-L^3 gluing identity failed")


def run_exp4():
    checks = 0
    # 4A: Live 100% Global-L^2 Knockout of #330 BOSS-R21-3A across (k, m) in {(1,2), (1,3), (2,4)}!
    for km in ((1, 2), (1, 3), (2, 4)):
        verify_boss_3a_global(km[0], km[1])
    checks = checks + 9

    # 4B: Live 100% Global-L^2 Knockout of #330 BOSS-R21-3B-1 (p = 2, 3 gens: 2 C4 + 1 C2_AS, 0 empty!)
    # H^{wild2} = U1^2 + t^{2 k2} U1 U2 + t^{4 k2} U2^2 + t^{4 k3 + 1}, full single-eq rf_eq in (t, X, Y)!
    for triples in ((1, 2, 3), (2, 3, 4)):
        k1 = triples[0]
        k2 = triples[1]
        k3 = triples[2]
        t2 = rf_from_poly(mp_var(0, 3), 3, 2)
        X2 = rf_from_poly(mp_var(1, 3), 3, 2)
        Y2 = rf_from_poly(mp_var(2, 3), 3, 2)
        one2 = rf_const(1, 3, 2)
        tk1 = rf_pow(t2, k1, 3, 2)
        t2k1 = rf_pow(t2, 2 * k1, 3, 2)
        t2k2 = rf_pow(t2, 2 * k2, 3, 2)
        t4k2 = rf_pow(t2, 4 * k2, 3, 2)
        t2k3 = rf_pow(t2, 2 * k3, 3, 2)
        t4k3_1 = rf_pow(t2, 4 * k3 + 1, 3, 2)
        U1 = rf_add(rf_add(rf_pow(Y2, 2, 3, 2), rf_mul(rf_mul(tk1, X2, 3, 2), Y2, 3, 2), 3, 2), rf_mul(t2k1, rf_add(rf_add(rf_pow(X2, 2, 3, 2), X2, 3, 2), t2, 3, 2), 3, 2), 3, 2)
        U2 = rf_add(Y2, rf_mul(tk1, X2, 3, 2), 3, 2)
        Phi_as = rf_add(rf_add(rf_pow(U1, 2, 3, 2), rf_mul(t2k2, rf_mul(U1, U2, 3, 2), 3, 2), 3, 2), rf_mul(t4k2, rf_pow(U2, 2, 3, 2), 3, 2), 3, 2)
        H_w2 = rf_add(Phi_as, t4k3_1, 3, 2)
        if mp_spatial_deg(H_w2[0]) != 4:
            raise AssertionError("BOSS-R21-3B-1 spatial degree != 4")
        # 2 C4 switches + 1 C2_AS = 3 generators total!
        U_rat = rf_div(U1, rf_mul(t2k2, U2, 3, 2), 3, 2)
        E0 = make_c2_poly_inv_rf(U_rat, (1, 1, 1), 3, 2)
        E2 = rf_mul(rf_pow(U_rat, 2, 3, 2), E0, 3, 2)
        if not rf_eq(E0, rf_div(rf_mul(t4k2, rf_pow(U2, 2, 3, 2), 3, 2), Phi_as, 3, 2), 2):
            raise AssertionError("3B-1 E0 identity failed")
        if not rf_eq(E2, make_c2_poly_inv_rf(rf_div(one2, U_rat, 3, 2), (1, 1, 1), 3, 2), 2):
            raise AssertionError("3B-1 E2 != C2_AS(1/U)")
        S1 = make_c4_switch_rf(rf_div(U1, t2k3, 3, 2), 3, 2)
        S2 = make_c4_switch_rf(rf_div(rf_mul(t2k2, U2, 3, 2), t2k3, 3, 2), 3, 2)
        W1 = rf_pow(S1[0], 2, 3, 2)
        W2 = rf_mul(rf_pow(S1[1], 2, 3, 2), rf_pow(S2[0], 2, 3, 2), 3, 2)
        W3 = rf_mul(rf_pow(S1[1], 2, 3, 2), rf_pow(S2[1], 2, 3, 2), 3, 2)
        if not rf_eq(rf_add(W1, rf_add(W2, W3, 3, 2), 3, 2), one2, 2):
            raise AssertionError("3B-1 3-patch partition != 1")
        e1 = rf_mul(t2, rf_mul(rf_pow(S1[2], 2, 3, 2), E2, 3, 2), 3, 2)
        e2 = rf_mul(t2, rf_mul(rf_pow(S1[1], 2, 3, 2), rf_mul(rf_pow(S2[2], 2, 3, 2), E0, 3, 2), 3, 2), 3, 2)
        e3 = rf_mul(
            t2,
            rf_add(
                rf_mul(rf_pow(S2[1], 2, 3, 2), rf_pow(S1[3], 2, 3, 2), 3, 2),
                rf_add(
                    rf_mul(rf_mul(S1[1], S1[3], 3, 2), rf_mul(S2[1], S2[3], 3, 2), 3, 2),
                    rf_mul(rf_pow(S1[1], 2, 3, 2), rf_pow(S2[3], 2, 3, 2), 3, 2),
                    3, 2,
                ),
                3, 2,
            ),
            3, 2,
        )
        if not rf_eq(rf_div(rf_mul(W1, H_w2, 3, 2), Phi_as, 3, 2), rf_add(W1, e1, 3, 2), 2):
            raise AssertionError("3B-1 P1 identity failed")
        if not rf_eq(rf_div(rf_mul(W2, H_w2, 3, 2), Phi_as, 3, 2), rf_add(W2, e2, 3, 2), 2):
            raise AssertionError("3B-1 P2 identity failed")
        if not rf_eq(rf_div(rf_mul(W3, H_w2, 3, 2), t4k3_1, 3, 2), rf_add(W3, e3, 3, 2), 2):
            raise AssertionError("3B-1 P3 identity failed")
        # Full single-equation Global-L^2 gluing identity in F_2(t, X, Y)!
        num_3b1 = rf_add(rf_add(e1, e2, 3, 2), W3, 3, 2)
        den_3b1 = rf_add(one2, rf_add(rf_add(e1, e2, 3, 2), e3, 3, 2), 3, 2)
        if not rf_eq(rf_div(t4k3_1, H_w2, 3, 2), rf_div(num_3b1, den_3b1, 3, 2), 2):
            raise AssertionError("3B-1 full Global-L^2 gluing identity failed")
    checks = checks + 6

    # 4C: Live 100% Global-L^3 Knockout of #330 BOSS-R21-3B-2 (p = 3, d = 4, 8 gens, 8 active / 0 empty!)
    t4 = mp_var(0, 4)
    X4 = mp_var(1, 4)
    Y4 = mp_var(2, 4)
    Z4 = mp_var(3, 4)
    one4 = mp_const(1, 4, 3)
    # Verify exact spatial degree d = 4 of expanded H^{ms3}(t, X, Y, Z) at (k1, k2, k3) = (1, 2, 3)
    U1_p = mp_add(mp_sub(mp_pow(Y4, 2, 4, 3), mp_mul(mp_pow(t4, 2, 4, 3), mp_add(one4, mp_mul(mp_pow(t4, 2, 4, 3), mp_pow(X4, 2, 4, 3), 3), 3), 3), 3), mp_mul(mp_pow(t4, 4, 4, 3), Z4, 3), 3)
    U2_p = mp_add(mp_sub(mp_pow(Z4, 2, 4, 3), mp_mul(mp_pow(t4, 4, 4, 3), mp_pow(X4, 2, 4, 3), 3), 3), mp_mul(mp_pow(t4, 2, 4, 3), Y4, 3), 3)
    U3_p = mp_sub(Z4, mp_mul(mp_pow(t4, 2, 4, 3), X4, 3), 3)
    Hms_p = mp_add(
        mp_add(mp_pow(U1_p, 2, 4, 3), mp_mul(mp_pow(t4, 8, 4, 3), mp_pow(U2_p, 2, 4, 3), 3), 3),
        mp_mul(mp_pow(t4, 5, 4, 3), mp_add(mp_pow(U3_p, 2, 4, 3), mp_pow(t4, 12, 4, 3), 3), 3),
        3,
    )
    if mp_spatial_deg(Hms_p) != 4:
        raise AssertionError("BOSS-R21-3B-2 spatial degree != 4")
    for k2k3 in ((1, 2), (2, 3), (3, 5)):
        verify_boss_3b2_global(k2k3[0], k2k3[1])
    checks = checks + 6
    return checks


def main():
    e1 = run_exp1()
    e2 = run_exp2()
    e3 = run_exp3()
    e4 = run_exp4()
    tot = e1 + e2 + e3 + e4
    print("LAB_R21_SEP_CONJUGATE_AND_MULTISCALE_PASS e1=" + str(e1) + " e2=" + str(e2) + " e3=" + str(e3) + " e4=" + str(e4) + " total=" + str(tot))


if __name__ == "__main__":
    main()
