#!/usr/bin/env python3
"""
Swarm Run 6 — Hostile Falsifier Audit (Complete Exact Zero-Float Suite):
  Suite 1: Attack 1A — V_a^(A8) at M = 3 (even d = 4k+2): Exact Y-elim, overlap,
           exact analytic infinite non-open tower on L_3, and multi-stratum overlap off L_3.
  Suite 2: Attack 1B — V_a^(A8) at M = 5 (odd d = 4k+3): Exact Y-elim, overlap,
           exact infinite non-open tower on L_5, and multi-stratum simultaneous activity off L_5.
  Suite 3: Attack 2A — Non-Additive Surface V_a^(M8) at M = 1 (d = 4k+1):
           Non-additivity of S_N, constant-depth-4 two-branch anchor failure (v(y1-y2)=4 << 2k+1),
           exact linear-span Fredholm duality falsification at k=2 (d=9), and shell anatomy.
  Suite 4: Attack 2B — Coupled 2-Stage Witt Surface V_a^(W2) (corrected tau^6 = t^(12k+6)),
           Coupled Cubic-Feedback Surface V_a^(W2_cub) at M=1,
           and Non-Additive Degree-4 Wild Surfaces V_a^(D4_cub) (on A8 and on B8).

Pure int / Fraction arithmetic — ZERO FLOATS.
"""

from fractions import Fraction
import time

# ==============================================================================
# Core exact F_2[[t]] / F_2((t)) bitmask arithmetic (zero floats)
# ==============================================================================

def mask(n: int) -> int:
    return (1 << n) - 1 if n > 0 else 0

def mul(a: int, b: int, n: int) -> int:
    m = mask(n)
    a &= m
    b &= m
    res = 0
    while b:
        lsb = b & -b
        shift = lsb.bit_length() - 1
        res ^= (a << shift)
        b ^= lsb
    return res & m

def sq(a: int, n: int) -> int:
    res = 0
    i = 0
    while a and (2 * i < n):
        if a & 1:
            res |= 1 << (2 * i)
        a >>= 1
        i += 1
    return res

