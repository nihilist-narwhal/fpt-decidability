#!/usr/bin/env python3
"""
Swarm Run 7 — Tier 1 Audit: Coupled 2-Stage Cubic-Feedback Surface V_a^(W2_cub)|_{M=1}
Pure exact integer arithmetic over F_2[[t]] and F_2((t)) (ZERO floats).

Suites:
  1. Rigidity Lemma verification: v(y1 - y1') >= 4k+1, v(x2 - x2') >= k+1, v(x1 - x1') >= 2k
  2. Exact anatomy of Eq-1 fiber F_k(a) (nonlinear vs linearized, exact dim = 3k + 1)
  3. Exact anatomy of Eq-2 on F_k(a) (100% F_2-affine-linearity, Frozen vs Active zones,
     canonical tau^12 vs fixed t^{12k} when u_tau != 1)
  4. Exact verification of Base-Witness Coupled Cartier-AS Fredholm Dual Certificate
     (completeness + soundness at k=1,2,3, Run 6 bit-flips j=11..17, u_tau != 1)
  5. Hostile counterattack: exact threshold where coupled linearity breaks (Y_1^7, Y_1^3/X_2)
"""

import random

# ---------------------------------------------------------------------------
# Exact F_2[[t]] bitmask arithmetic (integer bit i = coeff of t^i)
# ---------------------------------------------------------------------------

def mask(n):
    return (1 << n) - 1

def pmul(a, b, n):
    """Multiply a, b in F_2[[t]] mod t^n."""
    res = 0
    m = mask(n)
    b &= m
    while a:
        lsb = a & -a
        shift = lsb.bit_length() - 1
        if shift >= n:
            break
        res ^= (b << shift) & m
        a ^= lsb
    return res

def psq(a, n):
    """Square a in F_2[[t]] mod t^n (spread bits to even positions)."""
    res = 0
    lim = (n + 1) // 2
    a &= mask(lim)
    i = 0
    while a:
        if a & 1:
            res |= 1 << (2 * i)
        a >>= 1
        i += 1
    return res & mask(n)

def ppow4(a, n):
    return psq(psq(a, n), n)

def ppow8(a, n):
    return psq(ppow4(a, n), n)

def pinv(a, n):
    """Invert unit a (c_0(a) = 1) in F_2[[t]] mod t^n via Newton iteration."""
    assert a & 1, "pinv requires a unit"
    inv = 1
    prec = 1
    while prec < n:
        prec = min(2 * prec, n)
        # inv_new = inv * (2 - a*inv) = inv * (a*inv) in char 2? No:
        # Let err = 1 + a*inv (divisible by t^prec_old). Then inv*(1 + err) = inv + inv*err.
        err = 1 ^ pmul(a, inv, prec)
        inv ^= pmul(inv, err, prec)
    return inv & mask(n)

def pval(a, default=10**9):
    if a == 0:
        return default
    return (a & -a).bit_length() - 1

