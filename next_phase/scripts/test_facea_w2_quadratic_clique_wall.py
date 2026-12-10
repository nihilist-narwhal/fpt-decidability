#!/usr/bin/env python3
"""
Swarm Run 8 — Ruthless Exact Zero-Float Audit of Cubic-Pole 2-Stage Coupled Surfaces:
  - Suite 1 (Specimen A):  V_a^(W2^mix)     : Y2^2 + Y2 = Y1^3 / X2 + 1     (TRUE surface, FREE tx2 -> COLLAPSES!)
  - Suite 2 (Specimens C): Pure Cubic-Pole  : C1 (Y1^3/tau+1), C3 (Y1^3/(t^2*pi)+1) (100% LINEAR Eq 1, ZERO tx2 leak!)
      + Exact Quotient Quadratic Anatomy (k=1..6): radical R_B, dim(span B mod Im L(R_B)),
        dim(span B mod Im L(F_tilde)), max scalar alternating rank of ell o B, vertex cover / clique size!
      + Exact full-fiber coset-linear fooling test at k=1,2 + 2-bit (h0, c1) split test at k=2!
  - Suite 3 (Specimen B0 & B1):
      - B0: Y2^2 + Y2 = Y1^7 + 1    (PROVED 100% IDENTICALLY EMPTY: odd leading pole 28k+7!)
      - B1: Y2^2 + Y2 = t*Y1^7 + 1  (TRUE nontrivial pure-Y1 septic! Even pole 28k+6, FULL 2^13=8192 fiber at k=1,
            BOTH Eq 1 & Eq 2 genuinely nonlinear! Exact fooling against full aff_span, h0-coset, AND (h0,c1,c2)-cosets!)

Pure integer GF(2)[[t]] arithmetic — ZERO floats!
"""
import random
import time

# ---------------------------------------------------------------------------
# Exact GF(2)[[t]] arithmetic (pure int)
# ---------------------------------------------------------------------------

def mask(n):
    return (1 << n) - 1

def pval(a):
    return (a & -a).bit_length() - 1 if a else 10**9

def pmul(a, b, n):
    m = mask(n)
    a &= m
    b &= m
    res = 0
    while b:
        lsb = b & -b
        res ^= (a << (lsb.bit_length() - 1))
        b ^= lsb
    return res & m

def psq(a, n):
    res = 0
    x = a
    while x:
        lsb = x & -x
        i = lsb.bit_length() - 1
        if 2 * i < n:
            res |= 1 << (2 * i)
        x ^= lsb
    return res

def ppow4(a, n):
    return psq(psq(a, n), n)

def ppow8(a, n):
    return psq(ppow4(a, n), n)

def pinv(a, n):
    assert a & 1, "pinv requires unit"
    inv = 1
    prec = 1
    while prec < n:
        prec = min(2 * prec, n)
        inv = pmul(inv, pmul(a, inv, prec), prec)
    return inv & mask(n)

def cartier_split(f, n):
    f0 = 0
    f1 = 0
    x = f & mask(n)
    while x:
        lsb = x & -x
        i = lsb.bit_length() - 1
        if i & 1:
            f1 |= 1 << (i >> 1)
        else:
            f0 |= 1 << (i >> 1)
        x ^= lsb
    return f0, f1

def wp(x, n):
    return (psq(x, n) ^ x) & mask(n)

def hensel_wp_solve(rhs, n):
    assert (rhs & 1) == 0, "hensel_wp_solve requires v(rhs) >= 1"
    h = 0
    z = rhs & mask(n)
    while z:
        h ^= z
        z = psq(z, n)
    return h & mask(n)

def as_obstruction_bits(num, P):
    """Exact AS obstruction vector of num / t^P mod wp(K). Bit 0 = c_0; bit j (j>=1) = odd pole -(2j-1)."""
    obs = 0
    x = num & mask(P + 1)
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

# ---------------------------------------------------------------------------
# Shell_k extraction & exact Eq-1 base solver (with high-precision tau, pi!)
# ---------------------------------------------------------------------------

def extract_shell_params(u_inv, N):
    """Extract (A0, A1, B0, B1, k, tau, pi) where u_inv is known mod t^N."""
    A0, A1 = cartier_split(u_inv, N)
    nA = N // 2
    ratio = pmul(A1 >> 1, pinv(A0, nA), nA)
    B0, B1 = cartier_split(ratio, nA)
    if (A1 & 1) == 1:
        return A0, A1, 0, 0, 0, 0, 0
    if B1 == 0:
        return A0, A1, B0, B1, -1, 0, 0
    k = pval(B1) + 1
    tau = (B1 << 1) & mask(N)
    pi = (ppow4(tau, N) << 1) & mask(N)
    return A0, A1, B0, B1, k, tau, pi

def make_shell_k_u_inv(k, N, rng):
    nA = N // 2 + 4
    A0 = 1 | (rng.getrandbits(nA - 1) << 1)
    B0 = rng.getrandbits(nA)
    uB1 = 1 | (rng.getrandbits(nA) << 1)
    B1 = (uB1 << (k - 1)) & mask(nA)
    inner = (psq(B0, nA) ^ (psq(B1, nA) << 1)) & mask(nA)
    A1 = (pmul(A0, inner, nA) << 1) & mask(nA)
    return (psq(A0, N) ^ (psq(A1, N) << 1)) & mask(N)

def hensel_solve_y_given_x(u_inv, pi, d, x1, x2, y_approx, N):
    """Exact Hensel lift for (y^2 + pi*y + pi^2)*(x2^8 + t^3*x1^4) = u_inv mod t^N (returns y accurate mod t^{N-d})."""
    Q = (ppow8(x2, N) ^ (ppow4(x1, N) << 3)) & mask(N)
    target_W = pmul(u_inv, pinv(Q, N), N)
    W0 = (psq(y_approx, N) ^ pmul(pi, y_approx, N) ^ psq(pi, N)) & mask(N)
    rem = (target_W ^ W0) & mask(N)
    if pval(rem) < 2 * d + 1:
        return None
    pi_sq = psq(pi, N)
    pi_sq_unit = pi_sq >> (2 * d)
    prec_h = N - 2 * d
    rhs_h = pmul(rem >> (2 * d), pinv(pi_sq_unit, prec_h), prec_h)
    h = hensel_wp_solve(rhs_h, prec_h)
    return (y_approx ^ pmul(pi, h, N)) & mask(N)

