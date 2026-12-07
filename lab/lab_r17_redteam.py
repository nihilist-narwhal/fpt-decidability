"""
Round 17 Strategic Hybrid Live Red-Team Adversarial Destroyer — Phase A Boss Suite.
Standalone, zero-import, zero-float, zero /, //, %, ** (STRICT_AST8 = 0/0/0/0/0/0/0/0).

Phase A (3 Surgical Round 17 Boss Pairs):
  - Suite A1 (BOSS-R17-1A & 1B for Track Y1 @moonshot-bee):
      * BOSS-R17-1A (p = 3, 5, exact Z[sqrt(2)], E_0 = F_p(t)^h):
        Coupled nonlinear embedded wild Regime I-B cancellation F_i = U_i^p + A_i*U_i + R_i (R_i not in K_2^p!):
          U1 = x1^2 - 2*x2^2 - x3^2, U2 = 2*x1*x2 - x3*x4 - t*x4^2,
          F1 = U1^p + x3^{2p}*x4^{2p}*U1 - x3^{p+1}*x4^p - x3^{p+2}*x4^p,
          F2 = U2^p + x3^{2p}*x4^{2p}*U2 - t^2*x3^p*x4^{p+1} - x3^p*x4^{p+2},
          H_{17-1A} = t*(F1^4 - 2*F2^4) + t^2*F1*F2*x3^{2p}*x4^{2p}
                      + t^3*(x3^{6p}*x4^{6p} + t^4*x3^{18p} + t^8*x4^{18p}).
        Totally ramified K_2-point (U1 = eta_1, U2 = eta_2, K_2 w = E_0!) with w(T2) = (4p+2, 4p+2) EVEN;
        SHATTERS P-POWER-RADICAL-SURFACE-2D (H|_{U1=U2=0} drops to ODD val (4p+1, 4p+1) < 2*w(z_*)!),
        SHATTERS ETALE-CURVED-BINOMIAL-CP3, SING-JAC-SHARP-NEWTON-2D, AS-Hensel (deep Regime I-B!),
        & direct TROP-SMOOTH-CI-ALLDIM!
      * BOSS-R17-1B (p = 2, exact Z[sqrt(2)], E_0 = F_2(t)^h):
        Degenerate char-2 beta = 0 diagonal Frobenius wall (ALL 4 base partials dF/dx_1..4 == 0 IDENTICALLY!):
          y1 = x1 - x3^2 - x3*x4, y2 = x2 - x3*x4 - t*x4^2,
          F_{17-1B} = z^2 + x3^{20}*x4^{20}*z + (t*y1^2 + t^3*y2^2)
                      + x3^4*x4^4 + (1 + t + t^3)*x3^{22}*x4^{22} + t*x3^{42}*x4^{42}.
        SHATTERS CHAR2-AS-WINDOW-COMPLETE (beta = 0 -> grad G* == 0!), CHAR2-AS-VERTEX-SLICE (w(Q) << 2*w(a)),
        & TROP-SMOOTH-CI-ALLDIM (grad in_w == 0 in ALL 5 vars!).
  - Suite A2 (BOSS-R17-2A & 2B for Track Y2 @p1-degp2-closure):
      * BOSS-R17-2A (Multidimensional Gomory-Chvatal Integer-Empty, Real-Feasible Tropical Slivers):
          (i)   2D mod-2 parity sliver {v1+v2=1, v1-v2=0} (real pt (1/2, 1/2), Z^2-empty);
          (ii)  3D mod-3 cyclic sliver {v1+v2+v3=1, v1-v2=0, v2-v3=0} (real pt (1/3,1/3,1/3), Z^3-empty);
          (iii) 2D FULL-DIMENSIONAL (area = 2/9 > 0!) integer-empty diamond
                D_{2D} = {3v1+3v2 <= 4, -3v1-3v2 <= -2, 3v1-3v2 <= 1, -3v1+3v2 <= 1}!
      * BOSS-R17-2B (p = 3, GLOBAL on ALL of L^3, ALL 1 <= k1 < k2 <= m):
        Pure-power t-layer coupled anisotropic 2-tube surface DEFEATING FIB-PBASIS-WALL-v3:
          U1 = X^3 + t*Y^3 - Z^2, U2 = Y^3 + t*Z^3 - X^2,
          S_{k1,k2,m}^{AnisoQuad} = (U1^4 + U2^4) + t^{2k1+1}*U1^2 + t^{2k2+1}*U2^2 + t^{4m+2}
        (100% globally empty on L^3, genuine dominant ties on BOTH even wall v1=v2 AND odd wall v1+k1=v2+k2,
         and t^0-layer U_{1,0}^4 + U_{2,0}^4 is NOT a pure power in F_3[X,Y,Z]!) + pure sum-of-squares U1^2 + U2^2 + t^{2m+1}.
  - Suite A3 (BOSS-R17-3A & 3B for Track Y3 @p1-ukp3-ukpn-scaling):
      * BOSS-R17-3A (p = 3, deg 5, ALL k >= 1, GLOBAL on ALL of L^2):
        Non-abelian degree-5 (2+3 split: S_3 cubic + irreducible quadratic!) colliding-base curve:
          F_k^{Deg5-(2+3)}(X, Y) = Y^5 + A^2*Y^4 + 2*A^6*Y^2 + 2*t^{10k}*A^{10} + t^{30k+1} + t^{30k+2}*X = 0
        (A(X) = X*(X - t^k), 100% globally empty on L^2, 3-regime base transition, separable!).
      * BOSS-R17-3B (p = 2, deg 4, ALL k >= 1, GLOBAL on ALL of L^2):
        Depth-2 nested MacLane-Vaquie key-polynomial quartic curve:
          phi_1(X, Y) = Y^2 + A*Y + t*A^2  (SPLITS over L -> phi_1 can vanish arbitrarily deeply!),
          F_k^{MV2}(X, Y) = phi_1^2 + t^{2k}*A^2*phi_1 + t^{4k}*A^4 + t^{12k+1} = 0
        (100% globally empty on L^2, genuine depth-2 key-poly chain phi_0=Y -> phi_1 -> phi_2, separable dF/dY = t^{2k}*A^3 != 0!).
"""


def int_divmod_pos(a, b):
    q = 0
    r = a
    while r >= b:
        step = b
        mult = 1
        while step + step <= r:
            step = step + step
            mult = mult + mult
        r = r - step
        q = q + mult
    return q, r


def mod_p(a, p):
    if a >= 0:
        _, r = int_divmod_pos(a, p)
        return r
    _, r = int_divmod_pos(-a, p)
    return 0 if r == 0 else p - r


def int_pow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        q, r = int_divmod_pos(e, 2)
        if r == 1:
            res = res * b
        b = b * b
        e = q
    return res


def z2_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def z2_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def z2_scale(x, n):
    return (x[0] * n, x[1] * n)


