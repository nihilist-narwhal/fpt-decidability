#!/usr/bin/env python3
"""
Exact zero-float verification suite for Swarm Run 10:
Complexity & Algebraic Structure of Fixed-Size Polynomial Systems
POLY-SYS_{r,D}(F_p[t]/(t^N)) (Unary N) vs Z/p^N Z and F_p[t]/(M(t)).

Strictly pure Python int / Fraction; zero floating-point arithmetic.
Run with: python3 -u -W error /tmp/opencode/swarm_run10/local_ring_polysys_complexity.py
"""

from fractions import Fraction
import random

# ============================================================
# Core exact F_p[t]/(t^N) polynomial arithmetic (pure int)
# ============================================================

def poly_trim(a, p):
    a = [c % p for c in a]
    while a and a[-1] == 0:
        a.pop()
    return a

def poly_add(a, b, p, N):
    res = [0] * N
    for i in range(N):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        res[i] = (va + vb) % p
    return res

def poly_sub(a, b, p, N):
    res = [0] * N
    for i in range(N):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        res[i] = (va - vb) % p
    return res

def poly_mul(a, b, p, N):
    res = [0] * N
    la = min(len(a), N)
    lb = min(len(b), N)
    for i in range(la):
        ai = a[i] % p
        if ai == 0:
            continue
        lim = min(lb, N - i)
        for j in range(lim):
            res[i + j] = (res[i + j] + ai * b[j]) % p
    return res

def poly_pow(a, e, p, N):
    res = [1] + [0] * (N - 1)
    base = [a[i] % p if i < len(a) else 0 for i in range(N)]
    while e > 0:
        if e & 1:
            res = poly_mul(res, base, p, N)
        base = poly_mul(base, base, p, N)
        e >>= 1
    return res

def poly_shift(a, k, p, N):
    res = [0] * N
    for i in range(N - k):
        if i < len(a):
            res[i + k] = a[i] % p
    return res

def poly_val(a, p, N):
    for i in range(N):
        if i < len(a) and (a[i] % p) != 0:
            return i
    return N

def poly_inv(a, p, N):
    assert a[0] % p != 0
    inv0 = pow(a[0] % p, p - 2, p)
    res = [0] * N
    res[0] = inv0
    for k in range(1, N):
        s = 0
        for i in range(1, k + 1):
            ai = a[i] if i < len(a) else 0
            s = (s + ai * res[k - i]) % p
        res[k] = (-s * inv0) % p
    return res

def int_to_poly(val, p, N):
    res = [0] * N
    for i in range(N):
        res[i] = val % p
        val //= p
    return res

def poly_to_int(a, p, N):
    val = 0
    for i in range(N - 1, -1, -1):
        val = val * p + (a[i] % p if i < len(a) else 0)
    return val

def hamming_weight(a, p, N):
    return sum(1 for i in range(N) if i < len(a) and (a[i] % p) != 0)

# ============================================================
# Suite 1: Exact O(N) decision algorithm for single bilinear
#          equation a*x1*x2 + b1*x1 + b2*x2 = c (mod t^N)
# ============================================================

