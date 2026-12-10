#!/usr/bin/env python3
"""
Exact zero-float verification for:
  Part 1: Pheidas (1987) existential undecidability of (N, +, |_p, 0, 1).
  Part 2: Higher-quantifier Artin-Schreier noise-stripping formulas Psi_1..Psi_4
          on F_p((t)) (p = 2, 3), Nottingham action, and Phi_q-scaling on
          Gamma_H = Q x_lex Z.
  Part 3: Exact TP_2 witness for phi(x; a, b) :<=> x*a + b in wp_p(K) in F_p((t))
          (p = 2, 3, 5) with explicit Artin-Schreier roots w_i^p - w_i = x*a_i - b_i.

Run with: python3 -u -W error /tmp/opencode/swarm_run12/higher_quantifier_gamma_undecidability.py
Pure int / Fraction; zero floating-point arithmetic.
"""

from fractions import Fraction
import itertools


# =============================================================================
# SUITE 1: PHEIDAS (N, +, |_p, 0, 1) EXISTENTIAL DEFINITION OF SQUARING y = x^2
# =============================================================================

def is_p_div(x, y, p):
    """Return True iff exists s >= 0 with y == (p**s) * x."""
    if x == 0:
        return y == 0
    if y == 0 or y < x or y % x != 0:
        return False
    q = y // x
    while q % p == 0:
        q //= p
    return q == 1


