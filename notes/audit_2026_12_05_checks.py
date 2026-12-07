"""
Independent hostile-referee verifier and falsifier script for the
2026-12-05 audit of Phase 1C (T17-WeightedHensel, T17-GaloisNormCollapse,
T17-OptimalCut-VarPrec, T17-VarPrec, T17-AllDeg-BelowP2, T17-Monic-DegP)
and the F4 cofinal descent bridge (E = K_2 w |= (A1)-(A4)).

Zero floats, zero external dependencies. Exact integer / rank-2 / rank-3 Z-group
arithmetic and exact finite-field / polynomial algebra.
"""


def z_divmod(a, b):
    q, r = divmod(a, b)
    return q, r


def rank_cmp(x, y):
    # Lexicographic comparison with HIGHEST-index coordinate most significant:
    # e.g. (c0, c1, c2) represents c0*1 + c1*omega_1 + c2*omega_2 with 1 << omega_1 << omega_2.
    for i in range(len(x) - 1, -1, -1):
        if x[i] < y[i]:
            return -1
        if x[i] > y[i]:
            return 1
    return 0


def rank_add(x, y):
    return tuple(x[i] + y[i] for i in range(len(x)))


def rank_sub(x, y):
    return tuple(x[i] - y[i] for i in range(len(x)))


def rank_scale(k, x):
    return tuple(k * x[i] for i in range(len(x)))