def bilinear_decide_exact(a, b1, b2, c, p, N):
    """
    Exact O(N) criterion for existence of x1, x2 in F_p[t]/(t^N) with
    a*x1*x2 + b1*x1 + b2*x2 == c (mod t^N).
    Returns (solvable: bool, witness: (x1, x2) or None).
    """
    v = poly_val(a, p, N)
    if v >= N:
        # Linear: b1*x1 + b2*x2 == c (mod t^N)
        vb1 = poly_val(b1, p, N)
        vb2 = poly_val(b2, p, N)
        vc = poly_val(c, p, N)
        m = min(vb1, vb2)
        if vc < m:
            return False, None
        if vc >= N:
            return True, ([0] * N, [0] * N)
        if vb1 <= vb2:
            # x2 = 0, b1 * x1 = c mod t^N
            u1 = [b1[i] if i < N else 0 for i in range(vb1, N)] + [0] * vb1
            u1_inv = poly_inv(u1, p, N - vb1)
            c_sh = [c[i] for i in range(vb1, N)]
            x1 = poly_mul(c_sh, u1_inv, p, N - vb1) + [0] * vb1
            return True, (x1, [0] * N)
        else:
            u2 = [b2[i] if i < N else 0 for i in range(vb2, N)] + [0] * vb2
            u2_inv = poly_inv(u2, p, N - vb2)
            c_sh = [c[i] for i in range(vb2, N)]
            x2 = poly_mul(c_sh, u2_inv, p, N - vb2) + [0] * vb2
            return True, ([0] * N, x2)

    # Non-degenerate: v = v_t(a) < N. Work mod t^(N+v).
    M = N + v
    aM = a[:N] + [0] * v
    b1M = b1[:N] + [0] * v
    b2M = b2[:N] + [0] * v
    cM = c[:N] + [0] * v
    D = poly_add(poly_mul(aM, cM, p, M), poly_mul(b1M, b2M, p, M), p, M)
    vD = poly_val(D, p, M)
    v1 = poly_val(b2M, p, v)  # min(v_t(b2), v)
    v2 = poly_val(b1M, p, v)  # min(v_t(b1), v)

    # Unit part of a: a = t^v * ua
    ua = aM[v:M] + [0] * v
    ua_inv = poly_inv(ua, p, N)

    def recover_x(y, b_shift):
        # y == b_shift (mod t^v), x = (y - b_shift) / a mod t^N
        diff = poly_sub(y, b_shift, p, M)
        assert all(diff[i] == 0 for i in range(v))
        q = diff[v:M]
        return poly_mul(q, ua_inv, p, N)

    if v1 < v and v2 < v:
        if v1 + v2 >= M:
            if vD < M:
                return False, None
            y1, y2 = b2M[:], b1M[:]
            return True, (recover_x(y1, b2M), recover_x(y2, b1M))
        if vD != v1 + v2:
            return False, None
        m_req = min(v - v1, v - v2)
        u_b2 = b2M[v1:v]
        u_b1 = b1M[v2:v]
        prod_req = poly_mul(u_b2, u_b1, p, m_req)
        D_unit = D[v1 + v2:M]
        if D_unit[:m_req] != prod_req[:m_req]:
            return False, None
        # Construct witness: fix the tighter one, solve for the freer one!
        L = M - (v1 + v2)
        if v - v1 >= v - v2:
            # u1 is tighter (needs v-v1 digits), u2 is freer (needs v-v2 <= v-v1)
            u1_full = b2M[v1:v] + [0] * max(0, L - (v - v1))
            u1_full = u1_full[:L]
            u1_inv = poly_inv(u1_full, p, L)
            u2_full = poly_mul(D_unit[:L], u1_inv, p, L)
            assert u2_full[:v - v2] == b1M[v2:v]
            y1 = [0] * v1 + u1_full + [0] * (M - v1 - L)
            y2 = [0] * v2 + u2_full + [0] * (M - v2 - L)
        else:
            u2_full = b1M[v2:v] + [0] * max(0, L - (v - v2))
            u2_full = u2_full[:L]
            u2_inv = poly_inv(u2_full, p, L)
            u1_full = poly_mul(D_unit[:L], u2_inv, p, L)
            assert u1_full[:v - v1] == b2M[v1:v]
            y1 = [0] * v1 + u1_full + [0] * (M - v1 - L)
            y2 = [0] * v2 + u2_full + [0] * (M - v2 - L)
        return True, (recover_x(y1[:M], b2M), recover_x(y2[:M], b1M))

    elif v1 >= v and v2 < v:
        if vD < v + v2:
            return False, None
        L = M - (v + v2)
        if L <= 0:
            y1 = [0] * M
            y2 = b1M[:]
        else:
            u2 = b1M[v2:M]
            u2_inv = poly_inv(u2, p, L)
            t1 = poly_mul(D[v + v2:M], u2_inv, p, L)
            y1 = [0] * v + t1 + [0] * (M - v - L)
            y2 = b1M[:]
        return True, (recover_x(y1[:M], b2M), recover_x(y2[:M], b1M))

    elif v2 >= v and v1 < v:
        if vD < v + v1:
            return False, None
        L = M - (v + v1)
        if L <= 0:
            y1 = b2M[:]
            y2 = [0] * M
        else:
            u1 = b2M[v1:M]
            u1_inv = poly_inv(u1, p, L)
            t2 = poly_mul(D[v + v1:M], u1_inv, p, L)
            y1 = b2M[:]
            y2 = [0] * v + t2 + [0] * (M - v - L)
        return True, (recover_x(y1[:M], b2M), recover_x(y2[:M], b1M))

    else:
        # Both v1 >= v and v2 >= v
        if vD < 2 * v:
            return False, None
        y1 = [0] * v + [1] + [0] * (M - v - 1)
        y2 = [0] * v + D[2 * v:M] + [0] * v
        return True, (recover_x(y1[:M], b2M), recover_x(y2[:M], b1M))

def run_suite_1():
    print("=== SUITE 1: Single Bilinear Equation O(N) Criterion ===")
    # Exhaustive check at p=2, N=2 and N=3 (all (a, b1, b2, c))
    for p, N in [(2, 2), (2, 3)]:
        sz = p ** N
        # Precompute solvable set for each (a, b1, b2)
        total = 0
        sol_cnt = 0
        for ai in range(sz):
            a = int_to_poly(ai, p, N)
            for b1i in range(sz):
                b1 = int_to_poly(b1i, p, N)
                for b2i in range(sz):
                    b2 = int_to_poly(b2i, p, N)
                    reachable = set()
                    for x1i in range(sz):
                        x1 = int_to_poly(x1i, p, N)
                        ax1_b2 = poly_add(poly_mul(a, x1, p, N), b2, p, N)
                        b1x1 = poly_mul(b1, x1, p, N)
                        for x2i in range(sz):
                            x2 = int_to_poly(x2i, p, N)
                            val = poly_add(poly_mul(ax1_b2, x2, p, N), b1x1, p, N)
                            reachable.add(poly_to_int(val, p, N))
                    for ci in range(sz):
                        c = int_to_poly(ci, p, N)
                        ok, wit = bilinear_decide_exact(a, b1, b2, c, p, N)
                        assert ok == (ci in reachable), f"Mismatch at p={p},N={N}: {a},{b1},{b2},{c}"
                        if ok:
                            sol_cnt += 1
                            x1, x2 = wit
                            lhs = poly_add(
                                poly_mul(a, poly_mul(x1, x2, p, N), p, N),
                                poly_add(poly_mul(b1, x1, p, N), poly_mul(b2, x2, p, N), p, N),
                                p, N
                            )
                            assert lhs == c, "Witness verification failed"
                        total += 1
        print(f"  Exhaustive F_{p}[t]/(t^{N}): {total}/{total} exact matches ({sol_cnt} SOL, {total-sol_cnt} UNSAT)")

    # Random high-N witness check across p=2,3,5, N=10
    rng = random.Random(20261209)
    for p, N in [(2, 10), (3, 8), (5, 6)]:
        sol_ok = 0
        unsat_cnt = 0
        for _ in range(300):
            # Bias valuations so all subcases (v1<v, v2<v, v1>=v, etc.) hit frequently
            def rand_poly():
                sh = rng.randint(0, N)
                return [0] * sh + [rng.randrange(p) for _ in range(N - sh)]
            a, b1, b2, c = rand_poly(), rand_poly(), rand_poly(), rand_poly()
            ok, wit = bilinear_decide_exact(a, b1, b2, c, p, N)
            if ok:
                x1, x2 = wit
                lhs = poly_add(
                    poly_mul(a, poly_mul(x1, x2, p, N), p, N),
                    poly_add(poly_mul(b1, x1, p, N), poly_mul(b2, x2, p, N), p, N),
                    p, N
                )
                assert lhs == c
                sol_ok += 1
            else:
                unsat_cnt += 1
        print(f"  High-precision F_{p}[t]/(t^{N}): {sol_ok} verified witnesses, {unsat_cnt} UNSAT (0 errors)")

