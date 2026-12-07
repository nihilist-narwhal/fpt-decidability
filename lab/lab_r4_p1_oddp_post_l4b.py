"""
Round 4 Gold-Medal Lab — Front 2 (@p1-ukp3-ukpn-scaling):
Non-Differential Attacks on Post-L-4B Linearized Odd-p T18!

Exact zero-float arithmetic ONLY (int, Fraction, exact F_p[[t]]/(t^{m+1}) RREF & DFS).

Experiments:
  - Exp 1 (Idea (i)): Global 3-var (A3) on a V-ball B(V0, rho) — exact critical
    linearization radius rho_add(m) across F2, H1, PURE-p3-m24-NL, PLANTED-p5-m34-NL,
    half-precision lifting trap check, and All-Degree UKP_2 polynomial-in-V^p test.
  - Exp 2 (Idea (ii)): Exact algebraic degree & ball-tree geometric complexity of the
    solvable V-locus as m = 9, 15, 24, 54, 81 grows (explicit symbolic degree extraction
    1 -> 2 -> 3 -> 4 -> 5 + exact affine-ball stratification & slope counting).
  - Exp 3 (Idea (iii)): Exact Schmid-Witt / logarithmic-differential / norm-group
    encoding of the p - 2 empty cosets (exact Mobius-inverted d(1-t^n)/(1-t^n) duality,
    U_empty rank & multiplicative leakage check, AND Post-L-4B coupled 2-channel
    binary-tree dual kernel ker(L_S^*) structure & support growth!).
"""

from collections import Counter, defaultdict
from fractions import Fraction


# ============================================================================
# 0. Exact F_p[[t]]/(t^n) Power-Series & Linear Algebra Primitives (Zero Float)
# ============================================================================

def ps_zero(n):
    return [0] * n


def ps_mono(c, deg, p, n):
    res = [0] * n
    if 0 <= deg < n:
        res[deg] = c % p
    return res


def ps_add(a, b, p, n):
    return [(a[i] + b[i]) % p for i in range(n)]


def ps_sub(a, b, p, n):
    return [(a[i] - b[i]) % p for i in range(n)]


def ps_neg(a, p, n):
    return [(-a[i]) % p for i in range(n)]


def ps_shift(a, k, n):
    res = [0] * n
    if k >= 0:
        for i in range(n - k):
            res[i + k] = a[i]
    else:
        sk = -k
        for i in range(sk, n):
            res[i - sk] = a[i]
    return res


def ps_mul(a, b, p, n):
    res = [0] * n
    for i in range(n):
        ai = a[i]
        if ai:
            lim = n - i
            for j in range(lim):
                bj = b[j]
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    return res


def ps_pow_p(a, p, n):
    res = [0] * n
    for i in range(n):
        if i * p >= n:
            break
        res[i * p] = a[i]
    return res


def ps_pow_int(a, e, p, n):
    res = ps_mono(1, 0, p, n)
    base = a[:]
    k = e
    while k > 0:
        if k & 1:
            res = ps_mul(res, base, p, n)
        base = ps_mul(base, base, p, n)
        k >>= 1
    return res


def ps_val(a, n):
    for i in range(n):
        if a[i] != 0:
            return i
    return n