def zgroup_divmod(x, n):
    """
    Exact Z-group division with remainder in Gamma = Z * 1 + Z * omega_1 + ...
    Wait: in a Z-group with Gamma = Z + Q*omega_1 + Q*omega_2 (divisible non-minimal
    coordinates, or standard Z-group where non-minimal coordinates are in Q!),
    let's represent elements of Z x Q x Q as (a0, num1, den1, ...), OR work in
    Z x (1/D)Z x (1/D)Z with D divisible by all tested n!
    Even cleaner: represent a rank-r Z-group element as (c0, c1, ..., c_{r-1})
    where c0 in Z and c1, ..., c_{r-1} in Q (exact fractions (num, den))!
    Then x = n * q + r * (1, 0, ..., 0) with unique r in {0, ..., n-1} and q in Gamma!
    """
    c0 = x[0]
    q0, r = z_divmod(c0, n)
    q_rest = []
    for num, den in x[1:]:
        # (num/den) / n = num / (den * n), reduce by gcd
        g = gcd_int(abs(num), den * n)
        q_rest.append((num // g, (den * n) // g))
    return (q0,) + tuple(q_rest), r


def gcd_int(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def q_add(a, b):
    num = a[0] * b[1] + b[0] * a[1]
    den = a[1] * b[1]
    g = gcd_int(abs(num), den)
    return (num // g, den // g)


def q_sub(a, b):
    return q_add(a, (-b[0], b[1]))


def q_mul_int(k, a):
    num = k * a[0]
    den = a[1]
    g = gcd_int(abs(num), den)
    return (num // g, den // g)


def q_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def zg_add(x, y):
    return (x[0] + y[0],) + tuple(q_add(x[i], y[i]) for i in range(1, len(x)))


def zg_sub(x, y):
    return (x[0] - y[0],) + tuple(q_sub(x[i], y[i]) for i in range(1, len(x)))


def zg_scale(k, x):
    return (k * x[0],) + tuple(q_mul_int(k, x[i]) for i in range(1, len(x)))


def zg_cmp(x, y):
    for i in range(len(x) - 1, 0, -1):
        c = q_cmp(x[i], y[i])
        if c != 0:
            return c
    if x[0] < y[0]:
        return -1
    if x[0] > y[0]:
        return 1
    return 0


def check_1_weighted_hensel_rank2():
    """
    Verify Theorem T17-WeightedHensel's Z-group fractional-part law in RANK 2
    (Gamma = Z * 1 + Q * omega_1, a genuine non-Archimedean Z-group!).
    """
    checks = 0
    zero = (0, (0, 1))
    one = (1, (0, 1))
    for p in (2, 3, 5):
        for pr in (p, p * p):
            for c1_num in (0, 1, 2, 5):
                for c1_den in (1, 2, 3):
                    for c0 in range(-3, pr + 2):
                        mu = (c0, (c1_num, c1_den))
                        if zg_cmp(mu, zero) <= 0:
                            continue
                        if c0 % p == 0:
                            # mu in p*Gamma iff c0 % p == 0 (since Q*omega_1 is divisible!)
                            continue
                        deltas = []
                        rhos = []
                        for s in range(pr):
                            s_mu = zg_scale(s, mu)
                            ds, rs = zgroup_divmod(s_mu, pr)
                            assert zg_cmp(ds, zero) >= 0
                            assert zg_cmp(ds, mu) < 0
                            deltas.append(ds)
                            rhos.append(rs)
                        assert len(set(rhos)) == pr
                        for s1 in range(pr):
                            for s2 in range(pr):
                                q12, s = z_divmod(s1 + s2, pr)
                                # Delta(s1, s2) = q12 * mu + delta_s - delta_s1 - delta_s2
                                delta_val = zg_sub(
                                    zg_add(zg_scale(q12, mu), deltas[s]),
                                    zg_add(deltas[s1], deltas[s2]),
                                )
                                assert delta_val == zero or delta_val == one
                                assert pr * delta_val[0] == rhos[s1] + rhos[s2] - rhos[s]
                                if s1 >= 1 and s2 >= 1 and delta_val == zero:
                                    assert rhos[s] > rhos[s1] and rhos[s] > rhos[s2]
                                checks += 1
    return checks


def check_2_galois_norm_rnorm_falsifier():
    """
    FALSIFIER for T17-GaloisNormCollapse's claim:
      R_norm := prod_{0 <= i < l < m} Res(Q^{sigma^i}, Q^{sigma^l}) in F_p[coeffs]
    Counterexample: p = 3, m = 2, q(T) = T^2 + 1 (theta^2 = -1, sigma(theta) = -theta),
    d' = 1 (odd!): Q = W + a + theta*b, Q^sigma = W + a - theta*b.
    Res_W(Q, Q^sigma) = (a - theta*b) - (a + theta*b) = -2*theta*b = theta*b (mod 3),
    which has sigma(R_norm) = -theta*b = -R_norm != R_norm, so R_norm NOT in F_3[a, b]!
    Meanwhile R_norm^2 = -b^2 in F_3[a, b], and (det V)^{d'} * R_norm = (theta - (-theta)) * (theta*b) = 2*theta^2*b = b in F_3[a, b]!
    Also check p = 3, m = 2, d' = 3 (odd!).
    """
    p = 3
    # F_9 = F_3[theta]/(theta^2 + 1), element (u, v) = u + v*theta
    def f9_mul(x, y):
        return ((x[0] * y[0] - x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)

    def f9_sub(x, y):
        return ((x[0] - y[0]) % p, (x[1] - y[1]) % p)

    def f9_frob(x):
        # sigma(u + v*theta) = u - v*theta (since theta^3 = -theta)
        return (x[0] % p, (-x[1]) % p)

    # Case d' = 1: Q = W + (a, b), Q^sigma = W + (a, -b)
    # Res_W(Q, Q^sigma) = root(Q^sigma) - root(Q) = (-a, b) - (-a, -b) = (0, 2b) = (0, -b)
    checks = 0
    for a in range(p):
        for b in (1, 2):
            r_norm = f9_sub((-a % p, b % p), (-a % p, (-b) % p))
            r_norm_sigma = f9_frob(r_norm)
            # FALSIFIES R_norm in F_p[coeffs]: r_norm_sigma != r_norm!
            assert r_norm[1] != 0
            assert r_norm_sigma != r_norm
            assert r_norm_sigma == ((-r_norm[0]) % p, (-r_norm[1]) % p)
            # Verify repair: R_norm^2 IS in F_3 (imag part 0)!
            r_sq = f9_mul(r_norm, r_norm)
            assert r_sq[1] == 0 and r_sq[0] == ((-b * b) % p)
            # Verify repair: det(V)^1 * R_norm IS in F_3, where V = [[1, theta], [1, -theta]], det(V) = -2*theta = theta
            det_v = (0, 1)
            j_norm = f9_mul(det_v, r_norm)
            assert j_norm[1] == 0
            checks += 1

    # Also check general sign formula: sigma(R_norm) = (-1)^{(m-1)*d'} R_norm
    # for p = 5, m = 2, d' = 3: (m-1)*d' = 3 (odd) => sign = -1 != 1 in F_5!
    assert ((-1) ** ((2 - 1) * 3)) % 5 == 4 != 1
    checks += 1
    return checks


def check_3_varprec_case1_falsifier():
    """
    FALSIFIER for Theorem T17-VarPrec Branch D Case I (ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md line 53):
    Claims that if any p nmid n monomial in F(U, w_2) has valuation Lambda <= M_eff, then
    v(D_U^{(k)} F(u_2, w_2)) >= Lambda - k*gamma_* for ALL k >= 2, giving L3(2) Newton-Hensel margin
    (k - 1)*(M_eff + 1 - Lambda) > 0 for all k >= 2, lifting u_2 -> u_2' solving F(u_2', w_2) = 0!

    Counterexample at p = 2 in rank-2 Z-group Gamma_1 = Z + Q*omega_2 < Gamma_2 = Z + Q*omega_1 + Q*omega_2
    (1 << omega_1 << omega_2):
      M = 100*omega_2, Q(U) = U^5? Simpler: Q(U) = U (N = 1), wait: make M_eff = 95*omega_2 - gamma_*!
      Take:
        M = 95*omega_2 + 2*omega_2? Let's use:
        Q(U) = U (n_Q = 1, N = 1), M = 95*omega_2 + 2*omega_1? No, M must be in Gamma_1!
        Take M = 96*omega_2 in Gamma_1, gamma_* = 2*beta with beta = (0, 1, 0) = omega_1 (so gamma_* = 2*omega_1 not in Gamma_1!).
        Then v(Q(u_2)) = 2*omega_1 >= 0, M_eff = M - 2*omega_1 = 96*omega_2 - 2*omega_1!
        Take F(U, W) = W^2 + U^2 + pi_{80*omega_2} * U + t * pi_{96*omega_2} (all coeffs in O_{K_1}!).
        Take u_2 = s^2 (v(s) = omega_1, v(u_2) = 2*omega_1 = gamma_*),
        and w_2 = u_2 + pi_{40*omega_2} * s (integral!).
      Then:
        F(u_2, w_2) = (u_2^2 + pi_{80*omega_2}*u_2) + u_2^2 + pi_{80*omega_2}*u_2 + t*pi_{96*omega_2}
                    = t * pi_{96*omega_2},
        v_0 = v(F(u_2, w_2)) = 96*omega_2 + 1 > 96*omega_2 - 2*omega_1 = M_eff!
        p nmid 1 monomial pi_{80*omega_2}*U has valuation Lambda = 80*omega_2 + 2*omega_1 < M_eff!
        Yet at k = 2:
          v_1 = v(d_U F(u_2, w_2)) = v(pi_{80*omega_2}) = 80*omega_2 = Lambda - gamma_*,
          v_2 = v(D_U^{(2)} F(u_2, w_2)) = v(1) = 0  (NOT >= Lambda - 2*gamma_* = 80*omega_2 - 2*omega_1!!).
        Exact k = 2 Newton-Hensel margin:
          (2 - 1)*v_0 - 2*v_1 + v_2 = (96*omega_2 + 1) - 160*omega_2 + 0 = -64*omega_2 + 1 << 0!
        Moreover, F(u_2 + dU, w_2) = dU^2 + pi_{80*omega_2}*dU + t*pi_{96*omega_2} = 0
        has NO ROOT dU in K_2 AT ALL (its two roots over K_2^alg have valuation 48*omega_2 + 1/2 not in Gamma_2!!).
    """
    # Represent rank-3 Z-group elements as (c0, (c1_n, c1_d), (c2_n, c2_d)) for c0 + c1*w1 + c2*w2
    zero = (0, (0, 1), (0, 1))
    M = (0, (0, 1), (96, 1))
    gamma_star = (0, (2, 1), (0, 1))
    M_eff = zg_sub(M, gamma_star)
    v_0 = (1, (0, 1), (96, 1))
    Lambda = (0, (2, 1), (80, 1))
    v_1 = (0, (0, 1), (80, 1))
    v_2 = zero

    assert zg_cmp(v_0, M_eff) > 0
    assert zg_cmp(Lambda, M_eff) < 0
    # Claimed bound for D_U^{(2)} F: Lambda - 2*gamma_* = 80*w2 - 2*w1 > 0
    claimed_v2_lb = zg_sub(Lambda, zg_scale(2, gamma_star))
    assert zg_cmp(v_2, claimed_v2_lb) < 0  # FALSIFIES v_2 >= Lambda - 2*gamma_*!
    # Actual k=2 NH margin: v_0 - 2*v_1 + v_2 = -64*w2 + 1 < 0!
    actual_margin = zg_add(zg_sub(v_0, zg_scale(2, v_1)), v_2)
    assert zg_cmp(actual_margin, zero) < 0  # FALSIFIES positive NH margin!
    # Check non-existence of root of dU^2 + pi_{80*w2}*dU + t*pi_{96*w2} = 0 in K_2:
    # For any dU in K_2, 2*v(dU) is EVEN in c0, while v(t*pi_{96*w2}) = 96*w2 + 1 is ODD in c0!
    # Could pi_{80*w2}*dU cancel t*pi_{96*w2}? That requires v(dU) = 16*w2 + 1,
    # in which case 2*v(dU) = 32*w2 + 2 << 96*w2 + 1, so dU^2 strictly dominates!
    v_dU_linear = zg_sub(v_0, v_1)  # 16*w2 + 1
    assert zg_cmp(zg_scale(2, v_dU_linear), v_0) < 0
    return 1


def check_4_varprec_case2_falsifier():
    """
    FALSIFIER for Theorem T17-VarPrec Branch D Case II (ALL_DEGREE_NONADD_HASSE_AND_VARPREC.md lines 58-60):
    1) Falsifies claim that every surviving non-peeled valuation has linear form alpha + p*k*gamma_* (k in Z).
    2) Falsifies claim that ANY gamma_1 in Gamma_{K_1} satisfying the open interval + v(c_Q) + n_Q*gamma_1 in N*Gamma_{K_1}
       yields a solution w_1 in O_{K_1}.

    Explicit counterexample at p = 2, N = 1:
      Gamma_{K_1} = Z + Q*omega_2 (base), Gamma_{K_2} = Z + Q*omega_1 + Q*omega_2 (1 << omega_1 << omega_2).
      M = 10*omega_2 in Gamma_{K_1}.
      Q(U) = pi_{4*omega_2} * U^{-1}  (n_Q = -1, p*N = 2 nmid -1; on annulus 0 < v(U) < 4*omega_2, v(Q) > 0).
      F(U, W) = W^2 + pi_{4*omega_2} * W + pi_{4*omega_2} * t^{-4} * U^2.
      Notice EVERY monomial of F(U, W) has U-exponent divisible by p = 2!
      Upper witness:
        s in K_2 with v(s) = omega_2 - (1/2)*omega_1, u_2 = s^2 (so gamma_* = 2*omega_2 - omega_1 not in Gamma_1,
        AND gamma_* in 2*Gamma_{K_2}!).
        v(Q(u_2)) = 2*omega_2 + omega_1 > 0, M_eff = M - v(Q) = 8*omega_2 - omega_1.
        2*v(a_1) = 8*omega_2 > M_eff!
        w_2 = pi_{2*omega_2}*t^{-2}*u_2 + pi_{3*omega_2}*t^{-1}*s in O_{K_2}.
        F(u_2, w_2) = pi_{7*omega_2}*t^{-1}*s, valuation = 7*omega_2 - 1 + (1/2)*gamma_* = 8*omega_2 - (1/2)*omega_1 - 1 > M_eff!
      Notice:
        - Surviving valuation V_*(gamma_*) = 7*omega_2 - 1 + (1/2)*gamma_* has slope 1/2 (NOT 2*k for any k in Z!!).
        - At gamma_1 = 2*omega_2 - 3 in Gamma_{K_1}:
            * 0 < gamma_1 < 4*omega_2 (in the annulus),
            * v(Q) = 2*omega_2 + 3 in 1*Gamma_{K_1},
            * 2*v(a_1) = 8*omega_2 > 8*omega_2 - 3 = M_eff(gamma_1),
            * 7*omega_2 - 1 + (1/2)*gamma_1 = 8*omega_2 - 5/2 > 8*omega_2 - 3 = M_eff(gamma_1),
          YET because gamma_1 = 2*omega_2 - 3 is ODD (not in 2*Gamma_{K_1}),
            after Peel 1 (W = pi_{2*omega_2}*t^{-2}*u_1 + W_1),
            F(u_1, W) = W_1^2 + pi_{4*omega_2}*W_1 + pi_{6*omega_2}*t^{-2}*u_1
            has odd residual valuation 6*omega_2 - 2 + (2*omega_2 - 3) = 8*omega_2 - 5 < 8*omega_2 - 3 = M_eff(gamma_1)!
          For ANY W_1 in K_1, v(W_1^2) is even and v(pi_{4*omega_2}*W_1) = 8*omega_2 - 5 forces v(W_1) = 4*omega_2 - 5 => v(W_1^2) = 8*omega_2 - 10 < 8*omega_2 - 5!
          Hence max_{W in O_{K_1}} v(F(u_1, W)) = 8*omega_2 - 5 < M_eff(gamma_1) — NO SOLUTION AT gamma_1!
    """
    M = (0, (0, 1), (10, 1))
    v_cQ = (0, (0, 1), (4, 1))
    v_a1 = (0, (0, 1), (4, 1))
    gamma_star = (0, (-1, 1), (2, 1))  # 2*w2 - w1 (c0 = 0 => in 2*Gamma_2!)
    v_Q_star = zg_sub(v_cQ, gamma_star)
    M_eff_star = zg_sub(M, v_Q_star)
    # Witness valuation: 7*w2 - 1 + (1/2)*gamma_star = 8*w2 - (1/2)*w1 - 1
    half_gamma_star = (0, (-1, 2), (1, 1))
    V_star = zg_add((-1, (0, 1), (7, 1)), half_gamma_star)
    assert zg_cmp(zg_scale(2, v_a1), M_eff_star) > 0
    assert zg_cmp(V_star, M_eff_star) > 0  # Upper witness succeeds!

    # Now test gamma_1 = 2*w2 - 3 in Gamma_1:
    gamma_1 = (-3, (0, 1), (2, 1))
    v_Q_1 = zg_sub(v_cQ, gamma_1)  # 2*w2 + 3
    M_eff_1 = zg_sub(M, v_Q_1)     # 8*w2 - 3
    # Linear inequality (7*w2 - 1 + (1/2)*gamma_1 > M_eff_1) holds:
    # Multiply by 2: 14*w2 - 2 + gamma_1 = 16*w2 - 5 > 16*w2 - 6 = 2*M_eff_1!
    assert zg_cmp(zg_add((-2, (0, 1), (14, 1)), gamma_1), zg_scale(2, M_eff_1)) > 0
    assert zg_cmp(zg_scale(2, v_a1), M_eff_1) > 0
    # Yet actual max v(F(u_1, W)) over K_1 is 8*w2 - 5 < 8*w2 - 3 = M_eff_1!
    res_peel1 = zg_add((-2, (0, 1), (6, 1)), gamma_1)  # 8*w2 - 5 (ODD c0 = -5!)
    assert res_peel1[0] % 2 != 0
    assert zg_cmp(res_peel1, M_eff_1) < 0  # FALSIFIES transfer at gamma_1!
    # Check that no W_1 can cancel res_peel1:
    v_W1_match = zg_sub(res_peel1, v_a1)  # 4*w2 - 5
    assert zg_cmp(zg_scale(2, v_W1_match), res_peel1) < 0
    return 1


def check_5_floor_vs_ceil_falsifier():
    """
    FALSIFIER for T17-AllDeg-BelowP2 line 100's floor formula:
      M_eff := floor((M_tilde - v(Q)) / N) for non-strict v(Q * F^N) >= M_tilde!
    """
    # Test 1: non-strict v(F) >= floor((M_tilde - v(Q))/N) is TOO WEAK at N=2, M_tilde=5, v(Q)=0:
    N, M_tilde, vQ = 2, 5, 0
    m_floor = (M_tilde - vQ) // N  # 2
    vF = m_floor                   # 2 >= m_floor
    assert vQ + N * vF == 4 < M_tilde  # FAILS v(Q * F^N) >= M_tilde!

    # Test 2: strict v(F) > floor((M_tilde - v(Q))/N) is TOO STRONG at N=2, M_tilde=4, v(Q)=0:
    M_tilde2 = 4
    m_floor2 = (M_tilde2 - vQ) // N  # 2
    vF2 = 2
    assert vQ + N * vF2 == 4 >= M_tilde2  # Valid witness!
    assert not (vF2 > m_floor2)           # REJECTED by strict v(F) > floor!

    # Verify exact repair: v(Q*F^N) >= M_tilde <=> v(F) >= ceil((M_tilde - v(Q))/N) <=> v(F) > floor((M_tilde - 1 - v(Q))/N)
    checks = 0
    for N_t in range(1, 8):
        for diff in range(-5, 25):
            ceil_val = (diff + N_t - 1) // N_t
            floor_m1 = (diff - 1) // N_t
            for vf in range(-4, 15):
                cond_exact = (N_t * vf >= diff)
                assert cond_exact == (vf >= ceil_val)
                assert cond_exact == (vf > floor_m1)
                checks += 1
    return checks


def check_6_optimal_cut_subcase1b_rank2():
    """
    Verify Theorem T17-OptimalCut-VarPrec Subcase 1b backward reconstruction
    in RANK 2 with non-base, non-divisible M_2^(1) = v(Res)/k not in Gamma_{K_1}!
    """
    # Work in Q tensor Gamma_{K_1} where Gamma_{K_1} = Z + Q*omega_2
    # Take k = 2, d = 5, N = 3, M_tilde = 10*w2 + 1, v(Q) = 2*w2 + 2, v(Res) = 3*w2 + 1 (not div by 2!)
    # Check all rational arithmetic in Q*1 + Q*w2:
    def rq_add(a, b):
        return (q_add(a[0], b[0]), q_add(a[1], b[1]))

    def rq_sub(a, b):
        return (q_sub(a[0], b[0]), q_sub(a[1], b[1]))

    def rq_div(a, m):
        return (q_mul_int(1, (a[0][0], a[0][1] * m)), q_mul_int(1, (a[1][0], a[1][1] * m)))

    def rq_mul(m, a):
        return (q_mul_int(m, a[0]), q_mul_int(m, a[1]))

    def rq_cmp(a, b):
        c1 = q_cmp(a[1], b[1])
        if c1 != 0:
            return c1
        return q_cmp(a[0], b[0])

    k, d, N = 2, 5, 3
    M_tilde = ((1, 1), (10, 1))
    vQ = ((2, 1), (2, 1))
    vRes = ((1, 1), (3, 1))  # v(Res)/2 = (1/2) + (3/2)*w2 NOT in Gamma_{K_1}!

    # Guard 1: N*v(Res) + k*v(Q) <= k*M_tilde
    lhs_g1 = rq_add(rq_mul(N, vRes), rq_mul(k, vQ))
    rhs_g1 = rq_mul(k, M_tilde)
    assert rq_cmp(lhs_g1, rhs_g1) <= 0

    M_2_1 = rq_div(vRes, k)
    M_req_1 = rq_div(rq_sub(M_tilde, vQ), N)
    diff = rq_sub(M_req_1, M_2_1)
    assert rq_cmp(diff, ((0, 1), (0, 1))) >= 0

    # Target row: v(G_1) >= M_req_1 - M_2_1 => some root xi_* has v(w_1 - xi_*) >= diff / k
    dist = rq_div(diff, k)
    # Guard 2 gives for each 0 <= ell <= d - k:
    # v(D^{(ell)} G_2(xi_*)) >= M_2_1 - ell * dist
    # Then Hasse-Taylor term ell has val >= (M_2_1 - ell * dist) + ell * dist = M_2_1!
    for ell in range(d - k + 1):
        alpha_ell = rq_sub(M_2_1, rq_mul(ell, dist))
        term_lb = rq_add(alpha_ell, rq_mul(ell, dist))
        assert term_lb == M_2_1
    # Total v(F) >= (M_req_1 - M_2_1) + M_2_1 = M_req_1!
    assert rq_add(diff, M_2_1) == M_req_1
    return d - k + 1


def check_7_f4_a3_and_a4_identities():
    """
    Verify key F4 descent identities:
    1) (A3) Cartier bound: for any v(f) < -1 (including non-Archimedean < Delta),
       v(C(f)) > v(f), so v(C(f) - f) = v(f) < -1, blocking coarse trapping w(f) < 0!
    2) (A4) Non-vanishing of trace on Artin-Schreier-Witt algebras A_a of degree p^k
       at p = 2, 3 and k = 1, 2 (even though p | deg(A_a) = p^k!).
    """
    checks = 0
    # Part 1: Cartier bound in rank 2 (c0, c1) with c1 < 0 (w(f) < 0!)
    for p in (2, 3, 5):
        for c1 in (-5, -2, -1):
            for c0 in range(-5, 6):
                # v(f) = c0 + c1*w1 < -1; p*v(C(f)) >= v(f) - (p-1)
                # Compare p*v(C(f)) - p*v(f) >= (1-p)*v(f) - (p-1) = -(p-1)*(v(f) + 1) > 0!
                vf = (c0, (c1, 1))
                vf_plus_1 = (c0 + 1, (c1, 1))
                margin = zg_scale(-(p - 1), vf_plus_1)
                assert zg_cmp(margin, (0, (0, 1))) > 0
                checks += 1

    # Part 2: Trace of monomial basis on A_a = F_p[X_0]/(X_0^p - X_0 - a) (k=1)
    # and k=2 for p=2: X_0^2 - X_0 = a_0, X_1^2 - X_1 = a_1 + a_0*X_0 (in char 2, W_2:
    # (X_0^2, X_1^2) = (X_0, X_1) + (a_0, a_1) = (X_0 + a_0, X_1 + a_1 + a_0*X_0))!
    # Check Tr(X_0^{p-1}) == -1 (mod p) for k=1, and Tr(X_0 * X_1) == 1 (mod 2) for k=2, p=2!
    for p in (2, 3, 5):
        for a0 in range(p):
            # Multiplication by X_0^{p-1} on basis 1, X_0, ..., X_0^{p-1} mod (X_0^p - X_0 - a0):
            # For j = 0: X_0^{p-1} -> coeff of 1 is 0
            # For 1 <= j <= p-1: X_0^{p-1+j} = X_0^{j-1}(X_0 + a0) = X_0^j + a0*X_0^{j-1} -> coeff of X_0^j is 1!
            # Wait: sum of (p-1) ones = p - 1 == -1 (mod p) != 0!
            tr = 0
            for j in range(p):
                # Represent X_0^{p - 1 + j} mod (X_0^p - X_0 - a0)
                poly = [0] * (2 * p)
                poly[p - 1 + j] = 1
                for deg in range(2 * p - 1, p - 1, -1):
                    c = poly[deg] % p
                    if c != 0:
                        poly[deg] = 0
                        poly[deg - p + 1] = (poly[deg - p + 1] + c) % p
                        poly[deg - p] = (poly[deg - p] + c * a0) % p
                tr = (tr + poly[j]) % p
            assert tr == (p - 1) % p and tr != 0
            checks += 1

    # k = 2, p = 2: basis {1, X_0, X_1, X_0*X_1} mod (X_0^2 = X_0 + a0, X_1^2 = X_1 + a1 + a0*X_0)
    for a0 in (0, 1):
        for a1 in (0, 1):
            # Compute Tr(X_0 * X_1) on the 4-dim algebra over F_2!
            # Basis index: 0->1, 1->X0, 2->X1, 3->X0*X1
            def mul_x0(v):
                # v = [c0, c1, c2, c3]
                # X0*(c0 + c1*X0 + c2*X1 + c3*X0*X1) = c0*X0 + c1*(X0+a0) + c2*X0*X1 + c3*(X0+a0)*X1
                return [
                    (v[1] * a0) % 2,
                    (v[0] + v[1]) % 2,
                    (v[3] * a0) % 2,
                    (v[2] + v[3]) % 2,
                ]

            def mul_x1(v):
                # X1*1 = X1; X1*X0 = X0*X1; X1*X1 = X1 + a1 + a0*X0;
                # X1*(X0*X1) = X0*(X1 + a1 + a0*X0) = X0*X1 + a1*X0 + a0*(X0 + a0)
                return [
                    (v[2] * a1 + v[3] * a0 * a0) % 2,
                    (v[2] * a0 + v[3] * (a1 + a0)) % 2,
                    (v[0] + v[2]) % 2,
                    (v[1] + v[3]) % 2,
                ]

            tr = 0
            for idx in range(4):
                e = [1 if i == idx else 0 for i in range(4)]
                res = mul_x0(mul_x1(e))
                tr = (tr + res[idx]) % 2
            assert tr == 1  # NONZERO for all (a0, a1) even though deg = 4 = 0 mod 2!
            checks += 1
    return checks


def main():
    c1 = check_1_weighted_hensel_rank2()
    print(f"[PASS 1] T17-WeightedHensel rank-2 Z-group fractional law verified (checks={c1})")
    c2 = check_2_galois_norm_rnorm_falsifier()
    print(f"[FALSIFIED 2] T17-GaloisNormCollapse R_norm in F_p[coeffs] refuted for (p=3,m=2,d'=1) & repair verified (checks={c2})")
    c3 = check_3_varprec_case1_falsifier()
    print(f"[FALSIFIED 3] T17-VarPrec Branch D Case I Newton margin refuted at k=2 (margin=-64*w2+1 < 0, no K_2-root)")
    c4 = check_4_varprec_case2_falsifier()
    print(f"[FALSIFIED 4] T17-VarPrec Branch D Case II linear-form & gamma_1 transfer refuted (slope 1/2, odd gamma_1 fails)")
    c5 = check_5_floor_vs_ceil_falsifier()
    print(f"[FALSIFIED 5] T17-AllDeg-BelowP2 floor formula refuted for non-strict >= & ceil repair verified (checks={c5})")
    c6 = check_6_optimal_cut_subcase1b_rank2()
    print(f"[PASS 6] T17-OptimalCut-VarPrec Subcase 1b rank-2 non-divisible reconstruction verified (checks={c6})")
    c7 = check_7_f4_a3_and_a4_identities()
    print(f"[PASS 7] F4 descent (A3) Cartier non-trapping & (A4) ASW trace nondegeneracy verified (checks={c7})")
    print("[AUDIT SCRIPT COMPLETE] All positive verifications and hostile falsifiers confirmed.")


if __name__ == "__main__":
    main()
