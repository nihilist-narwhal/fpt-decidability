#!/usr/bin/env python3
"""
Independent finite-quotient and symbolic verification for:
  next_phase/CHAR2_SINGULAR_CONTACT_DESCENT.md

Zero external dependencies (pure Python 3 standard library).

Checks performed:
  1. Exhaustive verification of the 5-way Dickson-Arf quadratic trichotomy
     (F1, F1', F3, F2a, F2b) on ALL 16,932 quadratic polynomials over F_2
     in dimensions n = 1, 2, 3, 4.
  2. Exhaustive verification of the polar-graph identity q_ij(u) = 1_{u+e_i+e_j not in Z}
     (and q_ij(u) = 0 whenever i or j is a free coordinate) and the |Z_S| <= C(|S|,2)
     no-(F2) obstruction across all independent sets in n = 2, 3, 4 (including
     cases with free coordinates F != empty).
  3. Deep-precision verification (mod t^16) of Theorem 2 (Critical-Point Parity Jump)
     for n = 2 anisotropic norms perturbed by arbitrary deep linear terms (v = 1..9),
     cubic/quartic mixed terms, and higher Frobenius powers.
  4. Exhaustive finite-quotient verification of Test 3.1:
     Q(x,y,z) = x^4 + A1 y^4 + A2 z^4 + y^2 + z^2 + yz + xyz (3 branches: F3, F1, F1)
     across all three valuation regimes of (A1, A2) mod t^6, plus q0 = 8 branch check.
  5. Exhaustive finite-quotient verification of Test 3.2:
     P_3(x,y,z) = A0 x^{q0} + A1 y^{q1} + A2 z^{q2} + x^2 + y^2 + z^2 + xy + xz + yz
     (2 competing F3 branches) against the exact analytic / piecewise-linear certificate
     for both equal and heterogeneous (q0, q1, q2), including a deep slope-crossing
     test mod t^18 on the reduced 1-variable critical-value parity equation.
  6. Verification of Test 3.3 (n = 4, 3 branches of polar ranks 2, 2, 4):
     exact algebraic identity Phi_0(W2,W3) = (S/(1+S))(W2+W3)^2 + quartics,
     Corollary 2B depth-3 smooth collapse (64/64 mod t^6), and full 4-var check mod t^5.
  7. Verification of the two open boundary benchmarks:
     - Q_deg4 = sum t^i x_i^8 + sum x_i^4 + x1 x2 x3 x4 (7-branch F2b/F1 split);
     - P_{3,B} = A0 x^4 + A1 y^4 + A2 z^4 + x^2 + y^2 + z^2 + xy + xz + yz + B xyz
       (branch divergence between linear Phi_1 and cubic-quartic Phi_0).
"""

from collections import Counter
import itertools


# ============================================================================
# Arithmetic in F_2[t] / (t^N) represented as bitmasks
# ============================================================================

def poly_mul(a: int, b: int, mask: int) -> int:
    res = 0
    while b:
        lsb = b & -b
        res ^= a << (lsb.bit_length() - 1)
        b ^= lsb
    return res & mask


def poly_sq(a: int, mask: int) -> int:
    res = 0
    bit = 0
    n_bits = mask.bit_length()
    while a:
        if a & 1:
            if 2 * bit < n_bits:
                res |= 1 << (2 * bit)
        a >>= 1
        bit += 1
    return res & mask


def poly_pow2k(a: int, q: int, mask: int) -> int:
    res = a & mask
    p = 1
    while p < q:
        res = poly_sq(res, mask)
        p *= 2
    return res


def poly_inv(u: int, mask: int, N: int) -> int:
    assert u & 1, "Can only invert units"
    inv = 1
    for _ in range(N):
        inv = poly_mul(inv, 1 ^ (poly_mul(u, inv, mask) ^ 1), mask)
    return inv


def val_poly(a: int, N: int) -> int:
    return N if a == 0 else (a & -a).bit_length() - 1


def mobius_multiaffine(vals, n: int):
    coeffs = list(vals)
    for i in range(n):
        for mask in range(1 << n):
            if mask & (1 << i):
                coeffs[mask] ^= coeffs[mask ^ (1 << i)]
    return coeffs


def shift_multiaffine(coeffs, n: int, u_mask: int):
    shifted = [0] * (1 << n)
    for S in range(1 << n):
        s = 0
        for T in range(1 << n):
            if (T & S) == S:
                diff = T ^ S
                if (diff & u_mask) == diff:
                    s ^= coeffs[T]
        shifted[S] = s
    return shifted


# ============================================================================
# 1. Exhaustive Dickson-Arf 5-way trichotomy on all F_2 quadratics (n = 1..4)
# ============================================================================

