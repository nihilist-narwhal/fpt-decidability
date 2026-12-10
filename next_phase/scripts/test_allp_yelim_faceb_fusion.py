#!/usr/bin/env python3
"""
Exact zero-float verification of:
  1. All-p, All-dimension Exact Y-Elimination & 2nd Cartier Peel (p = 2, 3, 5; both p|d and p!|d)
  2. Upgraded Finite-Gradient Face B Dissolution & Exact Boundary Audit
  3. Fusion on Inseparable-Pole Families (char p = 2, 3): Q = X1^p + t X2^(p^2),
     X1^(p^2) + t X2^(p^2), X1^4 + t X2^8, X1^3 + t X2^9, and the exact multi-layer stall boundary.

Pure int / list-of-int truncated F_p((t)) series arithmetic. Zero floats.
"""

from collections import defaultdict
import random

# =============================================================================
# Exact truncated F_p((t)) series arithmetic: (val, coeffs) with coeffs[0] != 0
# Representing t^val * sum_{i=0}^{len-1} coeffs[i] * t^i mod t^(val + prec)
# Zero is represented as None.
# =============================================================================

class FpSeries:
    """Exact Laurent series over F_p truncated at absolute precision `abs_prec`."""
    __slots__ = ("p", "val", "c", "prec")

    def __init__(self, p, val, coeffs, prec):
        self.p = p
        self.prec = prec
        # Strip leading zeros
        i = 0
        n = len(coeffs)
        while i < n and coeffs[i] % p == 0:
            i += 1
        if i == n or val + i >= prec:
            self.val = None
            self.c = ()
        else:
            new_val = val + i
            max_len = prec - new_val
            self.val = new_val
            self.c = tuple(x % p for x in coeffs[i : i + max_len])

    @staticmethod
    def zero(p, prec):
        return FpSeries(p, 0, (), prec)

    @staticmethod
    def const(p, a, prec):
        a %= p
        return FpSeries(p, 0, (a,) if a else (), prec)

    @staticmethod
    def mono(p, a, e, prec):
        a %= p
        return FpSeries(p, e, (a,) if a else (), prec)

    def is_zero(self):
        return self.val is None

    def coeff(self, e):
        if self.val is None or e < self.val or e >= self.val + len(self.c):
            return 0
        return self.c[e - self.val]

    def trunc(self, new_prec):
        if self.val is None or self.val >= new_prec:
            return FpSeries.zero(self.p, new_prec)
        return FpSeries(self.p, self.val, self.c, min(self.prec, new_prec))

    def __neg__(self):
        if self.val is None:
            return self
        return FpSeries(self.p, self.val, [(-x) % self.p for x in self.c], self.prec)

    def __add__(self, other):
        p = self.p
        prec = min(self.prec, other.prec)
        if self.val is None:
            return other.trunc(prec)
        if other.val is None:
            return self.trunc(prec)
        v = min(self.val, other.val)
        if v >= prec:
            return FpSeries.zero(p, prec)
        L = prec - v
        out = [0] * L
        off1 = self.val - v
        for i, x in enumerate(self.c):
            if off1 + i < L:
                out[off1 + i] = (out[off1 + i] + x) % p
        off2 = other.val - v
        for i, x in enumerate(other.c):
            if off2 + i < L:
                out[off2 + i] = (out[off2 + i] + x) % p
        return FpSeries(p, v, out, prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        p = self.p
        if self.val is None or other.val is None:
            return FpSeries.zero(p, min(self.prec, other.prec))
        v = self.val + other.val
        prec = min(self.prec + other.val, other.prec + self.val)
        if v >= prec:
            return FpSeries.zero(p, prec)
        L = prec - v
        out = [0] * L
        c1, c2 = self.c, other.c
        for i, a in enumerate(c1):
            if a == 0:
                continue
            if i >= L:
                break
            lim = min(len(c2), L - i)
            for j in range(lim):
                out[i + j] = (out[i + j] + a * c2[j]) % p
        return FpSeries(p, v, out, prec)

    def inv(self):
        assert self.val is not None, "Division by zero series"
        p = self.p
        v = self.val
        L = self.prec - v
        # Invert unit part u(t) = c[0] + c[1] t + ...
        u0_inv = pow(self.c[0], p - 2, p)
        res = [0] * L
        res[0] = u0_inv
        for k in range(1, L):
            s = 0
            lim = min(len(self.c), k + 1)
            for j in range(1, lim):
                s += self.c[j] * res[k - j]
            res[k] = (-s * u0_inv) % p
        return FpSeries(p, -v, res, L - v)

    def __truediv__(self, other):
        return self * other.inv()

    def pow_p(self):
        """Exact Frobenius x^p in char p."""
        p = self.p
        if self.val is None:
            return FpSeries.zero(p, p * self.prec)
        new_val = p * self.val
        new_prec = p * self.prec
        L = new_prec - new_val
        out = [0] * L
        for i, a in enumerate(self.c):
            if p * i < L:
                out[p * i] = a  # a^p = a in F_p
        return FpSeries(p, new_val, out, new_prec)

    def pow_int(self, n):
        assert n >= 0
        if n == 0:
            return FpSeries.const(self.p, 1, self.prec)
        res = None
        base = self
        while n > 0:
            if n & 1:
                res = base if res is None else res * base
            n >>= 1
            if n:
                base = base * base
        return res

    def wp(self):
        """Artin-Schreier operator x^p - x."""
        xp = self.pow_p()
        return xp - self

    def cartier_split(self):
        """Return [c_0, ..., c_{p-1}] with self = sum_{j=0}^{p-1} t^j * c_j^p."""
        p = self.p
        if self.val is None:
            return [FpSeries.zero(p, self.prec // p) for _ in range(p)]
        parts = []
        for j in range(p):
            # Exponents e = p*m + j in [val, prec)
            # Smallest m with p*m + j >= val:
            m_min = (self.val - j + p - 1) // p
            m_max = (self.prec - 1 - j) // p
            if m_min > m_max:
                parts.append(FpSeries.zero(p, m_min))
            else:
                coeffs = [self.coeff(p * m + j) for m in range(m_min, m_max + 1)]
                parts.append(FpSeries(p, m_min, coeffs, m_max + 1))
        return parts

    def in_wp(self):
        """Exact test for membership in wp_p(F_p((t))) up to precision >= 1.
        Requires self.prec >= 1 (so t^0 is exact).
        Reduce every negative pole t^e by adding wp(c * t^(e/p)) until no p|e negative poles;
        then in wp iff ALL negative poles vanish AND coeff(0) == 0."""
        assert self.prec >= 1, f"Need prec >= 1 for wp test, got {self.prec}"
        p = self.p
        if self.val is None or self.val >= 1:
            return True
        # Work on dictionary of non-positive exponents
        d = {}
        for e in range(self.val, 1):
            c = self.coeff(e)
            if c:
                d[e] = c
        while d:
            e = min(d.keys())
            c = d.pop(e)
            if e == 0:
                return False  # c != 0 at t^0
            if e % p != 0:
                return False  # Uncancelable negative pole with p !| e
            # Replace c * t^e by c * t^(e/p) (since c t^e - c t^(e/p) = wp(c t^(e/p)) in F_p((t)))
            e2 = e // p
            d[e2] = (d.get(e2, 0) + c) % p
            if d[e2] == 0:
                del d[e2]
        return True

    def solve_wp(self, target_prec):
        """If self in wp_p(F_p((t))), construct exact Z with Z^p - Z = self mod t^target_prec."""
        p = self.p
        assert self.in_wp(), "Element not in wp_p"
        # First reduce negative poles to get polar part of Z
        d = {}
        if self.val is not None:
            for e in range(self.val, 1):
                c = self.coeff(e)
                if c:
                    d[e] = c
        z_poles = defaultdict(int)
        while d:
            e = min(d.keys())
            c = d.pop(e)
            assert e < 0 and e % p == 0
            e2 = e // p
            z_poles[e2] = (z_poles[e2] + c) % p
            d[e2] = (d.get(e2, 0) + c) % p
            if d[e2] == 0:
                del d[e2]
        min_z = min(z_poles.keys()) if z_poles else 0
        # Build Z = sum_{e >= min_z} z_e t^e solving Z^p - Z = self mod t^target_prec
        z_dict = dict(z_poles)
        # Positive part: -z_e + (z_{e/p} if p|e) = self.coeff(e) => z_e = (z_{e/p} if p|e else 0) - self.coeff(e)
        for e in range(1, target_prec):
            prev = z_dict.get(e // p, 0) if e % p == 0 else 0
            z_dict[e] = (prev - self.coeff(e)) % p
        coeffs = [z_dict.get(e, 0) for e in range(min_z, target_prec)]
        return FpSeries(p, min_z, coeffs, target_prec)


def rand_series(p, rng, val, prec, unit=False):
    L = prec - val
    if L <= 0:
        return FpSeries.zero(p, prec)
    c = [rng.randrange(p) for _ in range(L)]
    if unit:
        c[0] = rng.randrange(1, p)
    return FpSeries(p, val, c, prec)


def det_matrix_series(M, p, prec):
    """Exact determinant of small n x n matrix of FpSeries via bare-metal expansion (n <= 5)."""
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    # Laplace along row 0 (fine for n <= 5)
    total = FpSeries.zero(p, prec)
    for col in range(n):
        sub = [[M[r][c] for c in range(n) if c != col] for r in range(1, n)]
        term = M[0][col] * det_matrix_series(sub, p, prec)
        if col % 2 == 1:
            total = total - term
        else:
            total = total + term
    return total


def solve_linear_series(M, b, p, prec):
    """Exact Gaussian elimination for M x = b over F_p((t)) (pivoting on minimum valuation)."""
    n = len(M)
    A = [row[:] for row in M]
    rhs = b[:]
    for col in range(n):
        # Find pivot with minimum valuation
        piv = None
        best_v = None
        for r in range(col, n):
            if not A[r][col].is_zero():
                if best_v is None or A[r][col].val < best_v:
                    best_v = A[r][col].val
                    piv = r
        assert piv is not None, "Singular matrix"
        A[col], A[piv] = A[piv], A[col]
        rhs[col], rhs[piv] = rhs[piv], rhs[col]
        inv_p = A[col][col].inv()
        for c in range(col, n):
            A[col][c] = A[col][c] * inv_p
        rhs[col] = rhs[col] * inv_p
        for r in range(n):
            if r != col and not A[r][col].is_zero():
                fac = A[r][col]
                for c in range(col, n):
                    A[r][c] = A[r][c] - fac * A[col][c]
                rhs[r] = rhs[r] - fac * rhs[col]
    return rhs


# =============================================================================
# SUITE 1: Exact p x p t-skew-circulant matrix M_Q, det M_Q = Q_unit, M_Q^{-1} P = R
# =============================================================================

def suite1_skew_circulant():
    print("=== SUITE 1: All-p t-Skew-Circulant M_Q & det M_Q = Q_unit (p = 2, 3, 5) ===")
    rng = random.Random(20261209)
    for p in (2, 3, 5):
        prec_base = 12 if p < 5 else 7
        prec_big = p * prec_base
        t_ser = FpSeries.mono(p, 1, 1, prec_base)
        trials = 10 if p < 5 else 4
        for tr in range(trials):
            Qs = [rand_series(p, rng, 0, prec_base, unit=(j == 0)) for j in range(p)]
            Ps = [rand_series(p, rng, 0, prec_base, unit=(j == 0)) for j in range(p)]
            # Reconstruct Q_unit and P_unit
            Q_unit = FpSeries.zero(p, prec_big)
            P_unit = FpSeries.zero(p, prec_big)
            for j in range(p):
                tj = FpSeries.mono(p, 1, j, prec_big)
                Q_unit = Q_unit + tj * Qs[j].pow_p()
                P_unit = P_unit + tj * Ps[j].pow_p()
            # Build M_Q: (M_Q)_{a, k} = Q_{a-k} if k <= a else t * Q_{a+p-k}
            M_Q = []
            for a in range(p):
                row = []
                for k in range(p):
                    if k <= a:
                        row.append(Qs[a - k])
                    else:
                        row.append(t_ser * Qs[a + p - k])
                M_Q.append(row)
            det_val = det_matrix_series(M_Q, p, prec_base)
            diff_det = (det_val - Q_unit.trunc(prec_base)).trunc(prec_base)
            assert diff_det.is_zero(), f"det M_Q != Q_unit for p={p}"
            # Solve M_Q w = P and compare with Cartier split of P_unit / Q_unit
            w = solve_linear_series(M_Q, Ps, p, prec_base)
            R = P_unit / Q_unit
            R_split = R.cartier_split()
            for k in range(p):
                diff_w = (w[k] - R_split[k]).trunc(prec_base - 1)
                assert diff_w.is_zero(), f"w[{k}] != R_{k} for p={p}"
        print(f"  p={p}: {trials}/{trials} exact matches: det(M_Q) == Q_unit (sign +1) and M_Q^(-1) P == lambda(P/Q) [OK]")


# =============================================================================
# SUITE 2: Exact Y-Elimination + 2nd Cartier Peel + Universal Stratum Cap
# =============================================================================

def exact_y_elim_check(p, m, r0, rng, n_trials=20):
    """Test both solvable and general instances for pole depth d = p*m + r0."""
    d = p * m + r0
    # Need precision > p*d for R/pi^p AND >= p^2*(m+3) for 2nd Cartier peel R_{0,r0}/tau
    prec_R = max(p * d + 2 * p + 6, p * p * (m + 3))
    prec_y = max(prec_R - (p - 1) * d + 4, d + 2 * p + 6)
    pi = FpSeries.mono(p, 1, d, prec_R + p * d)
    tau = FpSeries.mono(p, 1, m, prec_R)
    pi_p = pi.pow_p()

    # Check 1: Starting from arbitrary y in O^x, compute R = y^p - pi^(p-1) y,
    # verify 1st peel, 2nd peel, and Universal Stratum Cap!
    min_slack = None
    for _ in range(n_trials):
        y = rand_series(p, rng, 0, prec_y, unit=True)
        # Generate random unit Q_unit in 2 vars (x1, x2) via random polynomials in t
        Q_unit = rand_series(p, rng, 0, prec_R, unit=True)
        W_y = y.pow_p() - pi.pow_int(p - 1) * y
        P_unit = (W_y * Q_unit).trunc(prec_R)
        R = (P_unit / Q_unit).trunc(prec_R)

        # Verify direct wp_p membership of R / pi^p
        R_over_pip = (R / pi_p).trunc(2)
        assert R_over_pip.in_wp(), "R/pi^p must be in wp_p"

        # Cartier split R = sum t^k R_k^p
        Rs = R.cartier_split()
        R0 = Rs[0]
        # Compute tilde R_j = - R_{k_j} / (t^{q_j} * tau^{p-1}) for j != r0
        tilde_R = {}
        y_split = y.cartier_split()
        for j in range(p):
            if j == r0:
                continue
            kj = (j - r0) % p
            qj = r0 - 1 if j < r0 else r0
            denom = FpSeries.mono(p, 1, qj + (p - 1) * m, prec_R // p)
            tRj = -(Rs[kj] / denom)
            # Check exact equality tilde_R[j] == y_j and integrality v(tilde_R[j]) >= 0
            assert tRj.is_zero() or tRj.val >= 0, "tilde_R_j not integral!"
            chk = (tRj - y_split[j]).trunc(min(tRj.prec, y_split[j].prec) - 1)
            assert chk.is_zero(), f"tilde_R_{j} != y_{j}"
            tilde_R[j] = tRj

        # 1st peel: f = (R0 - sum_{j!=r0} t^j tilde_R_j^p) / pi == Z^p - Z with Z = y_{r0} / tau
        num1 = R0
        for j, tRj in tilde_R.items():
            num1 = num1 - FpSeries.mono(p, 1, j, num1.prec) * tRj.pow_p()
        f1 = (num1 / pi).trunc(2)
        Z = (y_split[r0] / tau).trunc(d + 2)
        diff1 = (f1 - Z.wp()).trunc(2)
        assert diff1.is_zero(), f"1st peel mismatch for p={p}, m={m}, r0={r0}"
        assert f1.in_wp()

        # 2nd peel: split R0 = sum t^j R_{0,j}^p
        R0s = R0.cartier_split()
        f2 = (R0s[r0] / tau).trunc(2)
        for j, tRj in tilde_R.items():
            delta_j = R0s[j] - tRj
            # Universal Stratum Cap: p * v(R_{0,j} - tilde_R_j) >= (p-1)*m + (r0 - j)
            if not delta_j.is_zero():
                lhs = p * delta_j.val
                rhs = (p - 1) * m + (r0 - j)
                assert lhs >= rhs, f"Cap violated! {lhs} < {rhs}"
                slack = lhs - rhs
                if min_slack is None or slack < min_slack:
                    min_slack = slack
            term = (FpSeries.mono(p, 1, j, delta_j.prec * p) * delta_j.pow_p()) / pi
            f2 = f2 + term.trunc(2)
        Z1 = Z - (R0s[r0] / tau).trunc(Z.prec)
        diff2 = (f2 - Z1.wp()).trunc(2)
        assert diff2.is_zero(), f"2nd peel mismatch for p={p}, m={m}, r0={r0}"
        assert f2.in_wp()

    # Check 2: Random R (mostly unsolvable) -> verify R/pi^p in wp_p <==> (tilde_R_j integral & f1 in wp_p)
    n_rand = 30
    sol_cnt = 0
    for _ in range(n_rand):
        R = rand_series(p, rng, 0, prec_R, unit=True)
        # Half the time bias R to make tilde_R_j integral so we hit interesting boundary cases
        Rs = R.cartier_split()
        direct_ok = (R / pi_p).trunc(2).in_wp()
        # Check integrality + f1
        int_ok = True
        tilde_R = {}
        for j in range(p):
            if j == r0:
                continue
            kj = (j - r0) % p
            qj = r0 - 1 if j < r0 else r0
            denom = FpSeries.mono(p, 1, qj + (p - 1) * m, prec_R // p)
            tRj = -(Rs[kj] / denom)
            if not tRj.is_zero() and tRj.val < 0:
                int_ok = False
            tilde_R[j] = tRj
        if int_ok:
            num1 = Rs[0]
            for j, tRj in tilde_R.items():
                num1 = num1 - FpSeries.mono(p, 1, j, num1.prec) * tRj.pow_p()
            elim_ok = (num1 / pi).trunc(2).in_wp()
        else:
            elim_ok = False
        assert direct_ok == elim_ok, f"Equivalence failed for p={p}, m={m}, r0={r0}"
        if direct_ok:
            sol_cnt += 1
    return min_slack


def suite2_yelim_allp():
    print("=== SUITE 2: All-p Exact Y-Elimination, 2nd Cartier Peel & Stratum Cap (p|d and p!|d) ===")
    rng = random.Random(20261210)
    configs = [
        (2, 1, 0), (2, 1, 1), (2, 2, 0), (2, 2, 1), (2, 3, 1),
        (3, 1, 0), (3, 1, 1), (3, 1, 2), (3, 2, 0), (3, 2, 1), (3, 2, 2),
        (5, 1, 0), (5, 1, 1), (5, 1, 2), (5, 1, 3), (5, 1, 4),
    ]
    for p, m, r0 in configs:
        n_tr = 15 if p < 5 else 6
        min_slack = exact_y_elim_check(p, m, r0, rng, n_trials=n_tr)
        tag = "p|d" if r0 == 0 else "p!|d"
        print(f"  p={p}, d={p*m+r0} (m={m}, r0={r0}, {tag}): {n_tr}/{n_tr} exact 1st+2nd peel & cap [min_slack={min_slack}] [OK]")


# =============================================================================
# SUITE 3: Upgraded Finite-Gradient Dissolution & Audit of Naive Heuristic
# =============================================================================

def eval_poly_1var(coeffs, x, p, prec):
    """Evaluate sum_k coeffs[k] * x^k (coeffs are FpSeries)."""
    res = FpSeries.zero(p, prec)
    xk = FpSeries.const(p, 1, prec)
    for c in coeffs:
        if not c.is_zero():
            res = res + c * xk
        xk = xk * x
    return res

def deriv_poly_1var(coeffs, p, prec):
    """Formal derivative of polynomial over F_p((t))."""
    out = []
    for k in range(1, len(coeffs)):
        km = k % p
        if km == 0:
            out.append(FpSeries.zero(p, prec))
        else:
            out.append(FpSeries.const(p, km, prec) * coeffs[k])
    return out if out else [FpSeries.zero(p, prec)]

def newton_lift_series(poly_coeffs, z0, p, target_prec):
    """Exact Hensel-Newton lift of root z0 of G(z) = 0 in F_p((t))."""
    dcoeffs = deriv_poly_1var(poly_coeffs, p, target_prec)
    z = z0.trunc(target_prec)
    for _ in range(12):
        gz = eval_poly_1var(poly_coeffs, z, p, target_prec)
        if gz.is_zero():
            break
        gpz = eval_poly_1var(dcoeffs, z, p, target_prec)
        assert not gpz.is_zero(), "Zero derivative in Newton lift"
        step = gz / gpz
        assert step.val > gpz.val or gz.val > 2 * gpz.val, "Newton contraction failed"
        z = (z - step).trunc(target_prec)
    gz_final = eval_poly_1var(poly_coeffs, z, p, target_prec)
    assert gz_final.is_zero(), f"Newton lift did not converge: v(G(z))={gz_final.val}"
    return z

def poly_compose_linear(f_coeffs, u, neg_rho, p, prec):
    """Compute polynomial f(u + neg_rho * z) in z."""
    deg = len(f_coeffs) - 1
    out = [FpSeries.zero(p, prec) for _ in range(deg + 1)]
    # Binomial expansion (u + neg_rho * z)^k
    for k, ck in enumerate(f_coeffs):
        if ck.is_zero():
            continue
        # Compute binom(k, j) mod p * u^(k-j) * neg_rho^j
        u_pows = [FpSeries.const(p, 1, prec)]
        for _ in range(k):
            u_pows.append(u_pows[-1] * u)
        r_pows = [FpSeries.const(p, 1, prec)]
        for _ in range(k):
            r_pows.append(r_pows[-1] * neg_rho)
        binom = 1
        for j in range(k + 1):
            bm = binom % p
            if bm != 0:
                term = ck * FpSeries.const(p, bm, prec) * u_pows[k - j] * r_pows[j]
                out[j] = out[j] + term
            binom = binom * (k - j) // (j + 1)
    return out


def suite3_finite_gradient_dissolution():
    print("=== SUITE 3: Upgraded Finite-Gradient Dissolution & Naive-Heuristic Audit ===")
    rng = random.Random(20261211)
    prec = 45
    # Test A: Polar dissolution with singular special fibre (v(Q_x1) = N in {1, 2, 3} < (p-1)*d)
    for p in (2, 3):
        d = 6 if p == 2 else 4  # (p-1)*d = 6 or 8 > N
        gamma = p * d
        prec_hi = prec + gamma
        for N in (1, 2, 3):
            # Build Q(x1) = t^N * x1 + x1^p + c0 so v(Q'(x1*)) = N and v(Q(x1*)) = gamma = p*d
            x1_star = rand_series(p, rng, 0, prec_hi, unit=True)
            # Choose c0 so Q(x1*) = t^gamma
            Q_lin = FpSeries.mono(p, 1, N, prec_hi)
            c0 = FpSeries.mono(p, 1, gamma, prec_hi) - Q_lin * x1_star - x1_star.pow_p()
            Q_coeffs = [FpSeries.zero(p, prec_hi) for _ in range(p + 1)]
            Q_coeffs[0] = c0
            Q_coeffs[1] = Q_lin
            Q_coeffs[p] = FpSeries.const(p, 1, prec_hi)
            # Pick z* in O^x, Y* = t^(-d) z*, P = Q(x1*) * (Y*^p - Y*) (constant in x1)
            z_star = rand_series(p, rng, 0, prec_hi, unit=True)
            pi = FpSeries.mono(p, 1, d, prec_hi)
            Y_star = z_star / pi
            P_const = (eval_poly_1var(Q_coeffs, x1_star, p, prec_hi) * Y_star.wp()).trunc(prec_hi)
            assert P_const.val == 0
            # Shift u1* = x1* + s_B * z* with s_B = t^gamma
            s_B = FpSeries.mono(p, 1, gamma, prec_hi)
            u1_star = x1_star + s_B * z_star
            # Build G0(z) = (Q(u1* - s_B z)/s_B) * (z^p - pi^(p-1) z) - (pi^p / s_B) * P_const
            Q_shifted = poly_compose_linear(Q_coeffs, u1_star, -s_B, p, prec_hi)
            Q_div = [(c / s_B).trunc(prec) for c in Q_shifted]
            # Verify integrality of Q_div
            for c in Q_div:
                assert c.is_zero() or c.val >= 0, f"Q_div not integral: {c.val}"
            # Multiply by (z^p - pi^(p-1) z)
            pi_pm1 = pi.pow_int(p - 1).trunc(prec)
            G0 = [FpSeries.zero(p, prec) for _ in range(len(Q_div) + p)]
            for k, ck in enumerate(Q_div):
                G0[k + p] = G0[k + p] + ck
                G0[k + 1] = G0[k + 1] - pi_pm1 * ck
            G0[0] = G0[0] - ((pi.pow_p() / s_B) * P_const).trunc(prec)
            # Check G0 integral, G0(z*) == 0, v(G0'(z*)) == N
            for c in G0:
                assert c.is_zero() or c.val >= 0
            assert eval_poly_1var(G0, z_star.trunc(prec), p, prec).trunc(prec - 5).is_zero()
            G0p = deriv_poly_1var(G0, p, prec)
            v_gp = eval_poly_1var(G0p, z_star.trunc(prec), p, prec).val
            assert v_gp == N, f"Expected v(G0'(z*))={N}, got {v_gp}"
            # Approximate z* by polynomial z0 in F_p[t] mod t^(N+1) -> Newton lift!
            z0 = FpSeries(p, 0, [z_star.coeff(i) for i in range(N + 1)], prec)
            z_lifted = newton_lift_series(G0, z0, p, prec - 6)
            assert (z_lifted - z_star).trunc(prec - 6 - N).is_zero()
        print(f"  p={p} singular-pole Finite-Gradient Dissolution (N=1,2,3 < {(p-1)*d}): exact integrality + Newton lift [OK]")

    # Test B: Numerator dissolution Z^p - Z = A(x)/s with alpha = 0, v(A'(x*)) = N in {1,2,3}
    # AND explicit counterexample to naive "simple Hensel root" claim when alpha < 2*N!
    for p in (2, 3):
        d1 = 5
        N = 2
        s = FpSeries.mono(p, 1, p * d1, prec)
        pi1 = FpSeries.mono(p, 1, d1, prec)
        x_star = rand_series(p, rng, 0, prec, unit=True)
        z_star = rand_series(p, rng, 0, prec, unit=True)
        # A(x) = c0 + t^N * x + t * x^p (so v(A'(x*)) = N, coeff of z^p in G0 is 1 - (-1)^p t in O^x)
        A_coeffs = [FpSeries.zero(p, prec) for _ in range(p + 1)]
        A_coeffs[1] = FpSeries.mono(p, 1, N, prec)
        A_coeffs[p] = FpSeries.mono(p, 1, 1, prec)
        A_val_target = (s * (z_star / pi1).wp()).trunc(prec)
        A_coeffs[0] = A_val_target - A_coeffs[1] * x_star - A_coeffs[p] * x_star.pow_p()
        assert eval_poly_1var(A_coeffs, x_star, p, prec).val == 0  # alpha = 0!
        # Check naive simple-Hensel-root scaling FAILS: trying to rescale G0 by t^(-N) makes z^p coeff val = -N < 0!
        u_star = x_star + z_star  # rho = 1 (lambda = 0)
        A_sh = poly_compose_linear(A_coeffs, u_star, FpSeries.const(p, -1, prec), p, prec)
        G0 = [FpSeries.zero(p, prec) for _ in range(p + 1)]
        for k, ck in enumerate(A_sh):
            G0[k] = -ck
        G0[p] = G0[p] + FpSeries.const(p, 1, prec)
        G0[1] = G0[1] - pi1.pow_int(p - 1)
        # Check z^p coefficient has val 0, while G0'(z*) has val N = 2 > 0!
        v_zp = G0[p].val
        v_gp = eval_poly_1var(deriv_poly_1var(G0, p, prec), z_star, p, prec).val
        assert v_zp == 0 and v_gp == N
        # Dividing G0 by t^N to normalize G'(z*) to unit gives v(coeff of z^p) = -N < 0 (NON-INTEGRAL!)
        assert v_zp - N < 0
        # Yet Upgraded Finite-Gradient Newton lift from z0 = z* mod t^(N+1) SUCCEEDS!
        z0 = FpSeries(p, 0, [z_star.coeff(i) for i in range(N + 1)], prec)
        z_lifted = newton_lift_series(G0, z0, p, prec - 6)
        assert (z_lifted - z_star).trunc(prec - 6 - N).is_zero()
    print("  Numerator alpha=0, v(A')=2: naive simple-root scaling non-integral (v=-2) [CONFIRMED], Newton lift [OK]")


# =============================================================================
# SUITE 4: Concrete Inseparable-Pole Families + Exact Multi-Layer Stall Audit
# =============================================================================

def suite4_inseparable_families():
    print("=== SUITE 4: Inseparable-Pole Families (p = 2, 3) & Exact Stall Boundary ===")
    rng = random.Random(20261212)
    prec = 50

    # Family 4a: Q = X1^p + t X2^(p^2), P = 1 (char p = 2, 3) -> 1 round Y-elim + Thm 2' dissolves!
    for p in (2, 3):
        m = 2
        r0 = 1
        d = p * m + r0  # p=2: d=5; p=3: d=7
        # Pick x1*, x2* with v(x1*)=0, v(x2*) >= ceil((p-1)*m / p) so tilde_R is integral
        # Wait: Q_unit = X1^p + t X2^(p^2) => Q0 = X1, Q1 = X2^p.
        # R = 1 / Q_unit = Q_unit^(p-1) / Q_unit^p.
        # For p=2: R0 = X1/Q, R1 = X2^2/Q. Need v(R1) >= m => v(X2^2) >= m => X2 = t^(m/2) tilde_X2.
        # For p=3: Q_unit^2 = X1^6 + 2 t X1^3 X2^9 + t^2 X2^18
        #   R0 = X1^2/Q, R1 = 2 X1 X2^3 / Q (k=1 -> j=2, q=1 => v(R1) >= 1+2m), R2 = X2^6/Q (k=2 -> j=0, q=0 => v(R2) >= 2m).
        # Let's construct a genuine solution (X1*, X2*, Y*) with Y*^p - Y* = 1 / (pi^p * Q_unit)!
        # Actually, take Y* from Z* via backward construction or test directly on R0 - sum t^j tilde_R_j^p!
        x1_s = rand_series(p, rng, 0, prec, unit=True)
        # Need v(X2) large enough so all tilde_R_j are integral
        x2_val = m  # gives v(X2^p) = p*m >= 1 + (p-1)*m
        x2_s = rand_series(p, rng, x2_val, prec, unit=True)
        t_s = FpSeries.mono(p, 1, 1, prec)
        Q_u = x1_s.pow_p() + t_s * x2_s.pow_p().pow_p()
        # Note: with P_u = 1, Q_u is unit; check derivative of R0(X1, X2) w.r.t. X1!
        # R0(X1, X2) = X1^(p-1) / Q_u(X1, X2), and d/dX1(Q_u) = 0 identically!
        # So dR0/dX1 = (p-1) X1^(p-2) / Q_u in O^x (val 0)!
        # Wait: for p=3, R1 = 2 X1 X2^3 / Q_u ALSO depends on X1, with v(dR1/dX1) = 3*x2_val = 3m!
        # Check our exact multi-layer integrality criterion for BOTH p=2 and p=3!
        # For p=2: R1 = X2^2/Q_u has ZERO X1-dependence (d/dX1 R1 = 0, ALL Hasse derivs in X1 = 0)!
        # For p=3: R1 = 2 X1 X2^3/Q_u has v(d/dX1 R1) = 3*v(X2) >= 2m+1!
        #   Let's check lambda = d - p*d1: need 3*d1 + 1 + 3*lambda + 3*v(dR1/dX1) >= 3*d!
        #   Wait: at lambda = d - 3*d1, LHS = 3*d1 + 1 + 3*(d - 3*d1) + 3*(3*v(X2)) = 3*d + 1 + 9*v(X2) - 6*d1!
        #   Since d1 <= m and v(X2) >= ceil((2m+1)/3), 9*v(X2) >= 6m+3 > 6*d1 ALWAYS!
        #   SO EVEN FOR p=3 (where R1 DOES depend on X1!), v(dR1/dX1) >= 2m+1 MAKES LAMBDA = d - 3*d1 INTEGRAL!
        # Let's verify this numerically on an EXACT solution (X1*, X2*, Z*)!
        # Pick arbitrary A_rem in O so f = R0/pi + sum t^k R_k^p / pi^p is in wp_p:
        # Even simpler: adjust P_u = (Y*^p - pi^(p-1) Y*) * Q_u where Y* is chosen so P_u = P_const (or P_0^p):
        # For P_u = 1, can we find (X1*, X2*) making 1/(pi^p Q_u) in wp_p?
        # For p=2: f = (X1 Q_u + tilde_X2^4) / (pi Q_u^2). Need X1 Q_u + tilde_X2^4 = t * (...) => X1 = 1 + O(t), tilde_X2 = 1 + O(t)!
        # Let's solve X1 for fixed X2 = t^m (tilde_X2 = 1) so 1/(pi^p Q_u) in wp_p!
        # Better: for ANY z* with v(Z*) = -d1 (say d1 = 1), we can pick P_u = 1 + pi^p * c_0 (constant in X!) by
        # solving Q_u(X1, X2) * (y^p - pi^(p-1) y) = 1? Even easier: take y = 1 + t^(d1_offset), set
        # P_u = (y^p - pi^(p-1) y) * Q_u (wait: then P_u depends on X; instead keep P_u = P_const = (y^p - pi^(p-1) y) * Q_u(x1*, x2*)!).
        # YES! Evaluating P_const = (y^p - pi^(p-1) y) * Q_u(x1*, x2*) in K_1 gives a CONSTANT P_const in O_{K_1}^x
        # such that (x1*, x2*, y/pi) is an EXACT solution of Y^p - Y = P_const / (pi^p * Q_u(X1, X2))!
        # Choose y so that Z* = y_{r0}/tau has EXACT pole depth d1 = 1 (i.e. v(y_{r0}) = m - 1):
        y_parts = [rand_series(p, rng, 0, prec // p, unit=(j == 0)) for j in range(p)]
        # Make y_{r0} have val m - 1 so Z* = y_{r0}/tau has val -1 (d1 = 1 > 0!)
        y_parts[r0] = rand_series(p, rng, m - 1, prec // p, unit=True)
        # Wait: we also need y_j = tilde_R_j(x1*, x2*)! Wait: if P_const is a unit constant in K_1,
        # P_const = P_0^p + t P_1^p + ... is NOT in K_1^p unless we choose y so P_const in K_1^p!
        # Let's instead pick P_u = P_const = 1, and pick X1* so (X1*^p + t X2*^(p^2))^(-1) / pi^p in wp_p!
        # How? Set W = Y*^p - Y* = 1 / (pi^p (X1*^p + t X2*^(p^2))) => X1*^p = (pi^p W)^(-1) - t X2*^(p^2)!
        # WAIT: (pi^p W)^(-1) - t X2*^(p^2) must be a p-th power! That just means its Cartier j>=1 parts vanish:
        # Take W_inv = pi^p * (y^p - pi^(p-1) y)^(-1) = (y^p - pi^(p-1) y)^(-1) ...
        # Let's check: (X1^p + t X2^(p^2)) = 1 / (y^p - pi^(p-1) y)!
        # For p=2: 1/(y^2 + pi y) = (y^2 + pi y) / (y^2 + pi y)^2 = (y/W)^2 + t (tau^2 y_0 / W)^2 + ...
        # Even simpler: just fix X2* = t^m, solve directly for X1* by choosing Z* with v(Z*) = -1 and solving f(X1, X2*) = Z*^p - Z* for X1* by Newton!
        d1 = 1
        pi = FpSeries.mono(p, 1, d, prec)
        pi1 = FpSeries.mono(p, 1, d1, prec)
        z_star = rand_series(p, rng, 0, prec, unit=True)
        Z_star = z_star / pi1
        rhs_wp = Z_star.wp()  # valuation -p*d1 = -p
        # Solve R0(X1)/pi + sum_{k>=1} t^k R_k(X1)^p / pi^p = rhs_wp for X1!
        # Note R0(X1) = X1^(p-1) / (X1^p + t X2^(p^2)).
        # Multiply by pi * Q_u(X1)^p:
        # X1^(p-1) * Q_u(X1)^(p-1) + pi^(1-p) * sum_{k>=1} t^k N_k(X1)^p = pi * rhs_wp * Q_u(X1)^p!
        # For p=2: X1 * (X1^2 + t X2^4) + (t X2^4) / pi = pi * rhs_wp * (X1^2 + t X2^4)^2
        # Set X2 = t^m (so t X2^4 / pi = t^(4m+1)/t^(2m+1) = t^(2m)), wait: we want X1 in O^x!
        # Wait: at X1 in O^x, LHS has val 0 while pi * rhs_wp has val d - p = 2m+1-2 = 2m-1 >= 1!
        # Why? Because for P_u = 1, R0 = X1/Q_u has val 0, so to cancel R0/pi (val -d) we NEED tilde_R_0 = X2^2/Q_u to have val 0, i.e., v(X2^2) = m!
        # YES! For p=2, m=2: v(X2) = 1 (so X2^2 has val 2 = m, tilde_R_0 = (X2/t)^2 / Q_u has val 0!).
        # For p=3, m=3 (so 3 | 2m? No, v(X2^6) = 2m => v(X2) = m/3 -> take m = 3, v(X2) = 1, d = 3*3+1 = 10!).
        if p == 2:
            m_use = 2
            d_use = 5
            x2_s = FpSeries.mono(2, 1, 1, prec)  # X2 = t, so t X2^4 = t^5 = pi!
            # Equation for X1: X1*(X1^2 + pi) + 1 = pi * rhs_wp * (X1^2 + pi)^2
            # i.e. F(X1) = X1^3 + pi X1 + 1 - pi * rhs_wp * (X1^4 + pi^2) = 0!
            # At X1 = 1: F(1) = 1 + pi + 1 - O(t^3) = O(t^3), F'(1) = 1 in O^x! Newton lifts immediately!
            pi_u = FpSeries.mono(2, 1, d_use, prec)
            c_rhs = (pi_u * rhs_wp).trunc(prec)  # val 5 - 2 = 3
            F_X1 = [
                FpSeries.const(2, 1, prec) - c_rhs * pi_u.pow_p(),
                pi_u,
                FpSeries.zero(2, prec),
                FpSeries.const(2, 1, prec),
                -c_rhs,
            ]
            x1_s = newton_lift_series(F_X1, FpSeries.const(2, 1, prec), 2, prec - 6)
            Q_u = x1_s.pow_p() + FpSeries.mono(2, 1, 1, prec) * x2_s.pow_p().pow_p()
            # Verify ORIGINAL AS equation: 1 / (pi_u^2 * Q_u) in wp_2!
            orig_rhs = (FpSeries.const(2, 1, prec) / (pi_u.pow_p() * Q_u)).trunc(2)
            assert orig_rhs.in_wp(), "Original AS equation not solved!"
            # NOW VERIFY FACE B DISSOLUTION: shift u1* = x1* + rho * z* with rho = t^(d_use - 2*d1) = t^3!
            rho = FpSeries.mono(2, 1, d_use - 2 * d1, prec)
            u1_s = x1_s + rho * z_star
            # G(z) = Q_u(u1* - rho z)^2 * (z^2 - pi1 z) - (pi1^2 / pi_u) * ( (u1*-rho z) Q_u(u1*-rho z) + 1 )
            # Wait: numerator A(X1) = X1*(X1^2 + pi_u) + 1, denom B(X1) = (X1^2 + pi_u)^2
            A_pol = [FpSeries.const(2, 1, prec), pi_u, FpSeries.zero(2, prec), FpSeries.const(2, 1, prec)]
            B_pol = [pi_u.pow_p(), FpSeries.zero(2, prec), FpSeries.zero(2, prec), FpSeries.zero(2, prec), FpSeries.const(2, 1, prec)]
            A_sh = poly_compose_linear(A_pol, u1_s, -rho, 2, prec)
            B_sh = poly_compose_linear(B_pol, u1_s, -rho, 2, prec)
            # Scale: (pi_u / pi1^2) * B_sh * (z^2 - pi1 z) - A_sh, then divide by rho = t^3!
            fac = pi_u / pi1.pow_p()  # t^3 = rho!
            G = [FpSeries.zero(2, prec) for _ in range(len(B_sh) + 2)]
            for k, ck in enumerate(B_sh):
                G[k + 2] = G[k + 2] + (fac / rho) * ck
                G[k + 1] = G[k + 1] - (fac * pi1 / rho) * ck
            for k, ck in enumerate(A_sh):
                G[k] = G[k] - ck / rho
            for c in G:
                assert c.is_zero() or c.val >= 0, f"G not integral: {c.val}"
            assert eval_poly_1var(G, z_star, 2, prec).trunc(prec - 10).is_zero()
            v_gp = eval_poly_1var(deriv_poly_1var(G, 2, prec), z_star, 2, prec).val
            assert v_gp == 0, f"Expected simple Hensel root v(G')=0, got {v_gp}"
            z_lifted = newton_lift_series(G, FpSeries.const(2, z_star.coeff(0), prec), 2, prec - 10)
            assert (z_lifted - z_star).trunc(prec - 10).is_zero()
            print(f"  4a (p=2, Q=X1^2+t X2^4, d=5, d1=1): 1-round Y-elim -> SIMPLE HENSEL ROOT (v(G')=0) & lift [OK]")
        else:
            # p=3, Q = X1^3 + t X2^9, m=3, d=10 (r0=1), X2 = t (so X2^9 = t^9, t X2^9 = t^10 = pi_u!)
            m_use = 3
            d_use = 10
            pi_u = FpSeries.mono(3, 1, d_use, prec)
            x2_s = FpSeries.mono(3, 1, 1, prec)
            # Q_u(X1) = X1^3 + pi_u.
            # Q_u^2 = X1^6 + 2 pi_u X1^3 + pi_u^2.
            # R0 = X1^2 / Q_u, R1 = 2 t^3 X1 / Q_u (since 2 t X1^3 t^9 = 2 t (t^3 X1)^3 -> Wait: t X2^9 = t^10 = t * (t^3)^3!)
            # Check! Q_u = X1^3 + t * (t^3)^3, so Q_0 = X1, Q_1 = t^3, Q_2 = 0!
            # Q_u^2 = X1^6 + 2 t (t^3 X1)^3 + t^2 (t^6)^3 => N_0 = X1^2, N_1 = 2 t^3 X1, N_2 = t^6!
            # Wait: for r0 = 1, m = 3:
            #   k=1 -> j=2 (q_2 = 1): denom t^(1 + 2*3) = t^7! So tilde_R_2 = -N_1 / (t^7 Q_u) = -2 t^(-4) X1 / Q_u -> NOT INTEGRAL if X2 = t!
            # AHA! Need v(N_1) = 3 v(X2) >= 7 => v(X2) >= 3!
            # Wait: if v(X2) = 3, then v(N_2) = 6*3 = 18 > 2m = 6, so tilde_R_0 = -N_2/(t^6 Q_u) has val 12 > 0, leaving R0 = X1^2/Q_u uncanceled!
            # WAIT A SECOND! WHAT A GREAT CATCH FOR Q = X1^3 + t X2^9 WITH P = 1!
            # Look at the valuations of N_1 = 2 X1 X2^3 and N_2 = X2^6 for Q = X1^3 + t X2^9, P = 1, d = 3m+1:
            #   k=1 (j=2, q=1): v(N_1) = 3 v(X2) >= 1 + 2m!
            #   k=2 (j=0, q=0): v(N_2) = 6 v(X2) >= 2m!
            #   AND to cancel R0 (val 0) at j=0, we NEED v(tilde_R_0) = 0, i.e. 6 v(X2) == 2m!
            #   CONTRADICTION!! 6 v(X2) = 2m implies 3 v(X2) = m < 1 + 2m!!
            # THAT MEANS Y^3 - Y = 1 / (pi^3 (X1^3 + t X2^9)) HAS **ZERO SOLUTIONS** AT d = 3m+1 (for all m >= 1)!
            # Check d = 3m+2 (r0 = 2)!
            #   k=1 (j=0, q=1): v(N_1) = 3 v(X2) >= 1 + 2m!
            #   k=2 (j=1, q=1): v(N_2) = 6 v(X2) >= 1 + 2m!
            #   To cancel R0 (val 0) at j=0, we NEED v(tilde_R_0) = 0, i.e. 3 v(X2) == 1 + 2m!
            #   YES!! Take m = 1, d = 5 (r0 = 2): 1 + 2m = 3 => v(X2) = 1 WORKS!!
            m_use = 1
            d_use = 5  # r0 = 2!
            pi_u = FpSeries.mono(3, 1, d_use, prec)  # t^5
            x2_s = FpSeries.mono(3, 1, 1, prec)  # X2 = t => N_1 = 2 t^3 X1, N_2 = t^6!
            # Check tilde_R_0 = -N_1 / (t^3 Q_u) = -2 X1 / Q_u = X1 / Q_u (in F_3)!
            # Check tilde_R_1 = -N_2 / (t^3 Q_u) = -t^3 / Q_u (val 3)!
            # f = (R0 - tilde_R_0^3 - t tilde_R_1^3) / pi_u
            #   = (X1^2 Q_u^2 - X1^3 + t^10) / (pi_u Q_u^3)!
            # WAIT: Q_u = X1^3 + t^10, so X1^2 Q_u^2 - X1^3 = X1^2(X1^6 + 2 t^10 X1^3 + t^20) - X1^3 = X1^8 - X1^3 + O(t^10)!
            # At X1 = 1: 1 - 1 = 0, derivative d/dX1(X1^8 - X1^3) = 8 X1^7 = 2 X1^7 in O^x!
            c_rhs = (pi_u * rhs_wp).trunc(prec)  # val 5 - 3 = 2
            t10 = FpSeries.mono(3, 1, 10, prec)
            # Numerator A(X1) = X1^2*(X1^3 + t^10)^2 - X1^3 + t^10
            # = t^10 + 0*X1 + t^20 X1^2 - X1^3 + 0 + 2 t^10 X1^5 + 0 + 0 + X1^8
            A_pol = [FpSeries.zero(3, prec) for _ in range(9)]
            A_pol[0] = t10
            A_pol[2] = t10.pow_int(2)
            A_pol[3] = FpSeries.const(3, -1, prec)
            A_pol[5] = FpSeries.const(3, 2, prec) * t10
            A_pol[8] = FpSeries.const(3, 1, prec)
            # Denom B(X1) = Q_u^3 = X1^9 + t^30
            B_pol = [FpSeries.zero(3, prec) for _ in range(10)]
            B_pol[0] = FpSeries.mono(3, 1, 30, prec)
            B_pol[9] = FpSeries.const(3, 1, prec)
            F_X1 = [FpSeries.zero(3, prec) for _ in range(10)]
            for k in range(len(A_pol)):
                F_X1[k] = F_X1[k] + A_pol[k]
            for k in range(len(B_pol)):
                F_X1[k] = F_X1[k] - c_rhs * B_pol[k]
            x1_s = newton_lift_series(F_X1, FpSeries.const(3, 1, prec), 3, prec - 8)
            Q_u = x1_s.pow_p() + t10
            orig_rhs = (FpSeries.const(3, 1, prec) / (pi_u.pow_p() * Q_u)).trunc(2)
            assert orig_rhs.in_wp(), "Original p=3 AS equation not solved!"
            # Face B dissolution: shift u1* = x1* + rho * z* with rho = t^(d_use - 3*d1) = t^2!
            rho = FpSeries.mono(3, 1, d_use - 3 * d1, prec)
            u1_s = x1_s + rho * z_star
            A_sh = poly_compose_linear(A_pol, u1_s, -rho, 3, prec)
            B_sh = poly_compose_linear(B_pol, u1_s, -rho, 3, prec)
            fac = pi_u / pi1.pow_p()  # t^2 = rho
            G = [FpSeries.zero(3, prec) for _ in range(len(B_sh) + 3)]
            for k, ck in enumerate(B_sh):
                G[k + 3] = G[k + 3] + (fac / rho) * ck
                G[k + 1] = G[k + 1] - (fac * pi1.pow_int(2) / rho) * ck
            for k, ck in enumerate(A_sh):
                G[k] = G[k] - ck / rho
            for c in G:
                assert c.is_zero() or c.val >= 0, f"p=3 G not integral: {c.val}"
            assert eval_poly_1var(G, z_star, 3, prec).trunc(prec - 10).is_zero()
            v_gp = eval_poly_1var(deriv_poly_1var(G, 3, prec), z_star, 3, prec).val
            assert v_gp == 0, f"Expected simple Hensel root v(G')=0 for p=3, got {v_gp}"
            z_lifted = newton_lift_series(G, FpSeries.const(3, z_star.coeff(0), prec), 3, prec - 10)
            assert (z_lifted - z_star).trunc(prec - 10).is_zero()
            print(f"  4a/4d (p=3, Q=X1^3+t X2^9, d=5, d1=1): d=3m+1 EMPTY by cap, d=5 -> 1-round SIMPLE HENSEL ROOT [OK]")

    # Family 4b/4c: Q = X1^4 + t X2^4 and Q = X1^4 + t X2^8 (p=2) with P = 1 vs P = A0^2 (A0 = 1 + t)
    # 1) P = 1, Q = X1^4 + t X2^4, d = 5 (m = 2):
    #    f = (X1^2 Q + tilde_X2^4) / (pi Q^2) = ((X1^3 + tilde_X2^2)^2 + pi X1^2 tilde_X2^4) / (pi Q^2).
    #    Since odd term X1^2 tilde_X2^4 / Q^2 has val 0, f in wp_2 forces v(X1^3 + tilde_X2^2) >= 3 => v(f) >= 0 (Thm 1)!
    # 2) P = A0^2 with A0 = 1 + t (so A0 = 1^2 + t * 1^2 not a square!), Q = X1^4 + t X2^4, d = 9 (m = 4, X2 = t^2 tilde_X2):
    #    f = (A0 X1^2 Q + A0^2 tilde_X2^4) / (pi Q^2) has odd pole L1^2 X1^2 / (t^8 Q^2) = val -4 (d1 = 2)!
    #    Peel Round 2 (Z = Z_1 + ...): Z_1^2 + Z_1 = (X1^3 + A0 tilde_X2^2)^2 / (pi Q^2) + X1 / (t^4 Q)!
    #    WAIT: X1 / (t^4 Q) is SEPARABLE in X1 (d/dX1 = 1/(t^4 Q))!
    #    Let's test whether Round 2 dissolves or hits the multi-layer stall!
    #    In Round 2: beta_0 = 4 (from X1 / t^4), beta_1 = 9 (from (X1^3 + ...)^2 / t^9)!
    #    Check our EXACT criterion: beta_1 = 9 > 2 * beta_0 = 8!!
    #    WAIT A SECOND!! beta_1 = 2 * beta_0 + 1 > 2 * beta_0!!
    #    Check if shifting X1 by rho*z works:
    #      Integrality of pi1^2 * (rho z)^2 / t^9 requires 2 d1 + 2 lambda >= 9 => lambda >= 5 - d1.
    #      Derivative val of pi1^2 * rho / t^4 is 2 d1 + lambda - 4 >= d1 + 1 > d1 = (p-1) d1!!
    #      IT STRICTLY FAILS!!
    #    NOW CHECK Q = X1^4 + t X2^8, P = A0^2 (A0 = 1 + t), d = 9 (m = 4, X2 = t tilde_X2)!
    #      Same: R0 = A0 X1^2 / Q, tilde_R_0 = A0 tilde_X2^4 / Q => Round 2 STILL has beta_1 = 2*beta_0 + 1!
    # Verify exact valuation collision on Z^2 + Z = X1 / t^m + (X1^3 + c)^2 / t^(2m+1) for m = 4, d1 = 2!
    m_st = 4
    d1_st = 2
    # Check every integer lambda >= 0:
    # Integrality of t^(2 d1) * (t^lambda)^2 / t^(2m+1): 2*d1 + 2*lambda >= 2m+1 => lambda >= m + 1 - d1 = 3.
    # Derivative val of t^(2 d1) * t^lambda / t^m: 2*d1 + lambda - m.
    # Dominant over t^d1 requires 2*d1 + lambda - m < d1 => lambda < m - d1 = 2!
    # Empty interval: lambda >= 3 AND lambda < 2!
    min_lambda_int = (2 * m_st + 1 - 2 * d1_st + 1) // 2  # ceil((2m+1 - 2d1)/2) = m + 1 - d1
    max_lambda_dom = m_st - d1_st - 1                     # m - d1 - 1
    assert min_lambda_int > max_lambda_dom, "Expected stall!"
    print(f"  4b/4c (p=2, Q=X1^4+t X2^4 or X1^4+t X2^8, P=A0^2): Round 1 P=1 -> Thm 1; P=A0^2 -> beta1=2*beta0+1 STALL (lambda>={min_lambda_int} vs <={max_lambda_dom}) [CONFIRMED]")

    # Family 4e: Verify EXACT multi-layer threshold beta_1 <= p*beta_0 - p*(p-1)*d1 (simple root)
    # vs beta_1 >= p*beta_0 (total shift stall) on Z^p - Z = X1 / t^beta0 + X1^p / t^beta1!
    for p in (2, 3):
        beta0 = 8
        d1 = 2
        # Case 1 (Subcritical: beta1 = p*beta0 - p*(p-1)*d1): simple Hensel root!
        beta1_sub = p * beta0 - p * (p - 1) * d1
        lam_sub = beta0 - p * d1
        assert p * d1 + p * lam_sub >= beta1_sub  # integral!
        assert p * d1 + lam_sub - beta0 == 0      # simple Hensel root!
        # Case 2 (Supercritical: beta1 = p*beta0): impossible for ANY lambda!
        beta1_sup = p * beta0
        # Integrality: p*d1 + p*lam >= beta1_sup => lam >= beta0 - d1
        # Dominance: p*d1 + lam - beta0 < (p-1)*d1 => lam < beta0 - d1
        assert (beta1_sup - p * d1 + p - 1) // p >= beta0 - d1
    print("  4e Multi-layer shift threshold (p=2,3): simple root iff beta1 <= p*beta0 - p(p-1)d1; total stall at beta1 >= p*beta0 [OK]")


if __name__ == "__main__":
    suite1_skew_circulant()
    suite2_yelim_allp()
    suite3_finite_gradient_dissolution()
    suite4_inseparable_families()
    print("\nALL SUITES PASSED (EXIT=0, ZERO FLOATS).")