def pow4(a: int, n: int) -> int:
    return sq(sq(a, (n + 1) // 2), n)

def pow8(a: int, n: int) -> int:
    return sq(pow4(a, (n + 1) // 2), n)

def inv(a: int, n: int) -> int:
    assert a & 1, "not a unit"
    res = 1
    k = 1
    while k < n:
        k2 = min(2 * k, n)
        err = 1 ^ mul(a, res, k2)
        res = (res ^ mul(res, err, k2)) & mask(k2)
        k = k2
    return res

def val(a: int, cap: int = 999) -> int:
    if a == 0:
        return cap
    return (a & -a).bit_length() - 1

def cartier_split(a: int, n: int):
    """Return (a0, a1) with a = a0^2 + t*a1^2 mod t^n."""
    a0 = 0
    a1 = 0
    for i in range(0, n, 2):
        if (a >> i) & 1:
            a0 |= 1 << (i // 2)
    for i in range(1, n, 2):
        if (a >> i) & 1:
            a1 |= 1 << (i // 2)
    return a0, a1

def as_obstruction_bits(num: int, deg_pole: int) -> int:
    coeffs = [(num >> (deg_pole - e)) & 1 for e in range(deg_pole + 1)]
    for e in range(deg_pole, 1, -1):
        if (e & 1) == 0 and coeffs[e]:
            coeffs[e // 2] ^= 1
            coeffs[e] = 0
    out = 0
    if coeffs[0]:
        out |= 1
    for e in range(1, deg_pole + 1, 2):
        if coeffs[e]:
            out |= 1 << e
    return out

def in_wp(num: int, deg_pole: int) -> bool:
    return as_obstruction_bits(num, deg_pole) == 0

def solve_wp_ring(rhs: int, prec: int) -> int:
    """Solve z^2 + z = rhs in t*R (prec bits), returning z with z_0 = 0."""
    # Since rhs in t*R (bit 0 = 0), z = sum_{j>=0} rhs^(2^j) mod t^prec
    z = 0
    cur = rhs & mask(prec)
    assert (cur & 1) == 0
    while cur:
        z ^= cur
        cur = sq(cur, prec)
    return z & mask(prec)

def solve_as_exact(num: int, deg_pole: int, prec_pos: int):
    """
    Solve Z^2 + Z = num / t^deg_pole in F_2((t)), returning the two roots as
    (Z_shifted, pole_shift) where Z = Z_shifted / t^pole_shift mod t^prec_pos,
    or None if not in wp(K).
    Specifically, pole_shift = (deg_pole + 1) // 2 (wait: exact pole of Z is deg_pole // 2 if deg_pole even).
    Here we return both solutions Z_num mod t^(pole_shift + prec_pos) where Z = Z_num / t^pole_shift.
    """
    if not in_wp(num, deg_pole):
        return None
    # Reduce poles iteratively: if f has pole at -2m, add t^(-m) to Z and replace t^(-2m) by t^(-m)
    P = deg_pole // 2
    total_prec = P + prec_pos
    # Represent current f = f_bits / t^deg_pole (with deg_pole + prec_pos bits)
    N_f = deg_pole + prec_pos
    f = num & mask(N_f)
    Z_neg = 0  # bits for Z_num = sum c_i t^i where bit i corresponds to t^(i - P)
    # Process negative poles from -deg_pole up to -1
    for e in range(deg_pole, 0, -1):
        bit_pos = deg_pole - e
        if (f >> bit_pos) & 1:
            assert (e & 1) == 0, "odd pole survived!"
            m = e // 2
            # Add t^(-m) to Z => bit (P - m) in Z_neg
            Z_neg ^= 1 << (P - m)
            # Subtract t^(-2m) + t^(-m) from f
            f ^= 1 << (deg_pole - 2 * m)
            f ^= 1 << (deg_pole - m)
    # Now f has only nonnegative powers: f_pos = f >> deg_pole
    f_pos = f >> deg_pole
    assert (f_pos & 1) == 0, "const term nonzero!"
    z_pos = solve_wp_ring(f_pos, prec_pos)
    Z0 = Z_neg ^ (z_pos << P)
    Z1 = Z0 ^ (1 << P)  # Z + 1
    return P, Z0 & mask(total_prec), Z1 & mask(total_prec)

def f2_rank(vecs: list[int]) -> int:
    basis = {}
    for v in vecs:
        x = v
        while x:
            b = x.bit_length() - 1
            if b in basis:
                x ^= basis[b]
            else:
                basis[b] = x
                break
    return len(basis)

def f2_basis(vecs: list[int]) -> list[int]:
    basis = []
    for v in vecs:
        x = v
        for b in basis:
            if (x ^ b) < x:
                x ^= b
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return basis

def in_span(vec: int, basis: list[int]) -> bool:
    x = vec
    for b in basis:
        if (x ^ b) < x:
            x ^= b
    return x == 0

# ==============================================================================
# SUITE 1: Attack 1A — V_a^(A8) at M = 3 (EVEN d = 4k+2, tau = t^(2k+1))
# ==============================================================================

def direct_solvable_a8_d(u_inv: int, d: int) -> bool:
    N = 2 * d + 1
    m = mask(N)
    u_inv &= m
    allowed = 0
    for i in range(N):
        if (i % 8 == 0) or (i >= 3 and (i - 3) % 4 == 0):
            allowed |= 1 << i
    forb = m ^ allowed
    for r in range(1 << d):
        y = 1 | (r << 1)
        w = (sq(y, N) ^ (y << d) ^ (1 << (2 * d))) & m
        q = mul(u_inv, inv(w, N), N)
        if (q & forb) == 0:
            return True
    return False

def exact_y_elim_m3(u_inv: int, k: int) -> bool:
    d = 4 * k + 2
    N = 2 * d + 1
    M = 4 * k + 3
    A0, A1 = cartier_split(u_inv, N)
    ratio = mul(A1, inv(A0, M), M)
    C0, C1 = cartier_split(ratio, M)
    if val(C0, M) < k + 1:
        return False
    mM = mask(M)
    for rW in range(1 << k):
        W = 1 | (rW << 1)
        W4 = pow4(W, M)
        for delta in range(1 << (k + 1)):
            X = (C1 ^ (delta << k)) & mM
            X2 = sq(X, M)
            X4 = sq(X2, M)
            denom_inv = inv(1 ^ ((X4 << 3) & mM), M)
            numP = A0 ^ ((mul(A1, X2, M) << 2) & mM)
            P = mul(mul(W4, numP, M), denom_inv, M)
            numQ = A1 ^ ((mul(A0, X2, M) << 1) & mM)
            Q = mul(mul(W4, numQ, M), denom_inv, M)
            Q_shift = Q >> (2 * k + 1)
            num_as = (P ^ ((sq(Q_shift, M) << 1) & mM) ^ (1 << (4 * k + 2))) & mM
            if in_wp(num_as, 4 * k + 2):
                return True
    return False

def suite1_m3():
    print("=" * 74)
    print("SUITE 1: Attack 1A — V_a^(A8) at M = 3 (EVEN d = 4k+2, tau = t^(2k+1))")
    print("=" * 74)
    mism0 = sum(
        1 for r in range(16)
        if direct_solvable_a8_d(1 | (r << 1), 2) != exact_y_elim_m3(1 | (r << 1), 0)
    )
    print(f"[k=0, d=2] Exact Y-elim vs direct (16/16 exhaustive): mism = {mism0}/16")

    # Exhaustive mod t^13 (4096 balls)
    mism1 = chk1 = s2 = s6 = s26 = s6n2 = 0
    for r in range(4096):
        u_inv = 1 | (r << 1)
        i2 = exact_y_elim_m3(u_inv, 0)
        i6 = exact_y_elim_m3(u_inv, 1)
        if chk1 < 128:
            A0, A1 = cartier_split(u_inv, 13)
            C0, _ = cartier_split(mul(A1, inv(A0, 7), 7), 7)
            if val(C0, 7) >= 2:
                if direct_solvable_a8_d(u_inv, 6) != i6:
                    mism1 += 1
                chk1 += 1
        s2 += i2; s6 += i6; s26 += (i2 and i6); s6n2 += (i6 and not i2)
    print(f"[k=1, d=6] Exact Y-elim vs direct ({chk1} v(C0)>=2 balls): mism = {mism1}/{chk1}")
    print(f"[mod t^13 (4096 balls)] |S_2|={s2}, |S_6|={s6}, |S_2 & S_6|={s26}, |S_6 \\ S_2|={s6n2}")

    # Verify analytic infinite non-open tower on L_3:
    # u_inf = 1 (universally empty all k>=0); u_m = 1 + t^(16m+4) = (1 + t^(8m+2))^2
    # empty at all k' < 2m, solvable at k = 2m (d = 8m+2)!
    print("\n--- Analytic Infinite Non-Open Tower on L_3: u_m^(-1) = 1 + t^(16m+4) -> 1 ---")
    for m_idx in range(3):  # m = 0, 1, 2 => k = 0, 2, 4 (d = 2, 10, 18)
        k_targ = 2 * m_idx
        u_m = 1 | (1 << (16 * m_idx + 4))
        res_k = [exact_y_elim_m3(u_m, k) for k in range(k_targ + 1)]
        print(f"  m={m_idx} (u_m^-1 = 1 + t^{16*m_idx+4:2d}, target k={k_targ}, d={4*k_targ+2:2d}): "
              f"k=0..{k_targ} -> {res_k}")
    u_inf_res = [exact_y_elim_m3(1, k) for k in range(5)]
    print(f"  u_inf^-1 = 1 (k=0..4, d=2..18): {u_inf_res} (proved empty ALL k in Gamma_E!)")

    # Check the 4 mysterious empty L_3 points with c_6(A0)=1, c_2(A0)=0!
    print("\n--- Inspecting L_3 (256 A0 x 4 C1 = 1024 pts) vs 4-Cartier f_2 = lambda_2^(4)(A0) ---")
    N_lim = 29
    f2_zero_sol = 0
    f2_nz_emp = []
    new_at = [0] * 4
    for rA in range(256):
        A0 = 1 | (rA << 1)
        A0_sq = sq(A0, N_lim)
        # f2 = lambda_2^(4)(A0): bits 2, 6, 10, ...
        f2_bits = (((A0 >> 2) & 1) | (((A0 >> 6) & 1) << 1))
        for C1 in range(4):
            u_inv = mul(A0_sq, 1 ^ ((pow4(C1, N_lim) << 3) & mask(N_lim)), N_lim)
            first = None
            for k in range(4):
                if exact_y_elim_m3(u_inv, k):
                    if first is None:
                        first = k
                        new_at[k] += 1
                    break
            if f2_bits == 0 and first is not None:
                f2_zero_sol += 1
            if f2_bits != 0 and first is None:
                f2_nz_emp.append((A0, C1, f2_bits))
    print(f"  L_3 first-solved k=0..3: {new_at}")
    print(f"  f2(A0)==0 (mod t^2) solved at k<=3: {f2_zero_sol} (expected 0!)")
    print(f"  f2(A0)!=0 (c2=0, c6=1) STILL EMPTY at k<=3: {len(f2_nz_emp)} pts -> {f2_nz_emp[:8]}")
    # Check if those 4 points solve at k=4 (d=18)!
    if f2_nz_emp:
        k4_hits = 0
        for A0, C1, _ in f2_nz_emp:
            u_inv = mul(sq(A0, 37), 1 ^ ((pow4(C1, 37) << 3) & mask(37)), 37)
            if exact_y_elim_m3(u_inv, 4):
                k4_hits += 1
        print(f"  Of those {len(f2_nz_emp)} pts with c2=0,c6=1, solved at k=4 (d=18): {k4_hits}")
        # Check WHICH odd pole kills them at k=1 (d=6)!
        A0_ex, C1_ex, _ = f2_nz_emp[0]
        print(f"  Example f2!=0 empty point: A0 = 0b{A0_ex:b} ({A0_ex}), C1 = {C1_ex}")

    # Test simultaneous multi-stratum activity off L_3: v(C0) = m+1 for m=0,1,2,3!
    print("\n--- Multi-Stratum Simultaneous Activity Off L_3: v(C0) = m+1 (cap k <= m) ---")
    # Fix C0 = t^(m+1), scan 128 varied (A0, C1) with C0 fixed
    for m_cap in range(4):
        C0 = 1 << (m_cap + 1)
        N_t = 8 * m_cap + 5
        M_t = 4 * m_cap + 3
        sol_k = [0] * (m_cap + 1)
        new_k = [0] * (m_cap + 1)
        ov_any = 0
        emp = 0
        for idx in range(128):
            A0 = 1 | (((idx * 29 + 7) & 0x1FF) << 1)
            C1 = (idx * 13 + 3) & 0x7
            ratio = (sq(C0, M_t) ^ ((sq(C1, M_t) << 1) & mask(M_t))) & mask(M_t)
            A1 = mul(A0, ratio, M_t)
            u_inv = (sq(A0, N_t) ^ ((sq(A1, N_t) << 1) & mask(N_t))) & mask(N_t)
            hits = []
            for k in range(m_cap + 1):
                if exact_y_elim_m3(u_inv, k):
                    sol_k[k] += 1
                    hits.append(k)
            if not hits:
                emp += 1
            else:
                new_k[hits[0]] += 1
                if len(hits) >= 2:
                    ov_any += 1
        print(f"  v(C0)={m_cap+1} (cap k<={m_cap}): |S_d|={sol_k}, new={new_k}, multi-hit={ov_any}, empty={emp}/128")

# ==============================================================================
# SUITE 2: Attack 1B — V_a^(A8) at M = 5 (ODD d = 4k+3, rho = t^(2k+1))
# ==============================================================================

def exact_y_elim_m5(u_inv: int, k: int) -> bool:
    d = 4 * k + 3
    N = 2 * d + 1
    M = 4 * k + 4
    A0, A1 = cartier_split(u_inv, N)
    ratio = mul(A1, inv(A0, M), M)
    C0, C1 = cartier_split(ratio, M)
    if val(C0, M) < k + 1:
        return False
    mM = mask(M)
    for rW in range(1 << k):
        W = 1 | (rW << 1)
        W4 = pow4(W, M)
        for rD in range(1 << k):
            delta = 1 | (rD << 1)
            X = (C1 ^ (delta << k)) & mM
            X2 = sq(X, M)
            X4 = sq(X2, M)
            denom_inv = inv(1 ^ ((X4 << 3) & mM), M)
            numP = A0 ^ ((mul(A1, X2, M) << 2) & mM)
            P = mul(mul(W4, numP, M), denom_inv, M)
            numQ = A1 ^ ((mul(A0, X2, M) << 1) & mM)
            Q = mul(mul(W4, numQ, M), denom_inv, M)
            y0 = Q >> (2 * k + 1)
            num_as = (P ^ sq(y0, M) ^ (1 << (4 * k + 3))) & mM
            if in_wp(num_as, 4 * k + 3):
                return True
    return False

def suite2_m5():
    print("\n" + "=" * 74)
    print("SUITE 2: Attack 1B — V_a^(A8) at M = 5 (ODD d = 4k+3, rho = t^(2k+1))")
    print("=" * 74)
    mism0 = sum(
        1 for r in range(64)
        if direct_solvable_a8_d(1 | (r << 1), 3) != exact_y_elim_m5(1 | (r << 1), 0)
    )
    print(f"[k=0, d=3] Exact Y-elim vs direct (64/64 exhaustive): mism = {mism0}/64")

    mism1 = chk1 = s3 = s7 = s37 = s7n3 = 0
    for r in range(16384):
        u_inv = 1 | (r << 1)
        i3 = exact_y_elim_m5(u_inv, 0)
        i7 = exact_y_elim_m5(u_inv, 1)
        if chk1 < 64:
            A0, A1 = cartier_split(u_inv, 15)
            C0, _ = cartier_split(mul(A1, inv(A0, 8), 8), 8)
            if val(C0, 8) >= 2:
                if direct_solvable_a8_d(u_inv, 7) != i7:
                    mism1 += 1
                chk1 += 1
        s3 += i3; s7 += i7; s37 += (i3 and i7); s7n3 += (i7 and not i3)
    print(f"[k=1, d=7] Exact Y-elim vs direct ({chk1} v(C0)>=2 balls): mism = {mism1}/{chk1}")
    print(f"[mod t^15 (16384 balls)] |S_3|={s3}, |S_7|={s7}, |S_3 & S_7|={s37}, |S_7 \\ S_3|={s7n3}")

    # Check analytic infinite non-open tower on L_5!
    # Look at u_inf^-1 = (1 + t^2)^2 = 1 + t^4 (A0 = 1 + t^2, A1 = 0):
    # At stratum k: P = W^4 A0 / (1 + t^(4k+3) delta^4) == W^4 A0 (1 + t^(4k+3)) mod t^(4k+4)
    # y0 = W^4 A0 delta^2 / (1 + t^(4k+3) delta^4) == W^4 A0 delta^2 mod t^(2k+3), so y0^2 == W^8 A0^2 delta^4 mod t^(4k+4).
    # Notice P + y0^2 + t^(4k+3) mod t^(4k+4) has t^(4k+3) coeff = c_(4k+3)(W^4 A0) + 1 + 1 = c_(4k+3)(W^4 A0)!!
    # WAIT: 1 + t^(4k+3) from denom cancels the "+1" in (P+y0^2)/t^(4k+3) + 1!!
    # Check A0 = 1 + t^2 (all bits in {0, 2}, so lambda_3^(4)(A0) = 0!):
    # Then c_(4k+3)(W^4 A0) = 0 ALWAYS, wait: that makes const term 0! What kills A0 = 1 + t^2?
    # Let's check A0 = 1 + t^2, A0 = 1 + t + t^2, etc. at k = 0..4!
    print("\n--- Testing L_5 (A1 = 0) Empty Points & Approximants at k = 0..4 (d = 3..19) ---")
    for name, A0 in [("1", 1), ("1+t", 3), ("1+t^2", 5), ("1+t+t^2", 7), ("1+t^3", 9), ("1+t+t^3", 11)]:
        u_inv = sq(A0, 39)
        res = [exact_y_elim_m5(u_inv, k) for k in range(5)]
        print(f"  A0 = {name:8s}: k=0..4 (d=3,7,11,15,19) -> {res}")

    # Check A0 = 1 + t^2 + t^(4k+3): does it fail k' < k and solve at k?!
    print("\n--- Analytic Infinite Non-Open Tower on L_5: A0_k = 1 + t^2 + t^(4k+3) -> 1 + t^2 ---")
    for k_t in range(5):
        A0 = 5 | (1 << (4 * k_t + 3))
        u_inv = sq(A0, 39)
        res = [exact_y_elim_m5(u_inv, k) for k in range(k_t + 1)]
        print(f"  k_target={k_t} (A0 = 1+t^2+t^{4*k_t+3:2d}, d={4*k_t+3:2d}): k=0..{k_t} -> {res}")

    # Test simultaneous multi-stratum activity off L_5: v(C0) = m+1 for m=0,1,2,3!
    print("\n--- Multi-Stratum Simultaneous Activity Off L_5: v(C0) = m+1 (cap k <= m) ---")
    for m_cap in range(4):
        C0 = 1 << (m_cap + 1)
        N_t = 8 * m_cap + 7
        M_t = 4 * m_cap + 4
        sol_k = [0] * (m_cap + 1)
        new_k = [0] * (m_cap + 1)
        ov_any = 0
        emp = 0
        for idx in range(128):
            A0 = 1 | (((idx * 29 + 7) & 0x1FF) << 1)
            C1 = (idx * 13 + 3) & 0x7
            ratio = (sq(C0, M_t) ^ ((sq(C1, M_t) << 1) & mask(M_t))) & mask(M_t)
            A1 = mul(A0, ratio, M_t)
            u_inv = (sq(A0, N_t) ^ ((sq(A1, N_t) << 1) & mask(N_t))) & mask(N_t)
            hits = []
            for k in range(m_cap + 1):
                if exact_y_elim_m5(u_inv, k):
                    sol_k[k] += 1
                    hits.append(k)
            if not hits:
                emp += 1
            else:
                new_k[hits[0]] += 1
                if len(hits) >= 2:
                    ov_any += 1
        print(f"  v(C0)={m_cap+1} (cap k<={m_cap}): |S_d|={sol_k}, new={new_k}, multi-hit={ov_any}, empty={emp}/128")

# ==============================================================================
# SUITE 3: Attack 2A — Non-Additive Surface V_a^(M8) at M = 1 (d = 4k+1)
# M8(X1, X2) = X1^4 + t X2^8 + t^3 X1^2 X2^4 => Q_unit = x2^8 + t^3 x1^4 + t^4 x1^2 x2^4
# ==============================================================================

def m8_image_set(N: int) -> set[int]:
    m = mask(N)
    b2 = max(1, (N - 4 + 3) // 4, (N + 7) // 8)
    b1 = max(0, (N - 4 + 1) // 2, (N - 3 + 3) // 4)
    S = set()
    for r2 in range(1 << (b2 - 1)):
        x2 = 1 | (r2 << 1)
        x2_4 = pow4(x2, N)
        x2_8 = sq(x2_4, N)
        for x1 in range(1 << b1):
            x1_2 = sq(x1, N)
            x1_4 = sq(x1_2, N)
            S.add((x2_8 ^ ((x1_4 << 3) & m) ^ ((mul(x1_2, x2_4, N) << 4) & m)) & m)
    return S

def m8_exact_y_elim_fast(u_inv: int, k: int):
    """
    Fast exact Y-elimination for M8 at M=1, d=4k+1, k >= 1.
    Finds all solutions (X mod t^(4k), W mod t^(k+1), L mod t^(4k+2)) with v(Q_num) == 2k.
    Uses recursive 2-adic/t-adic lifting of Q_num = A1(1 + t^2 X) + t A0 X^2 == 0 mod t^(2k)!
    """
    d = 4 * k + 1
    N = 2 * d + 1
    M = 4 * k + 2
    mM = mask(M)
    A0, A1 = cartier_split(u_inv, N)
    if (A1 & 1) != 0:
        return False, []
    # Find all X mod t^(2k) solving A1(1 + t^2 X) + t A0 X^2 == 0 mod t^(2k)
    # Build bit-by-bit in X: note bit j of X first enters t A0 X^2 at 2j+1 and t^2 A1 X at j+2+v(A1) >= j+3.
    # For k <= 3: 2k <= 6, so brute over X mod t^(2k) is <= 64 values!
    valid_low = []
    m2k = mask(2 * k)
    for xl in range(1 << (2 * k)):
        qn = (mul(A1, 1 ^ ((xl << 2) & m2k), 2 * k) ^ ((mul(A0, sq(xl, 2 * k), 2 * k) << 1) & m2k)) & m2k
        if qn == 0:
            valid_low.append(xl)
    if not valid_low:
        return False, []
    # Wait: for k=3 (M=14), hi_bits = 4k - 2k = 6 (64 values), W has 8 values => 64*8 per valid_low -> fast!
    sols = []
    hi_bits = 2 * k
    for xl in valid_low:
        for xh in range(1 << hi_bits):
            X = xl | (xh << (2 * k))
            X2 = sq(X, M)
            X4 = sq(X2, M)
            Q_num = (mul(A1, 1 ^ ((X << 2) & mM), M) ^ ((mul(A0, X2, M) << 1) & mM)) & mM
            if val(Q_num, M) != 2 * k:
                continue
            denom_inv = inv(1 ^ ((X4 << 3) & mM) ^ ((X2 << 4) & mM), M)
            P_num = (mul(A0, 1 ^ ((X << 2) & mM), M) ^ ((mul(A1, X2, M) << 2) & mM)) & mM
            P_base = mul(P_num, denom_inv, M)
            Q_base = mul(Q_num, denom_inv, M)
            for rW in range(1 << k):
                W = 1 | (rW << 1)
                W4 = pow4(W, M)
                P = mul(W4, P_base, M)
                Q = mul(W4, Q_base, M)
                y0 = Q >> (2 * k)
                num_as = (P ^ sq(y0, M) ^ (1 << (4 * k + 1))) & mM
                if in_wp(num_as, 4 * k + 1):
                    sols.append((X, W, P))
    return len(sols) > 0, sols

def suite3_m8():
    print("\n" + "=" * 74)
    print("SUITE 3: Attack 2A — Non-Additive V_a^(M8) (x2^8 + t^3 x1^4 + t^4 x1^2 x2^4)")
    print("=" * 74)
    # 3A: Exact non-additivity growth through N = 19 (k = 2, d = 9)
    for N in [9, 11, 13, 15, 17]:
        S = m8_image_set(N)
        rk = f2_rank([s ^ 1 for s in S])
        print(f"  N={N:2d}: |S_N|={len(S):5d}, |span(S_N)|=2^{rk}={1<<rk:5d}, density={Fraction(len(S), 1<<rk)}")

    # 3B: CRITICAL TEST — Constant-Depth-4 Anchor Failure at k = 2 (d=9) AND k = 3 (d=13)!
    # Take u_inv with A0 = 1, A1 = t * (1 + t^2 * alpha_hi) where X^2 + t^2 (A1/(t A0)) X + A1/(t A0) = 0 SPLITS!
    # Specifically, pick an exact root X* = 1 + t^2 * ... and set A1 = t * A0 * X*^2 / (1 + t^2 X*)!
    # Wait: if A1 = t * A0 * X*^2 / (1 + t^2 X*) + t^(2k) * B (exact shell k!),
    # then X^2 + t^2 (A1/(t A0)) X + A1/(t A0) == 0 mod t^(2k) has TWO roots:
    #   X_1 = X*  AND  X_2 = X* + t^2 * (A1/(t A0)) = X* + t^2 + O(t^3)!!
    # So v(X_1 - X_2) = 2 (CONSTANT!), which gives v(L_1 - L_2) = v(t^2 (X_1 - X_2)) = 4 (CONSTANT!) for ALL k >= 2!!
    print("\n--- Testing Constant-Depth-4 Two-Branch Anchor Failure on V_a^(M8) at k=2, 3 ---")
    for k in [2, 3]:
        d = 4 * k + 1
        N = 2 * d + 1
        M = 4 * k + 2
        mM = mask(M)
        two_branch_hits = 0
        min_L_diff_val = 999
        sample_pair = None
        for idx in range(64):
            A0 = 1 | (((idx * 17 + 3) & 0x3F) << 1)
            Xstar = 1 | (((idx * 5 + 1) & 0xF) << 1)
            # Exact separable-quadratic point + t^(2k) perturbation so v(Q_num) = 2k!
            # Wait: check! A1_exact = t A0 Xstar^2 / (1 + t^2 Xstar)
            A1_ex = mul(mul(A0, sq(Xstar, M), M) << 1, inv(1 ^ ((Xstar << 2) & mM), M), M)
            # Perturb A1 by t^(2k) * (1 + ...) so Q_num(Xstar) = t^(2k) * unit!
            A1 = (A1_ex ^ (1 << (2 * k))) & mM
            u_inv = (sq(A0, N) ^ ((sq(A1, N) << 1) & mask(N))) & mask(N)
            ok, sols = m8_exact_y_elim_fast(u_inv, k)
            if ok:
                # Distinct L mod t^(2k+1) (half-depth!)
                Ls_half = sorted(set(s[2] & mask(2 * k + 1) for s in sols))
                if len(Ls_half) >= 2:
                    two_branch_hits += 1
                    dv = val(Ls_half[0] ^ Ls_half[1], 2 * k + 1)
                    if dv < min_L_diff_val:
                        min_L_diff_val = dv
                        sample_pair = (A0, A1, Ls_half[0], Ls_half[1], dv)
        print(f"  [k={k}, d={d:2d}, half-depth 2k+1={2*k+1}] Solvable balls with >=2 distinct half-depth anchors: "
              f"{two_branch_hits}/64, min v(L1 - L2) = {min_L_diff_val} (vs required {2*k+1}!)")
        if sample_pair:
            print(f"    Witness: A0={sample_pair[0]}, L1^L2 = 0b{sample_pair[2]^sample_pair[3]:b}, v(L1-L2) = {sample_pair[4]}")

    # 3C: CRITICAL TEST — Does LINEAR-SPAN FREDHOLM DUALITY FAIL on V_a^(M8) at k = 2 (d = 9, N = 19)?!
    # At N = 19, span_F2(S_19) is the linear span of {x2^8 + t^3 x1^4 + t^4 x1^2 x2^4 mod t^19}.
    # Wait: what bits are in span_F2(S_19)?
    # Let's compute the exact basis of span_F2(S_19) directly (fast: b2 = 4 -> 8 x2's, b1 = 8 -> 256 x1's => only 2048 pairs!).
    S19 = m8_image_set(19)
    basis_S19 = f2_basis([1] + [s ^ 1 for s in S19])
    # Wait: how big is S19 vs span(S19)?
    print(f"\n[M8 at k=2, d=9, N=19] |S_19|={len(S19)}, |span_F2(S_19)|=2^{len(basis_S19)-1}={1<<(len(basis_S19)-1)} "
          f"(affine), density={Fraction(len(S19), 1<<(len(basis_S19)-1))}")
    # Check empty balls at k=2 (with v(Q_num) == 4 achievable, so shell k=2 is the active shell!):
    # If an EMPTY ball u_inv has SOME y in R^x such that u_inv * w(y)^(-1) in span_F2(S_19),
    # then NO Fredholm dual g orthogonal to S_19 can separate it from S_19 * W_9!!
    # Even sharper: check locally around the two anchors L1, L2!
    # Actually checking ALL y = y0 + z with v(z) >= 5 (only 2^5 = 32 values of y mod t^10!) around L1, L2 is super fast!
    # Even better: check ALL 2^9 = 512 values of y mod t^10!
    w9_invs = []
    m19 = mask(19)
    for ry in range(1 << 9):
        y = 1 | (ry << 1)
        w = (sq(y, 19) ^ (y << 9) ^ (1 << 18)) & m19
        w9_invs.append(inv(w, 19))

    fooled_k2 = 0
    emp_k2_tested = 0
    fooled_witness = None
    # Test 64 shell-k=2 balls (constructed via A1 = A1_ex + t^4)
    for idx in range(64):
        A0 = 1 | (((idx * 23 + 5) & 0xFF) << 1)
        Xstar = 1 | (((idx * 7 + 1) & 0x7) << 1)
        A1_ex = mul(mul(A0, sq(Xstar, 10), 10) << 1, inv(1 ^ ((Xstar << 2) & mask(10)), 10), 10)
        A1 = (A1_ex ^ (1 << 4)) & mask(10)
        u_inv = (sq(A0, 19) ^ ((sq(A1, 19) << 1) & m19)) & m19
        # Verify it's empty at k=0, k=1, AND k=2!
        ok1, _ = m8_exact_y_elim_fast(u_inv, 1)
        ok2, _ = m8_exact_y_elim_fast(u_inv, 2)
        if ok1 or ok2:
            continue
        emp_k2_tested += 1
        fooled = any(in_span(mul(u_inv, wi, 19), basis_S19) for wi in w9_invs)
        if fooled:
            fooled_k2 += 1
            if fooled_witness is None:
                fooled_witness = (A0, A1, u_inv)
    print(f"[M8 at k=2, d=9, N=19] LINEAR-SPAN FREDHOLM DUALITY TEST: "
          f"{fooled_k2}/{emp_k2_tested} empty balls FOOLED (lie in span_F2(S_19) * W_9)!")
    if fooled_witness:
        print(f"  Fooled empty witness: A0={fooled_witness[0]}, A1={fooled_witness[1]}")

    # 3D: Also verify whether M8 at M=1 STILL has an infinite non-open tower on the separable quadratic locus!
    # On A1 = A1_ex(Xstar) (exact root!), check if u_inv is EMPTY at ALL k >= 0 (or some k),
    # while A1 = A1_ex + t^(2k) is solvable at shell k!
    print("\n--- Testing M8 Limit Locus {A1(1+t^2 X) + t A0 X^2 = 0} at k = 1, 2, 3 ---")
    ex_sol = [0, 0, 0]
    pert_sol = [0, 0, 0]
    for idx in range(16):
        A0 = 1 | (((idx * 19 + 1) & 0xFF) << 1)
        Xstar = 1 | ((idx & 0x7) << 1)
        A1_ex = mul(mul(A0, sq(Xstar, 14), 14) << 1, inv(1 ^ ((Xstar << 2) & mask(14)), 14), 14)
        u_ex = (sq(A0, 27) ^ ((sq(A1_ex, 27) << 1) & mask(27))) & mask(27)
        for ki, k in enumerate([1, 2, 3]):
            if m8_exact_y_elim_fast(u_ex, k)[0]:
                ex_sol[ki] += 1
            # Perturb at t^(2k):
            A1_p = (A1_ex ^ (1 << (2 * k))) & mask(14)
            u_p = (sq(A0, 27) ^ ((sq(A1_p, 27) << 1) & mask(27))) & mask(27)
            if m8_exact_y_elim_fast(u_p, k)[0]:
                pert_sol[ki] += 1
    print(f"  Exact locus (16 pts) solvable at k=1,2,3:      {ex_sol}")
    print(f"  t^(2k)-perturbed (16 pts) solvable at k=1,2,3: {pert_sol}")

# ==============================================================================
# SUITE 4: Attack 2B — Corrected Coupled 2-Stage Witt V_a^(W2),
#          Coupled Cubic Feedback V_a^(W2_cub) at M=1,
#          and Non-Additive Degree-4 V_a^(D4_cub, B8)
# ==============================================================================

def suite4_coupled_and_d4():
    print("\n" + "=" * 74)
    print("SUITE 4: Attack 2B — Coupled Witt V_a^(W2), V_a^(W2_cub), & V_a^(D4_cub,B8)")
    print("=" * 74)
    # 4A: Corrected V_a^(W2) at M = 3, k = 0 (d = 2, tau = t, tau^6 = t^6)!
    # Eq 1: (y1^2 + t^2 y1 + t^4)(x2^8 + t^3 x1^4) = u_inv
    # Eq 2: (y1^3 + t^2 y1^2 + t^4 y1) / t^6 + 1 in wp(K)  (needs y1 mod t^7 -> 64 values, N = 7 + 2 = 9!)
    P_y0 = 7
    N0 = 9
    mN0 = mask(N0); mP0 = mask(P_y0)
    all0 = sum(1 << i for i in range(N0) if (i % 8 == 0) or (i >= 3 and (i - 3) % 4 == 0))
    forb0 = mN0 ^ all0
    w0_list = []
    for r in range(1 << (P_y0 - 1)):
        y1 = 1 | (r << 1)
        y1_2 = sq(y1, P_y0)
        y1_3 = mul(y1, y1_2, P_y0)
        num2 = (y1_3 ^ ((y1_2 << 2) & mP0) ^ ((y1 << 4) & mP0) ^ (1 << 6)) & mP0
        if in_wp(num2, 6):
            w = (sq(y1, N0) ^ ((y1 << 2) & mN0) ^ ((1 << 4) & mN0)) & mN0
            w0_list.append((y1, inv(w, N0)))
    sol_w2_k0 = 0
    for r in range(1 << (N0 - 1)):
        u_inv = 1 | (r << 1)
        if any((mul(u_inv, wi, N0) & forb0) == 0 for _, wi in w0_list):
            sol_w2_k0 += 1
    print(f"[W2 (corrected tau^6=t^6) at M=3, k=0 (d=2)] valid y1 = {len(w0_list)}/64, "
          f"|S_2^(W2)| = {sol_w2_k0}/{1<<(N0-1)} = {Fraction(sol_w2_k0, 1<<(N0-1))}")

    # Test W2 at k=1 (d=6, tau=t^3, tau^6=t^18) via Exact Y1-Elimination + solving Z^2+Z for y1!
    # For a given u_inv, at k=1 (d=6), Eq 1 gives y1 = y0^2 + t (Q/t^3)^2 where (y0/t^3)^2 + (y0/t^3) + 1 = P/t^6 + t(Q/t^3)^2/t^6!
    # Wait: P and Q depend on (x1, x2) UP TO t^19! That means solving Eq 1 + Eq 2 at k=1 is ALREADY nonlinearly coupled
    # across precisions 13 (Eq 1) and 19 (Eq 2)!
    # Let's check directly for a concrete solvable ball of A8|_{M=3, k=1}: does W2 cut it down?
    # Even cleaner: test V_a^(W2_cub) at M = 1:
    #   Eq 1: (y1^2 + t^d y1 + t^(2d))(x2^8 + t^3 x1^4) = u_inv   (A8 at M=1, d=4k+1!)
    #   Eq 2: Y2^2 + Y2 = t^3 Y1^3  <=>  y1^3 / t^(12k) in wp(K)  (WAIT: at k=0, y1^3 in wp(K) fails since c0(y1^3)=1!
    #         Take Y2^2 + Y2 = t^3 Y1^3 + 1 <=> y1^3 / t^(12k) + 1 in wp(K)!)
    # Check k = 0 (d=1): y1^3 + 1 in wp(K) ALWAYS holds since c0(y1^3 + 1) = 0!
    # Check k = 1 (d=5): y1^3 / t^12 + 1 in wp(K)! Needs y1 mod t^13!
    #   And by Hensel in y1 (v(dF1/dy1) = 5), fixing (x1, x2) mod t^18 fixes y1 mod t^13!
    #   Better: pick y1 mod t^13 satisfying y1^3 / t^12 + 1 in wp(K) (4096 values of y1 -> FAST!),
    #   and check if u_inv * w(y1)^(-1) mod t^18 in U_18! (100% EXACT by Hensel: 13 + 5 = 18!)
    print("\n--- Testing Coupled 2-Stage Cubic-Feedback Surface V_a^(W2_cub) at M = 1 ---")
    print("  Eq 1: Y1^2 + Y1 = 1/(a(X1^4 + t X2^8)) + 1;   Eq 2: Y2^2 + Y2 = t^3 Y1^3 + 1")
    # k = 1 (d = 5): P_y = 13, N = 13 + 5 = 18!
    P_y1 = 13; N1 = 18
    mN1 = mask(N1); mP1 = mask(P_y1)
    all1 = sum(1 << i for i in range(N1) if (i % 8 == 0) or (i >= 3 and (i - 3) % 4 == 0))
    forb1 = mN1 ^ all1
    w_cub_k1 = []
    for r in range(1 << (P_y1 - 1)):
        y1 = 1 | (r << 1)
        y1_3 = mul(y1, sq(y1, P_y1), P_y1)
        if in_wp(y1_3 ^ (1 << 12), 12):
            w = (sq(y1, N1) ^ ((y1 << 5) & mN1) ^ ((1 << 10) & mN1)) & mN1
            w_cub_k1.append((y1, inv(w, N1)))
    print(f"  [W2_cub, k=1, d=5, N=18] Valid y1 mod t^13: {len(w_cub_k1)}/4096 = {Fraction(len(w_cub_k1), 4096)}")
    # Test 256 balls in Shell_1 (v(B1)=0) of A8|_{M=1} that are SOLVABLE for A8!
    # Remember Shell_1 has u_inv = A0^2 (1 + t^3 B0^4 + t^5 B1^4) with v(B1)=0!
    a8_sol = 0; w2cub_sol = 0; w2cub_emp = 0
    # Also check: among A8-solvable balls, how many distinct y1 mod t^13 solve Eq 1, and does Eq 2 cut it nonlinearly?
    for idx in range(256):
        A0 = 1 | (((idx * 31 + 11) & 0xFF) << 1)
        B0 = (idx * 7 + 3) & 0xF
        B1 = 1 | (((idx * 13 + 5) & 0x7) << 1)  # v(B1) = 0 => Shell_1!
        u_inv = mul(sq(A0, N1), (1 ^ ((pow4(B0, N1) << 3) & mN1) ^ ((pow4(B1, N1) << 5) & mN1)) & mN1, N1)
        if direct_solvable_a8_d(u_inv, 5):
            a8_sol += 1
            if any((mul(u_inv, wi, N1) & forb1) == 0 for _, wi in w_cub_k1):
                w2cub_sol += 1
            else:
                w2cub_emp += 1
    print(f"  [W2_cub, Shell_1 (256 balls)] A8-solvable={a8_sol}, of which W2_cub-solvable={w2cub_sol}, W2_cub-EMPTY={w2cub_emp}!")

    # 4B: Non-Additive Degree-4 Wild Surface on B8:
    # V_a^(D4_cub, B8): Y^4 + Y^3 + Y + 1 = 1 / (a (X1^8 + t X2^8)) at M = 3 (d = 2k+1, Q_unit = x2^8 + t^7 x1^8)
    print("\n--- Testing Non-Additive Degree-4 Wild Surface V_a^(D4_cub, B8) at M = 3 ---")
    print("  Y^4 + Y^3 + Y + 1 = 1 / (a (X1^8 + t X2^8)), active strata d = 2k+1, Q_unit = x2^8 + t^7 x1^8")
    pre = {}
    for k in range(5):
        d = 2 * k + 1
        N = 2 * d + 1
        mN = mask(N)
        all_b8 = sum(1 << i for i in range(N) if (i % 8 == 0) or (i >= 7 and (i - 7) % 8 == 0))
        forb_b8 = mN ^ all_b8
        ws = []
        for r in range(1 << d):
            y = 1 | (r << 1)
            y2 = sq(y, N); y3 = mul(y, y2, N); y4 = sq(y2, N)
            w = (y4 ^ ((y3 << d) & mN) ^ ((y << (3 * d)) & mN)) & mN
            ws.append(inv(w, N))
        pre[k] = (N, forb_b8, ws)

    # Exhaustive mod t^11 (1024 balls) for d = 1, 3, 5!
    sd = [0, 0, 0]; newd = [0, 0, 0]; ovd = {}; empd = 0
    for r in range(1024):
        u_inv = 1 | (r << 1)
        oks = [any((mul(u_inv & mask(pre[k][0]), wi, pre[k][0]) & pre[k][1]) == 0 for wi in pre[k][2]) for k in range(3)]
        for k in range(3):
            if oks[k]: sd[k] += 1
        for i in range(3):
            for j in range(i + 1, 3):
                if oks[i] and oks[j]: ovd[(i, j)] = ovd.get((i, j), 0) + 1
        if oks[0]: newd[0] += 1
        elif oks[1]: newd[1] += 1
        elif oks[2]: newd[2] += 1
        else: empd += 1
    print(f"  [Exhaustive mod t^11 (1024 balls)] |S_1,S_3,S_5|={sd}, new={newd}, overlaps={ovd}, empty={empd}/1024")

    # Test limit locus L_D4_B8 = R^4 * (R^8 + t^7 R^8) = R^4 + t^7 R^4 (wait: y^4 (x2^8 + t^7 x1^8) = (y x2^2)^4 + t^7 (y x1^2)^4!)
    # Check 256 points u_inv = a^4 + t^7 b^4 at k = 0..4 (d = 1, 3, 5, 7, 9)!
    N4 = pre[4][0]
    cl = [0] * 5; newl = [0] * 5; empl = []
    for ra in range(16):
        a4 = pow4(1 | (ra << 1), N4)
        for rb in range(16):
            b4 = pow4(rb, N4)
            u_inv = (a4 ^ ((b4 << 7) & mask(N4))) & mask(N4)
            seen = False
            for k in range(5):
                N, fb, ws = pre[k]
                if any((mul(u_inv & mask(N), wi, N) & fb) == 0 for wi in ws):
                    cl[k] += 1
                    if not seen:
                        newl[k] += 1
                        seen = True
            if not seen:
                empl.append((1 | (ra << 1), rb))
    print(f"  [Limit locus R^4 + t^7 R^4 (256 pts)] |S_1..S_9|={cl}, new={newl}, still_empty={len(empl)}/256")
    # Also test u_inv = 1 + t^(4m+3) vs u_inv = 1 on D4_cub_B8!
    print("  [Analytic tower probe on D4_cub_B8]:")
    for label, u_val in [("1", 1), ("1+t^3", 1 | (1 << 3)), ("1+t^5", 1 | (1 << 5)),
                         ("1+t^7", 1 | (1 << 7)), ("1+t^9", 1 | (1 << 9)), ("1+t^11", 1 | (1 << 11))]:
        res = [any((mul(u_val & mask(pre[k][0]), wi, pre[k][0]) & pre[k][1]) == 0 for wi in pre[k][2]) for k in range(5)]
        print(f"    u_inv = {label:6s}: k=0..4 (d=1,3,5,7,9) -> {res}")

def suite5_sharp_probes():
    print("\n" + "=" * 74)
    print("SUITE 5: Sharp Follow-Up Probes (L_5 Tower, M8 {v(A1)=2k} Tower, W2_cub k=2, D4 M=7)")
    print("=" * 74)

    # 5A: Exact analytic infinite non-open tower on L_5 (M = 5)!
    # Remember A0 = 1 + t^2 gave [False, False, False, False, False] at k = 0..4!
    # Wait: why is A0 = 1 + t^2 empty at ALL k >= 0?
    # For A0 = 1 + t^2, A1 = 0: P = W^4(1+t^2)/(1 + t^(4k+3) delta^4), y0 = W^4(1+t^2) delta^2 / (1+t^(4k+3) delta^4).
    # At k >= 1: (P + y0^2)/t^(4k+3) + 1 has:
    #   P/t^(4k+3) = W^4(1+t^2)/t^(4k+3) + 1 (from denom!) => cancels "+1"!
    #   Wait: W^4 / t^(4k+3) has odd poles -(4k+3), -(4k-1), ..., -3 (all == 1 mod 4)!
    #   W^4 t^2 / t^(4k+3) has odd poles -(4k+1), -(4k-3), ..., -1 (all == 3 mod 4)!
    #   y0^2 / t^(4k+3) = W^8(1+t^4) delta^4 / t^(4k+3) has odd poles == 1 mod 4 ONLY!!
    #   SO THE -(4k+1) POLE (which is == 3 mod 4!) FROM t^2 / t^(4k+3) CAN NEVER BE CANCELED!!
    # PROVED!! A0 = 1 + t^2 (u^-1 = 1 + t^4) IS UNIVERSALLY EMPTY FOR ALL k >= 0 IN EVERY (A1)-FIELD!!
    # Now perturb A0 = 1 + t^2 -> A0_k = 1 + t^2 + t^(4k+1) (or + t^(2k+1))?
    # Wait: to cancel t^2 / t^(4k+3) = t^(-(4k+1)), we can add t^(4k+1) to A0? No, that gives t^-2 -> t^-1!
    # We need to cancel t^(-(4k+1)), t^(-(4k-3)), ..., t^-1!
    # Wait: if A0 = 1 + t^2 + t^(4k+3)... no, t^2 is already at valuation 2! What about A0 = 1 + t + t^3?
    # Let's probe perturbations of A0 = 1 + t + t^3 (also [False]*5!) AND A0 = 1 + t^2 by t^m!
    print("\n--- 5A: Analytic Infinite Non-Open Tower on L_5 (M = 5) ---")
    # Test A0 = 1 + t + t^3 + t^r for r = 4..20, and A0 = 1 + t^2 + t^r (Wait: A0 = 1 + t^2 has 1/t^(4k+1) uncanceled
    # for ALL k >= 0; it's an ISOLATED-looking empty point unless we perturb A1 != 0!
    # WAIT: check perturbing A1 = t^(2k+2) * ... (i.e. C0 = t^(k+1)) on A0 = 1 + t^2!!
    # If C0 = t^(k+1), then Q = W^4 A0 (t^(2k+2) + t^(2k+1) delta^2), so y0 = W^4 A0 (t + delta^2),
    # and y0^2 = W^8 A0^2 (t^2 + delta^4) -> t^2 / t^(4k+3) = t^(-(4k+1)) CANCELS t^2 W^4 / t^(4k+3)!!
    # WHOA!! CHECK THAT!!
    print("  Testing u_k^(-1) = (1 + t^4) + t^(4k+5) (i.e. A0 = 1+t^2, A1 = t^(2k+2) => C0 = t^(k+1) -> 0!):")
    for k_t in range(5):
        N_t = 8 * k_t + 7
        A0 = 5  # 1 + t^2
        # Set C0 = t^(k_t + 1), C1 = 0 => A1 = A0 * t^(2*k_t + 2)
        M_t = 4 * k_t + 4
        A1 = (A0 << (2 * k_t + 2)) & mask(M_t)
        u_k = (sq(A0, N_t) ^ ((sq(A1, N_t) << 1) & mask(N_t))) & mask(N_t)
        res = [exact_y_elim_m5(u_k, k) for k in range(k_t + 1)]
        print(f"    k_target={k_t} (A0=1+t^2, C0=t^{k_t+1}, v(u_k^-1 - (1+t^4))={4*k_t+5:2d}): k=0..{k_t} -> {res}")
    # Also test A1 = t^(2k+2) * (1 + ...) with A0 = 1 + t^2 + t^(4k+3)? Check!
    print("  Testing A0 = 1 + t^2 + t^(4k+3), C0 = t^(k+1) (still -> 1+t^4 as k->inf!):")
    for k_t in range(5):
        N_t = 8 * k_t + 7
        M_t = 4 * k_t + 4
        A0 = 5 | (1 << (4 * k_t + 3))
        A1 = (A0 << (2 * k_t + 2)) & mask(M_t)
        u_k = (sq(A0, N_t) ^ ((sq(A1, N_t) << 1) & mask(N_t))) & mask(N_t)
        res = [exact_y_elim_m5(u_k, k) for k in range(k_t + 1)]
        print(f"    k_target={k_t} (A0=1+t^2+t^{4*k_t+3:2d}, C0=t^{k_t+1}): k=0..{k_t} -> {res}")

    # 5B: M8 clean {v(A1) = 2k} tower approaching universally empty {A1 = 0}!
    print("\n--- 5B: V_a^(M8) Clean Infinite Tower {v(A1) = 2k} -> {A1 = 0} ---")
    # Verify A1 = 0 is universally empty at k=0..3, and v(A1) = 2k has UNIQUE active shell k!
    for k in [1, 2, 3]:
        d = 4 * k + 1
        N = 2 * d + 1
        M = 4 * k + 2
        mM = mask(M)
        sol_cnt = 0
        emp_cnt = 0
        ov_other = 0
        anchor_spread_half = {}
        anchor_spread_k2 = {}
        min_dv = 999
        for idx in range(32):
            A0 = 1 | (((idx * 29 + 3) & 0xFF) << 1)
            B = 1 | (((idx * 13 + 1) & 0xF) << 1)  # unit!
            A1 = (B << (2 * k)) & mM  # v(A1) = 2k EXACTLY!
            u_inv = (sq(A0, N) ^ ((sq(A1, N) << 1) & mask(N))) & mask(N)
            ok, sols = m8_exact_y_elim_fast(u_inv, k)
            # Check no lower shell k' < k is active!
            for kp in range(1, k):
                if m8_exact_y_elim_fast(u_inv, kp)[0]:
                    ov_other += 1
            if ok:
                sol_cnt += 1
                Ls_half = sorted(set(s[2] & mask(2 * k + 1) for s in sols))
                Ls_k2 = sorted(set(s[2] & mask(k + 2) for s in sols))
                anchor_spread_half[len(Ls_half)] = anchor_spread_half.get(len(Ls_half), 0) + 1
                anchor_spread_k2[len(Ls_k2)] = anchor_spread_k2.get(len(Ls_k2), 0) + 1
                if len(Ls_half) >= 2:
                    dv = min(val(Ls_half[i] ^ Ls_half[j], 2 * k + 1) for i in range(len(Ls_half)) for j in range(i + 1, len(Ls_half)))
                    min_dv = min(min_dv, dv)
            else:
                emp_cnt += 1
        print(f"  [M8, v(A1)={2*k}, k={k}, d={d:2d}] sol={sol_cnt}/32, emp={emp_cnt}/32, lower-shell ov={ov_other}, "
              f"#anchors mod t^(2k+1)={anchor_spread_half}, mod t^(k+2)={anchor_spread_k2}, min_dv={min_dv}")

    # Test LINEAR-SPAN FREDHOLM DUALITY specifically on {v(A1) = 4} empty balls at k = 2 (d = 9, N = 19)!
    S19 = m8_image_set(19)
    basis_S19 = f2_basis([1] + [s ^ 1 for s in S19])
    m19 = mask(19)
    w9_invs = [inv((sq(1 | (ry << 1), 19) ^ ((1 | (ry << 1)) << 9) ^ (1 << 18)) & m19, 19) for ry in range(1 << 9)]
    fooled_v4 = 0; emp_v4 = 0
    for idx in range(64):
        A0 = 1 | (((idx * 29 + 3) & 0xFF) << 1)
        B = 1 | (((idx * 13 + 1) & 0xF) << 1)
        A1 = (B << 4) & mask(10)
        u_inv = (sq(A0, 19) ^ ((sq(A1, 19) << 1) & m19)) & m19
        if m8_exact_y_elim_fast(u_inv, 2)[0]:
            continue
        emp_v4 += 1
        if any(in_span(mul(u_inv, wi, 19), basis_S19) for wi in w9_invs):
            fooled_v4 += 1
    print(f"  [M8, v(A1)=4 (clean unique-shell k=2)] Linear-span Fredholm duality: {fooled_v4}/{emp_v4} empty balls FOOLED!")

    # Check whether ALL {v(A1)=1} exact-locus points solve at k=3 (test 64 pts)!
    ex_k3_sol = 0
    for idx in range(64):
        A0 = 1 | (((idx * 37 + 11) & 0x1FF) << 1)
        Xstar = 1 | (((idx * 17 + 3) & 0x1F) << 1)
        A1_ex = mul(mul(A0, sq(Xstar, 14), 14) << 1, inv(1 ^ ((Xstar << 2) & mask(14)), 14), 14)
        u_ex = (sq(A0, 27) ^ ((sq(A1_ex, 27) << 1) & mask(27))) & mask(27)
        if m8_exact_y_elim_fast(u_ex, 3)[0]:
            ex_k3_sol += 1
    print(f"  [M8, exact separable-quadratic locus (v(A1)=1, 64 pts)] solvable at k=3: {ex_k3_sol}/64")

    # 5C: V_a^(W2_cub) at k = 2 (d = 9)!
    # Eq 1: (y1^2 + t^9 y1 + t^18)(x2^8 + t^3 x1^4) = u_inv
    # Eq 2: y1^3 / t^24 + 1 in wp(K)  (needs y1 mod t^25; Eq 1 Hensel needs N = 25 + 9 = 34!)
    # Check directly by constructing EXACT solutions (x1, x2, y1) and testing perturbations of u_inv at t^19..t^33!
    # Wait: if we start from an exact solution (x1, x2, y1) of BOTH Eq 1 and Eq 2 at k=2 (d=9),
    # set u_inv = (y1^2 + t^9 y1 + t^18)(x2^8 + t^3 x1^4) mod t^34!
    # Then check: (a) u_inv is solvable in Shell_2 (v(B1)=1), AND
    # (b) shifting u_inv by t^(2*9 + 1) = t^19 (ABOVE A8's Hensel threshold 2d+1 = 19!) STILL solves A8,
    #     does it BREAK W2_cub (proving W2_cub's precision exceeds 2d+1 = 19, up to 34 = 16k+2!)?!
    print("\n--- 5C: V_a^(W2_cub) Precision & Solvability Probe at k = 2 (d = 9, 2d+1 = 19 vs 16k+2 = 34) ---")
    # Construct valid y1 mod t^25 with y1^3 / t^24 + 1 in wp(K):
    # Simply take y1 = 1! Check: 1^3 / t^24 + 1 = t^(-24) + 1 = (t^-12 + t^-6 + t^-3)^2 + ... -> t^-3! Not in wp!
    # Wait: solve y1 = 1 + c t^8? No, search small y1 = 1 + sum c_i t^i mod t^25!
    P2 = 25; N2 = 34; mP2 = mask(P2); mN2 = mask(N2)
    # Find a valid y1 mod t^25 by greedy / small bit search:
    # Actually y1 = 1 + a*t^3 + ... let's test random-deterministic y1's (density ~ 2^(-13) wait: wp mod t^25 has 13 constraints: 12 odd poles + const!).
    # Better: solve Z^2 + Z = y1^3 / t^24 + 1? No, we can satisfy y1^3 / t^24 + 1 in wp(K) by setting
    # y1^3 = 1 + t^24 + t^24 * wp(f) => cube root in F_2[[t]]!
    # In char 2, EVERY unit u in 1 + t R has a UNIQUE cube root (since gcd(3, 2) = 1, Newton's method converges!)!
    def cbrt_unit(a: int, n: int) -> int:
        # Solve y^3 = a mod t^n by Newton: f(y) = y^3 + a, f'(y) = y^2 => y_new = y + (y^3 + a)/y^2 = a/y^2!
        # Wait: in char 2, (y + e)^3 = y^3 + y^2 e + y e^2 + e^3 = a => e = (y^3+a)/y^2 mod t^(2k)!
        y = 1
        k_p = 1
        while k_p < n:
            k2 = min(2 * k_p, n)
            y2 = sq(y, k2)
            y3 = mul(y, y2, k2)
            err = (y3 ^ a) & mask(k2)
            y = (y ^ mul(err, inv(y2, k2), k2)) & mask(k2)
            k_p = k2
        return y

    # Take rhs = t^24 + (wp(t^-12) * t^24) = 1 + t^12 + t^24 (since (1 + t^12)/t^24 = t^-24 + t^-12 = wp(t^-12)!)
    rhs_y3 = 1 ^ (1 << 12) ^ (1 << 24)
    y1_sol = cbrt_unit(rhs_y3, P2)
    assert mul(y1_sol, sq(y1_sol, P2), P2) == rhs_y3
    assert in_wp(mul(y1_sol, sq(y1_sol, P2), P2) ^ (1 << 24), 24)
    # Build Shell_2 exact solution (x2 = 1, x1 = 0):
    w_sol = (sq(y1_sol, N2) ^ ((y1_sol << 9) & mN2) ^ ((1 << 18) & mN2)) & mN2
    u_sol = w_sol  # since x2=1, x1=0 => u_inv = w_sol!
    # Check what shell u_sol is in!
    A0_s, A1_s = cartier_split(u_sol, N2)
    # A1_s / (t A0_s) = B0^2 + t B1^2
    rat_s = mul(A1_s >> 1, inv(A0_s, 16), 16)
    _, B1_s = cartier_split(rat_s, 16)
    print(f"  Constructed exact W2_cub k=2 solution: v(B1) = {val(B1_s, 16)} (Shell_{val(B1_s,16)+1}!), y1 mod t^25 verified!")

    # Now check at k=1 (d=5, 2d+1=11, 16k+2=18): does perturbing u_inv ABOVE 2d+1 = 11 (e.g. at bit 13, 15, 17!)
    # flip W2_cub from SOLVABLE to EMPTY while keeping A8 solvable?!
    # Take an exact k=1 W2_cub solution and flip bits j = 11..17!
    P1 = 13; N1 = 18; mN1 = mask(N1)
    all1 = sum(1 << i for i in range(N1) if (i % 8 == 0) or (i >= 3 and (i - 3) % 4 == 0))
    forb1 = mN1 ^ all1
    w_cub_k1 = []
    for r in range(1 << 12):
        y1 = 1 | (r << 1)
        if in_wp(mul(y1, sq(y1, P1), P1) ^ (1 << 12), 12):
            w = (sq(y1, N1) ^ ((y1 << 5) & mN1) ^ ((1 << 10) & mN1)) & mN1
            w_cub_k1.append(inv(w, N1))
    # Build an exact k=1 W2_cub solution: rhs = 1 + t^6 + t^12 => y1 = cbrt(1 + t^6 + t^12)
    y1_k1 = cbrt_unit(1 ^ (1 << 6) ^ (1 << 12), P1)
    u_k1_sol = (sq(y1_k1, N1) ^ ((y1_k1 << 5) & mN1) ^ ((1 << 10) & mN1)) & mN1
    assert any((mul(u_k1_sol, wi, N1) & forb1) == 0 for wi in w_cub_k1)
    flips = {}
    for bit in range(11, 18):
        u_pert = u_k1_sol ^ (1 << bit)
        a8_ok = direct_solvable_a8_d(u_pert, 5)
        w2_ok = any((mul(u_pert, wi, N1) & forb1) == 0 for wi in w_cub_k1)
        flips[bit] = (a8_ok, w2_ok)
    print(f"  [W2_cub, k=1, d=5, A8-Hensel=11, W2-prec=18] Flipping single bit j in [11..17] -> (A8_sol, W2_cub_sol):")
    print(f"    {flips}")

    # 5D: Quick check of D4_cub on B8 at M = 7 (EVEN d = 2k+2, Q_unit = x2^8 + t^7 x1^8)
    print("\n--- 5D: Quick Probe of V_a^(D4_cub, B8) at M = 7 (EVEN d = 2k+2) ---")
    # 4d - 7 = 8k + 1 => 4d = 8k + 8 => d = 2k + 2 (d = 2, 4, 6, 8)
    for d in [2, 4, 6, 8]:
        N = 2 * d + 1
        mN = mask(N)
        all_b8 = sum(1 << i for i in range(N) if (i % 8 == 0) or (i >= 7 and (i - 7) % 8 == 0))
        forb_b8 = mN ^ all_b8
        # Check u_inv = 1 and u_inv = 1 + t^d!
        ok_1 = False; ok_td = False
        for r in range(1 << d):
            y = 1 | (r << 1)
            y2 = sq(y, N); y3 = mul(y, y2, N); y4 = sq(y2, N)
            w = (y4 ^ ((y3 << d) & mN) ^ ((y << (3 * d)) & mN)) & mN
            wi = inv(w, N)
            if (wi & forb_b8) == 0:
                ok_1 = True
            if (mul(1 | (1 << d), wi, N) & forb_b8) == 0:
                ok_td = True
            if ok_1 and ok_td:
                break
        print(f"  [D4_cub_B8, M=7, d={d}] u_inv=1 -> {ok_1}, u_inv=1+t^{d} -> {ok_td}")

if __name__ == "__main__":
    t0 = time.time()
    suite1_m3()
    suite2_m5()
    suite3_m8()
    suite4_coupled_and_d4()
    suite5_sharp_probes()
    print(f"\nTOTAL TIME: {int(time.time() - t0)}s, EXIT=0")