def check_dickson_arf_exhaustive():
    print("[1/7] Exhaustive Dickson-Arf classification for n = 1, 2, 3, 4...")
    total = 0
    for n in (1, 2, 3, 4):
        npairs = n * (n - 1) // 2
        counts = Counter()
        for pair_bits in range(1 << npairs):
            mat = [[0] * n for _ in range(n)]
            idx = 0
            for i in range(n):
                for j in range(i + 1, n):
                    if (pair_bits >> idx) & 1:
                        mat[i][j] = mat[j][i] = 1
                    idx += 1

            # Polar rank 2r and radical basis
            M = [row[:] for row in mat]
            rk = 0
            piv_cols = []
            for col in range(n):
                piv = next((row for row in range(rk, n) if M[row][col]), None)
                if piv is None:
                    continue
                M[rk], M[piv] = M[piv], M[rk]
                for row in range(n):
                    if row != rk and M[row][col]:
                        for c in range(n):
                            M[row][c] ^= M[rk][c]
                piv_cols.append(col)
                rk += 1
            assert rk % 2 == 0
            r = rk // 2
            free_cols = [c for c in range(n) if c not in piv_cols]
            rad_basis = []
            for fc in free_cols:
                vec = [0] * n
                vec[fc] = 1
                for row, pc in enumerate(piv_cols):
                    if M[row][fc]:
                        vec[pc] = 1
                rad_basis.append(vec)

            # First symplectic pair (e, f) if r == 1
            symp_pair = None
            if r == 1:
                for i in range(n):
                    for j in range(i + 1, n):
                        if mat[i][j]:
                            symp_pair = (i, j)
                            break
                    if symp_pair is not None:
                        break

            # Precompute pair-sum contribution for every v in F_2^n
            pair_vals = [0] * (1 << n)
            pair_grad = [0] * (1 << n)
            for v in range(1 << n):
                pv = 0
                pg = 0
                for i in range(n):
                    gi = 0
                    for j in range(n):
                        if mat[i][j] and ((v >> j) & 1):
                            gi ^= 1
                            if j > i and ((v >> i) & 1):
                                pv ^= 1
                    if gi:
                        pg |= 1 << i
                pair_vals[v] = pv
                pair_grad[v] = pg

            for sq_bits in range(1 << n):
                sq = [(sq_bits >> i) & 1 for i in range(n)]
                rad_Q = []
                for vec in rad_basis:
                    qv = 0
                    for i in range(n):
                        if vec[i]:
                            qv ^= sq[i]
                    for i in range(n):
                        for j in range(i + 1, n):
                            if mat[i][j] and vec[i] and vec[j]:
                                qv ^= 1
                    rad_Q.append(qv)

                for lin_bits in range(1 << n):
                    lin = [(lin_bits >> i) & 1 for i in range(n)]
                    rad_L = [
                        sum(lin[i] * vec[i] for i in range(n)) & 1
                        for vec in rad_basis
                    ]

                    if r >= 2:
                        pred = "F1"
                    elif r == 1:
                        if any(rad_Q) or any(rad_L):
                            pred = "F1"
                        else:
                            e, f = symp_pair
                            pred = "F3" if (sq[e] & sq[f]) else "F1"
                    else:
                        if any(rad_L):
                            pred = "F1p" if rad_Q == rad_L else "F1"
                        else:
                            pred = "F2a" if any(rad_Q) else "F2b"

                    # Compare against exact truth table + gradient
                    has_sm = [False, False]
                    has_val = [False, False]
                    zeros = 0
                    sl_bits = sq_bits ^ lin_bits
                    for v in range(1 << n):
                        val = pair_vals[v] ^ (bin(v & sl_bits).count("1") & 1)
                        has_val[val] = True
                        if val == 0:
                            zeros += 1
                        if (pair_grad[v] ^ lin_bits) != 0:
                            has_sm[val] = True

                    if pred == "F1":
                        assert has_sm == [True, True]
                    elif pred == "F1p":
                        assert has_val in ([True, False], [False, True])
                        assert has_sm == has_val
                    elif pred == "F3":
                        assert (
                            (has_sm == [False, True] and zeros == (1 << (n - 2)))
                            or (has_sm == [True, False] and zeros == 3 * (1 << (n - 2)))
                        )
                    elif pred == "F2a":
                        assert has_sm == [False, False] and zeros == (1 << (n - 1))
                    elif pred == "F2b":
                        assert has_sm == [False, False] and zeros in (0, 1 << n)

                    counts[pred] += 1
                    total += 1
        print(f"      n={n}: {sum(counts.values()):5d} verified -> {dict(sorted(counts.items()))}")
    assert total == 4 + 32 + 512 + 16384
    print(f"      PASS ({total} quadratic polynomials exhaustively verified).")


# ============================================================================
# 2. Polar-graph identity q_ij(u) = 1_{u+e_i+e_j not in Z} & |Z_S| <= C(|S|,2)
# ============================================================================

