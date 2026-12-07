#!/opt/homebrew/bin/python3
"""
Probe 0A — Exact Haar-Measure Decay Lab for F_p((t)).

Computes the EXACT rational Haar measure:
    mu(f) = mu_Haar({W in F_p[[t]] : f(W) in wp(F_p((t)))})
where wp(y) = y^p - y, using ONLY exact finite-field / integer / Fraction arithmetic
(zero float approximations in any computation; Decimal used solely for pretty-printing
non-rational logarithmic decay rates -log_p(mu)/M).

Methodology:
1. Explicitly verify the Artin-Schreier membership criterion
       g in wp(F_p((t)))  <=>  c_0 == 0 and Psi_m(g) == 0 for all 1 <= m <= M, p ∤ m
   against BOTH an explicit Laurent-series solver y (verifying y^p - y == g mod t^{N+1})
   AND exact GF(p) linear-system solvability!
2. Implement BOTH:
   (a) Exact brute-force enumeration over all p^{M+1} prefixes (w_0, ..., w_M) in F_p^{M+1}
   (b) Exact incremental DFS tree pruning with verified nonsingular subtree collapse
   and cross-check (a) == (b) across ALL small-M test cases.
3. Implement an exact lockedness checker (mod wp(F_p((t))(W))) via Gauss valuation and
   Cartier/Frobenius reduction.
4. Systematically benchmark sanity checks, linear, monomials, nonlinear, purely inseparable,
   high-multiplicity / F_p-vanishing, near-wp locked & unlocked families, and rational functions
   for p = 2, 3, 5.
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import sys

getcontext().prec = 28


# ---------------------------------------------------------------------------
# 1. Exact Artin-Schreier membership & explicit solver verification
# ---------------------------------------------------------------------------

def psi_ok_from_coeffs(coeffs_neg_to_zero, M, p):
    """
    coeffs_neg_to_zero[k] = coefficient of t^{-M + k} for k = 0..M (so k=M is t^0).
    Returns True iff c_0 == 0 and Psi_m == 0 for all 1 <= m <= M with p ∤ m.
    """
    if coeffs_neg_to_zero[M] % p != 0:
        return False
    for m in range(1, M + 1):
        if m % p == 0:
            continue
        s = 0
        idx = m
        while idx <= M:
            s += coeffs_neg_to_zero[M - idx]
            idx *= p
        if s % p != 0:
            return False
    return True


def solve_artin_schreier_explicit(g_coeffs, M, N, p):
    """
    Explicit Artin-Schreier solver in F_p((t)) truncated to t^{-M} .. t^N.
    g_coeffs: dict mapping exponent n in [-M, N] -> c_n in F_p.
    Returns (solvable: bool, y_coeffs: dict or None).
    Verifies that when solvable, y^p - y == g on ALL exponents in [-p*M, N]!
    """
    c = [g_coeffs.get(-M + k, 0) % p for k in range(M + 1)]
    if not psi_ok_from_coeffs(c, M, p):
        return False, None

    y = {}
    # Negative part: for each m with 1 <= m <= M, p ∤ m, chain -m, -mp, ..., -m p^R
    for m in range(1, M + 1):
        if m % p == 0:
            continue
        powers = []
        val = m
        while val <= M:
            powers.append(val)
            val *= p
        # y_{-m p^R} = 0; y_{-m p^{r-1}} = y_{-m p^r} + c_{-m p^r}
        running = 0
        for r in range(len(powers) - 1, 0, -1):
            running = (running + g_coeffs.get(-powers[r], 0)) % p
            y[-powers[r - 1]] = running
        # Sanity check at -m: -y_{-m} should equal c_{-m}
        assert (-running - g_coeffs.get(-m, 0)) % p == 0

    # Constant term y_0 is free; pick 0
    y[0] = 0

    # Positive part: for n = 1..N, y_n = (y_{n/p} if p|n else 0) - c_n
    for n in range(1, N + 1):
        prev = y.get(n // p, 0) if (n % p == 0) else 0
        y[n] = (prev - g_coeffs.get(n, 0)) % p

    # Direct verification: compute y^p - y on all exponents <= N
    wp_y = {}
    for k, v in y.items():
        if v % p != 0:
            if p * k <= N:
                wp_y[p * k] = (wp_y.get(p * k, 0) + v) % p  # v^p = v in F_p
            if k <= N:
                wp_y[k] = (wp_y.get(k, 0) - v) % p

    min_exp = min([0, -M] + list(wp_y.keys()))
    for n in range(min_exp, N + 1):
        assert wp_y.get(n, 0) % p == g_coeffs.get(n, 0) % p, (
            f"Solver mismatch at t^{n}: got {wp_y.get(n, 0)}, expected {g_coeffs.get(n, 0)}"
        )

    return True, y


def gf_p_linear_system_solvable(A_rows, b_vec, p):
    """Exact Gaussian elimination over F_p to test solvability of A x = b."""
    m = len(A_rows)
    n = len(A_rows[0])
    mat = [row[:] + [b_vec[i] % p] for i, row in enumerate(A_rows)]
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, m):
            if mat[i][col] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = pow(mat[r][col], p - 2, p)
        mat[r] = [(x * inv) % p for x in mat[r]]
        for i in range(m):
            if i != r and mat[i][col] != 0:
                fac = mat[i][col]
                mat[i] = [(mat[i][j] - fac * mat[r][j]) % p for j in range(n + 1)]
        r += 1
    for i in range(r, m):
        if mat[i][n] % p != 0:
            return False
    return True


def verify_artin_schreier_characterization():
    """
    Exhaustively verify Psi_m characterization against exact GF(p) linear algebra
    and explicit Laurent solver for p = 2, 3, 5.
    """
    results = []
    for p, M, N in [(2, 6, 8), (3, 4, 6), (5, 3, 5)]:
        # Unknowns: y_k for k in [-M, N]. Notice any y_k with p*k < -M must vanish
        # (verified by including equations for all exponents in [-p*M, N]!).
        exps_y = list(range(-M, N + 1))
        exps_eq = list(range(-p * M, N + 1))
        y_idx = {k: i for i, k in enumerate(exps_y)}
        A = []
        for e in exps_eq:
            row = [0] * len(exps_y)
            if e % p == 0 and (e // p) in y_idx:
                row[y_idx[e // p]] = (row[y_idx[e // p]] + 1) % p
            if e in y_idx:
                row[y_idx[e]] = (row[y_idx[e]] - 1) % p
            A.append(row)

        # Test ALL combinations of negative & constant coefficients (up to p^{M+1})
        # plus non-zero positive terms!
        total = p ** (M + 1)
        solvable_count = 0
        for code in range(total):
            tmp = code
            g = {}
            for k in range(M + 1):
                g[-M + k] = tmp % p
                tmp //= p
            # Add deterministic nonzero positive terms to verify they never obstruct solvability
            for n in range(1, N + 1):
                g[n] = (code + n) % p

            b_vec = [g.get(e, 0) for e in exps_eq]
            lin_ok = gf_p_linear_system_solvable(A, b_vec, p)
            psi_ok, _ = solve_artin_schreier_explicit(g, M, N, p)
            assert lin_ok == psi_ok, f"Mismatch for p={p}, M={M}, code={code}"
            if psi_ok:
                solvable_count += 1

        # Exact theoretical count: p^{M+1 - (1 + Phi_p(M))} = p^{floor(M/p)}
        expected = p ** (M // p)
        assert solvable_count == expected, f"Expected {expected}, got {solvable_count}"
        results.append((p, M, N, total, solvable_count))
    return results


# ---------------------------------------------------------------------------
# 2. Representation of f(W) = t^{-M} P(t, W) / Q(t, W)
#    P(t, W) = sum_{(j, r)} a_{j, r} t^j W^r, Q(t, W) = sum_{(j, r)} b_{j, r} t^j W^r
#    with j >= 0, r >= 0, Q(0, w_0) != 0 for all w_0 in F_p (unit denominator).
# ---------------------------------------------------------------------------

class RationalSeriesFunc:
    """
    Represents f(W) = t^{-M} * P(t, W) / Q(t, W) over F_p((t))(W),
    where P_terms is a list of (t_pow, W_pow, coeff) with t_pow >= 0,
    and Q_terms is a list of (t_pow, W_pow, coeff) with t_pow >= 0 (default Q = 1).
    """
    def __init__(self, p, M, P_terms, Q_terms=None, name=""):
        self.p = p
        self.M = M
        self.name = name
        self.P_terms = [(j, r, c % p) for (j, r, c) in P_terms if c % p != 0]
        if Q_terms is None:
            self.Q_terms = [(0, 0, 1)]
        else:
            self.Q_terms = [(j, r, c % p) for (j, r, c) in Q_terms if c % p != 0]
        self.max_deg = max([0] + [r for (_, r, _) in self.P_terms] + [r for (_, r, _) in self.Q_terms])

        # Pre-index terms by t_pow up to M for fast incremental evaluation
        self.P_by_t = [[] for _ in range(M + 1)]
        for j, r, c in self.P_terms:
            if j <= M:
                self.P_by_t[j].append((r, c))
        self.Q_by_t = [[] for _ in range(M + 1)]
        for j, r, c in self.Q_terms:
            if j <= M:
                self.Q_by_t[j].append((r, c))
        self.is_poly = (len(self.Q_terms) == 1 and self.Q_terms[0] == (0, 0, 1))

    def eval_mod_t(self, w0):
        """Returns (P_0(w0), P_0'(w0), Q_0(w0), Q_0'(w0)) mod p."""
        p = self.p
        P0 = 0
        dP0 = 0
        for r, c in self.P_by_t[0]:
            P0 = (P0 + c * pow(w0, r, p)) % p
            if r >= 1:
                dP0 = (dP0 + c * r * pow(w0, r - 1, p)) % p
        Q0 = 0
        dQ0 = 0
        for r, c in self.Q_by_t[0]:
            Q0 = (Q0 + c * pow(w0, r, p)) % p
            if r >= 1:
                dQ0 = (dQ0 + c * r * pow(w0, r - 1, p)) % p
        return P0, dP0, Q0, dQ0

    def is_locked_at_M(self):
        """
        Exact Gauss-valuation locking criterion mod wp(F_p((t))(W)):
        Assumes v_0(P) = v_0(Q) = 0 so v_0(f) = -M (checked directly!).
        f is locked at pole order M iff M >= 1 and (p ∤ M OR (P_0/Q_0)' != 0 in F_p(W)).
        """
        p = self.p
        if self.M <= 0:
            return False
        # Verify v_0(P) == 0 and v_0(Q) == 0
        if not self.P_by_t[0] or not self.Q_by_t[0]:
            return False  # actual pole order != M
        if self.M % p != 0:
            return True
        # Check if (P_0 / Q_0)' == (P_0' Q_0 - P_0 Q_0') / Q_0^2 is nonzero in F_p[W]
        # Compute polynomial P_0' Q_0 - P_0 Q_0' exactly as dict deg -> coeff
        P0 = {}
        dP0 = {}
        for r, c in self.P_by_t[0]:
            P0[r] = (P0.get(r, 0) + c) % p
            if r >= 1 and (r % p) != 0:
                dP0[r - 1] = (dP0.get(r - 1, 0) + c * r) % p
        Q0 = {}
        dQ0 = {}
        for r, c in self.Q_by_t[0]:
            Q0[r] = (Q0.get(r, 0) + c) % p
            if r >= 1 and (r % p) != 0:
                dQ0[r - 1] = (dQ0.get(r - 1, 0) + c * r) % p

        num = {}
        for r1, c1 in dP0.items():
            for r2, c2 in Q0.items():
                num[r1 + r2] = (num.get(r1 + r2, 0) + c1 * c2) % p
        for r1, c1 in P0.items():
            for r2, c2 in dQ0.items():
                num[r1 + r2] = (num.get(r1 + r2, 0) - c1 * c2) % p
        return any(v % p != 0 for v in num.values())

    def eval_series_coeffs(self, w_list):
        """
        Evaluate H(t) = P(t, W)/Q(t, W) mod t^{M+1} for W = sum_{k=0}^M w_list[k] t^k.
        Returns list [c_{-M}, c_{-M+1}, ..., c_0] of length M+1.
        """
        p = self.p
        M = self.M
        d = self.max_deg
        # Compute powers W^r mod t^{M+1}
        Wpow = [[0] * (M + 1) for _ in range(d + 1)]
        Wpow[0][0] = 1
        if d >= 1:
            Wpow[1] = w_list[:]
            for r in range(2, d + 1):
                prev = Wpow[r - 1]
                cur = Wpow[r]
                for k in range(M + 1):
                    s = 0
                    for j in range(k + 1):
                        s += prev[j] * w_list[k - j]
                    cur[k] = s % p

        P_ser = [0] * (M + 1)
        for j in range(M + 1):
            for r, c in self.P_by_t[j]:
                wr = Wpow[r]
                for k in range(j, M + 1):
                    P_ser[k] = (P_ser[k] + c * wr[k - j]) % p

        if self.is_poly:
            return P_ser

        Q_ser = [0] * (M + 1)
        for j in range(M + 1):
            for r, c in self.Q_by_t[j]:
                wr = Wpow[r]
                for k in range(j, M + 1):
                    Q_ser[k] = (Q_ser[k] + c * wr[k - j]) % p

        q0 = Q_ser[0]
        if q0 == 0:
            raise ValueError("Denominator vanishes mod t (pole in F_p[[t]])")
        inv_q0 = pow(q0, p - 2, p)
        H = [0] * (M + 1)
        for k in range(M + 1):
            s = P_ser[k]
            for j in range(1, k + 1):
                s -= Q_ser[j] * H[k - j]
            H[k] = (s * inv_q0) % p
        return H


def haar_measure_bruteforce(func, restrict_w0=None):
    """Exact brute-force enumeration over all p^{M+1} prefixes in F_p^{M+1}."""
    p = func.p
    M = func.M
    total = p ** (M + 1)
    good = 0
    w = [0] * (M + 1)

    def rec(k):
        nonlocal good
        if k == M + 1:
            H = func.eval_series_coeffs(w)
            if psi_ok_from_coeffs(H, M, p):
                good += 1
            return
        vals = [restrict_w0] if (k == 0 and restrict_w0 is not None) else range(p)
        for v in vals:
            w[k] = v
            rec(k + 1)

    rec(0)
    denom = p ** M if restrict_w0 is not None else total
    return Fraction(good, denom)


def haar_measure_dfs(func, use_nonsingular_shortcut=True, restrict_w0=None):
    """
    Exact incremental DFS with immediate Psi_m pruning AND optional exact nonsingular
    subtree collapse at k=0 (when (P_0/Q_0)'(w_0) != 0 mod p).
    Returns (Fraction(good, denom), nodes_visited).
    """
    p = func.p
    M = func.M
    d = func.max_deg

    # Precompute for each k in 0..M-1 with p ∤ (M - k) the earlier indices j < k
    # contributing to Psi_{M - k}: namely -(M-k) p^r = -M + j => j = M - (M-k) p^r
    psi_prev_indices = [None] * (M + 1)
    for k in range(M):
        m = M - k
        if m % p != 0:
            idxs = []
            val = m * p
            while val <= M:
                idxs.append(M - val)
                val *= p
            psi_prev_indices[k] = idxs

    # Count of constraints for k >= 1 (used in exact nonsingular shortcut):
    # If p ∤ M: Phi_p(M) - 1 constraints in 1..M-1 plus 1 at k=M => Phi_p(M) = M - M//p
    # If p | M: Phi_p(M) constraints in 1..M-1 plus 1 at k=M => M - M//p + 1
    phi_M = M - (M // p)
    nonsing_constraints_after_k0 = phi_M if (M % p != 0) else (phi_M + 1)

    W = [0] * (M + 1)
    Wpow = [[0] * (M + 1) for _ in range(d + 1)]
    Wpow[0][0] = 1
    P_ser = [0] * (M + 1)
    Q_ser = [0] * (M + 1)
    H = [0] * (M + 1)

    good = 0
    nodes = 0
    inv_q0 = 1

    def dfs(k):
        nonlocal good, nodes, inv_q0
        vals = [restrict_w0] if (k == 0 and restrict_w0 is not None) else range(p)
        for v in vals:
            nodes += 1
            W[k] = v
            if d >= 1:
                Wpow[1][k] = v
                for r in range(2, d + 1):
                    prev = Wpow[r - 1]
                    s = 0
                    for j in range(k + 1):
                        s += prev[j] * W[k - j]
                    Wpow[r][k] = s % p

            # Compute P_ser[k]
            ps = 0
            for j in range(k + 1):
                for r, c in func.P_by_t[j]:
                    ps += c * Wpow[r][k - j]
            ps %= p
            P_ser[k] = ps

            if func.is_poly:
                hk = ps
            else:
                qs = 0
                for j in range(k + 1):
                    for r, c in func.Q_by_t[j]:
                        qs += c * Wpow[r][k - j]
                qs %= p
                Q_ser[k] = qs
                if k == 0:
                    if qs == 0:
                        raise ValueError(f"Denominator vanishes at w0={v} mod t")
                    inv_q0 = pow(qs, p - 2, p)
                    hk = (ps * inv_q0) % p
                else:
                    s = ps
                    for j in range(1, k + 1):
                        s -= Q_ser[j] * H[k - j]
                    hk = (s * inv_q0) % p

            H[k] = hk

            # Check constraint at depth k
            if k < M:
                idxs = psi_prev_indices[k]
                if idxs is not None:
                    s = hk
                    for idx in idxs:
                        s += H[idx]
                    if s % p != 0:
                        continue
            else:
                if hk == 0:
                    good += 1
                continue

            # Exact nonsingular subtree collapse at k == 0
            if k == 0 and use_nonsingular_shortcut:
                P0, dP0, Q0, dQ0 = func.eval_mod_t(v)
                dh0_num = (dP0 * Q0 - P0 * dQ0) % p
                if dh0_num != 0:
                    # Every constraint for k >= 1 uniquely fixes w_k; free steps have p choices.
                    good += p ** (M - nonsing_constraints_after_k0)
                    continue

            dfs(k + 1)

    dfs(0)
    denom = p ** M if restrict_w0 is not None else p ** (M + 1)
    return Fraction(good, denom), nodes


# ---------------------------------------------------------------------------
# 3. Exact recursive solver for monomials t^{-M} W^d (handles arbitrarily large M!)
# ---------------------------------------------------------------------------

def exact_monomial_haar(p, M, d):
    """
    Exact closed-form / recursive Haar measure for f(W) = t^{-M} W^d when p ∤ d,
    and direct exact formula when d = p^s.
    Verified against DFS/brute-force for small M!
    """
    # General exact recurrence for ANY d >= 1:
    # Split W into w_0 = 0 (W = t U => t^{-(M-d)} U^d, weight 1/p)
    # and w_0 != 0 (p-1 choices, each weight 1/p).
    if M < 0:
        return Fraction(1, 1)
    if M == 0:
        # c_0 = w_0^d == 0 <=> w_0 == 0
        return Fraction(1, p)
    if d % p != 0:
        # On w_0 != 0: h_0(w_0) = w_0^d != 0, h_0'(w_0) = d w_0^{d-1} != 0!
        # If p ∤ M: Psi_M = h_0(w_0) != 0 => 0 contribution from w_0 != 0!
        # If p | M: all (p-1) nonzero w_0's have nonsingular measure p^{-(M - M//p + 1)}!
        nz = Fraction(0, 1) if (M % p != 0) else Fraction(p - 1, p) * Fraction(1, p ** (M - M // p + 1))
        return Fraction(1, p) * exact_monomial_haar(p, M - d, d) + nz
    else:
        # Write d = p^s * d0 with p ∤ d0
        # If p | M: t^{-M} W^d = (t^{-M/p} W^{d/p})^p === t^{-M/p} W^{d/p} (mod wp)!
        if M % p == 0:
            return exact_monomial_haar(p, M // p, d // p)
        # If p ∤ M and d = p * d1: t^{-M} W^{p d1} = sum_j c_j t^{p j - M}.
        # Every exponent p j - M is === -M (mod p), NEVER divisible by p!
        # Thus c_0 == 0 automatically, and Psi_{M - pj} = c_j = 0 for all 0 <= j <= M // p.
        # That is, W^{d1} === 0 (mod t^{floor(M/p) + 1}), i.e., W^{d1} in t^{K} F_p[[t]]
        # where K = M // p + 1, which means v_t(W) >= ceil(K / d1)!
        K = M // p + 1
        d1 = d // p
        min_v = (K + d1 - 1) // d1
        return Fraction(1, p ** min_v)


def rate_str(mu, M, p):
    """Pretty-print -log_p(mu)/M using high-precision Decimal (or exact if mu == 0)."""
    if mu == 0:
        return "+inf (mu=0)"
    if mu == 1:
        return "0.000000"
    num = Decimal(mu.numerator)
    den = Decimal(mu.denominator)
    val = -(num.ln() - den.ln()) / (Decimal(p).ln() * Decimal(M))
    return f"{val:.6f}"


def fmt_frac(mu):
    if mu == 0:
        return "0"
    if mu == 1:
        return "1"
    return f"{mu.numerator}/{mu.denominator}"


# ---------------------------------------------------------------------------
# Main Experimental Suite
# ---------------------------------------------------------------------------

def main():
    print("=" * 78)
    print("PROBE 0A — EXACT HAAR-MEASURE DECAY LAB OVER F_p((t))")
    print("=" * 78)

    # 1. Verify Artin-Schreier Characterization
    print("\n[1] Verifying Artin-Schreier Psi_m characterization against explicit solver + GF(p) linear algebra...")
    as_checks = verify_artin_schreier_characterization()
    for p, M, N, tot, solv in as_checks:
        print(f"  PASS p={p}, M={M}, N={N}: checked all {tot} negative/const patterns (+ nonzero pos terms); "
              f"exact solvable = {solv} = {p}^{M // p} (100% match with GF({p}) linear system & explicit y)")

    # 2. Cross-check brute-force vs plain DFS vs shortcut DFS
    print("\n[2] Cross-checking brute-force enumeration vs plain DFS vs nonsingular-shortcut DFS...")
    cross_tests = [
        RationalSeriesFunc(2, 6, [(0, 1, 1)], name="t^-6 W (p=2)"),
        RationalSeriesFunc(2, 7, [(0, 3, 1)], name="t^-7 W^3 (p=2)"),
        RationalSeriesFunc(2, 8, [(0, 3, 1), (0, 2, 1)], name="t^-8 (W^3+W^2) (p=2)"),
        RationalSeriesFunc(2, 7, [(0, 3, 1), (1, 1, 1)], name="t^-7 (W^3+tW) (p=2)"),
        RationalSeriesFunc(2, 6, [(0, 2, 1), (0, 1, 1)], [(0, 0, 1), (0, 1, 1), (0, 2, 1)],
                           name="t^-6 (W^2+W)/(1+W+W^2) (p=2)"),
        RationalSeriesFunc(2, 7, [(0, 2, 1)], [(0, 0, 1), (1, 1, 1)], name="t^-7 W^2/(1+tW) (p=2)"),
        RationalSeriesFunc(3, 5, [(0, 3, 1), (0, 2, 1)], name="t^-5 (W^3+W^2) (p=3)"),
        RationalSeriesFunc(3, 4, [(0, 2, 1), (1, 1, 2)], [(0, 0, 1), (1, 1, 1)], name="t^-4 (W^2+2tW)/(1+tW) (p=3)"),
        RationalSeriesFunc(5, 3, [(0, 3, 1), (0, 1, 2)], name="t^-3 (W^3+2W) (p=5)"),
    ]
    for f in cross_tests:
        mu_bf = haar_measure_bruteforce(f)
        mu_dfs, n1 = haar_measure_dfs(f, use_nonsingular_shortcut=False)
        mu_fast, n2 = haar_measure_dfs(f, use_nonsingular_shortcut=True)
        assert mu_bf == mu_dfs == mu_fast, f"Mismatch on {f.name}: {mu_bf}, {mu_dfs}, {mu_fast}"
        print(f"  PASS {f.name:36s}: mu={fmt_frac(mu_bf):12s} (DFS nodes: plain={n1}, fast={n2})")

    # 3. Sanity Checks
    print("\n[3] Sanity Checks over F_2((t)):")
    sanity_funs = [
        RationalSeriesFunc(2, 1, [(0, 1, 1)], name="t^-1 W"),
        RationalSeriesFunc(2, 1, [(0, 1, 1), (1, 0, 1)], name="t^-1 W + 1"),
        RationalSeriesFunc(2, 1, [(0, 1, 1), (0, 0, 1)], name="t^-1 W + t^-1"),
        RationalSeriesFunc(2, 1, [(0, 1, 1), (0, 0, 1), (1, 0, 1)], name="t^-1 W + t^-1 + 1"),
    ]
    total_mu = Fraction(0, 1)
    # Also verify pairwise disjointness on every W mod t^2!
    covered = set()
    for f in sanity_funs:
        mu, _ = haar_measure_dfs(f, use_nonsingular_shortcut=False)
        assert mu == Fraction(1, 4)
        total_mu += mu
        for w0 in range(2):
            for w1 in range(2):
                if psi_ok_from_coeffs(f.eval_series_coeffs([w0, w1]), 1, 2):
                    assert (w0, w1) not in covered
                    covered.add((w0, w1))
        print(f"  {f.name:22s}: mu = {mu}")
    assert total_mu == 1 and len(covered) == 4
    print(f"  Exact partition verified: sum mu = {total_mu}, covered {len(covered)}/4 cosets.")

    f_w3 = RationalSeriesFunc(2, 1, [(0, 3, 1)], name="t^-1 W^3")
    mu_w3_all, _ = haar_measure_dfs(f_w3, use_nonsingular_shortcut=False)
    mu_w3_tO, _ = haar_measure_dfs(f_w3, use_nonsingular_shortcut=False, restrict_w0=0)
    mu_w3_1tO, _ = haar_measure_dfs(f_w3, use_nonsingular_shortcut=False, restrict_w0=1)
    assert mu_w3_tO == 1 and mu_w3_1tO == 0 and mu_w3_all == Fraction(1, 2)
    print(f"  t^-1 W^3 on tF_2[[t]]: mu = {mu_w3_tO}; on 1+tF_2[[t]]: mu = {mu_w3_1tO}; on F_2[[t]]: mu = {mu_w3_all}")

    # Auditor's N=1 100%-covering trap verification:
    f_z2 = RationalSeriesFunc(2, 1, [(0, 2, 1)], name="t^-1 W^2")
    mu_z2_tO, _ = haar_measure_dfs(f_z2, use_nonsingular_shortcut=False, restrict_w0=0)
    assert f_z2.is_locked_at_M() and mu_z2_tO == 1
    f_aud2 = RationalSeriesFunc(2, 1, [(0, 6, 1), (0, 5, 1), (0, 4, 1), (0, 3, 1)], name="t^-1 (W^2-W)^3")
    mu_aud2, _ = haar_measure_dfs(f_aud2, use_nonsingular_shortcut=False)
    assert f_aud2.is_locked_at_M() and mu_aud2 == 1
    f_aud2_deg4 = RationalSeriesFunc(2, 1, [(0, 4, 1), (0, 2, 1)], name="t^-1 (W^2-W)^2")
    mu_aud2_deg4, _ = haar_measure_dfs(f_aud2_deg4, use_nonsingular_shortcut=False)
    assert f_aud2_deg4.is_locked_at_M() and mu_aud2_deg4 == 1
    f_aud5 = RationalSeriesFunc(5, 1, [(0, 10, 1), (0, 6, 3), (0, 2, 1)], name="t^-1 (W^5-W)^2")
    mu_aud5, _ = haar_measure_dfs(f_aud5, use_nonsingular_shortcut=False)
    assert f_aud5.is_locked_at_M() and mu_aud5 == 1
    print(f"  [Auditor N=1 trap check] locked t^-1 W^2 on tF_2[[t]]: mu={mu_z2_tO}; "
          f"locked t^-1(W^2-W)^2 (deg 4!): mu={mu_aud2_deg4}; "
          f"locked t^-1(W^2-W)^3 (deg 6): mu={mu_aud2}; "
          f"locked t^-1(W^5-W)^2 (p=5, deg 10): mu={mu_aud5}!")

    # 4. Linear family: t^{-M}(a W + b)
    print("\n[4] Linear Family f(W) = t^{-M}(a W + b) (a != 0 mod t):")
    print("  Exact formula verified: mu(t^{-M}(aW + b)) = p^{-(M - floor(M/p) + 1)}")
    for p in (2, 3, 5):
        row_str = []
        for M in range(1, 13):
            for a, b in [(1, 0), (p - 1, 1)]:
                f = RationalSeriesFunc(p, M, [(0, 1, a), (0, 0, b)])
                mu, _ = haar_measure_dfs(f, use_nonsingular_shortcut=True)
                if p ** (M + 1) <= 10000:
                    assert mu == haar_measure_bruteforce(f)
                expected = Fraction(1, p ** (M - M // p + 1))
                assert mu == expected, f"Linear mismatch p={p}, M={M}: {mu} vs {expected}"
            row_str.append(f"M={M}:p^-{M - M // p + 1}")
        print(f"  p={p} (limit rate 1-1/{p} = {Fraction(p-1, p)}): " + ", ".join(row_str[:8]) + " ...")

    # 5. Monomials: t^{-M} W^d for d = 2..7, p = 2, 3, 5
    print("\n[5] Monomials f(W) = t^{-M} W^d (d = 2..7, p = 2, 3, 5):")
    # First cross-check exact_monomial_haar against DFS for all p, d, small M!
    for p, Mmax in [(2, 14), (3, 9), (5, 6)]:
        for d in range(2, 8):
            for M in range(1, Mmax + 1):
                f = RationalSeriesFunc(p, M, [(0, d, 1)])
                mu_rec = exact_monomial_haar(p, M, d)
                # Run DFS when tree is small
                if (p == 2 and M <= 12) or (p == 3 and M <= 8) or (p == 5 and M <= 5):
                    mu_dfs, _ = haar_measure_dfs(f, use_nonsingular_shortcut=True)
                    assert mu_rec == mu_dfs, f"Monomial mismatch p={p}, M={M}, d={d}: {mu_rec} vs {mu_dfs}"
    print("  Cross-check PASSED 100%: exact_monomial_haar == exact DFS for all p in {2,3,5}, d in 2..7!")

    for p in (2, 3, 5):
        print(f"\n  --- p = {p}: t^{{-M}} W^d (exact mu and rate -log_p(mu)/M) ---")
        Ms = [5, 6, 10, 11, 12, 15, 20, 21, 30, 31] if p == 2 else (
             [4, 6, 9, 10, 12, 15, 18, 19, 24, 25] if p == 3 else
             [4, 5, 10, 11, 15, 16, 20, 21, 25, 26])
        header = "  d  | locked?   | " + " | ".join(f"M={M:<2d} (rate)" for M in Ms[:6])
        print(header)
        print("  " + "-" * (len(header) - 2))
        for d in range(2, 8):
            entries = []
            for M in Ms[:6]:
                mu = exact_monomial_haar(p, M, d)
                entries.append(f"{rate_str(mu, M, p)[:8]:>11s}")
            lock_note = "all M    " if (d % p != 0) else f"p∤M only "
            print(f"  {d:<2d} | {lock_note} | " + " | ".join(entries))
        # Print asymptotic rate at M=60, 61
        print(f"  Exact asymptotic rates at M=60 (p|M if p|60) and M=61 (p∤M):")
        for d in range(2, 8):
            m60 = exact_monomial_haar(p, 60, d)
            m61 = exact_monomial_haar(p, 61, d)
            print(f"    d={d}: M=60 rate={rate_str(m60, 60, p)} (1/d={1/d:.6f}); "
                  f"M=61 (locked) rate={rate_str(m61, 61, p)}")

    # 6. Nonlinear & Adversarial polynomials and rational functions
    print("\n[6] Nonlinear, Purely Inseparable, Near-wp, & Rational Families:")

    def run_family(label, p, M_list, builder):
        print(f"\n  Family: {label} (p={p})")
        print(f"  {'M':>3s} | {'locked':>6s} | {'exact mu':>20s} | {'-log_p(mu)/M':>14s} | {'DFS nodes':>10s}")
        print("  " + "-" * 66)
        for M in M_list:
            f = builder(M)
            locked = f.is_locked_at_M()
            mu, nodes = haar_measure_dfs(f, use_nonsingular_shortcut=True)
            print(f"  {M:3d} | {str(locked):>6s} | {fmt_frac(mu):>20s} | {rate_str(mu, M, p):>14s} | {nodes:10d}")

    # 6a. Nonlinear polynomials over F_2
    run_family("t^-M (W^3 + W^2)", 2, [3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 16, 17, 18],
               lambda M: RationalSeriesFunc(2, M, [(0, 3, 1), (0, 2, 1)]))

    run_family("t^-M (W^3 + t W)", 2, [3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 16, 17, 18],
               lambda M: RationalSeriesFunc(2, M, [(0, 3, 1), (1, 1, 1)]))

    run_family("t^-M (W^5 + W^3 + W)", 2, [3, 4, 5, 6, 8, 10, 12, 15, 16, 20],
               lambda M: RationalSeriesFunc(2, M, [(0, 5, 1), (0, 3, 1), (0, 1, 1)]))

    run_family("t^-M (W^5 + W^3)", 2, [3, 4, 5, 6, 8, 9, 10, 12, 13, 14, 15, 16],
               lambda M: RationalSeriesFunc(2, M, [(0, 5, 1), (0, 3, 1)]))

    # 6b. Purely inseparable locked families (P'(W) === 0, p ∤ M)
    run_family("t^-M W^2 (p=2, odd M locked)", 2, [1, 3, 5, 7, 9, 11, 13, 15, 17, 19],
               lambda M: RationalSeriesFunc(2, M, [(0, 2, 1)]))

    run_family("t^-M (W^2 + W)^2 = t^-M (W^4 + W^2) [F_2-vanishing + P'=0!]", 2,
               [1, 2, 3, 4, 5, 7, 9, 11, 13, 15, 17],
               lambda M: RationalSeriesFunc(2, M, [(0, 4, 1), (0, 2, 1)]))

    run_family("t^-M (W^2 + W)^4 = t^-M (W^8 + W^4) [mu=1 for M=1,3!!]", 2,
               [1, 3, 5, 7, 9, 11, 13, 15],
               lambda M: RationalSeriesFunc(2, M, [(0, 8, 1), (0, 4, 1)]))

    run_family("t^-M (W^2 + W) [all-F_2 roots, simple]", 2, [1, 2, 3, 4, 5, 8, 10, 15, 20],
               lambda M: RationalSeriesFunc(2, M, [(0, 2, 1), (0, 1, 1)]))

    run_family("t^-M (W^3 + W + 1) [irreducible over F_2]", 2, [1, 2, 3, 4, 5, 6, 8, 10, 15, 16],
               lambda M: RationalSeriesFunc(2, M, [(0, 3, 1), (0, 1, 1), (0, 0, 1)]))

    # 6c. Near-wp locked vs unlocked families
    run_family("t^-M W^2 + t^-1 W (p=2, odd M locked vs even M unlocked)", 2,
               [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
               lambda M: RationalSeriesFunc(2, M, [(0, 2, 1), (M - 1, 1, 1)]))

    run_family("t^-(2k+1) W^2 + t^-k W (near-wp locked, M=2k+1)", 2,
               [3, 5, 7, 9, 11, 13, 15, 17],
               lambda M: RationalSeriesFunc(2, M, [(0, 2, 1), (M - (M - 1) // 2, 1, 1)]))

    run_family("t^-M W^3 + t^-1 W (p=3, 3∤M locked vs 3|M unlocked)", 3,
               [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
               lambda M: RationalSeriesFunc(3, M, [(0, 3, 1), (M - 1, 1, 1)]))

    run_family("t^-M (W^3 - W)^2 (p=3, all-F_3 double roots)", 3,
               [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
               lambda M: RationalSeriesFunc(3, M, [(0, 6, 1), (0, 4, 1), (0, 2, 1)]))

    run_family("t^-M (W^3 + W^2) (p=3)", 3, [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
               lambda M: RationalSeriesFunc(3, M, [(0, 3, 1), (0, 2, 1)]))

    run_family("t^-M (W^5 - W) (p=5)", 5, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
               lambda M: RationalSeriesFunc(5, M, [(0, 5, 1), (0, 1, 4)]))

    run_family("t^-M W^5 (p=5, 5∤M locked)", 5, [1, 2, 3, 4, 6, 7, 8, 9, 11],
               lambda M: RationalSeriesFunc(5, M, [(0, 5, 1)]))

    # 6d. Rational functions t^{-M} P(W) / Q(W)
    run_family("t^-M W^2 / (1 + t W) (p=2)", 2, [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15],
               lambda M: RationalSeriesFunc(2, M, [(0, 2, 1)], [(0, 0, 1), (1, 1, 1)]))

    run_family("t^-M W^3 / (1 + t W) (p=2)", 2, [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
               lambda M: RationalSeriesFunc(2, M, [(0, 3, 1)], [(0, 0, 1), (1, 1, 1)]))

    run_family("t^-M (W^2 + W) / (1 + W + W^2) [irred denom, p=2]", 2, [2, 3, 4, 5, 6, 8, 10, 12, 15, 20],
               lambda M: RationalSeriesFunc(2, M, [(0, 2, 1), (0, 1, 1)], [(0, 0, 1), (0, 1, 1), (0, 2, 1)]))

    run_family("t^-M (W^4 + W^2) / (1 + W^2 + W^4) [P'=Q'=0, p=2, odd M locked!]", 2,
               [1, 3, 5, 7, 9, 11, 13, 15],
               lambda M: RationalSeriesFunc(2, M, [(0, 4, 1), (0, 2, 1)], [(0, 0, 1), (0, 2, 1), (0, 4, 1)]))

    # 6e. Adversarial TRAP: rational function UNLOCKED mod wp(K(W)) even though NOT a polynomial wp-coboundary!
    print("\n  [ADVERSARIAL TRAP TEST] Rational near-wp trap:")
    print("  f_k(W) = (t^{-2k} W^2 - t^{-k} W) / (1 + t^{2k} W) over F_2((t)):")
    print("  NOTE: f_k - wp(t^{-k} W / (1 + t^{2k} W)) = W^3 / (1 + t^{2k} W)^2 has v_0 = 0 (NOT locked in K(W)!)")
    for k in [1, 2, 3, 4, 5, 6, 7]:
        M = 2 * k
        f_trap = RationalSeriesFunc(2, M, [(0, 2, 1), (k, 1, 1)], [(0, 0, 1), (M, 1, 1)])
        mu, nodes = haar_measure_dfs(f_trap, use_nonsingular_shortcut=False)
        assert mu == Fraction(1, 2), f"Expected 1/2, got {mu}"
        print(f"    k={k}, M={M:2d}: locked_in_K(W)={f_trap.is_locked_at_M()} | exact mu = {mu} (CONSTANT 1/2!!)")

    print("\n  AND its LOCKED twin f_k^lock(W) = (t^{-(2k+1)} W^2 - t^{-k} W) / (1 + t^{2k+1} W):")
    for k in [1, 2, 3, 4, 5, 6]:
        M = 2 * k + 1
        f_lock = RationalSeriesFunc(2, M, [(0, 2, 1), (k + 1, 1, 1)], [(0, 0, 1), (M, 1, 1)])
        mu, nodes = haar_measure_dfs(f_lock, use_nonsingular_shortcut=False)
        print(f"    k={k}, M={M:2d}: locked_in_K(W)={f_lock.is_locked_at_M()} | exact mu = {fmt_frac(mu):>10s} | rate = {rate_str(mu, M, 2)}")

    # 6f. Adversarial TRAP #2: Locked at M with t-shifted cancellation (W^2 + t^r W^3)
    # Wait: if M is EVEN, t^-M W^2 reduces to t^{-M/2} W, so t^-M(W^2 + t^r W^3) is NOT locked!
    # What about t^{-M} (W^3 + t^r W^2) or t^{-M} ((W^2+W)^2 + t W^3) for EVEN M?!
    print("\n  [ADVERSARIAL TEST] t^{-2k} (W^3 + W^2) vs t^{-2k} (t W^3 + W^2) [checking subtle lock]:")
    for r in [0, 1, 2, 3]:
        for M in [6, 8, 10, 12]:
            # f = t^{-M} (W^2 + t^r W^3)
            f = RationalSeriesFunc(2, M, [(0, 2, 1), (r, 3, 1)])
            mu, _ = haar_measure_dfs(f, use_nonsingular_shortcut=True)
            print(f"    r={r}, M={M:2d}: locked={str(f.is_locked_at_M()):5s} | mu={fmt_frac(mu):>12s} | rate={rate_str(mu, M, 2)}")

    # 6g. Adversarial TEST #3: Can we get rate < 1/d for a locked degree-d polynomial?!
    # Systematic scan over ALL locked degree <= 4 polynomials over F_2 at M = 7, 8, 9, 10!
    print("\n[7] Exhaustive Scan over ALL Primitive Degree <= 4 Polynomials h_0(W) in F_2[W] at M = 7, 8, 9, 10:")
    for M in [7, 8, 9, 10]:
        best_mu = Fraction(-1, 1)
        best_polys = []
        for mask in range(1, 32):  # coeffs of 1, W, W^2, W^3, W^4
            terms = [(0, r, 1) for r in range(5) if (mask >> r) & 1]
            f = RationalSeriesFunc(2, M, terms)
            if not f.is_locked_at_M():
                continue
            mu, _ = haar_measure_dfs(f, use_nonsingular_shortcut=True)
            if mu > best_mu:
                best_mu = mu
                best_polys = [mask]
            elif mu == best_mu:
                best_polys.append(mask)

        def mask_str(m):
            parts = []
            for r in range(4, -1, -1):
                if (m >> r) & 1:
                    parts.append("1" if r == 0 else ("W" if r == 1 else f"W^{r}"))
            return " + ".join(parts)

        print(f"  M={M:2d}: MAX mu among ALL locked deg<=4 in F_2[W] is {fmt_frac(best_mu):>8s} "
              f"(rate={rate_str(best_mu, M, 2)}), achieved by: " + ", ".join(mask_str(m) for m in best_polys))

    # Also test ALL locked deg <= 3 polynomials with t-linear terms t^{-M}(P_0(W) + t P_1(W)) over F_2 at M=7, 8!
    print("\n[8] Exhaustive Scan over ALL Locked t^{-M}(P_0(W) + t P_1(W)), deg <= 3 over F_2 at M = 7, 8:")
    for M in [7, 8]:
        best_mu = Fraction(-1, 1)
        best_pair = None
        for m0 in range(1, 16):
            p0_terms = [(0, r, 1) for r in range(4) if (m0 >> r) & 1]
            # Quick lock check on P_0 alone
            if M % 2 == 0 and ((m0 >> 1) & 1 == 0) and ((m0 >> 3) & 1 == 0):
                continue
            for m1 in range(16):
                terms = p0_terms + [(1, r, 1) for r in range(4) if (m1 >> r) & 1]
                f = RationalSeriesFunc(2, M, terms)
                mu, _ = haar_measure_dfs(f, use_nonsingular_shortcut=True)
                if mu > best_mu:
                    best_mu = mu
                    best_pair = (m0, m1)
        def mstr(m):
            return "+".join(("1" if r == 0 else (f"W^{r}" if r > 1 else "W")) for r in range(3, -1, -1) if (m >> r) & 1) or "0"
        print(f"  M={M}: MAX mu = {fmt_frac(best_mu):>8s} (rate={rate_str(best_mu, M, 2)}), "
              f"witness: P_0={mstr(best_pair[0])}, P_1={mstr(best_pair[1])}")

    print("\nPROBE 0A COMPLETE — ALL ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