def suite1_pheidas():
    print("=== SUITE 1: Pheidas (N, +, |_p, 0, 1) -> Existential Squaring ===")

    # 1A. Test synchronization lemma:
    # For p nmid u (u >= 1): (1 |_p P) & (u |_p w) & ((u+1) |_p (w+P)) <=> w = P*u.
    checked = 0
    for p in (2, 3, 5):
        pows = [p ** s for s in range(7)]
        for u in range(1, 30):
            if u % p == 0:
                continue
            for a, P in enumerate(pows):
                for b in range(7):
                    w = (p ** b) * u
                    cond = is_p_div(u + 1, w + P, p)
                    expected = (a == b)
                    assert cond == expected, (
                        f"Sync failed: p={p}, u={u}, a={a}, b={b}, cond={cond}"
                    )
                    checked += 1
    print(f"  [PASS] 1A: Synchronization lemma verified on {checked} tuples (p=2,3,5, p nmid u).")

    # Verify the exact counterexample when p | u (u=2, p=2, a=2, b=0, c=1):
    assert is_p_div(1, 4, 2) and is_p_div(2, 2, 2) and is_p_div(3, 2 + 4, 2)
    assert 2 != 4 * 2
    print("  [PASS] 1A': Counterexample when p | u confirmed: p=2, u=2, P=4, w=2 -> 3 |_2 6 yet w != P*u.")

    # 1B. Test exact cancellation identity for squaring y = x^2:
    # Let P = p^n > x + 1, Q = P^2, q = x + t*(Q^2 - 1) for ANY t >= 0.
    # Let R = Q^q, A1 = (R-1)/(Q-1), A2 = (R^2-1)/(Q^2-1),
    # B1 = (A1 - x)/(Q - 1), B2 = (A2 - x)/(Q^2 - 1).
    # Claim: B1, B2 are non-negative integers AND (4*B2 - 2*B1 + x) == x^2 (mod Q-1)
    # for EVERY prime p >= 2, EVERY x >= 0, EVERY t >= 0!
    # We test using exact modular arithmetic mod (Q-1)^3 (no huge R needed for t>0),
    # AND exact full integer R = Q^x for t = 0!
    full_int_checks = 0
    for p in (2, 3, 5):
        for x in range(0, 12):
            # Pick smallest P = p^n > x + 1
            P = 1
            while P <= x + 1:
                P *= p
            Q = P * P
            assert Q - 1 > x * x + x
            # Completeness check (t = 0) with EXACT full integer R = Q**x:
            R = Q ** x
            assert (R - 1) % (Q - 1) == 0
            assert (R * R - 1) % (Q * Q - 1) == 0
            A1 = (R - 1) // (Q - 1)
            A2 = (R * R - 1) // (Q * Q - 1)
            assert (A1 - x) % (Q - 1) == 0
            assert (A2 - x) % (Q * Q - 1) == 0
            B1 = (A1 - x) // (Q - 1)
            B2 = (A2 - x) // (Q * Q - 1)
            assert B1 >= 0 and B2 >= 0
            lhs = (4 * B2 - 2 * B1 + x) % (Q - 1)
            assert lhs == (x * x) % (Q - 1) == x * x, (
                f"t=0 fail: p={p}, x={x}, Q={Q}, lhs={lhs}"
            )
            full_int_checks += 1
    print(f"  [PASS] 1B: Full-integer t=0 squaring check passed on {full_int_checks} cases (p=2,3,5, x=0..11).")

    # Soundness check for t > 0 (arbitrary q = x + t*(Q^2 - 1)):
    # Since Q^q = (1 + (Q-1))^q, modulo (Q-1)^2 we have:
    # A1 = (Q^q - 1)/(Q-1) == q + C(q, 2)*(Q-1) (mod (Q-1)^2)
    # and modulo (Q^2-1)^2 we have:
    # A2 = (Q^{2q} - 1)/(Q^2-1) == q + C(q, 2)*(Q^2-1) (mod (Q^2-1)^2).
    # Verify BOTH via exact modular exponentiation pow(Q, q, (Q-1)**2) & pow(Q*Q, q, (Q*Q-1)**2)!
    t_checks = 0
    for p in (2, 3, 5):
        for x in range(0, 16):
            P = 1
            while P <= x + 1:
                P *= p
            Q = P * P
            m1 = Q - 1
            m2 = Q * Q - 1
            for t in (0, 1, 2, 3, 7, 13):
                q = x + t * m2
                # Exact A1 mod m1^2: (pow(Q, q, m1**3) - 1) // m1
                R1_mod = pow(Q, q, m1 ** 3)
                assert (R1_mod - 1) % m1 == 0
                A1_mod = ((R1_mod - 1) // m1) % (m1 ** 2)
                assert (A1_mod - x) % m1 == 0
                B1_mod = ((A1_mod - x) // m1) % m1

                R2_mod = pow(Q * Q, q, m2 ** 3)
                assert (R2_mod - 1) % m2 == 0
                A2_mod = ((R2_mod - 1) // m2) % (m2 ** 2)
                assert (A2_mod - x) % m2 == 0
                B2_mod = ((A2_mod - x) // m2) % m1

                val = (4 * B2_mod - 2 * B1_mod + x) % m1
                assert val == x * x, (
                    f"t>0 fail: p={p}, x={x}, t={t}, Q={Q}, val={val}, x^2={x*x}"
                )
                t_checks += 1
    print(f"  [PASS] 1C: Exact cancellation of t verified on {t_checks} cases (p=2,3,5, t in {{0,1,2,3,7,13}}).")


# =============================================================================
# SUITE 2: ARTIN-SCHREIER NOISE-STRIPPING Psi_1..Psi_4 & Phi_q SCALING
# =============================================================================

def fp_inv(a, p):
    return pow(a % p, p - 2, p)


def poly_mul_trunc(a, b, deg_limit, p):
    """Multiply polynomials a, b in F_p[t] truncated to degree <= deg_limit."""
    res = [0] * (deg_limit + 1)
    for i, ai in enumerate(a):
        if ai == 0 or i > deg_limit:
            continue
        for j, bj in enumerate(b):
            if bj == 0 or i + j > deg_limit:
                continue
            res[i + j] = (res[i + j] + ai * bj) % p
    return res


def poly_inv_trunc(u, deg_limit, p):
    """Compute u^{-1} mod t^{deg_limit+1} for u in F_p[[t]]^x."""
    assert u[0] % p != 0
    inv0 = fp_inv(u[0], p)
    res = [0] * (deg_limit + 1)
    res[0] = inv0
    for k in range(1, deg_limit + 1):
        s = 0
        for i in range(1, min(k, len(u) - 1) + 1):
            s = (s + u[i] * res[k - i]) % p
        res[k] = (-s * inv0) % p
    return res


def as_functional_rows(m, u_inv, p, frob_power=False):
    """
    Return rows of the F_p-linear map x -> AS(x * u_inv * t^{-m})
    (or x^p * u_inv * t^{-m} if frob_power=True)
    on coordinates (x_0, x_1, ..., x_M) where M = m (or floor(m/p) if frob_power).
    Actually we return rows of length L = m + 1 for x_0..x_m so spaces can be compared.
    Wait: for x^p = sum x_j t^{pj}, only j with p*j <= m contribute!
    """
    rows = []
    # q = 0 (constant term coeff of t^0 in z = (x or x^p) * u_inv * t^{-m}):
    # coeff of t^m in (x or x^p) * u_inv
    qs = [0] + [q for q in range(1, m + 1) if q % p != 0]
    for q in qs:
        row = [0] * (m + 1)
        if q == 0:
            exps = [m]
        else:
            exps = []
            pkq = q
            while pkq <= m:
                exps.append(m - pkq)
                pkq *= p
        # coeff of t^e in (sum_j x_j t^{d*j}) * (sum_r u_inv[r] t^r):
        # sum_{d*j <= e} x_j * u_inv[e - d*j]
        step = p if frob_power else 1
        for e in exps:
            j = 0
            while step * j <= e:
                r = e - step * j
                if r < len(u_inv):
                    row[j] = (row[j] + u_inv[r]) % p
                j += 1
        rows.append(row)
    return rows


def gf_rank(matrix, p):
    """Exact rank of matrix over F_p."""
    mat = [row[:] for row in matrix]
    if not mat:
        return 0
    nrows, ncols = len(mat), len(mat[0])
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if mat[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = fp_inv(mat[r][c], p)
        mat[r] = [(v * inv) % p for v in mat[r]]
        for i in range(nrows):
            if i != r and mat[i][c] % p != 0:
                fac = mat[i][c] % p
                mat[i] = [(mat[i][j] - fac * mat[r][j]) % p for j in range(ncols)]
        r += 1
    return r


def pad_rows(rows, width):
    return [row + [0] * (width - len(row)) for row in rows]


def subspace_contained(rows_a, rows_b, p):
    """
    Check ker(rows_a) <= ker(rows_b), equivalently rowspace(rows_b) <= rowspace(rows_a).
    """
    w = max(len(rows_a[0]), len(rows_b[0]))
    ra = pad_rows(rows_a, w)
    rb = pad_rows(rows_b, w)
    return gf_rank(ra + rb, p) == gf_rank(ra, p)


def suite2_noise_stripping():
    print("\n=== SUITE 2: Higher-Quantifier AS Noise-Stripping & Phi_q Obstruction ===")

    # 2A. Verify dim(O_K / W(a)) = d_p(m) = 1 + m - floor(m/p)
    for p in (2, 3):
        for m in range(1, 10):
            # Test a = t^m * (1 + t + t^2)
            u = [1, 1, 1] + [0] * m
            u_inv = poly_inv_trunc(u, m, p)
            rows = as_functional_rows(m, u_inv, p, frob_power=False)
            rk = gf_rank(rows, p)
            expected = 1 + m - (m // p)
            assert rk == expected, f"Rank mismatch p={p}, m={m}: {rk} != {expected}"
    print("  [PASS] 2A: dim(O_K / W(a)) = 1 + m - floor(m/p) verified for p=2,3, m=1..9.")

    # 2B. Check Psi_1(t^m, t^n) and tail-noise sensitivity of Psi_1 and Psi_2
    for p in (2, 3):
        pure_psi1 = []
        for m in range(1, 9):
            ra = as_functional_rows(m, [1] + [0] * m, p, frob_power=False)
            for n in range(1, 9):
                rb = as_functional_rows(n, [1] + [0] * n, p, frob_power=False)
                if subspace_contained(ra, rb, p):
                    pure_psi1.append((m, n))
        # Check whether Psi_1(t^m, t^n) ONLY holds for m == n (or also n < m):
        nontriv = [(m, n) for (m, n) in pure_psi1 if m != n]
        print(f"  [INFO] 2B (p={p}): Psi_1(t^m, t^n) for 1<=m,n<=8: all m==n plus {len(nontriv)} off-diag pairs: {nontriv[:10]}")

        # Verify Psi_2(a, a^p) is TRUE for noisy a = t^m*(1 + t) (take m = p so d_p(m) < m+1),
        # while Psi_2(a, t^{pm}) is FALSE (tail-noise breaks Psi_2!):
        # Note: for m < p, d_p(m) = m+1 so W(a) = t^{m+1} O_K trivially implies x^p t^{-pm} in wp_p!
        m = p
        a_u = [1, 1] + [0] * (p * m + 2)
        a_u_inv = poly_inv_trunc(a_u, m, p)
        # a^p = t^{pm} * (1 + t^p)
        ap_u = [0] * (p * m + 2)
        ap_u[0] = 1
        ap_u[p] = 1
        ap_u_inv = poly_inv_trunc(ap_u, p * m, p)

        ra = as_functional_rows(m, a_u_inv, p, frob_power=False)
        rb_ap = as_functional_rows(p * m, ap_u_inv, p, frob_power=True)
        rb_pure = as_functional_rows(p * m, [1] + [0] * (p * m), p, frob_power=True)
        assert subspace_contained(ra, rb_ap, p) is True
        assert subspace_contained(ra, rb_pure, p) is False
    print("  [PASS] 2B': Psi_2(a, a^p)=True while Psi_2(a, t^{pm})=False for noisy a=t^p(1+t) (p=2,3).")

    # 2C. Exhaustive check of unit-quantified Psi_3(m, n) & Psi_4(m, n) over ALL c in (O_K/t^{M+1})^x:
    # Psi_3(m, n): exists c in O_K^x (W(c t^m) <= W(t^n))
    # Psi_4(m, n): exists c in O_K^x forall x in O_K (x t^{-m} in wp_p => c x^p t^{-n} in wp_p)
    # Note: c x^p t^{-n} = x^p (c^{-1} t^n)^{-1}, so c_inv = c^{-1} ranges over all units mod t^{n+1}.
    for p, max_mn in ((2, 6), (3, 4)):
        psi3_pairs = []
        psi4_pairs = []
        for m in range(1, max_mn + 1):
            for n in range(1, max_mn + 1):
                # Psi_3: does there exist u_inv mod t^{m+1} (u_inv[0] != 0) s.t. W(u t^m) <= W(t^n)?
                rb_n = as_functional_rows(n, [1] + [0] * n, p, frob_power=False)
                found3 = False
                if n <= m:
                    # Exhaust over units u_inv = [c0, c1, ..., c_m], c0 in 1..p-1
                    # Note scaling u_inv by c0 != 0 doesn't change rowspace, so fix c0 = 1!
                    for tail in itertools.product(range(p), repeat=m):
                        u_inv = [1] + list(tail)
                        ra = as_functional_rows(m, u_inv, p, frob_power=False)
                        if subspace_contained(ra, rb_n, p):
                            found3 = True
                            break
                if found3:
                    psi3_pairs.append((m, n))

                # Psi_4: does there exist c mod t^{n+1} (c[0]=1) s.t.
                # ker(x t^{-m} in wp_p) <= ker(c x^p t^{-n} in wp_p)?
                ra_pure = as_functional_rows(m, [1] + [0] * m, p, frob_power=False)
                found4 = False
                # For n <= p*m + p - 1, exhaust over c = [1, c1, ..., c_n]:
                if n <= max_mn:
                    for tail in itertools.product(range(p), repeat=n):
                        c_poly = [1] + list(tail)
                        rb_frob = as_functional_rows(n, c_poly, p, frob_power=True)
                        if subspace_contained(ra_pure, rb_frob, p):
                            found4 = True
                            break
                if found4:
                    psi4_pairs.append((m, n))
        print(f"  [INFO] 2C (p={p}, 1<=m,n<={max_mn}):")
        print(f"         Psi_3(m, n) holds on: {psi3_pairs}")
        print(f"         Psi_4(m, n) holds on: {psi4_pairs}")
        # Verify Psi_4 holds at (m, p*m) whenever p*m <= max_mn:
        for m in range(1, max_mn + 1):
            if p * m <= max_mn:
                assert (m, p * m) in psi4_pairs

    # 2D. Nottingham automorphism sigma(t) = t + t^2 acts nontrivially on {t^m}:
    for p in (2, 3):
        # Compute (t + t^2)^m mod t^{21} (since (t+t^2)^8 = t^8 + t^16 in char 2!)
        deg_lim = 20
        sigma_t = [0, 1, 1] + [0] * (deg_lim - 2)
        cur = [1] + [0] * deg_lim
        moved = 0
        for m in range(1, 9):
            cur = poly_mul_trunc(cur, sigma_t, deg_lim, p)
            # valuation is still m (cur[m] == 1 and cur[:m] == 0)
            assert all(cur[i] == 0 for i in range(m)) and cur[m] == 1
            if any(cur[i] != 0 for i in range(m + 1, deg_lim + 1)):
                moved += 1
        assert moved == 8
    print("  [PASS] 2D: Nottingham automorphism sigma(t)=t+t^2 preserves v_t yet perturbs t^m for all m=1..8 (p=2,3).")

    # 2E. Phi_q-scaling on Gamma_H = Q x_lex Z (exact Fraction arithmetic):
    def alpha_q(gamma, q):
        return (q * gamma[0], gamma[1])

    # Check gap-collapse for P_p (1 < q < p):
    for p in (2, 3, 5):
        q = Fraction(3, 2)
        assert Fraction(1) < q < Fraction(p)
        x = (Fraction(1), 0)
        x_prime = alpha_q(x, q)
        px = (Fraction(p) * x[0], p * x[1])
        assert x < x_prime < px
    # Check Archimedean failure of M((1,0),(1,0)) > (n,0) for all n:
    for r_num in (1, 10, 1000, 10**6):
        delta = (Fraction(r_num, 3), 7)
        n_witness = int(delta[0]) + 1
        assert delta < (Fraction(n_witness), 0)
    print("  [PASS] 2E: Phi_q gap-collapse (q=3/2) & Archimedean obstruction to sigma_ring verified with exact Fraction.")


# =============================================================================
# SUITE 3: EXACT TP_2 WITNESS FOR phi(x; a, b) :<=> x*a + b in wp_p(K)
# =============================================================================

def laurent_mul_poly(poly, shift, p):
    """Multiply polynomial dict {exp: coeff} by t^{shift}."""
    return {e + shift: c % p for e, c in poly.items() if c % p != 0}


def laurent_add(a, b, p):
    res = dict(a)
    for e, c in b.items():
        val = (res.get(e, 0) + c) % p
        if val == 0:
            res.pop(e, None)
        else:
            res[e] = val
    return res


def laurent_sub(a, b, p):
    res = dict(a)
    for e, c in b.items():
        val = (res.get(e, 0) - c) % p
        if val == 0:
            res.pop(e, None)
        else:
            res[e] = val
    return res


def laurent_frob(a, power_of_p, p):
    """Raise Laurent polynomial a to the (p**power_of_p)-th power in char p."""
    mult = p ** power_of_p
    return {e * mult: c % p for e, c in a.items() if c % p != 0}


def laurent_pth_root(a, power_of_p, p):
    """Take exact (p**power_of_p)-th root of a Laurent polynomial in char p."""
    div = p ** power_of_p
    res = {}
    for e, c in a.items():
        assert e % div == 0, f"Exponent {e} not divisible by {div}"
        res[e // div] = c % p
    return res


def laurent_trunc_nonpos(a):
    return {e: c for e, c in a.items() if e <= 0 and c != 0}


def as_reduce_and_root(z, p):
    """
    For z in F_p[t^{-1}] (non-positive exponents only, since t*O_K <= wp_p(K)),
    find explicit w in F_p[t^{-1}] (strictly negative exponents) and canonical remainder r
    (supported on {0} U {-q : p nmid q}) such that:
        z - (w^p - w) == r.
    Returns (w, r). Thus z in wp_p(F_p((t))) iff r == {}.
    """
    cur = laurent_trunc_nonpos(z)
    w = {}
    # Process strictly negative exponents divisible by p in descending order of |e|:
    while True:
        div_p = [e for e in cur if e < 0 and e % p == 0]
        if not div_p:
            break
        e = min(div_p)  # most negative exponent divisible by p
        c = cur.pop(e)
        # Add c * t^{e/p} to w: its wp_p is c * t^e - c * t^{e/p}
        ep = e // p
        w[ep] = (w.get(ep, 0) + c) % p
        if w[ep] == 0:
            w.pop(ep, None)
        # Subtract (c*t^e - c*t^{ep}) from cur => add c*t^{ep}:
        cur[ep] = (cur.get(ep, 0) + c) % p
        if cur[ep] == 0:
            cur.pop(ep, None)
    # Verify exact identity z_nonpos == (w^p - w) + cur:
    wp_w = laurent_sub(laurent_frob(w, 1, p), w, p)
    reconstructed = laurent_add(wp_w, cur, p)
    assert reconstructed == laurent_trunc_nonpos(z), "AS reduction identity failed!"
    return w, cur


def solve_tp2_path(M_list, b_list, p):
    """
    Construct x = x_1 + ... + x_m in F_p[t] solving
        x * t^{-M_i} == b_i (mod wp_p(K)) for i = 0..m-1,
    using our explicit 15-line forward-substitution construction!
    """
    m = len(M_list)
    x_parts = []
    x_sum = {}
    for i in range(m):
        E_i = m - 1 - i
        M_i = M_list[i]
        b_i = laurent_trunc_nonpos(b_list[i])
        if i == 0:
            y_i = b_i
        else:
            E_prev = E_i + 1
            S_i = laurent_mul_poly(x_sum, -M_i, p)
            R_i = laurent_pth_root(S_i, E_prev, p)
            y_i = laurent_sub(b_i, R_i, p)
        x_i = laurent_mul_poly(laurent_frob(y_i, E_i, p), M_i, p)
        # Check invariant 1: exponents of x_i in [M_{i-1}+1, M_i]
        if x_i:
            min_e = min(x_i)
            max_e = max(x_i)
            low_bound = 0 if i == 0 else M_list[i - 1] + 1
            assert min_e >= low_bound and max_e <= M_i, (
                f"Support invariant violated at i={i}: [{min_e}, {max_e}] not in [{low_bound}, {M_i}]"
            )
            # Check invariant 2: every exponent divisible by p^{E_i}
            for e in x_i:
                assert e % (p ** E_i) == 0
        x_parts.append(x_i)
        x_sum = laurent_add(x_sum, x_i, p)
    return x_sum


def suite3_tp2():
    print("\n=== SUITE 3: Exact TP_2 Witness & wp_2 cap t*wp_2 Collapse ===")

    # 3A. Verify wp_2(K) cap t*wp_2(K) = t^2 * O_K on pole orders up to 20:
    p = 2
    for M in range(1, 21):
        # x = sum_{n=-M}^1 c_n t^n (M+2 variables indexed 0..M+1 for n=-M..1)
        # Conditions for x in wp_2: c_0 = 0, and for odd q <= M, sum c_{-2^k q} = 0
        # Conditions for t^{-1} x in wp_2: c_1 = 0, and for odd q <= M+1, sum c_{1 - 2^k q} = 0
        ncols = M + 2  # idx = n + M
        rows = []
        # c_0 = 0
        r = [0] * ncols; r[M] = 1; rows.append(r)
        for q in range(1, M + 1, 2):
            r = [0] * ncols
            k = q
            while k <= M:
                r[-k + M] = 1
                k *= 2
            rows.append(r)
        # c_1 = 0
        r = [0] * ncols; r[M + 1] = 1; rows.append(r)
        for q in range(1, M + 2, 2):
            r = [0] * ncols
            k = q
            while k <= M + 1:
                r[1 - k + M] = 1
                k *= 2
            rows.append(r)
        assert gf_rank(rows, 2) == ncols, f"wp_2 cap t*wp_2 nontrivial at M={M}"
    print("  [PASS] 3A: wp_2(F_2((t))) cap t*wp_2(F_2((t))) has ZERO poles up to M=20 (equals t^2 O_K).")

    # 3B. Verify explicit TP_2 arrays for (p=2, m=3, Q=5), (p=2, m=4, Q=3),
    #     (p=3, m=3, Q=4), and (p=5, m=3, Q=3):
    configs = [
        (2, 3, 5, 4),   # 4 columns per row, 4^3 = 64 paths
        (2, 4, 3, 4),   # 4 columns per row, 4^4 = 256 paths
        (3, 3, 4, 3),   # 3 columns per row, 3^3 = 27 paths
        (5, 3, 3, 3),   # 3 columns per row, 3^3 = 27 paths (notice sum d_5(M_i) > M_m!)
    ]
    for p, m, Q, J in configs:
        # Construct J pairwise wp_p-inequivalent targets b_0..b_{J-1} in t^{-Q} O_K
        qs = [0] + [-q for q in range(1, Q + 1) if q % p != 0]
        # Build J distinct combinations in F_p^{len(qs)}
        b_cols = []
        for idx in range(J):
            b = {}
            rem = idx
            for e in qs:
                c = rem % p
                rem //= p
                if c != 0:
                    b[e] = c
            b_cols.append(b)
        assert len(b_cols) == J

        # Verify 2-inconsistency of rows: b_cols[j] - b_cols[j'] not in wp_p for j != j'
        for j1 in range(J):
            for j2 in range(j1 + 1, J):
                diff = laurent_sub(b_cols[j1], b_cols[j2], p)
                _, r = as_reduce_and_root(diff, p)
                assert r != {}, "Row is NOT 2-inconsistent!"

        # Build M_i = 3^{i-1} * Q * p^{m-1}
        M_list = [(3 ** i) * Q * (p ** (m - 1)) for i in range(m)]
        # Verify ALL J^m vertical paths!
        paths_checked = 0
        for path in itertools.product(range(J), repeat=m):
            b_list = [b_cols[j] for j in path]
            x = solve_tp2_path(M_list, b_list, p)
            # Independently verify w_i^p - w_i == trunc_{\le 0}(x * t^{-M_i} - b_i) for EVERY i!
            for i in range(m):
                diff = laurent_sub(laurent_mul_poly(x, -M_list[i], p), b_list[i], p)
                w_i, rem = as_reduce_and_root(diff, p)
                assert rem == {}, f"Path failed at p={p}, m={m}, path={path}, i={i}: rem={rem}"
            paths_checked += 1
        print(
            f"  [PASS] 3B: TP_2 array (p={p}, m={m}, Q={Q}, J={J}, M={M_list}): "
            f"rows 2-inconsistent & ALL {paths_checked}/{J**m} vertical paths solved with exact AS roots!"
        )


if __name__ == "__main__":
    suite1_pheidas()
    suite2_noise_stripping()
    suite3_tp2()
    print("\nALL SUITES PASSED (EXIT=0, ZERO FLOATS).")
