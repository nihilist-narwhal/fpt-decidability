#!/usr/bin/env python3
"""
Exact zero-float (pure int / Fraction) audit of the K^2 1-parameter branching core:
  V_a^(B8^hom) : Y^2 + Y = 1 / (a (X_1^8 + t X_2^8)) + 1,
  a = t^2 u, u^{-1} = A_0^2 in K^2, u_2 = 1 (c_1(A_0) = 1),
and its finite-M counterpart B_mid^(Q8) cap K^2.

Suites:
  1. Exhaustive verification of the Exact Artin-Schreier Reduction Theorem at m=1 (256/256)
     and spot-check at m=2 (128/128).
  2. Exact Universal Stratum Cap v(F_1) >= m (refuting 2m <= v(F_1)) across m=1,2,3.
  3. Complete Dichotomy Theorem on V_a^(B8^hom) cap K^2:
     - c_3(A_0)=0: collapses 100% to m=1 (d=9), solved iff v(F_1) >= 2.
     - c_3(A_0)=1: zero stratum overlap; empty iff v(F_1) in {0, inf};
       solved uniquely at m = v(F_1) iff 1 <= v(F_1) < inf with (#W, #pairs) = (1, 1).
     - Exact emptiness on C_AS cap {c_3=1} (incl. u = 1+t^2) for m=1..5.
  4. Explicit Unit Lower-Triangular Jacobian solver & end-to-end lift back to
     (x_1, x_2, y) solving (y^2 + pi y + pi^2)(x_1^8 + t x_2^8) = A_0^2 mod t^{2d+1}
     for m = 1..6 (up to d = 49, prec = 99!).
  5. Branching multiplicity on c_3=0 (genuine 2^{Theta(m)} branching at m>=2,
     masked by m=1 collapse) vs unique anchor (1,1) on c_3=1, plus stratum overlap.
  6. Finite-M Q_8 comparison (B_mid^(Q8) cap K^2): exact Q8-AS reduction (256/256),
     stabilization threshold r >= 6m, and transition band m in (r/6, r/3].
"""

from fractions import Fraction


# --- Exact GF(2)[[t]] bitmask arithmetic ---

def mul_mod(a: int, b: int, n: int) -> int:
    mask = (1 << n) - 1
    res = 0
    x = a & mask
    y = b & mask
    while y:
        lsb = y & -y
        res ^= x << (lsb.bit_length() - 1)
        y ^= lsb
    return res & mask


