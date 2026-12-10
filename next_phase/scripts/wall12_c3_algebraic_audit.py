#!/usr/bin/env python3
"""
Swarm Run 9 — Exact Zero-Float Algebraic Audit:
  Part 1: Universal All-p, All-Dimension Additive p-Polynomial AS Closure (Theorem 1)
          - Verification on V_wall,1 (p=2, m=1,2,3) & char-3 missing-slot surface (p=3, r=2, e_max=2)
  Part 2: Non-Additive Bilinear Wall V_wall,2 & Missing-Slot Bilinear Twin V_bilin,8
  Part 3: Exact Boolean Nullstellensatz / Polynomial Calculus / Groebner Audit of C3, B1, V_bilin,8

Pure Python int / exact GF(p)[[t]] arithmetic — ZERO floats!
"""
import random
import time

# ===========================================================================
# Exact GF(p)[[t]] and GF(p)((t)) arithmetic (pure int, zero floats)
# ===========================================================================

def fp_add(a, b, p):
    n = max(len(a), len(b))
    return [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]

def fp_sub(a, b, p):
    n = max(len(a), len(b))
    return [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)]

def fp_mul(a, b, p, prec):
    res = [0] * prec
    la, lb = len(a), len(b)
    for i in range(min(la, prec)):
        ai = a[i]
        if ai:
            lim = min(lb, prec - i)
            for j in range(lim):
                res[i + j] = (res[i + j] + ai * b[j]) % p
    return res

def fp_pow_p(a, p, prec):
    res = [0] * prec
    for i, ai in enumerate(a):
        if ai and i * p < prec:
            res[i * p] = ai  # a^p = a in GF(p)
    return res

def fp_pow_pe(a, p, e, prec):
    pe = p ** e
    res = [0] * prec
    for i, ai in enumerate(a):
        if ai and i * pe < prec:
            res[i * pe] = ai
    return res

def fp_val(a):
    for i, v in enumerate(a):
        if v != 0:
            return i
    return 10**9

def fp_wp(a, p, prec):
    ap = fp_pow_p(a, p, prec)
    return [(ap[i] - (a[i] if i < len(a) else 0)) % p for i in range(prec)]

def fp_hensel_wp(rhs, p, prec):
    """Solve Z^p - Z = rhs in m_K (requires rhs[0] == 0)."""
    assert rhs[0] == 0
    # Z = -rhs - rhs^p - rhs^{p^2} - ...
    z = [0] * prec
    cur = [(-c) % p for c in rhs[:prec]]
    while any(cur):
        for i in range(prec):
            z[i] = (z[i] + cur[i]) % p
        cur = fp_pow_p(cur, p, prec)
    return z

def fp_as_nf(coeffs_from_minus_N, N, p):
    """
    Exact normal form of sum_{k=-N}^{0} c_k t^k mod wp_p(K).
    coeffs_from_minus_N[i] is coeff of t^{i - N} for i=0..N.
    Returns dict {0: c0, m: c_m for 1<=m<=N, p nmid m}.
    """
    nf = {0: coeffs_from_minus_N[N] % p}
    for i in range(N):
        c = coeffs_from_minus_N[i] % p
        if c == 0:
            continue
        m = N - i
        while m % p == 0:
            m //= p
        nf[m] = (nf.get(m, 0) + c) % p
    return nf

def fp_rref_solve(A_rows, b_vec, p):
    """
    Solve A x = b over GF(p).
    Returns (sol, None) if solvable, or (None, dual_vec) with dual_vec^T A = 0, dual_vec^T b = 1.
    """
    m = len(A_rows)
    n = len(A_rows[0]) if m else 0
    M = [row[:] + [b_vec[i] % p] + [1 if j == i else 0 for j in range(m)] for i, row in enumerate(A_rows)]
    piv_row = 0
    piv_cols = []
    for col in range(n):
        found = -1
        for r in range(piv_row, m):
            if M[r][col] % p != 0:
                found = r
                break
        if found == -1:
            continue
        M[piv_row], M[found] = M[found], M[piv_row]
        inv = pow(M[piv_row][col], -1, p)
        M[piv_row] = [(v * inv) % p for v in M[piv_row]]
        for r in range(m):
            if r != piv_row and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [(M[r][c] - fac * M[piv_row][c]) % p for c in range(n + 1 + m)]
        piv_cols.append(col)
        piv_row += 1
    for r in range(piv_row, m):
        if M[r][n] != 0:
            inv = pow(M[r][n], -1, p)
            dual = [(M[r][n + 1 + j] * inv) % p for j in range(m)]
            return None, dual
    sol = [0] * n
    for idx, col in enumerate(piv_cols):
        sol[col] = M[idx][n]
    return sol, None

def laurent_mul(a, va, b, vb, p, max_deg):
    """Multiply Laurent series a*t^{va} and b*t^{vb}, returning (coeffs, va+vb) up to degree max_deg."""
    v0 = va + vb
    length = max_deg - v0 + 1
    if length <= 0:
        return [], v0
    res = [0] * length
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if bj and i + j < length:
                res[i + j] = (res[i + j] + ai * bj) % p
    return res, v0