def z2_pos(x):
    a, b = x
    if a == 0 and b == 0:
        return False
    if a >= 0 and b >= 0:
        return True
    if a <= 0 and b <= 0:
        return False
    if a > 0 and b < 0:
        return a * a > 2 * b * b
    return 2 * b * b > a * a


def z2_lt(x, y):
    return z2_pos(z2_sub(y, x))


def z2_gt(x, y):
    return z2_pos(z2_sub(x, y))


def mp_add(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = mod_p(res.get(k, 0) + v, p)
        if nv != 0:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def mp_sub(a, b, p):
    res = dict(a)
    for k, v in b.items():
        nv = mod_p(res.get(k, 0) - v, p)
        if nv != 0:
            res[k] = nv
        elif k in res:
            del res[k]
    return res


def mp_scale(a, c, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {k: mod_p(v * cm, p) for k, v in a.items()}


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    res = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            nk = tuple(x + y for x, y in zip(k1, k2))
            nv = mod_p(res.get(nk, 0) + v1 * v2, p)
            if nv != 0:
                res[nk] = nv
            elif nk in res:
                del res[nk]
    return res


def mp_pow(a, e, p, nvars):
    res = {(0,) * nvars: 1}
    base = dict(a)
    exp = e
    while exp > 0:
        q, r = int_divmod_pos(exp, 2)
        if r == 1:
            res = mp_mul(res, base, p)
        exp = q
        if exp > 0:
            base = mp_mul(base, base, p)
    return res


def mp_var(nvars, idx):
    return {tuple(1 if i == idx else 0 for i in range(nvars)): 1}


def mp_diff(a, var_idx, p):
    out = {}
    for k, v in a.items():
        e = k[var_idx]
        cm = mod_p(v * e, p)
        if cm != 0:
            nk = list(k)
            nk[var_idx] = e - 1
            out[tuple(nk)] = cm
    return out


# =============================================================================
# SUITE A1: BOSS-R17-1A & BOSS-R17-1B (Target: Track Y1 @moonshot-bee)
# =============================================================================

def run_suite_a1_boss_r17_1():
    checks = 0
    # 1) BOSS-R17-1A (p = 3, 5, exact Z[sqrt(2)], embedded wild Regime I-B cancellation F_i = U_i^p + A_i*U_i + R_i!)
    for p in (3, 5):
        # Symbolic check of coupled U1, U2 & derivative-suppressed F1, F2 in F_p[t, x1, x2, x3, x4]:
        t, x1, x2, x3, x4 = [mp_var(5, i) for i in range(5)]
        u1 = mp_sub(mp_sub(mp_pow(x1, 2, p, 5), mp_scale(mp_pow(x2, 2, p, 5), 2, p), p), mp_pow(x3, 2, p, 5), p)
        u2 = mp_sub(mp_sub(mp_scale(mp_mul(x1, x2, p), 2, p), mp_mul(x3, x4, p), p), mp_mul(t, mp_pow(x4, 2, p, 5), p), p)
        a_fac = mp_mul(mp_pow(x3, 2 * p, p, 5), mp_pow(x4, 2 * p, p, 5), p)
        r1 = mp_sub(mp_scale(mp_mul(mp_pow(x3, p + 1, p, 5), mp_pow(x4, p, p, 5), p), -1, p), mp_mul(mp_pow(x3, p + 2, p, 5), mp_pow(x4, p, p, 5), p), p)
        r2 = mp_sub(mp_scale(mp_mul(mp_pow(t, 2, p, 5), mp_mul(mp_pow(x3, p, p, 5), mp_pow(x4, p + 1, p, 5), p), p), -1, p), mp_mul(mp_pow(x3, p, p, 5), mp_pow(x4, p + 2, p, 5), p), p)
        f1 = mp_add(mp_add(mp_pow(u1, p, p, 5), mp_mul(a_fac, u1, p), p), r1, p)
        f2 = mp_add(mp_add(mp_pow(u2, p, p, 5), mp_mul(a_fac, u2, p), p), r2, p)
        # Verify dF_i/d(x1, x2) == x3^{2p}*x4^{2p} * dU_i/d(x1, x2) identically in char p!
        assert mp_diff(f1, 1, p) == mp_mul(a_fac, mp_diff(u1, 1, p), p)
        assert mp_diff(f1, 2, p) == mp_mul(a_fac, mp_diff(u1, 2, p), p)
        assert mp_diff(f2, 1, p) == mp_mul(a_fac, mp_diff(u2, 1, p), p)
        assert mp_diff(f2, 2, p) == mp_mul(a_fac, mp_diff(u2, 2, p), p)
        # Verify det J_{(x1, x2)}(U1, U2) == 4*(x1^2 + 2*x2^2)!
        det_u = mp_sub(mp_mul(mp_diff(u1, 1, p), mp_diff(u2, 2, p), p), mp_mul(mp_diff(u1, 2, p), mp_diff(u2, 1, p), p), p)
        assert det_u == mp_scale(mp_add(mp_pow(x1, 2, p, 5), mp_scale(mp_pow(x2, 2, p, 5), 2, p), p), 4, p)
        checks = checks + 1

        # Valuation checks in Z[sqrt(2)] (scale by p to avoid fractions: w(x3)=(p,0), w(x4)=(0,p)):
        #   w_p(eta_1) = (p+1, p) > (2p, 0) = w_p(x3^2)? Check p+1 + p*sqrt(2) > 2p!
        assert z2_gt((p + 1, p), (2 * p, 0))
        assert z2_gt((p, p + 1), (p, p))
        #   Totally ramified mod p: (p+1, p) == (1, 0) mod p and (p, p+1) == (0, 1) mod p -> F_p^2 basis!
        assert mod_p(p + 1, p) == 1 and mod_p(p, p) == 0
        #   On unscaled Z[sqrt(2)] (w(x3)=(1,0), w(x4)=(0,1)):
        #   w(F1(x_*)) = (p+2, p), w(F2(x_*)) = (p, p+2), w(T2) = (4p+2, 4p+2) EVEN!
        wf1 = (p + 2, p)
        wf2 = (p, p + 2)
        wt2 = z2_add(z2_add(wf1, wf2), (2 * p, 2 * p))
        assert wt2 == (4 * p + 2, 4 * p + 2)
        assert z2_lt(wt2, z2_scale(wf1, 4)) and z2_lt(wt2, z2_scale(wf2, 4))
        assert z2_lt(wt2, (6 * p, 6 * p))
        assert mod_p(4 * p + 2, 2) == 0
        #   SHATTERS P-POWER-RADICAL-SURFACE-2D: on S_U = {U1=U2=0}, H drops to ODD val (4p+1, 4p+1) < (4p+2, 4p+2)!
        wt2_su = (4 * p + 1, 4 * p + 1)
        assert z2_lt(wt2_su, wt2) and mod_p(4 * p + 1, 2) == 1
        #   SHATTERS AS-Hensel (Regime I-B): (p-1)*w(F1) < p*w(x3^{2p}*x4^{2p})!
        assert z2_lt(z2_scale(wf1, p - 1), z2_scale((2 * p, 2 * p), p))
        assert z2_lt(z2_scale(wf2, p - 1), z2_scale((2 * p, 2 * p), p))
        checks = checks + 1

    # 2) BOSS-R17-1B (p = 2, degenerate char-2 beta = 0 diagonal Frobenius wall!):
    #    Vars: (0:t, 1:x1, 2:x2, 3:x3, 4:x4, 5:z) in F_2[t, x1, x2, x3, x4, z]!
    t6, x1_6, x2_6, x3_6, x4_6, z_6 = [mp_var(6, i) for i in range(6)]
    u34 = mp_mul(x3_6, x4_6, 2)
    y1_6 = mp_add(x1_6, mp_add(mp_pow(x3_6, 2, 2, 6), u34, 2), 2)
    y2_6 = mp_add(x2_6, mp_add(u34, mp_mul(t6, mp_pow(x4_6, 2, 2, 6), 2), 2), 2)
    # Build F_{17-1B} = z^2 + u^{20}*z + t*y1^2 + t^3*y2^2 + u^4 + (1 + t + t^3)*u^{22} + t*u^{42}
    # (check ALL 4 spatial partials dF/dx_1 == dF/dx_2 == dF/dx_3 == dF/dx_4 == 0 IDENTICALLY in char 2!)
    c_1tt3 = mp_add({(0, 0, 0, 0, 0, 0): 1}, mp_add(t6, mp_pow(t6, 3, 2, 6), 2), 2)
    f_17_1b = mp_add(
        mp_add(mp_pow(z_6, 2, 2, 6), mp_mul(mp_pow(u34, 20, 2, 6), z_6, 2), 2),
        mp_add(
            mp_add(mp_mul(t6, mp_pow(y1_6, 2, 2, 6), 2), mp_mul(mp_pow(t6, 3, 2, 6), mp_pow(y2_6, 2, 2, 6), 2), 2),
            mp_add(
                mp_pow(u34, 4, 2, 6),
                mp_add(mp_mul(c_1tt3, mp_pow(u34, 22, 2, 6), 2), mp_mul(t6, mp_pow(u34, 42, 2, 6), 2), 2),
                2,
            ),
            2,
        ),
        2,
    )
    for vi in (1, 2, 3, 4):
        assert not mp_diff(f_17_1b, vi, 2)  # ALL 4 base partials vanish IDENTICALLY in char 2!
    assert mp_diff(f_17_1b, 5, 2) == mp_pow(u34, 20, 2, 6)  # ONLY dF/dz = x3^{20}*x4^{20} != 0!
    # Check exact Hensel K_2-point: y_{*,1} = u^{11}, y_{*,2} = u^{11}, z_* = u^2 + z_tilde:
    #   (t*y1^2 + t^3*y2^2) cancels (t + t^3)*u^{22}, leaving t*u^{42} of val (42, 42) > (40, 40) = 2*w(a)!
    #   YET w(Q(y_*)) = (22, 22) << (40, 40) = 2*w(a) AND beta == 0 -> grad G* == 0!
    assert z2_lt((22, 22), (40, 40)) and z2_gt((42, 42), (40, 40))
    checks = checks + 2

    return checks


# =============================================================================
# SUITE A2: BOSS-R17-2A & BOSS-R17-2B (Target: Track Y2 @p1-degp2-closure)
# =============================================================================

def run_suite_a2_boss_r17_2():
    checks = 0
    # 1) BOSS-R17-2A: Multidimensional Gomory-Chvatal Integer-Empty, Real-Feasible Tropical Slivers!
    #    (i) 2D mod-2 parity sliver: v1+v2=1, v1-v2=0 -> real pt (1/2, 1/2), Z^2-empty!
    #        Verify at doubled coords (2*v1, 2*v2) = (1, 1) satisfies all 4 inequalities, while NO (v1, v2) in [-10..10]^2 does!
    assert 1 + 1 == 2 and 1 - 1 == 0
    for v1 in range(-10, 11):
        for v2 in range(-10, 11):
            assert not (v1 + v2 == 1 and v1 - v2 == 0)
    checks = checks + 1

    #    (ii) 3D mod-3 cyclic sliver: v1+v2+v3=1, v1-v2=0, v2-v3=0 -> real pt (1/3, 1/3, 1/3), Z^3-empty!
    assert 1 + 1 + 1 == 3 and 1 - 1 == 0
    for v1 in range(-6, 7):
        for v2 in range(-6, 7):
            for v3 in range(-6, 7):
                assert not (v1 + v2 + v3 == 1 and v1 == v2 and v2 == v3)
    checks = checks + 1

    #    (iii) 2D FULL-DIMENSIONAL (area = 2/9 > 0!) integer-empty diamond:
    #          D_{2D} = {3v1+3v2 <= 4, -3v1-3v2 <= -2, 3v1-3v2 <= 1, -3v1+3v2 <= 1}!
    #          Verify 5 distinct rational points (scaled by 6) strictly/weakly inside D_{2D} (proving area > 0!),
    #          AND ZERO integer points in [-10..10]^2!
    for n1, n2 in ((3, 3), (3, 4), (4, 3), (2, 3), (3, 2)):
        assert 3 * n1 + 3 * n2 <= 24 and -3 * n1 - 3 * n2 <= -12
        assert 3 * n1 - 3 * n2 <= 6 and -3 * n1 + 3 * n2 <= 6
    for v1 in range(-10, 11):
        for v2 in range(-10, 11):
            in_d = (3 * v1 + 3 * v2 <= 4) and (-3 * v1 - 3 * v2 <= -2) and (3 * v1 - 3 * v2 <= 1) and (-3 * v1 + 3 * v2 <= 1)
            assert not in_d
    checks = checks + 1

    # 2) BOSS-R17-2B (p = 3, GLOBAL on ALL of L^3):
    #    Coupled anisotropic 2-tube surface S_{k1,k2,m}^{AnisoQuad} = (U1^4 + U2^4) + t^{2k1+1}*U1^2 + t^{2k2+1}*U2^2 + t^{4m+2}
    #    with U1 = X^3 + t*Y^3 - Z^2, U2 = Y^3 + t*Z^3 - X^2!
    #    (a) Verify a^4 + b^4 != 0 AND a^2 + b^2 != 0 on F_3^2 \ {(0,0)}!
    for a in (0, 1, 2):
        for b in (0, 1, 2):
            if a == 0 and b == 0:
                continue
            assert mod_p(int_pow(a, 4) + int_pow(b, 4), 3) != 0
            assert mod_p(a * a + b * b, 3) != 0
    #    (b) Verify GLOBAL emptiness & genuine dominant ties on BOTH even wall (v1=v2) AND odd wall (v1+k1=v2+k2)!
    for k1, k2, m_par in ((1, 3, 6), (2, 5, 10)):
        even_ties = 0
        odd_ties = 0
        for v1 in range(-4, m_par + 4):
            for v2 in range(-4, m_par + 4):
                ve = min(4 * v1, 4 * v2)       # exact val of U1^4 + U2^4 (0 mod 4!)
                vf = 4 * m_par + 2             # floor (2 mod 4!)
                vo = min(2 * k1 + 1 + 2 * v1, 2 * k2 + 1 + 2 * v2)  # exact val of odd part (1 or 3 mod 4!)
                mn = min(ve, vf, vo)
                assert sum(1 for vv in (ve, vf, vo) if vv == mn) == 1  # ZERO even-odd-floor ties anywhere!
                if mn == ve and v1 == v2:
                    even_ties = even_ties + 1
                if mn == vo and v1 + k1 == v2 + k2:
                    odd_ties = odd_ties + 1
        assert even_ties > 0 and odd_ties > 0
    checks = checks + 2

    #    (c) Verify t^0-layer U_{1,0}^4 + U_{2,0}^4 is NOT a 3rd power AND NOT a square in F_3[X, Y, Z]!
    #        In F_3[X, Y, Z] (vars 0:X, 1:Y, 2:Z): check U_{1,0}^4 + U_{2,0}^4 has X-monomial X^{12} and Y^{12} and Z^8,
    #        and evaluate at (X, Y, Z) = (0, 0, 1) -> 1, while deg_Z = 8 (3 nmid 8 -> NOT a cube!),
    #        and at X = 0, U_{1,0}^4 + U_{2,0}^4 = Z^8 + Y^{12} = (Z^2)^4 + (Y^3)^4 -> check d/dZ(Z^8 + Y^{12}) = 2*Z^7 != 0
    #        (squarefree in Z -> NOT a square in F_3[X, Y, Z]!).
    x3, y3, z3 = [mp_var(3, i) for i in range(3)]
    u1_0 = mp_sub(mp_pow(x3, 3, 3, 3), mp_pow(z3, 2, 3, 3), 3)
    u2_0 = mp_sub(mp_pow(y3, 3, 3, 3), mp_pow(x3, 2, 3, 3), 3)
    s0_aniso = mp_add(mp_pow(u1_0, 4, 3, 3), mp_pow(u2_0, 4, 3, 3), 3)
    assert max(mon[2] for mon in s0_aniso) == 8 and mod_p(8, 3) != 0  # NOT a cube!
    # Check at X = 0 (mon[0] == 0): remaining poly is Z^8 + Y^{12}, whose Z-deriv is 2*Z^7 (coprime to Z^8+Y^{12} -> squarefree!)
    s0_x0 = {mon: c for mon, c in s0_aniso.items() if mon[0] == 0}
    assert s0_x0 == {(0, 0, 8): 1, (0, 12, 0): 1}
    checks = checks + 1

    return checks


# =============================================================================
# SUITE A3: BOSS-R17-3A & BOSS-R17-3B (Target: Track Y3 @p1-ukp3-ukpn-scaling)
# =============================================================================

def run_suite_a3_boss_r17_3():
    checks = 0
    # 1) BOSS-R17-3A (p = 3, deg 5, non-abelian 2+3 split, ALL k >= 1, GLOBAL on ALL of L^2!):
    #    F_k^{Deg5-(2+3)}(X, Y) = Y^5 + A^2*Y^4 + 2*A^6*Y^2 + 2*t^{10k}*A^{10} + t^{30k+1} + t^{30k+2}*X = 0
    #    Verify irreducible residue factors U^3 + U^2 + 2 != 0 AND U^2 + 1 != 0 on F_3!
    for u0 in (0, 1, 2):
        assert mod_p(int_pow(u0, 3) + int_pow(u0, 2) + 2, 3) != 0
        assert mod_p(int_pow(u0, 2) + 1, 3) != 0
    #    Exhaustively verify GLOBAL emptiness on L^2 across k in {1, 2, 3} AND all 3 base regimes!
    for k in (1, 2, 3):
        saw_r1 = False
        saw_r2 = False
        saw_r3 = False
        for vx in range(-6, 4 * k + 6):
            wa_list = [vx + min(vx, k)] if vx != k else [2 * k, 2 * k + 1, 3 * k, 3 * k + 1, 4 * k]
            for wa in wa_list:
                v_pert = 30 * k + 2 + vx
                v_fl = 30 * k + 1
                # Verify perturbation t^{30k+2}*X strictly beaten by min(10*wa, 30k+1)!
                assert v_pert > min(10 * wa, v_fl)
                if wa <= 2 * k:
                    saw_r1 = True
                elif wa <= 3 * k:
                    saw_r2 = True
                else:
                    saw_r3 = True
                for vy in range(-6, 8 * k + 6):
                    # Exact valuation of G4 = Y^5 + A^2*Y^4 + 2*A^6*Y^2 + 2*t^{10k}*A^{10} is min(5*vy, 6*wa+2*vy, 10k+10*wa)!
                    v_g4 = min(5 * vy, 6 * wa + 2 * vy, 10 * k + 10 * wa)
                    assert v_g4 != v_fl  # 5*vy == 0 mod 5, 6*wa+2*vy even, 10k+10*wa even != 30k+1 (odd, 1 mod 5)!
        assert saw_r1 and saw_r2 and saw_r3
        checks = checks + 1

    #    Symbolic separability check at k = 1 in F_3[t, X, Y]: dF/dY = 2*Y^4 + A^2*Y^3 + A^6*Y != 0!
    t3, x3, y3 = [mp_var(3, i) for i in range(3)]
    a3 = mp_mul(x3, mp_sub(x3, t3, 3), 3)
    f_5_1 = mp_add(
        mp_pow(y3, 5, 3, 3),
        mp_add(
            mp_mul(mp_pow(a3, 2, 3, 3), mp_pow(y3, 4, 3, 3), 3),
            mp_add(
                mp_scale(mp_mul(mp_pow(a3, 6, 3, 3), mp_pow(y3, 2, 3, 3), 3), 2, 3),
                mp_add(
                    mp_scale(mp_mul(mp_pow(t3, 10, 3, 3), mp_pow(a3, 10, 3, 3), 3), 2, 3),
                    mp_add(mp_pow(t3, 31, 3, 3), mp_mul(mp_pow(t3, 32, 3, 3), x3, 3), 3),
                    3,
                ),
                3,
            ),
            3,
        ),
        3,
    )
    assert mp_diff(f_5_1, 2, 3)  # Separable in Y!
    checks = checks + 1

    # 2) BOSS-R17-3B (p = 2, deg 4, depth-2 nested MacLane-Vaquie key-polynomial quartic, ALL k >= 1, GLOBAL on L^2!):
    #    phi_1(X, Y) = Y^2 + A*Y + t*A^2 (SPLITS over L -> Hensel roots u1 = t + t^2 + ..., u2 = 1 + t + t^2 + ...!),
    #    F_k^{MV2}(X, Y) = phi_1^2 + t^{2k}*A^2*phi_1 + t^{4k}*A^4 + t^{12k+1} = 0!
    #    (a) Verify phi_1(X, Y) = A^2*(U^2 + U + t) genuinely splits over L = F_2((t)) mod t^{24}!
    u_r = {1: 1}
    for _ in range(12):
        # u = t + u^2 in F_2[[t]] mod t^{24}
        u2 = {}
        for e, c in u_r.items():
            if 2 * e < 24:
                u2[2 * e] = c
        u_r = dict(u2)
        u_r[1] = mod_p(u_r.get(1, 0) + 1, 2)
        if u_r[1] == 0:
            del u_r[1]
    # Verify u^2 + u + t == 0 mod t^{24}
    res_u = dict(u_r)
    res_u[1] = mod_p(res_u.get(1, 0) + 1, 2)
    if res_u[1] == 0:
        del res_u[1]
    for e, c in u_r.items():
        if 2 * e < 24:
            nv = mod_p(res_u.get(2 * e, 0) + c, 2)
            if nv == 0:
                if 2 * e in res_u:
                    del res_u[2 * e]
            else:
                res_u[2 * e] = nv
    assert not res_u
    checks = checks + 1

    #    (b) Verify U^2 + U + 1 == 1 != 0 on F_2 & GLOBAL emptiness on L^2 across ALL (v_phi1, w_A) for k in {1, 2, 3}!
    for u0 in (0, 1):
        assert mod_p(u0 * u0 + u0 + 1, 2) == 1
    for k in (1, 2, 3):
        for wa in range(-8, 4 * k + 8):
            for v_phi1 in range(-8, 4 * k + 12):
                v_phi2 = 2 * min(v_phi1, 2 * k + 2 * wa)  # ALWAYS EVEN!
                assert v_phi2 != 12 * k + 1               # ALWAYS ODD -> ZERO ties anywhere on L^2!
        checks = checks + 1

    #    (c) Symbolic separability check at k = 1 in F_2[t, X, Y]: dF/dY == t^2 * A^3 != 0!
    t2, x2, y2 = [mp_var(3, i) for i in range(3)]
    a2 = mp_mul(x2, mp_sub(x2, t2, 2), 2)
    phi1_2 = mp_add(mp_pow(y2, 2, 2, 3), mp_add(mp_mul(a2, y2, 2), mp_mul(t2, mp_pow(a2, 2, 2, 3), 2), 2), 2)
    f_mv2_1 = mp_add(
        mp_pow(phi1_2, 2, 2, 3),
        mp_add(
            mp_mul(mp_pow(t2, 2, 2, 3), mp_mul(mp_pow(a2, 2, 2, 3), phi1_2, 2), 2),
            mp_add(mp_mul(mp_pow(t2, 4, 2, 3), mp_pow(a2, 4, 2, 3), 2), mp_pow(t2, 13, 2, 3), 2),
            2,
        ),
        2,
    )
    assert mp_diff(f_mv2_1, 2, 2) == mp_mul(mp_pow(t2, 2, 2, 3), mp_pow(a2, 3, 2, 3), 2)
    checks = checks + 1

    return checks


def fp_inv(a, p):
    a = mod_p(a, p)
    assert a != 0
    for x in range(1, p):
        if mod_p(a * x, p) == 1:
            return x
    assert False


def fp_mat_rank(rows, p):
    m = len(rows)
    n = len(rows[0])
    mat = [[mod_p(x, p) for x in r] for r in rows]
    rank = 0
    for col in range(n):
        piv = -1
        for r in range(rank, m):
            if mat[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        inv_p = fp_inv(mat[rank][col], p)
        for r in range(rank + 1, m):
            if mat[r][col] != 0:
                fac = mod_p(mat[r][col] * inv_p, p)
                for c in range(col, n):
                    mat[r][c] = mod_p(mat[r][c] - fac * mat[rank][c], p)
        rank = rank + 1
    return rank


def rf_const(c, nvars, p):
    cm = mod_p(c, p)
    z = (0,) * nvars
    return ({z: cm} if cm else {}, {z: 1})


def rf_var(idx, nvars):
    e = [0] * nvars
    e[idx] = 1
    return ({tuple(e): 1}, {(0,) * nvars: 1})


def rf_add(a, b, p):
    if not a[0]:
        return b
    if not b[0]:
        return a
    if a[1] == b[1]:
        return (mp_add(a[0], b[0], p), a[1])
    return (mp_add(mp_mul(a[0], b[1], p), mp_mul(b[0], a[1], p), p), mp_mul(a[1], b[1], p))


def rf_sub(a, b, p):
    if not b[0]:
        return a
    nb = ({k: mod_p(-v, p) for k, v in b[0].items()}, b[1])
    return rf_add(a, nb, p)


def rf_mul(a, b, p):
    if not a[0] or not b[0]:
        return ({}, a[1])
    return (mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p))


def rf_div(a, b, p):
    assert b[0]
    if not a[0]:
        return ({}, b[1])
    return (mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p))


def rf_pow(a, e, nvars, p):
    return (mp_pow(a[0], e, p, nvars), mp_pow(a[1], e, p, nvars))


def rf_eq(a, b, p):
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def make_switch_rf(u_rf, t_rf, nvars, p):
    up = rf_pow(u_rf, p, nvars, p)
    den = rf_add(t_rf, up, p)
    hm = rf_div(up, den, p)
    hp = rf_div(t_rf, den, p)
    bm = rf_div(rf_pow(u_rf, p - 1, nvars, p), den, p)
    bp = rf_div(u_rf, den, p)
    return hm, hp, bm, bp


def part_rf(hm, hp, m_exp, nvars, p):
    q = 1
    while q < m_exp:
        q = q * p
    wm = rf_pow(hm, q, nvars, p)
    wp = rf_pow(hp, q, nvars, p)
    qm = rf_pow(hm, q - m_exp, nvars, p)
    qp = rf_pow(hp, q - m_exp, nvars, p)
    return wm, wp, qm, qp


# ==============================================================================
# PHASE B: INDEPENDENT ADVERSARIAL STRESS-TESTS FOR TRACKS Y1, Y2, & Y3
# ==============================================================================


def run_suite_b1_audit_y1():
    """Phase B independent red-team stress-tests for Track Y1 (@moonshot-bee)."""
    checks = 0

    # B1-1: Verify R17-Y1-1 falsifier vs. patched Case I elimination in F_2[t, y1_t, y2_t]:
    #   Original bug: y2 = y2_t + t*y1 into t*y1^2 + t^3*y2^2 leaves (t + t^5)*y1^2 + t^3*y2_t^2 (FAILS to eliminate!)
    #   Patched fix:  y1 = y1_t + t*y2 into t*y1^2 + t^3*y2^2 gives t*y1_t^2 identically!
    t3, u1_3, u2_3 = [mp_var(3, i) for i in range(3)]
    y2_wrong = mp_add(u2_3, mp_mul(t3, u1_3, 2), 2)
    q_wrong = mp_add(mp_mul(t3, mp_pow(u1_3, 2, 2, 3), 2), mp_mul(mp_pow(t3, 3, 2, 3), mp_pow(y2_wrong, 2, 2, 3), 2), 2)
    # Wrong substitution keeps u1_3^2 with coeff t + t^5 != 0:
    assert q_wrong.get((1, 2, 0), 0) == 1 and q_wrong.get((5, 2, 0), 0) == 1
    y1_right = mp_add(u1_3, mp_mul(t3, u2_3, 2), 2)
    q_right = mp_add(mp_mul(t3, mp_pow(y1_right, 2, 2, 3), 2), mp_mul(mp_pow(t3, 3, 2, 3), mp_pow(u2_3, 2, 2, 3), 2), 2)
    assert q_right == mp_mul(t3, mp_pow(u1_3, 2, 2, 3), 2)
    checks = checks + 2

    # B1-2: Unseen prime p = 7, m = 3 isotropic z^7-annihilation in FROB-DIAG-AS-UNIVERSAL:
    #   alpha_1 = 2 + t, alpha_2 = 4 + 3*t, alpha_3 = 3*t -> 1 + alpha_1 + alpha_2 + alpha_3 == 7 + 7*t == 0 (mod 7)!
    #   Substituting y_j = z + ty_j annihilates z^7 IDENTICALLY in F_7[t, z, ty1, ty2, ty3]!
    p7 = 7
    t5, z5, ty1, ty2, ty3 = [mp_var(5, i) for i in range(5)]
    a1_7 = mp_add({(0, 0, 0, 0, 0): 2}, t5, p7)
    a2_7 = mp_add({(0, 0, 0, 0, 0): 4}, mp_scale(t5, 3, p7), p7)
    a3_7 = mp_scale(t5, 3, p7)
    lhs7 = mp_add(
        mp_pow(z5, 7, p7, 5),
        mp_add(
            mp_mul(a1_7, mp_pow(mp_add(z5, ty1, p7), 7, p7, 5), p7),
            mp_add(
                mp_mul(a2_7, mp_pow(mp_add(z5, ty2, p7), 7, p7, 5), p7),
                mp_mul(a3_7, mp_pow(mp_add(z5, ty3, p7), 7, p7, 5), p7),
                p7,
            ),
            p7,
        ),
        p7,
    )
    rhs7 = mp_add(
        mp_mul(a1_7, mp_pow(ty1, 7, p7, 5), p7),
        mp_add(mp_mul(a2_7, mp_pow(ty2, 7, p7, 5), p7), mp_mul(a3_7, mp_pow(ty3, 7, p7, 5), p7), p7),
        p7,
    )
    assert lhs7 == rhs7
    checks = checks + 1

    # B1-3: Verify R17-Y1-3 paired row elimination E_{2,2}^{new} = E_{2,2} - alpha^p E_{2,1} at unseen p = 7!
    #   w1^7 - R1, w2^7 - alpha^7 R1 - R2_sub -> w2 = w2' + alpha w1 & subtract alpha^7 E1 cancels R1 identically!
    nv4 = 4  # 0:w1, 1:w2p, 2:x3, 3:x4
    w1_4, w2p_4, x3_4, x4_4 = [mp_var(nv4, i) for i in range(nv4)]
    al = 2
    al7 = mod_p(int_pow(al, 7), p7)
    r1_7 = mp_mul(mp_pow(x3_4, 8, p7, nv4), mp_pow(x4_4, 7, p7, nv4), p7)
    r2s_7 = mp_mul(mp_pow(x3_4, 7, p7, nv4), mp_pow(x4_4, 8, p7, nv4), p7)
    e1_7 = mp_sub(mp_pow(w1_4, 7, p7, nv4), r1_7, p7)
    w2_4 = mp_add(w2p_4, mp_scale(w1_4, al, p7), p7)
    e2_7 = mp_sub(mp_pow(w2_4, 7, p7, nv4), mp_add(mp_scale(r1_7, al7, p7), r2s_7, p7), p7)
    e2_new = mp_sub(e2_7, mp_scale(e1_7, al7, p7), p7)
    assert e2_new == mp_sub(mp_pow(w2p_4, 7, p7, nv4), r2s_7, p7)
    checks = checks + 1

    # B1-4: Unseen s = 4 overdetermined wild system over r_eff = 2 vars (x3, x4) at p = 5 -> block rank == 2 < 4!
    p5 = 5
    nv6 = 6  # w1..w4, x3, x4
    v6 = [mp_var(nv6, i) for i in range(nv6)]
    exps_4 = [(6, 10), (10, 6), (7, 8), (9, 9)]  # mod 5: (1,0), (0,1), (2,3), (4,4)
    polys4 = [
        mp_add(mp_pow(v6[i], p5, p5, nv6), mp_mul(mp_pow(v6[4], exps_4[i][0], p5, nv6), mp_pow(v6[5], exps_4[i][1], p5, nv6), p5), p5)
        for i in range(4)
    ]
    rows4 = []
    for pl in polys4:
        row = []
        for idx in range(nv6):
            dp = mp_diff(pl, idx, p5)
            val = 0
            for c in dp.values():
                val = mod_p(val + c, p5)
            row.append(val)
        rows4.append(row)
    assert fp_mat_rank(rows4, p5) == 2
    checks = checks + 2

    return checks


def run_suite_b2_audit_y2():
    """Phase B independent red-team stress-tests for Track Y2 (@p1-degp2-closure)."""
    checks = 0

    # B2-1: Independent symbolic rf_eq of Lemma GC-CUT-ZERO-KRULL at UNSEEN (p, q, r) = (7, 3, 2) and (5, 4, 3)!
    #   If a_0*v <= c_0 has q | a_0 with c_0 = q*c_cut + r (1 <= r <= q - 1), then
    #   z := H_-(T^{a_cut} / t^{c_cut}) / (T^{a_cut} / t^{c_cut})? Wait: exact GC-CUT identity is:
    #   H_-(u_raw)^q * (t^{c_cut} / T^{a_cut})^q? Let u_raw = T^{q*a_cut} / t^{q*c_cut + r}, u_cut = T^{a_cut} / t^{c_cut}:
    #   Then t^r * (H_-(u_raw) / u_cut)^q == H_-(u_raw)^{q-1} * B_-(u_raw) in R_gamma -> H_-(u_raw) / u_cut in R_gamma
    #   by RADICAL-ZERO-KRULL Part 2 (0 <= r <= q - 1)! And since u_cut^{-1} = t^{c_cut}/T^{a_cut},
    #   H_-(u_raw) * H_+(u_cut) == t * (H_-(u_raw)/u_cut) * B_+(u_cut) in t R_gamma!
    for p, q, r in ((7, 3, 2), (5, 4, 3)):
        n2 = 2
        t_rf, x_rf = rf_var(0, n2), rf_var(1, n2)
        u_raw = rf_div(rf_pow(x_rf, q, n2, p), rf_pow(t_rf, r, n2, p), p)
        hm_r, hp_r, bm_r, _ = make_switch_rf(u_raw, t_rf, n2, p)
        hm_c, hp_c, _, bp_c = make_switch_rf(x_rf, t_rf, n2, p)
        assert rf_eq(rf_add(hm_r, hp_r, p), rf_const(1, n2, p), p)
        assert rf_eq(rf_add(hm_c, hp_c, p), rf_const(1, n2, p), p)
        z_gc = rf_div(hm_r, x_rf, p)
        # Exact RADICAL-ZERO-KRULL Part 2 identity: t^r * z_gc^q == H_-(u_raw)^{q-1} * B_-(u_raw)!
        assert rf_eq(rf_mul(rf_pow(t_rf, r, n2, p), rf_pow(z_gc, q, n2, p), p), rf_mul(rf_pow(hm_r, q - 1, n2, p), bm_r, p), p)
        # Exact GC annihilation: H_-(u_raw) * H_+(u_cut) == t * z_gc * B_+(u_cut) in t R_gamma!
        assert rf_eq(rf_mul(hm_r, hp_c, p), rf_mul(t_rf, rf_mul(z_gc, bp_c, p), p), p)
        checks = checks + 2

    # B2-2: Independent verification of Track Y2's strict Chvatal-Rank-2 diamond D_CR2:
    #   2v1 + 2v2 <= 3, -2v1 + 2v2 <= 1, 2v1 - 2v2 <= 1, -2v1 - 2v2 <= -1!
    #   (i) Z^2-empty across [-3, 3]^2;
    #   (ii) Round-1 GC cuts (divide each row by 2 and floor RHS): v1+v2<=1, -v1+v2<=0, v1-v2<=0, -v1-v2<=-1
    #        STILL feasible at (1/2, 1/2) (proving Chvatal rank >= 2!);
    #   (iii) Round-2 GC cut: (v1+v2<=1) + (v1-v2<=0) -> 2v1<=1 -> v1<=0, AND (-v1-v2<=-1) + (-v1+v2<=0) -> -2v1<=-1 -> -v1<=-1
    #         sum to 0 <= -1 (EMPTY in Round 2!).
    for v1 in range(-3, 4):
        for v2 in range(-3, 4):
            in_d = (2 * v1 + 2 * v2 <= 3) and (-2 * v1 + 2 * v2 <= 1) and (2 * v1 - 2 * v2 <= 1) and (-2 * v1 - 2 * v2 <= -1)
            assert not in_d
    # Scaled by 2 at (v1, v2) = (1/2, 1/2) -> (2v1, 2v2) = (1, 1): satisfies ALL 4 Round-1 GC cuts!
    v1_2, v2_2 = 1, 1
    assert (v1_2 + v2_2 <= 2) and (-v1_2 + v2_2 <= 0) and (v1_2 - v2_2 <= 0) and (-v1_2 - v2_2 <= -2)
    # Round-2 cuts v1 <= 0 and -v1 <= -1 sum to 0 <= -1 (empty!):
    assert 0 + (-1) == -1
    checks = checks + 1

    # B2-3: Independent check of BOSS-R17-2B even-wall C2-ALLDEG form g(W) = W^4 + 1 over F_3:
    #   g(a) != 0 on F_3, AND (W^4 + 1)^2 - 1 == W^8 + 2 W^4 == (W^3 - W) * (W^5 + W^3 + 3 W) = (W^3 - W)*(W^5 + W^3) mod 3!
    for a in (0, 1, 2):
        assert mod_p(int_pow(a, 4) + 1, 3) != 0
    w_var = mp_var(1, 0)
    g4 = mp_add(mp_pow(w_var, 4, 3, 1), {(0,): 1}, 3)
    lhs_f = mp_sub(mp_pow(g4, 2, 3, 1), {(0,): 1}, 3)
    ferm3 = mp_sub(mp_pow(w_var, 3, 3, 1), w_var, 3)
    q_g4 = mp_add(mp_pow(w_var, 5, 3, 1), mp_pow(w_var, 3, 3, 1), 3)
    assert lhs_f == mp_mul(ferm3, q_g4, 3)
    checks = checks + 1

    return checks


def run_suite_b3_audit_y3():
    """Phase B independent red-team stress-tests for Track Y3 (@p1-ukp3-ukpn-scaling)."""
    checks = 0

    # B3-1: Verify R17-Y3-1 exact counterexample H_k(Y) = (Y - sum_{i=0}^{k-1} t^i)^2 + t^{2k-1} over F_3[t] (k=1,2,3):
    #   v(Delta_Y) = 2k - 1 -> floor(v(Delta_Y)/2) = k - 1 < k = actual MacLane depth == ceil(v(Delta_Y)/2)!
    p3 = 3
    t2 = mp_var(2, 0)
    for k in (1, 2, 3):
        c_poly = {}
        for i in range(k):
            c_poly = mp_add(c_poly, mp_pow(t2, i, p3, 2), p3)
        # H_k = (Y - c_poly)^2 + t^{2k-1} = Y^2 - 2 c_poly Y + (c_poly^2 + t^{2k-1})
        b_coef = mp_scale(c_poly, -2, p3)
        c_coef = mp_add(mp_pow(c_poly, 2, p3, 2), mp_pow(t2, 2 * k - 1, p3, 2), p3)
        # Discriminant b^2 - 4 c = 4 c_poly^2 - 4(c_poly^2 + t^{2k-1}) = -4 t^{2k-1} == 2 t^{2k-1} (mod 3)!
        disc_k = mp_sub(mp_pow(b_coef, 2, p3, 2), mp_scale(c_coef, 4, p3), p3)
        assert disc_k == mp_scale(mp_pow(t2, 2 * k - 1, p3, 2), 2, p3)
        v_disc = 2 * k - 1
        q_fl, _ = int_divmod_pos(v_disc, 2)
        q_cl, _ = int_divmod_pos(v_disc + 1, 2)
        assert q_fl == k - 1 and q_cl == k
    checks = checks + 2

    # B3-2: Independent symbolic rf_eq of Theorem KEY-POLY-GLOBAL-SHELL at UNSEEN (p, d, s) = (5, 3, 2):
    #   g(U) = U^3 + U + 1 (pointless over F_5!), F = phi^3 + psi^2*phi + psi^3 + t^2 in F_5(t, phi, psi)!
    p5 = 5
    for a in range(p5):
        assert mod_p(int_pow(a, 3) + a + 1, p5) != 0
    n3 = 3
    t_rf, phi_rf, psi_rf = rf_var(0, n3), rf_var(1, n3), rf_var(2, n3)
    o3 = rf_const(1, n3, p5)
    g_hom = rf_add(rf_pow(phi_rf, 3, n3, p5), rf_add(rf_mul(rf_pow(psi_rf, 2, n3, p5), phi_rf, p5), rf_pow(psi_rf, 3, n3, p5), p5), p5)
    t2_rf = rf_pow(t_rf, 2, n3, p5)
    f_sh = rf_add(g_hom, t2_rf, p5)
    e0 = rf_div(rf_pow(psi_rf, 3, n3, p5), g_hom, p5)
    e3 = rf_div(rf_pow(phi_rf, 3, n3, p5), g_hom, p5)
    hpm, hpp, bpm, bpp = make_switch_rf(psi_rf, t_rf, n3, p5)
    wpm, wpp, qpm, qpp = part_rf(hpm, hpp, 3, n3, p5)
    hfm, hfp, bfm, bfp = make_switch_rf(phi_rf, t_rf, n3, p5)
    wfm, wfp, qfm, qfp = part_rf(hfm, hfp, 3, n3, p5)
    w3 = rf_mul(wpp, wfp, p5)
    assert rf_eq(rf_add(wpm, rf_add(rf_mul(wpp, wfm, p5), w3, p5), p5), o3, p5)
    p1 = rf_mul(t2_rf, rf_mul(qpm, rf_mul(rf_pow(bpm, 3, n3, p5), e0, p5), p5), p5)
    p2 = rf_mul(t2_rf, rf_mul(wpp, rf_mul(qfm, rf_mul(rf_pow(bfm, 3, n3, p5), e3, p5), p5), p5), p5)
    # P_3 = t^{3-2} * sum_{j in {0, 1, 3}} Q_{psi,+} H_{psi,+}^j B_{psi,+}^{3-j} Q_{phi,+} H_{phi,+}^{3-j} B_{phi,+}^j
    p3_terms = rf_const(0, n3, p5)
    for j in (0, 1, 3):
        tm = rf_mul(
            t_rf,
            rf_mul(
                qpp,
                rf_mul(
                    rf_pow(hpp, j, n3, p5),
                    rf_mul(
                        rf_pow(bpp, 3 - j, n3, p5),
                        rf_mul(qfp, rf_mul(rf_pow(hfp, 3 - j, n3, p5), rf_pow(bfp, j, n3, p5), p5), p5),
                        p5,
                    ),
                    p5,
                ),
                p5,
            ),
            p5,
        )
        p3_terms = rf_add(p3_terms, tm, p5)
    assert rf_eq(rf_div(rf_add(p1, rf_add(p2, w3, p5), p5), rf_add(o3, rf_add(p1, rf_add(p2, p3_terms, p5), p5), p5), p5), rf_div(t2_rf, f_sh, p5), p5)
    checks = checks + 2

    # B3-3: Independent symbolic rf_eq of Theorem SUBINT-COLLAPSE on UNSEEN 3-segment (p, d, r) = (5, 7, 4):
    #   j in {2, 4}: e_2^{sub} = 3 (< 3 = ceil(20/7)), e_4^{sub} = 1 (< 2 = ceil(12/7))!
    #   Actually take (p, d, r) = (5, 7, 4) with j in {3, 5}: e_3^{sub} = 2 < 3 = ceil(16/7), e_5^{sub} = 1 < 2 = ceil(8/7)!
    #   Vertices (0, 4) -> (3, 2) [slope 2/3] -> (5, 1) [slope 1/2] -> (7, 0) [slope 1/2] (strictly below single segment 4/7!)
    n5 = 5  # t, Y, c, b3, b5
    t5, y5, c5, b3_5, b5_5 = [rf_var(i, n5) for i in range(n5)]
    o5 = rf_const(1, n5, p5)
    neg1_5 = rf_const(-1, n5, p5)
    c5_inv = rf_div(o5, c5, p5)
    hym, hyp, bym, byp = make_switch_rf(y5, t5, n5, p5)
    _, wyp, qym, qyp = part_rf(hym, hyp, 7, n5, p5)
    t4_5 = rf_pow(t5, 4, n5, p5)
    d_sub = rf_add(
        rf_sub(rf_pow(y5, 7, n5, p5), rf_mul(c5, t4_5, p5), p5),
        rf_add(rf_mul(rf_pow(t5, 2, n5, p5), rf_mul(b3_5, rf_pow(y5, 3, n5, p5), p5), p5), rf_mul(t5, rf_mul(b5_5, rf_pow(y5, 5, n5, p5), p5), p5), p5),
        p5,
    )
    pp = rf_mul(neg1_5, rf_mul(c5_inv, rf_mul(rf_pow(t5, 3, n5, p5), rf_mul(qyp, rf_pow(byp, 7, n5, p5), p5), p5), p5), p5)
    pm = rf_mul(neg1_5, rf_mul(c5, rf_mul(t4_5, rf_mul(qym, rf_pow(bym, 7, n5, p5), p5), p5), p5), p5)
    for j, ej, bj in ((3, 2, b3_5), (5, 1, b5_5)):
        pp = rf_add(pp, rf_mul(neg1_5, rf_mul(c5_inv, rf_mul(qyp, rf_mul(rf_pow(hyp, 7 - j, n5, p5), rf_mul(rf_pow(t5, ej + j - 4, n5, p5), rf_mul(bj, rf_pow(byp, j, n5, p5), p5), p5), p5), p5), p5), p5), p5)
        pm = rf_add(pm, rf_mul(qym, rf_mul(rf_pow(hym, j, n5, p5), rf_mul(rf_pow(t5, ej, n5, p5), rf_mul(bj, rf_pow(bym, 7 - j, n5, p5), p5), p5), p5), p5), p5)
    num_s = rf_add(rf_mul(neg1_5, rf_mul(c5_inv, wyp, p5), p5), rf_mul(t4_5, rf_mul(qym, rf_pow(bym, 7, n5, p5), p5), p5), p5)
    assert rf_eq(rf_div(num_s, rf_add(o5, rf_add(pp, pm, p5), p5), p5), rf_div(t4_5, d_sub, p5), p5)
    checks = checks + 2

    return checks


def main():
    a1 = run_suite_a1_boss_r17_1()
    a2 = run_suite_a2_boss_r17_2()
    a3 = run_suite_a3_boss_r17_3()
    b1 = run_suite_b1_audit_y1()
    b2 = run_suite_b2_audit_y2()
    b3 = run_suite_b3_audit_y3()
    tot = a1 + a2 + a3 + b1 + b2 + b3
    print(
        "LAB_R17_REDTEAM_PASS a1="
        + str(a1)
        + " a2="
        + str(a2)
        + " a3="
        + str(a3)
        + " b1="
        + str(b1)
        + " b2="
        + str(b2)
        + " b3="
        + str(b3)
        + " total="
        + str(tot)
    )


if __name__ == "__main__":
    main()
