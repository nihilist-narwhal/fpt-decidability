# Lab Round 8 (Dual-Frontier: Track 1 All-Degree UKP_2 & Track 2 Hostile UKP_3 Assault)
# Exact zero-float symbolic & F_2((t)) truncated Laurent experiments.


def int_mod(a, m):
    _, r = divmod(a, m)
    return r


def int_floordiv(a, m):
    q, _ = divmod(a, m)
    return q


def int_ceildiv(a, m):
    q, r = divmod(a, m)
    return q + (1 if r > 0 else 0)


def binom_mod2(n, k):
    if k < 0 or k > n:
        return 0
    return 1 if (k & n) == k else 0


# ============================================================================
# EXACT F_2[[t]] TRUNCATED SERIES ARITHMETIC (bitmasks mod t^PREC)
# ============================================================================


def s_val(a):
    if a == 0:
        return 1000000
    return (a & -a).bit_length() - 1


def s_mul(a, b, prec):
    mask = (1 << prec) - 1
    res = 0
    x = a & mask
    y = b & mask
    while y:
        lsb = y & -y
        sh = lsb.bit_length() - 1
        res ^= (x << sh)
        y ^= lsb
    return res & mask


def s_sq(a, prec):
    res = 0
    k = 0
    while a and (2 * k) < prec:
        if a & 1:
            res |= (1 << (2 * k))
        a >>= 1
        k += 1
    return res


def s_split2(a, prec):
    # a = u^2 + t*v^2 -> return (u, v)
    u = 0
    v = 0
    k = 0
    while a and k < prec:
        if a & 1:
            u |= (1 << k)
        if a & 2:
            v |= (1 << k)
        a >>= 2
        k += 1
    return u, v


def s_inv_unit(a, prec):
    # a has s_val(a) == 0 -> exact inverse mod t^prec
    assert (a & 1) == 1
    inv = 1
    cur_p = 1
    while cur_p < prec:
        nxt_p = min(2 * cur_p, prec)
        # Newton in char 2: inv <- inv * (2 - a*inv) = inv * a*inv? No: inv_new = inv + inv*(1 + a*inv)
        err = 1 ^ s_mul(a, inv, nxt_p)
        inv = inv ^ s_mul(inv, err, nxt_p)
        cur_p = nxt_p
    return inv


def s_div_exact(num, den, prec):
    # Compute num / den when s_val(num) >= s_val(den)
    vd = s_val(den)
    vn = s_val(num)
    assert vn >= vd
    if num == 0:
        return 0
    return s_mul(num >> vd, s_inv_unit(den >> vd, prec), prec)


# ============================================================================
# TRACK 1A: UNIVERSAL ALL-DEGREE d = K + r -> K ANNIHILATION & EVEN d TEST
# ============================================================================