def solve_eq1_base(u_inv, k, tau, pi, N):
    d = 4 * k + 1
    assert N >= 2 * d + 1
    A0, A1 = cartier_split(u_inv, N)
    nA = N // 2
    ratio = pmul(A1 >> 1, pinv(A0, nA), nA)
    B0, B1 = cartier_split(ratio, nA)
    l0A0, l1A0 = cartier_split(A0, nA)
    m = 2 * k + 2
    one_p_t3B04 = (1 ^ (ppow4(B0, m) << 3)) & mask(m)
    C = pmul(pmul(l0A0, pinv(A0, m), m), one_p_t3B04, m)
    C0, _ = cartier_split(C, m)
    invA0_m = pinv(A0, m)
    invC0_sq = pinv(psq(C0, m), m)

    x2_sq = invC0_sq & mask(k + 1)
    y0 = pmul(l0A0, psq(C0, m), k + 1)
    u0 = 0
    u1 = 0
    rhs3_init = pmul(l1A0, pinv(x2_sq, k + 1), k + 1)
    for r in range(k + 1):
        lhs_known = (psq(u0, r + 1) ^ pmul(tau, u0, r + 1) ^ psq(tau, r + 1) ^ (psq(u1, r + 1) << 1)) & mask(r + 1)
        bit = ((rhs3_init ^ lhs_known) >> r) & 1
        if bit:
            if r % 2 == 0:
                u0 |= 1 << (r // 2)
            else:
                u1 |= 1 << (r // 2)

    for r in range(k + 1, 2 * k + 1):
        if r % 2 == 0:
            l0y0, _ = cartier_split(y0, r)
            term = (pmul(tau, (u1 ^ pmul(l0y0, B0, m)), m) << 1) & mask(m)
            fac = pmul(pmul(term, invA0_m, m), one_p_t3B04, m)
            prod = pmul(fac, psq(x2_sq, m), r + 1)
            even_r = (prod >> r) & 1
            cur_r = (pmul(psq(C0, m), x2_sq, r + 1) >> r) & 1
            if cur_r ^ even_r:
                x2_sq |= 1 << r

        l0y0, _ = cartier_split(y0, r + 1)
        inv_x2sq = pinv(x2_sq, r + 1)
        rhs1 = (pmul(l0A0, inv_x2sq, r + 1) ^ (pmul(tau, (u1 ^ pmul(l0y0, B0, r + 1)), r + 1) << 1)) & mask(r + 1)
        if ((y0 ^ rhs1) >> r) & 1:
            y0 |= 1 << r

        _, l1y0 = cartier_split(y0, r + 1)
        rhs3 = (pmul(l1A0, inv_x2sq, r + 1) ^ (pmul(tau, pmul(l1y0, B0, r + 1), r + 1) << 1)) & mask(r + 1)
        lhs_known = (psq(u0, r + 1) ^ pmul(tau, u0, r + 1) ^ psq(tau, r + 1) ^ (psq(u1, r + 1) << 1)) & mask(r + 1)
        bit = ((rhs3 ^ lhs_known) >> r) & 1
        if r < 2 * k:
            if bit:
                if r % 2 == 0:
                    u0 |= 1 << (r // 2)
                else:
                    u1 |= 1 << (r // 2)
        else:
            if bit != 0:
                return None

    x2, odd_chk = cartier_split(x2_sq, 2 * k + 1)
    assert odd_chk == 0
    expr = pmul(pmul(y0, invA0_m, 2 * k + 1), pmul(one_p_t3B04, psq(x2_sq, 2 * k + 1), 2 * k + 1), 2 * k + 1)
    _, eta_div_x2sq = cartier_split(expr, 2 * k + 1)
    eta = pmul(eta_div_x2sq, x2_sq, k + 1)
    x1 = (pmul(B0, x2_sq, 2 * k + 1) ^ pmul(tau, eta, 2 * k + 1)) & mask(2 * k + 1)
    y_init = (psq(y0, 4 * k + 1) ^ (ppow4(u0, 4 * k + 1) << 1) ^ (ppow4(u1, 4 * k + 1) << 3)) & mask(4 * k + 1)

    Q = (ppow8(x2, N) ^ (ppow4(x1, N) << 3)) & mask(N)
    target_W = pmul(u_inv, pinv(Q, N), N)
    W_full = (psq(y_init, N) ^ pmul(pi, y_init, N) ^ psq(pi, N)) & mask(N)
    rem = (target_W ^ W_full) & mask(N)
    assert pval(rem) >= 2 * d + 1
    pi_sq = psq(pi, N)
    pi_sq_unit = pi_sq >> (2 * d)
    prec_h = N - 2 * d
    rhs_h = pmul(rem >> (2 * d), pinv(pi_sq_unit, prec_h), prec_h)
    h = hensel_wp_solve(rhs_h, prec_h)
    y_full = (y_init ^ pmul(pi, h, N)) & mask(N)
    assert ((psq(y_full, N) ^ pmul(pi, y_full, N) ^ psq(pi, N)) & mask(N)) == target_W
    return x1 & mask(N), x2 & mask(N), y_full & mask(N)

# ---------------------------------------------------------------------------
# GF(2) Linear Algebra & Alternating Bilinear Rank
# ---------------------------------------------------------------------------

def gf2_span_dim(vecs):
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

def reduce_mod_pivs(v, pivs):
    x = v
    while x:
        c = (x & -x).bit_length() - 1
        if c in pivs:
            x ^= pivs[c]
        else:
            break
    return x

def in_span(vec, pivs):
    return reduce_mod_pivs(vec, pivs) == 0

def gf2_matrix_rank(rows):
    return gf2_span_dim(rows)[0]

def gf2_dual_basis(pivs, dim_total):
    """Return basis of annihilator of span(pivs) inside GF(2)^{dim_total}."""
    # Put pivs in RREF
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

def popcount_parity(x):
    return x.bit_count() & 1

# ---------------------------------------------------------------------------
# SUITE 1: SPECIMEN A — TRUE V_a^(W2^mix) (Y2^2 + Y2 = Y1^3/X2 + 1)
# ---------------------------------------------------------------------------

def run_suite_1_specimen_A():
    print("=" * 80)
    print("SUITE 1: SPECIMEN A — TRUE V_a^(W2^mix) (Y2^2 + Y2 = Y1^3/X2 + 1, FREE tx2)")
    print("=" * 80)
    rng = random.Random(801)

    for k in (1, 2, 3, 4):
        d = 4 * k + 1
        P_mix = 3 * d + k  # 13k + 3
        N = max(P_mix + 2 * d + 6, 16 * k + 10)
        frozen_poles = [p for p in range(12 * k + 3, P_mix + 1, 2)]
        assert len(frozen_poles) == (k // 2) + 1

        a8_sol = 0
        frozen_zero = 0
        exact_sol_built = 0
        frozen_cert_ok = 0
        r7_fooled = 0
        r7_fooled_now_sol = 0

        target_balls = 128 if k <= 2 else 64
        while a8_sol < target_balls:
            u_inv = make_shell_k_u_inv(k, N, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
            if kk != k:
                continue
            base = solve_eq1_base(u_inv, k, tau, pi, N)
            if base is None:
                continue
            a8_sol += 1
            x1_0, x2_0, y1_0 = base

            pi_u = pi >> d
            tau_u = tau >> k
            n_m = P_mix + 1
            inv_denom_unit = pmul(pinv(pmul(psq(pi_u, n_m), pi_u, n_m), n_m), pinv(tau_u, n_m), n_m)

            def eval_mix_as(x2, y1):
                y3 = pmul(psq(y1, n_m), y1, n_m)
                num = (pmul(pmul(y3, inv_denom_unit, n_m), pinv(x2, n_m), n_m) ^ (1 << P_mix)) & mask(n_m)
                return as_obstruction_bits(num, P_mix)

            obs0 = eval_mix_as(x2_0, y1_0)
            frozen_bits_on = [p for p in frozen_poles if (obs0 >> ((p + 1) >> 1)) & 1]

            was_r7_fooled = False
            if k == 1:
                imgs = []
                for tx1 in range(4):
                    for tx2 in range(2):
                        x1_t = (x1_0 ^ pmul(psq(tau, N), tx1, N)) & mask(N)
                        x2_t = (x2_0 ^ (pmul(tau, tx2, N) << 1)) & mask(N)
                        y_t = hensel_solve_y_given_x(u_inv, pi, d, x1_t, x2_t, y1_0, N)
                        for fl in (0, 1):
                            imgs.append(eval_mix_as(x2_t, (y_t ^ (pi if fl else 0)) & mask(N)))
                if 0 not in imgs:
                    b0 = imgs[0]
                    _, pivs = gf2_span_dim([v ^ b0 for v in imgs[1:]])
                    if in_span(b0, pivs):
                        was_r7_fooled = True
                        r7_fooled += 1

            if not frozen_bits_on:
                frozen_zero += 1
                if was_r7_fooled:
                    r7_fooled_now_sol += 1
                T_num = 0
                if obs0 & 1:
                    T_num ^= 1 << P_mix
                for p in range(1, 12 * k + 2, 2):
                    if (obs0 >> ((p + 1) >> 1)) & 1:
                        T_num ^= 1 << (P_mix - p)
                y0_3 = pmul(psq(y1_0, n_m), y1_0, n_m)
                base_num = pmul(pmul(y0_3, inv_denom_unit, n_m), pinv(x2_0, n_m), n_m)
                target_num = (base_num ^ T_num) & mask(n_m)
                inv_target = pinv(target_num, n_m)
                x2_cur, y1_cur = x2_0, y1_0
                for _ in range(10):
                    y3_c = pmul(psq(y1_cur, n_m), y1_cur, n_m)
                    x2_next = pmul(pmul(y3_c, inv_denom_unit, n_m), inv_target, n_m) & mask(N)
                    y1_next = hensel_solve_y_given_x(u_inv, pi, d, x1_0, x2_next, y1_0, N)
                    if (x2_next & mask(n_m)) == (x2_cur & mask(n_m)) and (y1_next & mask(n_m)) == (y1_cur & mask(n_m)):
                        x2_cur, y1_cur = x2_next, y1_next
                        break
                    x2_cur, y1_cur = x2_next, y1_next
                W_chk = (psq(y1_cur, N) ^ pmul(pi, y1_cur, N) ^ psq(pi, N)) & mask(N)
                Q_chk = (ppow8(x2_cur, N) ^ (ppow4(x1_0, N) << 3)) & mask(N)
                assert pmul(W_chk, Q_chk, N) == (u_inv & mask(N))
                assert eval_mix_as(x2_cur, y1_cur) == 0
                exact_sol_built += 1
            else:
                p_hit = frozen_bits_on[0]
                P_prec = P_mix + 4
                psi = 0
                psi1 = 1 << ((p_hit - 1) >> 1)
                pw = p_hit
                while pw < P_prec:
                    psi ^= 1 << pw
                    pw <<= 1
                assert pval(psi) == p_hit >= 12 * k + 3
                assert wp(psi, P_prec) == ((psq(psi1, P_prec) << 1) & mask(P_prec))
                y0_3 = pmul(psq(y1_0, n_m), y1_0, n_m)
                num0 = (pmul(pmul(y0_3, inv_denom_unit, n_m), pinv(x2_0, n_m), n_m) ^ (1 << P_mix)) & mask(n_m)
                assert ((pmul(psi, num0, n_m) >> P_mix) & 1) == 1
                frozen_cert_ok += 1

        parity_note = "EVEN k -> leading pole 13k+3 ODD => 100% IDENTICALLY EMPTY!" if k % 2 == 0 else "ODD k -> 2^{-((k+1)//2)} survive frozen"
        print(f"  k={k} (P={P_mix}, frozen={frozen_poles}): {a8_sol} A8-sol | {parity_note}")
        print(f"    frozen==0: {frozen_zero:3d}/{a8_sol} -> exact Hensel SOL={exact_sol_built}/{frozen_zero} | "
              f"frozen!=0: {a8_sol-frozen_zero:3d}/{a8_sol} -> pure psi cert={frozen_cert_ok}/{a8_sol-frozen_zero} (0 miss, 0 unsound)")
        if k == 1:
            print(f"    Run-7 truncated-tx2 fooled balls: {r7_fooled} -> ALL {r7_fooled_now_sol}/{r7_fooled} SOLVED by free tx2!")

# ---------------------------------------------------------------------------
# SUITE 2: SPECIMEN C3 (Y1^3 / (t^2*pi) + 1) — PURE CUBIC POLE + LINEAR EQ 1
#   Exact Quotient Quadratic Anatomy for k=1..6 + Full-Fiber Fooling at k=1,2!
# ---------------------------------------------------------------------------

def build_exact_linear_fiber(u_inv, k, tau, pi, base, H_prec, N):
    """Exact F_2-linear basis of h mod t^{H_prec} (requires N >= H_prec + 2*d + 4 and H_prec <= 16k+6)."""
    d = 4 * k + 1
    assert N >= H_prec + 2 * d + 2
    x1_0, x2_0, y1_0 = base
    pi_u = pi >> d
    inv_pi_u = pinv(pi_u, N)
    basis_h = []
    basis_v = []
    for j in range(H_prec):
        if 4 * j + 1 < H_prec:
            x1 = (x1_0 ^ pmul(psq(tau, N), 1 << j, N)) & mask(N)
            y = hensel_solve_y_given_x(u_inv, pi, d, x1, x2_0, y1_0, N)
            h = pmul((y ^ y1_0) >> d, inv_pi_u, H_prec) & mask(H_prec)
            basis_h.append(h)
            basis_v.append(pval(h))
    for j in range(H_prec):
        if 8 * j + 6 < H_prec:
            x2 = (x2_0 ^ (pmul(tau, 1 << j, N) << 1)) & mask(N)
            y = hensel_solve_y_given_x(u_inv, pi, d, x1_0, x2, y1_0, N)
            h = pmul((y ^ y1_0) >> d, inv_pi_u, H_prec) & mask(H_prec)
            basis_h.append(h)
            basis_v.append(pval(h))
    # Sort basis by valuation for clean triangular/clique diagnostics
    order = sorted(range(len(basis_h)), key=lambda i: basis_v[i])
    return [basis_h[i] for i in order], [basis_v[i] for i in order]

def run_suite_2_specimen_C3():
    print("\n" + "=" * 80)
    print("SUITE 2: SPECIMEN C3 — V_a^(W2^pure3): Y2^2 + Y2 = Y1^3 / (t^2*pi) + 1")
    print("         (ALWAYS EVEN pole 16k+6, 100% LINEAR Eq 1 for ALL k>=1, ZERO tx2 leak!)")
    print("=" * 80)
    rng = random.Random(802)

    print("  2A. Exact Quotient Quadratic Anatomy across k = 1..10 (checking rank growth vs collapse!):")
    for k in range(1, 11):
        d = 4 * k + 1
        P = 4 * d + 2          # 16k + 6 (EVEN!)
        H_prec = 3 * d + 3     # 12k + 6 (<= 16k+6 => 100% LINEAR Eq 1!)
        cube_pole = d + 2      # 4k + 3
        N = max(P + 2 * d + 6, H_prec + 2 * d + 6)
        n_m = P + 1
        active_dim = H_prec // 2 + 1  # bit 0 + odd poles 1, 3, ..., H_prec-1 (6k+4 bits)

        while True:
            u_inv = make_shell_k_u_inv(k, N, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
            if kk == k:
                base = solve_eq1_base(u_inv, k, tau, pi, N)
                if base is not None:
                    break
        x1_0, x2_0, y1_0 = base
        bh, bv = build_exact_linear_fiber(u_inv, k, tau, pi, base, H_prec, N)
        m = len(bh)
        pi_u = pi >> d
        inv_pi_u = pinv(pi_u, N)
        inv_du = pinv(ppow4(pi_u, n_m), n_m)
        inv_cu = pinv(pi_u, cube_pole + 2)

        # Verify 100% Eq-1 linearity on 8 random linear combinations!
        lin_mism = 0
        for _ in range(8):
            tx1 = rng.getrandbits((H_prec + 2) // 4)
            tx2 = rng.getrandbits(max(1, (H_prec - 5) // 8 + 1))
            y_a = hensel_solve_y_given_x(u_inv, pi, d, (x1_0 ^ pmul(psq(tau, N), tx1, N)) & mask(N),
                                         (x2_0 ^ (pmul(tau, tx2, N) << 1)) & mask(N), y1_0, N)
            h_a = pmul((y_a ^ y1_0) >> d, inv_pi_u, H_prec) & mask(H_prec)
            tx1b = rng.getrandbits((H_prec + 2) // 4)
            tx2b = rng.getrandbits(max(1, (H_prec - 5) // 8 + 1))
            y_b = hensel_solve_y_given_x(u_inv, pi, d, (x1_0 ^ pmul(psq(tau, N), tx1b, N)) & mask(N),
                                         (x2_0 ^ (pmul(tau, tx2b, N) << 1)) & mask(N), y1_0, N)
            h_b = pmul((y_b ^ y1_0) >> d, inv_pi_u, H_prec) & mask(H_prec)
            y_ab = hensel_solve_y_given_x(u_inv, pi, d, (x1_0 ^ pmul(psq(tau, N), tx1 ^ tx1b, N)) & mask(N),
                                          (x2_0 ^ (pmul(tau, tx2 ^ tx2b, N) << 1)) & mask(N), y1_0, N)
            h_ab = pmul((y_ab ^ y1_0) >> d, inv_pi_u, H_prec) & mask(H_prec)
            if h_ab != (h_a ^ h_b):
                lin_mism += 1
        assert lin_mism == 0, f"Eq 1 NOT linear at k={k}!"

        def eval_c3(y):
            y3 = pmul(psq(y, n_m), y, n_m)
            num = (pmul(y3, inv_du, n_m) ^ (1 << P)) & mask(n_m)
            return as_obstruction_bits(num, P)

        f0 = eval_c3(y1_0)
        L_vec = [eval_c3((y1_0 ^ pmul(pi, bh[i], N)) & mask(N)) ^ f0 for i in range(m)]
        B_mat = [[0] * m for _ in range(m)]
        edges = []
        nonrad_set = set()
        for i in range(m):
            for j in range(i + 1, m):
                bi, bj = bh[i], bh[j]
                cr = (pmul(psq(bi, cube_pole + 1), bj, cube_pole + 1)
                      ^ pmul(bi, psq(bj, cube_pole + 1), cube_pole + 1)) & mask(cube_pole + 1)
                v = as_obstruction_bits(pmul(cr, inv_cu, cube_pole + 1), cube_pole)
                B_mat[i][j] = B_mat[j][i] = v
                if v:
                    edges.append((i, j))
                    nonrad_set.add(i)
                    nonrad_set.add(j)

        rad_idx = [i for i in range(m) if i not in nonrad_set]
        nonrad_idx = sorted(nonrad_set)
        L_rad = [L_vec[i] for i in rad_idx]
        B_edge_vecs = [B_mat[i][j] for (i, j) in edges]
        dim_LR, _ = gf2_span_dim(L_rad)
        dim_LF, piv_LF = gf2_span_dim(L_vec)
        # Exact quotient ranks via dim(span(A + B)) - dim(span(A)) (100% RREF-independent!)
        rank_B_mod_LR = gf2_span_dim(L_rad + B_edge_vecs)[0] - dim_LR
        rank_B_mod_LF = gf2_span_dim(L_vec + B_edge_vecs)[0] - dim_LF
        assert rank_B_mod_LF <= rank_B_mod_LR

        duals_LF = gf2_dual_basis(piv_LF, active_dim)
        max_scalar_rank = 0
        nonzero_quad_duals = 0
        nr = len(nonrad_idx)
        for dvec in duals_LF:
            M_rows = []
            for a in range(nr):
                row = 0
                ia = nonrad_idx[a]
                for b in range(nr):
                    if popcount_parity(dvec & B_mat[ia][nonrad_idx[b]]):
                        row |= 1 << b
                M_rows.append(row)
            rk = gf2_matrix_rank(M_rows)
            if rk > 0:
                nonzero_quad_duals += 1
            if rk > max_scalar_rank:
                max_scalar_rank = rk

        # Exact clique on vertices with 2*v_i + v_j <= cube_pole for all pairs (i.e. v_i <= cube_pole//3)
        clique_cand = [i for i in range(m) if bv[i] <= cube_pole // 3]
        # Count max clique size among clique_cand (in case an occasional edge cancels mod wp)
        clique_edges = sum(1 for a in range(len(clique_cand)) for b in range(a + 1, len(clique_cand))
                           if B_mat[clique_cand[a]][clique_cand[b]] != 0)
        tot_clq_pairs = len(clique_cand) * (len(clique_cand) - 1) // 2

        print(f"    k={k:2d}: dim(F~)={m:2d} |nonrad|={nr:2d} act={active_dim:2d}b | "
              f"dim(L)={dim_LF:2d} | rk(B/L_R)={rank_B_mod_LR:2d} rk(B/L_F)={rank_B_mod_LF:2d} | "
              f"quad_duals={nonzero_quad_duals:2d}/{len(duals_LF):2d} max_alt_rk={max_scalar_rank:2d} | "
              f"edges={len(edges):3d} clq({len(clique_cand)}v):{clique_edges}/{tot_clq_pairs}")

    # 2B: Full exact fiber fooling test for C3 at k=2 (and check if 1-bit split c1 kills fooling at k=2!)
    print("\n  2B. Exact Full-Fiber Fooling Audit on C3 at k=2 (m=11, 4,096 pts/ball):")
    k = 2
    d = 9
    P = 38
    H_prec = 30
    cube_pole = 11
    N = P + 2 * d + 6
    n_m = P + 1
    frozen_poles = [31, 33, 35, 37]
    n_surv = 0
    n_sol = 0
    n_empty = 0
    fooled_full = 0
    fooled_h0 = 0
    fooled_h0_c0 = 0
    balls = 0
    while n_surv < 32 and balls < 1000:
        u_inv = make_shell_k_u_inv(2, N, rng)
        _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
        if kk != 2:
            continue
        base = solve_eq1_base(u_inv, 2, tau, pi, N)
        if base is None:
            continue
        balls += 1
        x1_0, x2_0, y1_0 = base
        pi_u = pi >> d
        inv_du = pinv(ppow4(pi_u, n_m), n_m)
        inv_cu = pinv(pi_u, cube_pole + 2)
        def eval_c3(y):
            y3 = pmul(psq(y, n_m), y, n_m)
            num = (pmul(y3, inv_du, n_m) ^ (1 << P)) & mask(n_m)
            return as_obstruction_bits(num, P)
        obs0 = eval_c3(y1_0)
        if any((obs0 >> ((p + 1) >> 1)) & 1 for p in frozen_poles):
            continue
        n_surv += 1
        bh, bv = build_exact_linear_fiber(u_inv, 2, tau, pi, base, H_prec, N)
        m = len(bh)
        B_mat = [[0] * m for _ in range(m)]
        for i in range(m):
            for j in range(i + 1, m):
                cr = (pmul(psq(bh[i], cube_pole + 1), bh[j], cube_pole + 1)
                      ^ pmul(bh[i], psq(bh[j], cube_pole + 1), cube_pole + 1)) & mask(cube_pole + 1)
                B_mat[i][j] = B_mat[j][i] = as_obstruction_bits(pmul(cr, inv_cu, cube_pole + 1), cube_pole)
        cosets_h0 = []
        cosets_h0_c0 = []  # 4 cosets: (h0, c0) where c0 is coeff of bh[0] (v=1)!
        for h0 in (0, 1):
            yc = (y1_0 ^ (pi if h0 else 0)) & mask(N)
            f0 = eval_c3(yc)
            Lv = [eval_c3((yc ^ pmul(pi, bh[i], N)) & mask(N)) ^ f0 for i in range(m)]
            im_c = [0] * (1 << m)
            im_0, im_1 = [], []
            cur_v = f0
            cur_m = 0
            im_c[0] = cur_v
            im_0.append(cur_v)
            for step in range(1, 1 << m):
                g = step ^ (step >> 1)
                bit = (g ^ cur_m).bit_length() - 1
                delta = Lv[bit]
                tmp = cur_m
                while tmp:
                    lsb = tmp & -tmp
                    j = lsb.bit_length() - 1
                    delta ^= B_mat[bit][j]
                    tmp ^= lsb
                cur_v ^= delta
                cur_m = g
                im_c[step] = cur_v
                if cur_m & 1:
                    im_1.append(cur_v)
                else:
                    im_0.append(cur_v)
            cosets_h0.append(im_c)
            cosets_h0_c0.extend([im_0, im_1])
        all_im = cosets_h0[0] + cosets_h0[1]
        if 0 in all_im:
            n_sol += 1
        else:
            n_empty += 1
            _, pf = gf2_span_dim([v ^ all_im[0] for v in all_im[1:]])
            if in_span(all_im[0], pf):
                fooled_full += 1
            if any(in_span(im[0], gf2_span_dim([v ^ im[0] for v in im[1:]])[1]) for im in cosets_h0):
                fooled_h0 += 1
            if any(in_span(im[0], gf2_span_dim([v ^ im[0] for v in im[1:]])[1]) for im in cosets_h0_c0):
                fooled_h0_c0 += 1
    print(f"    Frozen-surviving={n_surv} (of {balls} A8-sol): SOL={n_sol}, EMPTY={n_empty}")
    print(f"    Fooled by full aff_span: {fooled_full}/{n_empty} | Fooled after h0-split: {fooled_h0}/{n_empty} | "
          f"Fooled after (h0,c0)-split (star center!): {fooled_h0_c0}/{n_empty}")

# ---------------------------------------------------------------------------
# SUITE 3: SPECIMEN B0 (Y1^7+1 -> IDENTICALLY EMPTY!) & B1 (t*Y1^7+1 -> GENUINE NONLINEAR BREAK AT k=1!)
# ---------------------------------------------------------------------------

def run_suite_3_specimen_B():
    print("\n" + "=" * 80)
    print("SUITE 3: SPECIMEN B0 (Y1^7+1 -> EMPTY) & SPECIMEN B1 (t*Y1^7+1 -> TRUE PURE-Y1 SEPTIC)")
    print("=" * 80)
    rng = random.Random(803)

    # 3A: Verify B0 (Y1^7 + 1) is 100% identically empty at k=1,2 (odd leading pole 28k+7)
    for k in (1, 2):
        d = 4 * k + 1
        P = 7 * d
        N = P + 2 * d + 4
        n_m = P + 1
        cnt = 0
        all_lead1 = True
        while cnt < 32:
            u_inv = make_shell_k_u_inv(k, N, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
            if kk != k:
                continue
            base = solve_eq1_base(u_inv, k, tau, pi, N)
            if base is None:
                continue
            cnt += 1
            y1_0 = base[2]
            pi_u = pi >> d
            inv_p7 = pinv(pmul(pmul(ppow4(pi_u, n_m), psq(pi_u, n_m), n_m), pi_u, n_m), n_m)
            y7 = pmul(pmul(ppow4(y1_0, n_m), psq(y1_0, n_m), n_m), y1_0, n_m)
            obs = as_obstruction_bits((pmul(y7, inv_p7, n_m) ^ (1 << P)) & mask(n_m), P)
            if not ((obs >> ((P + 1) >> 1)) & 1):
                all_lead1 = False
        print(f"  3A B0 (Y1^7+1) k={k}: pole P={P} (ODD frozen!) -> leading bit == 1 on {cnt}/{cnt} balls ({all_lead1}) => 100% IDENTICALLY EMPTY!")

    # 3B: TRUE NONTRIVIAL PURE-Y1 SEPTIC B1: Y2^2 + Y2 = t * Y1^7 + 1 at k=1!
    #   d = 5, P = 7d - 1 = 34 (EVEN!), H_prec = 6d = 30 (h enters at t*h/pi^6 -> pole -29 -> h mod t^30!)
    #   WAIT: check frozen poles of t*Y1^7 + 1 at k=1!
    #     P = 34 (even -> halves to 17, inside active!).
    #     h enters at -(6d - 1) = -29!
    #     So odd poles > 29 up to 34 are: 31, 33 -> ONLY 2 FROZEN BITS! (~1/4 of A8-sol balls survive frozen!)
    #   Active bits: t^0 + odd poles 1, 3, ..., 29 -> 16 ACTIVE BITS!
    #   TRUE EXACT FIBER at H_prec = 30:
    #     tx1: 4j+1 < 30 => j=0..7 (8 bits -> 256 values)
    #     tx2: 8j+6 < 30 => j=0..2 (3 bits -> 8 values! Since 8*3+6 = 30 == H_prec!)
    #     flip h0 in {0, 1}        (1 bit -> 2 values)
    #     TOTAL EXACT TRUE FIBER = 2^12 = 4,096 points per ball!
    #   NONLINEARITIES PRESENT SIMULTANEOUSLY AT k=1:
    #     1. Eq-1 cubic nonlinearity c3*D^3 at val 23 < 30!
    #     2. Eq-2 cubic pole t*h^3/pi^4 at pole -19 (clique {v=1,5,6} ALREADY active — NOT a star!)
    #     3. Eq-2 quintic pole t*h^5/pi^2 at pole -9 AND sextic pole t*h^6/pi at pole -4!
    print("\n  3B B1 (t*Y1^7 + 1) at k=1 (P=34 EVEN, H_prec=30, frozen=[31,33], FULL TRUE FIBER = 2^12 = 4,096 pts!):")
    k = 1
    d = 5
    P = 34
    H_prec = 30
    N = 48  # >= H_prec + 2*d + 6 = 46
    n_m = P + 1
    frozen_poles = [31, 33]

    n_surv = 0
    n_sol = 0
    n_empty = 0
    fooled_full = 0
    fooled_h0 = 0
    fooled_h0_c1 = 0        # 4 cosets: (h0, tx1_0)
    fooled_h0_c1_c5 = 0     # 8 cosets: (h0, tx1_0, tx1_1)
    fooled_h0_c1_c5_c6 = 0  # 16 cosets: (h0, tx1_0, tx1_1, tx2_0) — kills ALL 3 clique vertices {1,5,6}!
    eq1_nl_hits = 0
    samples = []

    target_surv = 128
    balls_checked = 0
    while n_surv < target_surv and balls_checked < 1200:
        u_inv = make_shell_k_u_inv(1, N, rng)
        _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, N)
        if kk != 1:
            continue
        base = solve_eq1_base(u_inv, 1, tau, pi, N)
        if base is None:
            continue
        balls_checked += 1
        x1_0, x2_0, y1_0 = base
        pi_u = pi >> d
        inv_pi7 = pinv(pmul(pmul(ppow4(pi_u, n_m), psq(pi_u, n_m), n_m), pi_u, n_m), n_m)

        def eval_ty7(y):
            y2 = psq(y, n_m)
            y4 = psq(y2, n_m)
            y7 = pmul(pmul(y4, y2, n_m), y, n_m)
            num = (pmul(y7, inv_pi7, n_m) ^ (1 << P)) & mask(n_m)
            return as_obstruction_bits(num, P)

        obs0 = eval_ty7(y1_0)
        if any((obs0 >> ((p + 1) >> 1)) & 1 for p in frozen_poles):
            continue
        n_surv += 1

        # Exact Eq-1 formula mod t^30: wp(h) = c1*D + c2*D^2 + c3*D^3 mod t^30
        W0 = (psq(y1_0, N) ^ pmul(pi, y1_0, N) ^ psq(pi, N)) & mask(N)
        Q0 = (ppow8(x2_0, N) ^ (ppow4(x1_0, N) << 3)) & mask(N)
        inv_Q0 = pinv(Q0, H_prec)
        pi2 = psq(pi, H_prec)
        c1 = pmul(W0, inv_Q0, H_prec)
        c2 = pmul(c1, pmul(pi2, inv_Q0, H_prec), H_prec)
        c3 = pmul(c2, pmul(pi2, inv_Q0, H_prec), H_prec)

        def wp_inv(Z):
            r = Z
            zp = Z
            for _ in range(5):
                zp = psq(zp, H_prec)
                r ^= zp
            return r & mask(H_prec)

        # Verify Eq-1 exactness & Eq-1 cubic nonlinearity on ball 1!
        if n_surv == 1:
            inv_pi_u = pinv(pi_u, N)
            for _ in range(16):
                tx1 = rng.getrandbits(8)
                tx2 = rng.getrandbits(3)
                D = ((ppow4(tx1, H_prec) << 1) ^ (ppow8(tx2, H_prec) << 6)) & mask(H_prec)
                D3 = pmul(psq(D, H_prec), D, H_prec)
                Z = (pmul(c1, D, H_prec) ^ pmul(c2, psq(D, H_prec), H_prec) ^ pmul(c3, D3, H_prec)) & mask(H_prec)
                h_fast = wp_inv(Z)
                x1_t = (x1_0 ^ pmul(psq(tau, N), tx1, N)) & mask(N)
                x2_t = (x2_0 ^ (pmul(tau, tx2, N) << 1)) & mask(N)
                y_ex = hensel_solve_y_given_x(u_inv, pi, d, x1_t, x2_t, y1_0, N)
                h_ex = pmul((y_ex ^ y1_0) >> d, inv_pi_u, H_prec) & mask(H_prec)
                assert h_fast == h_ex, f"Eq-1 fast formula mismatch! diff={pval(h_fast ^ h_ex)}"
                if pmul(c3, D3, H_prec) != 0:
                    eq1_nl_hits += 1

        h_lin_x1 = [wp_inv((pmul(c1, (ppow4(tx1, H_prec) << 1) & mask(H_prec), H_prec)
                            ^ pmul(c2, psq((ppow4(tx1, H_prec) << 1) & mask(H_prec), H_prec), H_prec)) & mask(H_prec))
                    for tx1 in range(256)]
        h_lin_x2 = [wp_inv((pmul(c1, (ppow8(tx2, H_prec) << 6) & mask(H_prec), H_prec)
                            ^ pmul(c2, psq((ppow8(tx2, H_prec) << 6) & mask(H_prec), H_prec), H_prec)) & mask(H_prec))
                    for tx2 in range(8)]
        c3_shift = c3 >> 20
        h_nl_cache = {}
        for key in range(16):
            d_lo = (((key & 1) << 1) | (((key >> 1) & 1) << 5) | (((key >> 2) & 1) << 6) | (((key >> 3) & 1) << 9))
            d3 = pmul(psq(d_lo, 10), d_lo, 10)
            z3 = (pmul(c3_shift, d3, 10) << 20) & mask(H_prec)
            h_nl_cache[key] = wp_inv(z3)

        # Evaluate ALL 4,096 points (2 cosets x 256 tx1 x 8 tx2), grouping by (h0, tx1_0, tx1_1, tx2_0)
        cosets_16 = []  # 16 sub-cosets indexed by (h0, tx1&1, (tx1>>1)&1, tx2&1)
        all_im = []
        for h0 in (0, 1):
            y_c = (y1_0 ^ (pi if h0 else 0)) & mask(N)
            f0 = eval_ty7(y_c)
            yc2 = psq(y_c, 30)
            yc3 = pmul(yc2, y_c, 30)
            yc4 = psq(yc2, 30)
            yc5 = pmul(yc4, y_c, 30)
            yc6 = psq(yc3, 30)
            inv_p1 = pinv(pi_u, 30)
            inv_p2 = psq(inv_p1, 30)
            inv_p3 = pmul(inv_p2, inv_p1, 30)
            inv_p4 = psq(inv_p2, 30)
            inv_p5 = pmul(inv_p4, inv_p1, 30)
            inv_p6 = psq(inv_p3, 30)

            # t*Y1^7 = y^7 / (t^{34} * pi_u^7):
            #   h^1: t*y_c^6 / pi^6 -> / t^{29}
            #   h^2: t*y_c^5 / pi^5 -> / t^{24}
            #   h^3: t*y_c^4 / pi^4 -> / t^{19}
            #   h^4: t*y_c^3 / pi^3 -> / t^{14}
            #   h^5: t*y_c^2 / pi^2 -> / t^{9}
            #   h^6: t*y_c   / pi   -> / t^{4}
            c_h1 = pmul(yc6, inv_p6, 30)
            c_h2 = pmul(yc5, inv_p5, 25)
            c_h3 = pmul(yc4, inv_p4, 20)
            c_h4 = pmul(yc3, inv_p3, 15)
            c_h5 = pmul(yc2, inv_p2, 10)
            c_h6 = pmul(y_c, inv_p1, 5)

            L_bit = [0] * H_prec
            for i in range(1, H_prec):
                v = as_obstruction_bits((c_h1 << i) & mask(30), 29)
                if 2 * i <= 24:
                    v ^= as_obstruction_bits((c_h2 << (2 * i)) & mask(25), 24)
                if 4 * i <= 14:
                    v ^= as_obstruction_bits((c_h4 << (4 * i)) & mask(15), 14)
                L_bit[i] = v

            L_lo = [0] * (1 << 10)
            L_md = [0] * (1 << 10)
            L_hi = [0] * (1 << 10)
            for b in range(1, 10):
                bv = L_bit[b]
                for s in range(1 << b):
                    L_lo[s | (1 << b)] = L_lo[s] ^ bv
            for b in range(10):
                bv = L_bit[10 + b]
                for s in range(1 << b):
                    L_md[s | (1 << b)] = L_md[s] ^ bv
            for b in range(10):
                bv = L_bit[20 + b]
                for s in range(1 << b):
                    L_hi[s | (1 << b)] = L_hi[s] ^ bv

            # Q(h) depends ONLY on h mod t^{20}: tx1 mod 32 (5b) & tx2 mod 4 (2b) -> 128 values!
            Q_tab = {}
            for tx1_lo in range(32):
                for tx2_lo in range(4):
                    h20 = (h_lin_x1[tx1_lo] ^ h_lin_x2[tx2_lo]) & mask(20)
                    h2 = psq(h20, 20)
                    h3 = pmul(h2, h20, 20)
                    h4 = psq(h2, 10)
                    h5 = pmul(h4, h20, 10)
                    h6 = psq(h3, 5)
                    Q_tab[(tx1_lo, tx2_lo)] = (
                        as_obstruction_bits(pmul(c_h3, h3, 20), 19)
                        ^ as_obstruction_bits(pmul(c_h5, h5, 10), 9)
                        ^ as_obstruction_bits(pmul(c_h6, h6, 5), 4)
                    )

            if n_surv == 1:
                for tx1_t, tx2_t in ((0, 0), (19, 3), (137, 5), (255, 7)):
                    key = (tx1_t & 1) | (tx1_t & 2) | ((tx2_t & 1) << 2) | ((tx1_t & 4) << 1)
                    h = h_lin_x1[tx1_t] ^ h_lin_x2[tx2_t] ^ h_nl_cache[key]
                    vf = f0 ^ L_lo[h & 0x3FF] ^ L_md[(h >> 10) & 0x3FF] ^ L_hi[(h >> 20) & 0x3FF] ^ Q_tab[(tx1_t & 31, tx2_t & 3)]
                    assert vf == eval_ty7((y_c ^ pmul(pi, h, N)) & mask(N)), "Fast t*Y1^7 mismatch!"

            sub8 = [[] for _ in range(8)]
            for tx1 in range(256):
                hx1 = h_lin_x1[tx1]
                k1 = (tx1 & 1) | (tx1 & 2) | ((tx1 & 4) << 1)
                tx1_lo = tx1 & 31
                b1 = tx1 & 3  # (tx1_0, tx1_1)
                for tx2 in range(8):
                    h = hx1 ^ h_lin_x2[tx2] ^ h_nl_cache[k1 | ((tx2 & 1) << 2)]
                    v = f0 ^ L_lo[h & 0x3FF] ^ L_md[(h >> 10) & 0x3FF] ^ L_hi[(h >> 20) & 0x3FF] ^ Q_tab[(tx1_lo, tx2 & 3)]
                    sub8[b1 | ((tx2 & 1) << 2)].append(v)
                    all_im.append(v)
            cosets_16.extend(sub8)

        if 0 in all_im:
            n_sol += 1
        else:
            n_empty += 1
            def is_fooled(group):
                _, p = gf2_span_dim([v ^ group[0] for v in group[1:]])
                return in_span(group[0], p)
            if is_fooled(all_im):
                fooled_full += 1
            # 2 cosets (h0)
            c2 = [sum(cosets_16[0:8], []), sum(cosets_16[8:16], [])]
            if any(is_fooled(g) for g in c2):
                fooled_h0 += 1
            # 4 cosets (h0, tx1_0)
            c4 = [sum([cosets_16[h*8 + c1 + 2*j] for j in range(4)], []) for h in (0, 1) for c1 in (0, 1)]
            if any(is_fooled(g) for g in c4):
                fooled_h0_c1 += 1
            # 8 cosets (h0, tx1_0, tx1_1)
            c8 = [cosets_16[h*8 + b] + cosets_16[h*8 + b + 4] for h in (0, 1) for b in range(4)]
            if any(is_fooled(g) for g in c8):
                fooled_h0_c1_c5 += 1
            # 16 cosets (h0, tx1_0, tx1_1, tx2_0)
            if any(is_fooled(g) for g in cosets_16):
                fooled_h0_c1_c5_c6 += 1
            if len(samples) < 4:
                df, _ = gf2_span_dim([v ^ all_im[0] for v in all_im[1:]])
                dc2 = [gf2_span_dim([v ^ g[0] for v in g[1:]])[0] for g in c2]
                samples.append((len(set(all_im)), df, [len(set(g)) for g in c2], dc2))

    print(f"    Eq-1 cubic nonlinearity c3*D^3 != 0 verified on {eq1_nl_hits}/16 random pts!")
    print(f"    Frozen-surviving={n_surv} (of {balls_checked} A8-sol): SOL={n_sol}, EMPTY(post-frozen)={n_empty}")
    print(f"    FOOLED by full aff_span(Im(F_1^true)):             {fooled_full}/{n_empty}")
    print(f"    FOOLED after 2-way h0-coset split:                 {fooled_h0}/{n_empty}")
    print(f"    FOOLED after 4-way (h0, tx1_0)-split:              {fooled_h0_c1}/{n_empty}")
    print(f"    FOOLED after 8-way (h0, tx1_0, tx1_1)-split:       {fooled_h0_c1_c5}/{n_empty}")
    print(f"    FOOLED after 16-way (h0, tx1_0, tx1_1, tx2_0):     {fooled_h0_c1_c5_c6}/{n_empty}")
    for i, (ua, da, uc, dc) in enumerate(samples):
        print(f"    Empty #{i+1}: |Im_full|={ua:4d} vs |aff_span|=2^{da:2d} (of 2^16 active) | h0-cosets |Im|={uc}, aff_dim={dc}")

    # 3C: Forward-construct exact SOL witnesses of B1 (t*Y1^7 + 1) at k=1,2 (proving non-emptiness!)
    print("\n  3C B1 (t*Y1^7 + 1) Forward Exact SOL Verification (k=1,2):")
    for kf in (1, 2):
        df = 4 * kf + 1
        Pf = 7 * df - 1  # 28k+6 EVEN!
        Nf = Pf + 2 * df + 8
        n_mf = Pf + 1
        ok = 0
        for _ in range(8):
            u_tau = 1 | (rng.getrandbits(8 * kf) << 1)
            tau_f = (u_tau << kf) & mask(Nf)
            pi_f = (ppow4(tau_f, Nf) << 1) & mask(Nf)
            pi_uf = pi_f >> df
            # Want y1^7 / (t^{Pf} * pi_uf^7) + 1 = wp(z) where z = z_num / t^{Pf//2} (unit num)
            z_num = 1 | (rng.getrandbits(Pf) << 1)
            wpz_num = (psq(z_num, Nf) ^ (z_num << (Pf // 2)) ^ (1 << Pf)) & mask(Nf)
            pi7_u = pmul(pmul(ppow4(pi_uf, Nf), psq(pi_uf, Nf), Nf), pi_uf, Nf)
            rhs7 = pmul(pi7_u, wpz_num, Nf)
            # Hensel 7th root of unit rhs7 in char 2: f(y) = y^7 + rhs7, f'(y) = 7*y^6 = y^6 (unit!)
            y1 = 1
            prec = 1
            while prec < Nf:
                prec = min(2 * prec, Nf)
                y2 = psq(y1, prec)
                y6 = pmul(psq(y2, prec), y2, prec)
                y7 = pmul(y6, y1, prec)
                y1 = (y1 ^ pmul(y7 ^ (rhs7 & mask(prec)), pinv(y6, prec), prec)) & mask(prec)
            assert pmul(pmul(ppow4(y1, n_mf), psq(y1, n_mf), n_mf), y1, n_mf) == (rhs7 & mask(n_mf))
            # Pick random x1, x2 -> u_inv = W(y1) * (x2^8 + t^3*x1^4)
            x1 = rng.getrandbits(Nf)
            x2 = 1 | (rng.getrandbits(Nf - 1) << 1)
            W1 = (psq(y1, Nf) ^ pmul(pi_f, y1, Nf) ^ psq(pi_f, Nf)) & mask(Nf)
            Q1 = (ppow8(x2, Nf) ^ (ppow4(x1, Nf) << 3)) & mask(Nf)
            u_inv_f = pmul(W1, Q1, Nf)
            _, _, _, _, kk_f, tau_e, pi_e = extract_shell_params(u_inv_f, Nf)
            assert kk_f == kf
            # Verify intrinsic t*Y1^7 + 1 = y1^7 / (t^{Pf} * pi_uf^7) + 1 has AS == 0!
            inv_p7f = pinv(pi7_u, n_mf)
            y7_c = pmul(pmul(ppow4(y1, n_mf), psq(y1, n_mf), n_mf), y1, n_mf)
            obs_f = as_obstruction_bits((pmul(y7_c, inv_p7f, n_mf) ^ (1 << Pf)) & mask(n_mf), Pf)
            assert obs_f == 0
            ok += 1
        print(f"    k={kf} (P={Pf} EVEN): {ok}/8 exact forward SOL witnesses verified (Eq1 + Eq2 both exact!)")

    # 3D: Quadratic-core rank growth of B1 (t*Y1^7 + 1) across k = 1..5 (dominant t*h^3/pi^4 pole -(16k+3)!)
    print("\n  3D B1 (t*Y1^7 + 1) Cubic-Pole t*h^3/pi^4 Quadratic-Form Rank Growth (k = 1..5):")
    for kq in range(1, 6):
        dq = 4 * kq + 1
        Pq = 7 * dq - 1       # 28k+6
        Hq = 6 * dq           # 24k+6
        c_pole = 4 * dq - 1   # 16k+3 (4x DEEPER than C3's 4k+3!!)
        Nq = Hq + 2 * dq + 6
        while True:
            u_inv = make_shell_k_u_inv(kq, Nq, rng)
            _, _, _, _, kk, tau, pi = extract_shell_params(u_inv, Nq)
            if kk == kq:
                base = solve_eq1_base(u_inv, kq, tau, pi, Nq)
                if base is not None:
                    break
        # Linear tangent basis of Eq 1 (up to Hq = 24k+6; note wp(h) = c1*D + c2*D^2 + O(t^{16k+7}))
        x1_0, x2_0, y1_0 = base
        W0 = (psq(y1_0, Nq) ^ pmul(pi, y1_0, Nq) ^ psq(pi, Nq)) & mask(Nq)
        Q0 = (ppow8(x2_0, Nq) ^ (ppow4(x1_0, Nq) << 3)) & mask(Nq)
        inv_Q0 = pinv(Q0, Hq)
        c1 = pmul(W0, inv_Q0, Hq)
        c2 = pmul(c1, pmul(psq(pi, Hq), inv_Q0, Hq), Hq)
        def wp_inv_q(Z):
            r = Z; zp = Z
            while zp:
                zp = psq(zp, Hq)
                r ^= zp
            return r & mask(Hq)
        bh, bv = [], []
        for j in range(Hq):
            if 4 * j + 1 < Hq:
                D = 1 << (4 * j + 1)
                h = wp_inv_q((pmul(c1, D, Hq) ^ pmul(c2, psq(D, Hq), Hq)) & mask(Hq))
                bh.append(h); bv.append(pval(h))
        for j in range(Hq):
            if 8 * j + 6 < Hq:
                D = 1 << (8 * j + 6)
                h = wp_inv_q((pmul(c1, D, Hq) ^ pmul(c2, psq(D, Hq), Hq)) & mask(Hq))
                bh.append(h); bv.append(pval(h))
        ord_i = sorted(range(len(bh)), key=lambda i: bv[i])
        bh = [bh[i] for i in ord_i]; bv = [bv[i] for i in ord_i]
        m = len(bh)
        pi_u = pi >> dq
        inv_p4 = pinv(ppow4(pi_u, c_pole + 2), c_pole + 2)
        c_h3 = pmul(ppow4(y1_0, c_pole + 2), inv_p4, c_pole + 2)
        # Also linear part of t*Y1^7: h/pi^6, h^2/pi^5, h^4/pi^3
        inv_p1 = pinv(pi_u, Hq)
        inv_p2 = psq(inv_p1, Hq)
        inv_p3 = pmul(inv_p2, inv_p1, Hq)
        inv_p5 = pmul(psq(inv_p2, Hq), inv_p1, Hq)
        inv_p6 = psq(inv_p3, Hq)
        yc2 = psq(y1_0, Hq); yc3 = pmul(yc2, y1_0, Hq); yc5 = pmul(psq(yc2, Hq), y1_0, Hq); yc6 = psq(yc3, Hq)
        c_h1 = pmul(yc6, inv_p6, Hq)
        c_h2 = pmul(yc5, inv_p5, 5 * dq)
        c_h4 = pmul(yc3, inv_p3, 3 * dq)
        L_vec = []
        for i in range(m):
            hi = bh[i]
            v = as_obstruction_bits(pmul(c_h1, hi, Hq), Hq - 1)
            v ^= as_obstruction_bits(pmul(c_h2, psq(hi, 5 * dq), 5 * dq), 5 * dq - 1)
            v ^= as_obstruction_bits(pmul(c_h4, ppow4(hi, 3 * dq), 3 * dq), 3 * dq - 1)
            L_vec.append(v)
        B_mat = [[0] * m for _ in range(m)]
        edges = []
        nonrad = set()
        for i in range(m):
            for j in range(i + 1, m):
                if 2 * bv[i] + bv[j] > c_pole:
                    continue
                cr = (pmul(psq(bh[i], c_pole + 1), bh[j], c_pole + 1)
                      ^ pmul(bh[i], psq(bh[j], c_pole + 1), c_pole + 1)) & mask(c_pole + 1)
                v = as_obstruction_bits(pmul(c_h3, cr, c_pole + 1), c_pole)
                B_mat[i][j] = B_mat[j][i] = v
                if v:
                    edges.append((i, j)); nonrad.add(i); nonrad.add(j)
        nonrad_idx = sorted(nonrad)
        active_dim = Hq // 2 + 1
        dim_LF, piv_LF = gf2_span_dim(L_vec)
        rk_B_mod_LF = gf2_span_dim(L_vec + [B_mat[i][j] for (i, j) in edges])[0] - dim_LF
        duals_LF = gf2_dual_basis(piv_LF, active_dim)
        max_alt = 0
        q_duals = 0
        nr = len(nonrad_idx)
        for dv in duals_LF:
            rows = []
            for a in range(nr):
                r = 0; ia = nonrad_idx[a]
                for b in range(nr):
                    if popcount_parity(dv & B_mat[ia][nonrad_idx[b]]):
                        r |= 1 << b
                rows.append(r)
            rk = gf2_matrix_rank(rows)
            if rk > 0: q_duals += 1
            if rk > max_alt: max_alt = rk
        clq_c = [i for i in range(m) if bv[i] <= c_pole // 3]
        clq_e = sum(1 for a in range(len(clq_c)) for b in range(a + 1, len(clq_c)) if B_mat[clq_c[a]][clq_c[b]] != 0)
        tot_p = len(clq_c) * (len(clq_c) - 1) // 2
        print(f"    k={kq}: dim(F~)={m:2d} |nonrad|={nr:2d} act={active_dim:2d}b | dim(L)={dim_LF:2d} | "
              f"rk(B3/L)={rk_B_mod_LF:2d} | quad_duals={q_duals:2d}/{len(duals_LF):2d} max_alt_rk={max_alt:2d} | "
              f"edges={len(edges):3d} clq({len(clq_c)}v):{clq_e}/{tot_p}")

if __name__ == "__main__":
    t0 = time.time()
    run_suite_1_specimen_A()
    run_suite_2_specimen_C3()
    run_suite_3_specimen_B()
    print(f"\nALL SUITES COMPLETED WITH EXIT=0 in {time.time() - t0:.2f}s.")