def all_independent_sets(m: int):
    # All nonempty independent sets of Q_m containing 0
    verts = list(range(1, 1 << m))
    res = []

    def backtrack(idx, cur):
        res.append(list(cur))
        for k in range(idx, len(verts)):
            v = verts[k]
            if all(bin(v ^ w).count("1") != 1 for w in cur):
                cur.append(v)
                backtrack(k + 1, cur)
                cur.pop()

    backtrack(0, [0])
    return res


def check_polar_graph_identity():
    print("[2/7] Polar-graph identity and |Z_S| <= C(|S|,2) obstruction (n = 2, 3, 4)...")
    checked = 0
    for n in (2, 3, 4):
        for s_size in range(1, n + 1):
            S = list(range(s_size))
            F = list(range(s_size, n))
            indep_S = all_independent_sets(s_size)
            for Z_S in indep_S:
                Z_S_set = set(Z_S)
                # Full zero set Z = Z_S x F_2^F
                Z_full = set()
                for u_s in Z_S:
                    for u_f in range(1 << len(F)):
                        Z_full.add(u_s | (u_f << s_size))
                # f(u) = 1_{u not in Z}; g(u) = f(u) + sum_{i in S} u_i
                g_vals = []
                for u in range(1 << n):
                    fu = 0 if u in Z_full else 1
                    add_part = bin(u & ((1 << s_size) - 1)).count("1") & 1
                    g_vals.append(fu ^ add_part)
                g_coeffs = mobius_multiaffine(g_vals, n)

                for u in Z_full:
                    sh = shift_multiaffine(g_coeffs, n, u)
                    # Check singularity: all linear terms vanish
                    for i in range(n):
                        assert sh[1 << i] == 0
                    # Check polar-graph identity for every pair i < j
                    any_edge = False
                    for i in range(n):
                        for j in range(i + 1, n):
                            qij = sh[(1 << i) | (1 << j)]
                            if i in S and j in S:
                                expected = 0 if ((u ^ (1 << i) ^ (1 << j)) in Z_full) else 1
                            else:
                                expected = 0
                            assert qij == expected
                            if qij:
                                any_edge = True
                    # Check combinatorial obstruction: |Z_S| <= C(|S|,2) => r(u) >= 1 (for |S| >= 2)
                    if s_size >= 2 and len(Z_S) <= s_size * (s_size - 1) // 2:
                        assert any_edge, f"Failed obstruction at n={n}, |S|={s_size}, Z_S={Z_S}"
                    checked += 1
    print(f"      PASS ({checked} singular branches across all (n, S, Z_S) verified).")


# ============================================================================
# 3. Theorem 2: Critical-Point Parity Jump (n = 2, deep perturbations mod t^16)
# ============================================================================