def laurent_lambda0_pe(coeffs, v0, p, e):
    """Exact lambda_0^{(p^e)} of sum_i coeffs[i] t^{v0 + i}."""
    pe = p ** e
    out = {}
    for i, c in enumerate(coeffs):
        if c:
            deg = v0 + i
            if deg % pe == 0:
                out[deg // pe] = c  # c^{1/pe} = c in GF(p)
    return out

def laurent_in_Sp(coeffs, v0, p):
    """Explicit constructive witness (xi, eta_1..eta_{p-1}) for g in S_p(K) iff coeff_{t^0}(g) == 0."""
    # Check coeff_{t^0} == 0 and explicitly construct xi, eta_k!
    c0 = 0
    xi = {}       # deg -> coeff
    etas = [{} for _ in range(p)]  # etas[k][deg] for k=1..p-1
    pos_tail = []
    max_pos = 0
    for i, c in enumerate(coeffs):
        if not c:
            continue
        deg = v0 + i
        if deg == 0:
            c0 = (c0 + c) % p
        elif deg > 0:
            max_pos = max(max_pos, deg)
        else:
            # deg = -m < 0; write m = p^s * q, p nmid q
            m = -deg
            s = 0
            q = m
            while q % p == 0:
                q //= p
                s += 1
            # c t^{-p^s q} - c t^{-q} = wp_p(sum_{r=0}^{s-1} c t^{-p^r q})
            for r in range(s):
                d_r = -(p ** r) * q
                xi[d_r] = (xi.get(d_r, 0) + c) % p
            # c t^{-q}: write -q = p*a + k, 1 <= k <= p-1
            k = (-q) % p
            assert 1 <= k <= p - 1
            a = (-q - k) // p
            etas[k][a] = (etas[k].get(a, 0) + c) % p
    if c0 != 0:
        return False, None
    # Verify exact identity at all degrees <= 0:
    # wp_p(xi) + sum_{k=1}^{p-1} t^k eta_k^p == negative part of g!
    check = {}
    for d, c in xi.items():
        if c:
            check[d * p] = (check.get(d * p, 0) + c) % p
            check[d] = (check.get(d, 0) - c) % p
    for k in range(1, p):
        for a, c in etas[k].items():
            if c:
                check[k + p * a] = (check.get(k + p * a, 0) + c) % p
    for i, c in enumerate(coeffs):
        deg = v0 + i
        if deg <= 0:
            assert check.get(deg, 0) == c % p, f"S_p witness mismatch at deg {deg}"
    for deg, val in check.items():
        if deg <= 0 and val != 0:
            idx = deg - v0
            orig = coeffs[idx] if 0 <= idx < len(coeffs) else 0
            assert val == orig % p
    return True, (xi, etas)

def verify_additive_theorem1(p, r, e_max, c_je_dict, c0_list, v_c0, label, num_tests, rng):
    """
    Exact verification of Theorem 1 on:
      Z^p - Z = c_0 + sum_{j=0}^{r-1} sum_{e=0}^{e_max} c_{j,e} x_j^{p^e}
    c_je_dict[(j,e)] = (coeffs, v0).
    """
    # Determine pole ceiling N
    N = max(0, -v_c0)
    for (j, e), (cs, v0) in c_je_dict.items():
        N = max(N, -v0)
    # Normal form basis indices: [0] + [m for 1<=m<=N if m%p!=0]
    nf_keys = [0] + [m for m in range(1, N + 1) if m % p != 0]
    nf_idx = {k: i for i, k in enumerate(nf_keys)}
    M_dim = len(nf_keys)

    # Number of relevant x_j bits: for x_j = t^n, need n*p^e + v(c_{j,e}) <= 0 => n <= N
    n_bits = N + 1
    # Build linear system matrix A (M_dim x (r * n_bits))
    A_cols = []
    for j in range(r):
        for n in range(n_bits):
            # Contribution of x_j = t^n
            vec = [0] * M_dim
            for e in range(e_max + 1):
                if (j, e) not in c_je_dict:
                    continue
                cs, v0 = c_je_dict[(j, e)]
                shift = n * (p ** e)
                # coeffs of c_{j,e} * t^{shift} at degrees -N..0
                arr = [0] * (N + 1)
                for i, c in enumerate(cs):
                    deg = v0 + i + shift
                    if -N <= deg <= 0:
                        arr[deg + N] = (arr[deg + N] + c) % p
                nf = fp_as_nf(arr, N, p)
                for k, val in nf.items():
                    if val:
                        vec[nf_idx[k]] = (vec[nf_idx[k]] + val) % p
            A_cols.append(vec)
    A_rows = [[A_cols[col][row] for col in range(r * n_bits)] for row in range(M_dim)]

    sol_cnt = 0
    empty_cnt = 0
    cert_ok = 0
    unsound = 0

    for t_i in range(num_tests):
        # Generate random c0 with valuation >= v_c0
        c0_len = N + 2
        if t_i == 0 and c0_list is not None:
            c0 = c0_list[:]
        else:
            c0 = [rng.randrange(p) for _ in range(c0_len)]
        # Build b_vec = NF(-c0)
        arr_c0 = [0] * (N + 1)
        for i, c in enumerate(c0):
            deg = v_c0 + i
            if -N <= deg <= 0:
                arr_c0[deg + N] = (arr_c0[deg + N] + c) % p
        nf_c0 = fp_as_nf(arr_c0, N, p)
        b_vec = [(-nf_c0.get(k, 0)) % p for k in nf_keys]

        sol, dual = fp_rref_solve(A_rows, b_vec, p)
        if sol is not None:
            sol_cnt += 1
            # Verify exact solution in GF(p)((t)) up to t^1!
            x_polys = [sol[j * n_bits:(j + 1) * n_bits] for j in range(r)]
            rhs_arr = arr_c0[:]
            for j in range(r):
                for e in range(e_max + 1):
                    if (j, e) not in c_je_dict:
                        continue
                    cs, v0 = c_je_dict[(j, e)]
                    xj_pe = fp_pow_pe(x_polys[j], p, e, N + 2)
                    prod, pv = laurent_mul(cs, v0, xj_pe, 0, p, 0)
                    for i, c in enumerate(prod):
                        deg = pv + i
                        if -N <= deg <= 0:
                            rhs_arr[deg + N] = (rhs_arr[deg + N] + c) % p
            nf_chk = fp_as_nf(rhs_arr, N, p)
            assert all(v == 0 for v in nf_chk.values()), "Exact AS solution failed!"
        else:
            empty_cnt += 1
            # Construct explicit psi in O_K from dual!
            # dual^T b = 1 => dual^T NF(c0) = -1 (mod p), so psi*c0 + 1 in S_p(K)!
            psi_prec = N * (p ** e_max) + N + 4
            psi = [0] * psi_prec
            psi_k = [[0] * (N + 2) for _ in range(p)]
            # dual[0] is for key 0
            psi[0] = dual[0] % p
            for idx in range(1, M_dim):
                alpha = dual[idx] % p
                if not alpha:
                    continue
                m = nf_keys[idx]
                deg = m
                while deg < psi_prec:
                    psi[deg] = (psi[deg] + alpha) % p
                    deg *= p
                # psi^p - psi gets -alpha * t^m = t^k * (-alpha * t^{(m-k)/p})^p
                k = m % p
                assert 1 <= k <= p - 1
                a_exp = (m - k) // p
                psi_k[k][a_exp] = (psi_k[k][a_exp] - alpha) % p

            # Verify Equation (1): psi^p - psi == sum_{k=1}^{p-1} t^k psi_k^p mod t^{psi_prec}
            lhs1 = fp_wp(psi, p, psi_prec)
            rhs1 = [0] * psi_prec
            for k in range(1, p):
                pk_p = fp_pow_p(psi_k[k], p, psi_prec)
                for i in range(psi_prec - k):
                    rhs1[i + k] = (rhs1[i + k] + pk_p[i]) % p
            assert lhs1 == rhs1, f"Eq (1) failed for {label}"

            # Verify Equation (2): for every j, v(sum_e lambda_0^{(p^e)}(c_{j,e} * psi)) >= 1
            for j in range(r):
                g_j = {}
                for e in range(e_max + 1):
                    if (j, e) not in c_je_dict:
                        continue
                    cs, v0 = c_je_dict[(j, e)]
                    prod, pv = laurent_mul(cs, v0, psi, 0, p, p ** e)
                    lam0 = laurent_lambda0_pe(prod, pv, p, e)
                    for d, val in lam0.items():
                        if d <= 0:
                            g_j[d] = (g_j.get(d, 0) + val) % p
                for d, val in g_j.items():
                    assert val == 0, f"Eq (2) failed at j={j}, deg={d}, val={val}"

            # Verify Equation (3): psi * c0 + 1 in S_p(K) with explicit (xi, eta_k) witness!
            prod_c0, pv_c0 = laurent_mul(c0, v_c0, psi, 0, p, 0)
            # Add +1 at degree 0
            idx0 = -pv_c0
            if idx0 >= len(prod_c0):
                prod_c0.extend([0] * (idx0 - len(prod_c0) + 1))
            prod_c0[idx0] = (prod_c0[idx0] + 1) % p
            ok_sp, _ = laurent_in_Sp(prod_c0, pv_c0, p)
            assert ok_sp, f"Eq (3) failed for {label}"
            cert_ok += 1

    print(f"  [{label}] p={p}, r={r}, e_max={e_max}, N={N}: tests={num_tests}, SOL={sol_cnt}, EMPTY={empty_cnt}, cert_ok={cert_ok}/{empty_cnt}, unsound={unsound}")
    assert cert_ok == empty_cnt and unsound == 0

def run_part1():
    print("=" * 78)
    print("PART 1: UNIVERSAL ALL-p, ALL-DIMENSION ADDITIVE p-POLYNOMIAL CLOSURE (THM 1)")
    print("=" * 78)
    rng = random.Random(901)
    # 1A: V_wall,1 : Z^2 + Z = (c0 + x1 + x2)/t^m + t*x1^8/t^{8m} + t^3*x2^8/t^{8m}
    for m in (1, 2, 3):
        c_je = {
            (0, 0): ([1], -m),
            (1, 0): ([1], -m),
            (0, 3): ([1], 1 - 8 * m),
            (1, 3): ([1], 3 - 8 * m),
        }
        verify_additive_theorem1(2, 2, 3, c_je, None, -m, f"V_wall,1 m={m}", 64, rng)

    # 1B: Char-3 missing-slot additive surface (p=3, r=2, e_max=2):
    # Z^3 - Z = (c0 + x1 + (1+t)*x2)/t^m + t*x1^9/t^{9m} + t^2*x2^9/t^{9m}
    # (misses mod-9 slots {4, 5, 7, 8}!)
    for m in (1, 2):
        c_je = {
            (0, 0): ([1], -m),
            (1, 0): ([1, 1], -m),
            (0, 1): ([2, 1], 1 - 3 * m),
            (0, 2): ([1], 1 - 9 * m),
            (1, 2): ([1], 2 - 9 * m),
        }
        verify_additive_theorem1(3, 2, 2, c_je, None, -m, f"Char3-MissSlot m={m}", 64, rng)

    # 1C: Char-5 2-var missing-slot additive surface (p=5, r=2, e_max=1)
    c_je5 = {
        (0, 0): ([1, 2], -2),
        (1, 0): ([3, 1], -2),
        (0, 1): ([1], 1 - 10),
        (1, 1): ([2], 2 - 10),
    }
    verify_additive_theorem1(5, 2, 1, c_je5, None, -4, "Char5-MissSlot m=2", 64, rng)

# ===========================================================================
# Exact GF(2)[[t]] helpers (bitmask ints, zero floats) for Parts 2 & 3
# ===========================================================================

def bmask(n):
    return (1 << n) - 1

def bpval(a):
    return (a & -a).bit_length() - 1 if a else 10**9

def bpmul(a, b, n):
    m = bmask(n)
    a &= m
    b &= m
    res = 0
    while b:
        lsb = b & -b
        res ^= a << (lsb.bit_length() - 1)
        b ^= lsb
    return res & m

def bpsq(a, n):
    res = 0
    x = a
    while x:
        lsb = x & -x
        i = lsb.bit_length() - 1
        if 2 * i < n:
            res |= 1 << (2 * i)
        x ^= lsb
    return res

def bppow4(a, n):
    return bpsq(bpsq(a, n), n)

def bppow8(a, n):
    return bpsq(bppow4(a, n), n)

def bpinv(a, n):
    assert a & 1
    inv = 1
    prec = 1
    while prec < n:
        prec = min(2 * prec, n)
        inv = bpmul(inv, bpmul(a, inv, prec), prec)
    return inv & bmask(n)

def bcartier(f, n):
    f0 = 0
    f1 = 0
    x = f & bmask(n)
    while x:
        lsb = x & -x
        i = lsb.bit_length() - 1
        if i & 1:
            f1 |= 1 << (i >> 1)
        else:
            f0 |= 1 << (i >> 1)
        x ^= lsb
    return f0, f1

def bhensel_wp(rhs, n):
    assert (rhs & 1) == 0
    h = 0
    z = rhs & bmask(n)
    while z:
        h ^= z
        z = bpsq(z, n)
    return h & bmask(n)

def as_obs_bits(num, P):
    """AS obstruction of num / t^P mod wp(K). Bit 0 = t^0, bit j (j>=1) = odd pole -(2j-1)."""
    obs = 0
    x = num & bmask(P + 1)
    while x:
        lsb = x & -x
        idx = lsb.bit_length() - 1
        x ^= lsb
        e = P - idx
        if e == 0:
            obs ^= 1
        else:
            while (e & 1) == 0:
                e >>= 1
            obs ^= 1 << ((e + 1) >> 1)
    return obs

def gf2_span(vecs):
    pivs = {}
    for v in vecs:
        x = v
        while x:
            c = (x & -x).bit_length() - 1
            if c in pivs:
                x ^= pivs[c]
            else:
                pivs[c] = x
                break
    return len(pivs), pivs

def gf2_in_span(v, pivs):
    x = v
    while x:
        c = (x & -x).bit_length() - 1
        if c in pivs:
            x ^= pivs[c]
        else:
            return False
    return True

def gf2_dual_basis(pivs, dim_total):
    pcols = sorted(pivs.keys())
    rref = dict(pivs)
    for c in reversed(pcols):
        row = rref[c]
        for c2 in pcols:
            if c2 < c and ((rref[c2] >> c) & 1):
                rref[c2] ^= row
    free_cols = [c for c in range(dim_total) if c not in rref]
    duals = []
    for fc in free_cols:
        dvec = 1 << fc
        for pc, row in rref.items():
            if (row >> fc) & 1:
                dvec |= 1 << pc
        duals.append(dvec)
    return duals

def pop_par(x):
    return x.bit_count() & 1

# ===========================================================================
# PART 2: NON-ADDITIVE BILINEAR WALLS V_wall,2 AND V_bilin,8
# ===========================================================================

def analyze_bilinear_surface(name, m, d_cross, pow_exp, shift1, shift2, restrict_half=False, cross_t_shift=0):
    """
    Exact analysis of:
      Z^2 + Z = (c0 + t^{cross_t_shift} * x1 * x2) / t^{d_cross}
                + t^{shift1} * x1^{pow_exp} / t^{pow_exp * m}
                + t^{shift2} * x2^{pow_exp} / t^{pow_exp * m}
    with x1, x2 in O_K (or v(x_i) >= (m+1)//2 if restrict_half).
    """
    P_max = max(d_cross, pow_exp * m)
    # Forced zero low bits: any bit i of x1 with pow_exp*m - shift1 - pow_exp*i > d_cross
    # hits an odd pole strictly above d_cross, which nothing else can touch!
    i0 = 0
    while pow_exp * m - shift1 - pow_exp * i0 > d_cross:
        i0 += 1
    j0 = 0
    while pow_exp * m - shift2 - pow_exp * j0 > d_cross:
        j0 += 1
    if restrict_half:
        i0 = max(i0, (m + 1) // 2)
        j0 = max(j0, (m + 1) // 2)

    # Active bits for the high-power terms: i < m (since pow_exp*i + shift - pow_exp*m >= 1 for i >= m)
    # Active bits for cross term: i + j + cross_t_shift <= d_cross.
    # Split x1 = x1_lo (bits i0..m-1) + t^m * u1, x2 = x2_lo (bits j0..m-1) + t^m * u2.
    # For fixed (x1_lo, x2_lo), u1 and u2 only appear in the cross term!
    # Check max bit needed: i_max = d_cross - cross_t_shift - j0, j_max = d_cross - cross_t_shift - i0.
    i_hi = max(m - 1, d_cross - cross_t_shift - j0)
    j_hi = max(m - 1, d_cross - cross_t_shift - i0)
    lo1_bits = list(range(i0, m))
    lo2_bits = list(range(j0, m))
    tail1_bits = list(range(m, i_hi + 1))
    tail2_bits = list(range(m, j_hi + 1))

    # AS image space has bits for poles <= d_cross: bit 0 + odd poles 1,3,...,2*((d_cross+1)//2)-1
    num_obs_bits = 1 + (d_cross + 1) // 2
    obs_mask = bmask(num_obs_bits)

    def eval_fixed_lo(x1_lo, x2_lo):
        # Returns (base_obs, tail_span_pivs, can_toggle_t0_when_zero)
        # Base contribution from x1_lo, x2_lo
        obs = 0
        # Cross term x1_lo * x2_lo * t^{cross_t_shift} / t^{d_cross}
        if d_cross - cross_t_shift >= 0:
            prod = bpmul(x1_lo, x2_lo, d_cross - cross_t_shift + 1)
            obs ^= as_obs_bits(prod, d_cross - cross_t_shift)
        # Power terms: t^{shift1} x1_lo^{pow_exp} / t^{pow_exp*m}
        # Only need bits i in lo1_bits: each contributes t^{pow_exp*i + shift1 - pow_exp*m}
        for i in lo1_bits:
            if (x1_lo >> i) & 1:
                pole = pow_exp * m - shift1 - pow_exp * i
                if pole >= 0:
                    obs ^= as_obs_bits(1, pole)
        for j in lo2_bits:
            if (x2_lo >> j) & 1:
                pole = pow_exp * m - shift2 - pow_exp * j
                if pole >= 0:
                    obs ^= as_obs_bits(1, pole)
        # Tail contributions:
        # (x1_lo * u2 + x2_lo * u1) * t^{m + cross_t_shift} / t^{d_cross} + u1 * u2 * t^{2m + cross_t_shift} / t^{d_cross}
        rem_d = d_cross - cross_t_shift - m
        lin_vecs = []
        if rem_d >= 0:
            for k in range(rem_d + 1):
                if x1_lo:
                    v = as_obs_bits((x1_lo << k) & bmask(rem_d + 1), rem_d)
                    if v:
                        lin_vecs.append(v)
                if x2_lo:
                    v = as_obs_bits((x2_lo << k) & bmask(rem_d + 1), rem_d)
                    if v:
                        lin_vecs.append(v)
        # Also u1 * u2 term when 2m + cross_t_shift <= d_cross!
        quad_tail_d = d_cross - cross_t_shift - 2 * m
        return obs, lin_vecs, quad_tail_d

    # Enumerate exact image set if feasible!
    n_lo = len(lo1_bits) + len(lo2_bits)
    total_c0 = 1 << num_obs_bits
    exact_img = set()
    if n_lo <= 16 and (d_cross - cross_t_shift - 2 * m) <= 0:
        for mask_lo in range(1 << n_lo):
            x1_lo = 0
            for idx, b in enumerate(lo1_bits):
                if (mask_lo >> idx) & 1:
                    x1_lo |= 1 << b
            x2_lo = 0
            for idx, b in enumerate(lo2_bits):
                if (mask_lo >> (len(lo1_bits) + idx)) & 1:
                    x2_lo |= 1 << b
            base_obs, lin_vecs, qt_d = eval_fixed_lo(x1_lo, x2_lo)
            _, pivs = gf2_span(lin_vecs)
            basis = list(pivs.values())
            # Note: if qt_d == 0, u1*u2 at t^0 can toggle bit 0 whenever we pick u1_0=u2_0=1!
            # Wait: u1_0 and u2_0 ALSO enter lin_vecs! So be 100% exact when qt_d == 0!
            if qt_d == 0:
                # Explicitly separate u1_0, u2_0 from higher u1_k, u2_k (k>=1)
                rem_d = d_cross - cross_t_shift - m
                hi_vecs = []
                for k in range(1, rem_d + 1):
                    if x1_lo:
                        hi_vecs.append(as_obs_bits((x1_lo << k) & bmask(rem_d + 1), rem_d))
                    if x2_lo:
                        hi_vecs.append(as_obs_bits((x2_lo << k) & bmask(rem_d + 1), rem_d))
                _, hpivs = gf2_span(hi_vecs)
                hbasis = list(hpivs.values())
                v_u20 = as_obs_bits(x1_lo & bmask(rem_d + 1), rem_d) if x1_lo else 0
                v_u10 = as_obs_bits(x2_lo & bmask(rem_d + 1), rem_d) if x2_lo else 0
                for u10 in (0, 1):
                    for u20 in (0, 1):
                        b_cur = base_obs ^ (v_u10 if u10 else 0) ^ (v_u20 if u20 else 0) ^ (1 if (u10 & u20) else 0)
                        for s_m in range(1 << len(hbasis)):
                            val = b_cur
                            for bi, bv in enumerate(hbasis):
                                if (s_m >> bi) & 1:
                                    val ^= bv
                            exact_img.add(val)
            else:
                # qt_d < 0: u1*u2 is in m_K, zero mod wp! Tail is 100% linear!
                for s_m in range(1 << len(basis)):
                    val = base_obs
                    for bi, bv in enumerate(basis):
                        if (s_m >> bi) & 1:
                            val ^= bv
                    exact_img.add(val)

        # Compute exact aff_span of exact_img
        img_list = sorted(exact_img)
        anchor = img_list[0]
        aff_dim, aff_pivs = gf2_span([v ^ anchor for v in img_list[1:]])
        sol_cnt = len(exact_img)
        empty_cnt = total_c0 - sol_cnt
        # Fooled = c0 NOT in exact_img, yet c0 IN aff_span(exact_img)
        # Notice |aff_span| = 2^{aff_dim}, and exact_img subset aff_span!
        fooled_cnt = (1 << aff_dim) - sol_cnt

        # Compute alternating rank of the quadratic part on lo variables (ignoring tail if qt_d < 0)
        # Build bilinear matrix B on (lo1_bits + lo2_bits + relevant tail vars? Actually on all active vars!)
        all_vars = [(1, b) for b in lo1_bits] + [(2, b) for b in lo2_bits]
        if d_cross - cross_t_shift - m >= 0:
            for b in tail1_bits:
                all_vars.append((1, b))
            for b in tail2_bits:
                all_vars.append((2, b))
        nv = len(all_vars)
        # Linear part L(e_idx)
        L_vecs = []
        for typ, b in all_vars:
            if b < m:
                pole = pow_exp * m - (shift1 if typ == 1 else shift2) - pow_exp * b
                L_vecs.append(as_obs_bits(1, pole) if pole >= 0 else 0)
            else:
                L_vecs.append(0)
        _, L_pivs = gf2_span(L_vecs)
        duals = gf2_dual_basis(L_pivs, num_obs_bits)
        # Bilinear form B(u, v) for u=(1,a), v=(2,b)
        max_alt_rk = 0
        nz_duals = 0
        for ell in duals:
            rows = [0] * nv
            for idx1, (t1, b1) in enumerate(all_vars):
                if t1 != 1:
                    continue
                for idx2, (t2, b2) in enumerate(all_vars):
                    if t2 != 2:
                        continue
                    pole = d_cross - cross_t_shift - (b1 + b2)
                    if pole >= 0:
                        bv = as_obs_bits(1, pole)
                        if pop_par(ell & bv):
                            rows[idx1] ^= 1 << idx2
                            rows[idx2] ^= 1 << idx1
            rk = gf2_span(rows)[0]
            if rk > 0:
                nz_duals += 1
            if rk > max_alt_rk:
                max_alt_rk = rk

        print(f"  [{name} m={m} {'half' if restrict_half else 'full'}] obs_bits={num_obs_bits} (2^{num_obs_bits}={total_c0}), "
              f"lo_vars={n_lo} (i0={i0},j0={j0}), SOL={sol_cnt}/{total_c0}, EMPTY={empty_cnt}, "
              f"aff_dim={aff_dim}, FOOLED={fooled_cnt}/{empty_cnt}, "
              f"Ann(L)={len(duals)} (quad_hit={nz_duals}), max_alt_rk={max_alt_rk}")
        return {
            "sol": sol_cnt, "empty": empty_cnt, "fooled": fooled_cnt,
            "aff_dim": aff_dim, "max_alt_rk": max_alt_rk, "exact_img": exact_img,
            "num_obs_bits": num_obs_bits, "all_vars": all_vars, "L_vecs": L_vecs,
        }
    else:
        print(f"  [{name} m={m}] skipped full enum (n_lo={n_lo}, qt_d={d_cross - cross_t_shift - 2*m})")
        return None

# ===========================================================================
# Exact Boolean Polynomial / Nullstellensatz / Polynomial Calculus Engine
# ===========================================================================

def mon_degrevlex_key(m):
    """Degrevlex key: higher degree is larger; tie-break by smaller highest-index var?
    Any degree-compatible total order works for Macaulay/PC; use (popcount(m), m)."""
    return (m.bit_count(), m)

def bpoly_deg(p):
    return max((m.bit_count() for m in p), default=-1)

def bpoly_mul_var(p, j):
    bit = 1 << j
    out = set()
    for m in p:
        nm = m | bit
        if nm in out:
            out.remove(nm)
        else:
            out.add(nm)
    return out

def bpoly_mul_mon(p, mu):
    out = set()
    for m in p:
        nm = m | mu
        if nm in out:
            out.remove(nm)
        else:
            out.add(nm)
    return out

def bpoly_eval(p, assign_mask):
    val = 0
    for m in p:
        if (m & assign_mask) == m:
            val ^= 1
    return val

def bpoly_elim_linear(polys, n_vars):
    """
    Iteratively eliminate all degree-1 equations in synchronous rounds!
    Round r eliminates all currently-available degree-1 equations simultaneously,
    substitutes them into remaining equations, and repeats.
    Returns (is_unsat_trivially, remaining_polys, active_var_indices, num_rounds, round_sizes).
    """
    cur = [set(p) for p in polys if p]
    rounds = 0
    round_sizes = []
    while True:
        # Reduce linear span of current polynomials in degrevlex to expose ALL degree-1 equations!
        pivs = {}
        basis = []
        for p in cur:
            q = set(p)
            while q:
                lm = max(q, key=mon_degrevlex_key)
                if lm in pivs:
                    q ^= pivs[lm]
                else:
                    pivs[lm] = q
                    basis.append(q)
                    break
        if 0 in pivs:
            return True, [{0}], [], rounds, round_sizes
        lin_eqs = [q for lm, q in pivs.items() if lm.bit_count() == 1]
        if not lin_eqs:
            cur = basis
            break
        rounds += 1
        round_sizes.append(len(lin_eqs))
        # Put linear equations in RREF and substitute all pivot vars simultaneously!
        # Sort pivot masks descending so substitutions are clean
        lin_pivs = {}
        for eq in lin_eqs:
            q = set(eq)
            while q:
                lm = max(q, key=mon_degrevlex_key)
                if lm in lin_pivs:
                    q ^= lin_pivs[lm]
                else:
                    lin_pivs[lm] = q
                    break
        if 0 in lin_pivs:
            return True, [{0}], [], rounds, round_sizes
        # Back-substitute lin_pivs to full RREF
        p_sorted = sorted(lin_pivs.keys())
        for pm in p_sorted:
            row = lin_pivs[pm]
            for pm2 in p_sorted:
                if pm2 > pm and pm in lin_pivs[pm2]:
                    lin_pivs[pm2] = lin_pivs[pm2] ^ row
        repl_map = {pm: (row - {pm}) for pm, row in lin_pivs.items()}
        # Substitute into all non-linear basis equations
        new_cur = []
        for p in basis:
            if bpoly_deg(p) <= 1:
                continue
            np = set()
            for m in p:
                # Expand product of replaced vars in m
                terms = {0}
                x = m
                while x:
                    lsb = x & -x
                    x ^= lsb
                    if lsb in repl_map:
                        rm = repl_map[lsb]
                        nterms = set()
                        for t in terms:
                            for r in rm:
                                nt = t | r
                                if nt in nterms:
                                    nterms.remove(nt)
                                else:
                                    nterms.add(nt)
                        terms = nterms
                    else:
                        nterms = set()
                        for t in terms:
                            nt = t | lsb
                            if nt in nterms:
                                nterms.remove(nt)
                            else:
                                nterms.add(nt)
                        terms = nterms
                    if not terms:
                        break
                for t in terms:
                    if t in np:
                        np.remove(t)
                    else:
                        np.add(t)
            if np:
                new_cur.append(np)
        cur = new_cur

    used_mask = 0
    for p in cur:
        for m in p:
            used_mask |= m
    active_vars = [v for v in range(n_vars) if (used_mask >> v) & 1]
    remap = {v: idx for idx, v in enumerate(active_vars)}
    remapped = []
    for p in cur:
        np = set()
        for m in p:
            nm = 0
            x = m
            while x:
                lsb = x & -x
                v = lsb.bit_length() - 1
                nm |= 1 << remap[v]
                x ^= lsb
            np.add(nm)
        remapped.append(np)
    pivs = {}
    basis = []
    for p in remapped:
        q = set(p)
        while q:
            lm = max(q, key=mon_degrevlex_key)
            if lm in pivs:
                q ^= pivs[lm]
            else:
                pivs[lm] = q
                basis.append(q)
                break
    if 0 in pivs:
        return True, [{0}], active_vars, rounds, round_sizes
    return False, basis, active_vars, rounds, round_sizes

def _macaulay_insert(pivs, poly):
    """Insert poly into deg-compatible echelon dict pivs[lm] = poly. Returns True if new pivot added."""
    q = set(poly)
    while q:
        lm = max(q, key=mon_degrevlex_key)
        if lm in pivs:
            q ^= pivs[lm]
        else:
            pivs[lm] = q
            return True, lm
    return False, None

def compute_ns_and_pc_degrees(polys, n_vars, max_d=6):
    """
    Compute exact minimal:
      - d_NS: static Boolean Hilbert Nullstellensatz degree
              (1 in span{mu * Q_i mod (v^2-v) : deg(mu) + deg(Q_i) <= d})
      - d_PC: dynamic Polynomial Calculus / Groebner solving degree
              (close span under f -> v_j * f mod (v^2-v) whenever deg(f) < d)
      - lin_at_d3: number of linear (deg<=1) polynomials in Macaulay span at d=3
    """
    if any(p == {0} for p in polys):
        return 0, 0, 0
    if not polys:
        return None, None, 0

    # 1) Static Nullstellensatz degree d_NS
    d_NS = None
    lin_at_d3 = 0
    pivs_ns = {}
    # Precompute monomials by degree up to max_d
    mons_by_deg = [[0]]
    for deg in range(1, max_d + 1):
        prev = mons_by_deg[-1]
        cur = []
        for m in prev:
            start = m.bit_length()
            for v in range(start, n_vars):
                cur.append(m | (1 << v))
        mons_by_deg.append(cur)

    for d in range(1, max_d + 1):
        for Q in polys:
            dq = bpoly_deg(Q)
            if dq <= d:
                mu_deg = d - dq
                for mu in mons_by_deg[mu_deg]:
                    _macaulay_insert(pivs_ns, bpoly_mul_mon(Q, mu))
                    if 0 in pivs_ns:
                        break
                if 0 in pivs_ns:
                    break
        if d == 3:
            lin_at_d3 = sum(1 for lm in pivs_ns if lm.bit_count() <= 1)
        if 0 in pivs_ns:
            d_NS = d
            break

    # 2) Dynamic Polynomial Calculus / Groebner degree d_PC
    d_PC = None
    for d in range(1, (d_NS if d_NS is not None else max_d) + 1):
        pivs = {}
        queue = []
        for Q in polys:
            if bpoly_deg(Q) <= d:
                added, lm = _macaulay_insert(pivs, Q)
                if added:
                    queue.append(pivs[lm])
        if 0 in pivs:
            d_PC = d
            break
        qi = 0
        while qi < len(queue) and 0 not in pivs:
            f = queue[qi]
            qi += 1
            if bpoly_deg(f) < d:
                for v in range(n_vars):
                    nf = bpoly_mul_var(f, v)
                    if nf:
                        added, lm = _macaulay_insert(pivs, nf)
                        if added:
                            if lm == 0:
                                break
                            queue.append(pivs[lm])
        if 0 in pivs:
            d_PC = d
            break

    return d_NS, d_PC, lin_at_d3

def build_bilinear_system_polys(m, d_cross, pow_exp, shift1, shift2, c0_obs, restrict_half=False, cross_t_shift=0):
    """Build exact Boolean polynomial system Q_r(v) = 0 for a given c0_obs on bilinear surface."""
    i0 = 0
    while pow_exp * m - shift1 - pow_exp * i0 > d_cross:
        i0 += 1
    j0 = 0
    while pow_exp * m - shift2 - pow_exp * j0 > d_cross:
        j0 += 1
    if restrict_half:
        i0 = max(i0, (m + 1) // 2)
        j0 = max(j0, (m + 1) // 2)
    i_hi = max(m - 1, d_cross - cross_t_shift - j0)
    j_hi = max(m - 1, d_cross - cross_t_shift - i0)
    all_vars = [(1, b) for b in range(i0, i_hi + 1)] + [(2, b) for b in range(j0, j_hi + 1)]
    nv = len(all_vars)
    num_obs = 1 + (d_cross + 1) // 2
    polys = [set() for _ in range(num_obs)]
    for r in range(num_obs):
        if (c0_obs >> r) & 1:
            polys[r].add(0)
    for idx, (typ, b) in enumerate(all_vars):
        if b < m:
            pole = pow_exp * m - (shift1 if typ == 1 else shift2) - pow_exp * b
            if pole >= 0:
                obs = as_obs_bits(1, pole)
                for r in range(num_obs):
                    if (obs >> r) & 1:
                        polys[r] ^= {1 << idx}
    for idx1, (t1, b1) in enumerate(all_vars):
        if t1 != 1:
            continue
        for idx2, (t2, b2) in enumerate(all_vars):
            if t2 != 2:
                continue
            pole = d_cross - cross_t_shift - (b1 + b2)
            if pole >= 0:
                obs = as_obs_bits(1, pole)
                mon = (1 << idx1) | (1 << idx2)
                for r in range(num_obs):
                    if (obs >> r) & 1:
                        polys[r] ^= {mon}
    return [p for p in polys if p], nv

def audit_bilinear_ns(name, m, d_cross, pow_exp, shift1, shift2, res, cross_t_shift=0):
    if res is None or res["fooled"] == 0:
        return
    num_obs = res["num_obs_bits"]
    img = res["exact_img"]
    img_list = sorted(img)
    anchor = img_list[0]
    _, aff_pivs = gf2_span([v ^ anchor for v in img_list[1:]])
    fooled_c0s = [c for c in range(1 << num_obs) if c not in img and gf2_in_span(c ^ anchor, aff_pivs)]
    stats = {}
    raw_stats = {}
    for idx_c, c0 in enumerate(fooled_c0s[:32]):
        polys, nv = build_bilinear_system_polys(m, d_cross, pow_exp, shift1, shift2, c0, False, cross_t_shift)
        triv, rem, avars, rds, rsizes = bpoly_elim_linear(polys, nv)
        if triv:
            key = (0, 0, rds, tuple(rsizes), 0, 0)
        else:
            d_ns, d_pc, _ = compute_ns_and_pc_degrees(rem, len(avars), max_d=5)
            key = (len(avars), len(rem), rds, tuple(rsizes), d_ns, d_pc)
        stats[key] = stats.get(key, 0) + 1
        if idx_c < 4 and nv <= 10:
            dns_r, dpc_r, _ = compute_ns_and_pc_degrees(polys, nv, max_d=4 if nv >= 8 else 5)
            raw_stats[(nv, dns_r, dpc_r)] = raw_stats.get((nv, dns_r, dpc_r), 0) + 1
    print(f"    -> NS audit [{name} m={m}] ({len(fooled_c0s)} fooled): "
          f"(n_rem,M_rem,rds,rsizes,d_NS,d_PC)={stats} | raw(nv,d_NS,d_PC)={raw_stats}", flush=True)

def run_part2():
    print("\n" + "=" * 78)
    print("PART 2: NON-ADDITIVE BILINEAR WALLS V_wall,2 AND V_bilin,8")
    print("=" * 78)
    print("--- 2A: Run 8's V_wall,2: (c0 + x1*x2)/t^{2m} + t*x1^4/t^{4m} + t^3*x2^4/t^{4m} ---")
    for m in (1, 2, 3, 4, 5, 6):
        res = analyze_bilinear_surface("V_wall,2", m, 2 * m, 4, 1, 3, restrict_half=False)
        audit_bilinear_ns("V_wall,2", m, 2 * m, 4, 1, 3, res)
    for m in (1, 2, 3, 4):
        analyze_bilinear_surface("V_wall,2", m, 2 * m, 4, 1, 3, restrict_half=True)

    print("\n--- 2B: Missing-Slot Bilinear Twin V_bilin,8: (c0 + x1*x2)/t^{2m} + t*x1^8/t^{8m} + t^3*x2^8/t^{8m} ---")
    for m in (1, 2, 3, 4, 5, 6, 7, 8):
        res = analyze_bilinear_surface("V_bilin,8(d=2m)", m, 2 * m, 8, 1, 3, restrict_half=False)
        audit_bilinear_ns("V_bilin,8(d=2m)", m, 2 * m, 8, 1, 3, res)

    print("\n--- 2D: V_wall,2 Unbounded Round & Static Nullstellensatz Growth (m=5..10) ---", flush=True)
    rng_w2 = random.Random(909)
    for mval in (5, 6, 7, 8, 9, 10):
        num_obs = 1 + mval
        rds_dist = {}
        core_dns = None
        for _ in range(600):
            c0 = rng_w2.getrandbits(num_obs)
            polys, nv = build_bilinear_system_polys(mval, 2 * mval, 4, 1, 3, c0, False, 0)
            triv, _, _, rds, rsizes = bpoly_elim_linear(polys, nv)
            if triv:
                rds_dist[rds] = rds_dist.get(rds, 0) + 1
                if core_dns is None and ((mval == 5 and rds == 2) or (mval == 10 and rds == 3)):
                    sub = list(polys)
                    for i in range(len(polys) - 1, -1, -1):
                        cand = sub[:i] + sub[i + 1:]
                        t2, _, _, r2, _ = bpoly_elim_linear(cand, nv)
                        if t2 and r2 == rds:
                            sub = cand
                    um = 0
                    for p in sub:
                        for mon in p:
                            um |= mon
                    av = [v for v in range(nv) if (um >> v) & 1]
                    rm = {v: i for i, v in enumerate(av)}
                    rsub = [{sum(1 << rm[b] for b in range(nv) if (mon >> b) & 1) for mon in p} for p in sub]
                    dns, dpc, l3 = compute_ns_and_pc_degrees(rsub, len(av), max_d=5)
                    core_dns = (len(av), len(rsub), rds, dns, dpc, l3)
        extra = f" | min-core (nv,M,rds,d_NS,d_PC,lin@d3)={core_dns}" if core_dns else ""
        print(f"  [V_wall,2 m={mval:2d}] UNSAT_rds={rds_dist}{extra}", flush=True)

# ===========================================================================
# PART 3: EXACT NULLSTELLENSATZ / PC / GROEBNER AUDIT OF SPECIMEN C3 & B1
# ===========================================================================

def extract_shell_params(u_inv, N):
    A0, A1 = bcartier(u_inv, N)
    nA = N // 2
    ratio = bpmul(A1 >> 1, bpinv(A0, nA), nA)
    B0, B1 = bcartier(ratio, nA)
    if (A1 & 1) == 1:
        return A0, A1, 0, 0, 0, 0, 0
    if B1 == 0:
        return A0, A1, B0, B1, -1, 0, 0
    k = bpval(B1) + 1
    tau = (B1 << 1) & bmask(N)
    pi = (bppow4(tau, N) << 1) & bmask(N)
    return A0, A1, B0, B1, k, tau, pi

def make_shell_k_u_inv(k, N, rng):
    nA = N // 2 + 4
    A0 = 1 | (rng.getrandbits(nA - 1) << 1)
    B0 = rng.getrandbits(nA)
    uB1 = 1 | (rng.getrandbits(nA) << 1)
    B1 = (uB1 << (k - 1)) & bmask(nA)
    inner = (bpsq(B0, nA) ^ (bpsq(B1, nA) << 1)) & bmask(nA)
    A1 = (bpmul(A0, inner, nA) << 1) & bmask(nA)
    return (bpsq(A0, N) ^ (bpsq(A1, N) << 1)) & bmask(N)

def hensel_solve_y(u_inv, pi, d, x1, x2, y_approx, N):
    Q = (bppow8(x2, N) ^ (bppow4(x1, N) << 3)) & bmask(N)
    target_W = bpmul(u_inv, bpinv(Q, N), N)
    W0 = (bpsq(y_approx, N) ^ bpmul(pi, y_approx, N) ^ bpsq(pi, N)) & bmask(N)
    rem = (target_W ^ W0) & bmask(N)
    if bpval(rem) < 2 * d + 1:
        return None
    pi_sq_u = bpsq(pi, N) >> (2 * d)
    prec_h = N - 2 * d
    rhs_h = bpmul(rem >> (2 * d), bpinv(pi_sq_u, prec_h), prec_h)
    h = bhensel_wp(rhs_h, prec_h)
    return (y_approx ^ bpmul(pi, h, N)) & bmask(N)

def solve_eq1_base(u_inv, k, tau, pi, N):
    d = 4 * k + 1
    A0, A1 = bcartier(u_inv, N)
    nA = N // 2
    ratio = bpmul(A1 >> 1, bpinv(A0, nA), nA)
    B0, B1 = bcartier(ratio, nA)
    l0A0, l1A0 = bcartier(A0, nA)
    m = 2 * k + 2
    one_p_t3B04 = (1 ^ (bppow4(B0, m) << 3)) & bmask(m)
    C = bpmul(bpmul(l0A0, bpinv(A0, m), m), one_p_t3B04, m)
    C0, _ = bcartier(C, m)
    invA0_m = bpinv(A0, m)
    invC0_sq = bpinv(bpsq(C0, m), m)
    x2_sq = invC0_sq & bmask(k + 1)
    y0 = bpmul(l0A0, bpsq(C0, m), k + 1)
    u0 = u1 = 0
    rhs3_init = bpmul(l1A0, bpinv(x2_sq, k + 1), k + 1)
    for r in range(k + 1):
        lhs_k = (bpsq(u0, r + 1) ^ bpmul(tau, u0, r + 1) ^ bpsq(tau, r + 1) ^ (bpsq(u1, r + 1) << 1)) & bmask(r + 1)
        if ((rhs3_init ^ lhs_k) >> r) & 1:
            if r % 2 == 0:
                u0 |= 1 << (r // 2)
            else:
                u1 |= 1 << (r // 2)
    for r in range(k + 1, 2 * k + 1):
        if r % 2 == 0:
            l0y0, _ = bcartier(y0, r)
            term = (bpmul(tau, (u1 ^ bpmul(l0y0, B0, m)), m) << 1) & bmask(m)
            fac = bpmul(bpmul(term, invA0_m, m), one_p_t3B04, m)
            prod = bpmul(fac, bpsq(x2_sq, m), r + 1)
            if (((prod ^ bpmul(bpsq(C0, m), x2_sq, r + 1)) >> r) & 1):
                x2_sq |= 1 << r
        l0y0, _ = bcartier(y0, r + 1)
        inv_x2sq = bpinv(x2_sq, r + 1)
        rhs1 = (bpmul(l0A0, inv_x2sq, r + 1) ^ (bpmul(tau, (u1 ^ bpmul(l0y0, B0, r + 1)), r + 1) << 1)) & bmask(r + 1)
        if ((y0 ^ rhs1) >> r) & 1:
            y0 |= 1 << r
        _, l1y0 = bcartier(y0, r + 1)
        rhs3 = (bpmul(l1A0, inv_x2sq, r + 1) ^ (bpmul(tau, bpmul(l1y0, B0, r + 1), r + 1) << 1)) & bmask(r + 1)
        lhs_k = (bpsq(u0, r + 1) ^ bpmul(tau, u0, r + 1) ^ bpsq(tau, r + 1) ^ (bpsq(u1, r + 1) << 1)) & bmask(r + 1)
        bit = ((rhs3 ^ lhs_k) >> r) & 1
        if r < 2 * k:
            if bit:
                if r % 2 == 0:
                    u0 |= 1 << (r // 2)
                else:
                    u1 |= 1 << (r // 2)
        elif bit != 0:
            return None
    x2, odd_chk = bcartier(x2_sq, 2 * k + 1)
    assert odd_chk == 0
    expr = bpmul(bpmul(y0, invA0_m, 2 * k + 1), bpmul(one_p_t3B04, bpsq(x2_sq, 2 * k + 1), 2 * k + 1), 2 * k + 1)
    _, eta_div = bcartier(expr, 2 * k + 1)
    eta = bpmul(eta_div, x2_sq, k + 1)
    x1 = (bpmul(B0, x2_sq, 2 * k + 1) ^ bpmul(tau, eta, 2 * k + 1)) & bmask(2 * k + 1)
    y_init = (bpsq(y0, 4 * k + 1) ^ (bppow4(u0, 4 * k + 1) << 1) ^ (bppow4(u1, 4 * k + 1) << 3)) & bmask(4 * k + 1)
    y_full = hensel_solve_y(u_inv, pi, d, x1, x2, y_init, N)
    assert y_full is not None
    return x1 & bmask(N), x2 & bmask(N), y_full & bmask(N)

def audit_specimen_C3(k, max_balls, max_fooled_audit, rng):
    """
    Exact radical-reduced audit of Specimen C3 (Y2^2+Y2 = Y1^3/(t^2*pi) + 1) at shell k.
    Computes exact fooled empty balls, minimal Boolean Nullstellensatz d_NS,
    Polynomial Calculus / Groebner d_PC, and linear-drop counts at d=3!
    """
    d = 4 * k + 1
    P = 4 * d + 2        # 16k + 6
    H_prec = 3 * d + 3   # 12k + 6
    A_k = 6 * k + 4      # active AS bits: bit 0 + odd poles 1..(12k+5)
    N = P + 2 * d + 6
    frozen_poles = [p for p in range(12 * k + 7, P + 1, 2)]
    active_mask = bmask(A_k)

    # Basis of fiber tilde_F_k: tx1_j (4j+1 < H_prec), tx2_j (8j+6 < H_prec)
    n_tx1 = (H_prec - 1 + 3) // 4
    n_tx2 = (H_prec - 6 + 7) // 8 if H_prec > 6 else 0

    found_frz = 0
    sol_cnt = 0
    empty_cnt = 0
    fooled_cnt = 0
    ns_stats = {}
    h0_ns_stats = {}
    sample_detail = None

    while found_frz < max_balls:
        u_inv = make_shell_k_u_inv(k, N, rng)
        _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
        if kk != k:
            continue
        base = solve_eq1_base(u_inv, k, tau, pi, N)
        if base is None:
            continue
        x1_0, x2_0, y1_0 = base
        pi_u = pi >> d
        inv_pi_u = bpinv(pi_u, P + 2)
        inv_pi2_u = bpsq(inv_pi_u, P + 2)
        inv_pi3_u = bpmul(inv_pi2_u, inv_pi_u, P + 2)
        inv_pi4_u = bpsq(inv_pi2_u, P + 2)

        # Base Eq-2 obstruction
        y0_3 = bpmul(bpsq(y1_0, P + 2), y1_0, P + 2)
        num0 = (bpmul(y0_3, inv_pi4_u, P + 1) ^ (1 << P)) & bmask(P + 1)
        obs0 = as_obs_bits(num0, P)
        if any((obs0 >> ((p + 1) >> 1)) & 1 for p in frozen_poles):
            continue
        found_frz += 1
        f0_act = obs0 & active_mask

        # Compute exact Eq-1 linear fiber basis h_i mod t^{H_prec}
        basis_h = []
        for j in range(n_tx1):
            x1_t = (x1_0 ^ bpmul(bpsq(tau, N), 1 << j, N)) & bmask(N)
            y_t = hensel_solve_y(u_inv, pi, d, x1_t, x2_0, y1_0, N)
            dh = bpmul((y_t ^ y1_0) >> d, inv_pi_u, H_prec)
            basis_h.append(dh & bmask(H_prec))
        for j in range(n_tx2):
            x2_t = (x2_0 ^ (bpmul(tau, 1 << j, N) << 1)) & bmask(N)
            y_t = hensel_solve_y(u_inv, pi, d, x1_0, x2_t, y1_0, N)
            dh = bpmul((y_t ^ y1_0) >> d, inv_pi_u, H_prec)
            basis_h.append(dh & bmask(H_prec))

        # Eq-2 map on h = h0 + sum c_i b_i:
        # Delta(h) = (y0^2 / (t^2 pi^3)) h + (y0 / (t^2 pi^2)) h^2 + (1 / (t^2 pi)) h^3
        # Note h^3 = (h0 + th)^3 = h0 + h0 th^2 + h0 th + th^3 (since h0 in {0,1} => h0^2=h0^3=h0!)
        # Wait: keep h0 explicitly as variable 0 in our quadratic system!
        c_lin_u = bpmul(bpsq(y1_0, H_prec), inv_pi3_u, H_prec)   # pole 3d+2 = 12k+5
        c_sq_u = bpmul(y1_0, inv_pi2_u, H_prec)                  # pole 2d+2 = 8k+4
        c_cu_u = inv_pi_u & bmask(H_prec)                        # pole d+2  = 4k+3
        P1, P2, P3 = 3 * d + 2, 2 * d + 2, d + 2

        def eval_delta_single(h_poly):
            t1 = as_obs_bits(bpmul(c_lin_u, h_poly, P1 + 1), P1)
            t2 = as_obs_bits(bpmul(c_sq_u, bpsq(h_poly, P2 + 1), P2 + 1), P2)
            h3 = bpmul(bpsq(h_poly, P3 + 1), h_poly, P3 + 1)
            t3 = as_obs_bits(bpmul(c_cu_u, h3, P3 + 1), P3)
            return (t1 ^ t2 ^ t3) & active_mask

        def eval_B(u, v):
            uv = (bpmul(bpsq(u, P3 + 1), v, P3 + 1) ^ bpmul(u, bpsq(v, P3 + 1), P3 + 1)) & bmask(P3 + 1)
            return as_obs_bits(bpmul(c_cu_u, uv, P3 + 1), P3) & active_mask

        # Full basis including h0 = 1 as basis_full[0]
        basis_full = [1] + basis_h
        m_full = len(basis_full)
        # Diagonal L_i = eval_delta_single(b_i), Bilinear B_ij = eval_B(b_i, b_j) (i < j)
        L_full = [eval_delta_single(b) for b in basis_full]
        B_mat = [[0] * m_full for _ in range(m_full)]
        nonrad_idx = []
        rad_idx = []
        for i in range(m_full):
            has_edge = False
            for j in range(m_full):
                if i != j:
                    bv = eval_B(basis_full[i], basis_full[j]) if i < j else B_mat[j][i]
                    B_mat[i][j] = bv
                    if bv:
                        has_edge = True
            if has_edge:
                nonrad_idx.append(i)
            else:
                rad_idx.append(i)

        # Quotient by span(L(rad_idx))! This eliminates ALL radical variables EXACTLY!
        rad_L_vecs = [L_full[i] for i in rad_idx]
        rad_dim, rad_pivs = gf2_span(rad_L_vecs)
        duals_rad = gf2_dual_basis(rad_pivs, A_k)  # size = A_k - rad_dim
        M_q = len(duals_rad)
        n_nr = len(nonrad_idx)

        # Build exact quadratic system Q_r(v_0..v_{n_nr-1}) = 0 (r=0..M_q-1)
        f0_q = 0
        for r, ell in enumerate(duals_rad):
            if pop_par(ell & f0_act):
                f0_q |= 1 << r
        L_nr_q = []
        for ii in nonrad_idx:
            val = 0
            for r, ell in enumerate(duals_rad):
                if pop_par(ell & L_full[ii]):
                    val |= 1 << r
            L_nr_q.append(val)
        B_nr_q = [[0] * n_nr for _ in range(n_nr)]
        for a in range(n_nr):
            for b in range(a + 1, n_nr):
                bv = B_mat[nonrad_idx[a]][nonrad_idx[b]]
                val = 0
                for r, ell in enumerate(duals_rad):
                    if pop_par(ell & bv):
                        val |= 1 << r
                B_nr_q[a][b] = B_nr_q[b][a] = val

        # Enumerate all 2^{n_nr} points in O(2^{n_nr}) Gray-code/direct!
        imgs = []
        solved = False
        for mask_v in range(1 << n_nr):
            val = f0_q
            # Active bits
            x = mask_v
            bits = []
            while x:
                lsb = x & -x
                bi = lsb.bit_length() - 1
                bits.append(bi)
                val ^= L_nr_q[bi]
                x ^= lsb
            for idx_a in range(len(bits)):
                ba = bits[idx_a]
                for idx_b in range(idx_a + 1, len(bits)):
                    val ^= B_nr_q[ba][bits[idx_b]]
            if val == 0:
                solved = True
                break
            imgs.append(val)

        if solved:
            sol_cnt += 1
            continue
        empty_cnt += 1

        # Check aff_span fooling!
        anc = imgs[0]
        _, aff_pivs = gf2_span([v ^ anc for v in imgs[1:]])
        if not gf2_in_span(anc, aff_pivs):
            continue
        fooled_cnt += 1

        if fooled_cnt <= max_fooled_audit:
            polys = []
            for r in range(M_q):
                p = set()
                if (f0_q >> r) & 1:
                    p.add(0)
                for a in range(n_nr):
                    if (L_nr_q[a] >> r) & 1:
                        p.add(1 << a)
                for a in range(n_nr):
                    for b in range(a + 1, n_nr):
                        if (B_nr_q[a][b] >> r) & 1:
                            p.add((1 << a) | (1 << b))
                if p:
                    polys.append(p)
            triv, rem, avars, rds, rsizes = bpoly_elim_linear(polys, n_nr)
            if triv:
                key = (0, 0, rds, tuple(rsizes), 0, 0)
            else:
                d_ns, d_pc, l3 = compute_ns_and_pc_degrees(rem, len(avars), max_d=5)
                key = (len(avars), len(rem), rds, tuple(rsizes), d_ns, d_pc)
            ns_stats[key] = ns_stats.get(key, 0) + 1
            if n_nr <= 8:
                dns_r, dpc_r, l3_r = compute_ns_and_pc_degrees(polys, n_nr, max_d=4)
                rk = (n_nr, M_q, dns_r, dpc_r, l3_r)
                h0_ns_stats[rk] = h0_ns_stats.get(rk, 0) + 1
            elif n_nr <= 10 and len(h0_ns_stats) < 3:
                dns_r, dpc_r, l3_r = compute_ns_and_pc_degrees(polys, n_nr, max_d=3)
                rk = (n_nr, M_q, dns_r, dpc_r, l3_r)
                h0_ns_stats[rk] = h0_ns_stats.get(rk, 0) + 1

    print(f"  [C3 k={k}] frz={found_frz}, SOL={sol_cnt}, EMPTY={empty_cnt}, FOOLED={fooled_cnt}/{empty_cnt}, n_nr={n_nr}, M_q={M_q}", flush=True)
    print(f"    -> Post-elim (n_rem, M_rem, rds, rsizes, d_NS, d_PC): {ns_stats}", flush=True)
    print(f"    -> Raw (n_nr, M_q, d_NS_raw, d_PC_raw, lin@d3):      {h0_ns_stats}", flush=True)
    return ns_stats

def mobius_anf(table, n_vars):
    a = table[:]
    for i in range(n_vars):
        step = 1 << i
        for m in range(0, 1 << n_vars, step << 1):
            for j in range(step):
                a[m + j + step] ^= a[m + j]
    return {m for m, v in enumerate(a) if v}

def audit_specimen_B1_k1(max_balls, max_fooled_audit, rng):
    """Exact full-fiber (4096-pt) ANF + Nullstellensatz/PC audit of Specimen B1 (t*Y1^7 + 1) at k=1."""
    k = 1
    d = 4 * k + 1  # 5
    P = 7 * d - 1  # 34
    A_k = 12 * k + 4  # 16 active bits
    H_prec = 24 * k + 6  # 30
    N = P + 2 * d + 6  # 50
    frozen_poles = [p for p in range(24 * k + 7, P + 1, 2)]  # 31, 33
    active_mask = bmask(A_k)
    n_vars = 12  # h0 (1) + tx1 (8) + tx2 (3)

    found_frz = 0
    sol_cnt = 0
    empty_cnt = 0
    fooled_cnt = 0
    fooled_4way_cnt = 0
    ns_stats = {}
    ns_4way_stats = {}
    raw_4way_stats = {}
    verified_fast = False

    while found_frz < max_balls:
        u_inv = make_shell_k_u_inv(k, N, rng)
        _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
        if kk != k:
            continue
        base = solve_eq1_base(u_inv, k, tau, pi, N)
        if base is None:
            continue
        x1_0, x2_0, y1_0 = base
        pi_u = pi >> d
        inv_pi_u = bpinv(pi_u, P + 2)
        inv_pi7_u = bpmul(bpmul(bppow4(inv_pi_u, P + 2), bpsq(inv_pi_u, P + 2), P + 2), inv_pi_u, P + 2)

        def eval_b1_as(y1):
            y2 = bpsq(y1, P + 2)
            y4 = bpsq(y2, P + 2)
            y7 = bpmul(bpmul(y4, y2, P + 2), y1, P + 2)
            num = (bpmul(y7, inv_pi7_u, P + 1) ^ (1 << P)) & bmask(P + 1)
            return as_obs_bits(num, P)

        obs0 = eval_b1_as(y1_0)
        if any((obs0 >> ((p + 1) >> 1)) & 1 for p in frozen_poles):
            continue
        found_frz += 1

        # Exact bpinv-free formula for wp(h) mod t^{H_prec}:
        # Q = Q0 + pi^2 * D where D = t*tx1^4 + t^6*tx2^8 (since pi^2 = t^2*tau^8 => t^3*tau^8 = pi^2*t, t^8*tau^8 = pi^2*t^6!)
        # W_target = u_inv / (Q0 + pi^2 D) = W0 / (1 + (pi^2/Q0) D) = W0*(1 + (pi^2/Q0)D + (pi^4/Q0^2)D^2 + (pi^6/Q0^3)D^3 + ...)
        # So wp(h) = (W_target - W0) / pi^2 = (W0/Q0)*D + (W0*pi^2/Q0^2)*D^2 + (W0*pi^4/Q0^3)*D^3 (since v(pi^6 D^4) = 34 > 30!)
        Q0 = (bppow8(x2_0, N) ^ (bppow4(x1_0, N) << 3)) & bmask(N)
        invQ0 = bpinv(Q0, H_prec)
        W0 = bpmul(u_inv, invQ0, H_prec)
        c1 = bpmul(W0, invQ0, H_prec)
        pi2_mod = bpsq(pi, H_prec)
        c2 = bpmul(bpmul(c1, invQ0, H_prec), pi2_mod, H_prec)
        c3 = bpmul(bpmul(c2, invQ0, H_prec), pi2_mod, H_prec)
        # Note v(pi^6 D^4) >= 30 + 4 = 34 > H_prec=30, so degree 3 in D is 100% EXACT mod t^{30}!

        # Precompute tx1^4 << 1 and tx2^8 << 6
        tx1_p4 = [(bppow4(tx1, H_prec) << 1) & bmask(H_prec) for tx1 in range(256)]
        tx2_p8 = [(bppow8(tx2, H_prec) << 6) & bmask(H_prec) for tx2 in range(8)]

        if not verified_fast:
            # Verify 100% bit-exact match with hensel_solve_y on 32 test points!
            tau2 = bpsq(tau, N)
            for tx2 in range(4):
                x2_t = (x2_0 ^ (bpmul(tau, tx2, N) << 1)) & bmask(N)
                for tx1 in range(8):
                    x1_t = (x1_0 ^ bpmul(tau2, tx1, N)) & bmask(N)
                    y_ref = hensel_solve_y(u_inv, pi, d, x1_t, x2_t, y1_0, N)
                    D = tx1_p4[tx1] ^ tx2_p8[tx2]
                    D2 = bpsq(D, H_prec)
                    D3 = bpmul(D2, D, H_prec)
                    rhs_h = (bpmul(c1, D, H_prec) ^ bpmul(c2, D2, H_prec) ^ bpmul(c3, D3, H_prec)) & bmask(H_prec)
                    h = bhensel_wp(rhs_h, H_prec)
                    y_fast = (y1_0 ^ bpmul(pi, h, P + 2)) & bmask(P + 2)
                    assert (y_fast & bmask(P + 1)) == (y_ref & bmask(P + 1)), "Fast B1 formula mismatch!"
            verified_fast = True

        imgs = [0] * (1 << n_vars)
        solved = False
        for tx2 in range(8):
            d2_part = tx2_p8[tx2]
            for tx1 in range(256):
                D = tx1_p4[tx1] ^ d2_part
                D2 = bpsq(D, H_prec)
                D3 = bpmul(D2, D, H_prec)
                rhs_h = (bpmul(c1, D, H_prec) ^ bpmul(c2, D2, H_prec) ^ bpmul(c3, D3, H_prec)) & bmask(H_prec)
                h = bhensel_wp(rhs_h, H_prec)
                y_t = (y1_0 ^ bpmul(pi, h, P + 2)) & bmask(P + 2)
                for h0 in (0, 1):
                    idx = h0 | (tx1 << 1) | (tx2 << 9)
                    val = eval_b1_as((y_t ^ (pi if h0 else 0)) & bmask(P + 2)) & active_mask
                    imgs[idx] = val
                    if val == 0:
                        solved = True
        if solved:
            sol_cnt += 1
            continue
        empty_cnt += 1
        anc = imgs[0]
        _, aff_pivs = gf2_span([v ^ anc for v in imgs[1:]])
        if not gf2_in_span(anc, aff_pivs):
            continue
        fooled_cnt += 1

        still_4way = False
        for h0 in (0, 1):
            for tx10 in (0, 1):
                sub = [imgs[idx] for idx in range(1 << n_vars) if (idx & 1) == h0 and ((idx >> 1) & 1) == tx10]
                sa = sub[0]
                _, sp = gf2_span([v ^ sa for v in sub[1:]])
                if gf2_in_span(sa, sp):
                    still_4way = True
        if still_4way:
            fooled_4way_cnt += 1

        if fooled_cnt <= max_fooled_audit or (still_4way and sum(ns_4way_stats.values()) < 8):
            polys = []
            for r in range(A_k):
                tab = [(v >> r) & 1 for v in imgs]
                p = mobius_anf(tab, n_vars)
                if p:
                    polys.append(p)
            max_deg_raw = max(bpoly_deg(p) for p in polys)
            triv, rem, avars, rds, rsizes = bpoly_elim_linear(polys, n_vars)
            if triv:
                key = (0, 0, max_deg_raw, rds, tuple(rsizes), 0, 0)
            else:
                max_deg_rem = max(bpoly_deg(p) for p in rem)
                d_ns, d_pc, _ = compute_ns_and_pc_degrees(rem, len(avars), max_d=5)
                key = (len(avars), len(rem), max_deg_rem, rds, tuple(rsizes), d_ns, d_pc)
            ns_stats[key] = ns_stats.get(key, 0) + 1
            if still_4way:
                ns_4way_stats[key] = ns_4way_stats.get(key, 0) + 1

    print(f"  [B1 k=1] frz={found_frz}, SOL={sol_cnt}, EMPTY={empty_cnt}, "
          f"FOOLED={fooled_cnt}/{empty_cnt}, 4WAY_FOOLED={fooled_4way_cnt}/{empty_cnt}")
    print(f"    -> Post-elim (n_rem, M_rem, max_deg, rds, rsizes, d_NS, d_PC): {ns_stats}")
    print(f"    -> 4-way-fooled subset: {ns_4way_stats}")

def audit_C3_linear_pinning(k_list, trials_per_k, rng):
    """
    Test the Upper-Linear Pinning Hypothesis on Specimen C3 (k = 1..10):
      Does Ann(B) (all purely linear equations, including upper zone p in [4k+5, 12k+5])
      ALWAYS pin ALL non-radical variables (leaving dim_unpinned_nr == 0),
      OR can special a = tu leave unpinned non-radical variables?
    """
    print("\n--- 3B: Specimen C3 Upper-Linear Pinning Audit (k = 1..10) ---", flush=True)
    for k in k_list:
        d = 4 * k + 1
        P = 4 * d + 2
        H_prec = 3 * d + 3
        A_k = 6 * k + 4
        N = P + 2 * d + 6
        active_mask = bmask(A_k)
        n_tx1 = (H_prec - 1 + 3) // 4
        n_tx2 = (H_prec - 6 + 7) // 8 if H_prec > 6 else 0
        P1, P2, P3 = 3 * d + 2, 2 * d + 2, d + 2
        # Upper zone mask: odd poles in [4k+5, 12k+5]
        upper_bits = [((p + 1) >> 1) for p in range(4 * k + 5, 12 * k + 6, 2)]

        unpinned_annB_hist = {}
        unpinned_upper_hist = {}
        tested = 0
        while tested < trials_per_k:
            u_inv = make_shell_k_u_inv(k, N, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
            if kk != k:
                continue
            base = solve_eq1_base(u_inv, k, tau, pi, N)
            if base is None:
                continue
            tested += 1
            x1_0, x2_0, y1_0 = base
            pi_u = pi >> d
            inv_pi_u = bpinv(pi_u, P + 2)
            inv_pi2_u = bpsq(inv_pi_u, P + 2)
            inv_pi3_u = bpmul(inv_pi2_u, inv_pi_u, P + 2)

            basis_h = [1]
            for j in range(n_tx1):
                x1_t = (x1_0 ^ bpmul(bpsq(tau, N), 1 << j, N)) & bmask(N)
                y_t = hensel_solve_y(u_inv, pi, d, x1_t, x2_0, y1_0, N)
                basis_h.append(bpmul((y_t ^ y1_0) >> d, inv_pi_u, H_prec) & bmask(H_prec))
            for j in range(n_tx2):
                x2_t = (x2_0 ^ (bpmul(tau, 1 << j, N) << 1)) & bmask(N)
                y_t = hensel_solve_y(u_inv, pi, d, x1_0, x2_t, y1_0, N)
                basis_h.append(bpmul((y_t ^ y1_0) >> d, inv_pi_u, H_prec) & bmask(H_prec))

            c_lin_u = bpmul(bpsq(y1_0, H_prec), inv_pi3_u, H_prec)
            c_sq_u = bpmul(y1_0, inv_pi2_u, H_prec)
            c_cu_u = inv_pi_u & bmask(H_prec)

            m_full = len(basis_h)
            L_full = []
            for h_poly in basis_h:
                t1 = as_obs_bits(bpmul(c_lin_u, h_poly, P1 + 1), P1)
                t2 = as_obs_bits(bpmul(c_sq_u, bpsq(h_poly, P2 + 1), P2 + 1), P2)
                h3 = bpmul(bpsq(h_poly, P3 + 1), h_poly, P3 + 1)
                t3 = as_obs_bits(bpmul(c_cu_u, h3, P3 + 1), P3)
                L_full.append((t1 ^ t2 ^ t3) & active_mask)

            B_vecs = []
            nonrad = []
            rad = []
            for i in range(m_full):
                has_e = False
                for j in range(m_full):
                    if i != j:
                        u, v = basis_h[i], basis_h[j]
                        uv = (bpmul(bpsq(u, P3 + 1), v, P3 + 1) ^ bpmul(u, bpsq(v, P3 + 1), P3 + 1)) & bmask(P3 + 1)
                        bv = as_obs_bits(bpmul(c_cu_u, uv, P3 + 1), P3) & active_mask
                        if bv:
                            has_e = True
                            if i < j:
                                B_vecs.append(bv)
                (nonrad if has_e else rad).append(i)

            # 1) Pinning by Ann(B) + Ann(L(rad)):
            # A linear equation in the quotient system is ell in Ann(L(rad)) cap Ann(B).
            rad_and_B = [L_full[i] for i in rad] + B_vecs
            _, rb_pivs = gf2_span(rad_and_B)
            lin_duals_annB = gf2_dual_basis(rb_pivs, A_k)
            # Rank of lin_duals_annB on L_full[nonrad]
            cols_nr = []
            for ii in nonrad:
                col = 0
                for r, ell in enumerate(lin_duals_annB):
                    if pop_par(ell & L_full[ii]):
                        col |= 1 << r
                cols_nr.append(col)
            rk_annB = gf2_span(cols_nr)[0]
            unp_annB = len(nonrad) - rk_annB
            unpinned_annB_hist[unp_annB] = unpinned_annB_hist.get(unp_annB, 0) + 1

            # 2) Pinning by PURE UPPER ZONE p in [4k+5, 12k+5] alone (modulo L(rad) on upper zone):
            up_mask = 0
            for b in upper_bits:
                up_mask |= 1 << b
            rad_up = [L_full[i] & up_mask for i in rad]
            _, rup_pivs = gf2_span(rad_up)
            nr_up = []
            for ii in nonrad:
                x = L_full[ii] & up_mask
                while x:
                    c = (x & -x).bit_length() - 1
                    if c in rup_pivs:
                        x ^= rup_pivs[c]
                    else:
                        break
                nr_up.append(x)
            rk_up = gf2_span(nr_up)[0]
            unp_up = len(nonrad) - rk_up
            unpinned_upper_hist[unp_up] = unpinned_upper_hist.get(unp_up, 0) + 1

            # 3) Exact min valuation of ker(L_top) on full basis_h:
            pivs_k = {}
            ker_h = []
            for i in range(m_full):
                x = L_full[i] & up_mask
                comb = 1 << i
                while x:
                    c = (x & -x).bit_length() - 1
                    if c in pivs_k:
                        px, pc = pivs_k[c]
                        x ^= px
                        comb ^= pc
                    else:
                        pivs_k[c] = (x, comb)
                        break
                if x == 0:
                    dh = 0
                    cc = comb
                    while cc:
                        lsb = cc & -cc
                        dh ^= basis_h[lsb.bit_length() - 1]
                        cc ^= lsb
                    ker_h.append(dh)
            _, dp = gf2_span(ker_h)
            mv = min(dp.keys()) if dp else 10**9
            min_v_ker = min(min_v_ker, mv) if tested > 1 else mv

        print(f"  [C3 Pin k={k:2d}] n_nr={len(nonrad):2d}, |upper|={len(upper_bits):2d}, "
              f"unp_AnnB={unpinned_annB_hist}, unp_Upper={unpinned_upper_hist}, "
              f"min_v(ker L_top)={min_v_ker} (vs (4k+3)/3+1={(4*k+3)//3+1}, 4k+1={4*k+1})", flush=True)

def audit_B1_k2_quadratic_core(trials, rng):
    """
    Check Specimen B1 (t*Y1^7 + 1) at k=2, 3:
    Does Ann(B_3) leave UNPINNED non-radical variables (giving TRUE d_NS >= 3 UNSAT!)?
    """
    print("\n--- 3C: Specimen B1 (t*Y1^7 + 1) k=2,3,4 Exact 2-Round Cascade & Unpinned Core Audit ---", flush=True)
    for k in (2, 3, 4):
        d = 4 * k + 1
        P = 7 * d - 1          # 28k + 6
        H_prec = 6 * d         # 24k + 6
        A_k = 12 * k + 4
        N = P + 2 * d + 6
        active_mask = bmask(A_k)
        n_tx1 = (H_prec - 1 + 3) // 4
        n_tx2 = (H_prec - 6 + 7) // 8 if H_prec > 6 else 0
        # Poles in t*Y1^7 = t*(y0 + pi*h)^7 / pi^7:
        # linear h: 6d-1 = 24k+5; h^2: 5d-1 = 20k+4; h^3: 4d-1 = 16k+3; h^4: 3d-1 = 12k+2; h^5: 2d-1 = 8k+1; h^6: d-1 = 4k
        P1, P2, P3, P4, P5, P6 = 6*d-1, 5*d-1, 4*d-1, 3*d-1, 2*d-1, d-1

        unpinned_hist = {}
        d_ns_found = {}
        tested = 0
        while tested < trials:
            u_inv = make_shell_k_u_inv(k, N, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
            if kk != k:
                continue
            base = solve_eq1_base(u_inv, k, tau, pi, N)
            if base is None:
                continue
            tested += 1
            x1_0, x2_0, y1_0 = base
            pi_u = pi >> d
            inv_pi_u = bpinv(pi_u, P + 2)
            inv_pi2 = bpsq(inv_pi_u, P + 2)
            inv_pi4 = bpsq(inv_pi2, P + 2)
            inv_pi6 = bpmul(inv_pi4, inv_pi2, P + 2)
            inv_pi5 = bpmul(inv_pi4, inv_pi_u, P + 2)
            inv_pi3 = bpmul(inv_pi2, inv_pi_u, P + 2)

            # Linearized fiber basis (for quadratic core anatomy of t*h^3/pi^4 + t*h^5/pi^2 + t*h^6/pi)
            Q0 = (bppow8(x2_0, N) ^ (bppow4(x1_0, N) << 3)) & bmask(N)
            invQ0 = bpinv(Q0, H_prec)
            W0 = bpmul(u_inv, invQ0, H_prec)
            c1 = bpmul(W0, invQ0, H_prec)
            c2 = bpmul(bpmul(c1, invQ0, H_prec), bpsq(pi, H_prec), H_prec)

            basis_h = [1]
            for j in range(n_tx1):
                D = (1 << (4 * j + 1)) & bmask(H_prec)
                rhs = (bpmul(c1, D, H_prec) ^ bpmul(c2, bpsq(D, H_prec), H_prec)) & bmask(H_prec)
                basis_h.append(bhensel_wp(rhs, H_prec))
            for j in range(n_tx2):
                D = (1 << (8 * j + 6)) & bmask(H_prec)
                rhs = (bpmul(c1, D, H_prec) ^ bpmul(c2, bpsq(D, H_prec), H_prec)) & bmask(H_prec)
                basis_h.append(bhensel_wp(rhs, H_prec))

            y2 = bpsq(y1_0, H_prec)
            y4 = bpsq(y2, H_prec)
            y6 = bpmul(y4, y2, H_prec)
            y5 = bpmul(y4, y1_0, H_prec)
            y3 = bpmul(y2, y1_0, H_prec)

            c_l1 = bpmul(y6, inv_pi6, H_prec)
            c_l2 = bpmul(y5, inv_pi5, H_prec)
            c_l3 = bpmul(y4, inv_pi4, H_prec)
            c_l4 = bpmul(y3, inv_pi3, H_prec)
            c_l5 = bpmul(y2, inv_pi2, H_prec)
            c_l6 = bpmul(y1_0, inv_pi_u, H_prec)

            m_full = len(basis_h)
            L_full = []
            for h in basis_h:
                h2 = bpsq(h, H_prec)
                h4 = bpsq(h2, H_prec)
                v = as_obs_bits(bpmul(c_l1, h, P1+1), P1)
                v ^= as_obs_bits(bpmul(c_l2, h2, P2+1), P2)
                v ^= as_obs_bits(bpmul(c_l3, bpmul(h2, h, P3+1), P3+1), P3)
                v ^= as_obs_bits(bpmul(c_l4, h4, P4+1), P4)
                v ^= as_obs_bits(bpmul(c_l5, bpmul(h4, h, P5+1), P5+1), P5)
                v ^= as_obs_bits(bpmul(c_l6, bpmul(h4, h2, P6+1), P6+1), P6)
                L_full.append(v & active_mask)

            # Bilinear polarization of (c_l3*h^3 + c_l5*h^5 + c_l6*h^6):
            # (u+v)^3 -> u^2 v + u v^2; (u+v)^5 -> u^4 v + u v^4; (u+v)^6 -> u^4 v^2 + u^2 v^4
            B_mat = [[0] * m_full for _ in range(m_full)]
            B_vecs = []
            nonrad = []
            rad = []
            for i in range(m_full):
                u = basis_h[i]
                u2 = bpsq(u, P3+1)
                u4 = bpsq(u2, P5+1)
                has_e = False
                for j in range(m_full):
                    if i == j:
                        continue
                    if i < j:
                        v = basis_h[j]
                        v2 = bpsq(v, P3+1)
                        v4 = bpsq(v2, P5+1)
                        b3 = (bpmul(u2, v, P3+1) ^ bpmul(u, v2, P3+1)) & bmask(P3+1)
                        b5 = (bpmul(u4, v, P5+1) ^ bpmul(u, v4, P5+1)) & bmask(P5+1)
                        b6 = (bpmul(u4, v2, P6+1) ^ bpmul(u2, v4, P6+1)) & bmask(P6+1)
                        bv = (as_obs_bits(bpmul(c_l3, b3, P3+1), P3) ^
                              as_obs_bits(bpmul(c_l5, b5, P5+1), P5) ^
                              as_obs_bits(bpmul(c_l6, b6, P6+1), P6)) & active_mask
                        B_mat[i][j] = B_mat[j][i] = bv
                        if bv:
                            B_vecs.append(bv)
                    if B_mat[i][j]:
                        has_e = True
                (nonrad if has_e else rad).append(i)

            rad_and_B = [L_full[i] for i in rad] + B_vecs
            _, rb_pivs = gf2_span(rad_and_B)
            lin_duals = gf2_dual_basis(rb_pivs, A_k)
            cols_nr = []
            for ii in nonrad:
                col = 0
                for r, ell in enumerate(lin_duals):
                    if pop_par(ell & L_full[ii]):
                        col |= 1 << r
                cols_nr.append(col)
            rk = gf2_span(cols_nr)[0]
            unp = len(nonrad) - rk
            unpinned_hist[unp] = unpinned_hist.get(unp, 0) + 1

            if tested <= 4:
                _, r_pivs = gf2_span([L_full[i] for i in rad])
                duals_r = gf2_dual_basis(r_pivs, A_k)
                n_nr = len(nonrad)
                M_q = len(duals_r)
                base_polys = []
                for r, ell in enumerate(duals_r):
                    p = set()
                    for a, ii in enumerate(nonrad):
                        if pop_par(ell & L_full[ii]):
                            p.add(1 << a)
                    for a in range(n_nr):
                        for b in range(a + 1, n_nr):
                            if pop_par(ell & B_mat[nonrad[a]][nonrad[b]]):
                                p.add((1 << a) | (1 << b))
                    if p:
                        base_polys.append(p)
                triv, rem_hom, avars, rds, rsizes = bpoly_elim_linear(base_polys, n_nr)
                if triv or not avars:
                    d_ns_found[(0, 0, "hom_elim", rds, tuple(rsizes))] = d_ns_found.get((0, 0, "hom_elim", rds, tuple(rsizes)), 0) + 1
                    continue
                n_u = len(avars)
                M_u = len(rem_hom)
                d_ns_found[(n_u, M_u, "surv", rds, tuple(rsizes))] = d_ns_found.get((n_u, M_u, "surv", rds, tuple(rsizes)), 0) + 1

        print(f"  [B1 Core k={k}] n_nr={len(nonrad)}, unpinned_after_AnnB={unpinned_hist}", flush=True)
        if d_ns_found:
            print(f"    -> B1 k={k} multi-round linear elim (n_u, M_u, status, rds, rsizes): {d_ns_found}", flush=True)

def run_part3():
    print("\n" + "=" * 78)
    print("PART 3: EXACT NULLSTELLENSATZ / PC / GROEBNER AUDIT OF SPECIMEN C3 & B1")
    print("=" * 78)
    rng = random.Random(801)
    audit_specimen_C3(2, max_balls=128, max_fooled_audit=12, rng=rng)
    audit_specimen_C3(3, max_balls=192, max_fooled_audit=12, rng=rng)
    audit_specimen_C3(4, max_balls=256, max_fooled_audit=12, rng=rng)
    audit_specimen_C3(5, max_balls=256, max_fooled_audit=12, rng=rng)
    audit_C3_linear_pinning(list(range(1, 11)), trials_per_k=16, rng=rng)
    audit_B1_k2_quadratic_core(trials=12, rng=rng)
    audit_specimen_B1_k1(max_balls=128, max_fooled_audit=16, rng=rng)

if __name__ == "__main__":
    t0 = time.time()
    run_part1()
    run_part2()
    run_part3()
    print(f"Elapsed: {time.time() - t0:.2f}s")