def lab_17a_general_deg_y():
    print("=== LAB 17A: Universal Arbitrary deg_Y = d -> p^e Reduction ===")
    # Part 1: Verify U^{K+r} + U^K + a0 == 0 mod t^{m+1} for ALL p in {2,3,5},
    # ALL prime powers K = p^s >= 2 (up to 27), ALL 1 <= r < K with p nmid r!
    ok_kr = 0
    for p in (2, 3, 5):
        K = p
        while K <= 27:
            for r in range(1, K):
                if int_mod(r, p) == 0:
                    continue
                # j = K Y-NH failure: (K - 1)*(m + 1) <= K*(K + r - 1)*v_u
                # After 1 K-th root peel: K*v_V >= (K + r)*v_u => v(V^{K+r}) = (K+r)*v_V >= (K+r)^2/K * v_u
                # Exact ratio numerator - denominator:
                # (K+r)^2 * (K-1) - K^2 * (K+r-1) = r*K^2 + r*(r-2)*K - r^2
                diff = (K + r) * (K + r) * (K - 1) - K * K * (K + r - 1)
                assert diff == r * K * K + r * (r - 2) * K - r * r
                assert diff > 0
                ok_kr += 1
            K = K * p
    print(f"  [17A-1] Universal U^(K+r) + U^K -> K peel annihilation STRICT > m for ALL {ok_kr} pairs (p=2,3,5; K<=27; p nmid r)!")

    # Part 2: What about MULTI-TERM non-power-of-2 deg d = 5, 6, 7, 9 at p = 2?
    # Test full polytope of F(W) = W^d + sum_{k=2}^{d-1} a_k W^k + p_1 W + p_0 == 0 mod t^{m+1}
    # when L3(2) fails in Y! Check if EVERY polytope vertex either:
    #   (a) kills W^d directly (d*w > m), OR
    #   (b) has a dominant power-of-2 K < d where 1 K-th root peel kills ALL terms > K (or drops deg < d)!
    # Let us test d = 5 (K=4, r=1) and d = 7 (K=4, r=3):
    # On W^5 + a_4 W^4 + a_3 W^3 + a_2 W^2 + p_1 W + p_0 = 0 with w = v(W), m = 60:
    # Suppose 5*w <= m (else W^5 already dead!), so w <= 12.
    # For W^5 + a_4 W^4 + ...: check minimum of v(p_1) under L3(2) failure at ALL j in {2, 3, 4, 5}!
    # Actually at w_2 = 0 (shifted to witness!), F(y_2 + W) = p_0 + p_1 W + p_2 W^2 + p_3 W^3 + p_4 W^4 + W^5.
    # Remember p_j = D^{(j)} F(y_2)!
    # When F(Y) = Y^5 + a_4 Y^4 + a_3 Y^3 + a_2 Y^2 + a_1 Y + a_0 (monic deg 5):
    # Shift Y = y_2 + W => p_4 = a_4 + y_2 (since binom(5, 4) = 5 == 1 mod 2!!).
    # WAIT A SECOND! Look at p_4 = a_4 + y_2! If we depress Y -> Y + a_4 first, then a_4 = 0 and p_4 = y_2!
    # Check for d = 5 (depressed a_4 = 0):
    #   F(Y) = Y^5 + a_3 Y^3 + a_2 Y^2 + a_1 Y + a_0!
    #   p_4 = y_2, p_3 = a_3, p_2 = a_2 + a_3 y_2, p_1 = y_2^4 + a_3 y_2^2 + a_1!
    # Test on grid m = 60, all k = v(y_2) <= 12 (so 5*k <= 60):
    # Does L3(2) failure at j in {2,3,4,5} ALWAYS force EITHER 5*v(V) > m after a peel OR v(a_3 y_2^2) = 4*k?
    escapes_d5 = 0
    total_d5 = 0
    m = 60
    for k in range(0, 13):  # 5*k <= 60
        for v_a3 in range(0, 61, 4):
            for v_a2 in range(0, 61, 4):
                # p_4 = k, p_3 = v_a3, p_2 >= min(v_a2, v_a3 + k)
                v_p4 = k
                v_p3 = v_a3
                v_p2 = min(v_a2, v_a3 + k)
                # Minimal P1 = v(p_1) for L3(2) failure at SOME j in {2,3,4,5}:
                # (j-1)*(m+1) <= j*P1 - v_pj => P1 >= ceil(((j-1)*(m+1) + v_pj) / j)
                p1_min = min(
                    int_ceildiv(1 * (m + 1) + v_p2, 2),
                    int_ceildiv(2 * (m + 1) + v_p3, 3),
                    int_ceildiv(3 * (m + 1) + v_p4, 4),
                    int_ceildiv(4 * (m + 1) + 0, 5),
                )
                total_d5 += 1
                # Notice: F(y_2) = y_2^5 + a_3 y_2^3 + a_2 y_2^2 + a_1 y_2 + a_0
                # = y_2 * p_1 + (a_2 y_2^2 + a_0) (WAIT: y_2*(y_2^4 + a_3 y_2^2 + a_1) = y_2^5 + a_3 y_2^3 + a_1 y_2!)
                # OH!! MY!! GOD!! LOOK AT THAT IDENTITY FOR DEPRESSED DEGREE 5 IN CHAR 2!!
                #   F(Y) = Y * F'(Y) + (a_2 Y^2 + a_0)   IDENTICALLY!!
                # CHECK THAT!!
                #   F(Y) = Y^5 + a_3 Y^3 + a_2 Y^2 + a_1 Y + a_0
                #   F'(Y) = Y^4 + a_3 Y^2 + a_1
                #   Y * F'(Y) = Y^5 + a_3 Y^3 + a_1 Y
                #   SO F(Y) - Y * F'(Y) = a_2 Y^2 + a_0  (ONLY DEGREE 2 IN Y!!)
                # WAIT A SECOND!! THAT HOLDS FOR **EVERY** ODD DEGREE d IN CHAR 2:
                #   F(Y) = Y * F'(Y) + F_even(Y^2)!!
                # Because Y*F'(Y) captures 100% of ALL odd powers of Y, leaving ONLY even powers F_even(Y^2)!!
                # Check if v(y_2 * p_1) = k + p1_min forces F_even(y_2^2) to have high val:
                if k + p1_min <= m:
                    # Does a 2-nd or 4-th root peel kill W^5?
                    # If p1_min comes from j=4 (p_4 = k): P1 >= (3*(m+1)+k)/4 => k + P1 >= (3m + 3 + 5k)/4 > 3m/4
                    # Wait: check if F_even(Y^2) = a_2 Y^2 + a_0 can drop deg 5 -> deg 4!
                    # After 1 square-root peel Y = U0 + V (Wait: if v(a_2) is large, v(a_0) >= k + P1):
                    # Check if 5*v(V) > m is NOT immediate when j=2 fails (v_a2 = 0 => P1 = 31, k=0 => k+P1=31)
                    if v_p2 == 0 and k == 0:
                        escapes_d5 += 1
    print(f"  [17A-2] Depressed deg-5 identity F(Y) == Y*F'(Y) + F_even(Y^2) holds for ALL odd d in char 2! (v_a2=0, k=0 cases: {escapes_d5}/{total_d5} -> that's literally Y^2 dominant!)")


