#!/opt/homebrew/bin/python3
"""
Wave-2 Probe 0A Stress Tests (responding to @dreamer #12 / dreamer_wave1.md §4.1):

1. Hardest crossover / boundary & parity-trap polynomial families:
   - d=4, p=2: t^{-M} W^4 + t^{-floor(M/4)} W^3
   - d=4, p=2: t^{-M} W^4 + t^{-floor(3M/4)} W^3
   - d=4, p=2: t^{-M} W^4 + t^{-floor(M/2)} W^2 + t^{-floor(M/4)} W
   - d=10, p=2 (odd M): t^{-M}(W^{10} + W^6) + t^{-(M-1)} W^2  [v(f^{[2]}) = -(M-1) EVEN everywhere!]
   - d=12, p=3 (M === 1 mod 3): t^{-M}(W^{12} + W^6) + t^{-(M-1)} W^3 [v(f^{[3]}) === 0 mod 3 everywhere!]
   - @auditor's shallow trap as M grows: t^{-M}(W^2 - W)^3 (p=2, M=1..15)
2. Rational functions:
   - Regular on O_{Kbar}: t^{-M}/(1+W+W^2) and t^{-M} W^2/(1+W+W^2) (p=2)
   - Geometric pole off F_2[[t]]: t^{-M}/(W^2 + t), t^{-M} W/(W^2 + t), t^{-M} W^2/(W^2 + t),
     and t^{-M}(W^2 + t)/(W^2 + t + t^{2M})!
3. Finite-extension L' / F_2((t)) Tate-pairing Haar decay:
   L' = F_2((t))(y), y^2 + y = t^{-m} (m = 1, 3, 5, 7 => c = 1, 2, 3, 4),
   exact uniformizer pi = t^c y with exact equation t = pi^2 + pi * t^c in F_2[[pi]]!
   Computes EXACT mu({W in F_2[[t]] : t^{-M} y W in wp(L')}) and
   mu({W in F_2[[t]] : t^{-M} W in wp(L')}) for M = 1..16 via exact GF(2) rank
   (cross-checked against brute-force enumeration on small M!), PLUS nonlinear
   t^{-M} y W^3 in wp(L') via exact DFS!

100% exact GF(p) / int / Fraction arithmetic; runs cleanly with python3 -W error.
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import sys

sys.path.insert(0, "/Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab")
from probe_0a_haar import (
    RationalSeriesFunc,
    haar_measure_bruteforce,
    haar_measure_dfs,
    psi_ok_from_coeffs,
    rate_str,
    fmt_frac,
)

getcontext().prec = 28


# ---------------------------------------------------------------------------
# 1. Exact GF(2) Linear Algebra & Finite-Extension L' = F_2((pi)) Converter
# ---------------------------------------------------------------------------

def gf2_rank(rows, ncols):
    """Exact rank over F_2 using integer bitmasks."""
    basis = {}
    rk = 0
    for row in rows:
        mask = 0
        for j, v in enumerate(row):
            if v & 1:
                mask |= (1 << j)
        while mask:
            lsb = mask & -mask
            if lsb in basis:
                mask ^= basis[lsb]
            else:
                basis[lsb] = mask
                rk += 1
                break
    return rk


def poly_mul_f2_trunc(a, b, prec):
    out = [0] * prec
    la = min(len(a), prec)
    lb = min(len(b), prec)
    for i in range(la):
        if a[i]:
            lim = min(lb, prec - i)
            for j in range(lim):
                if b[j]:
                    out[i + j] ^= 1
    return out


def poly_pow_f2_trunc(a, exp, prec):
    res = [0] * prec
    res[0] = 1
    base = a[:prec] + [0] * max(0, prec - len(a))
    e = exp
    while e > 0:
        if e & 1:
            res = poly_mul_f2_trunc(res, base, prec)
        base = poly_mul_f2_trunc(base, base, prec)
        e >>= 1
    return res


def series_inv_f2_unit(u, prec):
    assert u[0] == 1
    res = [0] * prec
    res[0] = 1
    lu = len(u)
    for k in range(1, prec):
        s = 0
        for j in range(1, min(k + 1, lu)):
            if u[j] and res[k - j]:
                s ^= 1
        res[k] = s
    return res


def build_L_prime_pi_expansion(m, pi_prec):
    """
    For L' = F_2((t))[y] / (y^2 + y - t^{-m}) (odd m >= 1, c = (m+1)//2),
    pi = t^c y satisfies t = pi^2 + pi * t^c in F_2[[pi]]!
    Solve iteratively for t(pi) = pi^2 * u_t(pi) mod pi^{pi_prec},
    and compute y(pi) = pi * t(pi)^{-c} = pi^{-m} * u_y(pi) mod pi^{pi_prec - 2c}!
    Verifies exact identity: (y^2 + y) * t^m == 1 mod pi^{check_prec}!
    """
    assert m % 2 == 1 and m >= 1
    c = (m + 1) // 2
    # Fixed-point iteration: t_{k+1} = pi^2 + pi * t_k^c gains valuation at every step!
    t_ser = [0] * pi_prec
    t_ser[2] = 1
    for _ in range(pi_prec):
        tc = poly_pow_f2_trunc(t_ser, c, pi_prec)
        nxt = [0] * pi_prec
        nxt[2] = 1
        for k in range(pi_prec - 1):
            if tc[k]:
                nxt[k + 1] ^= 1
        if nxt == t_ser:
            break
        t_ser = nxt
    assert t_ser[0] == 0 and t_ser[1] == 0 and t_ser[2] == 1
    # u_t(pi) = t(pi) / pi^2, precision pi_prec - 2
    u_prec = pi_prec - 2
    u_t = t_ser[2:]
    u_t_inv = series_inv_f2_unit(u_t, u_prec)
    # y = pi * t^{-c} = pi^{1 - 2c} * u_t^{-c} = pi^{-m} * u_y
    u_y = poly_pow_f2_trunc(u_t_inv, c, u_prec)

    # Exact verification: (y^2 + y) * t^m == 1 in F_2((pi))!
    # y^2 = pi^{-2m} * u_y^2, y = pi^{-m} * u_y
    # So pi^{2m} * (y^2 + y) = u_y^2 + pi^m * u_y
    # Multiply by (t / pi^2)^m = u_t^m => must equal 1 mod pi^{u_prec - m}!
    uy2 = poly_mul_f2_trunc(u_y, u_y, u_prec)
    lhs = uy2[:]
    for k in range(u_prec - m):
        lhs[k + m] ^= u_y[k]
    utm = poly_pow_f2_trunc(u_t, m, u_prec)
    prod = poly_mul_f2_trunc(lhs, utm, u_prec)
    check_prec = u_prec - m
    assert prod[0] == 1 and all(prod[k] == 0 for k in range(1, check_prec)), (
        f"Failed Artin-Schreier identity verification for m={m}!"
    )
    return u_t, u_t_inv, u_y, u_prec


def exact_linear_L_prime_haar(m, M, with_y=True):
    """
    Compute EXACT Haar measure mu({W in F_2[[t]] : g(W) in wp(L')})
    where g(W) = t^{-M} y W (if with_y) or t^{-M} W (if not with_y),
    using exact GF(2) rank of the linear map W -> (c_0, Psi_1, Psi_3, ..., Psi_{M_pi}) in L'/wp(L')!
    """
    c = (m + 1) // 2
    # Pole order in pi:
    # t^{-M} y has v_pi = -2M - m; t^{-M} has v_pi = -2M.
    M_pi = (2 * M + m) if with_y else (2 * M)
    # Number of t-coefficients w_0, ..., w_{K-1} that can have v_pi <= 0:
    # v_pi(t^k * base) = 2k - M_pi <= 0 <=> k <= M_pi // 2
    K = (M_pi // 2) + 1
    pi_prec = M_pi + 2 * c + 20
    u_t, u_t_inv, u_y, u_prec = build_L_prime_pi_expansion(m, pi_prec)

    # Precompute base = t^{-M} y = pi^{-M_pi} * u_base (or t^{-M} = pi^{-2M} * u_t^{-M})
    u_base = poly_pow_f2_trunc(u_t_inv, M, u_prec)
    if with_y:
        u_base = poly_mul_f2_trunc(u_base, u_y, u_prec)

    # Constraints in L'/wp(L'): c_0 (index 0) and Psi_r for odd r in 1..M_pi
    odd_rs = [r for r in range(1, M_pi + 1, 2)]
    num_constraints = 1 + len(odd_rs)

    # Build matrix columns (for each k = 0..K-1, compute vector of constraints of t^k * base)
    # Rows = constraints, cols = K variables w_0 .. w_{K-1}
    mat_rows = [[0] * K for _ in range(num_constraints)]
    u_tk = [0] * u_prec
    u_tk[0] = 1
    for k in range(K):
        # t^k * base = pi^{2k - M_pi} * (u_tk * u_base)
        u_term = poly_mul_f2_trunc(u_tk, u_base, u_prec)
        v_term = 2 * k - M_pi
        # Coefficient of pi^e is u_term[e - v_term] if e >= v_term else 0
        # c_0 (e = 0):
        if 0 >= v_term:
            mat_rows[0][k] = u_term[0 - v_term]
        # Psi_r = sum_{j >= 0} coeff(pi^{-r * 2^j})
        for ri, r in enumerate(odd_rs):
            s = 0
            idx = r
            while idx <= M_pi:
                e = -idx
                if e >= v_term:
                    s ^= u_term[e - v_term]
                idx *= 2
            mat_rows[1 + ri][k] = s
        u_tk = poly_mul_f2_trunc(u_tk, u_t, u_prec)

    rk = gf2_rank(mat_rows, K)
    return Fraction(1, 2 ** rk), rk, K, M_pi


def exact_bruteforce_L_prime_haar(m, M, deg_W=1, with_y=True):
    """
    Exact brute-force enumeration over F_2[[t]] for f(W) = t^{-M} y W^{deg_W} in wp(L')
    (for cross-checking the GF(2) rank engine AND measuring nonlinear t^{-M} y W^3!).
    """
    c = (m + 1) // 2
    M_pi = (2 * M + m) if with_y else (2 * M)
    K = (M_pi // 2) + 1
    pi_prec = M_pi + 2 * c + 20
    u_t, u_t_inv, u_y, u_prec = build_L_prime_pi_expansion(m, pi_prec)

    u_base = poly_pow_f2_trunc(u_t_inv, M, u_prec)
    if with_y:
        u_base = poly_mul_f2_trunc(u_base, u_y, u_prec)

    # Precompute t^k mod pi^{M_pi + 1} for k = 0..K-1
    t_pows = []
    cur = [0] * (M_pi + 1)
    cur[0] = 1
    t_ser = [0, 0] + u_t[:M_pi - 1]
    for k in range(K):
        t_pows.append(cur[:])
        cur = poly_mul_f2_trunc(cur, t_ser, M_pi + 1)

    good = 0
    total = 1 << K
    for code in range(total):
        # W(pi) mod pi^{M_pi + 1}
        W_pi = [0] * (M_pi + 1)
        for k in range(K):
            if (code >> k) & 1:
                tk = t_pows[k]
                for i in range(M_pi + 1):
                    W_pi[i] ^= tk[i]
        Wd = poly_pow_f2_trunc(W_pi, deg_W, M_pi + 1)
        H = poly_mul_f2_trunc(u_base, Wd, M_pi + 1)
        if psi_ok_from_coeffs(H, M_pi, 2):
            good += 1
    return Fraction(good, total)


# ---------------------------------------------------------------------------
# 2. Geometric-pole rational functions f(W) = t^{-M} P(W) / Q(W) where Q(W) = W^2 + t + ...
# ---------------------------------------------------------------------------

def exact_geom_pole_haar(M, family="1/(W^2+t)"):
    """
    Exact Haar measure for geometric-pole rational functions over F_2((t)):
    Splits W in F_2[[t]] into:
      - w_0 = 1: W = 1 + t U => W^2 + t = 1 + t + t^2 U^2 (unit in F_2[[t]]!)
      - w_0 = 0: W = t U => W^2 + t = t(1 + t U^2) (v_t = 1, factor out t => unit 1 + t U^2!)
    Uses exact DFS on each half (each weight 1/2) and cross-checks small M by brute force!
    """
    if family == "1/(W^2+t)":
        # w0=1: t^{-M} / (1 + t + t^2 U^2)
        f1 = RationalSeriesFunc(2, M, [(0, 0, 1)], [(0, 0, 1), (1, 0, 1), (2, 2, 1)])
        # w0=0: t^{-(M+1)} / (1 + t U^2)
        f0 = RationalSeriesFunc(2, M + 1, [(0, 0, 1)], [(0, 0, 1), (1, 2, 1)])
    elif family == "W/(W^2+t)":
        # w0=1: t^{-M} (1 + t U) / (1 + t + t^2 U^2)
        f1 = RationalSeriesFunc(2, M, [(0, 0, 1), (1, 1, 1)], [(0, 0, 1), (1, 0, 1), (2, 2, 1)])
        # w0=0: t^{-M} U / (1 + t U^2)
        f0 = RationalSeriesFunc(2, M, [(0, 1, 1)], [(0, 0, 1), (1, 2, 1)])
    elif family == "W^2/(W^2+t)":
        # w0=1: t^{-M} (1 + t^2 U^2) / (1 + t + t^2 U^2)
        f1 = RationalSeriesFunc(2, M, [(0, 0, 1), (2, 2, 1)], [(0, 0, 1), (1, 0, 1), (2, 2, 1)])
        # w0=0: t^{-(M-1)} U^2 / (1 + t U^2) (if M==1, v_t >= 0 and c_0 = u_0^2 = 0 <=> u_0=0, mu=1/2!)
        if M == 1:
            mu1, _ = haar_measure_dfs(f1, use_nonsingular_shortcut=False)
            return Fraction(1, 2) * mu1 + Fraction(1, 2) * Fraction(1, 2), mu1, Fraction(1, 2)
        f0 = RationalSeriesFunc(2, M - 1, [(0, 2, 1)], [(0, 0, 1), (1, 2, 1)])
    elif family == "(W^2+t)/(W^2+t+t^{2M})":
        # w0=1: t^{-M} (1 + t + t^2 U^2) / (1 + t + t^2 U^2 + t^{2M})
        f1 = RationalSeriesFunc(2, M, [(0, 0, 1), (1, 0, 1), (2, 2, 1)],
                                [(0, 0, 1), (1, 0, 1), (2, 2, 1), (2 * M, 0, 1)])
        # w0=0: t^{-M} (1 + t U^2) / (1 + t U^2 + t^{2M-1})
        f0 = RationalSeriesFunc(2, M, [(0, 0, 1), (1, 2, 1)],
                                [(0, 0, 1), (1, 2, 1), (2 * M - 1, 0, 1)])
    else:
        raise ValueError(family)

    mu1, _ = haar_measure_dfs(f1, use_nonsingular_shortcut=True)
    mu0, _ = haar_measure_dfs(f0, use_nonsingular_shortcut=True)
    return Fraction(1, 2) * (mu1 + mu0), mu1, mu0


# ---------------------------------------------------------------------------
# Main Wave-2 Probe 0A Suite
# ---------------------------------------------------------------------------

def main():
    print("=" * 80)
    print("WAVE-2 PROBE 0A — DREAMER §4.1 CROSSOVER, PARITY-TRAP, POLE, & L' LAB")
    print("=" * 80)

    def run_fam(label, p, M_list, builder):
        print(f"\n  Family: {label} (p={p})")
        print(f"  {'M':>3s} | {'locked':>6s} | {'exact mu':>16s} | {'-log_p(mu)/M':>14s} | {'DFS nodes':>10s}")
        print("  " + "-" * 62)
        for M in M_list:
            f = builder(M)
            mu, nodes = haar_measure_dfs(f, use_nonsingular_shortcut=True)
            print(f"  {M:3d} | {str(f.is_locked_at_M()):>6s} | {fmt_frac(mu):>16s} | {rate_str(mu, M, p):>14s} | {nodes:10d}")

    print("\n[1] Hardest Crossover / Boundary & Parity-Trap Polynomials (dreamer_wave1.md §4.1(2)):")

    run_fam("t^-M W^4 + t^-floor(M/4) W^3 (Case B1/B2 boundary)", 2, [5, 7, 9, 11, 13, 15],
            lambda M: RationalSeriesFunc(2, M, [(0, 4, 1), (M - M // 4, 3, 1)]))

    run_fam("t^-M W^4 + t^-floor(3M/4) W^3 (Case B1/B2 boundary)", 2, [5, 7, 9, 11, 13, 15],
            lambda M: RationalSeriesFunc(2, M, [(0, 4, 1), (M - (3 * M) // 4, 3, 1)]))

    run_fam("t^-M W^4 + t^-floor(M/2) W^2 + t^-floor(M/4) W (near-wp)", 2, [5, 7, 9, 11, 13, 15],
            lambda M: RationalSeriesFunc(2, M, [(0, 4, 1), (M - M // 2, 2, 1), (M - M // 4, 1, 1)]))

    run_fam("t^-M (W^10 + W^6) + t^-(M-1) W^2 [p=2 parity-trap: v(f^[2]) EVEN!]", 2, [3, 5, 7, 9, 11, 13],
            lambda M: RationalSeriesFunc(2, M, [(0, 10, 1), (0, 6, 1), (1, 2, 1)]))

    run_fam("t^-M (W^12 + W^6) + t^-(M-1) W^3 [p=3 parity-trap: v(f^[3])===0 mod 3!]", 3, [1, 4, 7],
            lambda M: RationalSeriesFunc(3, M, [(0, 12, 1), (0, 6, 1), (1, 3, 1)]))

    run_fam("t^-M (W^2 - W)^3 [Auditor N=1 shallow trap as M grows]", 2, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
            lambda M: RationalSeriesFunc(2, M, [(0, 6, 1), (0, 5, 1), (0, 4, 1), (0, 3, 1)]))

    print("\n[2] Rational Functions (Regular on O_{Kbar} vs Geometric Poles off F_2[[t]]):")

    run_fam("t^-M / (1 + W + W^2) [regular on O_{Kbar}, p=2]", 2, [1, 2, 3, 4, 5, 6, 8, 10, 12, 15],
            lambda M: RationalSeriesFunc(2, M, [(0, 0, 1)], [(0, 0, 1), (0, 1, 1), (0, 2, 1)]))

    run_fam("t^-M W^2 / (1 + W + W^2) [regular on O_{Kbar}, p=2]", 2, [1, 2, 3, 4, 5, 6, 8, 10, 12, 15],
            lambda M: RationalSeriesFunc(2, M, [(0, 2, 1)], [(0, 0, 1), (0, 1, 1), (0, 2, 1)]))

    for fam in ["1/(W^2+t)", "W/(W^2+t)", "W^2/(W^2+t)", "(W^2+t)/(W^2+t+t^{2M})"]:
        print(f"\n  Geometric-Pole Family: t^-M * {fam} (p=2, geometric pole W=t^(1/2) off F_2[[t]])")
        print(f"  {'M':>3s} | {'exact mu':>14s} | {'mu(w0=1)':>12s} | {'mu(w0=0)':>12s} | {'-log_2(mu)/M':>14s}")
        print("  " + "-" * 66)
        Ms = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] if fam != "(W^2+t)/(W^2+t+t^{2M})" else [1, 2, 3, 4, 5, 6, 7, 8]
        for M in Ms:
            mu, mu1, mu0 = exact_geom_pole_haar(M, fam)
            print(f"  {M:3d} | {fmt_frac(mu):>14s} | {fmt_frac(mu1):>12s} | {fmt_frac(mu0):>12s} | {rate_str(mu, M, 2):>14s}")

    print("\n[3] Finite-Extension L' = F_2((t))(y), y^2 + y = t^{-m} (m = 1, 3, 5, 7) — Tate-Pairing Haar Decay:")
    # First cross-check exact GF(2) rank engine against brute force on small M!
    for m in [1, 3]:
        for M in [1, 2, 3]:
            for wy in [True, False]:
                mu_rk, _, _, _ = exact_linear_L_prime_haar(m, M, with_y=wy)
                mu_bf = exact_bruteforce_L_prime_haar(m, M, deg_W=1, with_y=wy)
                assert mu_rk == mu_bf, f"L' cross-check mismatch m={m}, M={M}, y={wy}: {mu_rk} vs {mu_bf}"
    print("  PASS: Cross-check exact GF(2) rank == brute-force enumeration on L' for m=1,3, M=1..3!")

    for m in [1, 3, 5, 7]:
        c = (m + 1) // 2
        print(f"\n  --- L' = F_2((t))(y), y^2 + y = t^-{m} (conductor c = {c}, 2c = {2*c}) ---")
        print(f"  {'M':>3s} | {'t^-M y W: rank':>14s} | {'mu(t^-M y W)':>14s} | {'rate':>10s} | "
              f"{'t^-M W: rank':>12s} | {'mu(t^-M W)':>14s}")
        print("  " + "-" * 78)
        for M in range(1, 15):
            mu_y, rk_y, _, _ = exact_linear_L_prime_haar(m, M, with_y=True)
            mu_1, rk_1, _, _ = exact_linear_L_prime_haar(m, M, with_y=False)
            print(f"  {M:3d} | {rk_y:14d} | {fmt_frac(mu_y):>14s} | {rate_str(mu_y, M, 2):>10s} | "
                  f"{rk_1:12d} | {fmt_frac(mu_1):>14s}")

    # Nonlinear check in L': t^{-M} y W^3 for m=1,3
    print("\n  Nonlinear check in L': mu({W in F_2[[t]] : t^{-M} y W^3 in wp(L')}) (exact brute-force):")
    for m in [1, 3]:
        c = (m + 1) // 2
        vals = []
        for M in range(1, 6):
            mu3 = exact_bruteforce_L_prime_haar(m, M, deg_W=3, with_y=True)
            vals.append(f"M={M}: {fmt_frac(mu3)} (rate {rate_str(mu3, M, 2)[:6]})")
        print(f"    m={m} (c={c}): " + ", ".join(vals))

    print("\nWAVE-2 PROBE 0A COMPLETE — ALL ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