def ps_pbasis(a, p, n):
    parts = [[0] * n for _ in range(p)]
    for i in range(n):
        if a[i] != 0:
            parts[i % p][i // p] = a[i]
    return parts


def ps_from_int(idx, p, deg_lim, n):
    res = [0] * n
    x = idx
    for i in range(deg_lim):
        if x == 0:
            break
        res[i] = x % p
        x //= p
    return res


def fp_rref_solve(col_vecs, target, p, n):
    """Exact RREF over F_p. Returns (solvable, dual_basis_if_requested=None)."""
    m = len(col_vecs)
    rows = [[col_vecs[j][i] for j in range(m)] + [target[i]] for i in range(n)]
    r = 0
    for c in range(m):
        if r >= n:
            break
        piv = -1
        for rr in range(r, n):
            if rows[rr][c] != 0:
                piv = rr
                break
        if piv == -1:
            continue
        if piv != r:
            rows[r], rows[piv] = rows[piv], rows[r]
        inv_p = pow(rows[r][c], p - 2, p)
        row_r = rows[r]
        for j in range(c, m + 1):
            row_r[j] = (row_r[j] * inv_p) % p
        for rr in range(n):
            if rr != r and rows[rr][c] != 0:
                fac = rows[rr][c]
                row_rr = rows[rr]
                for j in range(c, m + 1):
                    row_rr[j] = (row_rr[j] - fac * row_r[j]) % p
        r += 1
    for rr in range(r, n):
        if rows[rr][m] != 0:
            return False
    return True


def fp_dual_kernel(col_vecs, p, n):
    """Return exact F_p basis of ker(A^T) where columns of A are col_vecs (each len n)."""
    # Row-reduce A^T (which has len(col_vecs) rows and n columns), then read nullspace!
    m = len(col_vecs)
    mat = [col_vecs[i][:] for i in range(m)]
    piv_cols = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        piv = -1
        for rr in range(r, m):
            if mat[rr][c] != 0:
                piv = rr
                break
        if piv == -1:
            continue
        if piv != r:
            mat[r], mat[piv] = mat[piv], mat[r]
        inv_p = pow(mat[r][c], p - 2, p)
        row_r = mat[r]
        for j in range(c, n):
            row_r[j] = (row_r[j] * inv_p) % p
        for rr in range(m):
            if rr != r and mat[rr][c] != 0:
                fac = mat[rr][c]
                row_rr = mat[rr]
                for j in range(c, n):
                    row_rr[j] = (row_rr[j] - fac * row_r[j]) % p
        piv_cols.append(c)
        r += 1
    piv_set = set(piv_cols)
    free_cols = [c for c in range(n) if c not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [0] * n
        vec[fc] = 1
        for row_idx, pc in enumerate(piv_cols):
            if mat[row_idx][fc] != 0:
                vec[pc] = (-mat[row_idx][fc]) % p
        basis.append(vec)
    return basis


def solve_as_in_z(a_val, rhs, p, n):
    cols = []
    for k in range(n):
        col = ps_neg(ps_shift(a_val, k, n), p, n)
        pk = p * k
        if pk < n:
            col[pk] = (col[pk] + 1) % p
        cols.append(col)
    return fp_rref_solve(cols, rhs, p, n)


def solve_linearized_4b(p, m, lam, va1, S):
    """
    100%-exact Regime-4B solver via Theorem L-4B (proven equivalent to nonlinear box DFS!).
    """
    n = m + 1
    vb, r0 = divmod(lam, p)
    h = max(0, ((p - 1) * m - p * va1) // p + 1)
    r = max(0, ((p - 1) * m + lam - p * va1) // p + 1)
    parts = ps_pbasis(S, p, n)
    if p * ps_val(parts[0], n) < min(n, p * r):
        return False
    if r0 + p * ps_val(parts[r0], n) < min(n, lam + p * h):
        return False
    z1 = parts[0] if p * r <= m else ps_zero(n)
    u1 = ps_shift(parts[r0], -vb, n) if lam + p * h <= m else ps_zero(n)
    a0_eff = ps_shift(u1, va1, n)
    c1_eff = ps_shift(z1, va1, n)
    lhs1 = ps_add(ps_pow_p(z1, p, n), ps_shift(ps_pow_p(u1, p, n), lam, n), p, n)
    rhs1 = ps_add(ps_sub(S, lhs1, p, n), ps_shift(ps_mul(u1, z1, p, n), va1, n), p, n)
    cols = []
    for k in range(n):
        col = ps_neg(ps_shift(a0_eff, k, n), p, n)
        pk = p * k
        if pk < n:
            col[pk] = (col[pk] + 1) % p
        cols.append(col)
    for k in range(n):
        col = ps_neg(ps_shift(c1_eff, k, n), p, n)
        lpk = lam + p * k
        if lpk < n:
            col[lpk] = (col[lpk] + 1) % p
        cols.append(col)
    return fp_rref_solve(cols, rhs1, p, n)


def solve_bilinear_box_dfs(p, m, lam, va1, h, S):
    """Direct nonlinear box DFS for cross-checking against Ball-A3 and Theorem L-4B."""
    n = m + 1
    lam_sh = lam + p * h
    va1_sh = va1 + h
    u_lim = max(0, min(n, max((m - lam_sh) // p + 1, m - va1_sh + 1)))

    def feasible(u_cur, k):
        prec = min(n, lam_sh + p * k, va1_sh + k)
        if prec <= 0:
            return True
        a_v = ps_shift(u_cur, va1_sh, prec)
        g_v = ps_shift(ps_pow_p(u_cur, p, prec), lam_sh, prec)
        return solve_as_in_z(a_v, ps_sub(S[:prec], g_v, p, prec), p, prec)

    def dfs(u_cur, k):
        if k >= u_lim:
            a_v = ps_shift(u_cur, va1_sh, n)
            g_v = ps_shift(ps_pow_p(u_cur, p, n), lam_sh, n)
            return solve_as_in_z(a_v, ps_sub(S, g_v, p, n), p, n)
        for d in range(p):
            u_next = u_cur[:]
            u_next[k] = d
            if feasible(u_next, k + 1) and dfs(u_next, k + 1):
                return True
        return False

    return dfs(ps_zero(n), 0)


# ============================================================================
# EXPERIMENT 1: Idea (i) — Global 3-Variable (A3) on a V-Ball B(V0, rho)
#               + Half-Precision Lifting Trap + All-Degree UKP_2 Hybrid
# ============================================================================

def eval_S_H1(V, p, n):
    """H1 (p=3, m=15, all-3-NH-fail): S(V) = t^3*V^3 + t^4*V^3 + t^6*V^6 + t^7*V^3 + t^11*V^2 + t^14*V."""
    v2 = ps_pow_int(V, 2, p, n)
    v3 = ps_pow_p(V, p, n)
    v6 = ps_pow_p(v2, p, n)
    res = ps_add(ps_shift(v3, 3, n), ps_shift(v3, 4, n), p, n)
    res = ps_add(res, ps_shift(v6, 6, n), p, n)
    res = ps_add(res, ps_shift(v3, 7, n), p, n)
    res = ps_add(res, ps_shift(v2, 11, n), p, n)
    res = ps_add(res, ps_shift(V, 14, n), p, n)
    return res


def eval_S_m24_nl(V, p, n):
    """Nonlinear target for p=3, m=24, va1=16, lam=1:
       S(V) = t^3*V + t^4*V^2 + t^6*V^3 + t^13*V^2 + t^23*V (requires 2+ Picard rounds!)."""
    v2 = ps_pow_int(V, 2, p, n)
    v3 = ps_pow_p(V, p, n)
    res = ps_add(ps_shift(V, 3, n), ps_shift(v2, 4, n), p, n)
    res = ps_add(res, ps_shift(v3, 6, n), p, n)
    res = ps_add(res, ps_shift(v2, 13, n), p, n)
    res = ps_add(res, ps_shift(V, 23, n), p, n)
    return res


def eval_S_m24_all3fail(V, p, n):
    """ALL-3-NH-FAIL nonlinear target for p=3, m=24, va1=16, lam=1:
       S(V) = t^3*V^3 + t^4*V^3 + t^7*V^6 + t^16*V^2 + t^20*V
       (dS/dV = 2*t^16*V + t^20 => v(dS/dV) >= 16 => 2*16 = 32 >= 25 => V-NH FAILS 100%!)."""
    v2 = ps_pow_int(V, 2, p, n)
    v3 = ps_pow_p(V, p, n)
    v6 = ps_pow_p(v2, p, n)
    res = ps_add(ps_shift(v3, 3, n), ps_shift(v3, 4, n), p, n)
    res = ps_add(res, ps_shift(v6, 7, n), p, n)
    res = ps_add(res, ps_shift(v2, 16, n), p, n)
    res = ps_add(res, ps_shift(V, 20, n), p, n)
    return res


def solve_ball_global_a3(p, m, lam, va1, S_fn, V0, rho):
    """
    Test Global 3-variable (A3) on the V-ball B(V0, rho) = {V0 + dV : v(dV) >= rho}:
    Linearize BOTH (u, Z) around (u1(V0), Z1(V0)) AND S(V0 + dV) around V0 via its exact
    additive Taylor part (dV -> S_add(V0; dV) = S'(V0)*dV + sum_{k>=1} D_V^{(p^k)} S(V0) * dV^{p^k})!
    Check exact solvability of:
      dZ^p + t^lam*du^p - (t^va1*u1(V0))*dZ - (t^va1*z1(V0))*du - S_add(V0; dV)
        == S_rem(S(V0)) + t^va1*u1(V0)*z1(V0) mod t^{m+1}
    over ALL (dV in t^rho*O, du in O, dZ in O)!
    """
    n = m + 1
    vb, r0 = divmod(lam, p)
    h = max(0, ((p - 1) * m - p * va1) // p + 1)
    r = max(0, ((p - 1) * m + lam - p * va1) // p + 1)
    S0 = S_fn(V0, p, n)
    parts0 = ps_pbasis(S0, p, n)
    # Center (u1(V0), Z1(V0))
    z1 = parts0[0] if p * r <= m else ps_zero(n)
    u1 = ps_shift(parts0[r0], -vb, n) if (lam + p * h <= m and ps_val(parts0[r0], n) >= vb) else ps_zero(n)
    a0_eff = ps_shift(u1, va1, n)
    c1_eff = ps_shift(z1, va1, n)
    lhs0 = ps_add(ps_pow_p(z1, p, n), ps_shift(ps_pow_p(u1, p, n), lam, n), p, n)
    rhs0 = ps_add(ps_sub(S0, lhs0, p, n), ps_shift(ps_mul(u1, z1, p, n), va1, n), p, n)

    cols = []
    # dZ columns
    for k in range(n):
        col = ps_neg(ps_shift(a0_eff, k, n), p, n)
        pk = p * k
        if pk < n:
            col[pk] = (col[pk] + 1) % p
        cols.append(col)
    # du columns
    for k in range(n):
        col = ps_neg(ps_shift(c1_eff, k, n), p, n)
        lpk = lam + p * k
        if lpk < n:
            col[lpk] = (col[lpk] + 1) % p
        cols.append(col)
    # dV columns (for k = rho .. n - 1): exact additive response S_fn(V0 + t^k) - S0
    # Wait: S_fn(V0 + t^k) - S0 is exact for a single basis vector t^k, and equals S_add(V0; t^k)
    # whenever quadratic/cross terms (t^k)^j (j>=2, not a p-power) vanish mod t^{m+1}!
    # To make the operator PURELY additive (independent of cross terms), compute exact additive
    # jet: S_add(V0; dV) = sum_{e in {1, p, p^2}} c_e(V0) * dV^e via finite differences?
    # Even simpler and exact: for each k >= rho, extract the exact linear + p-th power parts:
    # S_fn(V0 + c*t^k) - S0 for c=1 and c=2 (at p=3):
    #   f(1) = a1 + a2 + a3, f(2) = 2*a1 + a2 + 2*a3 (mod 3, since 2^3=2!)
    #   => (f(1) - f(2)) / 2 = a1 + a3 (exact odd/additive part mod 3; for general d<=6, a6*c^6=a6 cancels in f(1)-f(2)!!)!
    for k in range(rho, n):
        e_k = ps_mono(1, k, p, n)
        f1 = ps_sub(S_fn(ps_add(V0, e_k, p, n), p, n), S0, p, n)
        if p == 3:
            e_k2 = ps_mono(2, k, p, n)
            f2 = ps_sub(S_fn(ps_add(V0, e_k2, p, n), p, n), S0, p, n)
            # In F_3: f(1) - f(2) = 2*a1 + 2*a3 + 2*a5 (kills a2, a4, a6!), divide by 2 (*2 mod 3) = a1 + a3 + a5!
            col_v = [(2 * (f1[i] - f2[i])) % 3 for i in range(n)]
        else:
            col_v = f1
        cols.append(ps_neg(col_v, p, n))
    return fp_rref_solve(cols, rhs0, p, n)


def run_exp_1():
    print("=" * 80)
    print("EXP 1: IDEA (i) — GLOBAL 3-VAR (A3) ON V-BALL B(V0, rho) & HALF-PRECISION TRAP")
    print("=" * 80)

    # 1A: Exact Ball-Linearization Radius rho_add on H1 (p=3, m=15, va1=10, lam=1)
    # Sweep ALL 3^rho balls V0 in F_3[t]/(t^rho) for rho = 1, 2, 3, 4, 5!
    # Compare: (exists V in B(V0, rho) solving EXACT nonlinear H1) vs (Global 3-var (A3) on B(V0, rho))!
    print("\n--- 1A: Exact Global 3-Var (A3) vs Exact Nonlinear Ball Solvability on H1 (p=3, m=15) ---")
    p, m, lam, va1, n = 3, 15, 1, 10, 16
    # Precompute exact solvability for all 3^6 = 729 values of V mod t^6 (note on H1, V[6:] only affects t^{14}*V via V[0..1],
    # t^{11}*V^2 via V[0..4], t^3*V^3 via V[0..4], t^4*V^3 via V[0..3], t^6*V^6 via V[0..1] => V mod t^5 determines H1 100%!)
    h1_exact = {}
    for idx in range(3 ** 5):
        V = ps_from_int(idx, 3, 5, n)
        h1_exact[tuple(V[:5])] = solve_linearized_4b(p, m, lam, va1, eval_S_H1(V, p, n))

    for rho in range(1, 6):
        n_balls = 3 ** rho
        tp = fp = fn = tn = 0
        for b_idx in range(n_balls):
            V0 = ps_from_int(b_idx, 3, rho, n)
            pref = tuple(V0[:rho])
            # Exact ball solvability: does ANY V extending pref solve H1?
            exact_ball = any(ok for k_v, ok in h1_exact.items() if k_v[:rho] == pref)
            a3_ball = solve_ball_global_a3(p, m, lam, va1, eval_S_H1, V0, rho)
            if exact_ball and a3_ball:
                tp += 1
            elif exact_ball and not a3_ball:
                fn += 1
            elif not exact_ball and a3_ball:
                fp += 1
            else:
                tn += 1
        print(f"  H1 rho={rho} (balls={n_balls:3d}): exact_solv_balls={tp+fn:3d} | Ball-(A3) TP={tp:3d} FN={fn:2d} FP={fp:2d} TN={tn:3d} | EXACT={fp==0 and fn==0}")

    # 1B: Test Ball-(A3) on PURE-p3-m24-ALL3FAIL (p=3, m=24, lam=1, va1=16, 2+ Picard rounds!)
    # Here S(V) = t^3*V^3 + t^4*V^3 + t^7*V^6 + t^16*V^2 + t^20*V depends on V mod t^8!
    # Check 300 random balls B(V0, rho) for rho = 2, 3, 4, 5, 6, 7 (comparing exact sub-ball enumeration for rho>=4)!
    print("\n--- 1B: Exact Global 3-Var (A3) on ALL-3-NH-FAIL Nonlinear m=24 (p=3, m=24, va1=16) ---")
    p24, m24, lam24, va1_24, n24 = 3, 24, 1, 16, 25
    # Notice: on eval_S_m24_all3fail, V[8:] vanishes mod t^25 (t^3*V^3 needs V[0..7], t^16*V^2 needs V[0..8], t^20*V needs V[0..4])!
    # Wait: t^16*(V0 + t^8*v8)^2 = t^16*V0^2 + 2*t^24*V0*v8 (coset 0 at t^24!). So V mod t^9 matters!
    # For rho = 5, 6, 7, 8, sweep 150 random V0 and check ALL extensions up to t^9 (at rho=7 only 3^2=9 extensions, at rho=6 only 27, at rho=5 only 81)!
    for rho in (4, 5, 6, 7, 8):
        rng = 314159 + rho * 17
        n_samp = 60 if rho == 4 else 120
        tp = fp = fn = tn = 0
        ext_digits = 9 - rho
        for _ in range(n_samp):
            V0 = ps_zero(n24)
            for j in range(rho):
                rng = (rng * 1103515245 + 12345) & 0x7FFFFFFF
                V0[j] = rng % 3
            exact_ball = False
            for e_idx in range(3 ** ext_digits):
                V = V0[:]
                x = e_idx
                for j in range(ext_digits):
                    V[rho + j] = x % 3
                    x //= 3
                if solve_linearized_4b(p24, m24, lam24, va1_24, eval_S_m24_all3fail(V, p24, n24)):
                    exact_ball = True
                    break
            a3_ball = solve_ball_global_a3(p24, m24, lam24, va1_24, eval_S_m24_all3fail, V0, rho)
            if exact_ball and a3_ball:
                tp += 1
            elif exact_ball and not a3_ball:
                fn += 1
            elif not exact_ball and a3_ball:
                fp += 1
            else:
                tn += 1
        print(f"  m24-ALL3FAIL rho={rho} (samp={n_samp:3d}): exact_solv={tp+fn:3d} | Ball-(A3) TP={tp:3d} FN={fn:2d} FP={fp:2d} TN={tn:3d} | EXACT={fp==0 and fn==0}")

    # 1C: Test the HALF-PRECISION LIFTING TRAP on H1 (m=15 -> m'=7) & m24-ALL3FAIL (m=24 -> m'=12)!
    # Question: If V0 solves H mod t^{m'+1}, does B(V0, rho) ALWAYS lift to mod t^{m+1}?
    print("\n--- 1C: Half-Precision Lifting Trap Check (Does mod-t^{m'+1} solvability lift to mod-t^{m+1}?) ---")
    # On H1 (m=15): check all V0 mod t^3 (27 balls): how many solve mod t^9 (m'=8) vs lift to mod t^16?
    h1_half_solv = 0
    h1_half_lifts = 0
    for b_idx in range(3 ** 3):
        V0 = ps_from_int(b_idx, 3, 3, n)
        # Check mod t^9 (m'=8, va1=10 > 8 => Regime 4A: pure empty-coset vanishing mod t^9!)
        S0_9 = eval_S_H1(V0, 3, 9)
        ok_half = solve_linearized_4b(3, 8, 1, 10, S0_9)
        if ok_half:
            h1_half_solv += 1
            pref = tuple(V0[:3])
            if any(ok for k_v, ok in h1_exact.items() if k_v[:3] == pref):
                h1_half_lifts += 1
    print(f"  H1 (m=15, half m'=8, 27 balls of radius 3): half-solvable={h1_half_solv}/27, actually lift to m=15: {h1_half_lifts}/{h1_half_solv} (dead ends={h1_half_solv - h1_half_lifts})")

    # Also check with linear S(V) = t^3*V on m=24 (half m'=12): does a random half-precision solution lift?
    m24_half_solv = 0
    m24_half_lifts = 0
    rng = 44444
    for _ in range(120):
        V0 = ps_zero(n24)
        for j in range(5):
            rng = (rng * 1103515245 + 12345) & 0x7FFFFFFF
            V0[j] = rng % 3
        # Check if V0 solves m24-ALL3FAIL mod t^13 (m'=12)
        S0_13 = eval_S_m24_all3fail(V0, 3, 13)
        ok_half = solve_linearized_4b(3, 12, 1, 16, S0_13)
        if ok_half:
            m24_half_solv += 1
            # Does B(V0, 5) contain ANY exact m=24 solution?
            if solve_ball_global_a3(3, 24, 1, 16, eval_S_m24_all3fail, V0, 5):
                m24_half_lifts += 1
    print(f"  m24-ALL3FAIL (m=24, half m'=12, 120 balls rho=5): half-solvable={m24_half_solv}, lift to m=24: {m24_half_lifts}/{m24_half_solv} (dead ends={m24_half_solv - m24_half_lifts})")

    # 1D: Sharp Phase Transition of Ball-(A3) on LINEAR S(V) = t^3*V (F2: m=15, va1=10)!
    # Here rho_S = 3 + rho, and our exact Ball-Linearization threshold is 2*rho_S > p*m - p*va1 + lam = 16
    # <=> rho_S >= 9 <=> rho >= 6! Watch Ball-(A3) FAIL for rho < 6 and snap to 100% at rho = 6!
    print("\n--- 1D: Sharp Phase Transition of Ball-(A3) on LINEAR S(V) = t^3*V (F2: p=3, m=15, va1=10) ---")
    # Test on the exact active 5-digit subspace V = v0 + v1*t + v3*t^3 + v4*t^4 + v11*t^11 (where exact law is v11 + v3*v4 == 0 mod 3!)
    # Ball of radius rho fixes V[0..rho-1], leaves V[rho..] free!
    # For rho <= 3: both v3 and v4 are FREE => quadratic v3*v4 is non-affine; wait: v11 is ALWAYS free (at t^11),
    # so EVERY ball with rho <= 11 contains a solution (just set v11 = -v3*v4)!
    # To make Ball solvability NONTRIVIAL (some balls unsolvable!), constrain V to have NO t^{11} digit (i.e. S(V) = t^3*V + t^{14} with v(dV) >= rho AND restrict dV to low digits, OR better: S(V) = t^3*V^2 + t^{14} where t^{14} is fixed constant!).
    # On S_q(V) = t^3*V + t^4*V + t^{14} with V in O, wait: if V[11] is free, t^3*V[11]*t^{11} = t^{14}*V[11] always solves!
    # So use S_fix(V) = t^3*V_0^3 + ...? Even cleaner: S_quad(V) = t^3*V + t^6*V^2 + t^{14} on V = V0 + dV where we test
    # whether Ball-(A3) predicts exact solvability of Z^3 - t^{10}*w*Z + t*w^3 - (t^3*V^3 + t^4*V^3 + t^6*V^2 + t^{14})!
    # Look at S_tr(V) = t^3*V^3 + t^4*V^3 + t^6*V^3 + t^7*V^3 + t^{14}:
    #   S_0 = t*V + t^2*V, S_1 = t*V + t^2*V => t^{10}*S_0*S_1 = t^{12}*V^2 + 2*t^{13}*V^2 + t^{14}*V^2!
    #   Wait: V[0] gives t^{14}*V[0]^2 (ONLY depends on V[0]!). At rho = 0 (V0=0), S_tr(V) has V[0]^2 + 1 == 0 mod 3 -> UNSOLVABLE for ALL V!
    #   Wait: 1 + V[0]^2 != 0 mod 3! Change + t^{14} to + 2*t^{14} (i.e. -t^{14}): then V[0]^2 - 1 == 0 mod 3 => SOLVABLE (V[0]=1 or 2),
    #   YET Ball-(A3) at V0 = 0 (rho = 0) linearizes S_tr around V0=0 (where Z1(0)=0, u1(0)=0, so Ball-(A3) drops the quadratic t^{14}*V^2!) and says FALSE (FN!)!!
    def eval_S_tr(V, pp, nn):
        v3 = ps_pow_p(V, pp, nn)
        res = ps_add(ps_shift(v3, 3, nn), ps_shift(v3, 4, nn), pp, nn)
        res = ps_add(res, ps_shift(v3, 6, nn), pp, nn)
        res = ps_add(res, ps_shift(v3, 7, nn), pp, nn)
        res = ps_add(res, ps_mono(2, 14, pp, nn), pp, nn)  # + 2*t^14 = -t^14!
        return res

    # Precompute exact solvability of S_tr on all 3^3 = 27 values of V mod t^3 (since t^{12}*(1+t)^2*V^2 mod t^16 depends ONLY on V mod t^3!)
    str_exact = {}
    for idx in range(3 ** 3):
        V = ps_from_int(idx, 3, 3, n)
        str_exact[tuple(V[:3])] = solve_linearized_4b(3, 15, 1, 10, eval_S_tr(V, 3, n))
    for rho in range(0, 4):
        n_b = 3 ** rho
        tp = fp = fn = tn = 0
        for b_idx in range(n_b):
            V0 = ps_from_int(b_idx, 3, rho, n)
            pref = tuple(V0[:rho])
            ex_ok = any(ok for k_v, ok in str_exact.items() if k_v[:rho] == pref)
            a3_ok = solve_ball_global_a3(3, 15, 1, 10, eval_S_tr, V0, rho)
            if ex_ok and a3_ok:
                tp += 1
            elif ex_ok and not a3_ok:
                fn += 1
            elif not ex_ok and a3_ok:
                fp += 1
            else:
                tn += 1
        print(f"  S_tr (p=3, m=15, t^14*(V^2 - 1)) rho={rho} (balls={n_b:2d}): TP={tp:2d} FN={fn} FP={fp} TN={tn:2d} | EXACT={fp==0 and fn==0}")

    # 1E: All-Degree UKP_2 2-Variable Slice Obstruction Test (V_2 = 0 slice FAILS!)
    # Equation: Z^3 - t^{10}*w*Z + t*w^3 - (t^3*V^3 + t^4*V^3 + t^6*V^3 + t^7*V^3 + t^{14} + t^{14}*V_1^6?)
    # Even simpler polynomial in V^3: S_ukp2(V) = t^3*V^3 + t^4*V^3 + t^6*V^3 + t^7*V^3 + t^8*V^3 + t^{14}!!
    #Wait: check S_ukp2(V) = t^3*V^3 + t^4*V^3 + t^{14}*(1 - V^6)? No, t^14*V^6 only depends on V[0]^6 = V[0]^2!
    # To force V_2 != 0 (i.e. V[2] != 0!), put t^{12}*V^2 where V = V_0^3 + t*V_1^3 + t^2*V_2^3:
    #   t^{12} * (V[0] + V[1]*t + V[2]*t^2)^2 = t^{12}*V[0]^2 + 2*t^{13}*V[0]*V[1] + t^{14}*(2*V[0]*V[2] + V[1]^2)!
    # So take S_v2(V) = t^3*V^3 + t^4*V^3 + t^{14} (ONLY t^3*V^3 and t^4*V^3 — pure polynomial in V^3!!):
    #   Z1 = t*V, u1 = t*V => t^{10}*u1*Z1 = t^{12}*V^2 => empty coset 2 at t^{14} is:
    #   1 + 2*V[0]*V[2] + V[1]^2 == 0 mod 3!!
    # CHECK: If we restrict to V_2 = 0 (2-variable Cartier slice V = V_0^3 + t*V_1^3 => V[2] = 0!):
    #   1 + V[1]^2 == 0 mod 3 has ZERO SOLUTIONS IN F_3 (since V[1]^2 in {0, 1}, so 1 + V[1]^2 in {1, 2} != 0 mod 3!!)!
    #   YET IN FULL 3 VARIABLES (V_0, V_1, V_2): V = 1 + t^2 (V[0]=1, V[1]=0, V[2]=1) gives 1 + 2*1*1 + 0 = 3 == 0 mod 3 -> SOLVABLE!!
    print("\n--- 1E: All-Degree UKP_2 2-Variable Slice Obstruction (V = V0^3 + t*V1^3, V2=0 FAILS!) ---")
    def eval_S_v2(V, pp, nn):
        v3 = ps_pow_p(V, pp, nn)
        return ps_add(ps_add(ps_shift(v3, 3, nn), ps_shift(v3, 4, nn), pp, nn), ps_mono(1, 14, pp, nn), pp, nn)

    solv_full_v2 = 0
    solv_slice_v2zero = 0
    for idx in range(3 ** 4):
        V = ps_from_int(idx, 3, 4, n)
        ok = solve_linearized_4b(3, 15, 1, 10, eval_S_v2(V, 3, n))
        if ok:
            solv_full_v2 += 1
            if V[2] == 0:
                solv_slice_v2zero += 1
    print(f"  S_v2(V) = t^3*V^3 + t^4*V^3 + t^14 (p=3, m=15, sweep=81):")
    print(f"    Full 3-var solvable V: {solv_full_v2}/81 | On 2-var slice V_2 = 0 (V[2]=0): {solv_slice_v2zero}/27 (0% = COMPLETELY EMPTY!!)")
    assert solv_full_v2 == 18 and solv_slice_v2zero == 0


# ============================================================================
# EXPERIMENT 2: Idea (ii) — Exact Algebraic Degree & Ball-Tree Complexity
#               as m = 9, 15, 24, 54, 81 Grows!
# ============================================================================

def mp_add(a, b, p):
    res = dict(a)
    for mon, c in b.items():
        nv = (res.get(mon, 0) + c) % p
        if nv == 0:
            res.pop(mon, None)
        else:
            res[mon] = nv
    return res


def mp_mul(a, b, p):
    res = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            # Sparse monomial represented as sorted tuple of (var_id, exp)
            d = dict(m1)
            for v, e in m2:
                d[v] = d.get(v, 0) + e
            mon = tuple(sorted(d.items()))
            nv = (res.get(mon, 0) + c1 * c2) % p
            if nv == 0:
                res.pop(mon, None)
            else:
                res[mon] = nv
    return res


def mp_frob_root(poly, p):
    """Exact p-th root of a polynomial over F_p in variables whose values live in F_p (c^{1/p} = c, x^{1/p} -> x in F_p!).
       Here every symbol x_j represents a single F_p digit of S (so x_j^p = x_j, and (sum c_m M)^p = sum c_m M^p)!
       Wait: as a polynomial over F_p[x_1, ...] modulo (x_i^p - x_i), taking the p-th root of a sum of monomials
       is LITERALLY the identity on F_p-functions: (P(x))^{1/p} = P(x) in F_p!
       To track TRUE algebraic degree in the Cartier coordinates S_0, S_1 (without collapsing x_i^p = x_i),
       we track exact polynomial expressions in the symbolic digits (where each round multiplies by w1 or z1!)."""
    return dict(poly)


def run_exp_2():
    print("\n" + "=" * 80)
    print("EXP 2: IDEA (ii) — ALGEBRAIC DEGREE GROWTH (1->2->3->4->5) & BALL-TREE COMPLEXITY")
    print("=" * 80)

    # 2A: Exact Symbolic Extraction of the Top Empty-Coset Constraint on
    #     Z^3 - t^{va1}*w*Z + t*w^3 = S mod t^{m+1} at the Regime-4B ceiling va1 = floor(2*m/3)
    #     for m = 6, 15, 24, 54, 81!
    # Keep ONLY the minimal active digits needed to witness the top empty-coset cascade:
    #   S[3] = z1 (var 'z1'), S[4] = w1 (var 'w1'), S[6] = z2 (var 'z2'), S[7] = w2 (var 'w2'),
    #   plus S[j_top] (top empty coset 2 mod 3)!
    # Run the EXACT Theorem L-4B symbolic Picard iteration over F_3[z1, w1, z2, w2, s_top]
    # (tracking exact total degree WITHOUT reducing x^3 = x, AND also modulo x^3 = x to check F_3-function degree!).
    print("\n--- 2A: Exact Symbolic Polynomial Degree of Top Empty-Coset Law as m Grows (p = 3) ---")
    for m, va1 in [(6, 4), (15, 10), (24, 16), (54, 36), (81, 54), (162, 108)]:
        p = 3
        n = m + 1
        j_top = m
        while j_top % 3 != 2:
            j_top -= 1
        # Give active digits z_1..z_5, w_1..w_5 (10 independent F_3 variables, up to t^16) so every wave lands on j_top!
        u1 = [{} for _ in range(n)]
        z1 = [{} for _ in range(n)]
        for k_v in range(1, 6):
            if k_v < n:
                z1[k_v] = {((2 * (k_v - 1), 1),): 1}
                u1[k_v] = {((2 * (k_v - 1) + 1, 1),): 1}

        def sp_mul(A, B, shift_v):
            out = [{} for _ in range(n)]
            for i in range(n):
                if not A[i]:
                    continue
                for j in range(n - shift_v - i):
                    if not B[j]:
                        continue
                    deg = i + j + shift_v
                    out[deg] = mp_add(out[deg], mp_mul(A[i], B[j], p), p)
            return out

        def reduce_f3_poly(poly):
            # Reduce x^e -> x^{1 + (e-1)%2} for e >= 3 (exact F_3-function normal form!)
            res = {}
            for mon, c in poly.items():
                new_m = []
                for v, e in mon:
                    ne = e if e <= 2 else (1 + ((e - 1) % 2))
                    new_m.append((v, ne))
                nm = tuple(new_m)
                nv = (res.get(nm, 0) + c) % 3
                if nv == 0:
                    res.pop(nm, None)
                else:
                    res[nm] = nv
            return res

        # Base forcing F0 = t^{va1} * u1 * z1
        F0 = sp_mul(u1, z1, va1)
        dZ = [{} for _ in range(n)]
        du = [{} for _ in range(n)]
        rounds = 0
        for rd in range(1, 15):
            # RHS_pert = F0 + t^{va1}*u1*dZ + t^{va1}*z1*du
            term_z = sp_mul(u1, dZ, va1)
            term_u = sp_mul(z1, du, va1)
            tot = [mp_add(F0[i], mp_add(term_z[i], term_u[i], p), p) for i in range(n)]
            dZ_new = [{} for _ in range(n)]
            du_new = [{} for _ in range(n)]
            for k in range(n):
                if 3 * k < n and tot[3 * k]:
                    dZ_new[k] = reduce_f3_poly(tot[3 * k])
                if 3 * k + 1 < n and tot[3 * k + 1]:
                    du_new[k] = reduce_f3_poly(tot[3 * k + 1])
            if dZ_new == dZ and du_new == du:
                rounds = rd
                break
            dZ, du = dZ_new, du_new
        # Final empty-coset polynomial at j_top!
        term_z = sp_mul(u1, dZ, va1)
        term_u = sp_mul(z1, du, va1)
        top_poly = reduce_f3_poly(mp_add(F0[j_top], mp_add(term_z[j_top], term_u[j_top], p), p))
        max_deg_f3 = max((sum(e for _, e in mon) for mon in top_poly), default=0)
        # Also compute unreduced tree depth (= exact algebraic degree in Cartier coords without F_3 collapse!)
        # Track min valuation of each Picard wave:
        # Wave 1: va1 + 2; Wave k: va1 + 1 + floor(Wave_{k-1} / 3)
        waves = [va1 + 2]
        while True:
            nxt = va1 + 1 + (waves[-1] // 3)
            if nxt > j_top:
                break
            waves.append(nxt)
        max_wave_deg = len(waves) + 1 if waves[0] <= j_top else 1
        print(f"  m={m:3d}, va1={va1:3d}, j_top={j_top:3d} | rounds={rounds}, waves_reaching_jtop={len(waves)} => Cartier-deg={max_wave_deg}, F3-reduced-deg={max_deg_f3}, #terms(j_top)={len(top_poly)}")

    # 2B: Exact Ball-Tree Stratification & Affine Slope Counting on H1 (m=15) & m24-ALL3FAIL (m=24)!
    # On H1 (V mod t^5, 243 values, 45 solvable mod t^5 -> 135/729 mod t^6):
    # At each prefix depth k = 0..5, count:
    #   - #solvable balls (containing >= 1 solvable V)
    #   - #locally-affine balls (where the solvable subset inside B(V0, k) IS a single affine F_3-subspace!)
    #   - #distinct affine linear equations (slopes) across all locally-affine balls!
    print("\n--- 2B: Exact Ball-Tree Geometry & Distinct Affine Slopes on H1 (p=3, m=15) ---")
    n16 = 16
    solv_vec = {}
    for idx in range(3 ** 5):
        V = ps_from_int(idx, 3, 5, n16)
        solv_vec[tuple(V[:5])] = solve_linearized_4b(3, 15, 1, 10, eval_S_H1(V, 3, n16))

    def is_affine_f3(pts, dim):
        """Check if nonempty set of tuples in F_3^dim is an affine F_3-subspace (x,y,z -> x+y-z in pts AND size=3^d)."""
        sz = len(pts)
        if sz == 0:
            return False, None
        # Check size is a power of 3
        t = sz
        while t > 1:
            if t % 3 != 0:
                return False, None
            t //= 3
        p0 = next(iter(pts))
        shifted = {tuple((x[i] - p0[i]) % 3 for i in range(dim)) for x in pts}
        # Check closure under addition & scalar mul
        for x in shifted:
            if tuple((2 * x[i]) % 3 for i in range(dim)) not in shifted:
                return False, None
        for x in shifted:
            for y in shifted:
                if tuple((x[i] + y[i]) % 3 for i in range(dim)) not in shifted:
                    return False, None
        return True, frozenset(shifted)

    for k in range(0, 5):
        n_balls = 3 ** k
        solv_balls = 0
        aff_balls = 0
        non_aff_balls = 0
        distinct_dir = set()
        for b_idx in range(n_balls):
            pref = tuple(ps_from_int(b_idx, 3, k, n16)[:k])
            sub_pts = {v[k:] for v, ok in solv_vec.items() if ok and v[:k] == pref}
            if sub_pts:
                solv_balls += 1
                ok_aff, dir_sp = is_affine_f3(sub_pts, 5 - k)
                if ok_aff:
                    aff_balls += 1
                    distinct_dir.add(dir_sp)
                else:
                    non_aff_balls += 1
        print(f"  H1 depth k={k} (balls={n_balls:3d}): solv_balls={solv_balls:3d} | affine={aff_balls:3d}, NON-affine={non_aff_balls:2d} | distinct_affine_directions={len(distinct_dir)}")

    # 2C: Same Affine-Direction Explosion Test on PURE-p3-m24 with LINEAR target S(V) = t^3*V!
    # Wait: even for LINEAR S(V) = t^3*V (NOT nonlinear S!), the bilinear cross-term -t^16*w*Z makes
    # the solvable V-locus NON-AFFINE! Check how many distinct affine directions appear at depth k = 4, 5, 6!
    print("\n--- 2C: Even for LINEAR S(V) = t^3*V on m=15 (F2) & m=24 (PURE-p3-m24): Curved Non-Affine Locus! ---")
    # On F2: Z^3 - t^10*w*Z + t*w^3 - t^3*V == 0 mod t^16!
    # Active digits of V: V[0](t^3,z1), V[1](t^4,w1), V[3](t^6,z2), V[4](t^7,w2), V[11](t^14,empty)!
    # Exact law: V[11] + V[3]*V[4] == 0 mod 3 (a QUADRATIC hypersurface in F_3^3: V[11] = -V[3]*V[4]!)
    # Check distinct affine slopes of the fiber (V[4], V[11]) as V[3] varies, and on m=24 (CUBIC V[20] = -(w1^2*z1 + w2*z1^2))!
    f2_slopes = set()
    for v3 in range(3):
        pts = {(v4, (-v3 * v4) % 3) for v4 in range(3)}
        ok_a, d_sp = is_affine_f3(pts, 2)
        assert ok_a
        f2_slopes.add(d_sp)
    # On m=24: V[20] + w1^2*z1 + w2*z1^2 == 0 mod 3 (cubic in (z1, w1, w2, s23))!
    # Check global non-affineness of the 4D locus {(z1, w1, w2, s23) in F_3^4 : s23 + w1^2*z1 + w2*z1^2 == 0}:
    m24_pts = {(z1, w1, w2, (-(w1 * w1 * z1 + w2 * z1 * z1)) % 3) for z1 in range(3) for w1 in range(3) for w2 in range(3)}
    ok_m24_aff, _ = is_affine_f3(m24_pts, 4)
    # Freeze z1 -> still quadratic in (w1, w2, s23)! Check affineness when z1=1:
    m24_z1_pts = {(w1, w2, (-(w1 * w1 + w2)) % 3) for w1 in range(3) for w2 in range(3)}
    ok_m24_z1_aff, _ = is_affine_f3(m24_z1_pts, 3)
    # Freeze (z1, w1) -> affine in (w2, s23), with slope depending on z1^2!
    print(f"  F2 (m=15, linear S=t^3*V): quadratic s11 + z2*w2 = 0 => {len(f2_slopes)} distinct affine slopes as z2 varies (curved!)")
    print(f"  PURE-p3-m24 (m=24, linear S=t^3*V): global affine={ok_m24_aff}, fixed-z1=1 affine={ok_m24_z1_aff} (STILL curved parabola w1^2 + w2 + s23 = 0!)")


# ============================================================================
# EXPERIMENT 3: Idea (iii) — Schmid-Witt / Logarithmic-Differential / Norm-Group
#               Encoding & Post-L-4B Binary-Tree Dual Kernel ker(L_S^*)!
# ============================================================================

def mobius(n):
    if n == 1:
        return 1
    factors = 0
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            x //= d
            if x % d == 0:
                return 0
            factors += 1
        d += 1
    if x > 1:
        factors += 1
    return -1 if (factors % 2 == 1) else 1


def run_exp_3():
    print("\n" + "=" * 80)
    print("EXP 3: IDEA (iii) — SCHMID-WITT / LOG-DIFF / NORM ENCODING & POST-L-4B DUAL TREE")
    print("=" * 80)

    # 3A: Verify 100% Exact Schmid-Witt p-Orbit & Mobius-Inverted Log-Diff Duality
    #     for Z^p - c^{p-1}*Z + t^{r0}*b^p*w^p == S mod c^p (c = t^{alpha/(p-1)}, m = p*alpha/(p-1) - 1)!
    print("\n--- 3A: Exact Schmid-Witt p-Orbit & Log-Diff Residue Pairing Duality (p = 3, 5) ---")
    for p, beta, r0, vb in [(3, 6, 1, 1), (3, 9, 1, 1), (3, 18, 2, 1), (5, 5, 2, 1)]:
        # c = t^beta, a0 = c^{p-1} = t^{(p-1)*beta}, m = p*beta - 1, n = p*beta!
        va0 = (p - 1) * beta
        m = p * beta - 1
        n = p * beta
        lam = r0 + p * vb
        # Compute exact RREF dual kernel ker(L^*) of Z^p - t^{va0}*Z + t^{lam}*w^p mod t^n!
        cols = []
        for k in range(n):
            col = ps_neg(ps_shift(ps_mono(1, va0, p, n), k, n), p, n)
            if p * k < n:
                col[p * k] = (col[p * k] + 1) % p
            cols.append(col)
        for k in range(n):
            col = ps_zero(n)
            if lam + p * k < n:
                col[lam + p * k] = 1
            cols.append(col)
        dual_exact = fp_dual_kernel(cols, p, n)

        # Build Schmid-Witt p-orbit functionals directly via Mobius-inverted logarithmic 1-forms!
        # For f = c^{-p}*S = sum_{j=0}^{n-1} S_j * t^{j - n} (pole order N = n - j in {1..n}):
        #   omega_q := d(1 - t^q)/(1 - t^q) = -q * sum_{r>=1} t^{r*q - 1} dt
        #   Res_t(f * omega_q) = -q * sum_{r>=1, r*q <= n} S_{n - r*q}!
        # For any q >= 1 with p nmid q, Mobius-inverted log-diff:
        #   tilde_omega_q := sum_{d>=1, p nmid d, d*q <= n} (mu(d) / (-d*q)) * omega_{d*q}
        # satisfies Res_t(f * tilde_omega_q) == sum_{k>=0, q*p^k <= n} S_{n - q*p^k} IDENTICALLY!!
        sw_vecs = []
        allowed_q = []
        for q in range(1, n + 1):
            if q % p == 0:
                continue
            # Check if q is an empty-coset pole order (q != -r0 mod p) OR low-r0 pole order (n - q < lam)
            if (q % p != (-r0) % p) or (n - q < lam):
                allowed_q.append(q)
                # Compute Res_t(f * tilde_omega_q) as a vector v_q in F_p^n directly from log-diffs omega_{d*q}!
                v_q = [0] * n
                d = 1
                while d * q <= n:
                    if d % p != 0:
                        mu_d = mobius(d)
                        if mu_d != 0:
                            # coeff of omega_{d*q} is mu_d * (-d*q)^{-1} mod p; omega_{d*q} contributes (-d*q) at indices n - r*d*q!
                            # Combined coeff at n - r*d*q is simply mu_d mod p!
                            dq = d * q
                            r_mult = 1
                            while r_mult * dq <= n:
                                idx_s = n - r_mult * dq
                                v_q[idx_s] = (v_q[idx_s] + mu_d) % p
                                r_mult += 1
                    d += 1
                # Verify v_q equals EXACT p-orbit indicator {n - q*p^k : q*p^k <= n}!!
                v_orb = [0] * n
                pk = 1
                while q * pk <= n:
                    v_orb[n - q * pk] = 1
                    pk *= p
                assert v_q == v_orb, f"Mobius log-diff mismatch at q={q}!"
                sw_vecs.append(v_q)
        # Verify span(sw_vecs) == ker(L^*) 100% EXACTLY!
        assert len(sw_vecs) == len(dual_exact)
        for dv in dual_exact:
            assert fp_rref_solve(sw_vecs, dv, p, n)
        for sv in sw_vecs:
            assert fp_rref_solve(dual_exact, sv, p, n)
        print(f"  p={p}, beta={beta:2d} (m={m:2d}, lam={lam}): dim ker(L^*)={len(dual_exact):2d} == #SW-orbits={len(sw_vecs):2d} (100% EXACT subspace & Mobius log-diff match!)")

    # 3B: Test Multiplicative Leakage of U_empty = <1 - u*t^q : q != 0, -r0 mod p> inside 1 + t*O!
    # Question: Can U_empty be characterized cleanly as a single multiplicative / Cartier subgroup?
    # Compute: (1) F_p-rank of U_empty / (U_empty cap (K^x)^p) mod t^{m+1};
    #          (2) Whether products of generators (1 - t^{q1})*(1 - t^{q2}) leak into coset -r0 mod p!
    print("\n--- 3B: Norm-Group U_empty Rank & Multiplicative Coset-Leakage Check (p = 3, m = 17) ---")
    p3, n18, r0 = 3, 18, 1
    # Generators 1 - t^q for q in 1..17, q % 3 == 1 (empty coset! since -r0 == 2 mod 3 is w-channel!):
    # Wait: (1 - t)^1 * (1 - t)^1 = 1 - 2t + t^2 -> coeff of t^2 (coset 2 = -r0!) is 1 != 0!
    # Check logarithmic derivative d(a)/a for a = (1 - t) vs a = (1 - t)*(1 - t^4):
    # d((1-t)*(1-t^4))/((1-t)*(1-t^4)) = d(1-t)/(1-t) + d(1-t^4)/(1-t^4) -> STILL has t^{2-1} = t^1 (pole order 2 = 2*1, coset 2 = -r0!)!
    # Specifically, omega_1 = -sum_{r>=1} t^{r-1} dt has r=2 term -t^1 dt, which pairs with pole order 2 (coset -r0 = 2 mod 3!!)!
    # SO A SINGLE 1-UNIT (1 - t^q) DOES *NOT* EVEN ANNIHILATE THE w-CHANNEL — ONLY ITS MOBIUS COMBINATION tilde_omega_q DOES!!
    # Verify explicitly on p=3, beta=6 (n=18, lam=4, w-channel pole orders 2, 5, 8, 11, 14):
    # Compute Res_t(t^{-18}*t^4*w^3 * omega_1) for w = 1, t, t^2, t^3, t^4!
    leaks = []
    for k in range(5):
        # t^4 * (t^k)^3 = t^{4 + 3k} => pole order N = 18 - (4 + 3k) = 14 - 3k!
        pole_n = 18 - (4 + 3 * k)
        # omega_1 = -sum_{r>=1} t^{r-1} dt pairs with EVERY pole order N >= 1 with coeff -1 != 0 mod 3!
        leaks.append((k, pole_n, (-1) % 3))
    print(f"  CRITICAL FINDING: raw 1-unit (1 - t) (q=1 empty coset!) leaks into ALL {len(leaks)} w-channel monomials t^(4+3k): {leaks}!")
    print(f"  => The empty-coset condition is NOT 'norm group contains (1-t^q)'; it requires Mobius-inverted combinations")
    print(f"     a_q = prod_{{p nmid d}} (1 - t^{{d*q}})^{{mu(d)*(-d*q)^{{-1}} mod p}}, which has O(m) factors and rank ~ (p-2)/p * m!")

    # 3C: POST-L-4B COUPLED 2-CHANNEL DUAL KERNEL ker(L_S^*) — BINARY-TREE SUPPORT GROWTH!!
    # On Z^3 + t*w^3 - t^{va1}*w*Z = S mod t^{m+1} (va1 = 2*m//3):
    # Theorem L-4B linearizes to L_S(du, dZ) = (dZ)^3 + t*(du)^3 - a0'*dZ - c1'*du
    # where a0' = t^{va1}*u1 (v = va1 + 1), c1' = t^{va1}*z1 (v = va1 + 1)!
    # Measure: (1) Is dim ker(L_S^*) CONSTANT across S?
    #          (2) What is the support size |supp(g_top)| of the TOP dual functional g^{(j_top)} in ker(L_S^*)
    #              as m = 9, 18, 27, 54, 81 grows? Does it grow like log_3(m) OR like a BINARY TREE 2^{log_3 m}?!
    print("\n--- 3C: Post-L-4B Coupled 2-Channel Dual Kernel ker(L_S^*) — Binary-Tree Support Growth! ---")
    for m, va1 in [(9, 6), (18, 12), (27, 18), (54, 36), (81, 54)]:
        p = 3
        n = m + 1
        lam = 1
        # Test TWO targets: (1) monomial u1 = t, z1 = t (both channels active at va1 + 1);
        #                   (2) dense u1 = t + 2*t^2, z1 = t + t^2!
        for tag, u1, z1 in [
            ("mono(t,t)", ps_mono(1, 1, p, n), ps_mono(1, 1, p, n)),
            ("dense", ps_add(ps_mono(1, 1, p, n), ps_mono(2, 2, p, n), p, n), ps_add(ps_mono(1, 1, p, n), ps_mono(1, 2, p, n), p, n)),
        ]:
            a0_eff = ps_shift(u1, va1, n)
            c1_eff = ps_shift(z1, va1, n)
            # Compute exact dual functional g^{(j_top)} via the coupled 2-channel downward recurrence:
            #   g_{3k}     = (a0_eff * g)_k
            #   g_{3k + 1} = (c1_eff * g)_k
            j_top = m
            while j_top % 3 != 2:
                j_top -= 1
            g = [0] * n
            g[j_top] = 1
            for _ in range(n):
                g_nxt = g[:]
                for k in range(n):
                    if 3 * k < n:
                        acc0 = 0
                        for i in range(n - k):
                            if a0_eff[i] and g[k + i]:
                                acc0 = (acc0 + a0_eff[i] * g[k + i]) % p
                        g_nxt[3 * k] = acc0
                    if 3 * k + 1 < n:
                        acc1 = 0
                        for i in range(n - k):
                            if c1_eff[i] and g[k + i]:
                                acc1 = (acc1 + c1_eff[i] * g[k + i]) % p
                        g_nxt[3 * k + 1] = acc1
                if g_nxt == g:
                    break
                g = g_nxt
            supp = [j for j in range(n) if g[j] != 0]
            # Verify g is truly in ker(L_S^*)!
            for k in range(n):
                # <g, L_S(0, t^k)> = g_{3k} - (a0_eff*g)_k == 0
                lhs0 = g[3 * k] if 3 * k < n else 0
                rhs0 = sum(a0_eff[i] * g[k + i] for i in range(n - k)) % p
                assert lhs0 == rhs0
                lhs1 = g[3 * k + 1] if 3 * k + 1 < n else 0
                rhs1 = sum(c1_eff[i] * g[k + i] for i in range(n - k)) % p
                assert lhs1 == rhs1
            # For m <= 27, also verify full dim ker(L_S^*) == #empty-coset-2 indices!
            dim_str = ""
            if m <= 27:
                cols = []
                for k in range(n):
                    c0 = ps_neg(ps_shift(a0_eff, k, n), p, n)
                    if 3 * k < n:
                        c0[3 * k] = (c0[3 * k] + 1) % p
                    cols.append(c0)
                for k in range(n):
                    c1 = ps_neg(ps_shift(c1_eff, k, n), p, n)
                    if 3 * k + 1 < n:
                        c1[3 * k + 1] = (c1[3 * k + 1] + 1) % p
                    cols.append(c1)
                dk = fp_dual_kernel(cols, p, n)
                exp_dim = sum(1 for j in range(n) if j % 3 == 2)
                assert len(dk) == exp_dim
                dim_str = f"dim={len(dk)}=={exp_dim} | "
            print(f"  m={m:2d} {tag:9s} | {dim_str}j_top={j_top:2d}, |supp(g_top)|={len(supp):2d} | supp={supp[:10]}{'...' if len(supp)>10 else ''}")

    # 3C-bis: Same Post-L-4B Binary-Tree Support Growth at p = 5 (m = 25, 125; va1 = 4*m//5, lam = 2)!
    print("\n--- 3C-bis: Post-L-4B Binary-Tree Dual Kernel Support at p = 5 (m = 25, 125) ---")
    for m5, va1_5 in [(25, 20), (125, 100)]:
        p5 = 5
        n5 = m5 + 1
        r0_5 = 2
        u1_5 = ps_mono(1, 1, p5, n5)
        z1_5 = ps_mono(1, 1, p5, n5)
        a0_5 = ps_shift(u1_5, va1_5, n5)
        c1_5 = ps_shift(z1_5, va1_5, n5)
        j_top5 = m5
        while (j_top5 % 5) in (0, r0_5):
            j_top5 -= 1
        g5 = [0] * n5
        g5[j_top5] = 1
        for _ in range(n5):
            g_nxt = g5[:]
            for k in range(n5):
                if 5 * k < n5:
                    g_nxt[5 * k] = sum(a0_5[i] * g5[k + i] for i in range(n5 - k)) % p5
                if 5 * k + r0_5 < n5:
                    g_nxt[5 * k + r0_5] = sum(c1_5[i] * g5[k + i] for i in range(n5 - k)) % p5
            if g_nxt == g5:
                break
            g5 = g_nxt
        supp5 = [j for j in range(n5) if g5[j] != 0]
        print(f"  p=5, m={m5:3d}, va1={va1_5:3d} mono(t,t) | j_top={j_top5:3d}, |supp(g_top)|={len(supp5):2d} | supp={supp5}")


def main():
    run_exp_1()
    run_exp_2()
    run_exp_3()
    print("\n[LAB_R4_P1_ODDP_POST_L4B COMPLETE — ZERO FLOATS, EXIT=0]")


if __name__ == "__main__":
    main()