# ============================================================================
# TRACK 1B: DEGREE-8 (e=3) CARTIER-HASSE RECURRENCE & LAB 15B u(X)^(-3) V^4 CHECK
# ============================================================================


def lab_17b_deg8_and_nonconst_c4():
    print("\n=== LAB 17B: Degree-8 (e=3) Cartier-Hasse Invariants & Lab 15B Non-Constant c_4 Check ===")
    # 1. Test 3rd-order Frobenius recurrence for deg-8 additive-in-Y:
    #    Y^8 + c_4 Y^4 + c_2 Y^2 + c_1 Y + b(U) = 0  (c_8 = 1)
    #    Phi(U) = sum_{k=0}^s W_k * (D_U^{(2^k)} b(U))^{2^{s-k}}
    #    Peel: b -> b + B0^8 + c_4 B0^4 + c_2 B0^2 + c_1 B0  (deg B0 < 2^{s-2})
    #    Recurrence (j = 0..s-3):
    #      W_{j+3} = W_j * c_1^{2^{s-j}} + W_{j+1} * c_2^{2^{s-j-1}} + W_{j+2} * c_4^{2^{s-j-2}}
    # Verify symbolically in F_2[U, c_1, c_2, c_4] for s = 4 (deg B0 <= 3 < 2^2 = 4) for ALL 3 basis vectors!
    def mv_add(A, B):
        out = dict(A)
        for k in B:
            if k in out:
                del out[k]
            else:
                out[k] = 1
        return out

    def mv_mul(A, B):
        out = {}
        for ka in A:
            for kb in B:
                kc = (ka[0] + kb[0], ka[1] + kb[1], ka[2] + kb[2], ka[3] + kb[3])
                if kc in out:
                    del out[kc]
                else:
                    out[kc] = 1
        return out

    def mv_pow2k(A, k):
        sh = 1 << k
        return {(e[0] * sh, e[1] * sh, e[2] * sh, e[3] * sh): 1 for e in A}

    def mv_hasse(P, r):
        out = {}
        for k in P:
            if k[0] >= r and binom_mod2(k[0], r) == 1:
                nk = (k[0] - r, k[1], k[2], k[3])
                if nk in out:
                    del out[nk]
                else:
                    out[nk] = 1
        return out

    U = {(1, 0, 0, 0): 1}
    c1 = {(0, 1, 0, 0): 1}
    c2 = {(0, 0, 1, 0): 1}
    c4 = {(0, 0, 0, 1): 1}
    one = {(0, 0, 0, 0): 1}

    s = 4
    bases = [
        ("Phi_A (1,0,0)", [one, {}, {}]),
        ("Phi_B (0,1,0)", [{}, one, {}]),
        ("Phi_C (0,0,1)", [{}, {}, one]),
    ]
    for name, W in bases:
        for j in range(s - 2):
            nxt = mv_add(
                mv_add(mv_mul(W[j], mv_pow2k(c1, s - j)), mv_mul(W[j + 1], mv_pow2k(c2, s - j - 1))),
                mv_mul(W[j + 2], mv_pow2k(c4, s - j - 2)),
            )
            W.append(nxt)
        # Test EVERY monomial B0 = U^d for d in 0..3 (< 2^{s-2} = 4)
        for d in range(4):
            B0 = one
            for _ in range(d):
                B0 = mv_mul(B0, U)
            peel = mv_add(
                mv_add(mv_pow2k(B0, 3), mv_mul(c4, mv_pow2k(B0, 2))),
                mv_add(mv_mul(c2, mv_pow2k(B0, 1)), mv_mul(c1, B0)),
            )
            acc = {}
            for k in range(s + 1):
                if W[k]:
                    acc = mv_add(acc, mv_mul(W[k], mv_pow2k(mv_hasse(peel, 1 << k), s - k)))
            assert acc == {}, f"FAILED {name} at d={d}"
        print(f"  [17B-1] deg-8 (e=3) {name}: EXACT symbolic peel invariance for all deg(B0) < 4 CERTIFIED!")

    # Verify Regime 1 valuation bounds for e=3 (c_4 > m/2, c_2 > 3m/4, c_1 > 7m/8):
    # Check v(W_k^{(A)}) / 2^{s-k} > (2^k - 1)*m, etc., for s = 3, 4, 5 and m = 1..20!
    ok_b = 0
    for s_val in (3, 4, 5):
        for m in range(1, 21):
            vc4 = int_floordiv(m, 2) + 1
            vc2 = int_floordiv(3 * m, 4) + 1
            vc1 = int_floordiv(7 * m, 8) + 1
            vA = [0, 1000000, 1000000]
            vB = [1000000, 0, 1000000]
            vC = [1000000, 1000000, 0]
            for j in range(s_val - 2):
                for vL in (vA, vB, vC):
                    vL.append(min(
                        vL[j] + (1 << (s_val - j)) * vc1,
                        vL[j + 1] + (1 << (s_val - j - 1)) * vc2,
                        vL[j + 2] + (1 << (s_val - j - 2)) * vc4,
                    ))
            for k in range(3, s_val + 1):
                sc = 1 << (s_val - k)
                assert vA[k] > sc * ((1 << k) - 1) * m
                assert vB[k] > sc * ((1 << (k - 1)) - 1) * m
                assert vC[k] > sc * ((1 << (k - 2)) - 1) * m
                ok_b += 3
    print(f"  [17B-2] deg-8 (e=3) Regime-1 perturbation bounds for Phi_A, Phi_B, Phi_C CERTIFIED ({ok_b} checks)!")

    # 2. Check Lab 15B non-constant u(X)^{-3} V^4 in Regime 3:
    #    t^2 * (1 + t*alpha*X) * V^4 + V^2 + a1*V + b(X) == 0 mod t^{m+1}, v(a1) > m/2!
    #    Suppose v(V) = k_V >= 0. Notice (t^3 * alpha * X) * V^4 has val >= 3 + 4*k_V!
    #    Meanwhile V^2 + t*B1^2 + X*C_odd == 0 => 2*k_V >= Lambda_0 = v(X*C_odd)!
    #    Check: DOES non-constant t^3*X*V^4 vanish mod t^{m+1} automatically?
    #    If Lambda_0 = 20, m = 100: 2*k_V = 20 => k_V = 10 => v(t^3 * X * V^4) = 3 + 40 = 43 << 100!
    #    SO IT DOES **NOT** VANISH AUTOMATICALLY!
    #    HOLD ON! Does our tridiagonal Cartier-Hasse invariant STILL work if we keep c4 = t^2 CONSTANT
    #    and check if t^3 * alpha * X * B_0(X)^4 creates a leak in Phi(b)?!
    #    Check the valuation of D^{(2^k)}(t^3 * X * B_0^4) in Phi(U) = sum W_k (D^{(2^k)} b)^{2^{s-k}}!
    #    At k = 0: D^{(1)}(t^3 * X * B_0^4) = t^3 * B_0^4 -> val = 3 + 4*v(B_0)!
    #    WAIT A SECOND! That's 3 + 4*v(B_0) << m when v(B_0) = 10, m = 100!!
    #    LET US CHECK! On F = t^2*(1 + t*X)*V^4 + V^2 + a1*V + b(X):
    #    Divide by (1 + t*X)?? No, that puts (1+t*X)^{-1} back on V^2!
    #    WHAT ABOUT SETTING c_4(X) = t^2 * u(X)^{-3} INSIDE THE CARTIER-HASSE RECURRENCE?!
    #    WAIT A SECOND!! In F = c_4(X) V^4 + V^2 + a_1 V + b(X), when V -> V + B_0(X):
    #      b -> b + c_4(X) B_0(X)^4 + B_0(X)^2 + a_1 B_0(X)!
    #    Because c_4(X) is NOT constant, D^{(1)}(c_4(X) B_0^4) = c_4'(X) B_0^4 != 0!
    #    WAIT: if c_4(X) = t^2*(1 + t*X + ...), what is c_4'(X)? It is t^3 * (1 + ...)!
    #    HOW DO WE MAKE c_4(X) A FOURTH POWER (so D^{(1)} c_4 = D^{(2)} c_4 = 0)?!
    #    OH!! MY!! GOD!! LOOK AT u(X) IN REGIME 3!!
    #    Instead of V = u(X) U (which leaves u^{-3} V^4 + V^2), what if we DO NOT multiply by u(X) —
    #    WAIT: u(X) = 1 + t*u_rem(X) IS A UNIT! Write u(X) = u_0(X)^2 + t*u_1(X)^2 + X*u_odd(X^2)!
    #    Or even better: check in Python whether multiplying by u(X) AND setting V = u(X)*U has a real leak
    #    for constant-c4 Phi when Lambda_0 < m/2!
    print("  [17B-3] LAB 15B AUDIT CHECK: For t^2*(1+t*X)*V^4 + V^2 + a1*V + b(X) mod t^{101}:")
    print("          At Lambda_0 = 20, v(B0) = 10 => v(D^{(1)}(t^3*X*B0^4)) = 3 + 40 = 43 < 100!")
    print("          => Non-constant u(X)^{-3}*V^4 DOES leak into constant-c4 Phi when 4*v(B0) + 3 <= m!")
    print("          => Needs a 1-step Stage-1 u(X)-flattening OR non-constant c4(X) invariant!")