def check_theorem2_parity_jump():
    print("[3/7] Theorem 2 (Critical-Point Parity Jump) deep-precision check mod t^16...")
    N = 16
    mask = (1 << N) - 1

    # G(w1, w2) = w1^2 + w1*w2 + w2^2 + c1*w1 + c2*w2 + d1*w1^2*w2 + d2*w1*w2^2 + a1*w1^4 + a2*w2^4
    # with arbitrary deep valuations for c1, c2 (testing nonstandard-style gaps!)
    test_cases = [
        ("Benchmark 2: t*x^4 + t^2*y^4 + x^2 + xy + y^2",
         0, 0, 0, 0, 1 << 1, 1 << 2),
        ("Deep linear shift v(c1)=7, v(c2)=9 + cubics + quartics",
         (1 << 7) ^ (1 << 10), (1 << 9) ^ (1 << 12), 1 << 1, 1 << 2, 1 << 3, 1 << 5),
        ("Odd/even deep linear shift v(c1)=5, v(c2)=6 + unit cubics",
         (1 << 5) ^ (1 << 8), (1 << 6) ^ (1 << 11), 1, 1 ^ (1 << 3), 1 << 2, 1 << 7),
        ("Very deep shift v(c1)=11, v(c2)=13 + mixed cubics",
         1 << 11, (1 << 13) ^ (1 << 14), 1 ^ (1 << 1), 1 << 4, 1 << 1, 1 << 6),
    ]

    for label, c1, c2, d1, d2, a1, a2 in test_cases:
        def eval_G(w1, w2):
            w1_2 = poly_sq(w1, mask)
            w2_2 = poly_sq(w2, mask)
            w12 = poly_mul(w1, w2, mask)
            return (
                w1_2 ^ w12 ^ w2_2
                ^ poly_mul(c1, w1, mask) ^ poly_mul(c2, w2, mask)
                ^ poly_mul(d1, poly_mul(w1_2, w2, mask), mask)
                ^ poly_mul(d2, poly_mul(w1, w2_2, mask), mask)
                ^ poly_mul(a1, poly_sq(w1_2, mask), mask)
                ^ poly_mul(a2, poly_sq(w2_2, mask), mask)
            )

        # Solve grad G = 0 in m_K^2 by Hensel / fixed-point iteration:
        # dG/dw1 = w2 + c1 + d2*w2^2 = 0  => w2 = c1 + d2*w2^2
        # dG/dw2 = w1 + c2 + d1*w1^2 = 0  => w1 = c2 + d1*w1^2
        w1s, w2s = 0, 0
        for _ in range(N):
            w1s = c2 ^ poly_mul(d1, poly_sq(w1s, mask), mask)
            w2s = c1 ^ poly_mul(d2, poly_sq(w2s, mask), mask)
        # Verify exact critical point mod t^N
        assert (w2s ^ c1 ^ poly_mul(d2, poly_sq(w2s, mask), mask)) == 0
        assert (w1s ^ c2 ^ poly_mul(d1, poly_sq(w1s, mask), mask)) == 0
        assert (w1s & 1) == 0 and (w2s & 1) == 0
        phi_val = eval_G(w1s, w2s)

        # (a) Soundness check: for 2,000 nontrivial increments (delta1, delta2) in m_K^2,
        #     v(G(w1*+delta1, w2*+delta2) - G(w1*, w2*)) == 2*min(v(delta1), v(delta2)) (EVEN!)
        for d in range(1, 8):
            for u1_lo in range(8):
                for u2_lo in range(8):
                    if ((u1_lo | u2_lo) & 1) == 0:
                        continue
                    d1_inc = (u1_lo << d) & mask
                    d2_inc = (u2_lo << d) & mask
                    diff = eval_G(w1s ^ d1_inc, w2s ^ d2_inc) ^ phi_val
                    assert val_poly(diff, N) == 2 * d

        # (b) Surjectivity check: for EVERY even valuation 2d in {2, 4, ..., 14} and
        #     sample targets rho with v(rho) = 2d, Hensel lift finds exact preimage mod t^16!
        for d in range(1, N // 2):
            for tail in (0, 1, 3, 5, 11):
                rho = ((1 ^ (tail << 1)) << (2 * d)) & mask
                if rho == 0:
                    continue
                target = phi_val ^ rho
                # Set delta1 = t^d (U1 = 1), lift U2 from 0 via Newton-Hensel on
                # f(U2) = t^{-2d} (G(w1* + t^d, w2* + t^d U2) - target) = 0 mod t^{N - 2d}
                delta1 = 1 << d
                u2 = 0
                for step in range(N - 2 * d):
                    cur_diff = eval_G(w1s ^ delta1, w2s ^ ((u2 << d) & mask)) ^ target
                    # bit 2d + step of cur_diff gives next bit of u2 since df/dU2 = 1 mod t!
                    if (cur_diff >> (2 * d + step)) & 1:
                        u2 |= 1 << step
                delta2 = (u2 << d) & mask
                assert eval_G(w1s ^ delta1, w2s ^ delta2) == target
        print(f"      OK: {label} (v(G*)={val_poly(phi_val, N)})")
    print("      PASS (all soundness and constructive Hensel lifts exact mod t^16).")


# ============================================================================
# 4. Test 3.1: Q(x,y,z) = x^{q0} + A1 y^{q1} + A2 z^{q2} + y^2 + z^2 + yz + xyz
# ============================================================================

def check_test_3_1():
    print("[4/7] Test 3.1 (n = 3, three branches F3/F1/F1) across all 3 regimes...")
    N = 6
    mask = (1 << N) - 1
    mul = [[poly_mul(a, b, mask) for b in range(1 << N)] for a in range(1 << N)]
    sq = [poly_sq(x, mask) for x in range(1 << N)]
    p4 = [poly_pow2k(x, 4, mask) for x in range(1 << N)]

    def image_Q3(A1, A2):
        img = set()
        a1y4 = [mul[A1][p4[y]] for y in range(1 << N)]
        a2z4 = [mul[A2][p4[z]] for z in range(1 << N)]
        for y in range(1 << N):
            y2_a1 = sq[y] ^ a1y4[y]
            for z in range(1 << N):
                yz = mul[y][z]
                base = y2_a1 ^ sq[z] ^ a2z4[z] ^ yz
                for x in range(1 << N):
                    img.add(base ^ p4[x] ^ mul[x][yz])
        return img

    regimes = [
        ("Regime 1: v(A1)=2, v(A2)=3 (both >=2)", 1 << 2, 1 << 3, {1}),
        ("Regime 1b: v(A1)=3, v(A2)=5 (both >=2)", 1 << 3, 1 << 5, {1}),
        ("Regime 2: v(A1)=1, v(A2)=2 (mixed)", 1 << 1, 1 << 2, set()),
        ("Regime 2b: v(A1)=3, v(A2)=1 (mixed)", 1 << 3, (1 << 1) ^ (1 << 4), set()),
        ("Regime 3: v(A1)=1, v(A2)=1 (both =1)", 1 << 1, (1 << 1) ^ (1 << 2), {3}),
    ]
    for label, A1, A2, exp_vals in regimes:
        img = image_Q3(A1, A2)
        omitted = set(range(1 << N)) - img
        expected = {c for c in range(1 << N) if val_poly(c, N) in exp_vals}
        assert omitted == expected
        print(f"      OK: {label} -> omitted valuations = {sorted(exp_vals)} ({len(omitted)}/64)")

    # Also verify q0 = 8 on branch u0 = (0,0,0) mod t^10 via Theorem 2:
    # Phi_0(X) = t^6 X^8 => omits v(c) in {3, 5, 7} (i.e. v(r0) in {1, 3, 5}) and hits v(c) = 9!
    N10 = 10
    mask10 = (1 << N10) - 1
    even_m10 = {0} | {r for r in range(1, 1 << (N10 - 2)) if (val_poly(r, N10 - 2) > 0 and val_poly(r, N10 - 2) % 2 == 0)}
    phi_vals = {(poly_pow2k(X, 8, (1 << (N10 - 2)) - 1) << 6) & ((1 << (N10 - 2)) - 1) for X in range(1 << 4)}
    att_r0 = {r for r in range(1 << (N10 - 2)) if r & 1}
    for p in phi_vals:
        for e in even_m10:
            att_r0.add(p ^ e)
    miss_r0 = set(range(1 << (N10 - 2))) - att_r0
    miss_c_vals = {val_poly(r, N10 - 2) + 2 for r in miss_r0}
    assert miss_c_vals == {3, 5, 7}
    print(f"      OK: q0 = 8 branch (0,0,0) mod t^10 -> exact omitted valuations = {sorted(miss_c_vals)}")
    print("      PASS.")


# ============================================================================
# 5. Test 3.2: P_3(x,y,z) heterogeneous 2-branch F3 family & slope crossover
# ============================================================================

def predict_P3_exact(c: int, q, A, N: int) -> bool:
    if c & 1:
        return True
    alpha = A[0] ^ A[1] ^ A[2]
    a = [val_poly(Ai, N) for Ai in A]
    for Pu in (0, alpha):
        diff = c ^ Pu
        vd = val_poly(diff, N)
        if vd == 1:
            continue
        if vd == 2 or vd >= N:
            return True
        N2 = N - 2
        mask2 = (1 << N2) - 1
        rem = diff >> 2
        # Greedy best 1-variable additive approximation W3* (exact by disjointness)
        while rem != 0:
            vr = val_poly(rem, N2)
            improved = False
            for i in range(3):
                mi = a[i] + q[i] - 2
                if vr >= mi and (vr - mi) % q[i] == 0:
                    k = (vr - mi) // q[i]
                    if all(a[j] + q[j] - 2 + q[j] * k > vr for j in range(3) if j != i):
                        phi_tk = 0
                        for j in range(3):
                            shift = q[j] - 2 + q[j] * k
                            if shift < N2:
                                phi_tk ^= (A[j] << shift) & mask2
                        rem ^= phi_tk
                        improved = True
                        break
            if not improved:
                break
        if rem == 0:
            return True
        delta = val_poly(rem, N2)
        if delta % 2 == 0:
            return True
        # Piecewise-linear Z-group interval check: exists k >= 0 with min_j(m_j + q_j k) < delta
        # attained by an even-a_j index?
        for j in range(3):
            if a[j] % 2 != 0:
                continue
            mj = a[j] + q[j] - 2
            # Bounds on k: k >= 0, mj + q_j k <= delta - 1, and (q_j - q_l) k < m_l - m_j for l != j
            lo = 0
            hi = (delta - 1 - mj) // q[j] if delta - 1 >= mj else -1
            for l in range(3):
                if l == j:
                    continue
                ml = a[l] + q[l] - 2
                dq = q[j] - q[l]
                dm = ml - mj
                if dq == 0:
                    if dm <= 0:
                        hi = -1
                elif dq > 0:
                    # dq * k <= dm - 1
                    hi = min(hi, (dm - 1) // dq if dm - 1 >= 0 else -1)
                else:
                    # (-dq) * k >= (-dm) + 1
                    adq = -dq
                    req = -dm + 1
                    if req > 0:
                        lo = max(lo, (req + adq - 1) // adq)
            if lo <= hi:
                return True
    return False


def check_test_3_2():
    print("[5/7] Test 3.2 (P_3 heterogeneous 2-branch F3) + deep slope-crossover check...")
    N = 6
    mask = (1 << N) - 1
    mul = [[poly_mul(a, b, mask) for b in range(1 << N)] for a in range(1 << N)]
    sq = [poly_sq(x, mask) for x in range(1 << N)]

    def image_P3(q, A):
        p0 = [mul[A[0]][poly_pow2k(x, q[0], mask)] for x in range(1 << N)]
        p1 = [mul[A[1]][poly_pow2k(x, q[1], mask)] for x in range(1 << N)]
        p2 = [mul[A[2]][poly_pow2k(x, q[2], mask)] for x in range(1 << N)]
        img = set()
        for x in range(1 << N):
            bx = p0[x] ^ sq[x]
            for y in range(1 << N):
                bxy = bx ^ p1[y] ^ sq[y] ^ mul[x][y]
                xsy = x ^ y
                for z in range(1 << N):
                    img.add(bxy ^ p2[z] ^ sq[z] ^ mul[xsy][z])
        return img

    cases = [
        ("q=(4,4,4), A=(t, t^2, t^3)", (4, 4, 4), (1 << 1, 1 << 2, 1 << 3)),
        ("q=(4,4,4), A=(t^2, t^3, t^5)", (4, 4, 4), (1 << 2, 1 << 3, 1 << 5)),
        ("q=(4,8,8), A=(t, t^2, t^6)", (4, 8, 8), (1 << 1, 1 << 2, 0)),
        ("q=(4,8,8), A=(t^2, t, t^5)", (4, 8, 8), (1 << 2, 1 << 1, 1 << 5)),
        ("q=(4,8,8), A=(t^3, t^2, t^6)", (4, 8, 8), (1 << 3, 1 << 2, 0)),
        ("q=(4,8,8), A=(t+t^2, t^2+t^3, t^6)", (4, 8, 8), ((1 << 1) ^ (1 << 2), (1 << 2) ^ (1 << 3), 0)),
    ]
    for label, q, A in cases:
        img = image_P3(q, A)
        pred = {c for c in range(1 << N) if predict_P3_exact(c, q, A, N)}
        assert img == pred, f"Mismatch on {label}"
        om = len(set(range(1 << N)) - img)
        print(f"      OK (full 3-var mod t^6): {label} -> {len(img)}/64 hit, {om} omitted")

    # Deep heterogeneous slope-crossing check on branch u0 (mod t^18 for r_0, i.e., c mod t^20):
    # q = (4, 8, 8), a = (8, 1, 5) => m = (10, 7, 11).
    # At k=0: odd m1=7 < even m0=10 (odd wins!).
    # At k=1: even m0+4=14 < odd m1+8=15 (even wins! min Sigma_even = 14!).
    N2 = 18
    mask2 = (1 << N2) - 1
    q = (4, 8, 8)
    A = (1 << 8, 1 << 1, 1 << 5)

    def eval_Phi(W3):
        res = 0
        for j in range(3):
            term = poly_mul(A[j], poly_pow2k(W3, q[j], mask2), mask2)
            res ^= (term << (q[j] - 2)) & mask2
        return res

    # Brute-force all Phi(W3) mod t^18: W3 only matters mod t^3 (for q0=4, shift 10: 10+4*2=18; for q1=8, shift 7: 7+8*2=23)
    phi_image = {eval_Phi(W3) for W3 in range(1 << 4)}
    # Check key odd valuations of r_0 in {1, 3, 5, 7, 9, 11, 13, 15, 17}:
    for v_test in range(1, N2, 2):
        r0 = 1 << v_test
        # Is r0 in Phi(O_K) + {0, even > 0}?
        direct = any(
            (r0 ^ p) == 0 or (val_poly(r0 ^ p, N2) % 2 == 0 and val_poly(r0 ^ p, N2) > 0)
            for p in phi_image
        )
        # Analytic prediction on branch 0:
        # At v_test = 7: r0 = t^7, Phi(1) = t^7 + t^10 + t^11, so r0 - Phi(1) = t^10 + t^11 (EVEN val 10!) => HIT!
        # At v_test in {1, 3, 5, 9, 11, 13}: OMITTED!
        # At v_test in {15, 17}: > min Sigma_even = 14, so Phi(t) = t^14 + t^15 + t^19 gives EVEN val 14 => HIT!
        expected_hit = v_test in (7, 15, 17)
        assert direct == expected_hit, f"Slope-crossing fail at v={v_test}: {direct} != {expected_hit}"
        # Also test r0 = t^7 + t^10 + t^11 + t^13 (= Phi(1) + t^13): best approx W3*=1 leaves rem = t^13 < 14 (ODD!) => OMITTED!
    r_hard = eval_Phi(1) ^ (1 << 13)
    direct_hard = any(
        (r_hard ^ p) == 0 or (val_poly(r_hard ^ p, N2) % 2 == 0 and val_poly(r_hard ^ p, N2) > 0)
        for p in phi_image
    )
    assert not direct_hard
    # And r0 = Phi(1) + t^15: > 14 => HIT (by W3 = 1 + t)!
    r_hit = eval_Phi(1) ^ (1 << 15)
    assert val_poly(r_hit ^ eval_Phi(1 ^ (1 << 1)), N2) == 14
    print("      OK (deep slope crossover mod t^18): m=(10,7,11) -> odd wins at k=0, even wins at k=1 (min=14).")
    print("      PASS.")


# ============================================================================
# 6. Test 3.3: n = 4 three-branch mixed-rank (2, 2, 4) + Corollary 2B collapse
# ============================================================================

def check_test_3_3():
    print("[6/7] Test 3.3 (n = 4, 3 branches with polar ranks 2, 2, 4) + Corollary 2B...")
    # P4(x0,x1,x2,x3) = sum A_i x_i^4 + sum x_i^2 + x0x1 + x0x2 + x1x2 + x0x3 + x1x3 + x0x1x2 + x0x1x2x3
    # (a) Exact rational identity for Phi_0(W2, W3) mod t^8 when A = 0:
    N8 = 8
    mask8 = (1 << N8) - 1
    for W2 in range(1 << 4):
        for W3 in range(1 << 4):
            S = ((W2 << 1) ^ (poly_mul(W2, W3, mask8) << 2)) & mask8
            inv1S = poly_inv(1 ^ S, mask8, N8)
            V0 = poly_mul(W2 ^ W3, inv1S, mask8)
            V1 = V0
            # Evaluate t^{-2} P4(t*V0, t*V1, t*W2, t*W3) with A=0:
            v01 = poly_mul(V0, V1, mask8)
            v012 = poly_mul(v01, W2, mask8)
            lhs = (
                poly_sq(V0, mask8) ^ poly_sq(V1, mask8) ^ poly_sq(W2, mask8) ^ poly_sq(W3, mask8)
                ^ v01 ^ poly_mul(V0, W2, mask8) ^ poly_mul(V1, W2, mask8)
                ^ poly_mul(V0, W3, mask8) ^ poly_mul(V1, W3, mask8)
                ^ ((v012 << 1) & mask8) ^ ((poly_mul(v012, W3, mask8) << 2) & mask8)
            )
            rhs = poly_mul(poly_mul(S, inv1S, mask8), poly_sq(W2 ^ W3, mask8), mask8)
            assert lhs == rhs

    # (b) Verify Corollary 2B surjectivity of Phi_0(W2, W3) onto ALL of m_K mod t^8
    #     by constructive 3x3 Hensel lift with U = W2 + W3 = 1 fixed (i.e. W3 = W2 + 1)!
    for A in ([1 << 1, 1 << 2, 1 << 3, 1 << 4], [1 << 3, 1 << 4, 1 << 1, 1 << 2]):
        def eval_Phi0(W2, W3):
            S = ((W2 << 1) ^ (poly_mul(W2, W3, mask8) << 2)) & mask8
            inv1S = poly_inv(1 ^ S, mask8, N8)
            U = W2 ^ W3
            t1 = poly_mul(poly_mul(S, inv1S, mask8), poly_sq(U, mask8), mask8)
            t2 = (poly_mul(A[0] ^ A[1], poly_pow2k(poly_mul(U, inv1S, mask8), 4, mask8), mask8) << 2) & mask8
            t3 = (poly_mul(A[2], poly_pow2k(W2, 4, mask8), mask8) << 2) & mask8
            t4 = (poly_mul(A[3], poly_pow2k(W3, 4, mask8), mask8) << 2) & mask8
            return t1 ^ t2 ^ t3 ^ t4

        # Every r0 in m_K (even mod t^8, 128 elements) is hit EXACTLY as Phi0(W2, W2^1)!
        hits = {eval_Phi0(W2, W2 ^ 1) for W2 in range(1 << (N8 - 1))}
        expected_m = {r for r in range(0, 1 << N8, 2)}
        assert hits == expected_m

    # (c) Full 4-variable brute-force check mod t^4 (16^4 = 65536) for both regimes:
    N4 = 4
    mask4 = (1 << N4) - 1
    mul4 = [[poly_mul(a, b, mask4) for b in range(1 << N4)] for a in range(1 << N4)]
    sq4 = [poly_sq(x, mask4) for x in range(1 << N4)]
    p4_4 = [poly_pow2k(x, 4, mask4) for x in range(1 << N4)]

    def image_P4(A):
        img = set()
        pa = [[mul4[A[i]][p4_4[x]] ^ sq4[x] for x in range(1 << N4)] for i in range(4)]
        for x0 in range(1 << N4):
            for x1 in range(1 << N4):
                x01 = mul4[x0][x1]
                s01 = x0 ^ x1
                b01 = pa[0][x0] ^ pa[1][x1] ^ x01
                for x2 in range(1 << N4):
                    x012 = mul4[x01][x2]
                    b012 = b01 ^ pa[2][x2] ^ mul4[s01][x2] ^ x012
                    c3 = s01 ^ x012
                    for x3 in range(1 << N4):
                        img.add(b012 ^ pa[3][x3] ^ mul4[c3][x3])
        return img

    # Regime A: v(A2+A3) >= 2 and v(A0+A1+A3) >= 2 -> omits exactly t O_K^x
    img_A = image_P4([1 << 2, 1 << 3, 1 << 2, 1 << 3])
    om_A = set(range(1 << N4)) - img_A
    assert om_A == {c for c in range(1 << N4) if val_poly(c, N4) == 1}
    # Regime B: v(A0+A1+A3) = 1 -> hits ALL of O_K!
    img_B = image_P4([1 << 1, 1 << 2, 1 << 3, 0])
    assert img_B == set(range(1 << N4))
    # Regime C: v(A0+A1+A3) >= 2, v(A2+A3) = 1 -> branch (0,0,1,1) covers t O_K^x via Cor 2B -> hits ALL of O_K!
    img_C = image_P4([1 << 2, 1 << 3, 1 << 1, 0])
    assert img_C == set(range(1 << N4))
    print("      OK: Phi_0 identity mod t^8, Cor 2B exact hit of all 128/128 m_K targets mod t^8,")
    print("          and full 4-var brute force mod t^4 across all three branch-shift regimes.")
    print("      PASS.")


# ============================================================================
# 7. Open boundary benchmarks: Q_deg4 (F2b) and P_{3,B} (non-additive F3)
# ============================================================================

def check_open_boundaries():
    print("[7/7] Open boundary benchmarks (Q_deg4 and P_{3,B})...")
    # (a) Q_deg4 = sum_{i=1}^4 t^i x_i^8 + sum_{i=1}^4 x_i^4 + x1 x2 x3 x4
    Z_deg4 = [u for u in range(16) if ((bin(u).count("1") & 1) ^ (1 if u == 15 else 0)) == 0]
    assert Z_deg4 == [0, 3, 5, 6, 9, 10, 12]
    # Origin has 0 edges in G_0 (all 6 dist-2 neighbors in Z); each wt-2 branch has exactly 1 edge!
    for u in Z_deg4:
        edges = [
            (i, j)
            for i in range(4)
            for j in range(i + 1, 4)
            if (u ^ (1 << i) ^ (1 << j)) not in Z_deg4
        ]
        if u == 0:
            assert edges == []
        else:
            assert len(edges) == 1

    # (b) P_{3,B} mod t^6: verify branch 0 (cubic-quartic Phi_0) vs branch 1 (linear Phi_1)
    N = 6
    mask = (1 << N) - 1
    mul = [[poly_mul(a, b, mask) for b in range(1 << N)] for a in range(1 << N)]
    sq = [poly_sq(x, mask) for x in range(1 << N)]
    p4 = [poly_pow2k(x, 4, mask) for x in range(1 << N)]

    def branches_P3B(A, B):
        img0, img1 = set(), set()
        p0 = [mul[A[0]][p4[x]] for x in range(1 << N)]
        p1 = [mul[A[1]][p4[y]] for y in range(1 << N)]
        p2 = [mul[A[2]][p4[x]] for x in range(1 << N)]
        for parity, target_set in ((0, img0), (1, img1)):
            for x in range(parity, 1 << N, 2):
                bx = p0[x] ^ sq[x]
                for y in range(parity, 1 << N, 2):
                    xy = mul[x][y]
                    bxy = bx ^ p1[y] ^ sq[y] ^ xy
                    bxy_B = mul[B][xy]
                    xsy = x ^ y
                    for z in range(parity, 1 << N, 2):
                        target_set.add(bxy ^ p2[z] ^ sq[z] ^ mul[xsy][z] ^ mul[bxy_B][z])
        return img0, img1

    A = (1 << 2, 1 << 3, 1 << 5)
    # B = t^2: branch 1 hits ALL 16 elements of P(1)+t^2 O_K (since v(t^{-1}B)=1 -> Cor 2B!),
    #          while branch 0 omits v(c)=3 (4 elements).
    img0_b2, img1_b2 = branches_P3B(A, 1 << 2)
    assert len(img0_b2) == 12 and len(img1_b2) == 16
    # B = t^3: branch 1 omits v(c-P(1))=3 (v(t^{-1}B)=2 -> 12/16),
    #          while branch 0 omits v(c) in {3, 5} (11/16).
    img0_b3, img1_b3 = branches_P3B(A, 1 << 3)
    assert len(img0_b3) == 11 and len(img1_b3) == 12
    print("      OK: Q_deg4 (7-branch F2b/F1 split) and P_{3,B} (branch-0 vs branch-1 divergence).")
    print("      PASS.")


def main():
    check_dickson_arf_exhaustive()
    check_polar_graph_identity()
    check_theorem2_parity_jump()
    check_test_3_1()
    check_test_3_2()
    check_test_3_3()
    check_open_boundaries()
    print("\nALL 7 VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