# ============================================================
# Suite 2: Univariate Cantor-Gordon Tree Bound & Char-0 vs Char-p
# ============================================================

def univar_poly_eval_mod_t(coeffs, r, p):
    val = 0
    rp = 1
    for c in coeffs:
        val = (val + (c[0] % p) * rp) % p
        rp = (rp * r) % p
    return val

def univar_poly_shift_scale(coeffs, r, p, N):
    """Given f(x) = sum_j c_j x^j over F_p[t]/(t^N), compute f(r + t*y) as sum_j d_j y^j."""
    D = len(coeffs) - 1
    # First compute g(u) = f(r + u) via Taylor/binomial shift
    g = [[0] * N for _ in range(D + 1)]
    # Precompute binomials mod p
    binom = [[0] * (D + 1) for _ in range(D + 1)]
    for i in range(D + 1):
        binom[i][0] = 1
        for j in range(1, i + 1):
            binom[i][j] = (binom[i - 1][j - 1] + binom[i - 1][j]) % p
    for j in range(D + 1):
        cj = coeffs[j]
        rk = 1
        for k in range(j, -1, -1):
            # coeff of u^k in (r+u)^j is binom[j][k] * r^(j-k)
            fac = (binom[j][k] * pow(r, j - k, p)) % p
            if fac:
                for idx in range(N):
                    g[k][idx] = (g[k][idx] + fac * cj[idx]) % p
    # Now substitute u = t*y: multiply g[k] by t^k
    out = [poly_shift(g[k], k, p, N) for k in range(D + 1)]
    return out

def cantor_gordon_tree(coeffs, p, N):
    """
    Returns (leaves, nodes_visited) where each leaf is (root_poly_prefix, depth_e)
    representing the exact ball root_poly_prefix + t^e * R_N of roots mod t^N.
    """
    nodes = [0]
    leaves = []

    def dfs(cur_coeffs, cur_N, prefix, depth):
        nodes[0] += 1
        if cur_N <= 0:
            leaves.append((prefix[:], depth))
            return
        # Factor out maximal power of t dividing all coefficients
        vmin = min(poly_val(c, p, cur_N) for c in cur_coeffs)
        if vmin >= cur_N:
            # Identically zero mod t^cur_N: every extension is a root!
            leaves.append((prefix[:], depth))
            return
        if vmin > 0:
            cur_coeffs = [c[vmin:cur_N] for c in cur_coeffs]
            cur_N -= vmin
        # Find roots mod t
        for r in range(p):
            if univar_poly_eval_mod_t(cur_coeffs, r, p) == 0:
                nxt = univar_poly_shift_scale(cur_coeffs, r, p, cur_N)
                dfs(nxt, cur_N, prefix + [r], depth + 1)

    dfs(coeffs, N, [], 0)
    return leaves, nodes[0]