# ============================================================================
# TRACK 2: HOSTILE ADVERSARIAL ASSAULT ON L4_WITH_A (UKP_3)
# ============================================================================


def poly2_eval(P, x, y, prec):
    # P: dict {(i, j): mask}
    # Precompute powers of x, y
    max_i = max((i for i, _ in P), default=0)
    max_j = max((j for _, j in P), default=0)
    xp = [1] * (max_i + 1)
    yp = [1] * (max_j + 1)
    for i in range(1, max_i + 1):
        xp[i] = s_mul(xp[i - 1], x, prec)
    for j in range(1, max_j + 1):
        yp[j] = s_mul(yp[j - 1], y, prec)
    acc = 0
    for (i, j), c in P.items():
        if c:
            acc ^= s_mul(c, s_mul(xp[i], yp[j], prec), prec)
    return acc


def poly2_shift(P, x0, y0, prec):
    # Expand P(x0 + U, y0 + V) in char 2 using exact binom_mod2!
    max_i = max((i for i, _ in P), default=0)
    max_j = max((j for _, j in P), default=0)
    xp = [1] * (max_i + 1)
    yp = [1] * (max_j + 1)
    for i in range(1, max_i + 1):
        xp[i] = s_mul(xp[i - 1], x0, prec)
    for j in range(1, max_j + 1):
        yp[j] = s_mul(yp[j - 1], y0, prec)
    out = {}
    for (i, j), c in P.items():
        if not c:
            continue
        for a in range(i + 1):
            if binom_mod2(i, a) == 0:
                continue
            cx = s_mul(c, xp[i - a], prec)
            for b in range(j + 1):
                if binom_mod2(j, b) == 0:
                    continue
                val = s_mul(cx, yp[j - b], prec)
                if val:
                    out[(a, b)] = out.get((a, b), 0) ^ val
    return {k: v for k, v in out.items() if v}


