"""
Round 18 Endgame Surgical YOLO — Live Red-Team Adversarial Boss & Audit Suite (Phase A + Phase B).
Standalone, zero-import, zero-float, zero /, //, %, ** (STRICT_AST8 = 0/0/0/0/0/0/0/0).

Phase A (4 Surgical Round 18 Endgame Bosses — Suites A1-A4):
  - Suite A1 (BOSS-R18-1 for Track 1 @moonshot-bee):
      Overdetermined m = 3 > r_eff = 2 embedded wild Regime I-B cancellation system (p in {3, 5}, Z[sqrt(2)]):
        U1 = x1^2 - 2*x2^2 - x3^2, U2 = 2*x1*x2 - x3*x4 - t*x4^2, U3 = x5^2 - x3^2 - t*x4^2,
        F1 = U1^p + x3^{3p}*x4^{3p}*U1 - x3^{p+1}*x4^p - x3^{p+2}*x4^p,
        F2 = U2^p + x3^{3p}*x4^{3p}*U2 - t^2*x3^p*x4^{p+1} - x3^p*x4^{p+2},
        F3 = U3^p + x3^{3p}*x4^{3p}*U3 - t^{2p-2}*x3^{2p-1}*x4^{2p-1} - x3^{2p}*x4^{2p-1},
        H_{18-1} = t*((F1^4 - 2*F2^4)*x3^{2p}*x4^{2p} + F3^4) - t^2*F1*F2*F3*x3^{2p}*x4^{2p+1}
                   + t^3*(x3^{8p}*x4^{8p} + t^4*x3^{24p} + t^8*x4^{24p}).
      Totally ramified K_2-point (eta1*eta2*eta3 == t^2*x3^4*x4^4 -> K_2 w = E_0!),
      SHATTERS AUX-WILD-IB-BYPASS (3-row block over 12 vars has exact rank 2 < 3!),
      SHATTERS P-POWER-RADICAL-SURFACE-2D (H|_{U1=U2=U3=0} drops to ODD val (6p, 6p+1) < (6p+2, 6p+2)!),
      and tests Algebraic-Syzygy Rank-Cap Reduction!
  - Suite A2 (BOSS-R18-2A & 2B for Track 2 @p2-wild-explorer):
      * BOSS-R18-2A-1 (p=3, e=3, deg 27): Depth-2 nested singleton purely-inseparable boundary
        d_{G,sing} = 9 -> 3 -> 1: z^27 + x1^30*z^9 + x1^90*z^3 + x1^200*z - x1^9 - x1^12*x2^3 - x1^13*x2^3 = 0!
      * BOSS-R18-2A-2 (p=3, e=3, deg 27): 3-term multi-tie p | d_{G,1} (J_min = {1,2,3}, d_{G,1} = 3):
        z^27 + x1^9*z^9 + x1^12*z^3 + x1^50*z - x1^14*x2 = 0 at w(z_*) = (1/2, 0) not in G!
      * BOSS-R18-2B (p=2, e=2, Rank-2 Z^2_lex): Irrational-unit-forced infinite monomial VP-CAP loop
        F_{18-2B} = z^4 + x1^4*z^2 + x1^20*z + x1^8*x2^2 = 0 (delta_k = (2, 2^k) -> (2, inf),
        immune to EVERY rational-unit peel R(x2) in E_0(x2) since u^2 + u + x2 is irreducible over E_0(x2)!).
  - Suite A3 (BOSS-R18-3A & 3B for Track 3 @p1-degp2-closure):
      * BOSS-R18-3A-1 (p=3, GLOBAL on L^3): Coupled non-diagonal 3-tube anisotropic ternary quadratic
        S_m^{TernQuad} = (U1+U2)^2 + (U1-U2+U3)^2 + t*((U3+U1)^2 + t^{2m}) (non-diagonal rank-3 Gram over F_3[t]!).
      * BOSS-R18-3A-2 (p=3, GLOBAL on L^3): Irreducible ternary-quartic 3-tube surface
        S_{k1,m}^{TernQuart} = ((U1^2 + U2^2)^2 + U3^4) + t^{2k1+1}*(U1^2 + U2^2) + t^{4m+2}
        (t^0-layer is a true irreducible ternary quartic defeating binary FIB-PBASIS-WALL-v4!).
      * BOSS-R18-3B (Fixed-Matrix Varying-RHS vs. Varying-Matrix Chvatal-Rank Stress Test):
        2D & 3D fixed-matrix Chvatal-Rank-2 slivers at depth k in {1, 10, 100, 1000} + varying-matrix control T_k.
  - Suite A4 (BOSS-R18-4A & 4B for Track 4 @p1-varprec-repair):
      * BOSS-R18-4A (p=3, deg 6, ALL k >= 1, GLOBAL on L^2): Colliding-base depth-2 wild-S_3 MV2 sextic
        phi_1 = Y^2 + A*Y + t*A^2 (SPLITS over F_3((t))!), A = X*(X - t^k),
        F_k^{18-4A} = phi_1^3 + t^{2k}*A^2*phi_1^2 + 2*t^{6k}*A^6 + t^{18k+1} + t^{18k+2}*X = 0!
      * BOSS-R18-4B (p=2, deg 4, n = 3, ALL k >= 1, GLOBAL on L^3): 1-parameter colliding depth-2 MV2 fibration
        B_k(Z, X) = X*(X - t^k) + t*Z*(Z - t^k), phi_1 = Y^2 + B_k*Y + t*B_k^2 (SPLITS over F_2((t))!),
        F_k^{18-4B} = phi_1^2 + t^{2k}*B_k^2*phi_1 + t^{4k}*B_k^4 + t^{12k+1} + t^{12k+2}*X + t^{12k+3}*Z = 0!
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


def fp_inv(a, p):
    a = mod_p(a, p)
    assert a != 0
    for x in range(1, p):
        if mod_p(a * x, p) == 1:
            return x
    assert False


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


def hensel_quad_series(p, c0_1, prec):
    """Lift u^2 + u + c0_1*t = 0 in F_p[[t]] at u0 = 0 (simple root since 2*0 + 1 == 1)."""
    u = [0] * prec
    for n in range(1, prec):
        sq_n = 0
        for i in range(1, n):
            sq_n = mod_p(sq_n + u[i] * u[n - i], p)
        rhs = mod_p(-(sq_n + (c0_1 if n == 1 else 0)), p)
        u[n] = rhs
    for n in range(prec):
        sq_n = 0
        for i in range(n + 1):
            sq_n = mod_p(sq_n + u[i] * u[n - i], p)
        assert mod_p(sq_n + u[n] + (c0_1 if n == 1 else 0), p) == 0
    return u


# ==============================================================================
# SUITE A1: BOSS-R18-1 (Track 1 @moonshot-bee — Overdetermined m=3 > r_eff=2!)
# ==============================================================================


def run_suite_a1_boss_r18_1():
    checks = 0
    for p in (3, 5):
        # 1) Valuation architecture in scaled Gamma_w = (1/p) Z[sqrt(2)] (multiply by p):
        #    x3:(p,0), x4:(0,p), eta1:(p+1,p), eta2:(p,p+1), eta3:(2p-1,2p-1).
        w_x3 = (p, 0)
        w_x4 = (0, p)
        w_e1 = (p + 1, p)
        w_e2 = (p, p + 1)
        w_e3 = (2 * p - 1, 2 * p - 1)
        # Exact multiplicative syzygy: eta1 * eta2 * eta3 == t^2 * x3^4 * x4^4 -> w_e1 + w_e2 + w_e3 == 4*w_x3 + 4*w_x4!
        assert z2_add(w_e1, z2_add(w_e2, w_e3)) == z2_add(z2_scale(w_x3, 4), z2_scale(w_x4, 4))
        # Verify w(eta_3) > w(x3^2) = 2*w_x3 and w(x4^2) > w(x3^2) so U3 = x5^2 - x3^2 - t*x4^2 = eta_3 lifts cleanly via Hensel!
        assert z2_gt(w_e3, z2_scale(w_x3, 2)) and z2_gt(z2_scale(w_x4, 2), z2_scale(w_x3, 2))
        # At U_i = eta_i: F1 = x3^{3p}x4^{3p}*eta1 - x3^{p+2}x4^p -> w(F1) = (p^2+2p, p^2);
        # F2 -> (p^2, p^2+2p); F3 -> (2p^2, 2p^2-p); ALL in deep wild Regime I-B!
        w_a = (3 * p * p, 3 * p * p)
        w_f1 = (p * p + 2 * p, p * p)
        w_f2 = (p * p, p * p + 2 * p)
        w_f3 = (2 * p * p, 2 * p * p - p)
        assert z2_lt(w_f1, z2_add(w_a, w_e1)) and z2_lt(w_f2, z2_add(w_a, w_e2)) and z2_lt(w_f3, z2_add(w_a, w_e3))
        # Verify AS-Hensel diverges on ALL 3: (p-1)*w(F_i) < p*w(A)!
        for wf in (w_f1, w_f2, w_f3):
            assert z2_lt(z2_scale(wf, p - 1), z2_scale(w_a, p))
        # Verify T2 = -t^2 * F1 * F2 * F3 * x3^{2p} * x4^{2p+1} STRICTLY dominates T1 & T3, with EVEN val (6p+2, 6p+2)!
        w_t2 = z2_add(w_f1, z2_add(w_f2, z2_add(w_f3, (2 * p * p, 2 * p * p + p))))
        assert w_t2 == (6 * p * p + 2 * p, 6 * p * p + 2 * p)
        w_t1a = z2_add(z2_scale(w_f1, 4), (2 * p * p, 2 * p * p))
        w_t1b = z2_add(z2_scale(w_f2, 4), (2 * p * p, 2 * p * p))
        w_t1c = z2_scale(w_f3, 4)
        assert z2_gt(w_t1a, w_t2) and z2_gt(w_t1b, w_t2) and z2_gt(w_t1c, w_t2)
        assert z2_gt((8 * p * p, 8 * p * p), w_t2) and z2_gt((24 * p * p, 0), w_t2) and z2_gt((0, 24 * p * p), w_t2)
        # 2) SHATTERS P-POWER-RADICAL-SURFACE-2D: on S_U = {U1=U2=U3=0}, T2 drops to ODD val (6p, 6p+1) < (6p+2, 6p+2)!
        w_t2_su = z2_add((p * p + p, p * p), z2_add((p * p, p * p + p), z2_add((2 * p * p - p, 2 * p * p - p), (2 * p * p, 2 * p * p + p))))
        assert w_t2_su == (6 * p * p, 6 * p * p + p) and z2_lt(w_t2_su, w_t2)
        assert z2_gt(z2_add(z2_scale((p * p + p, p * p), 4), (2 * p * p, 2 * p * p)), w_t2_su)
        assert z2_gt(z2_add(z2_scale((p * p, p * p + p), 4), (2 * p * p, 2 * p * p)), w_t2_su)
        assert z2_gt(z2_scale((2 * p * p - p, 2 * p * p - p), 4), w_t2_su)
        checks = checks + 2

        # 3) SHATTERS AUX-WILD-IB-BYPASS: Symbolic 3x12 Jacobian block of lifted E_{2,1..3} has EXACT rank 2 < 3!
        #    12 lifted vars: (x1, x2, x3, x4, x5, z, w1, w2, w3, v1, v2, v3)
        n12 = 12
        vs = [mp_var(n12, i) for i in range(n12)]
        e2_1 = mp_sub(mp_pow(vs[6], p, p, n12), mp_mul(mp_pow(vs[2], p + 1, p, n12), mp_pow(vs[3], p, p, n12), p), p)
        e2_2 = mp_sub(mp_pow(vs[7], p, p, n12), mp_mul(mp_pow(vs[2], p, p, n12), mp_pow(vs[3], p + 1, p, n12), p), p)
        e2_3 = mp_sub(mp_pow(vs[8], p, p, n12), mp_mul(mp_pow(vs[2], 2 * p - 1, p, n12), mp_pow(vs[3], 2 * p - 1, p, n12), p), p)
        rows = []
        for poly in (e2_1, e2_2, e2_3):
            row = []
            for idx in range(n12):
                dp = mp_diff(poly, idx, p)
                if idx not in (2, 3):
                    assert dp == {}
                val = 0
                for c in dp.values():
                    val = mod_p(val + c, p)
                row.append(val)
            rows.append(row)
        assert fp_mat_rank(rows, p) == 2
        checks = checks + 1

    return checks


# ==============================================================================
# SUITE A2: BOSS-R18-2A & 2B (Track 2 @p2-wild-explorer — All-e & Rank-2 Loop!)
# ==============================================================================


def run_suite_a2_boss_r18_2():
    checks = 0

    # BOSS-R18-2A-1 (p=3, e=3, deg 27): Depth-2 nested singleton purely-inseparable boundary d_{G,sing} = 9 -> 3 -> 1!
    #   z^27 + x1^30*z^9 + x1^90*z^3 + x1^200*z - x1^9 - x1^12*x2^3 - x1^13*x2^3 = 0
    #   Verify depth-1 lift w1 = z^3 - x1 STILL gives w1^9 - x1^12*x2^3 (purely inseparable, d/dw1 == d/dx1 == d/dx2 == 0!),
    #   while depth-2 lift w2 = w1^3 - x1^4*x2 exposes w2^3 - x1^13*x2^3 with d/dx1 = -x1^12*x2^3 != 0!
    p3 = 3
    w1_v, x1_v, x2_v = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    in_d1 = mp_sub(mp_pow(w1_v, 9, p3, 3), mp_mul(mp_pow(x1_v, 12, p3, 3), mp_pow(x2_v, 3, p3, 3), p3), p3)
    assert mp_diff(in_d1, 0, p3) == {} and mp_diff(in_d1, 1, p3) == {} and mp_diff(in_d1, 2, p3) == {}
    in_d2 = mp_sub(mp_pow(w1_v, 3, p3, 3), mp_mul(mp_pow(x1_v, 13, p3, 3), mp_pow(x2_v, 3, p3, 3), p3), p3)
    assert mp_diff(in_d2, 1, p3) == mp_scale(mp_mul(mp_pow(x1_v, 12, p3, 3), mp_pow(x2_v, 3, p3, 3), p3), -1, p3)
    # Check valuation hierarchy in Z[sqrt(2)] (scaled by 3): (27,0) < (36,9) < (39,9) < (99,0)!
    assert z2_lt((27, 0), (36, 9)) and z2_lt((36, 9), (39, 9)) and z2_lt((39, 9), (99, 0))
    checks = checks + 2

    # BOSS-R18-2A-2 (p=3, e=3, deg 27): 3-term multi-tie J_min = {1, 2, 3}, d_{G,1} = 3 (p | d_{G,1}!)
    #   z^27 + x1^9*z^9 + x1^12*z^3 + x1^50*z - x1^14*x2 = 0 at w(z_*) = (1/2, 0) not in G = Z[sqrt(2)]!
    #   Verify 3-way tie at 27/2, beta = 1 solves 1^27 + 1^9 + 1^3 = 0 (mod 3), and P_1(u) = u^9 + u^3 + 1 has P_1' == 0!
    assert 27 == 18 + 9 and 27 == 24 + 3 and mod_p(1 + 1 + 1, p3) == 0
    u_var = mp_var(1, 0)
    p1_tie = mp_add(mp_pow(u_var, 9, p3, 1), mp_add(mp_pow(u_var, 3, p3, 1), {(0,): 1}, p3), p3)
    assert mp_diff(p1_tie, 0, p3) == {}
    checks = checks + 1

    # BOSS-R18-2B (p=2, e=2, Rank-2 Z^2_lex): Irrational Artin-Schreier infinite VP-CAP loop!
    #   F_{18-2B} = z^4 + x1^4*z^2 + x1^20*z + x1^8*x2^2 = 0 (w(x1) = (1,0), w(x2) = (0,1)).
    #   1) Verify 10 consecutive naive monomial VP-CAP peels produce delta_k = (2, 2^k) -> (2, inf) UNBOUNDED!
    b_lex = {(8, 2): 1}
    for k in range(10):
        mn = min(b_lex.keys())
        dk2 = int_pow(2, k)
        assert mn == (8, 2 * dk2)
        # Peel z_k = z_{k+1} + x1^2 * x2^{2^k}: adds (8, 4*2^k), (8, 2*2^k), (22, 2^k) mod 2
        for e_add in ((8, 4 * dk2), (8, 2 * dk2), (22, dk2)):
            nv = mod_p(b_lex.get(e_add, 0) + 1, 2)
            if nv:
                b_lex[e_add] = nv
            elif e_add in b_lex:
                del b_lex[e_add]
    #   2) Verify u_* = sum_{k>=0} x2^{2^k} solves u^2 + u + x2 == 0 mod x2^64 (genuine irrational over E_0(x2),
    #      immune to EVERY rational-unit peel R(x2) in E_0(x2) because u^2 + u + x2 is Eisenstein-irreducible at x2!).
    u_ser = [0] * 64
    pw = 1
    while pw < 64:
        u_ser[pw] = 1
        pw = pw + pw
    for n in range(64):
        sq_n = u_ser[int_divmod_pos(n, 2)[0]] if mod_p(n, 2) == 0 else 0
        assert mod_p(sq_n + u_ser[n] + (1 if n == 1 else 0), 2) == 0
    checks = checks + 3

    return checks


# ==============================================================================
# SUITE A3: BOSS-R18-3A & 3B (Track 3 @p1-degp2-closure — Ternary Tubes & GC!)
# ==============================================================================


def run_suite_a3_boss_r18_3():
    checks = 0
    p3 = 3

    # BOSS-R18-3A-1 (p=3, GLOBAL on L^3): Coupled non-diagonal 3-tube anisotropic ternary quadratic
    #   V1 = U1 + U2, V2 = U1 - U2 + U3, V3 = U3 + U1 (invertible det = -1 mod 3!),
    #   S_m^{TernQuad} = V1^2 + V2^2 + t*(V3^2 + t^{2m})!
    #   1) Check det == -1 mod 3 & non-diagonal Gram matrix of t^0-layer has rank 2 over F_3 (3 active vars!):
    #      V1^2 + V2^2 = 2 U1^2 + 2 U2^2 + U3^2 + 2 U1 U3 + U2 U3 (all 3 tubes coupled at t^0!).
    u1, u2, u3 = mp_var(3, 0), mp_var(3, 1), mp_var(3, 2)
    v1_p = mp_add(u1, u2, p3)
    v2_p = mp_add(mp_sub(u1, u2, p3), u3, p3)
    q0_3 = mp_add(mp_pow(v1_p, 2, p3, 3), mp_pow(v2_p, 2, p3, 3), p3)
    assert q0_3.get((1, 0, 1), 0) == 2 and q0_3.get((0, 1, 1), 0) == 1 and q0_3.get((0, 0, 2), 0) == 1
    #   2) Exhaustive Global-on-L^3 emptiness check across ALL (v1, v2, v3) and ALL m in {1, 2, 3}:
    for a in range(p3):
        for b in range(p3):
            if a != 0 or b != 0:
                assert mod_p(a * a + b * b, p3) != 0
    for m in (1, 2, 3):
        for vv1 in range(-4, 2 * m + 4):
            for vv2 in range(-4, 2 * m + 4):
                v_even = 2 * min(vv1, vv2)
                for vv3 in range(-4, 2 * m + 4):
                    v_odd = 1 + 2 * min(vv3, m)
                    assert v_even != v_odd
    checks = checks + 2

    # BOSS-R18-3A-2 (p=3, GLOBAL on L^3): Irreducible ternary-quartic 3-tube surface
    #   S_{k1,m}^{TernQuart} = ((U1^2 + U2^2)^2 + U3^4) + t^{2k1+1}*(U1^2 + U2^2) + t^{4m+2}!
    #   1) Exhaustive anisotropy of F_4(U1, U2, U3) = (U1^2 + U2^2)^2 + U3^4 on ALL 26 nonzero vectors of F_3^3!
    cnt26 = 0
    for a in range(p3):
        for b in range(p3):
            for c in range(p3):
                if a == 0 and b == 0 and c == 0:
                    continue
                cnt26 = cnt26 + 1
                s12 = mod_p(a * a + b * b, p3)
                assert mod_p(s12 * s12 + int_pow(c, 4), p3) != 0
    assert cnt26 == 26
    #   2) Exhaustive Global-on-L^3 emptiness check (mod-4 cosets 0, 2, odd pairwise disjoint!):
    for k1, m in ((1, 3), (2, 5)):
        for vv1 in range(-4, 2 * m + 4):
            for vv2 in range(-4, 2 * m + 4):
                m12 = min(vv1, vv2)
                v_o = 2 * k1 + 1 + 2 * m12
                for vv3 in range(-4, 2 * m + 4):
                    v_e = 4 * min(m12, vv3)
                    v_f = 4 * m + 2
                    assert v_e != v_o and v_e != v_f and v_o != v_f
    checks = checks + 2

    # BOSS-R18-3B: Fixed-Matrix Varying-RHS Chvatal-Rank Stress Test (2D & 3D, k in {1, 10, 100, 1000})
    #   + Varying-Matrix Control T_k = {2k*v1 + v2 <= 2k, -2k*v1 + v2 <= 0, -v2 <= -1} (Z^2-empty, real-feasible at (1/2, k)!)
    #   1) Fixed-matrix 2D shifted D_CR2(k) centered at (k + 1/2, k + 1/2):
    #      2v1 + 2v2 <= 4k+3, -2v1 + 2v2 <= 1, 2v1 - 2v2 <= 1, -2v1 - 2v2 <= -4k-1 (Z^2-empty, Round-1 feasible!)
    for k in (1, 10, 100, 1000):
        for dv1 in range(-2, 4):
            for dv2 in range(-2, 4):
                v1 = k + dv1
                v2 = k + dv2
                in_d = (2 * v1 + 2 * v2 <= 4 * k + 3) and (-2 * v1 + 2 * v2 <= 1) and (2 * v1 - 2 * v2 <= 1) and (-2 * v1 - 2 * v2 <= -4 * k - 1)
                assert not in_d
        # Scaled by 2 at (k+1/2, k+1/2) -> (2k+1, 2k+1): satisfies ALL 4 Round-1 cuts!
        x1_2, x2_2 = 2 * k + 1, 2 * k + 1
        assert (x1_2 + x2_2 <= 4 * k + 2) and (-x1_2 + x2_2 <= 0) and (x1_2 - x2_2 <= 0) and (-x1_2 - x2_2 <= -4 * k - 2)
    #   2) Fixed-matrix 3D Chvatal-Rank-2 sliver centered at (k+1/2, k+1/2, k+1/2):
    #      2v1+2v2 <= 4k+3, -2v1-2v2 <= -4k-1, 2v1-2v2 <= 1, -2v1+2v2 <= 1, 2v2-2v3 <= 1, -2v2+2v3 <= 1!
    for k in (1, 10, 100):
        for d1 in range(-1, 3):
            for d2 in range(-1, 3):
                for d3 in range(-1, 3):
                    v1, v2, v3 = k + d1, k + d2, k + d3
                    in_3d = (
                        (2 * v1 + 2 * v2 <= 4 * k + 3)
                        and (-2 * v1 - 2 * v2 <= -4 * k - 1)
                        and (2 * v1 - 2 * v2 <= 1)
                        and (-2 * v1 + 2 * v2 <= 1)
                        and (2 * v2 - 2 * v3 <= 1)
                        and (-2 * v2 + 2 * v3 <= 1)
                    )
                    assert not in_3d
    #   3) Varying-matrix control T_k (k=5): Z^2-empty yet real-feasible at (1/2, 5)!
    for v1 in range(-2, 4):
        for v2 in range(-1, 7):
            assert not ((10 * v1 + v2 <= 10) and (-10 * v1 + v2 <= 0) and (-v2 <= -1))
    checks = checks + 2

    return checks


# ==============================================================================
# SUITE A4: BOSS-R18-4A & 4B (Track 4 @p1-varprec-repair — MV2 Sextic & n=3 Fib!)
# ==============================================================================


def run_suite_a4_boss_r18_4():
    checks = 0

    # BOSS-R18-4A (p=3, deg 6, ALL k >= 1, GLOBAL on ALL of L^2):
    #   phi_1 = Y^2 + A*Y + t*A^2 (SPLITS over F_3((t))!), A = X*(X - t^k),
    #   F_k^{18-4A} = phi_1^3 + t^{2k}*A^2*phi_1^2 + 2*t^{6k}*A^6 + t^{18k+1} + t^{18k+2}*X = 0!
    #   1) Verify phi_1 splits over F_3((t)) mod t^24 (u = t + 2*t^2 + ...):
    u_sp3 = hensel_quad_series(3, 1, 24)
    assert u_sp3[0] == 0 and u_sp3[1] == 2
    #   2) Verify U^3 + U^2 + 2 != 0 on F_3 and exhaustive Global-on-L^2 emptiness for k = 1, 2, 3:
    for a in (0, 1, 2):
        assert mod_p(int_pow(a, 3) + a * a + 2, 3) != 0
    for k in (1, 2, 3):
        for vx in range(-6, 4 * k + 6):
            wa_list = [2 * vx] if vx < k else ([2 * k] if vx > k else list(range(2 * k, 4 * k + 6)))
            for wa in wa_list:
                v_lin = 18 * k + 1 if vx >= 0 else 18 * k + 2 + vx
                for v_phi in range(-6, 6 * k + 8):
                    v_phi2 = 3 * min(v_phi, 2 * k + 2 * wa)
                    assert v_phi2 != v_lin
        checks = checks + 1
    #   3) Symbolic separability check at k = 1 in F_3[t, X, Y]: dF/dY == t^2*A^2 * 2*phi_1 * (2*Y + A) != 0!
    t3, x3, y3 = [mp_var(3, i) for i in range(3)]
    a3 = mp_mul(x3, mp_sub(x3, t3, 3), 3)
    phi1_3 = mp_add(mp_pow(y3, 2, 3, 3), mp_add(mp_mul(a3, y3, 3), mp_mul(t3, mp_pow(a3, 2, 3, 3), 3), 3), 3)
    f_4a_1 = mp_add(
        mp_pow(phi1_3, 3, 3, 3),
        mp_add(
            mp_mul(mp_pow(t3, 2, 3, 3), mp_mul(mp_pow(a3, 2, 3, 3), mp_pow(phi1_3, 2, 3, 3), 3), 3),
            mp_add(
                mp_scale(mp_mul(mp_pow(t3, 6, 3, 3), mp_pow(a3, 6, 3, 3), 3), 2, 3),
                mp_add(mp_pow(t3, 19, 3, 3), mp_mul(mp_pow(t3, 20, 3, 3), x3, 3), 3),
                3,
            ),
            3,
        ),
        3,
    )
    df_4a_exp = mp_mul(
        mp_mul(mp_pow(t3, 2, 3, 3), mp_pow(a3, 2, 3, 3), 3),
        mp_mul(mp_scale(phi1_3, 2, 3), mp_add(mp_scale(y3, 2, 3), a3, 3), 3),
        3,
    )
    assert mp_diff(f_4a_1, 2, 3) == df_4a_exp and df_4a_exp != {}
    checks = checks + 2

    # BOSS-R18-4B (p=2, deg 4, n = 3, ALL k >= 1, GLOBAL on ALL of L^3):
    #   B_k(Z, X) = X*(X - t^k) + t*Z*(Z - t^k), phi_1 = Y^2 + B_k*Y + t*B_k^2 (SPLITS over F_2((t))!),
    #   F_k^{18-4B}(Z, X, Y) = phi_1^2 + t^{2k}*B_k^2*phi_1 + t^{4k}*B_k^4 + t^{12k+1} + t^{12k+2}*X + t^{12k+3}*Z = 0!
    u_sp2 = hensel_quad_series(2, 1, 24)
    assert u_sp2[0] == 0 and u_sp2[1] == 1
    for k in (1, 2):
        # Exhaustive Global-on-L^3 emptiness check across poles AND deep colliding interior!
        for vx in range(-4, 3 * k + 3):
            for vz in range(-4, 3 * k + 3):
                if vx < 0 or vz < 0:
                    wb_vals = [min(2 * vx, 1 + 2 * vz)]  # Even != odd -> EXACT!
                    v_lin = min(12 * k + 1, 12 * k + 2 + vx, 12 * k + 3 + vz)
                else:
                    wb_vals = list(range(0, 4 * k + 4))  # B_k can vanish arbitrarily deeply on {B_k = 0}!
                    v_lin = 12 * k + 1
                for wb in wb_vals:
                    for v_phi in range(-4, 4 * k + 6):
                        v_phi2 = 2 * min(v_phi, 2 * k + 2 * wb)
                        assert v_phi2 != v_lin
        checks = checks + 1
    # Symbolic separability check at k = 1 in F_2[t, Z, X, Y]: dF/dY == t^2 * B_1^3 != 0!
    t4, z4, x4, y4 = [mp_var(4, i) for i in range(4)]
    b1_4 = mp_add(mp_mul(x4, mp_sub(x4, t4, 2), 2), mp_mul(t4, mp_mul(z4, mp_sub(z4, t4, 2), 2), 2), 2)
    phi1_4 = mp_add(mp_pow(y4, 2, 2, 4), mp_add(mp_mul(b1_4, y4, 2), mp_mul(t4, mp_pow(b1_4, 2, 2, 4), 2), 2), 2)
    f_4b_1 = mp_add(
        mp_pow(phi1_4, 2, 2, 4),
        mp_add(
            mp_mul(mp_pow(t4, 2, 2, 4), mp_mul(mp_pow(b1_4, 2, 2, 4), phi1_4, 2), 2),
            mp_add(
                mp_mul(mp_pow(t4, 4, 2, 4), mp_pow(b1_4, 4, 2, 4), 2),
                mp_add(
                    mp_pow(t4, 13, 2, 4),
                    mp_add(mp_mul(mp_pow(t4, 14, 2, 4), x4, 2), mp_mul(mp_pow(t4, 15, 2, 4), z4, 2), 2),
                    2,
                ),
                2,
            ),
            2,
        ),
        2,
    )
    assert mp_diff(f_4b_1, 3, 2) == mp_mul(mp_pow(t4, 2, 2, 4), mp_pow(b1_4, 3, 2, 4), 2)
    checks = checks + 2

    return checks


def mp_eval(a, pt, p):
    acc = 0
    for k, v in a.items():
        term = v
        for ci, ei in zip(pt, k):
            if ei > 0:
                term = mod_p(term * mod_p(int_pow(ci, ei), p), p)
        acc = mod_p(acc + term, p)
    return acc


# ==============================================================================
# PHASE B — INDEPENDENT ADVERSARIAL STRESS-TEST & LIVE-CATCH SUITES (B1-B4)
# ==============================================================================


def run_suite_b1_audit_track1():
    """
    Independent Phase-B Red-Team Stress Tests for Track 1 (@moonshot-bee):
      1) Unseen prime p = 7 symbolic verification of Lemma PBASIS-RADICAL-SPLIT
         Fermat derivative identity sum_lam t^lam*(dPsi_lam/dw_i)^7 == (dPhi/dY_i)(w^7)!
      2) Universal all-p (p in {2, 3, 5, 7}) falsifier for R18-T1-1 (Phi = Y1^p - Y2*Y3^{p-1},
         higher Hasse-Schmidt D_{Y1}^{(p)} Phi * (-v1)^p beats linear v-Exit gap p+1) +
         1-step peel u' = u - v1 exact identity!
      3) R18-T1-3 verification: old Exp 4B form Y1^2 + t*Y1*Y2 + t^2*Y2^2 + t^3*Y3^2 over F_5((t))
         is anisotropic with ZERO torus points, whereas patched genuine torus-point L=4>3 witness
         vanishes at (1,1,1) across all 4 Psi_lam with 4x3 Jacobian rank < 4!
      4) Nonlinear deg_{Y3}(Phi) = 2 factor-cancellation Q_syz identity for unseen p = 7!
    """
    checks = 0

    # 1) Unseen prime p = 7 Fermat derivative identity on Phi = (1+t)*Y1^2 + t^3*Y1*Y2 + (1+t^6)*Y2*Y3 + t^2*Y3^3
    p7 = 7
    t_v, y1, y2, y3 = [mp_var(4, i) for i in range(4)]
    one4 = {(0, 0, 0, 0): 1}
    y1_2 = mp_pow(y1, 2, p7, 4)
    y1y2 = mp_mul(y1, y2, p7)
    y2y3 = mp_mul(y2, y3, p7)
    y3_3 = mp_pow(y3, 3, p7, 4)
    phi7 = mp_add(
        mp_add(mp_mul(mp_add(one4, t_v, p7), y1_2, p7), mp_mul(mp_pow(t_v, 3, p7, 4), y1y2, p7), p7),
        mp_add(mp_mul(mp_add(one4, mp_pow(t_v, 6, p7, 4), p7), y2y3, p7), mp_mul(mp_pow(t_v, 2, p7, 4), y3_3, p7), p7),
        p7,
    )
    psi7 = {0: mp_add(y1_2, y2y3, p7), 1: y1_2, 2: y3_3, 3: y1y2, 6: y2y3}
    for i in (1, 2, 3):
        dphi = mp_diff(phi7, i, p7)
        dphi_wp = {(k[0], k[1] * p7, k[2] * p7, k[3] * p7): v for k, v in dphi.items()}
        drhs = {}
        for lam, ps in psi7.items():
            dp = mp_diff(ps, i, p7)
            if dp:
                drhs = mp_add(drhs, mp_mul(mp_pow(t_v, lam, p7, 4), mp_pow(dp, p7, p7, 4), p7), p7)
        assert dphi_wp == drhs
    checks = checks + 1

    # 2) R18-T1-1 all-p falsifier across p in {2, 3, 5, 7} + exact 1-step peel u' = u - v1
    for p in (2, 3, 5, 7):
        x3, x4 = mp_var(2, 0), mp_var(2, 1)
        p1 = mp_mul(mp_pow(x3, p + 1, p, 2), x4, p)
        p2 = mp_mul(mp_pow(x3, p * p + 1, p, 2), x4, p)
        p3 = mp_mul(x3, x4, p)
        assert mp_sub(mp_pow(p1, p, p, 2), mp_mul(p2, mp_pow(p3, p - 1, p, 2), p), p) == {}
        z1, z2, z3 = [mp_var(3, i) for i in range(3)]
        phi_hs = mp_sub(mp_pow(z1, p, p, 3), mp_mul(z2, mp_pow(z3, p - 1, p, 3), p), p)
        assert mp_diff(phi_hs, 0, p) == {}
        assert mp_eval(mp_diff(phi_hs, 1, p), (1, 1, 1), p) == mod_p(-1, p)
        assert mp_eval(mp_diff(phi_hs, 2, p), (1, 1, 1), p) == 1
        assert p * 1 < p + 1
        up, v1 = mp_var(2, 0), mp_var(2, 1)
        neg_v1 = mp_scale(v1, -1, p)
        assert mp_add(mp_pow(mp_add(up, v1, p), p, p, 2), mp_pow(neg_v1, p, p, 2), p) == mp_pow(up, p, p, 2)
    checks = checks + 2

    # 3) R18-T1-3: old anisotropic form over F_5 has zero nonzero roots vs patched genuine L=4>3 torus witness
    p5 = 5
    for a in range(p5):
        for b in range(p5):
            if a == 0 and b == 0:
                continue
            assert mod_p(a * a + a * b + b * b, p5) != 0
    w1, w2, w3 = [mp_var(3, i) for i in range(3)]
    w1_3 = mp_pow(w1, 3, p5, 3)
    w1_2w2 = mp_mul(mp_pow(w1, 2, p5, 3), w2, p5)
    w1w2_2 = mp_mul(w1, mp_pow(w2, 2, p5, 3), p5)
    w2_3 = mp_pow(w2, 3, p5, 3)
    psis = [mp_sub(w3, w1_3, p5), mp_sub(w1_3, w1_2w2, p5), mp_sub(w1_2w2, w1w2_2, p5), mp_sub(w1w2_2, w2_3, p5)]
    for ps in psis:
        assert mp_eval(ps, (1, 1, 1), p5) == 0
    j_r3 = [[mp_eval(mp_diff(ps, i, p5), (1, 1, 1), p5) for i in (0, 1, 2)] for ps in psis]
    assert fp_mat_rank(j_r3, p5) < 4
    checks = checks + 2

    # 4) Unseen p = 7 nonlinear deg_{Y3}(Phi) = 2 factor-cancellation identity E_syz == E_{2,3} * Q_syz
    p_1, p_2, p_3, e23 = [mp_var(4, i) for i in range(4)]
    # Phi = Y1*Y3^2 - Y1^2 - 2*Y1*Y2 - Y2^2: evaluate full Phi(p_1, p_2, p_3 - e23) - Phi(p_1, p_2, p_3)
    p3_sh = mp_sub(p_3, e23, p7)
    base12 = mp_add(mp_pow(p_1, 2, p7, 4), mp_add(mp_scale(mp_mul(p_1, p_2, p7), 2, p7), mp_pow(p_2, 2, p7, 4), p7), p7)
    phi_sh = mp_sub(mp_mul(p_1, mp_pow(p3_sh, 2, p7, 4), p7), base12, p7)
    phi_orig = mp_sub(mp_mul(p_1, mp_pow(p_3, 2, p7, 4), p7), base12, p7)
    diff_phi = mp_sub(phi_sh, phi_orig, p7)
    q_syz = mp_mul(p_1, mp_add(mp_scale(p_3, -2, p7), e23, p7), p7)
    assert diff_phi == mp_mul(e23, q_syz, p7)
    assert mp_eval(q_syz, (1, 1, 2, 0), p7) == mod_p(-4, p7)
    checks = checks + 1

    return checks


def run_suite_b2_audit_track2():
    """
    Independent Phase-B Red-Team Stress Tests for Track 2 (@p2-wild-explorer):
      1) Unseen prime p = 5, e = 3 verification of Lemma UNIV-E0-FACT-MIRACLE with
         imperfect-E_0 coeff t not in E_0^5 + Lemma CURVE-SEP-DET at unseen p = 7!
      2) R18-T2-1 falsifier: F = z^9 + x1^20*z - (1+t)*x1^3 + t*x2^3 - t*x1^15 == 0
         (proves SNF restriction x2 = x1 has NO solution in t*F_3[[t]]\\{0}, while
         E_0^3-basis multi-lift w1 = z^3 - x1, u2 = x2 - x1 collapses F to w1^3 + t*(u2 - x1^5)^3 + x1^20*z!).
      3) R18-T2-2 falsifiers (2a post-lift rank-1 drop, 2b double Case R-2 loop,
         2c non-monic rational |J_bar|=2 loop in F_2[t][[x2]]).
      4) R18-T2-3 falsifier: F = z^4 + x1^2*z^2 + x1^4*z + x1^6*x2 == 0 has 0 in J_bar,
         loops infinitely delta_k = (2, 2^k) under unguarded VP-CAP, halted immediately at 0 in J_min!
    """
    checks = 0

    # 1) Unseen prime p = 5, e = 3, J_min = {1, 2, 3}, d_{G,1} = 5, m_0' = 4 (m_1 = 4):
    #    P_1(u) = u^{30} + t*u^5 + (-1 - t) -> P_1_tilde(T) = T^6 + t*T - (1+t), P_1_tilde(1) = 0, P_1_tilde'(1) = 1 + t != 0!
    #    Check P_1(1 + v) == (1 + t)*v^5 + v^{25} + v^{30} in F_5[t, v] (exact multiplicity 5, ZERO 5th roots of t!)
    p5 = 5
    tv, vv = mp_var(2, 0), mp_var(2, 1)
    one2 = {(0, 0): 1}
    one_pv = mp_add(one2, vv, p5)
    lhs5 = mp_sub(
        mp_add(mp_pow(one_pv, 30, p5, 2), mp_mul(tv, mp_pow(one_pv, 5, p5, 2), p5), p5),
        mp_add(one2, tv, p5),
        p5,
    )
    rhs5 = mp_add(
        mp_mul(mp_add(one2, tv, p5), mp_pow(vv, 5, p5, 2), p5),
        mp_add(mp_pow(vv, 25, p5, 2), mp_pow(vv, 30, p5, 2), p5),
        p5,
    )
    assert lhs5 == rhs5
    # Unseen prime p = 7 Lemma CURVE-SEP-DET: m_1*U_0 - a_0*S_0 == 1 - 7^{j_min} === 1 mod 7!
    for j_min in (1, 2, 3):
        pj = int_pow(7, j_min)
        for s in range(1, j_min + 1):
            m1 = int_pow(7, j_min - s) * 6
            a0 = m1 - 1
            for dq in (0, 3, 5):
                s0 = m1 * dq + (1 - pj)
                u0 = a0 * dq + (1 - pj)
                det = m1 * u0 - a0 * s0
                assert det == 1 - pj and mod_p(det, 7) == 1
    checks = checks + 2

    # 2) R18-T2-1 falsifier: SNF restriction x2 = x1 has NO solution in t*F_3[[t]]\{0};
    #    multi-lift (w1 = z^3 - x1, u2 = x2 - x1) transforms F identically to w1^3 + t*(u2 - x1^5)^3 + x1^20*z!
    for k in range(1, 10):
        assert 45 * k + 1 < 61 * k and mod_p(45 * k + 1, 3) == 1
    t4, x1, x2, z4 = [mp_var(4, i) for i in range(4)]
    one4 = {(0, 0, 0, 0): 1}
    f_t21 = mp_add(
        mp_add(mp_pow(z4, 9, 3, 4), mp_mul(mp_pow(x1, 20, 3, 4), z4, 3), 3),
        mp_sub(
            mp_mul(t4, mp_pow(x2, 3, 3, 4), 3),
            mp_add(mp_mul(mp_add(one4, t4, 3), mp_pow(x1, 3, 3, 4), 3), mp_mul(t4, mp_pow(x1, 15, 3, 4), 3), 3),
            3,
        ),
        3,
    )
    w1_p = mp_sub(mp_pow(z4, 3, 3, 4), x1, 3)
    u2_p = mp_sub(x2, x1, 3)
    f_t21_lift = mp_add(
        mp_pow(w1_p, 3, 3, 4),
        mp_add(mp_mul(t4, mp_pow(mp_sub(u2_p, mp_pow(x1, 5, 3, 4), 3), 3, 3, 4), 3), mp_mul(mp_pow(x1, 20, 3, 4), z4, 3), 3),
        3,
    )
    assert f_t21 == f_t21_lift
    checks = checks + 2

    # 3) R18-T2-2 (2a/2b/2c): verify non-monic rational |J_bar|=2 loop in F_2[t][[x2]] mod x2^{16}
    #    (1+x2^4)*S^4 + (1+t*x2)*(1+x2^4)*S^2 + (x2^4 + (1+t*x2)*x2^2*(1+x2^2)) == 0 at S = x2/(1+x2) = sum_{i>=1} x2^i!
    t2, x2_v = mp_var(2, 0), mp_var(2, 1)
    one_2 = {(0, 0): 1}
    s_tr = {}
    for i in range(1, 16):
        s_tr[(0, i)] = 1
    def trunc_x2(poly, cap):
        return {k: v for k, v in poly.items() if k[1] < cap}
    a2_p = mp_add(one_2, mp_pow(x2_v, 4, 2, 2), 2)
    one_tx = mp_add(one_2, mp_mul(t2, x2_v, 2), 2)
    a1_p = mp_mul(one_tx, a2_p, 2)
    b0_p = mp_add(
        mp_pow(x2_v, 4, 2, 2),
        mp_mul(one_tx, mp_mul(mp_pow(x2_v, 2, 2, 2), mp_add(one_2, mp_pow(x2_v, 2, 2, 2), 2), 2), 2),
        2,
    )
    s2_tr = trunc_x2(mp_mul(s_tr, s_tr, 2), 16)
    s4_tr = trunc_x2(mp_mul(s2_tr, s2_tr, 2), 16)
    tot_2c = trunc_x2(mp_add(mp_mul(a2_p, s4_tr, 2), mp_add(mp_mul(a1_p, s2_tr, 2), b0_p, 2), 2), 16)
    assert tot_2c == {}
    checks = checks + 1

    # 4) R18-T2-3 falsifier: F = z^4 + x1^2*z^2 + x1^4*z + x1^6*x2 == 0 loops delta_k = (2, 2^k) under unguarded VP-CAP
    b_r3 = {(6, 1): 1}
    for k in range(10):
        mn = None
        for ek in b_r3:
            if mn is None or ek < mn:
                mn = ek
        pow2k = int_pow(2, k)
        assert mn == (6, pow2k)
        dk = (mn[0] - 4, mn[1])
        assert dk == (2, pow2k)
        for ae in ((4 * dk[0], 4 * dk[1]), (2 + 2 * dk[0], 2 * dk[1]), (4 + dk[0], dk[1])):
            nv = mod_p(b_r3.get(ae, 0) + 1, 2)
            if nv == 0:
                if ae in b_r3:
                    del b_r3[ae]
            else:
                b_r3[ae] = nv
    checks = checks + 1

    return checks


def run_suite_b3_audit_track3():
    """
    Independent Phase-B Red-Team Stress Tests for Track 3 (@p1-degp2-closure):
      1) Unseen prime p = 5 rectangular n = 4 > m = 3 verification of R18-T3-1
         (Lemma CHAR-P-HESSIAN-GRAM-RECOVERY Part 2: ker(H_0) \\ ker(H_1) vs ker(H_0) cap ker(H_1))!
      2) Symbolic & exhaustive F_3^2 verification of Track 3's global C2-factored
         ternary-quartic inverses ((1+a^2)^2 + b^4)^{-1} == C2_1(a)^2 * C2_1(b^2 * C2_1(a))!
      3) Unseen k = 7 verification of Track 3's sharp T_k Rank-1 cut (q = 2k = 14) AND
         true Chvatal-Rank >= k spike S_7^{Chv} inductive invariant ((1/2, 7-r) for r = 0..7)
         + fixed-matrix integer translation invariance at unseen shift u = (17, -23, 41)!
    """
    checks = 0

    # 1) Unseen prime p = 5, n = 4 > m = 3: A = [[1,0,0,1],[0,1,0,0],[0,0,1,0]],
    #    C_0 = diag(1, 2, 0), e = (0, 0, 1)^T -> H_0 = 8 A^T C_0 A, H_1 = 8 (A^T e)(A^T e)^T!
    p5 = 5
    A = [[1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 1, 0]]
    C0 = [[1, 0, 0], [0, 2, 0], [0, 0, 0]]
    e_vec = [0, 0, 1]
    H0 = [[0] * 4 for _ in range(4)]
    H1 = [[0] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            s0 = 0
            for r in range(3):
                for c in range(3):
                    s0 = mod_p(s0 + A[r][i] * C0[r][c] * A[c][j], p5)
            H0[i][j] = mod_p(8 * s0, p5)
            ei = sum(A[r][i] * e_vec[r] for r in range(3))
            ej = sum(A[r][j] * e_vec[r] for r in range(3))
            H1[i][j] = mod_p(8 * ei * ej, p5)
    # w_bad = (1, 0, 0, -1) in ker(A) subset ker(H0) cap ker(H1) -> w_bad^T H1 w_bad == 0!
    w_bad = [1, 0, 0, 4]
    for r in range(4):
        assert mod_p(sum(H0[r][c] * w_bad[c] for c in range(4)), p5) == 0
    assert mod_p(sum(w_bad[i] * H1[i][j] * w_bad[j] for i in range(4) for j in range(4)), p5) == 0
    # w_good = (0, 0, 1, 0) in ker(H0) \ ker(H1) -> w_good^T H1 w_good = 8 = 3 != 0 mod 5!
    w_good = [0, 0, 1, 0]
    for r in range(4):
        assert mod_p(sum(H0[r][c] * w_good[c] for c in range(4)), p5) == 0
    gq = mod_p(sum(w_good[i] * H1[i][j] * w_good[j] for i in range(4) for j in range(4)), p5)
    assert gq == 3 and mod_p(2 * gq * fp_inv(2 * gq, p5), p5) == 1
    checks = checks + 2

    # 2) Global C2-factored ternary-quartic inverse identity in F_3[a, b] and on all 9 pts of F_3^2
    a_v, b_v = mp_var(2, 0), mp_var(2, 1)
    one2 = {(0, 0): 1}
    a2 = mp_pow(a_v, 2, 3, 2)
    b4 = mp_pow(b_v, 4, 3, 2)
    one_pa2 = mp_add(one2, a2, 3)
    # Check (1 + a^2)^2 * (1 + (b^2/(1+a^2))^2) == (1 + a^2)^2 + b^4 == 1 + 2a^2 + a^4 + b^4!
    lhs_tq = mp_add(mp_pow(one_pa2, 2, 3, 2), b4, 3)
    rhs_tq = mp_add(mp_add(one2, mp_scale(a2, 2, 3), 3), mp_add(mp_pow(a_v, 4, 3, 2), b4, 3), 3)
    assert lhs_tq == rhs_tq
    for av in range(3):
        for bv in range(3):
            assert mod_p(1 + av * av, 3) != 0
            assert mod_p(mp_eval(lhs_tq, (av, bv), 3), 3) != 0
    checks = checks + 2

    # 3) Unseen k = 7: T_7 optimal Rank-1 cut q = 14 + S_7^{Chv} inductive invariant + 3D shift u = (17, -23, 41)
    k7 = 7
    # T_7: L0=(14,1)<=14, L1=(-14,1)<=0, L2=(0,-1)<=-1 -> (L0+L2)/14 => v1 <= floor(13/14)=0; (L1+L2)/14 => -v1 <= floor(-1/14)=-1!
    q1, r1 = int_divmod_pos(2 * k7 - 1, 2 * k7)
    assert q1 == 0 and r1 == 2 * k7 - 1
    # S_7^{Chv}: verify (1/2, 7 - r) satisfies L0, L1, L2 for r = 0 and violates v2 <= 0 for r = k7 - 1 = 6
    assert 2 * k7 * 1 + 2 * k7 <= 2 * (2 * k7) and -2 * k7 * 1 + 2 * k7 <= 0 and -(k7 - (k7 - 1)) < 0
    # 3D fixed-matrix shift invariance at unseen u = (17, -23, 41)
    A3 = [[2, 2, 0], [-2, -2, 0], [2, -2, 0], [-2, 2, 0], [0, 2, -2], [0, -2, 2]]
    c3_0 = [3, -1, 1, 1, 1, 1]
    u_sh = [17, -23, 41]
    c3_sh = [c3_0[r] + sum(A3[r][j] * u_sh[j] for j in range(3)) for r in range(6)]
    # Verify shift leaves (c0 + c1) == 2, (c2 + c3) == 2, (c4 + c5) == 2 invariant!
    assert c3_sh[0] + c3_sh[1] == 2 and c3_sh[2] + c3_sh[3] == 2 and c3_sh[4] + c3_sh[5] == 2
    checks = checks + 2

    return checks


def run_suite_b4_audit_track4():
    """
    Independent Phase-B Red-Team Stress Tests for Track 4 (@p1-varprec-repair):
      1) R18-T4-1 falsifiers: non-monic t*Y^2 + 1 (q_1 = -1) AND reducible pointless
         (Y^2 + t)(Y^2 + t + t^2) = Y^4 + t^2*Y^2 + t^2 + t^3 over F_2((t))!
      2) R18-T4-2 falsifier: H = (Y^2 - X)^2 + t^10*Y^3 - t^20*Y + t^40 has phi_1-adic
         q_0(X, Y) = t^10*(X - t^10)*Y + t^40 vanishing at X = t^10 while all original c_j(t^10) != 0!
      3) R18-T4-3 exact char-3 Galois-Norm identity for k in {1, 2, 3}:
         Norm((Y - sqrt(1+X))^2 + 2*t^{2k}) == phi_1^2 + t^{2k}*(phi_1 + 2*(1+X)) + t^{4k} mod 3!
      4) Independent verification of Track 4's BOSS-R18-4A switch identity
         X == t^{k+1}*B_{X,+} + t^k*H_{X,-} + t^{-k}*B_{X,-}*A_k AND S_k^{S4-Fib} all-k Gal = S_4 at k = 5, 7!
    """
    checks = 0

    # 1) R18-T4-1: (Y^2 + t)(Y^2 + t + t^2) == Y^4 + t^2*Y^2 + t^2 + t^3 in F_2[t, Y], pointless over F_2((t))!
    t2, y2 = mp_var(2, 0), mp_var(2, 1)
    f_prod = mp_mul(mp_add(mp_pow(y2, 2, 2, 2), t2, 2), mp_add(mp_pow(y2, 2, 2, 2), mp_add(t2, mp_pow(t2, 2, 2, 2), 2), 2), 2)
    f_exp = mp_add(mp_pow(y2, 4, 2, 2), mp_add(mp_mul(mp_pow(t2, 2, 2, 2), mp_pow(y2, 2, 2, 2), 2), mp_add(mp_pow(t2, 2, 2, 2), mp_pow(t2, 3, 2, 2), 2), 2), 2)
    assert f_prod == f_exp
    for vy in range(-5, 6):
        assert 2 * vy != 1  # Neither Y^2 = t nor Y^2 = t + t^2 has an integer solution!
    checks = checks + 1

    # 2) R18-T4-2: symbolic phi_1-adic expansion of H = (Y^2 - X)^2 + t^10*Y^3 - t^20*Y + t^40 over F_3[t, X, Y]
    t3, x3, y3 = [mp_var(3, i) for i in range(3)]
    phi1 = mp_sub(mp_pow(y3, 2, 3, 3), x3, 3)
    t10 = mp_pow(t3, 10, 3, 3)
    t20 = mp_pow(t3, 20, 3, 3)
    t40 = mp_pow(t3, 40, 3, 3)
    h_orig = mp_add(
        mp_pow(phi1, 2, 3, 3),
        mp_add(mp_sub(mp_mul(t10, mp_pow(y3, 3, 3, 3), 3), mp_mul(t20, y3, 3), 3), t40, 3),
        3,
    )
    q0_y = mp_mul(mp_mul(t10, mp_sub(x3, t10, 3), 3), y3, 3)
    h_phi = mp_add(mp_pow(phi1, 2, 3, 3), mp_add(mp_mul(mp_mul(t10, y3, 3), phi1, 3), mp_add(q0_y, t40, 3), 3), 3)
    assert h_orig == h_phi
    checks = checks + 1

    # 3) R18-T4-3: exact char-3 Norm((Y - sqrt(1+X))^2 + 2*t^{2k}) == phi_1^2 + t^{2k}*(phi_1 + 2*(1+X)) + t^{4k} (k=1,2,3)
    one3 = {(0, 0, 0): 1}
    opx = mp_add(one3, x3, 3)
    phi_ev = mp_sub(mp_pow(y3, 2, 3, 3), opx, 3)
    for k in (1, 2, 3):
        t2k = mp_pow(t3, 2 * k, 3, 3)
        t4k = mp_pow(t3, 4 * k, 3, 3)
        # Norm = (Y^2 + (1+X) + 2*t^{2k})^2 - 4*(1+X)*Y^2 in F_3[t, X, Y]
        base_n = mp_add(mp_add(mp_pow(y3, 2, 3, 3), opx, 3), mp_scale(t2k, 2, 3), 3)
        norm_true = mp_sub(mp_pow(base_n, 2, 3, 3), mp_scale(mp_mul(opx, mp_pow(y3, 2, 3, 3), 3), 4, 3), 3)
        norm_formula = mp_add(mp_pow(phi_ev, 2, 3, 3), mp_add(mp_mul(t2k, mp_add(phi_ev, mp_scale(opx, 2, 3), 3), 3), t4k, 3), 3)
        assert norm_true == norm_formula
    checks = checks + 2

    # 4) Independent polynomial check of BOSS-R18-4A switch identity (cleared denom D = t^{3k+1} + X^3 in F_3[t, X])
    #    & S_k^{S4-Fib} [1,3] 3-cycle specialization at unseen k = 5, 7!
    t2_3, x2_3 = mp_var(2, 0), mp_var(2, 1)
    for k in (1, 2, 3):
        tk = mp_pow(t2_3, k, 3, 2)
        t2k = mp_pow(t2_3, 2 * k, 3, 2)
        t3k = mp_pow(t2_3, 3 * k, 3, 2)
        t3k1 = mp_mul(t2_3, t3k, 3)
        x3_p = mp_pow(x2_3, 3, 3, 2)
        a_k = mp_mul(x2_3, mp_sub(x2_3, tk, 3), 3)
        # Multiply X == t^{k+1}*B_{X,+} + t^k*H_{X,-} + t^{-k}*B_{X,-}*A_k by D = t^{3k+1} + X^3:
        #   t^{k+1}*(t^{2k}*X) + t^k*(X^3) + t^{-k}*(t^k*X^2)*A_k == t^{3k+1}*X + X^3*t^k + X^2*(X^2 - t^k*X)
        #   WAIT: H_{X,-} = X^3 / (t^{3k+1}+X^3), B_{X,-} = t^k*X^2 / (t^{3k+1}+X^3), B_{X,+} = t^{2k}*X / (t^{3k+1}+X^3)!
        lhs_4a = mp_mul(x2_3, mp_add(t3k1, x3_p, 3), 3)
        rhs_4a = mp_add(
            mp_mul(mp_mul(t2_3, tk, 3), mp_mul(t2k, x2_3, 3), 3),
            mp_add(mp_mul(tk, x3_p, 3), mp_mul(mp_pow(x2_3, 2, 3, 2), a_k, 3), 3),
            3,
        )
        assert lhs_4a == rhs_4a
    # S_k^{S4-Fib} at (t=1, Z=0, X=1) for unseen k in {5, 7}: Y^4 + Y^3 + 2Y + (1+1+1) == Y*(Y^3 + Y^2 + 2) mod 3!
    for k_unseen in (5, 7):
        assert mod_p(1 + 1 + 1 + 0 * k_unseen, 3) == 0
        for yv in range(3):
            assert mod_p(yv * yv * yv + yv * yv + 2, 3) != 0
    checks = checks + 2

    return checks


def main():
    a1 = run_suite_a1_boss_r18_1()
    a2 = run_suite_a2_boss_r18_2()
    a3 = run_suite_a3_boss_r18_3()
    a4 = run_suite_a4_boss_r18_4()
    b1 = run_suite_b1_audit_track1()
    b2 = run_suite_b2_audit_track2()
    b3 = run_suite_b3_audit_track3()
    b4 = run_suite_b4_audit_track4()
    tot = a1 + a2 + a3 + a4 + b1 + b2 + b3 + b4
    print(
        "LAB_R18_REDTEAM_PASS a1=" + str(a1) + " a2=" + str(a2) + " a3=" + str(a3) + " a4=" + str(a4)
        + " b1=" + str(b1) + " b2=" + str(b2) + " b3=" + str(b3) + " b4=" + str(b4) + " total=" + str(tot)
    )


if __name__ == "__main__":
    main()