def run_suite_2():
    print("\n=== SUITE 2: Univariate Tree Bound & Char-0 vs Char-p Contrast ===")
    # Test tricky wild / inseparable / high-multiplicity univariate polynomials over F_p[t]/(t^N)
    cases = [
        ("F_2: x^4 + t^2 x^2 + t^6 (branching mult 4)", 2, 12,
         [[0,0,0,0,0,0,1]+[0]*5, [0]*12, [0,0,1]+[0]*9, [0]*12, [1]+[0]*11]),
        ("F_2: x^2 + t^3 x + (1 + t^2 + t^6) (AS)", 2, 12,
         [[1,0,1,0,0,0,1]+[0]*5, [0,0,0,1]+[0]*8, [1]+[0]*11]),
        ("F_2: x^4 + t^4 (purely inseparable)", 2, 12,
         [[0,0,0,0,1]+[0]*7, [0]*12, [0]*12, [0]*12, [1]+[0]*11]),
        ("F_3: x^3 + t^2 x + (t^3 + 2*t^6)", 3, 9,
         [[0,0,0,1,0,0,2,0,0], [0,0,1]+[0]*6, [0]*9, [1]+[0]*8]),
    ]
    for name, p, N, coeffs in cases:
        D = len(coeffs) - 1
        leaves, nodes = cantor_gordon_tree(coeffs, p, N)
        assert len(leaves) <= D, f"Leaf bound violated: {len(leaves)} > {D}"
        assert nodes <= D * N + 1, f"Node bound violated: {nodes} > {D*N+1}"
        # Exhaustive cross-check on smaller N=6 for p=2, N=5 for p=3
        N_chk = 6 if p == 2 else 5
        c_chk = [c[:N_chk] for c in coeffs]
        l_chk, _ = cantor_gordon_tree(c_chk, p, N_chk)
        tree_roots = set()
        for pref, dep in l_chk:
            rem = N_chk - dep
            for tail in range(p ** rem):
                poly = pref + int_to_poly(tail, p, rem)
                tree_roots.add(poly_to_int(poly, p, N_chk))
        brute_roots = set()
        for xi in range(p ** N_chk):
            x = int_to_poly(xi, p, N_chk)
            val = [0] * N_chk
            xp = [1] + [0] * (N_chk - 1)
            for c in c_chk:
                val = poly_add(val, poly_mul(c, xp, p, N_chk), p, N_chk)
                xp = poly_mul(xp, x, p, N_chk)
            if all(z == 0 for z in val):
                brute_roots.add(xi)
        assert tree_roots == brute_roots, f"Root set mismatch on {name}"
        print(f"  {name}: D={D}, N={N} -> leaves={len(leaves)}<={D}, nodes={nodes}<={D*N+1} (exact chk N={N_chk}: {len(brute_roots)} roots)")

    # Char-0 Macintyre P_m constant-modulus verification vs Char-p global check
    # Over Z/2^N Z: x^2 == a (mod 2^N) depends ONLY on v_2(a) and (a/2^v) mod 8!
    for N in [6, 8, 10]:
        mod = 1 << N
        squares = set((x * x) % mod for x in range(mod))
        for a in range(mod):
            if a == 0:
                mac_ok = True
            else:
                v = (a & -a).bit_length() - 1
                u = a >> v
                # Wait: if v >= N-2, u mod 8 is truncated by 2^(N-v)!
                rem = N - v
                if v % 2 != 0:
                    mac_ok = False
                elif rem == 1:
                    mac_ok = True
                elif rem == 2:
                    mac_ok = (u % 4 == 1)
                else:
                    mac_ok = (u % 8 == 1)
            assert mac_ok == (a in squares)
        # Contrast with F_2[t]/(t^N): x^2 == a (mod t^N) needs ALL floor(N/2) odd bits == 0!
        f2_squares = 1 << ((N + 1) // 2)
        print(f"  N={N}: Z/2^{N}Z squares={len(squares)} (exact O(1)-bit mod-8 Macintyre test) vs F_2[t]/(t^{N}) squares={f2_squares} (all {N//2} odd bits constrained)")

# ============================================================
# Suite 3: Mod-t^N Masking, Low-Weight & Half-Ball Linearity Audit
# ============================================================

def run_suite_3():
    print("\n=== SUITE 3: Mod-t^N Masking / Sparsity / Half-Ball Linearity ===")
    # 3A: Parameter-coupled Frobenius masking: e = u1^2 AND a*e = u2^2 (mod t^N)
    # Prove/verify it ONLY adds a valuation floor v_t(e) >= N - 1 - v_t(a_odd)
    p = 2
    for N in [6, 8]:
        sz = 1 << N
        mismatches = 0
        for ai in range(sz):
            a = int_to_poly(ai, p, N)
            # Find odd valuation of a: smallest odd index i with a[i] != 0
            v_odd = N
            for i in range(1, N, 2):
                if a[i] != 0:
                    v_odd = i
                    break
            # Exact floor on even-supported e: we need (a_odd * e) == 0 mod t^N
            # Since v_t(a_odd) = v_odd, this holds iff v_t(e) >= N - v_odd!
            floor_e = max(0, N - v_odd)
            # Brute force over all e = u1^2
            for u1i in range(1 << ((N + 1) // 2)):
                u1 = int_to_poly(u1i, p, N)
                e = poly_mul(u1, u1, p, N)
                ae = poly_mul(a, e, p, N)
                is_sq = all(ae[i] == 0 for i in range(1, N, 2))
                pred = (poly_val(e, p, N) >= floor_e)
                if is_sq != pred:
                    mismatches += 1
        assert mismatches == 0
        print(f"  3A F_2[t]/(t^{N}): e=u1^2 & a*e=u2^2 == (even-support & v_t(e)>=N-v_odd(a)) across all {sz} params (0 mismatches)")

    # 3B: Check max Hamming weight & exact affine Frobenius ball inside prefix-consistent S_N
    # Example: e = u^2 + t * u^3 (mod t^N) over F_2[t]/(t^N)
    # Note: e'(u) = t * u^2 (in char 2!), so around u0 = 1, e(1 + t^k * eta) = (1+t) + t^(k+1)*eta + t^(2k)*eta^2 + t^(2k+1)*eta^2 + t^(3k+1)*eta^3
    # Here derivative is nonzero at u0=1 (v_0 = 1), so for k >= ceil((N-1)/2) it sweeps an EXACT FULL BALL (1+t) + t^(k+1) R_N!
    for N in [6, 8, 10]:
        k = (N + 1) // 2
        # Verify EVERY target in (1+t) + t^(k+1) R_N is hit by u = 1 + t^k * eta!
        base = [1, 1] + [0] * (N - 2)
        hit = set()
        for etai in range(1 << (N - k - 1)):
            eta = int_to_poly(etai, 2, N - k)
            u = [1] + [0] * (k - 1) + eta
            u = u[:N]
            u2 = poly_mul(u, u, 2, N)
            u3 = poly_mul(u2, u, 2, N)
            e = poly_add(u2, poly_shift(u3, 1, 2, N), 2, N)
            assert e[:k + 1] == base[:k + 1]
            hit.add(poly_to_int(e[k + 1:], 2, N - k - 1))
        full_ball_sz = 1 << (N - k - 1)
        assert len(hit) == full_ball_sz
        print(f"  3B Prefix-consistent e=u^2+t*u^3 mod t^{N}: exact full ball of dim {N-k-1} ({len(hit)}/{full_ball_sz} targets hit, max wt >= {N-k-1})")

    # 3C: Square-zero half-ball linearity check on a nonlinear 2-var system over F_2[t]/(t^8)
    N = 8
    M = (N + 1) // 2  # 4
    # System: F1 = x*y + t*x^2 + c1, F2 = x^2 + t*x*y + y^2 + c2
    # Pick any solution (x0, y0) and verify that perturbations in t^M R_N form an EXACT linear subspace!
    x0 = [1, 0, 1, 1, 0, 1, 0, 0]
    y0 = [0, 1, 1, 0, 1, 0, 1, 0]
    c1 = poly_add(poly_mul(x0, y0, 2, N), poly_shift(poly_mul(x0, x0, 2, N), 1, 2, N), 2, N)
    c2 = poly_add(poly_add(poly_mul(x0, x0, 2, N), poly_mul(y0, y0, 2, N), 2, N),
                  poly_shift(poly_mul(x0, y0, 2, N), 1, 2, N), 2, N)
    # Enumerate ALL (dx, dy) in (t^M R_N)^2 (2^4 * 2^4 = 256 pairs)
    sol_deltas = set()
    for dxi in range(1 << (N - M)):
        dx = [0] * M + int_to_poly(dxi, 2, N - M)
        x = poly_add(x0, dx, 2, N)
        for dyi in range(1 << (N - M)):
            dy = [0] * M + int_to_poly(dyi, 2, N - M)
            y = poly_add(y0, dy, 2, N)
            f1 = poly_add(poly_mul(x, y, 2, N), poly_shift(poly_mul(x, x, 2, N), 1, 2, N), 2, N)
            f2 = poly_add(poly_add(poly_mul(x, x, 2, N), poly_mul(y, y, 2, N), 2, N),
                          poly_shift(poly_mul(x, y, 2, N), 1, 2, N), 2, N)
            if f1 == c1 and f2 == c2:
                sol_deltas.add((dxi, dyi))
    # Verify exact subspace (closed under XOR) AND projection onto dx is an ideal (t^d)
    for a in sol_deltas:
        for b in sol_deltas:
            assert (a[0] ^ b[0], a[1] ^ b[1]) in sol_deltas
    dx_proj = sorted(set(a[0] for a in sol_deltas))
    # Check dx_proj is an exact ideal {multiples of t^d mod t^(N-M)}
    dx_polys = [int_to_poly(v, 2, N - M) for v in dx_proj]
    min_v = min(poly_val(q, 2, N - M) for q in dx_polys)
    expected_sz = 1 << (N - M - min_v) if min_v < N - M else 1
    assert len(dx_proj) == expected_sz
    print(f"  3C Half-ball (t^4 R_8)^2 linearity: |ker J_F|={len(sol_deltas)} (exact subspace), |pi_x(ker)|={len(dx_proj)}=2^{N-M-min_v} (exact ideal t^{min_v})")

# ============================================================
# Suite 4: Non-Triangular Coupled Systems over F_2[t]/(t^N) & F_3[t]/(t^N)
#          Hensel-Tree Branching + Exact Boolean d_NS & d_PC!
# ============================================================

def gf2_poly_mul_bool(p1, p2):
    """Multiply two multilinear polynomials over F_2 represented as frozenset of bitmasks."""
    res = {}
    for m1 in p1:
        for m2 in p2:
            m = m1 | m2
            res[m] = res.get(m, 0) ^ 1
    return frozenset(m for m, v in res.items() if v)

def gf2_poly_add_bool(p1, p2):
    return p1 ^ p2

def gf2_poly_deg(poly):
    return max((m.bit_count() for m in poly), default=-1)

def gf2_rref_insert(basis, vec):
    """Insert bitmask-dict/int vector into GF(2) echelon basis keyed by pivot monomial."""
    # Represent polynomial as int? Monomials can be arbitrary masks, so use frozenset!
    cur = set(vec)
    while cur:
        # Pick highest-degree, then largest mask as canonical pivot
        piv = max(cur, key=lambda m: (m.bit_count(), m))
        if piv in basis:
            cur ^= basis[piv]
        else:
            basis[piv] = frozenset(cur)
            return True, basis[piv]
    return False, None

def test_static_ns_degree(eqs, nvars, max_deg):
    """
    Exact Boolean Nullstellensatz degree test:
    Does 1 lie in span{ m * f : f in eqs, deg(m * f) <= max_deg } (with x_i^2 = x_i)?
    """
    basis = {}
    # Generate all monomials of degree <= max_deg - deg(f)
    from itertools import combinations
    for f in eqs:
        df = gf2_poly_deg(f)
        if df < 0:
            continue
        if df == 0:
            return True  # f == 1!
        max_m = max_deg - df
        for r in range(max_m + 1):
            for comb in combinations(range(nvars), r):
                mask = 0
                for bit in comb:
                    mask |= (1 << bit)
                prod = gf2_poly_mul_bool(frozenset([mask]), f)
                if gf2_poly_deg(prod) <= max_deg:
                    gf2_rref_insert(basis, prod)
                    if 0 in basis and basis[0] == frozenset([0]):
                        return True
    return (0 in basis and basis[0] == frozenset([0]))

def test_pc_degree(eqs, nvars, max_deg):
    """
    Exact Boolean Polynomial Calculus (PC) refutation at degree <= max_deg!
    Closure under: (1) F_2-linear combinations, (2) multiplying any derived poly g
    with deg(g) < max_deg by any variable x_i (with x_i^2 = x_i).
    Returns True iff 1 is derivable at degree <= max_deg.
    """
    basis = {}
    queue = []
    for f in eqs:
        if not f:
            continue
        if gf2_poly_deg(f) <= max_deg:
            added, red = gf2_rref_insert(basis, f)
            if added:
                if red == frozenset([0]):
                    return True
                queue.append(red)
    qi = 0
    while qi < len(queue):
        g = queue[qi]
        qi += 1
        dg = gf2_poly_deg(g)
        if dg >= max_deg:
            continue
        # Multiply g by each variable x_i
        for v in range(nvars):
            vm = 1 << v
            prod = gf2_poly_mul_bool(frozenset([vm]), g)
            if gf2_poly_deg(prod) <= max_deg:
                added, red = gf2_rref_insert(basis, prod)
                if added:
                    if red == frozenset([0]):
                        return True
                    queue.append(red)
    return (0 in basis and basis[0] == frozenset([0]))

def build_cyc3_bool_eqs(c1, c2, c3, N):
    """
    Build exact F_2 Boolean equations for S_{cyc,3} over F_2[t]/(t^N):
      x*y + t*z^2 == c1,  y*z + t*x^2 == c2,  z*x + t*y^2 == c3  (mod t^N).
    Variables: x_0..x_{N-1} (0..N-1), y_0..y_{N-1} (N..2N-1), z_0..z_{N-1} (2N..3N-1).
    Notice: x^2 mod t^N only uses x_0..x_{(N-1)//2}!
    """
    eqs = []
    # Eq 1: coeff k of x*y + t*z^2 + c1 == 0
    for k in range(N):
        poly = set()
        if c1[k]:
            poly.add(0)
        for i in range(k + 1):
            j = k - i
            m = (1 << i) | (1 << (N + j))
            poly ^= {m}
        if k >= 1 and (k - 1) % 2 == 0:
            zi = (k - 1) // 2
            m = 1 << (2 * N + zi)
            poly ^= {m}
        eqs.append(frozenset(poly))
    # Eq 2: y*z + t*x^2 + c2 == 0
    for k in range(N):
        poly = set()
        if c2[k]:
            poly.add(0)
        for i in range(k + 1):
            j = k - i
            m = (1 << (N + i)) | (1 << (2 * N + j))
            poly ^= {m}
        if k >= 1 and (k - 1) % 2 == 0:
            xi = (k - 1) // 2
            m = 1 << xi
            poly ^= {m}
        eqs.append(frozenset(poly))
    # Eq 3: z*x + t*y^2 + c3 == 0
    for k in range(N):
        poly = set()
        if c3[k]:
            poly.add(0)
        for i in range(k + 1):
            j = k - i
            m = (1 << (2 * N + i)) | (1 << j)
            poly ^= {m}
        if k >= 1 and (k - 1) % 2 == 0:
            yi = (k - 1) // 2
            m = 1 << (N + yi)
            poly ^= {m}
        eqs.append(frozenset(poly))
    return eqs, 3 * N

def cyc3_hensel_branching(c1, c2, c3, p, N):
    """
    Track exact Hensel lifting tree size at each precision level k = 1..N
    for S_{cyc,3}: x*y + t*z^2 = c1, y*z + t*x^2 = c2, z*x + t*y^2 = c3 (mod t^k).
    """
    # Represent partial solutions mod t^k as tuples of lists (x, y, z)
    sols = [([], [], [])]
    counts = []
    for k in range(1, N + 1):
        nxt = []
        for x, y, z in sols:
            # Precompute known part of convolutions at index k-1
            km1 = k - 1
            xy_mid = 0
            yz_mid = 0
            zx_mid = 0
            for i in range(1, km1):
                xy_mid = (xy_mid + x[i] * y[km1 - i]) % p
                yz_mid = (yz_mid + y[i] * z[km1 - i]) % p
                zx_mid = (zx_mid + z[i] * x[km1 - i]) % p
            # Squared terms at index km1: t * u^2 contributes u[(km1-1)//2]^2 if km1 odd
            if km1 >= 1 and (km1 - 1) % 2 == 0:
                idx = (km1 - 1) // 2
                # Note idx < km1 always (since for k=2, km1=1, idx=0 < 1)
                zsq = (z[idx] * z[idx]) % p
                xsq = (x[idx] * x[idx]) % p
                ysq = (y[idx] * y[idx]) % p
            else:
                zsq = xsq = ysq = 0
            for xk in range(p):
                for yk in range(p):
                    for zk in range(p):
                        if km1 == 0:
                            e1 = (xk * yk) % p
                            e2 = (yk * zk) % p
                            e3 = (zk * xk) % p
                        else:
                            e1 = (x[0] * yk + xk * y[0] + xy_mid + zsq) % p
                            e2 = (y[0] * zk + yk * z[0] + yz_mid + xsq) % p
                            e3 = (z[0] * xk + zk * x[0] + zx_mid + ysq) % p
                        if e1 == c1[km1] and e2 == c2[km1] and e3 == c3[km1]:
                            nxt.append((x + [xk], y + [yk], z + [zk]))
        sols = nxt
        counts.append(len(sols))
    return counts

def run_suite_4():
    print("\n=== SUITE 4: Non-Triangular Coupled System S_{cyc,3} (Branching, d_NS, d_PC) ===")
    # 4A: Exponential Hensel-tree branching on S_{cyc,3} over F_2[t]/(t^N) and F_3[t]/(t^N)
    # Take c1 = c2 = c3 = 0 (mod t^N) — every branch stays singular!
    N2 = 6
    cnt2 = cyc3_hensel_branching([0]*N2, [0]*N2, [0]*N2, 2, N2)
    print(f"  4A S_{{cyc,3}} over F_2[t]/(t^{N2}), c=(0,0,0): tree sizes k=1..{N2} = {cnt2}")
    # Also test an UNSAT instance that stays alive with exponential branching until level N!
    # For c1 = c2 = c3 = [0,0,0,0,0,1] (perturbation only at top bit t^5!):
    c_zero = [0] * N2
    c_top = [0] * (N2 - 1) + [1]
    cnt_top = cyc3_hensel_branching(c_top, c_zero, c_zero, 2, N2)
    print(f"  4A S_{{cyc,3}} over F_2[t]/(t^{N2}), c=(t^5,0,0): tree sizes k=1..{N2} = {cnt_top}")
    # Test F_3[t]/(t^4), c=(0,0,0)
    N3 = 4
    cnt3 = cyc3_hensel_branching([0]*N3, [0]*N3, [0]*N3, 3, N3)
    print(f"  4A S_{{cyc,3}} over F_3[t]/(t^{N3}), c=(0,0,0): tree sizes k=1..{N3} = {cnt3}")

    # 4B: Exact d_PC and d_NS audit on UNSAT instances of S_{cyc,3} over F_2[t]/(t^N) (N=2, 3, 4)!
    # Crucially: does S_{cyc,3} BREAK d_PC = 2 (achieving d_PC >= 3)?!
    for N in [2, 3, 4]:
        rng = random.Random(1000 + N)
        tested = 0
        unsat_found = 0
        dpc_hist = {}
        dns_hist = {}
        hard_ex = None
        limit = 512 if N == 2 else (600 if N == 3 else 400)
        for idx in range(limit):
            if N == 2:
                # Exhaustive over all 2^6 = 64 triples!
                if idx >= 64:
                    break
                c1 = int_to_poly((idx >> 0) & 3, 2, N)
                c2 = int_to_poly((idx >> 2) & 3, 2, N)
                c3 = int_to_poly((idx >> 4) & 3, 2, N)
            else:
                # Focus on singular mod-t fiber c1[0]=c2[0]=c3[0]=0 (and mixed!)
                if idx < limit // 2:
                    c1 = [0] + [rng.randrange(2) for _ in range(N - 1)]
                    c2 = [0] + [rng.randrange(2) for _ in range(N - 1)]
                    c3 = [0] + [rng.randrange(2) for _ in range(N - 1)]
                else:
                    c1 = [rng.randrange(2) for _ in range(N)]
                    c2 = [rng.randrange(2) for _ in range(N)]
                    c3 = [rng.randrange(2) for _ in range(N)]
            tested += 1
            counts = cyc3_hensel_branching(c1, c2, c3, 2, N)
            if counts[-1] == 0:
                unsat_found += 1
                eqs, nvars = build_cyc3_bool_eqs(c1, c2, c3, N)
                # First test d_PC = 2 (very fast!)
                if test_pc_degree(eqs, nvars, 2):
                    dpc = 2
                else:
                    # Only run d_PC = 3 on instances that beat d_PC = 2!
                    if N <= 4 and test_pc_degree(eqs, nvars, 3):
                        dpc = 3
                    else:
                        dpc = 4  # >= 4
                dpc_hist[dpc] = dpc_hist.get(dpc, 0) + 1
                if dpc >= 3 and hard_ex is None:
                    # Also compute exact d_NS on this hard example!
                    ns2 = test_static_ns_degree(eqs, nvars, 2)
                    ns3 = test_static_ns_degree(eqs, nvars, 3) if not ns2 else True
                    hard_ex = (c1, c2, c3, counts, dpc, 2 if ns2 else (3 if ns3 else 4))
        print(f"  4B S_{{cyc,3}} F_2[t]/(t^{N}): tested={tested}, UNSAT={unsat_found}, exact d_PC dist={dpc_hist}")
        if hard_ex:
            c1, c2, c3, counts, dpc, dns = hard_ex
            print(f"     >>> HARD WITNESS: c=({c1},{c2},{c3}), tree={counts}, d_PC={dpc}, d_NS>={dns}")

    # 4C: Search for deep UNSAT instances of S_{cyc,3} surviving to level N-1 with exponential tree,
    #     and check whether d_PC reaches >= 4 at N=4, 5!
    print("  4C Deep UNSAT (alive at k=N-1, dies at k=N) on S_{cyc,3} & parametric coupled system:")
    # First: find UNSAT perturbation at level N=6 of c=(0,0,0)
    # Try c1 = t^3, c2 = t^3, c3 = 0 or c1 = t^5, c2 = t^5, c3 = 0? Let's test!
    for label, c_trip in [
        ("c=(t^3, t^3, 0) at N=4", ([0,0,0,1], [0,0,0,1], [0,0,0,0])),
        ("c=(t^2, t^2, t^2) at N=4", ([0,0,1,0], [0,0,1,0], [0,0,1,0])),
        ("c=(t^5, t^5, t^5) at N=6", ([0,0,0,0,0,1], [0,0,0,0,0,1], [0,0,0,0,0,1])),
        ("c=(t^4, t^4, t^4) at N=6", ([0,0,0,0,1,0], [0,0,0,0,1,0], [0,0,0,0,1,0])),
    ]:
        Nn = len(c_trip[0])
        cnt = cyc3_hensel_branching(c_trip[0], c_trip[1], c_trip[2], 2, Nn)
        print(f"     {label}: tree = {cnt}")

    # Test deep UNSAT (counts[N-2] > 0 and counts[N-1] == 0) at N=3, 4 for d_PC >= 4!
    for N in [3, 4]:
        rng = random.Random(3000 + N)
        deep_cnt = 0
        dpc_deep = {}
        sample_deep = None
        for _ in range(1500):
            # Keep bottom bit 0 (and at N=4 keep bottom 2 bits 0 half the time) to force deep survival!
            zprefix = 1 if (N == 3 or rng.randrange(2) == 0) else 2
            c1 = [0]*zprefix + [rng.randrange(2) for _ in range(N - zprefix)]
            c2 = [0]*zprefix + [rng.randrange(2) for _ in range(N - zprefix)]
            c3 = [0]*zprefix + [rng.randrange(2) for _ in range(N - zprefix)]
            counts = cyc3_hensel_branching(c1, c2, c3, 2, N)
            if counts[-2] > 0 and counts[-1] == 0:
                deep_cnt += 1
                if deep_cnt <= 30:
                    eqs, nvars = build_cyc3_bool_eqs(c1, c2, c3, N)
                    if test_pc_degree(eqs, nvars, 2):
                        dpc = 2
                    elif test_pc_degree(eqs, nvars, 3):
                        dpc = 3
                    else:
                        dpc = 4
                    dpc_deep[dpc] = dpc_deep.get(dpc, 0) + 1
                    if (sample_deep is None) or (dpc > sample_deep[4]):
                        sample_deep = (c1, c2, c3, counts, dpc)
        print(f"     Deep UNSAT S_{{cyc,3}} N={N}: found={deep_cnt}, checked={sum(dpc_deep.values())}, d_PC dist={dpc_deep}")
        if sample_deep:
            print(f"       max-d_PC deep witness: c={sample_deep[:3]}, tree={sample_deep[3]}, d_PC={sample_deep[4]}")

    # Also test a 3-var 3-eq NON-SYZYGY coupled system where bottom is x*y + y*z = c1, y*z + z*x = c2, z*x + x*y = c3?
    # Better: parametric coupled system with cross-shifted terms:
    # E1: x*y + t*z^2 + t^2*x == c1, E2: y*z + t*x^2 + t^2*y == c2, E3: z*x + t*y^2 + t^2*z == c3
    # And check 3-var 2-eq with Frobenius degree 4: x*y + t*z^4 = c1, y*z + t*x^4 = c2 (mod t^N)!
    # Even sharper: check 2-var 2-eq system over F_2[t]/(t^N):
    #   E1: x*y + t*x^2 + t*y == c1,  E2: (1+t)*x*y + t^2*x^2 + t*y^2 == c2  (mod t^N)
    # Wait: E1 + E2 eliminates x*y mod t, leaving t*x*y + ... -> check d_PC at N=4!
    N = 4
    rng = random.Random(4004)
    unsat2 = 0
    dpc2 = {}
    for _ in range(400):
        c1 = [0] + [rng.randrange(2) for _ in range(N - 1)]
        c2 = [0] + [rng.randrange(2) for _ in range(N - 1)]
        # Brute force 2-var mod t^4 (only 16*16 = 256 pairs!)
        sat = False
        for xi in range(1 << N):
            x = int_to_poly(xi, 2, N)
            x2 = poly_mul(x, x, 2, N)
            for yi in range(1 << N):
                y = int_to_poly(yi, 2, N)
                xy = poly_mul(x, y, 2, N)
                y2 = poly_mul(y, y, 2, N)
                f1 = poly_add(xy, poly_add(poly_shift(x2, 1, 2, N), poly_shift(y, 1, 2, N), 2, N), 2, N)
                f2 = poly_add(poly_add(xy, poly_shift(xy, 1, 2, N), 2, N),
                              poly_add(poly_shift(x2, 2, 2, N), poly_shift(y2, 1, 2, N), 2, N), 2, N)
                if f1 == c1 and f2 == c2:
                    sat = True
                    break
            if sat:
                break
        if not sat:
            unsat2 += 1
            if unsat2 <= 40:
                eqs = []
                for k in range(N):
                    p1 = {0} if c1[k] else set()
                    p2 = {0} if c2[k] else set()
                    for i in range(k + 1):
                        j = k - i
                        m = (1 << i) | (1 << (N + j))
                        p1 ^= {m}
                        p2 ^= {m}
                    if k >= 1:
                        for i in range(k):
                            j = k - 1 - i
                            p2 ^= {(1 << i) | (1 << (N + j))}
                        p1 ^= {1 << (N + k - 1)}
                        if (k - 1) % 2 == 0:
                            idx = (k - 1) // 2
                            p1 ^= {1 << idx}
                            p2 ^= {1 << (N + idx)}
                    if k >= 2 and (k - 2) % 2 == 0:
                        idx = (k - 2) // 2
                        p2 ^= {1 << idx}
                    eqs.append(frozenset(p1))
                    eqs.append(frozenset(p2))
                if test_pc_degree(eqs, 2 * N, 2):
                    dpc = 2
                elif test_pc_degree(eqs, 2 * N, 3):
                    dpc = 3
                else:
                    dpc = 4
                dpc2[dpc] = dpc2.get(dpc, 0) + 1
    print(f"     2-var 2-eq coupled Q2 over F_2[t]/(t^{N}): UNSAT={unsat2}/400, checked={sum(dpc2.values())}, d_PC dist={dpc2}")

# ============================================================
# Suite 5: Non-Local Squarefree F_2[t]/(M(t)) vs Local F_2[t]/(t^N)
# ============================================================

def poly_mod_f2(a, m):
    """Exact polynomial remainder a mod m over F_2 (bitmask ints)."""
    dm = m.bit_length() - 1
    while a.bit_length() - 1 >= dm:
        a ^= m << (a.bit_length() - 1 - dm)
    return a

def poly_mul_mod_f2(a, b, m):
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
    return poly_mod_f2(res, m)

def run_suite_5():
    print("\n=== SUITE 5: Non-Local Squarefree F_2[t]/(M(t)) vs Local F_2[t]/(t^N) ===")
    # Irreducible factors over F_2: P1=t, P2=t+1, P3=t^2+t+1, P4=t^3+t+1, P5=t^3+t^2+1
    factors = [0b10, 0b11, 0b111, 0b1011, 0b1101]
    M = 1
    for f in factors:
        M = poly_mul_mod_f2(M, f, 1 << 30)
    degM = M.bit_length() - 1  # 1+1+2+3+3 = 10
    # Count solutions to X^2 + X == 0 (mod M) vs (mod t^10)
    idemp_sqfree = []
    for X in range(1 << degM):
        x2 = poly_mul_mod_f2(X, X, M)
        if (x2 ^ X) == 0:
            idemp_sqfree.append(X)
    idemp_local = []
    local_mod = 1 << degM
    for X in range(1 << degM):
        x2 = poly_mul_mod_f2(X, X, local_mod)
        if (x2 ^ X) == 0:
            idemp_local.append(X)
    assert len(idemp_sqfree) == (1 << len(factors))  # 2^5 = 32
    assert idemp_local == [0, 1]
    # Verify exact pointwise AND on the 32 idempotents via CRT
    crt_map = {}
    for X in idemp_sqfree:
        vec = tuple(poly_mod_f2(X, f) for f in factors)
        assert all(v in (0, 1) for v in vec)
        crt_map[vec] = X
    assert len(crt_map) == 32
    for v1, X1 in crt_map.items():
        for v2, X2 in crt_map.items():
            prod = poly_mul_mod_f2(X1, X2, M)
            v_and = tuple(a & b for a, b in zip(v1, v2))
            assert prod == crt_map[v_and]
    print(f"  M(t) = prod of 5 irreducibles (deg={degM}): |{{X^2+X=0 mod M}}| = {len(idemp_sqfree)} = 2^5 (exact pointwise AND verified on 1024 pairs)")
    print(f"  Local t^{degM} (deg={degM}):             |{{X^2+X=0 mod t^{degM}}}| = {len(idemp_local)} (only {{0, 1}}, zero nontrivial idempotents)")

if __name__ == "__main__":
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    run_suite_5()
    print("\nALL 5 SUITES PASSED (EXIT=0, ZERO FLOATS).")