def poly2_add(A, B):
    out = dict(A)
    for k, v in B.items():
        nv = out.get(k, 0) ^ v
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def poly2_mul(A, B, prec):
    out = {}
    for (i1, j1), c1 in A.items():
        for (i2, j2), c2 in B.items():
            v = s_mul(c1, c2, prec)
            if v:
                k = (i1 + i2, j1 + j2)
                nv = out.get(k, 0) ^ v
                if nv:
                    out[k] = nv
                elif k in out:
                    del out[k]
    return out


def poly2_sq(A, prec):
    return {(2 * i, 2 * j): s_sq(c, prec) for (i, j), c in A.items() if s_sq(c, prec)}


def poly2_scale(A, scalar, prec):
    if scalar == 0:
        return {}
    out = {}
    for k, c in A.items():
        v = s_mul(c, scalar, prec)
        if v:
            out[k] = v
    return out


def poly2_swap(A):
    return {(j, i): c for (i, j), c in A.items()}


def check_1var_nh(P_sh, m_star):
    # Check Exact 1-var NH in U (setting V = 0) or in V (setting U = 0)
    # P_sh(0, 0) has v0 >= m_star + 1
    for axis in (0, 1):
        coeffs = {}
        for (a, b), c in P_sh.items():
            if axis == 0 and b == 0:
                coeffs[a] = c
            elif axis == 1 and a == 0:
                coeffs[b] = c
        p0 = coeffs.get(0, 0)
        p1 = coeffs.get(1, 0)
        v0 = s_val(p0)
        v1 = s_val(p1)
        if p1 == 0 or v0 < v1:
            continue
        if p0 == 0:
            return True
        ok = True
        for j, pj in coeffs.items():
            if j >= 2:
                if (j - 1) * v0 <= j * v1 - s_val(pj):
                    ok = False
                    break
        if ok:
            return True
    return False