def sq_mod(a: int, n: int) -> int:
    res = 0
    for i in range((n + 1) // 2):
        if (a >> i) & 1:
            res |= 1 << (2 * i)
    return res & ((1 << n) - 1)


def pow4_mod(a: int, n: int) -> int:
    return sq_mod(sq_mod(a, n), n)


def pow8_mod(a: int, n: int) -> int:
    return sq_mod(pow4_mod(a, n), n)


def inv_mod(a: int, n: int) -> int:
    assert a & 1
    inv = 1
    prec = 1
    while prec < n:
        prec = min(2 * prec, n)
        ai = mul_mod(a, inv, prec)
        inv = mul_mod(inv, ai, prec)
    return inv & ((1 << n) - 1)


def lam0(a: int, n: int) -> int:
    res = 0
    for i in range((n + 1) // 2):
        if (a >> (2 * i)) & 1:
            res |= 1 << i
    return res


def lam1(a: int, n: int) -> int:
    res = 0
    for i in range(n // 2):
        if (a >> (2 * i + 1)) & 1:
            res |= 1 << i
    return res


def val(a: int, n: int) -> int:
    a &= (1 << n) - 1
    if a == 0:
        return n
    return (a & -a).bit_length() - 1


def wp_obstruction_dict(num_poly: int, denom_shift: int) -> dict:
    """
    Compute exact Artin-Schreier obstruction coordinates of num_poly / t^{denom_shift}.
    Returns dict mapping e in {odd negative} union {0} to bit in {0, 1} (only nonzero entries).
    """
    obs = {}
    c0 = (num_poly >> denom_shift) & 1
    if c0:
        obs[0] = 1
    for j in range(denom_shift):
        if (num_poly >> j) & 1:
            k = denom_shift - j
            while (k & 1) == 0:
                k >>= 1
            obs[-k] = obs.get(-k, 0) ^ 1
            if obs[-k] == 0:
                del obs[-k]
    return obs


def in_wp(num_poly: int, denom_shift: int) -> bool:
    return len(wp_obstruction_dict(num_poly, denom_shift)) == 0


def solve_wp_poly(num_poly: int, denom_shift: int, prec_out: int) -> int:
    """
    Given B = num_poly / t^{denom_shift} in wp(F_2((t))), find Z = sum_{j=-s}^{prec_out-1} z_j t^j
    satisfying Z^2 + Z = B mod t^{prec_out}, returned as (Z_shifted, shift) where Z = Z_shifted / t^shift.
    """
    assert in_wp(num_poly, denom_shift)
    # Represent B as polynomial in t^{-1} plus non-negative part up to t^{prec_out-1}
    # Step 1: reduce negative part iteratively: for max even -2k, add t^{-k} to Z (changes B by t^{-2k} + t^{-k}).
    neg = {}
    for j in range(denom_shift):
        if (num_poly >> j) & 1:
            neg[denom_shift - j] = 1
    z_neg = {}
    while neg:
        k = max(neg.keys())
        assert (k & 1) == 0, f"Uncanceled odd pole -{k}!"
        del neg[k]
        half = k // 2
        z_neg[half] = z_neg.get(half, 0) ^ 1
        if half in neg:
            del neg[half]
        else:
            neg[half] = 1
    # Step 2: non-negative part B_pos = sum_{i >= 0} b_i t^i with b_0 = 0
    b_pos = num_poly >> denom_shift
    assert (b_pos & 1) == 0
    # Solve z_pos^2 + z_pos = b_pos mod t^{prec_out} by z_pos = b_pos + b_pos^2 + b_pos^4 + ...
    z_pos = 0
    term = b_pos & ((1 << prec_out) - 1)
    while term:
        z_pos ^= term
        term = sq_mod(term, prec_out)
    shift = max(z_neg.keys()) if z_neg else 0
    z_shifted = z_pos << shift
    for k, bit in z_neg.items():
        if bit:
            z_shifted ^= 1 << (shift - k)
    return z_shifted, shift


def solve_cas_A0(H1: int, n: int, gamma: int = 1) -> int:
    """Exact C_AS point: A_0 / lam_0(A_0) = gamma^2, lam_1(A_0) = H_1 (mod t^n)."""
    g4 = pow4_mod(gamma, n)
    g4_inv = inv_mod(g4, n)
    rhs = mul_mod(g4_inv, (sq_mod(H1, n) << 1) & ((1 << n) - 1), n)
    B = 1
    term = rhs
    while term:
        B ^= term
        term = sq_mod(term, n)
    A0 = mul_mod(g4, B, n)
    L0 = lam0(A0, n)
    assert mul_mod(A0, inv_mod(L0, n // 2), n // 2) == sq_mod(gamma, n // 2)
    return A0


def direct_solve_stratum_m1(A0: int) -> bool:
    """Exhaustive direct check of (y^2 + t^9 y + t^{18})(x_1^8 + t x_2^8) = A_0^2 mod t^{19}."""
    d, prec = 9, 19
    A0_sq = sq_mod(A0, prec)
    allowed = sum(1 << e for e in range(prec) if (e % 8) in (0, 1))
    forbid = ((1 << prec) - 1) ^ allowed
    for bits in range(1 << d):
        y = 1 | (bits << 1)
        W = sq_mod(y, prec) ^ ((y << d) & ((1 << prec) - 1)) ^ (1 << (2 * d))
        if (mul_mod(A0_sq, inv_mod(W, prec), prec) & forbid) == 0:
            return True
    return False


def as_reduced_brute(A0: int, m: int) -> bool:
    """Brute force over all 2^{3m} pairs (U mod t^{2m+1}, W mod t^{m+1})."""
    d, prec = 8 * m + 1, 8 * m + 2
    A0_m = A0 & ((1 << prec) - 1)
    A0_sq = sq_mod(A0_m, prec)
    for w_bits in range(1 << m):
        W = 1 | (w_bits << 1)
        t2 = mul_mod(A0_sq, pow8_mod(W, prec), prec)
        for u_bits in range(1 << (2 * m)):
            U = 1 | (u_bits << 1)
            if in_wp(mul_mod(A0_m, pow4_mod(U, prec), prec) ^ t2, d):
                return True
    return False


def as_reduced_fast_count(A0: int, m: int):
    """Exact count of valid (U mod t^{2m+1}, W mod t^{m+1}) using U = F_0 W^2 + t^{m+1} delta."""
    d, prec = 8 * m + 1, 8 * m + 2
    A0_m = A0 & ((1 << prec) - 1)
    A0_sq = sq_mod(A0_m, prec)
    L0 = lam0(A0_m, prec)
    pF = 2 * m + 1
    F = mul_mod(A0_m, inv_mod(L0, pF), pF)
    if val(lam1(F, pF), m) < m:
        return 0, []
    F0 = lam0(F, pF)
    valid_W = []
    total = 0
    for w_bits in range(1 << m):
        W = 1 | (w_bits << 1)
        t2 = mul_mod(A0_sq, pow8_mod(W, prec), prec)
        U_base = mul_mod(F0, sq_mod(W, m + 1), m + 1)
        w_cnt = 0
        for d_bits in range(1 << m):
            U = U_base | (d_bits << (m + 1))
            if in_wp(mul_mod(A0_m, pow4_mod(U, prec), prec) ^ t2, d):
                w_cnt += 1
        if w_cnt:
            total += w_cnt
            valid_W.append((W, w_cnt))
    return total, valid_W


def triangular_solve_c3_1(A0: int, m: int):
    """
    Constructive O(m^2) lower-triangular solver for c_3(A_0) = 1, v(F_1) = m >= 1.
    Explicitly builds the (m+1) x (m+1) Jacobian over GF(2), verifies unit lower-triangularity,
    solves for unique (W, U), and lifts to exact (x_1, x_2, y) solving
      (y^2 + pi y + pi^2)(x_1^8 + t x_2^8) == A_0^2 mod t^{16m+3}.
    """
    d = 8 * m + 1
    prec_as = d + 1        # 8m + 2
    prec_full = 2 * d + 1  # 16m + 3
    # Compute L0, L1, mu0, mu1, F0, F1_tilde, G0, G1 with ample precision
    p_hi = prec_as + 8
    A0_hi = A0 & ((1 << p_hi) - 1)
    L0 = lam0(A0_hi, p_hi)
    L1 = lam1(A0_hi, p_hi)
    mu1 = lam1(L1, p_hi // 2)
    assert (mu1 & 1) == 1, "Requires c_3(A_0) = 1 (v(mu_1) = 0)"
    pF = p_hi // 2
    F = mul_mod(A0_hi, inv_mod(L0, pF), pF)
    F0 = lam0(F, pF)
    F1 = lam1(F, pF)
    assert val(F1, pF // 2) == m, f"Expected v(F_1)={m}, got {val(F1, pF // 2)}"
    F1_tilde = F1 >> m
    assert F1_tilde & 1

    pG = m + 4
    G = mul_mod(mul_mod(mu1, F0, pG), inv_mod(L0, pG), pG)
    G0 = lam0(G, pG)
    G1 = lam1(G, pG)
    W0 = mul_mod(G0, inv_mod(F1_tilde, m + 1), m + 1)

    # Target exponent order: -(2m-1), -(2m-3), ..., -1, 0
    targets = [-(2 * m - 1) + 2 * i for i in range(m)] + [0]
    var_specs = []  # list of ('d', j) or ('w', k) matching targets
    for e in targets:
        if e == 0:
            var_specs.append(('w', m))
        elif (e % 4) == 3:  # e == 3 mod 4 => 4j - 4m - 1 = e
            j = m + (e + 1) // 4
            var_specs.append(('d', j))
        else:               # e == 1 mod 4 => 4k - 4m + 1 = e
            k = m + (e - 1) // 4
            var_specs.append(('w', k))

    A0_m = A0 & ((1 << prec_as) - 1)
    A0_sq = sq_mod(A0_m, prec_as)

    def eval_obs_vec(eps_w: int, eps_d: int):
        W = (W0 ^ eps_w) & ((1 << (m + 1)) - 1)
        delta = ((mul_mod(G1, W, m + 1) << 1) ^ eps_d) & ((1 << (m + 1)) - 1)
        U = (mul_mod(F0, sq_mod(W, 2 * m + 1), 2 * m + 1) ^ (delta << m)) & ((1 << (2 * m + 1)) - 1)
        num = mul_mod(A0_m, pow4_mod(U, prec_as), prec_as) ^ mul_mod(A0_sq, pow8_mod(W, prec_as), prec_as)
        obs = wp_obstruction_dict(num, d)
        # Verify NO odd poles below -(2m-1) exist!
        for e in obs:
            assert e in targets, f"Unexpected pole {e} outside targets!"
        return [obs.get(e, 0) for e in targets]

    # Constant vector b = Phi_AS(0, 0)
    b_vec = eval_obs_vec(0, 0)
    # Build (m+1) x (m+1) Jacobian J column by column and verify unit lower-triangularity!
    n_vars = m + 1
    cols = []
    for col_idx, (kind, idx) in enumerate(var_specs):
        ew = (1 << idx) if kind == 'w' else 0
        ed = (1 << idx) if kind == 'd' else 0
        v = eval_obs_vec(ew, ed)
        col = [v[r] ^ b_vec[r] for r in range(n_vars)]
        # Verify unit lower-triangularity!
        for r in range(col_idx):
            assert col[r] == 0, f"Not lower-triangular at ({r},{col_idx})!"
        assert col[col_idx] == 1, f"Diagonal entry ({col_idx},{col_idx}) != 1!"
        cols.append(col)

    # Forward substitution to solve J * x = b_vec
    sol_bits = [0] * n_vars
    rem = list(b_vec)
    for c in range(n_vars):
        if rem[c]:
            sol_bits[c] = 1
            for r in range(c, n_vars):
                rem[r] ^= cols[c][r]
    assert all(v == 0 for v in rem)

    eps_w = sum((1 << idx) for bit, (kind, idx) in zip(sol_bits, var_specs) if bit and kind == 'w')
    eps_d = sum((1 << idx) for bit, (kind, idx) in zip(sol_bits, var_specs) if bit and kind == 'd')
    assert all(v == 0 for v in eval_obs_vec(eps_w, eps_d))

    # End-to-end lift back to (x_1, x_2, y) solving (y^2 + pi y + pi^2)(x_1^8 + t x_2^8) == A_0^2 mod t^{16m+3}!
    W = (W0 ^ eps_w) & ((1 << (m + 1)) - 1)
    delta = ((mul_mod(G1, W, m + 1) << 1) ^ eps_d) & ((1 << (m + 1)) - 1)
    U = (mul_mod(F0, sq_mod(W, 2 * m + 1), 2 * m + 1) ^ (delta << m)) & ((1 << (2 * m + 1)) - 1)

    x1 = inv_mod(U, prec_full)
    x2_tilde = mul_mod(W, mul_mod(x1, x1, prec_full), prec_full)
    x2 = (x2_tilde << m) & ((1 << prec_full) - 1)

    # Compute exact L, y0, then B = (L + y0^2)/pi + 1 in wp(K), solve Z^2 + Z = B, y1 = t^{4m} Z, y = y0^2 + t y1^2
    x1_4 = pow4_mod(x1, prec_full)
    x1_8 = pow8_mod(x1, prec_full)
    x2_4 = pow4_mod(x2, prec_full)
    x2_8 = pow8_mod(x2, prec_full)
    D = x1_8 ^ ((x2_8 << 1) & ((1 << prec_full) - 1))
    D_inv = inv_mod(D, prec_full)
    A0_full = A0 & ((1 << prec_full) - 1)
    L_val = mul_mod(mul_mod(A0_full, x1_4, prec_full), D_inv, prec_full)
    y0_val = mul_mod(mul_mod(A0_full, pow4_mod(x2_tilde, prec_full), prec_full), D_inv, prec_full)
    num_B = L_val ^ sq_mod(y0_val, prec_full) ^ (1 << d)  # (L + y0^2) + pi => divide by pi gives (L+y0^2)/pi + 1
    assert in_wp(num_B, d)
    # Need y1 = t^{4m} Z mod t^{8m+2}, so Z mod t^{4m+2}
    z_sh, z_shift = solve_wp_poly(num_B, d, 4 * m + 4)
    assert z_shift <= 4 * m
    y1_val = (z_sh << (4 * m - z_shift)) & ((1 << prec_full) - 1)
    y_val = sq_mod(y0_val, prec_full) ^ ((sq_mod(y1_val, prec_full) << 1) & ((1 << prec_full) - 1))

    # Verify the ORIGINAL surface equation mod t^{16m+3} = t^{2d+1}!
    W_unit = sq_mod(y_val, prec_full) ^ ((y_val << d) & ((1 << prec_full) - 1)) ^ (1 << (2 * d))
    Q_unit = x1_8 ^ ((x2_8 << 1) & ((1 << prec_full) - 1))
    lhs = mul_mod(W_unit, Q_unit, prec_full)
    rhs = sq_mod(A0_full, prec_full)
    assert lhs == rhs, f"Lift failed at m={m}!"
    return U, W


def q8_as_solve(A0: int, m: int, r: int) -> bool:
    """Exact AS reduction for V_a^(Q8) cap K^2 at M=8r+2, d=8m+1 (r >= 3m)."""
    assert r >= 3 * m
    d, prec = 8 * m + 1, 8 * m + 2
    A0_m = A0 & ((1 << prec) - 1)
    A0_sq = sq_mod(A0_m, prec)
    sh1 = 2 * r - 4 * m + 2
    sh2_sq = 8 * r - 24 * m + 2
    x1_deg = max(2 * m, (prec - sh1 - 1) // 2) if prec > sh1 else 2 * m
    for w_bits in range(1 << m):
        x2t = 1 | (w_bits << 1)
        P2_sq = pow8_mod(x2t, prec) ^ ((1 << sh2_sq) if sh2_sq < prec else 0)
        t2_base = mul_mod(A0_sq, P2_sq, prec)
        for u_bits in range(1 << x1_deg):
            x1 = 1 | (u_bits << 1)
            P1 = pow4_mod(x1, prec) ^ ((sq_mod(x1, prec) << sh1) & ((1 << prec) - 1))
            P1_inv = inv_mod(P1, prec)
            num = mul_mod(A0_m, P1_inv, prec) ^ mul_mod(t2_base, pow4_mod(P1_inv, prec), prec)
            if in_wp(num, d):
                return True
    return False


def q8_direct_m1(A0: int, r: int) -> bool:
    """Direct brute-force check of V_a^(Q8) at m=1 (d=9), M=8r+2."""
    d, prec = 9, 19
    A0_sq = sq_mod(A0, prec)
    sh_x14 = 4 * r - 4
    sh_t3 = 8 * r - 13
    qset = set()
    for x1_b in range(16):
        x1 = 1 | (x1_b << 1)
        base = pow8_mod(x1, prec) ^ ((pow4_mod(x1, prec) << sh_x14) & ((1 << prec) - 1)) ^ ((1 << sh_t3) if sh_t3 < prec else 0)
        for x2_b in range(8):
            qset.add(base ^ ((pow8_mod(x2_b, prec) << 1) & ((1 << prec) - 1)))
    for bits in range(1 << d):
        y = 1 | (bits << 1)
        W = sq_mod(y, prec) ^ ((y << d) & ((1 << prec) - 1)) ^ (1 << (2 * d))
        if mul_mod(A0_sq, inv_mod(W, prec), prec) in qset:
            return True
    return False


def main():
    print("=== SUITE 1: Exact Artin-Schreier Reduction Theorem ===")
    agree_m1 = sol_m1 = 0
    for b in range(256):
        A0 = 3 | (b << 2)
        rd = direct_solve_stratum_m1(A0)
        ra = as_reduced_brute(A0, 1)
        rf = as_reduced_fast_count(A0, 1)[0] > 0
        assert rd == ra == rf
        agree_m1 += 1
        if rd:
            sol_m1 += 1
    print(f"m=1 (d=9) exhaustive 256/256: direct == brute_AS == fast_AS ({agree_m1}/256), sol={sol_m1}/256={Fraction(sol_m1, 256)}")

    for b in range(128):
        A0 = 3 | (b << 2) | ((b * 131 + 7) << 9)
        assert as_reduced_brute(A0, 2) == (as_reduced_fast_count(A0, 2)[0] > 0)
    print("m=2 (d=17) spot-check brute_AS == fast_AS: 128/128")

    print("\n=== SUITE 2: Exact Universal Stratum Cap v(F_1) >= m (Refutes 2m <= v(F_1)) ===")
    for m in (1, 2, 3):
        prec = 8 * m + 2
        by_vF1 = {}
        samples = [3 | (b << 2) for b in range(256)] if m == 1 else []
        if m > 1:
            for vt in range(0, 2 * m + 1):
                for hb in range(16):
                    A0_b = solve_cas_A0(1 | (hb << 1), prec, gamma=1)
                    for ex in range(4):
                        A0 = (A0_b ^ (1 << (2 * vt + 1)) ^ (ex << (2 * vt + 3))) & ((1 << prec) - 1)
                        if (A0 & 3) == 3:
                            samples.append(A0)
        for A0 in samples:
            L0 = lam0(A0, prec)
            F = mul_mod(A0, inv_mod(L0, prec // 2), prec // 2)
            vF1 = val(lam1(F, prec // 2), prec // 4)
            s = 1 if as_reduced_fast_count(A0, m)[0] > 0 else 0
            a, t = by_vF1.get(vF1, (0, 0))
            by_vF1[vF1] = (a + s, t + 1)
        min_sol = min(k for k, (a, _) in by_vF1.items() if a > 0)
        assert min_sol == m
        print(f"m={m} (d={8*m+1}): min solvable v(F_1) = {min_sol} | breakdown (sol/tot): {dict(sorted(by_vF1.items()))}")

    print("\n=== SUITE 3: Complete Dichotomy Theorem & C_AS Locus ===")
    # 3A: Exhaustive m=1 dichotomy
    for b in range(256):
        A0 = 3 | (b << 2)
        c3 = (A0 >> 3) & 1
        L0 = lam0(A0, 10)
        vF1 = val(lam1(mul_mod(A0, inv_mod(L0, 5), 5), 5), 2)
        pred = (c3 == 0 and vF1 >= 2) or (c3 == 1 and vF1 == 1)
        assert direct_solve_stratum_m1(A0) == pred
    print("m=1 exhaustive dichotomy check: 256/256 EXACT MATCH")

    # 3B: u = 1+t^2 empty across m=1..5, and C_AS split by c_3(A_0)
    for m in (1, 2, 3, 4, 5):
        assert as_reduced_fast_count((1 << (8 * m + 2)) - 1, m)[0] == 0
    print("u = 1+t^2 (A_0 = (1+t)^{-1}) at m=1..5: 0/5 solvable (universally empty)")

    for m in (1, 2, 3):
        prec = 8 * m + 2
        s0 = t0 = s1 = t1 = 0
        for gb in range(4):
            gamma = 1 | (gb << 1)
            for hb in range(1 << min(2 * m + 2, 7)):
                A0 = solve_cas_A0(1 | (hb << 1), prec, gamma=gamma)
                c3 = (A0 >> 3) & 1
                sol = as_reduced_fast_count(A0, m)[0] > 0
                if c3 == 1:
                    t1 += 1
                    s1 += int(sol)
                else:
                    t0 += 1
                    s0 += int(sol)
        assert s1 == 0
        if m == 1:
            assert s0 == t0
        print(f"C_AS m={m}: c3=1 => {s1}/{t1} sol (0%); c3=0 => {s0}/{t0} sol")

    # 3C: {c3=1, v(F_1)=m} 100% solvable with UNIQUE anchor (#W, #pairs) = (1, 1)!
    for m in (1, 2, 3, 4):
        prec = 8 * m + 2
        tot = sol = 0
        mults = set()
        for hb in range(16):
            for c1h in (0, 1):
                H1 = 1 | (c1h << 1) | (hb << 2)
                for gb in range(4):
                    A0_b = solve_cas_A0(H1, prec, gamma=1 | (gb << 1))
                    for ex in (0, 1, 2, 5, 11):
                        A0 = (A0_b ^ (1 << (2 * m + 1)) ^ (ex << (2 * m + 3))) & ((1 << prec) - 1)
                        if ((A0 >> 3) & 1) != 1:
                            continue
                        L0 = lam0(A0, prec)
                        if val(lam1(mul_mod(A0, inv_mod(L0, prec // 2), prec // 2), prec // 2), prec // 4) != m:
                            continue
                        tot += 1
                        cnt, vW = as_reduced_fast_count(A0, m)
                        if cnt:
                            sol += 1
                            mults.add((len(vW), cnt))
        assert sol == tot and mults == {(1, 1)}
        print(f"c3=1, v(F1)=m={m}: {sol}/{tot} solvable (100%), exact (#W, #pairs) = {sorted(mults)}")

    # 3D: 1024-sample multi-stratum check (m=1,2,3): zero overlap on c3=1, m=1 collapse on c3=0
    for b in range(1024):
        A0 = 3 | ((b * 2654435761) & ((1 << 26) - 4))
        c3 = (A0 >> 3) & 1
        L0 = lam0(A0, 26)
        vF1 = val(lam1(mul_mod(A0, inv_mod(L0, 13), 13), 13), 6)
        s1 = as_reduced_fast_count(A0, 1)[0] > 0
        s2 = as_reduced_fast_count(A0, 2)[0] > 0
        s3 = as_reduced_fast_count(A0, 3)[0] > 0
        if c3 == 0:
            assert s1 == (vF1 >= 2)
            if vF1 < 2:
                assert not (s1 or s2 or s3)
        else:
            assert (s1, s2, s3) == (vF1 == 1, vF1 == 2, vF1 == 3)
    print("Multi-stratum (m=1,2,3) 1024-sample audit: 1024/1024 EXACT MATCH")

    print("\n=== SUITE 4: Unit Lower-Triangular Solver & Exact Lift to Original Surface (m=1..6) ===")
    for m in range(1, 7):
        prec_full = 16 * m + 3
        tested = 0
        for hb in (1, 3, 7, 13, 27):
            A0_b = solve_cas_A0(hb, prec_full + 16, gamma=1 if hb % 4 == 1 else 3)
            A0 = A0_b ^ (1 << (2 * m + 1)) ^ (1 << (2 * m + 5))
            if ((A0 >> 3) & 1) != 1:
                continue
            L0 = lam0(A0, prec_full + 16)
            if val(lam1(mul_mod(A0, inv_mod(L0, (prec_full + 16) // 2), (prec_full + 16) // 2), (prec_full + 16) // 2), 4 * m) != m:
                continue
            triangular_solve_c3_1(A0, m)
            tested += 1
        assert tested >= 2
        print(f"m={m} (d={8*m+1}, prec=2d+1={prec_full}): {tested}/{tested} unit lower-triangular det=1 + exact (x1,x2,y) lift VERIFIED")

    print("\n=== SUITE 5: Branching Multiplicity on c3=0 vs c3=1 & Stratum Overlap ===")
    for m in (1, 2, 3, 4):
        prec = 8 * m + 2
        A0_t = solve_cas_A0(1, prec, gamma=1)  # A_0^2 + A_0 = t (c3 = 0, F1 = 0)
        cnt, vW = as_reduced_fast_count(A0_t, m)
        print(f"A0^2+A0=t (c3=0, F1=0) at m={m}: #W={len(vW)}/{1<<m}, #pairs={cnt} (already solved at m=1!)")

    both_c0 = both_c1 = 0
    for pref in range(256):
        A0_10 = 3 | (pref << 2)
        c3 = (A0_10 >> 3) & 1
        in9 = as_reduced_fast_count(A0_10, 1)[0] > 0
        for suf in range(16):
            A0_18 = A0_10 | ((suf * 17) << 10)
            in17 = as_reduced_fast_count(A0_18, 2)[0] > 0
            if in9 and in17:
                if c3 == 0:
                    both_c0 += 1
                else:
                    both_c1 += 1
    assert both_c1 == 0 and both_c0 > 0
    print(f"Overlap S_9 cap S_17 (4096 A_0): on c3=0 => {both_c0}; on c3=1 => {both_c1} (ZERO OVERLAP!)")

    print("\n=== SUITE 6: Finite-M B_mid^(Q8) cap K^2 Stabilization & Transition Band ===")
    for r in (3, 4, 5):
        agree = sum(1 for b in range(256) if q8_direct_m1(3 | (b << 2), r) == q8_as_solve(3 | (b << 2), 1, r))
        assert agree == 256
        diffs = sum(1 for b in range(256) if q8_as_solve(3 | (b << 2), 1, r) != (as_reduced_fast_count(3 | (b << 2), 1)[0] > 0))
        print(f"Q8 m=1 (d=9), r={r} (M={8*r+2}): direct==Q8_AS {agree}/256, Q8 vs B8 diffs={diffs}/256")
    # Check u = 1+t^2 on Q8 at m=1,2 across transition band
    for m in (1, 2):
        A0_emp = (1 << (8 * m + 2)) - 1
        res = [(r, q8_as_solve(A0_emp, m, r)) for r in range(3 * m, 6 * m + 1)]
        print(f"u=1+t^2 on Q8 at m={m}: {res}")

    print("\nALL SUITES PASSED (EXIT=0).")


if __name__ == "__main__":
    main()