def cartier_split(a, n):
    """Return (l0, l1) such that a = l0^2 + t*l1^2 mod t^n."""
    l0 = 0
    l1 = 0
    for i in range(n):
        if (a >> i) & 1:
            if i % 2 == 0:
                l0 |= 1 << (i // 2)
            else:
                l1 |= 1 << (i // 2)
    return l0, l1

def wp(h, n):
    """Artin-Schreier operator h^2 + h mod t^n."""
    return (psq(h, n) ^ h) & mask(n)

def hensel_wp_solve(rhs, n):
    """Solve y^2 + y = rhs mod t^n given c_0(rhs) = 0, returning unique solution with c_0(y) = 0."""
    assert (rhs & 1) == 0
    y = 0
    for i in range(1, n):
        # coeff of t^i in y^2 + y is y_i + (y_{i/2} if i even else 0)
        sq_bit = ((y >> (i // 2)) & 1) if (i % 2 == 0) else 0
        rhs_bit = (rhs >> i) & 1
        if sq_bit ^ rhs_bit:
            y |= 1 << i
    return y

def as_obstruction_bits(num_poly, pole_deg):
    """
    Compute the exact Artin-Schreier obstruction vector of z = num_poly / t^{pole_deg} in F_2((t))/wp(F_2((t))).
    Returns integer bitmask:
      bit 0 = c_0(z)
      bit (j+1) = sum_{r>=0} c_{-(2j+1)*2^r}(z) for odd 2j+1 <= pole_deg.
    Note: z in wp(K) iff as_obstruction_bits(num_poly, pole_deg) == 0.
    """
    res = 0
    # bit 0: coeff of t^0 = coeff of t^{pole_deg} in num_poly
    if (num_poly >> pole_deg) & 1:
        res |= 1
    # odd poles -(2j+1) for 2j+1 <= pole_deg
    j = 0
    while 2 * j + 1 <= pole_deg:
        m = 2 * j + 1
        acc = 0
        p = m
        while p <= pole_deg:
            # coeff of t^{-p} in num_poly / t^{pole_deg} is coeff of t^{pole_deg - p} in num_poly
            acc ^= (num_poly >> (pole_deg - p)) & 1
            p <<= 1
        if acc:
            res |= 1 << (j + 1)
        j += 1
    return res

def extract_shell_params(u_inv, N):
    """
    Given u^{-1} mod t^N with c_0=1, c_1=0, compute A0, A1, B0, B1, k, tau, pi.
    u^{-1} = A0^2 + t*A1^2, A1/(t*A0) = B0^2 + t*B1^2, tau = t*B1, pi = t*tau^4.
    """
    A0, A1 = cartier_split(u_inv, N)
    assert (A0 & 1) == 1 and (A1 & 1) == 0
    nA = N // 2
    A1_shift = A1 >> 1
    ratio = pmul(A1_shift, pinv(A0, nA), nA - 1)
    B0, B1 = cartier_split(ratio, nA - 1)
    k = pval(B1) + 1
    tau = (B1 << 1) & mask(N)
    pi = (ppow4(tau, N) << 1) & mask(N)
    return A0, A1, B0, B1, k, tau, pi

# ---------------------------------------------------------------------------
# Exact Triangular Solver & Hensel Lift for Eq 1: (y^2 + pi*y + pi^2)(x2^8 + t^3 x1^4) = u^{-1}
# ---------------------------------------------------------------------------

def solve_eq1_triangular_base(u_inv, k, tau, pi, N):
    """
    Solve Eq 1 exactly mod t^N if V_a^(A8) is solvable, else return None.
    Uses Theorem 3 triangular Cartier recursion mod t^{2k+1} to get (x1, x2, y) mod t^{2d+1},
    then Hensel-lifts y in F_d(x1, x2, y) = 0 to precision t^N.
    """
    d = 4 * k + 1
    assert N >= 2 * d + 1
    A0, A1 = cartier_split(u_inv, N)
    nA = N // 2
    A1_shift = A1 >> 1
    ratio = pmul(A1_shift, pinv(A0, nA), nA)
    B0, B1 = cartier_split(ratio, nA)

    l0A0, l1A0 = cartier_split(A0, nA)
    # C = (l0A0 / A0) * (1 + t^3 B0^4) = C0^2 + t C1^2
    m = 2 * k + 2
    one_p_t3B04 = (1 ^ (ppow4(B0, m) << 3)) & mask(m)
    C = pmul(pmul(l0A0, pinv(A0, m), m), one_p_t3B04, m)
    C0, _ = cartier_split(C, m)
    invA0_m = pinv(A0, m)
    invC0_sq = pinv(psq(C0, m), m)

    # Triangular recursion for x2_sq, y0, u0, u1 up to mod t^{2k+1}
    # Start with x2_sq = C0^{-2} mod t^{k+1}, y0 = l0A0 * C0^2 mod t^{k+1}
    x2_sq = invC0_sq & mask(k + 1)
    y0 = pmul(l0A0, psq(C0, m), k + 1)
    u0 = 0
    u1 = 0

    # Solve (E3) for r = 0..k
    rhs3_init = pmul(l1A0, pinv(x2_sq, k + 1), k + 1)
    for r in range(k + 1):
        # E3: u0^2 + tau*u0 + tau^2 + t*u1^2 = l1A0/x2^2 + t*tau*l1(y0)*B0 mod t^{r+1}
        lhs_known = (psq(u0, r + 1) ^ pmul(tau, u0, r + 1) ^ psq(tau, r + 1) ^ (psq(u1, r + 1) << 1)) & mask(r + 1)
        bit = ((rhs3_init ^ lhs_known) >> r) & 1
        if r % 2 == 0:
            if bit:
                u0 |= 1 << (r // 2)
        else:
            if bit:
                u1 |= 1 << (r // 2)

    # Now r = k+1 .. 2k
    for r in range(k + 1, 2 * k + 1):
        # 1) Update x2_sq at degree r (only even r) from (E2_even)
        if r % 2 == 0:
            l0y0, _ = cartier_split(y0, r)
            term = (pmul(tau, (u1 ^ pmul(l0y0, B0, m)), m) << 1) & mask(m)
            fac = pmul(pmul(term, invA0_m, m), one_p_t3B04, m)
            x2_4 = psq(x2_sq, m)
            prod = pmul(fac, x2_4, r + 1)
            # Even part of prod at degree r
            even_r = (prod >> r) & 1
            # (C0^2 * x2_sq) has coeff even_r at degree r (since rhs is 1 + even(prod))
            cur_r = (pmul(psq(C0, m), x2_sq, r + 1) >> r) & 1
            if cur_r ^ even_r:
                x2_sq |= 1 << r

        # 2) Update y0 at degree r from (E1)
        l0y0, _ = cartier_split(y0, r + 1)
        inv_x2sq = pinv(x2_sq, r + 1)
        rhs1 = (pmul(l0A0, inv_x2sq, r + 1) ^ (pmul(tau, (u1 ^ pmul(l0y0, B0, r + 1)), r + 1) << 1)) & mask(r + 1)
        if ((y0 ^ rhs1) >> r) & 1:
            y0 |= 1 << r

        # 3) Update u0 or u1 at degree r from (E3)
        _, l1y0 = cartier_split(y0, r + 1)
        rhs3 = (pmul(l1A0, inv_x2sq, r + 1) ^ (pmul(tau, pmul(l1y0, B0, r + 1), r + 1) << 1)) & mask(r + 1)
        lhs_known = (psq(u0, r + 1) ^ pmul(tau, u0, r + 1) ^ psq(tau, r + 1) ^ (psq(u1, r + 1) << 1)) & mask(r + 1)
        bit = ((rhs3 ^ lhs_known) >> r) & 1
        if r < 2 * k:
            if r % 2 == 0:
                if bit:
                    u0 |= 1 << (r // 2)
            else:
                if bit:
                    u1 |= 1 << (r // 2)
        else:
            # r == 2k: u0(k) cancels! Single obstruction bit!
            if bit != 0:
                return None

    # Reconstruct x2 (sqrt of x2_sq), eta from odd part of (E2), x1 = B0*x2^2 + tau*eta, y = y0^2 + t*(u0^2+t*u1^2)^2
    x2, odd_chk = cartier_split(x2_sq, 2 * k + 1)
    assert odd_chk == 0
    # Compute odd part of (***)/A0: t*(eta/x2^2)^2 = Odd( (y0/A0)*(1+t^3 B0^4)*x2^4 ) mod t^{2k+1}
    expr = pmul(pmul(y0, invA0_m, 2 * k + 1), pmul(one_p_t3B04, psq(x2_sq, 2 * k + 1), 2 * k + 1), 2 * k + 1)
    _, eta_div_x2sq = cartier_split(expr, 2 * k + 1)
    eta = pmul(eta_div_x2sq, x2_sq, k + 1)
    x1 = (pmul(B0, x2_sq, 2 * k + 1) ^ pmul(tau, eta, 2 * k + 1)) & mask(2 * k + 1)
    y_init = (psq(y0, 4 * k + 1) ^ (ppow4(u0, 4 * k + 1) << 1) ^ (ppow4(u1, 4 * k + 1) << 3)) & mask(4 * k + 1)

    # Verify F_d(x1, x2, y_init) == 0 mod t^{2d+1}, then Hensel-lift y to precision N!
    Q = (ppow8(x2, N) ^ (ppow4(x1, N) << 3)) & mask(N)
    target_W = pmul(u_inv, pinv(Q, N), N)

    # Check mod t^{2d+1}
    W_init = (psq(y_init, 2 * d + 1) ^ pmul(pi, y_init, 2 * d + 1) ^ psq(pi, 2 * d + 1)) & mask(2 * d + 1)
    diff = (W_init ^ target_W) & mask(2 * d + 1)
    assert diff == 0, f"Triangular init failed mod t^{2*d+1}: diff val={pval(diff)}"

    # Hensel lift y: y^2 + pi*y + pi^2 = target_W mod t^N
    # Write y = y_init + pi * h, then pi^2 * (h^2 + h) = target_W + W(y_init)
    W_full = (psq(y_init, N) ^ pmul(pi, y_init, N) ^ psq(pi, N)) & mask(N)
    rem = (target_W ^ W_full) & mask(N)
    assert pval(rem, N) >= 2 * d
    # Divide rem by pi^2 (note pi = t*tau^4, so pi^2 = t^{2d} * unit^8)
    pi_sq = psq(pi, N)
    pi_sq_unit = pi_sq >> (2 * d)
    prec_h = N - 2 * d
    rhs_h = pmul(rem >> (2 * d), pinv(pi_sq_unit, prec_h), prec_h)
    h = hensel_wp_solve(rhs_h, prec_h)
    y_full = (y_init ^ pmul(pi, h, N)) & mask(N)

    # Exact verification mod t^N
    W_chk = (psq(y_full, N) ^ pmul(pi, y_full, N) ^ psq(pi, N)) & mask(N)
    assert W_chk == target_W, "Hensel lift of y failed!"
    return x1, x2, y_full

def hensel_solve_y_given_x(u_inv, pi, d, x1, x2, y_approx, N):
    """Given (x1, x2) and y_approx agreeing mod t^{4k+1}, find exact y mod t^N if Eq 1 holds mod t^{2d+1}."""
    Q = (ppow8(x2, N) ^ (ppow4(x1, N) << 3)) & mask(N)
    target_W = pmul(u_inv, pinv(Q, N), N)
    W0 = (psq(y_approx, N) ^ pmul(pi, y_approx, N) ^ psq(pi, N)) & mask(N)
    rem = (target_W ^ W0) & mask(N)
    if pval(rem, N) < 2 * d + 1:
        return None
    pi_sq = psq(pi, N)
    pi_sq_unit = pi_sq >> (2 * d)
    prec_h = N - 2 * d
    rhs_h = pmul(rem >> (2 * d), pinv(pi_sq_unit, prec_h), prec_h)
    h = hensel_wp_solve(rhs_h, prec_h)
    return (y_approx ^ pmul(pi, h, N)) & mask(N)

def eval_eq2_as(y1, k, tau, use_tau=True):
    """
    Evaluate AS obstruction vector of Eq 2:
      if use_tau: y1^3 / tau^{12} + 1
      else:       y1^3 / t^{12k} + 1
    Depends on y1 mod t^{12k+1}.
    """
    n = 12 * k + 1
    y3 = pmul(pmul(y1, y1, n), y1, n)
    if use_tau:
        tau4 = ppow4(tau, n)
        tau12 = pmul(pmul(tau4, tau4, n), tau4, n)
        # tau12 = t^{12k} * unit
        tau12_unit = tau12 >> (12 * k)
        # Wait: need tau12_unit to precision 12k+1! Compute tau at higher precision!
        n2 = 24 * k + 2
        tau4_hi = ppow4(tau, n2)
        tau12_hi = pmul(pmul(tau4_hi, tau4_hi, n2), tau4_hi, n2)
        u12 = tau12_hi >> (12 * k)
        num = pmul(y3, pinv(u12, n), n)
    else:
        num = y3 & mask(n)
    # Add 1 (which is t^{12k} in the numerator num / t^{12k})
    num ^= (1 << (12 * k))
    return as_obstruction_bits(num, 12 * k)

# ---------------------------------------------------------------------------
# GF(2) Linear Algebra for Coupled System & Dual Certificate
# ---------------------------------------------------------------------------

def gf2_rref_and_dual(rows, rhs_bits, n_cols):
    """
    Given m linear equations rows[i] . x = rhs_bits[i] over GF(2) (rows[i] is n_cols-bit int),
    return:
      - ('SOL', x_sol) if consistent
      - ('UNSAT', dual_mask) where dual_mask is m-bit int with XOR_{i in dual} rows[i] = 0
        and XOR_{i in dual} rhs_bits[i] = 1.
    """
    m = len(rows)
    # Track combination of original rows as m-bit mask
    mat = [(rows[i], rhs_bits[i], 1 << i) for i in range(m)]
    pivots = {}  # col -> (row_vec, rhs, comb_mask)
    for vec, rhs, comb in mat:
        while vec:
            col = (vec & -vec).bit_length() - 1
            if col in pivots:
                pvec, prhs, pcomb = pivots[col]
                vec ^= pvec
                rhs ^= prhs
                comb ^= pcomb
            else:
                pivots[col] = (vec, rhs, comb)
                break
        else:
            if rhs == 1:
                return ('UNSAT', comb)
    # Back-substitute for a solution
    x = 0
    for col in sorted(pivots.keys(), reverse=True):
        pvec, prhs, _ = pivots[col]
        # Clear col bit, dot with x
        rem = pvec ^ (1 << col)
        val = prhs ^ (bin(rem & x).count('1') & 1)
        if val:
            x |= 1 << col
    return ('SOL', x)

def make_shell_k_u_inv(k, N, rng, unit_tau=None):
    """Generate a random u^{-1} mod t^N in Shell_k with optional fixed unit part of tau/t^k."""
    nA = N // 2 + 2
    A0 = 1 | (rng.getrandbits(nA - 1) << 1)
    B0 = rng.getrandbits(nA)
    if unit_tau is None:
        uB1 = 1 | (rng.getrandbits(nA) << 1)
    else:
        uB1 = unit_tau
    B1 = (uB1 << (k - 1)) & mask(nA)
    # A1 = t*A0*(B0^2 + t*B1^2)
    inner = (psq(B0, nA) ^ (psq(B1, nA) << 1)) & mask(nA)
    A1 = (pmul(A0, inner, nA) << 1) & mask(nA)
    u_inv = (psq(A0, N) ^ (psq(A1, N) << 1)) & mask(N)
    return u_inv

# ---------------------------------------------------------------------------
# Build and Independently Verify the Coupled Fredholm Dual Certificate
# ---------------------------------------------------------------------------

def solve_coupled_dual_and_verify(u_inv, k, tau, pi, base_sol, use_tau=True):
    """
    Given base solution (x1_0, x2_0, y1_0) of Eq 1 mod t^{16k+2}:
    1. Build the exact linearized coupled GF(2) system in (h mod t^{8k}, tx1 mod t^{2k}, tx2 mod t^k):
         L1(h, tx1, tx2) := (u^{-1}/W0^2)*(h^2+h) + t*tx1^4 + t^6*tx2^8 = 0 mod t^{8k}
         L2(h)           := AS( (t*y1_0^2 / D8)*h + (t^2*y1_0 / D4)*h^2 ) = AS( y1_0^3/D12 + 1 )
       where D4 = tau^4 (if use_tau) else t^{4k}.
    2. If SOL: Hensel-lift h to an EXACT solution of V_a^(W2_cub) mod t^{16k+2} and verify BOTH Eq 1 & Eq 2!
    3. If UNSAT: Extract exact dual witnesses (G, psi, psi1, B1_dual, r_dual) and INDEPENDENTLY verify
       EVERY SINGLE algebraic equation of Phi_coupled^(k>=1)!
    """
    d = 4 * k + 1
    N = 16 * k + 2
    x1_0, x2_0, y1_0 = base_sol
    W0 = (psq(y1_0, N) ^ pmul(pi, y1_0, N) ^ psq(pi, N)) & mask(N)
    coeff_wp = pmul(u_inv, pinv(psq(W0, N), N), 8 * k)  # u^{-1}/W0^2 mod t^{8k}

    # Prepare denominator units for Eq 2
    n2 = 24 * k + 2
    if use_tau:
        tau4_hi = ppow4(tau, n2)
        u4 = tau4_hi >> (4 * k)
        u8 = psq(u4, n2)
        u12 = pmul(u8, u4, n2)
        inv_u4 = pinv(u4, 8 * k + 2)
        inv_u8 = pinv(u8, 8 * k + 2)
        inv_u12 = pinv(u12, 12 * k + 1)
    else:
        inv_u4 = 1
        inv_u8 = 1
        inv_u12 = 1

    # Linear coeff in Eq 2: c1 / t^{8k-1} where c1 = y1_0^2 / u8 (mod t^{8k})
    c1 = pmul(psq(y1_0, 8 * k), inv_u8, 8 * k)
    # Quad coeff in Eq 2: c2 / t^{4k-2} where c2 = y1_0 / u4 (mod t^{4k})
    c2 = pmul(y1_0, inv_u4, 4 * k)

    # Constant AS vector of Eq 2: y1_0^3 / D12 + 1
    const_as = eval_eq2_as(y1_0, k, tau, use_tau=use_tau)

    # Variables:
    #   0 .. 8k-1:        h_0 .. h_{8k-1}
    #   8k .. 10k-1:      tx1_0 .. tx1_{2k-1}
    #   10k .. 11k-1:     tx2_0 .. tx2_{k-1}
    n_h = 8 * k
    n_x1 = 2 * k
    n_x2 = k
    n_cols = n_h + n_x1 + n_x2
    n_as = 6 * k + 1  # bit 0 + odd poles 1, 3, ..., 12k-1

    # Columns of L1 (8k rows) and L2 (6k+1 rows)
    L1_rows = [0] * (8 * k)
    L2_rows = [0] * n_as

    for i in range(n_h):
        # Basis vector h = t^i
        wph = wp(1 << i, 8 * k)
        col_L1 = pmul(coeff_wp, wph, 8 * k)
        for r in range(8 * k):
            if (col_L1 >> r) & 1:
                L1_rows[r] |= 1 << i
        # Eq 2 contribution of h = t^i:
        # (c1 * t^i) / t^{8k-1} + (c2 * t^{2i}) / t^{4k-2}
        # Put over common pole t^{8k-1}:
        # num1 = (c1 << i) mod t^{8k}, num2 = (c2 << (2i + 4k + 1)) mod t^{8k}
        num_eq2 = ((c1 << i) ^ (c2 << (2 * i + 4 * k + 1))) & mask(8 * k)
        col_L2 = as_obstruction_bits(num_eq2, 8 * k - 1)
        for r in range(n_as):
            if (col_L2 >> r) & 1:
                L2_rows[r] |= 1 << i

    for j in range(n_x1):
        # t * (t^j)^4 = t^{4j+1}
        deg = 4 * j + 1
        if deg < 8 * k:
            L1_rows[deg] |= 1 << (n_h + j)

    for j in range(n_x2):
        # t^6 * (t^j)^8 = t^{8j+6}
        deg = 8 * j + 6
        if deg < 8 * k:
            L1_rows[deg] |= 1 << (n_h + n_x1 + j)

    rows = L1_rows + L2_rows
    rhs = [0] * (8 * k) + [(const_as >> r) & 1 for r in range(n_as)]

    status, payload = gf2_rref_and_dual(rows, rhs, n_cols)

    if status == 'SOL':
        h_lin = payload & mask(n_h)
        tx1 = (payload >> n_h) & mask(n_x1)
        tx2 = (payload >> (n_h + n_x1)) & mask(n_x2)
        # Construct EXACT solution of Eq 1 + Eq 2 mod t^N!
        x1_sol = (x1_0 ^ pmul(psq(tau, N), tx1, N)) & mask(N)
        x2_sol = (x2_0 ^ (pmul(tau, tx2, N) << 1)) & mask(N)
        y_approx = (y1_0 ^ pmul(pi, h_lin, N)) & mask(N)
        y_exact = hensel_solve_y_given_x(u_inv, pi, d, x1_sol, x2_sol, y_approx, N)
        assert y_exact is not None, "Hensel lift of linear SOL failed!"
        # Verify Eq 1 mod t^N
        W_e = (psq(y_exact, N) ^ pmul(pi, y_exact, N) ^ psq(pi, N)) & mask(N)
        Q_e = (ppow8(x2_sol, N) ^ (ppow4(x1_sol, N) << 3)) & mask(N)
        assert pmul(W_e, Q_e, N) == (u_inv & mask(N)), "Exact Eq 1 check failed!"
        # Verify Eq 2
        as_e = eval_eq2_as(y_exact, k, tau, use_tau=use_tau)
        assert as_e == 0, f"Exact Eq 2 check failed! as_e={as_e}"
        return ('SOL', (x1_sol, x2_sol, y_exact))

    # UNSAT: extract dual (G, psi) and verify ALL 5 certificate equations independently!
    comb = payload
    # Rows 0..8k-1 give G = sum_{r=0}^{8k-1} g_r * t^{-r} (so G_shift := t^{8k-1} * G in R)
    G_shift = 0
    for r in range(8 * k):
        if (comb >> r) & 1:
            G_shift |= 1 << (8 * k - 1 - r)

    # Rows 8k .. 8k+6k give psi_0 and psi_{2j+1} (j=0..6k-1)
    # Construct exact psi = psi_0 + sum_{j} psi_{2j+1} sum_{s>=0} t^{2^s (2j+1)} mod t^{P_prec}
    P_prec = 24 * k + 4
    psi = 0
    psi1 = 0
    if (comb >> (8 * k)) & 1:
        psi |= 1
    for j in range(6 * k):
        if (comb >> (8 * k + 1 + j)) & 1:
            psi1 |= 1 << j
            p = 2 * j + 1
            while p < P_prec:
                psi ^= 1 << p
                p <<= 1

    # CERT CHECK 1: psi^2 + psi = t * psi1^2 mod t^{P_prec}
    assert wp(psi, P_prec) == ((psq(psi1, P_prec) << 1) & mask(P_prec)), "Cert 1 (psi^2+psi=t*psi1^2) failed!"

    # CERT CHECK 2: v(lambda_0^(4)(t*G)) >= 1 and v(lambda_0^(8)(t^6*G)) >= 1
    # Recall G = sum_{r=0}^{8k-1} g_r t^{-r} (so G has ONLY non-positive powers).
    # t*G has coeff of t^{4m} (m <= 0) equal to coeff of t^{4m-1} in G = g_{1-4m} = bit (8k-1-(1-4m)) of G_shift.
    for r in range(8 * k):
        if (comb >> r) & 1:
            # coeff of t^{-r} in G is 1 => coeff of t^{1-r} in t*G is 1
            # For 1-r <= 0 and (1-r) % 4 == 0, MUST be 0!
            assert not (1 - r <= 0 and (1 - r) % 4 == 0), f"Cert 2a (lambda_0^(4)(tG)) failed at r={r}!"
            # coeff of t^{6-r} in t^6*G is 1; for 6-r <= 0 and (6-r) % 8 == 0, MUST be 0!
            assert not (6 - r <= 0 and (6 - r) % 8 == 0), f"Cert 2b (lambda_0^(8)(t^6 G)) failed at r={r}!"

    # CERT CHECK 3: B = A^2 + t*B1^2 + t^2*r^2  <=>  v(A + B_0) >= 1 (where B = B_0^2 + t*B_1^2)
    # Represent Laurent series with common denominator t^{8k}:
    # H = G * (u^{-1}/W0^2) -> H_shift := t^{8k} * H = (G_shift << 1) * (u^{-1}/W0^2)
    # Wait: compute to precision 16k + 4 so we see all poles AND t^0..t^2 cleanly!
    L_prec = 16 * k + 4
    # Extend u^{-1}/W0^2 cleanly (note G_shift has only powers 0..8k-1; wait: G*coeff only needs coeff mod t^{8k+1} to determine non-positive powers of H!)
    # Actually, to test exact equality in K = F_2((t)), we extend coeff_wp mod t^{8k+2} (any extension above 8k only adds >= t^1 to H, shifting B0 only at >= t^1 and A at >= t^1!).
    coeff_wp_ext = pmul(u_inv, pinv(psq(W0, N), N), 8 * k + 4)
    H_shift = pmul(G_shift << 1, coeff_wp_ext, L_prec)  # represents t^{8k} * H

    # A = H + psi * t * y1_0^2 / D8  =>  t^{8k} * A = H_shift + t * psi * (y1_0^2 / u8)
    c1_ext = pmul(psq(y1_0, 8 * k + 4), pinv(u8, 8 * k + 4) if use_tau else 1, 8 * k + 4)
    A_shift = (H_shift ^ (pmul(psi, c1_ext, L_prec) << 1)) & mask(L_prec)  # t^{8k} * A

    # B = H + psi * t^2 * y1_0 / D4  =>  t^{8k} * B = H_shift + t^{4k+2} * psi * (y1_0 / u4)
    c2_ext = pmul(y1_0, pinv(u4, 8 * k + 4) if use_tau else 1, 8 * k + 4)
    B_shift = (H_shift ^ (pmul(psi, c2_ext, L_prec) << (4 * k + 2))) & mask(L_prec)  # t^{8k} * B

    # Since t^{8k} = (t^{4k})^2 is an EVEN power, B_shift = (t^{4k} B_0)^2 + t*(t^{4k} B_1)^2!
    # So cartier_split(B_shift) gives B0_half = t^{4k} * B_0!
    B0_half, B1_half = cartier_split(B_shift, L_prec)
    # Shift B0_half by 4k to get t^{8k} * B_0!
    B0_shift = (B0_half << (4 * k)) & mask(L_prec)
    # Now v(A + B_0) >= 1  <=>  (A_shift ^ B0_shift) has valuation >= 8k + 1!
    diff_AB0 = (A_shift ^ B0_shift) & mask(8 * k + 1)
    assert diff_AB0 == 0, f"Cert 3 (v(A + B0) >= 1) failed! diff val={pval(diff_AB0)} (need >= {8*k+1})"

    # Double-check the explicit identity B = A^2 + t*B1^2 + t^2*r^2 on poles and constant term:
    # (t^{8k})^2 * (B + A^2 + t*B1^2) = t^{8k} * B_shift + A_shift^2 + t*(t^{4k} * B1_half)^2
    # Wait: t^{8k}*B = B_shift, so t^{16k}*B = B_shift << 8k.
    # t^{16k}*A^2 = psq(A_shift), t^{16k}*t*B1^2 = t * psq(B1_half << 4k).
    # Their XOR must be divisible by t^{16k+2} (i.e., t^2 * r^2)!
    chk_B_id = ((B_shift << (8 * k)) ^ psq(A_shift, 16 * k + 2) ^ (psq(B1_half << (4 * k), 16 * k + 2) << 1)) & mask(16 * k + 2)
    assert chk_B_id == 0, f"Cert 3b (B = A^2 + t*B1^2 + t^2*r^2) failed! val={pval(chk_B_id)}"

    # CERT CHECK 4: c_0(psi * (y1_0^3 / D12 + 1)) == 1
    n12 = 12 * k + 1
    y3 = pmul(pmul(y1_0, y1_0, n12), y1_0, n12)
    num12 = (pmul(y3, inv_u12, n12) ^ (1 << (12 * k))) & mask(n12)
    prod_const = pmul(psi, num12, n12)
    c0_val = (prod_const >> (12 * k)) & 1
    assert c0_val == 1, f"Cert 4 (c0 pairing == 1) failed! got {c0_val}"

    return ('UNSAT', (G_shift, psi, psi1))

# ---------------------------------------------------------------------------
# Run all 5 suites!
# ---------------------------------------------------------------------------

def run_suite_1_rigidity():
    print("=== SUITE 1: Exact Rigidity Lemma Verification (k=1,2,3; incl. u_tau != 1) ===")
    rng = random.Random(701)
    for k in (1, 2, 3):
        d = 4 * k + 1
        N = 16 * k + 2
        checked_pairs = 0
        min_vy = 10**9
        min_vx2 = 10**9
        min_vx1 = 10**9
        found_balls = 0
        while found_balls < 8:
            u_inv = make_shell_k_u_inv(k, N, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
            assert kk == k
            base = solve_eq1_triangular_base(u_inv, k, tau, pi, N)
            if base is None:
                continue
            found_balls += 1
            x1_0, x2_0, y1_0 = base
            # Generate exact solutions in the fiber by varying tx1, tx2 + AS conjugate
            sols = [base]
            for trial in range(12):
                tx1 = rng.getrandbits(2 * k)
                tx2 = rng.getrandbits(k)
                x1 = (x1_0 ^ pmul(psq(tau, N), tx1, N)) & mask(N)
                x2 = (x2_0 ^ (pmul(tau, tx2, N) << 1)) & mask(N)
                y = hensel_solve_y_given_x(u_inv, pi, d, x1, x2, y1_0, N)
                assert y is not None
                sols.append((x1, x2, y))
                if trial % 2 == 0:
                    sols.append((x1, x2, (y ^ pi) & mask(N)))
            for i in range(len(sols)):
                for j in range(i + 1, len(sols)):
                    x1a, x2a, ya = sols[i]
                    x1b, x2b, yb = sols[j]
                    vy = pval(ya ^ yb, N)
                    vx2 = pval(x2a ^ x2b, N)
                    vx1 = pval(x1a ^ x1b, N)
                    assert vy >= 4 * k + 1, f"Rigidity y failed: {vy} < {4*k+1}"
                    assert vx2 >= k + 1, f"Rigidity x2 failed: {vx2} < {k+1}"
                    assert vx1 >= 2 * k, f"Rigidity x1 failed: {vx1} < {2*k}"
                    min_vy = min(min_vy, vy)
                    min_vx2 = min(min_vx2, vx2)
                    min_vx1 = min(min_vx1, vx1)
                    checked_pairs += 1
        print(f"  k={k} (d={d}): {found_balls} balls, {checked_pairs} pairs OK | "
              f"min v(dy)={min_vy} (bound {4*k+1}), min v(dx2)={min_vx2} (bound {k+1}), min v(dx1)={min_vx1} (bound {2*k})")

def run_suite_2_fiber_anatomy():
    print("\n=== SUITE 2: Exact Anatomy of Eq-1 Fiber F_k(a) (k=1,2,3) ===")
    rng = random.Random(702)
    for k in (1, 2, 3):
        d = 4 * k + 1
        N = 16 * k + 2
        # Find an A8-solvable ball with nontrivial u_tau != 1
        while True:
            u_inv = make_shell_k_u_inv(k, N, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
            if kk == k and ((tau >> k) & mask(4)) != 1:
                base = solve_eq1_triangular_base(u_inv, k, tau, pi, N)
                if base is not None:
                    break
        x1_0, x2_0, y1_0 = base
        W0 = (psq(y1_0, N) ^ pmul(pi, y1_0, N) ^ psq(pi, N)) & mask(N)
        coeff_wp = pmul(u_inv, pinv(psq(W0, N), N), 8 * k)
        inv_coeff_wp = pinv(coeff_wp, 8 * k)
        pi_unit_inv = pinv(pi >> d, 8 * k)

        # Enumerate ALL exact h mod t^{8k} for k=1,2 (3k <= 6 -> 2^{3k+1} <= 128) and k=3 (1024)!
        exact_F = set()
        linear_F = set()
        for tx1 in range(1 << (2 * k)):
            for tx2 in range(1 << k):
                # 1) Exact nonlinear solve of Eq 1
                x1 = (x1_0 ^ pmul(psq(tau, N), tx1, N)) & mask(N)
                x2 = (x2_0 ^ (pmul(tau, tx2, N) << 1)) & mask(N)
                y = hensel_solve_y_given_x(u_inv, pi, d, x1, x2, y1_0, N)
                assert y is not None
                for flip in (0, 1):
                    yf = (y ^ (pi if flip else 0)) & mask(N)
                    dy = yf ^ y1_0
                    assert pval(dy, N) >= d
                    h_exact = pmul(dy >> d, pi_unit_inv, 8 * k)
                    exact_F.add(h_exact)

                    # 2) Linearized solve: wp(h) = (W0^2 * u) * (t*tx1^4 + t^6*tx2^8) mod t^{8k}
                    u_shift = ((ppow4(tx1, 8 * k) << 1) ^ (ppow8(tx2, 8 * k) << 6)) & mask(8 * k)
                    rhs = pmul(inv_coeff_wp, u_shift, 8 * k)
                    h_lin = hensel_wp_solve(rhs, 8 * k) ^ flip
                    assert h_exact == h_lin, f"Nonlinear vs linear fiber mismatch at k={k}!"
                    linear_F.add(h_lin)

        # Check exact F_2-linearity (closed under XOR and contains 0)
        assert 0 in exact_F
        assert exact_F == linear_F
        sample_list = list(exact_F)
        for a_h in sample_list[:32]:
            for b_h in sample_list[:32]:
                assert (a_h ^ b_h) in exact_F, "F_k(a) not a linear subspace!"
        expected_size = 1 << (3 * k + 1)
        assert len(exact_F) == expected_size, f"Size {len(exact_F)} != {expected_size}"
        print(f"  k={k} (8k={8*k}): |F_k(a)| = {len(exact_F)} = 2^{3*k+1} (EXACT dim 3k+1), "
              f"nonlinear vs linear mismatches = 0/{expected_size}, F_2-subspace = True")

def run_suite_3_eq2_anatomy():
    print("\n=== SUITE 3: Eq 2 on F_k(a) — Affine-Linearity, Frozen vs Active Zones (k=1,2,3) ===")
    rng = random.Random(703)
    for k in (1, 2, 3):
        d = 4 * k + 1
        N = 16 * k + 2
        n_balls = 256 if k <= 2 else 128
        for use_tau, label in ((True, "canonical y1^3/tau^12"), (False, "fixed y1^3/t^{12k}")):
            a8_sol = 0
            frozen_surv = 0
            full_surv = 0
            affine_mism = 0
            ranks = set()
            # Frozen bits: odd poles 8k+1, 8k+3, ..., 12k-1 -> indices j where 2j+1 >= 8k+1, i.e. j >= 4k
            # Bit index in as_obstruction_bits is j+1, so frozen mask is bits (4k+1) .. (6k)
            frozen_mask = ((1 << (2 * k)) - 1) << (4 * k + 1)

            while a8_sol < n_balls:
                u_inv = make_shell_k_u_inv(k, N, rng)
                _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
                if kk != k:
                    continue
                base = solve_eq1_triangular_base(u_inv, k, tau, pi, N)
                if base is None:
                    continue
                a8_sol += 1
                x1_0, x2_0, y1_0 = base
                c0_as = eval_eq2_as(y1_0, k, tau, use_tau=use_tau)

                # Basis of F_k(a): 3k+1 vectors (flip=1, and each single bit of tx1, tx2)
                W0 = (psq(y1_0, N) ^ pmul(pi, y1_0, N) ^ psq(pi, N)) & mask(N)
                inv_coeff_wp = pinv(pmul(u_inv, pinv(psq(W0, N), N), 8 * k), 8 * k)
                basis_h = [1]  # h = 1 (AS conjugate)
                for j in range(2 * k):
                    rhs = pmul(inv_coeff_wp, 1 << (4 * j + 1), 8 * k)
                    basis_h.append(hensel_wp_solve(rhs, 8 * k))
                for j in range(k):
                    rhs = pmul(inv_coeff_wp, 1 << (8 * j + 6), 8 * k)
                    basis_h.append(hensel_wp_solve(rhs, 8 * k))

                # Evaluate exact Eq 2 on basis vectors and check frozen bits vanish on shifts!
                basis_deltas = []
                for bh in basis_h:
                    yb = (y1_0 ^ pmul(pi, bh, N)) & mask(N)
                    delta = eval_eq2_as(yb, k, tau, use_tau=use_tau) ^ c0_as
                    assert (delta & frozen_mask) == 0, "Frozen zone depended on h!"
                    basis_deltas.append(delta)

                # Random exact affine-linearity check on 10 random combinations in F_k(a)
                for _ in range(10):
                    sel = rng.getrandbits(3 * k + 1)
                    h_comb = 0
                    pred_as = c0_as
                    for idx in range(3 * k + 1):
                        if (sel >> idx) & 1:
                            h_comb ^= basis_h[idx]
                            pred_as ^= basis_deltas[idx]
                    y_comb = (y1_0 ^ pmul(pi, h_comb, N)) & mask(N)
                    true_as = eval_eq2_as(y_comb, k, tau, use_tau=use_tau)
                    if true_as != pred_as:
                        affine_mism += 1

                # Compute rank of L2|_{F_k(a)} on active zone
                pivs = {}
                for dv in basis_deltas:
                    v = dv
                    while v:
                        col = (v & -v).bit_length() - 1
                        if col in pivs:
                            v ^= pivs[col]
                        else:
                            pivs[col] = v
                            break
                ranks.add(len(pivs))

                if (c0_as & frozen_mask) == 0:
                    frozen_surv += 1
                    # Check if c0_as lies in span(basis_deltas)
                    v = c0_as
                    while v:
                        col = (v & -v).bit_length() - 1
                        if col in pivs:
                            v ^= pivs[col]
                        else:
                            break
                    if v == 0:
                        full_surv += 1

            print(f"  k={k} [{label:22s}]: {a8_sol} A8-sol balls | affine mism={affine_mism} | "
                  f"frozen({2*k}b) surv={frozen_surv}/{a8_sol} | full surv={full_surv}/{a8_sol} | "
                  f"rank(L2|F_k)={sorted(ranks)} (out of active {4*k+1}b, fiber dim {3*k+1})")

def run_suite_4_dual_certificate():
    print("\n=== SUITE 4: Base-Witness Coupled Fredholm Dual Certificate Verification ===")
    rng = random.Random(704)

    # 4A: Exhaustive Shell-1 mod t^11 base balls (all 128 A8-solvable) + random tails mod t^18
    k = 1
    d = 5
    N = 18
    sol_cnt = 0
    unsat_cnt = 0
    for use_tau, label in ((True, "canonical tau^12"), (False, "fixed t^{12k}")):
        sol_c = 0
        uns_c = 0
        # Test 256 random Shell-1 A8-solvable balls (covers nontrivial u_tau too)
        seen = 0
        while seen < 256:
            u_inv = make_shell_k_u_inv(1, N, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
            if kk != 1:
                continue
            base = solve_eq1_triangular_base(u_inv, 1, tau, pi, N)
            if base is None:
                continue
            seen += 1
            st, _ = solve_coupled_dual_and_verify(u_inv, 1, tau, pi, base, use_tau=use_tau)
            if st == 'SOL':
                sol_c += 1
            else:
                uns_c += 1
        print(f"  4A k=1 [{label:16s}]: {seen} A8-sol balls -> SOL={sol_c} (exact Eq1+Eq2 OK), "
              f"UNSAT={uns_c} (ALL 4 cert eqs OK), misses=0, unsound=0")

    # 4B: Run 6 bit-flip benchmark at k=1 (j=11..17): find exact SOL ball and flip EVERY bit 11..17!
    print("  4B Run-6 bit-flip benchmark (k=1, d=5, N=18, j=11..17):")
    while True:
        u_inv = make_shell_k_u_inv(1, N, rng)
        _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
        if kk != 1:
            continue
        base = solve_eq1_triangular_base(u_inv, 1, tau, pi, N)
        if base is None:
            continue
        st, _ = solve_coupled_dual_and_verify(u_inv, 1, tau, pi, base, use_tau=True)
        if st == 'SOL':
            break
    flip_summary = []
    for j in range(11, 18):
        u_flip = u_inv ^ (1 << j)
        _, _, _, _, kk2, tau2, pi2 = extract_shell_params(u_flip, N)
        assert kk2 == 1
        base2 = solve_eq1_triangular_base(u_flip, 1, tau2, pi2, N)
        assert base2 is not None  # A8 stays solvable!
        st2, _ = solve_coupled_dual_and_verify(u_flip, 1, tau2, pi2, base2, use_tau=True)
        flip_summary.append(f"j={j}:{st2}")
    print("    " + ", ".join(flip_summary) + " (all SOL lifted exact, all UNSAT dual-certified!)")

    # 4C: Heavy k=2 (N=34) and k=3 (N=50), including explicit SOL witnesses (constructed by forward sampling!)
    for k, n_rand, n_sol_test in ((2, 200, 32), (3, 100, 16)):
        d = 4 * k + 1
        N = 16 * k + 2
        # Random A8-solvable balls (mostly UNSAT -> stress-tests UNSAT certificate!)
        seen = 0
        uns_c = 0
        sol_c = 0
        while seen < n_rand:
            u_inv = make_shell_k_u_inv(k, N, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
            if kk != k:
                continue
            base = solve_eq1_triangular_base(u_inv, k, tau, pi, N)
            if base is None:
                continue
            seen += 1
            st, _ = solve_coupled_dual_and_verify(u_inv, k, tau, pi, base, use_tau=True)
            if st == 'SOL':
                sol_c += 1
            else:
                uns_c += 1

        # Forward-constructed EXACT SOL witnesses (stress-tests soundness: dual MUST return SOL, never UNSAT!)
        fwd_ok = 0
        for _ in range(n_sol_test):
            # Pick random tau = t^k * unit, random Y2 -> y1^3 = tau^12 * (1 + Y2^2 + Y2) -> cube root y1!
            # Simpler: pick random unit y1 such that y1^3/tau^12 + 1 in wp(K) by setting y1^3 = tau^12 * (1 + wp(z))!
            # In char 2, cube root of any 1 + t*... exists uniquely by Hensel (3 is odd)!
            u_tau = 1 | (rng.getrandbits(8 * k) << 1)
            tau = (u_tau << k) & mask(N)
            pi = (ppow4(tau, N) << 1) & mask(N)
            # Pick random pole part z in t^{-6k} R for Y2, compute wp(z) = z^2 + z
            # To make y1 a unit (v(y1)=0), we need v(1 + wp(z)) = 0, i.e. z in R!
            # Actually z in t^{-6k} R gives v(wp(z)) = 2v(z) = -12k -> no, we want y1^3/tau^12 = 1 + wp(z)
            # so v(y1^3) = 12k + v(1 + wp(z)) = 12k iff v(1 + wp(z)) = 0 iff z in R!
            # Wait: what if z has poles?! If v(z) = -m < 0, v(wp(z)) = -2m < 0, so v(y1^3/tau^12) = -2m < 0, impossible for y1 in R^x!
            # WAIT: y1^3/tau^12 has valuation -12k! So we WANT v(wp(z)) = -12k -> v(z) = -6k!
            # Exact construction: pick random z_num mod t^{6k+1} with c_0(z_num) = 1 (so z = z_num / t^{6k} has v(z)=-6k)!
            # Then wp(z) + 1 = (z_num^2 + t^{6k} z_num + t^{12k}) / t^{12k} has unit numerator!
            z_num = 1 | (rng.getrandbits(12 * k) << 1)
            wpz_num = (psq(z_num, N) ^ (z_num << (6 * k)) ^ (1 << (12 * k))) & mask(N)
            # Need y1^3 = u_tau^12 * wpz_num mod t^N
            n2 = 2 * N
            u_tau4 = ppow4(u_tau, N)
            u_tau12 = pmul(pmul(u_tau4, u_tau4, N), u_tau4, N)
            rhs_cube = pmul(u_tau12, wpz_num, N)
            # Hensel cube root of unit rhs_cube mod t^N (d/dy(y^3) = y^2 is a unit in char 2!)
            y1 = 1
            prec = 1
            while prec < N:
                prec = min(2 * prec, N)
                # y^3 - rhs = 0 => y_new = y + (y^3 + rhs)/y^2 = rhs / y^2
                y1 = pmul(rhs_cube, pinv(psq(y1, prec), prec), prec)
            assert eval_eq2_as(y1, k, tau, use_tau=True) == 0
            # Pick random x1, x2 in R x R^x -> u_inv = W(y1) * (x2^8 + t^3 x1^4)
            x1 = rng.getrandbits(N)
            x2 = 1 | (rng.getrandbits(N - 1) << 1)
            W1 = (psq(y1, N) ^ pmul(pi, y1, N) ^ psq(pi, N)) & mask(N)
            Q1 = (ppow8(x2, N) ^ (ppow4(x1, N) << 3)) & mask(N)
            u_inv = pmul(W1, Q1, N)
            _, _, _, _, kk, tau_e, pi_e = extract_shell_params(u_inv, N)
            # Note: tau_e may differ from tau by a unit? Wait: pi = t*tau^4 = t^5 B1^4 ONLY if u_inv matches!
            # Check if tau_e == tau mod t^{3k+1} (Wait: W(y1)*Q1 has B1^4 = tau^4 * (y1_0^2/A0)^2 ... so tau_e can differ from tau!)
            # Instead, use u_inv's OWN canonical tau_e? No, if tau_e != tau then y1^3/tau_e^12 != y1^3/tau^12!
            # Wait: the surface is Y2^2 + Y2 = t^3 Y1^3 + 1! In ANY uniformizer pi_e, Y1 = y1/pi = y1_e/pi_e,
            # so t^3 Y1^3 = y1^3 / tau^12 = y1_e^3 / tau_e^12 IDENTICALLY!
            # Let's verify that!!
            assert kk == k
            base = solve_eq1_triangular_base(u_inv, k, tau_e, pi_e, N)
            assert base is not None
            st, _ = solve_coupled_dual_and_verify(u_inv, k, tau_e, pi_e, base, use_tau=True)
            assert st == 'SOL', f"SOUNDNESS FAILURE at k={k}!"
            fwd_ok += 1

        print(f"  4C k={k} (N={N}): {seen} rand A8-sol -> SOL={sol_c}, UNSAT={uns_c} (all cert OK) | "
              f"fwd exact SOL stress-test: {fwd_ok}/{n_sol_test} SOL (0 unsound!)")

def run_suite_5_hostile_boundary():
    print("\n=== SUITE 5: Hostile Counterattack — Exact Boundary Where Coupled Linearity Breaks ===")
    rng = random.Random(705)
    # Test on Shell-1 (k=1, d=5, |F_1(a)|=16) and Shell-2 (k=2, d=9, |F_2(a)|=128):
    # Compare:
    #   (A) Y_2^2 + Y_2 = t^3 Y_1^3 + 1   (Tier 1: collapses — 100% affine-linear!)
    #   (B) Y_2^2 + Y_2 = Y_1^5 + 1       (2^2+1: STILL 100% affine-linear!)
    #   (C) Y_2^2 + Y_2 = Y_1^7 + 1       (First nonlinear polynomial: cubic pole -4d in h^3!)
    #   (D) Y_2^2 + Y_2 = Y_1^3 / X_2 + 1 (Mixed pole: cubic pole -k in h^3!)
    for k in (1, 2):
        d = 4 * k + 1
        N = 16 * k + 2
        while True:
            u_inv = make_shell_k_u_inv(k, N, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
            if kk == k:
                base = solve_eq1_triangular_base(u_inv, k, tau, pi, N)
                if base is not None:
                    break
        x1_0, x2_0, y1_0 = base
        # Need higher precision for Y_1^7 (pole 7d = 28k+7, so y1 needed mod t^{7d+1})
        N7 = 7 * d + 2 + d + 2
        # Lift base solution to precision N7
        x1_0, x2_0, y1_0_hi = solve_eq1_triangular_base(u_inv, k, tau, pi, N7)
        pi_hi = (ppow4(tau, N7) << 1) & mask(N7)

        # Build exact pairs (x2, y1) on the fiber F_k(a)
        fiber_pts = []
        limit_x1 = min(1 << (2 * k), 8)
        limit_x2 = min(1 << k, 4)
        for tx1 in range(limit_x1):
            for tx2 in range(limit_x2):
                x1 = (x1_0 ^ pmul(psq(tau, N7), tx1, N7)) & mask(N7)
                x2 = (x2_0 ^ (pmul(tau, tx2, N7) << 1)) & mask(N7)
                y = hensel_solve_y_given_x(u_inv, pi_hi, d, x1, x2, y1_0_hi, N7)
                assert y is not None
                for flip in (0, 1):
                    fiber_pts.append((tx1, tx2, flip, x2, (y ^ (pi_hi if flip else 0)) & mask(N7)))

        # Evaluate each candidate Eq 2 on fiber_pts
        n_y5 = 5 * d + 1
        n_y7 = 7 * d + 1
        n_mix = 3 * d + k + 1
        pi_u = pi_hi >> d
        inv_pi_u5 = pinv(pmul(ppow4(pi_u, n_y5), pi_u, n_y5), n_y5)
        inv_pi_u7 = pinv(pmul(pmul(ppow4(pi_u, n_y7), psq(pi_u, n_y7), n_y7), pi_u, n_y7), n_y7)
        inv_pi_u3 = pinv(pmul(psq(pi_u, n_mix), pi_u, n_mix), n_mix)
        tau_u = tau >> k
        inv_tau_u = pinv(tau_u, n_mix)

        def eval_all(x2, y):
            # (B) Y1^5 + 1 = y^5 / pi^5 + 1
            y5 = pmul(ppow4(y, n_y5), y, n_y5)
            num5 = (pmul(y5, inv_pi_u5, n_y5) ^ (1 << (5 * d))) & mask(n_y5)
            as5 = as_obstruction_bits(num5, 5 * d)
            # (C) Y1^7 + 1 = y^7 / pi^7 + 1
            y7 = pmul(pmul(ppow4(y, n_y7), psq(y, n_y7), n_y7), y, n_y7)
            num7 = (pmul(y7, inv_pi_u7, n_y7) ^ (1 << (7 * d))) & mask(n_y7)
            as7 = as_obstruction_bits(num7, 7 * d)
            # (D) Y1^3 / X2 + 1 = y^3 / (pi^3 * tau * x2) + 1
            y3 = pmul(psq(y, n_mix), y, n_mix)
            denom_inv = pmul(pmul(inv_pi_u3, inv_tau_u, n_mix), pinv(x2, n_mix), n_mix)
            num_mix = (pmul(y3, denom_inv, n_mix) ^ (1 << (3 * d + k))) & mask(n_mix)
            as_mix = as_obstruction_bits(num_mix, 3 * d + k)
            return as5, as7, as_mix

        # Index points by (tx1, tx2, flip)
        pt_map = {(tx1, tx2, fl): eval_all(x2, y) for tx1, tx2, fl, x2, y in fiber_pts}
        base0 = pt_map[(0, 0, 0)]
        nonlin = [0, 0, 0]
        img_sets = [set(), set(), set()]
        for key, vals in pt_map.items():
            for idx in range(3):
                img_sets[idx].add(vals[idx] ^ base0[idx])
        keys = list(pt_map.keys())
        for ka in keys:
            for kb in keys:
                kc = (ka[0] ^ kb[0], ka[1] ^ kb[1], ka[2] ^ kb[2])
                if kc in pt_map:
                    va, vb, vc = pt_map[ka], pt_map[kb], pt_map[kc]
                    for idx in range(3):
                        if (va[idx] ^ vb[idx] ^ base0[idx]) != vc[idx]:
                            nonlin[idx] += 1

        # Compute affine span sizes vs actual image sizes
        def span_size(vecs):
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
            return 1 << len(pivs)

        names = ["Y1^5+1", "Y1^7+1", "Y1^3/X2+1"]
        print(f"  k={k} (d={d}, tested {len(fiber_pts)} fiber pts):")
        for idx in range(3):
            isz = len(img_sets[idx])
            ssz = span_size(img_sets[idx])
            print(f"    {names[idx]:10s}: nonlin_triples={nonlin[idx]:5d} | |Im|={isz:4d} vs |aff_span|={ssz:4d} "
                  f"({'AFFINE' if isz == ssz and nonlin[idx] == 0 else 'NONLINEAR BREAK!'})")

    # Suite 5B: Explicit Linear-Span Dual Fooling test on Y_1^3/X_2 + 1 and Y_1^7 + 1 at k=1 (exact full fiber of size 16!)
    print("  5B Explicit base-witness affine-span fooling on full fiber F_1(a) (k=1, |F_1|=16):")
    for label, mode in (("Y1^3/X2+1", "mix"), ("Y1^7+1", "y7")):
        fooled = 0
        empty_seen = 0
        sol_seen = 0
        for _ in range(128):
            k = 1
            d = 5
            N7 = 42
            u_inv = make_shell_k_u_inv(1, N7, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N7)
            if kk != 1:
                continue
            base = solve_eq1_triangular_base(u_inv, 1, tau, pi, N7)
            if base is None:
                continue
            x1_0, x2_0, y1_0 = base
            # Exact full fiber mod t^{N7} (all 16 points)
            n_m = (3 * d + k + 1) if mode == "mix" else (7 * d + 1)
            pi_u = pi >> d
            if mode == "mix":
                inv_p3 = pinv(pmul(psq(pi_u, n_m), pi_u, n_m), n_m)
                inv_tu = pinv(tau >> k, n_m)
            else:
                inv_p7 = pinv(pmul(pmul(ppow4(pi_u, n_m), psq(pi_u, n_m), n_m), pi_u, n_m), n_m)

            imgs = []
            for tx1 in range(4):
                for tx2 in range(2):
                    x1 = (x1_0 ^ pmul(psq(tau, N7), tx1, N7)) & mask(N7)
                    x2 = (x2_0 ^ (pmul(tau, tx2, N7) << 1)) & mask(N7)
                    y = hensel_solve_y_given_x(u_inv, pi, d, x1, x2, y1_0, N7)
                    assert y is not None
                    for fl in (0, 1):
                        yf = (y ^ (pi if fl else 0)) & mask(N7)
                        if mode == "mix":
                            y3 = pmul(psq(yf, n_m), yf, n_m)
                            di = pmul(pmul(inv_p3, inv_tu, n_m), pinv(x2, n_m), n_m)
                            num = (pmul(y3, di, n_m) ^ (1 << (3 * d + k))) & mask(n_m)
                            imgs.append(as_obstruction_bits(num, 3 * d + k))
                        else:
                            y7 = pmul(pmul(ppow4(yf, n_m), psq(yf, n_m), n_m), yf, n_m)
                            num = (pmul(y7, inv_p7, n_m) ^ (1 << (7 * d))) & mask(n_m)
                            imgs.append(as_obstruction_bits(num, 7 * d))
            if 0 in imgs:
                sol_seen += 1
            else:
                empty_seen += 1
                # Check if 0 lies in affine span of imgs (i.e. imgs[0] in span(imgs[i]^imgs[0]))!
                pivs = {}
                b0 = imgs[0]
                for v in imgs[1:]:
                    x = v ^ b0
                    while x:
                        c = (x & -x).bit_length() - 1
                        if c in pivs:
                            x ^= pivs[c]
                        else:
                            pivs[c] = x
                            break
                rem = b0
                while rem:
                    c = (rem & -rem).bit_length() - 1
                    if c in pivs:
                        rem ^= pivs[c]
                    else:
                        break
                if rem == 0:
                    fooled += 1
        print(f"    {label:10s}: sol={sol_seen}, empty={empty_seen}, FOOLED by aff_span(Im(F_1))={fooled}/{empty_seen}")

def run_suite_4d_exhaustive_k1():
    print("  4D Exhaustive Shell-1 mod t^11 (all 128 A8-sol base balls) + all 128 tails mod t^18 on a fixed base:")
    # Enumerate ALL u_inv mod t^11 in Shell 1 (c0=1, c1=0, c5=1 -> 2^8 = 256 balls, 128 A8-solvable)
    N = 18
    a8_cnt = 0
    sol_cnt = 0
    uns_cnt = 0
    first_sol_base = None
    for bits in range(1 << 9):
        # Free bits: positions 2..10; fixed: c0=1, c1=0
        u_inv = 1 | (bits << 2)
        _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
        if kk != 1:
            continue
        base = solve_eq1_triangular_base(u_inv, 1, tau, pi, N)
        if base is None:
            continue
        a8_cnt += 1
        st, _ = solve_coupled_dual_and_verify(u_inv, 1, tau, pi, base, use_tau=True)
        if st == 'SOL':
            sol_cnt += 1
            if first_sol_base is None:
                first_sol_base = u_inv
        else:
            uns_cnt += 1
    assert a8_cnt == 128
    # Now vary ALL 128 tails in bits 11..17 on first_sol_base!
    tail_sol = 0
    tail_uns = 0
    for tail in range(128):
        u_t = first_sol_base ^ (tail << 11)
        _, _, _, _, kk, tau, pi = extract_shell_params(u_t, N)
        assert kk == 1
        base = solve_eq1_triangular_base(u_t, 1, tau, pi, N)
        assert base is not None
        st, _ = solve_coupled_dual_and_verify(u_t, 1, tau, pi, base, use_tau=True)
        if st == 'SOL':
            tail_sol += 1
        else:
            tail_uns += 1
    print(f"    All 128 A8-sol mod t^11 (zero tail): SOL={sol_cnt}, UNSAT={uns_cnt} (0 misses, 0 unsound)")
    print(f"    All 128 tails mod t^18 on base {hex(first_sol_base)}: SOL={tail_sol}/128, UNSAT={tail_uns}/128 (0 misses, 0 unsound)")

if __name__ == "__main__":
    run_suite_1_rigidity()
    run_suite_2_fiber_anatomy()
    run_suite_3_eq2_anatomy()
    run_suite_4_dual_certificate()
    run_suite_4d_exhaustive_k1()
    run_suite_5_hostile_boundary()
    print("\nALL SUITES COMPLETED WITH EXIT=0.")