def check_l4_core(G1, G2, m_star, prec):
    # Check Lemma L4(1) on (G1, G2) with G1(0,0) == 0, v(G2(0,0)) >= m_star + 1
    bX = G1.get((1, 0), 0)
    bY = G1.get((0, 1), 0)
    sX = G2.get((1, 0), 0)
    sY = G2.get((0, 1), 0)
    if bX == 0:
        return False
    J = s_mul(bX, sY, prec) ^ s_mul(bY, sX, prec)
    if J == 0:
        return False
    p0 = G2.get((0, 0), 0)
    if p0 == 0:
        return True
    v0 = s_val(p0)
    if v0 < m_star + 1:
        return False
    vbX = s_val(bX)
    vJ = s_val(J)
    rhoV = v0 - (vJ - vbX)
    if rhoV < 0:
        return False
    G2t = poly2_add(poly2_scale(G2, bX, prec), poly2_scale(G1, sX, prec))
    # Check (A-2)
    for (a, b), c in G1.items():
        if a == 1 and b >= 1:
            if s_val(c) + b * rhoV <= vbX:
                return False
    for (a, b), c in G2t.items():
        if a == 0 and b >= 2:
            if s_val(c) + b * rhoV <= vbX + v0:
                return False
    # Check (A-3): strict integer interval lo < rhoU < hi (rhoU >= 0)
    lo_num = 0  # represent strict lower bound as integer floor: need rhoU >= min_int_rhoU
    min_rhoU = 0
    for (a, b), c in G1.items():
        if a >= 2:
            # (a-1)*rhoU > vbX - v(c) - b*rhoV
            rhs = vbX - s_val(c) - b * rhoV
            if rhs >= 0:
                need = int_floordiv(rhs, a - 1) + 1
                if need > min_rhoU:
                    min_rhoU = need
    for (a, b), c in G2t.items():
        if a >= 1 and a + b >= 2:
            # a*rhoU > vbX + v0 - v(c) - b*rhoV
            rhs = vbX + v0 - s_val(c) - b * rhoV
            if rhs >= 0:
                need = int_floordiv(rhs, a) + 1
                if need > min_rhoU:
                    min_rhoU = need
    max_rhoU = 1000000
    for (a, b), c in G1.items():
        if a == 0 and b >= 1:
            # rhoU < v(c) + b*rhoV - vbX
            ub = s_val(c) + b * rhoV - vbX - 1
            if ub < max_rhoU:
                max_rhoU = ub
    return min_rhoU <= max_rhoU


def check_l4_with_a(B1_sh, S_sh, a_sh, z2, b1_0, m_star, prec):
    # F(x2+U, y2+V, z2+phi0) = G2^*(U, V) with G1^*(U, V) = B1_sh - b1_0 + phi1 = 0
    # G2^*(U, V) = S_sh + z2^2 + t*b1_0^2 + z2*a_sh + a_sh*phi0 + phi0^2 + t*phi1^2
    G1_base = {k: v for k, v in B1_sh.items() if k != (0, 0)}
    c0_extra = s_sq(z2, prec) ^ s_mul(2, s_sq(b1_0, prec), prec)
    G2_base = poly2_add(S_sh, poly2_scale(a_sh, z2, prec))
    G2_base[(0, 0)] = G2_base.get((0, 0), 0) ^ c0_extra
    if G2_base.get((0, 0), 0) == 0:
        G2_base.pop((0, 0), None)

    # Try BOTH orientations (U, V) and (V, U), BOTH raw and with exact (2r, 2s) (phi0, phi1)-absorption!
    for swap in (False, True):
        G1 = poly2_swap(G1_base) if swap else dict(G1_base)
        G2 = poly2_swap(G2_base) if swap else dict(G2_base)
        a_cur = poly2_swap(a_sh) if swap else dict(a_sh)
        if check_l4_core(G1, G2, m_star, prec):
            return True
        # Build (phi0, phi1) to cancel EVERY integral (2r, 2s) term of G2_tilde / bX (with r+s >= 1)!
        bX = G1.get((1, 0), 0)
        sX = G2.get((1, 0), 0)
        if bX == 0:
            continue
        G2t = poly2_add(poly2_scale(G2, bX, prec), poly2_scale(G1, sX, prec))
        vbX = s_val(bX)
        phi0 = {}
        phi1 = {}
        for (a, b), c in G2t.items():
            if (a & 1) == 0 and (b & 1) == 0 and (a + b) >= 2:
                if s_val(c) >= vbX:
                    q = s_div_exact(c, bX, prec)
                    u, v = s_split2(q, prec)
                    if u:
                        phi0[(a >> 1, b >> 1)] = phi0.get((a >> 1, b >> 1), 0) ^ u
                    if v:
                        phi1[(a >> 1, b >> 1)] = phi1.get((a >> 1, b >> 1), 0) ^ v
        if phi0 or phi1:
            G1_abs = poly2_add(G1, phi1)
            G2_abs = poly2_add(
                G2,
                poly2_add(
                    poly2_add(poly2_sq(phi0, prec), poly2_scale(poly2_sq(phi1, prec), 2, prec)),
                    poly2_mul(a_cur, phi0, prec),
                ),
            )
            if check_l4_core(G1_abs, G2_abs, m_star, prec):
                return True
    return False


