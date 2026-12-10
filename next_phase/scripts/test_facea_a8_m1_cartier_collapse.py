#!/usr/bin/env python3
"""
Exact zero-float verification of Cartier {1,t}-peeling and exact rescaled
Cartier-AS Fredholm duality collapsing V_a^(A8)|_{M=1}.

Pure Python int / Fraction only — ZERO floats.
"""
from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact F_2[[t]] / (t^N) arithmetic via integer bitmasks
# ---------------------------------------------------------------------------

def mask(N: int) -> int:
    return (1 << N) - 1


def mul(a: int, b: int, N: int) -> int:
    """Multiply polynomials over F_2 modulo t^N."""
    m = mask(N)
    a &= m
    b &= m
    res = 0
    while b:
        lsb = b & -b
        shift = lsb.bit_length() - 1
        res ^= (a << shift)
        b ^= lsb
    return res & m


def sq(a: int, N: int) -> int:
    """Square polynomial over F_2 modulo t^N."""
    res = 0
    x = a & mask((N + 1) // 2)
    while x:
        lsb = x & -x
        i = lsb.bit_length() - 1
        res |= 1 << (2 * i)
        x ^= lsb
    return res & mask(N)


def pow4(a: int, N: int) -> int:
    return sq(sq(a, N), N)


def pow8(a: int, N: int) -> int:
    return sq(pow4(a, N), N)


def inv(a: int, N: int) -> int:
    """Invert a unit in F_2[[t]] / (t^N) via exact char-2 Newton iteration."""
    assert a & 1, "inv requires unit (c_0 = 1)"
    g = 1
    prec = 1
    while prec < N:
        prec = min(2 * prec, N)
        # If a*g = 1 + e, then a*(a*g^2) = (a*g)^2 = 1 + e^2
        g = mul(a, sq(g, prec), prec)
    assert mul(a, g, N) == 1
    return g


def lam0(a: int, N: int) -> int:
    """Even Cartier component lambda_0(a) where a = lam0(a)^2 + t*lam1(a)^2."""
    res = 0
    limit = (N + 1) // 2
    for i in range(limit):
        if (a >> (2 * i)) & 1:
            res |= 1 << i
    return res


def lam1(a: int, N: int) -> int:
    """Odd Cartier component lambda_1(a)."""
    res = 0
    limit = N // 2
    for i in range(limit):
        if (a >> (2 * i + 1)) & 1:
            res |= 1 << i
    return res


def val(a: int, N: int) -> int:
    """Valuation in F_2[[t]] / (t^N); returns N if zero mod t^N."""
    a &= mask(N)
    if a == 0:
        return N
    return (a & -a).bit_length() - 1


def div_t(a: int, s: int) -> int:
    return a >> s


# ---------------------------------------------------------------------------
# Exact F_2 linear algebra (Gaussian elimination on bitmask vectors)
# ---------------------------------------------------------------------------

def gf2_basis(vectors):
    """Return pivot dict {pivot_bit: basis_vec} for F_2-span of vectors."""
    basis = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in basis:
                v ^= basis[p]
            else:
                basis[p] = v
                break
    return basis


def gf2_in_span(basis, v: int) -> bool:
    while v:
        p = v.bit_length() - 1
        if p in basis:
            v ^= basis[p]
        else:
            return False
    return True


def gf2_find_annihilator(subspace_vecs, target: int, dim: int):
    """
    Find g_vec (bitmask of length dim, bit i = coeff of t^{-i} in g, so
    c_0(g * f) = popcount(g_vec & f) mod 2) such that:
      c_0(g * v) = 0 for all v in subspace_vecs, and c_0(g * target) = 1.
    Returns g_vec if target not in span(subspace_vecs), else None.
    """
    # Build system: for each vector v in subspace_vecs, <g, v> = 0; <g, target> = 1.
    # Augment each row with RHS bit at position dim.
    rows = []
    for v in subspace_vecs:
        rows.append(v & mask(dim))
    rows.append((target & mask(dim)) | (1 << dim))

    # Row-reduce on columns 0..dim-1
    pivots = {}
    for r in rows:
        x = r
        while True:
            coeff = x & mask(dim)
            if coeff == 0:
                if (x >> dim) & 1:
                    return None  # Inconsistent -> target is in span
                break
            p = coeff.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break

    # Back-substitute (free variables = 0)
    g_vec = 0
    for p in sorted(pivots.keys()):
        row = pivots[p]
        rhs = (row >> dim) & 1
        dot = (row & mask(dim) & g_vec).bit_count() & 1
        if rhs ^ dot:
            g_vec |= 1 << p

    # Verify exact orthogonality
    for v in subspace_vecs:
        assert ((g_vec & v).bit_count() & 1) == 0
    assert ((g_vec & target).bit_count() & 1) == 1
    return g_vec


# ---------------------------------------------------------------------------
# Shell-k (k >= 1, d = 4k+1) decomposition, anchor, and certificate
# ---------------------------------------------------------------------------

def decompose_uinv(uinv: int, N: int):
    """
    Decompose u^{-1} = A0^2 + t*A1^2, A1/(t*A0) = B0^2 + t*B1^2.
    Returns dict with A0, A1, B0, B1, k, d, tau, pi, C, C0, C1, y0_tilde, W0_tilde.
    Requires N >= 2*d + 2 for exactness at shell k.
    """
    A0 = lam0(uinv, N)
    A1 = lam1(uinv, N)
    assert A0 & 1
    if A1 & 1:
        return {"k": 0, "d": 1, "A0": A0, "A1": A1}

    # A1 divisible by t
    n_half = N // 2
    A1_div_t = A1 >> 1
    A0_inv = inv(A0, n_half)
    ratio = mul(A1_div_t, A0_inv, n_half - 1)  # valid mod t^{n_half - 1}
    B0 = lam0(ratio, n_half - 1)
    B1 = lam1(ratio, n_half - 1)
    vB1 = val(B1, (n_half - 1) // 2)
    if vB1 == (n_half - 1) // 2:
        return {"k": None, "d": None, "A0": A0, "A1": A1, "B0": B0, "B1": B1}

    k = vB1 + 1
    d = 4 * k + 1
    # Canonical tau = t * B1, pi = t * tau^4 = t^5 * B1^4
    tau = (B1 << 1) & mask(N)
    pi = (pow4(tau, N) << 1) & mask(N)

    # Check exact identity uinv == A0^2 * (1 + t^3*B0^4 + pi) mod t^{2d+1}
    check_prec = min(N, 2 * d + 1)
    B0_4 = pow4(B0, check_prec)
    rhs = mul(sq(A0, check_prec), 1 ^ ((B0_4 << 3) & mask(check_prec)) ^ (pi & mask(check_prec)), check_prec)
    assert (uinv & mask(check_prec)) == rhs, f"Identity failed at k={k}"

    # C = (lam0(A0) / A0) * (1 + t^3 * B0^4), need C mod t^{k+2} (so C0 mod t^{ceil((k+2)/2)})
    c_prec = min(n_half, 2 * k + 4)
    lam0_A0 = lam0(A0, n_half)
    C = mul(mul(lam0_A0, inv(A0, c_prec), c_prec), 1 ^ ((pow4(B0, c_prec) << 3) & mask(c_prec)), c_prec)
    C0 = lam0(C, c_prec)
    C1 = lam1(C, c_prec)

    # Unique half-depth anchor y0_tilde = A0 * C0^4 (valid mod t^{2k+2} and beyond)
    y0_tilde = mul(A0, pow4(C0, N), N)
    W0_tilde = (sq(y0_tilde, N) ^ mul(pi, y0_tilde, N) ^ sq(pi, N)) & mask(N)

    return {
        "k": k, "d": d, "A0": A0, "A1": A1, "B0": B0, "B1": B1,
        "tau": tau, "pi": pi, "C": C, "C0": C0, "C1": C1,
        "y0_tilde": y0_tilde, "W0_tilde": W0_tilde,
    }


def solve_bruteforce_shell(uinv: int, d: int, pi: int):
    """
    Exhaustively find ALL solutions y mod t^{d+1} (hence all y mod t^{2k+1})
    to (y^2 + pi*y + pi^2)*(x2^8 + t^3*x1^4) == uinv mod t^{2d+1}.
    Returns list of y mod t^{d+1} for which (x1, x2) exists.
    Note: y^2 + pi*y + pi^2 mod t^{2d+1} depends ONLY on y mod t^{d+1}
    because y -> y + t^{d+1}*r shifts y^2 by t^{2d+2} and pi*y by t^{2d+1}.
    """
    N = 2 * d + 1
    # Precompute U = {x2^8 + t^3*x1^4 mod t^N : x2 unit, x1 in R}
    # Since uinv is unit and W is unit, x2^8 + t^3*x1^4 is a unit <=> x2 is unit.
    # Membership in U is simply: bit i == 0 for all i not in {0 mod 8} U {3 mod 4}, and bit 0 == 1.
    allowed = 0
    for i in range(N):
        if i % 8 == 0 or i % 4 == 3:
            allowed |= 1 << i
    forbidden = mask(N) ^ allowed

    sols = []
    # y is a unit, so bit 0 is 1; bits 1..d are free (2^d possibilities).
    for bits in range(1 << d):
        y = 1 | (bits << 1)
        W = (sq(y, N) ^ mul(pi, y, N) ^ sq(pi, N)) & mask(N)
        q = mul(uinv, inv(W, N), N)
        if (q & forbidden) == 0:
            sols.append(y)
    return sols


def test_linear_certificates(uinv: int, info: dict):
    """
    Build U, V_small, V_all in R / t^{2d+1} R, test membership of v_a = uinv / W0_tilde,
    and when v_a not in U + V_small, explicitly construct and verify the Cartier-AS
    witness (H, H1, H2) and dual multiplier g.
    """
    k = info["k"]
    d = info["d"]
    N = 2 * d + 1
    tau = info["tau"]
    pi = info["pi"]
    W0 = info["W0_tilde"]

    # v_a = 1 / (u * W0) = uinv / W0 mod t^N
    W0_inv = inv(W0, N)
    W0_inv2 = sq(W0_inv, N)
    v_a = mul(uinv, W0_inv, N)
    scale = mul(uinv, W0_inv2, N)  # 1 / (u * W0^2) mod t^N

    # U = span {t^{8m}, t^{3+4m}} mod t^N
    U_vecs = []
    for i in range(N):
        if i % 8 == 0 or i % 4 == 3:
            U_vecs.append(1 << i)

    # V_small: z = t^j for j >= 2k+1 (up to d, since z = t^{d+1} gives wp_pi(z) == 0 mod t^{2d+1})
    V_small_vecs = []
    for j in range(2 * k + 1, d + 1):
        z = 1 << j
        wp_z = (sq(z, N) ^ mul(pi, z, N)) & mask(N)
        V_small_vecs.append(mul(wp_z, scale, N))

    # V_all: z = t^j for j >= 0 (up to d)
    V_all_vecs = []
    for j in range(0, d + 1):
        z = 1 << j
        wp_z = (sq(z, N) ^ mul(pi, z, N)) & mask(N)
        V_all_vecs.append(mul(wp_z, scale, N))

    in_small = gf2_in_span(gf2_basis(U_vecs + V_small_vecs), v_a)
    in_all = gf2_in_span(gf2_basis(U_vecs + V_all_vecs), v_a)

    witness = None
    if not in_small:
        g_vec = gf2_find_annihilator(U_vecs + V_small_vecs, v_a, N)
        assert g_vec is not None
        # g = sum_{i=0}^{2d} g_i * t^{-i}
        # Represent t^{2d} * g = sum_{i=0}^{2d} g_i * t^{2d - i} in R / t^N R
        g_shifted = 0
        for i in range(N):
            if (g_vec >> i) & 1:
                g_shifted |= 1 << (2 * d - i)

        # Verify Axiom 2a: v(lam0^(8)(g)) >= 1 <=> g_i == 0 for all i == 0 mod 8
        for i in range(0, N, 8):
            assert ((g_vec >> i) & 1) == 0, f"lam0^(8)(g) failed at i={i}"
        # Verify Axiom 2b: v(lam0^(4)(t^3 * g)) >= 1 <=> g_i == 0 for all i == 3 mod 4
        for i in range(3, N, 4):
            assert ((g_vec >> i) & 1) == 0, f"lam0^(4)(t^3*g) failed at i={i}"

        # Compute H = g * pi^2 / (u * W0^2) = (t^{2d} g) * (pi^2 / t^{2d}) * uinv / W0^2 mod t^N
        # Wait: pi = t * tau^4 has val d, so pi_unit = pi >> d, pi^2 / t^{2d} = sq(pi_unit)
        pi_unit = pi >> d
        assert pi_unit & 1
        pi2_unit = sq(pi_unit, N)
        H = mul(mul(g_shifted, pi2_unit, N), scale, N)

        # Verify Axiom 1: H^2 + H = t*H1^2 + t^2*tau^4*H2^2 (valid mod t^{2d+1}, exact in R!)
        # In fact check directly: for all 1 <= m <= 2k, c_{2m}(H) == c_m(H)!
        for m in range(1, 2 * k + 1):
            cm = (H >> m) & 1
            c2m = (H >> (2 * m)) & 1
            assert cm == c2m, f"Rescaled Cartier-AS failed at m={m}: c_m={cm}, c_2m={c2m}"

        # Explicitly construct H1, H2 mod t^N and verify H^2 + H == t*H1^2 + t^2*tau^4*H2^2 mod t^N
        H_lhs = (sq(H, N) ^ H) & mask(N)
        H1 = lam1(H_lhs, N)  # odd part is t * H1^2
        even_rem = lam0(H_lhs, N)  # even part is even_rem^2
        # Check even_rem is divisible by t^{2k+1}
        assert val(even_rem, (N + 1) // 2) >= 2 * k + 1
        # t^2 * tau^4 = (t * tau^2)^2, and t*tau^2 = t^{2k+1} * tau_unit^2
        tau_unit = tau >> k
        assert tau_unit & 1
        t_tau2_unit = sq(tau_unit, (N + 1) // 2)
        H2 = mul(even_rem >> (2 * k + 1), inv(t_tau2_unit, (N + 1) // 2), (N + 1) // 2)
        # Reconstruct RHS mod t^N
        t2_tau4 = sq((tau << 1) & mask(N), N)  # Wait: (t * tau^2)^2 = t^2 * tau^4
        t_tau2 = (sq(tau, N) << 1) & mask(N)
        t2_tau4 = sq(t_tau2, N)
        H_rhs = ((sq(H1, N) << 1) ^ mul(t2_tau4, sq(H2, N), N)) & mask(N)
        assert H_lhs == H_rhs, "Axiom 1 reconstruction mismatch!"

        # Check whether raw V_all (H2 == 0 mod t^{2d+1}) holds for THIS H:
        raw_ok_this_H = (even_rem == 0)

        # Verify Axiom 3: c_0(H * W0 / pi^2) == 1
        # H * W0 / pi^2 = t^{-2d} * (H * W0 / pi2_unit)
        HW0_div_pi2unit = mul(mul(H, W0, N), inv(pi2_unit, N), N)
        c0_val = (HW0_div_pi2unit >> (2 * d)) & 1
        assert c0_val == 1, "Axiom 3 c_0 != 1!"

        witness = {
            "g_vec": g_vec,
            "H": H,
            "H1": H1,
            "H2": H2,
            "raw_ok_this_H": raw_ok_this_H,
        }

    return {
        "in_small": in_small,
        "in_all": in_all,
        "witness": witness,
    }


# ---------------------------------------------------------------------------
# Suite 1: Exhaustive k = 0 (d = 1)
# ---------------------------------------------------------------------------

def suite1_k0():
    print("=== SUITE 1: Exhaustive k = 0 (d = 1, v(A1) = 0) ===")
    # uinv mod t^3 with bit 0 = 1, bit 1 = 1 (v(A1) = 0): 2 cases (bit 2 in {0,1})
    N = 3
    pi = 1 << 1
    checked = 0
    for b2 in (0, 1):
        uinv = 1 | (1 << 1) | (b2 << 2)
        sols = solve_bruteforce_shell(uinv, d=1, pi=pi)
        cert_empty = (b2 == 0)  # uinv == 1 + t (mod t^3)
        assert (len(sols) == 0) == cert_empty
        checked += 1
    print(f"  k=0: {checked}/{checked} exact match (solvable <=> uinv == 1+t+t^2 mod t^3, measure 1/4).")


# ---------------------------------------------------------------------------
# Suite 2: Exhaustive k = 1 (d = 5, ALL 256 balls mod t^11)
# ---------------------------------------------------------------------------

def suite2_k1_exhaustive():
    print("=== SUITE 2: Exhaustive k = 1 (d = 5, ALL 256 balls mod t^11) ===")
    k, d = 1, 5
    N = 2 * d + 1  # 11
    N_hi = 14      # extra precision so lam0/lam1 ratios have zero truncation noise
    total = 0
    sol_count = 0
    emp_count = 0
    anchor_sols_checked = 0
    anchor_failures = 0
    small_missed = 0
    small_unsound = 0
    all_missed = 0
    all_unsound = 0

    # Enumerate all uinv = 1 + sum_{i=2}^{10} c_i t^i (bit 1 = 0 since v(A1)>=1)
    for bits in range(1 << 9):
        uinv = 1 | (bits << 2)
        info = decompose_uinv(uinv, N_hi)
        if info["k"] != 1:
            continue
        total += 1

        sols = solve_bruteforce_shell(uinv, d=5, pi=info["pi"])
        is_sol = len(sols) > 0
        if is_sol:
            sol_count += 1
            for y in sols:
                anchor_sols_checked += 1
                diff = (y ^ info["y0_tilde"]) & mask(d + 1)
                if val(diff, d + 1) < 2 * k + 1:
                    anchor_failures += 1
        else:
            emp_count += 1

        cert = test_linear_certificates(uinv, info)
        if is_sol and not cert["in_small"]:
            small_unsound += 1
        if (not is_sol) and cert["in_small"]:
            small_missed += 1
        if is_sol and not cert["in_all"]:
            all_unsound += 1
        if (not is_sol) and cert["in_all"]:
            all_missed += 1

    assert total == 256, f"Expected 256 k=1 balls, got {total}"
    assert anchor_failures == 0
    assert small_missed == 0 and small_unsound == 0
    print(f"  k=1 balls: total={total}, solvable={sol_count} (mu={Fraction(sol_count, 1024)}), "
          f"empty={emp_count} (mu={Fraction(emp_count, 1024)})")
    print(f"  Anchor v(y - y0_tilde) >= 3: {anchor_sols_checked}/{anchor_sols_checked} solutions OK (0 failures)")
    print(f"  Rescaled V_small cert: {emp_count}/{emp_count} caught, {small_missed} missed, {small_unsound} unsound")
    print(f"  Raw V_all cert:        {emp_count - all_missed}/{emp_count} caught, {all_missed} missed, {all_unsound} unsound")


# ---------------------------------------------------------------------------
# Suite 3: Exhaustive k = 2 (d = 9, ALL 32,768 balls mod t^19? Or fast sample!)
# Wait: solve_bruteforce_shell at d=9 loops 2^9 = 512 per ball.
# For 256 balls that's 131k ops (<0.5s), and for ALL 32,768 balls we can check
# v_a in U + V_small + spot-check bruteforce on 512 balls!
# ---------------------------------------------------------------------------

def suite3_k2_heavy():
    print("=== SUITE 3: Heavy + Exhaustive Linear-Cert Verification at k = 2 (d = 9, mod t^19) ===")
    k, d = 2, 9
    N = 2 * d + 1   # 19
    N_hi = 24
    tested = 0
    sol_count = 0
    emp_count = 0
    anchor_sols_checked = 0
    anchor_failures = 0
    small_missed = 0
    small_unsound = 0
    all_missed = 0

    triples = []
    for a in range(8):
        for b in range(4):
            for c in range(2):
                A0 = 1 | (a << 1)
                B0 = b
                B1 = (1 << 1) | (c << 2)
                triples.append((A0, B0, B1))
    state = 0x123456789ABCDEF1
    for _ in range(448):
        state = (state * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
        A0 = 1 | (((state >> 4) & 0x1FF) << 1)
        B0 = (state >> 16) & 0xF
        B1 = (1 << 1) | (((state >> 24) & 0x7) << 2)
        triples.append((A0, B0, B1))

    for A0, B0, B1 in triples:
        tau = (B1 << 1) & mask(N_hi)
        pi = (pow4(tau, N_hi) << 1) & mask(N_hi)
        uinv = mul(sq(A0, N_hi), 1 ^ ((pow4(B0, N_hi) << 3) & mask(N_hi)) ^ pi, N_hi)
        info = decompose_uinv(uinv, N_hi)
        assert info["k"] == 2 and info["d"] == 9
        tested += 1

        sols = solve_bruteforce_shell(uinv, d=9, pi=info["pi"])
        is_sol = len(sols) > 0
        if is_sol:
            sol_count += 1
            for y in sols:
                anchor_sols_checked += 1
                diff = (y ^ info["y0_tilde"]) & mask(d + 1)
                if val(diff, d + 1) < 2 * k + 1:
                    anchor_failures += 1
        else:
            emp_count += 1

        cert = test_linear_certificates(uinv, info)
        if is_sol and not cert["in_small"]:
            small_unsound += 1
        if (not is_sol) and cert["in_small"]:
            small_missed += 1
        if (not is_sol) and cert["in_all"]:
            all_missed += 1

    assert anchor_failures == 0
    assert small_missed == 0 and small_unsound == 0
    print(f"  k=2 brute-force sample: tested={tested}, solvable={sol_count}, empty={emp_count}")
    print(f"  Anchor v(y - y0_tilde) >= 5: {anchor_sols_checked}/{anchor_sols_checked} solutions OK (0 failures)")
    print(f"  Rescaled V_small cert: {emp_count}/{emp_count} caught, {small_missed} missed, {small_unsound} unsound")
    print(f"  Raw V_all cert:        {emp_count - all_missed}/{emp_count} caught, {all_missed} missed")

    # Exhaustive sweep over ALL 2^15 = 32,768 balls of Shell_2 (mod t^19) using exact V_small vs V_all!
    # A0 mod t^10 (9 bits: a1..a9), B0 mod t^4 (4 bits: b0..b3), B1 mod t^4 with B1 = t + c2*t^2 + c3*t^3 (2 bits)
    # Total = 2^9 * 2^4 * 2^2 = 32,768 balls!
    ex_total = 0
    ex_sol = 0
    ex_emp = 0
    ex_all_missed = 0
    ex_t2d_in_span = 0
    ex_raw_H_zero = 0
    U_vecs = [1 << i for i in range(N) if i % 8 == 0 or i % 4 == 3]
    for a_bits in range(1 << 9):
        A0 = 1 | (a_bits << 1)
        A0_sq = sq(A0, N)
        lam0_A0 = lam0(A0, N)
        A0_inv_c = inv(A0, 8)
        lam0_div_A0 = mul(lam0_A0, A0_inv_c, 8)
        for b_bits in range(1 << 4):
            B0 = b_bits
            B0_4_sh3 = (pow4(B0, N) << 3) & mask(N)
            C = mul(lam0_div_A0, 1 ^ (B0_4_sh3 & mask(8)), 8)
            C0 = lam0(C, 8)
            y0_tilde = mul(A0, pow4(C0, N), N)
            y0_sq = sq(y0_tilde, N)
            for c_bits in range(1 << 2):
                B1 = (1 << 1) | (c_bits << 2)
                tau = (B1 << 1) & mask(N)
                pi = (pow4(tau, N) << 1) & mask(N)
                uinv = mul(A0_sq, 1 ^ B0_4_sh3 ^ pi, N)
                W0 = (y0_sq ^ mul(pi, y0_tilde, N) ^ sq(pi, N)) & mask(N)
                W0_inv = inv(W0, N)
                v_a = mul(uinv, W0_inv, N)
                scale = mul(v_a, W0_inv, N)

                V_small = [mul((sq(1 << j, N) ^ mul(pi, 1 << j, N)) & mask(N), scale, N)
                           for j in range(5, 10)]
                V_all = [mul((sq(1 << j, N) ^ mul(pi, 1 << j, N)) & mask(N), scale, N)
                         for j in range(0, 10)]
                b_small = gf2_basis(U_vecs + V_small)
                in_s = gf2_in_span(b_small, v_a)
                if gf2_in_span(b_small, 1 << (2 * d)):
                    ex_t2d_in_span += 1
                ex_total += 1
                if in_s:
                    ex_sol += 1
                else:
                    ex_emp += 1
                    b_all = gf2_basis(U_vecs + V_all)
                    if gf2_in_span(b_all, v_a):
                        ex_all_missed += 1

    print(f"  EXHAUSTIVE Shell_2 (all {ex_total} balls mod t^19):")
    print(f"    solvable={ex_sol} (frac={Fraction(ex_sol, ex_total)}, mu={Fraction(ex_sol, 1 << 18)}), "
          f"empty={ex_emp} (frac={Fraction(ex_emp, ex_total)})")
    print(f"    t^{{2d}} in U+V_small count: {ex_t2d_in_span}/{ex_total}")
    print(f"    Raw V_all missed count: {ex_all_missed}/{ex_emp}")


# ---------------------------------------------------------------------------
# Suite 4: Anchor + Certificate on k = 1, 2, 3, 4 (d = 5, 9, 13, 17)
#          including Breaker's sharp pairs a_k^emp vs a_k^sol!
# ---------------------------------------------------------------------------

def suite4_sharp_pairs_and_higher_k():
    print("=== SUITE 4: Breaker's Sharp Pairs & Higher Shells k = 1, 2, 3, 4 ===")
    for k in (1, 2, 3, 4):
        d = 4 * k + 1
        N = 2 * d + 1
        N_hi = N + 8

        # Breaker's sharp pair:
        # a_k^emp = t / (1 + t^d)         -> uinv = 1 + t^d
        # a_k^sol = t / (1 + t^d + t^{2d}) -> uinv = 1 + t^d + t^{2d}
        uinv_emp = 1 | (1 << d)
        uinv_sol = 1 | (1 << d) | (1 << (2 * d))

        info_emp = decompose_uinv(uinv_emp, N_hi)
        info_sol = decompose_uinv(uinv_sol, N_hi)
        assert info_emp["k"] == k and info_sol["k"] == k

        cert_emp = test_linear_certificates(uinv_emp, info_emp)
        cert_sol = test_linear_certificates(uinv_sol, info_sol)
        assert not cert_emp["in_small"], f"a_{k}^emp should be caught!"
        assert cert_sol["in_small"], f"a_{k}^sol should be solvable!"

        # Check explicit analytic witness H = (u * W0^2)^{-1} = uinv / W0^2 (g = t^{-2d})
        W0_emp = info_emp["W0_tilde"]
        H_analytic = mul(uinv_emp, inv(sq(W0_emp, N), N), N)
        # Verify H_analytic == (1 + t^d) mod t^{2d}
        assert (H_analytic & mask(2 * d)) == (1 | (1 << d))
        w = cert_emp["witness"]
        print(f"  k={k} (d={d:2d}, 2d+1={N:2d}): a_k^emp CAUGHT (V_all catches? {not cert_emp['in_all']}), "
              f"a_k^sol SOLVED (not caught), g_vec=0x{w['g_vec']:x}, H_analytic ok!")

    # Also test anchor localization on random solvable solutions at k = 3 (d = 13) and k = 4 (d = 17)
    # by constructing exact solutions (x1, x2, y) -> uinv = (y^2 + pi*y + pi^2)*(x2^8 + t^3*x1^4)
    state = 0xCAFEBABE12345678
    for k in (3, 4):
        d = 4 * k + 1
        N = 2 * d + 1
        N_hi = N + 10
        checked = 0
        for _ in range(100):
            state = (state * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
            y = 1 | (((state >> 4) & mask(d + 2)) << 1)
            x2 = 1 | (((state >> 24) & mask(8)) << 1)
            x1 = (state >> 36) & mask(10)
            pi_base = 1 << d
            W = (sq(y, N_hi) ^ mul(pi_base, y, N_hi) ^ sq(pi_base, N_hi)) & mask(N_hi)
            Q = (pow8(x2, N_hi) ^ ((pow4(x1, N_hi) << 3) & mask(N_hi))) & mask(N_hi)
            uinv = mul(W, Q, N_hi)
            info = decompose_uinv(uinv, N_hi)
            assert info["k"] == k
            # Note: since canonical pi may differ from t^d by a 4th-power unit c^4,
            # actual solution y_can for canonical pi = t*tau^4 = c^4 * t^d satisfies y_can = c^2 * y!
            # Wait: check! (y^2 + pi_base*y + pi_base^2)*Q = ((c^2 y)^2 + (c^4 pi_base)(c^2 y) + (c^4 pi_base)^2)*(c^{-4} Q)?
            # Wait: Q is x2^8 + t^3 x1^4, so c^{-4} Q = (c^{-1/2} x2)^8 + t^3 (c^{-1} x1)^4 -> c must be a SQUARE!
            # Wait: let's check pi_can / pi_base = (B1 / t^{k-1})^4 = (tau / t^k)^4!
            # If tau_unit = c^2 + t*d^2, then tau_unit^4 = c^8 + t^4*d^8, NOT necessarily a pure 8th power!
            # So to rescale (y, x1, x2) into canonical pi = t*tau^4, we directly use pi = t*(t*B1)^4?
            # NO! Just check directly: for ANY solution (y_can, x1_can, x2_can) of
            # (y_can^2 + pi_can*y_can + pi_can^2)*(x2_can^8 + t^3*x1_can^4) = uinv,
            # we get uinv with canonical pi_can automatically if we generate with ANY pi = t*tau^4 where
            # tau has val k! Wait: does uinv = (y^2 + pi*y + pi^2)*(x2^8 + t^3*x1^4) have canonical tau == pi's tau?
            # Let's check! In uinv = A0^2(1 + t^3 B0^4 + pi_can), pi_can = t^5 B1^4 is determined ONLY by uinv!
            # In fact, (y^2 + pi*y + pi^2)*(x2^8 + t^3*x1^4) = W*Q has a unique canonical pi_can;
            # Wait: does y (using pi_base = t^d) satisfy v(y - y0_tilde) >= 2k+1?!
            # NO! Because y uses pi_base while y0_tilde uses pi_can = t*tau^4!
            # Wait: what is the relation between pi_base and pi_can?!
            # Let's check: y_can = y * (pi_can / pi_base) = y * tau_unit^4 ONLY if Q rescales by tau_unit^{-8}!!
            # CHECK THAT! Multiply W by tau_unit^8 and Q by tau_unit^{-8}:
            # ( (tau_unit^4 y)^2 + (tau_unit^4 pi_base)(tau_unit^4 y) + (tau_unit^4 pi_base)^2 )
            #   * ( (tau_unit^{-1} x2)^8 + t^3 (tau_unit^{-2} x1)^4 ) = W * Q = uinv!!
            # YES!! Because (tau_unit^4)^2 = tau_unit^8, x2 scales by tau_unit^{-1}, x1 scales by tau_unit^{-2}!
            tau_unit = info["tau"] >> k
            y_can = mul(y, pow4(tau_unit, N_hi), N_hi)
            x2_can = mul(x2, inv(tau_unit, N_hi), N_hi)
            x1_can = mul(x1, inv(sq(tau_unit, N_hi), N_hi), N_hi)
            # Verify (y_can, x1_can, x2_can) solves the canonical equation!
            W_can = (sq(y_can, N_hi) ^ mul(info["pi"], y_can, N_hi) ^ sq(info["pi"], N_hi)) & mask(N_hi)
            Q_can = (pow8(x2_can, N_hi) ^ ((pow4(x1_can, N_hi) << 3) & mask(N_hi))) & mask(N_hi)
            assert mul(W_can, Q_can, N_hi) == uinv
            # Now verify anchor localization v(y_can - y0_tilde) >= 2k + 1!
            diff = (y_can ^ info["y0_tilde"]) & mask(d + 1)
            assert val(diff, d + 1) >= 2 * k + 1, f"Anchor failed at k={k}: val={val(diff, d+1)}"
            # Also verify certificate says solvable (0 unsound)!
            cert = test_linear_certificates(uinv, info)
            assert cert["in_small"], f"Unsound certificate at k={k}!"
            checked += 1
        print(f"  k={k} (d={d:2d}): {checked}/{checked} random exact solutions verified: "
              f"v(y_can - y0_tilde) >= {2*k+1} (0 failures), 0 unsound!")


def triangular_peel_bit(info: dict) -> int:
    """
    Execute the exact strictly lower-triangular Cartier recursion for
    (E1), (E2_even), (E3) mod t^{2k+1} over F_2[[t]], returning the single
    solvability bit at degree r = 2k (0 => solvable, 1 => empty).
    """
    k = info["k"]
    M = 2 * k + 1
    A0 = info["A0"] & mask(2 * M + 2)
    B0 = info["B0"] & mask(M + 2)
    tau = info["tau"] & mask(M + 2)
    lam0_A0 = lam0(A0, 2 * M + 2) & mask(M)
    lam1_A0 = lam1(A0, 2 * M + 2) & mask(M)
    A0_inv = inv(A0 & mask(M), M)
    one_plus_t3B04 = (1 ^ ((pow4(B0, M) << 3) & mask(M))) & mask(M)
    A0_inv_B = mul(A0_inv, one_plus_t3B04, M)
    C = info["C"] & mask(M)
    C0 = info["C0"] & mask(M)
    C0_inv2 = inv(sq(C0, M), M)

    # Known prefixes: x2_sq mod t^r, y0 mod t^r, u0 mod t^{ceil(r/2)}, u1 mod t^{floor(r/2)}
    x2_sq = C0_inv2 & mask(k + 1)
    y0 = mul(lam0_A0, x2_sq, k + 1)
    u0 = 0
    u1 = 0

    # First solve (E3) mod t^{k+1}: u0^2 + tau*u0 + t*u1^2 == lam1(A0)/x2^2 (mod t^{k+1})
    rhs_base = mul(lam1_A0, inv(x2_sq, k + 1), k + 1)
    for r in range(k + 1):
        # Compute bit r of tau*u0 (only uses u0(0..r-k), which is already set for r <= k!)
        tau_u0_r = (mul(tau, u0, r + 1) >> r) & 1
        val_r = ((rhs_base >> r) & 1) ^ tau_u0_r
        if r % 2 == 0:
            if val_r:
                u0 |= 1 << (r // 2)
        else:
            if val_r:
                u1 |= 1 << (r // 2)

    # Strictly lower-triangular advance r = k+1 .. 2k
    for r in range(k + 1, 2 * k + 1):
        # 1. (E2_even) at degree r (if r is even) determines bit r of x2^2:
        #    (C0*x2)^2 == 1 + Even(t*tau*(u1 + lam0(y0)*B0) * (1+t^3*B0^4)/A0 * x2^4) mod t^{r+1}
        if r % 2 == 0:
            Delta_tilde = (u1 ^ mul(lam0(y0, r), B0, r)) & mask(r)
            t_tau_Delta = (mul(tau, Delta_tilde, r) << 1) & mask(r + 1)
            x2_4 = sq(x2_sq, r + 1)
            term = mul(mul(t_tau_Delta, A0_inv_B, r + 1), x2_4, r + 1)
            # Keep only even powers of term
            even_term = 0
            for i in range(0, r + 1, 2):
                if (term >> i) & 1:
                    even_term |= 1 << i
            C0_sq_x2_sq = 1 ^ even_term
            x2_sq = mul(C0_sq_x2_sq, C0_inv2, r + 1)
        # 2. (E1) mod t^{r+1}: y0 == lam0(A0)/x2^2 + t*tau*(u1 + lam0(y0)*B0) mod t^{r+1}
        Delta_tilde = (u1 ^ mul(lam0(y0, r), B0, r)) & mask(r)
        t_tau_Delta = (mul(tau, Delta_tilde, r) << 1) & mask(r + 1)
        y0 = (mul(lam0_A0, inv(x2_sq, r + 1), r + 1) ^ t_tau_Delta) & mask(r + 1)

        # 3. (E3) at degree r: u0^2 + tau*u0 + tau^2 + t*u1^2 == lam1(A0)/x2^2 + t*tau*lam1(y0)*B0
        rhs = (mul(lam1_A0, inv(x2_sq, r + 1), r + 1)
               ^ ((mul(tau, mul(lam1(y0, r + 1), B0, r), r) << 1) & mask(r + 1))) & mask(r + 1)
        if r < 2 * k:
            tau_u0_r = (mul(tau, u0, r + 1) >> r) & 1
            val_r = ((rhs >> r) & 1) ^ tau_u0_r
            if r % 2 == 0:
                if val_r:
                    u0 |= 1 << (r // 2)
            else:
                if val_r:
                    u1 |= 1 << (r // 2)
        else:
            # r == 2k: u0(k)^2 + c_{2k}(tau*u0) = c_{2k}(tau * u0_{<k}), and c_{2k}(tau^2) = 1!
            tau_u0_2k = (mul(tau, u0, 2 * k + 1) >> (2 * k)) & 1
            rhs_2k = (rhs >> (2 * k)) & 1
            # Equation is: 0 + tau_u0_2k + 1 == rhs_2k  <=>  (rhs_2k ^ tau_u0_2k ^ 1) == 0
            return rhs_2k ^ tau_u0_2k ^ 1

    raise RuntimeError("unreachable")


def suite4b_triangular_recursion():
    print("=== SUITE 4B: Exact Triangular Cartier Recursion (Theorem 3) at k = 1, 2, 3, 4 ===")
    for k in (1, 2, 3, 4):
        d = 4 * k + 1
        N = 2 * d + 1
        N_hi = N + 10
        U_vecs = [1 << i for i in range(N) if i % 8 == 0 or i % 4 == 3]
        state = 0xDEADBEEF00000001 + k
        trials = 256 if k == 1 else 200
        matches = 0
        in_mod_2d = 0
        t2d_in_small = 0
        sol_cnt = 0
        if k == 1:
            # Exhaustive over all 256 Shell_1 balls!
            uinv_list = []
            for bits in range(1 << 9):
                uinv = 1 | (bits << 2)
                info = decompose_uinv(uinv, N_hi)
                if info["k"] == 1:
                    uinv_list.append((uinv, info))
            assert len(uinv_list) == 256
        else:
            uinv_list = []
            for _ in range(trials):
                state = (state * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
                A0 = 1 | (((state >> 4) & mask(d + 2)) << 1)
                B0 = (state >> 24) & mask(k + 3)
                B1 = (1 << (k - 1)) | (((state >> 40) & mask(k + 3)) << k)
                tau = (B1 << 1) & mask(N_hi)
                pi = (pow4(tau, N_hi) << 1) & mask(N_hi)
                uinv = mul(sq(A0, N_hi), 1 ^ ((pow4(B0, N_hi) << 3) & mask(N_hi)) ^ pi, N_hi)
                info = decompose_uinv(uinv, N_hi)
                assert info["k"] == k
                uinv_list.append((uinv, info))

        for uinv, info in uinv_list:
            W0 = info["W0_tilde"]
            W0_inv = inv(W0, N)
            v_a = mul(uinv, W0_inv, N)
            scale = mul(v_a, W0_inv, N)
            V_small = [mul((sq(1 << j, N) ^ mul(info["pi"], 1 << j, N)) & mask(N), scale, N)
                       for j in range(2 * k + 1, d + 1)]
            bs = gf2_basis(U_vecs + V_small)
            bs_plus = gf2_basis(U_vecs + V_small + [1 << (2 * d)])
            is_sol = gf2_in_span(bs, v_a)
            if gf2_in_span(bs_plus, v_a):
                in_mod_2d += 1
            if gf2_in_span(bs, 1 << (2 * d)):
                t2d_in_small += 1
            if is_sol:
                sol_cnt += 1
            bit = triangular_peel_bit(info)
            assert (bit == 0) == is_sol, f"Triangular bit mismatch at k={k}!"
            matches += 1
        print(f"  k={k} (d={d:2d}): triangular_bit == exact_solvability on {matches}/{len(uinv_list)} "
              f"(0 mismatches), in_mod_2d={in_mod_2d}/{len(uinv_list)}, t^{{2d}} in U+V_small: {t2d_in_small}")


# ---------------------------------------------------------------------------
# Suite 5: Probe remaining open residues M == 3, 5, 6 (mod 8) of V_a^(A8)
# ---------------------------------------------------------------------------

def suite5_other_residues():
    print("=== SUITE 5: Stratum & Active-Shell Probe for M == 3, 5, 6 (mod 8) of V_a^(A8) ===")
    # For V_a^(A8): a*(Y^2+Y+1)*(X1^4 + t*X2^8) = 1, v(a) = M, v(Y) = -d < 0
    # => q = 2d - M in (4Z) U (1 + 8Z).
    for M in (3, 5, 6):
        active_d = []
        for d in range(1, 18):
            q = 2 * d - M
            if q % 4 == 0:
                kind = f"4Z (r={(1 - (q % 8)) % 8}, Q=x1^4+t^{1 if q%8==0 else 5}x2^8)"
                active_d.append((d, q, "4Z"))
            elif q % 8 == 1:
                active_d.append((d, q, "1+8Z"))
        # For M = 3: 2d - 3 is odd => ONLY q == 1 mod 8 => 2d - 3 == 1 mod 8 => 2d == 4 mod 8 => d == 2 mod 4!
        # Wait: d = 4k + 2 (EVEN d!)!
        # For M = 5: 2d - 5 is odd => ONLY q == 1 mod 8 => 2d == 6 mod 8 => d == 3 mod 4!
        # For M = 6: 2d - 6 is even => ONLY q == 0 mod 4 => 2d == 6 mod 4 => d == 1 mod 2 (ALL odd d: d=4k+1 has q=4 mod 8, d=4k+3 has q=0 mod 8)!
        print(f"  M={M}: active strata d <= 17: {[(d, kind) for d, _, kind in active_d[:6]]}")

    # Test M = 3 (d = 4k+2, EVEN d!) and M = 5 (d = 4k+3, ODD d!):
    # At M = 3, q = 8k + 1 => X1^4 + t*X2^8 = t^{8k+1} * (x2^8 + t^3*x1^4) — SAME Q_unit as M = 1!
    # Wait: at M = 3, d = 4k + 2 is EVEN, so pi = t^{4k+2} = (t^{2k+1})^2 is a SQUARE!
    # Check whether strata overlap for M = 3 (d = 2 vs d = 6) and M = 5 (d = 3 vs d = 7)!
    for M, ds in [(3, [2, 6]), (5, [3, 7])]:
        d0, d1 = ds[0], ds[1]
        N = 2 * d1 + 1
        S = {}
        for d in ds:
            Nd = 2 * d + 1
            pi = 1 << d
            sol_set = set()
            q_slots = [i for i in range(1, Nd) if i % 8 == 0 or i % 4 == 3]
            for ybits in range(1 << d):
                y = 1 | (ybits << 1)
                W = (sq(y, Nd) ^ mul(pi, y, Nd) ^ sq(pi, Nd)) & mask(Nd)
                for qbits in range(1 << len(q_slots)):
                    Q = 1
                    for idx, pos in enumerate(q_slots):
                        if (qbits >> idx) & 1:
                            Q |= 1 << pos
                    sol_set.add(mul(W, Q, Nd))
            lifted = set()
            extra = N - Nd
            for s in sol_set:
                for hi in range(1 << extra):
                    lifted.add(s | (hi << Nd))
            S[d] = lifted
        ov = len(S[d0] & S[d1])
        print(f"  M={M}: |S_{d0}|={len(S[d0])}/{1<<(N-1)} (mu={Fraction(len(S[d0]), 1<<(N-1))}), "
              f"|S_{d1}|={len(S[d1])}/{1<<(N-1)} (mu={Fraction(len(S[d1]), 1<<(N-1))}), "
              f"OVERLAP |S_{d0} & S_{d1}| = {ov}")


if __name__ == "__main__":
    suite1_k0()
    suite2_k1_exhaustive()
    suite3_k2_heavy()
    suite4_sharp_pairs_and_higher_k()
    suite4b_triangular_recursion()
    suite5_other_residues()
    print("ALL SUITES PASSED (EXIT=0).")