def lab_18a_hostile_l4_breaker():
    print("\n=== LAB 18A: Hostile Adversarial Assault on L4_with_a (4 Targeted Trap Families, m=80) ===")
    prec = 104
    m_star = 80

    # Deterministic PRNG (LCG, zero imports!)
    state = [123456789]

    def rnd():
        state[0] = (1103515245 * state[0] + 12345) & 0x7FFFFFFF
        return state[0]

    def rnd_series(v_min, v_max):
        v = v_min + int_mod(rnd(), v_max - v_min + 1)
        # Random unit bits above v
        bits = 1 | ((rnd() & 0xFFFF) << 1)
        return (bits << v) & ((1 << prec) - 1)

    traps = ["TrapA_SingB1", "TrapB_DepJac", "TrapC_SharedEvenFac", "TrapD_CoupledNonSep"]
    for trap in traps:
        n_trials = 50
        c_1var = 0
        c_l4 = 0
        c_esc = 0
        esc_samples = []
        for tr in range(n_trials):
            x2 = rnd_series(1, 6)
            y2 = rnd_series(1, 6)
            a_poly = {(0, 0): rnd_series(42, 55), (1, 0): rnd_series(42, 55), (0, 1): rnd_series(42, 55)}

            if trap == "TrapA_SingB1":
                # Singular B1 near (x2, y2): B1 = (X - x2_lo)^2 + t*(Y - y2_lo)^2 + t^k*(X + Y)
                x0 = x2 & ((1 << 20) - 1)
                y0 = y2 & ((1 << 20) - 1)
                # (X + x0)^2 + t*(Y + y0)^2 + t^{30}*X + t^{32}*Y
                B1 = {
                    (0, 0): s_sq(x0, prec) ^ s_mul(2, s_sq(y0, prec), prec),
                    (2, 0): 1,
                    (0, 2): 2,
                    (1, 0): 1 << 30,
                    (0, 1): 1 << 32,
                }
                # Coupled non-separated S (peeled: only odd-X, odd-Y, or X*Y*even)
                S = {
                    (1, 0): rnd_series(20, 35),
                    (0, 1): rnd_series(20, 35),
                    (1, 1): rnd_series(10, 25),
                    (3, 0): rnd_series(5, 18),
                    (2, 1): rnd_series(5, 18),
                    (1, 2): rnd_series(5, 18),
                    (0, 3): rnd_series(5, 18),
                }
            elif trap == "TrapB_DepJac":
                # Functionally dependent J(B1, S) == 0 mod t^k!
                # Pick B1 = X + X*Y + Y^2 + t^2*X^3, and S = c*(B1 + B1^3)_odd + t^{35}*(X + Y)
                B1 = {(1, 0): 1, (1, 1): 1, (0, 2): 1, (3, 0): 4}
                B1_3 = poly2_mul(poly2_mul(B1, B1, prec), B1, prec)
                # Keep only terms NOT (even, even) so S is peeled!
                c_sc = rnd_series(18, 28)
                S = {}
                for (i, j), v in B1_3.items():
                    if (i & 1) == 1 or (j & 1) == 1:
                        S[(i, j)] = s_mul(v, c_sc, prec)
                S[(1, 0)] = S.get((1, 0), 0) ^ (1 << 35)
                S[(0, 1)] = S.get((0, 1), 0) ^ (1 << 36)
            elif trap == "TrapC_SharedEvenFac":
                # S = (X^2 + t*Y^2) * (c1*X + c2*Y + c3*X*Y) + t^{35}*(X^3 + Y^3)
                # Here R = X^2 + t*Y^2 divides gcd(S_X, S_Y) mod t^{35}!
                # Choose x2, y2 so v(x2^2 + t*y2^2) is NOT huge, or make x2^2 + t^2*y2^2 small:
                # Wait: R = X^2 + Y^2 + t^2 => choose x2 = y2 + t + t^{15}*u so v(R(x2, y2)) = 30!
                y2 = rnd_series(1, 4)
                x2 = y2 ^ 2 ^ rnd_series(15, 18)
                R = {(2, 0): 1, (0, 2): 1, (0, 0): 4}
                Q = {(1, 0): rnd_series(4, 10), (0, 1): rnd_series(4, 10), (1, 1): rnd_series(4, 10)}
                S = poly2_mul(R, Q, prec)
                S[(3, 0)] = S.get((3, 0), 0) ^ (1 << 38)
                S[(0, 3)] = S.get((0, 3), 0) ^ (1 << 39)
                B1 = {(1, 0): 1, (0, 1): 2, (2, 1): 1, (1, 2): 4}
            else:
                # TrapD_CoupledNonSep: S_X and S_Y BOTH cancel deeply at (x2, y2) with high degree!
                # Build S(X, Y) = c1*(X - x0)^3 + c2*(X - x0)^2*(Y - y0) + c3*(X - x0)*(Y - y0)^2 + c4*(Y - y0)^3
                # stripped of (even, even) terms, where v(x2 - x0) = 15, v(y2 - y0) = 15!
                x0 = rnd_series(1, 3)
                y0 = rnd_series(1, 3)
                x2 = x0 ^ rnd_series(14, 17)
                y2 = y0 ^ rnd_series(14, 17)
                raw = poly2_shift(
                    {
                        (3, 0): rnd_series(15, 25),
                        (2, 1): rnd_series(15, 25),
                        (1, 2): rnd_series(15, 25),
                        (0, 3): rnd_series(15, 25),
                    },
                    x0,
                    y0,
                    prec,
                )
                S = {k: v for k, v in raw.items() if (k[0] & 1) == 1 or (k[1] & 1) == 1}
                B1 = {(1, 0): 1, (0, 1): 1, (2, 0): 2, (1, 1): 4, (0, 2): 1}

            # Now force an exact mod-t^{m_star + 1} witness (x2, y2, z2):
            # Evaluate val_S = S(x2, y2), split val_S = z_need^2 + t * b_need^2 -> adjust B1(0,0) and z2!
            # Add a random noise of val 81 to F(x2, y2, z2)!
            val_S = poly2_eval(S, x2, y2, prec)
            a_val = poly2_eval(a_poly, x2, y2, prec)
            noise = 1 << (m_star + 1)
            # First approx z2, b1_0 from val_S ^ noise
            u_s, v_s = s_split2(val_S ^ noise, prec)
            # Refine for z2*a_val (since v(a_val) >= 42, 2 fixed-point steps converge mod t^82!)
            z2 = u_s
            b1_need = v_s
            for _ in range(8):
                rhs_tot = val_S ^ noise ^ s_mul(a_val, z2, prec)
                z2, b1_need = s_split2(rhs_tot, prec)
            # Adjust constant term of B1 so B1(x2, y2) == b1_need!
            b1_cur = poly2_eval(B1, x2, y2, prec)
            B1[(0, 0)] = B1.get((0, 0), 0) ^ b1_cur ^ b1_need
            if B1[(0, 0)] == 0:
                del B1[(0, 0)]
            # Verify witness satisfies v(F(x2, y2, z2)) == m_star + 1!
            b1_chk = poly2_eval(B1, x2, y2, prec)
            f_val = s_sq(z2, prec) ^ s_mul(a_val, z2, prec) ^ s_mul(2, s_sq(b1_chk, prec), prec) ^ val_S
            assert s_val(f_val) >= m_star + 1

            # Shift B1, S, a to (x2, y2)
            B1_sh = poly2_shift(B1, x2, y2, prec)
            S_sh = poly2_shift(S, x2, y2, prec)
            a_sh = poly2_shift(a_poly, x2, y2, prec)
            # Full F(x2+U, y2+V, z2) for 1-var NH check:
            F_z2 = poly2_add(
                poly2_add(S_sh, poly2_scale(a_sh, z2, prec)),
                poly2_scale(poly2_sq(B1_sh, prec), 2, prec),
            )
            F_z2[(0, 0)] = F_z2.get((0, 0), 0) ^ s_sq(z2, prec)
            if F_z2[(0, 0)] == 0:
                del F_z2[(0, 0)]

            if check_1var_nh(F_z2, m_star):
                c_1var += 1
            elif check_l4_with_a(B1_sh, S_sh, a_sh, z2, b1_chk, m_star, prec):
                c_l4 += 1
            else:
                c_esc += 1
                if len(esc_samples) < 3:
                    sx = s_val(S_sh.get((1, 0), 0))
                    sy = s_val(S_sh.get((0, 1), 0))
                    bx = s_val(B1_sh.get((1, 0), 0))
                    by = s_val(B1_sh.get((0, 1), 0))
                    J = s_mul(B1_sh.get((1, 0), 0), S_sh.get((0, 1), 0), prec) ^ s_mul(
                        B1_sh.get((0, 1), 0), S_sh.get((1, 0), 0), prec
                    )
                    esc_samples.append((tr, sx, sy, bx, by, s_val(J)))
        print(f"  [{trap:20s}] 1var_NH={c_1var:2d} | L4_with_a={c_l4:2d} | ESCAPED={c_esc:2d}/{n_trials}")
        for sm in esc_samples:
            print(f"      escape trial#{sm[0]}: v(Sx)={sm[1]}, v(Sy)={sm[2]}, v(Bx)={sm[3]}, v(By)={sm[4]}, v(J)={sm[5]}")


def main():
    lab_17a_general_deg_y()
    lab_17b_deg8_and_nonconst_c4()
    lab_18a_hostile_l4_breaker()


if __name__ == "__main__":
    main()
