#!/opt/homebrew/bin/python3
"""
Probe 4B — Non-Standard Shallow-Window d = 1 Haar-Measure Lab.

Tests what ACTUALLY happens INSIDE Theorem 4A's shallow conductor window
    0 < M_lock(f) <= C_0(d, p) * c
for Artin-Schreier extensions L'_m = F_p((t))(y), y^p - y = t^{-m} (p ∤ m),
with trace conductor c = ceil((p-1)*m/p), as m grows:
  - p = 2: m in {3, 5, 7, 9, 11, 15}  (c = 2, 3, 4, 5, 6, 8)
  - p = 3: m in {2, 4, 5, 7, 8}      (c = 2, 3, 4, 5, 6)
plus a two-step tower e = p^2 = 4 test!

Experiments:
  1. Exact F_p-rank (hence exact mu = p^{-rank}) for LINEAR maps W -> alpha * W mod wp(L'_m)
     across all adversarial families:
       - alpha = t^{-M} (Tr = 0, aligned with ker(K/wp -> L'/wp) = <t^{-m}>)
       - alpha = t^{-M} y^r (1 <= r < p)
       - alpha = pi^{-A} (both p ∤ A and p | A)
       - alpha = wp(pi^{-R}) = pi^{-pR} - pi^{-R} (alpha in wp(L'_m) itself!)
       - alpha = t^{-m} + pi^{-pM} and Tr=0 linear combinations
  2. EXHAUSTIVE GLOBAL MINIMUM RANK over ALL alpha in L'_m with fixed v_pi(alpha) = -A
     (p = 2, m = 3, 5, 7, A = 1..12; p = 3, m = 2, 4, 5, A = 1..6) — finding the TRUE
     worst-case adversarial alpha in the shallow window!
  3. EXACT NONLINEAR Haar measure (degree d = 2, 3, 4) via exact tree DFS (cross-checked
     against brute force on small depths!) across M/m in (0, 2], including:
       - t^{-m} P(W), t^{-M} y^r P(W), t^{-m} + t^{-M} W^d, pi^{-A} P(W)
       - Adversarial Frobenius-aligned / shallow-error polynomials exploiting t = pi^p(1 + O(pi^{(p-1)m}))
       - Multi-cover unions N = 1, 2, 4, 8 in the shallow window!
  4. Two-step ramified tower e = 4 (p = 2) verification!

100% exact F_p / int / Fraction arithmetic (zero floats!).
Runs cleanly under /opt/homebrew/bin/python3 -W error.
"""

from fractions import Fraction
import random


# ---------------------------------------------------------------------------
# 1. Exact F_p Power Series Arithmetic & Linear Algebra
# ---------------------------------------------------------------------------

def poly_mul_fp(a, b, prec, p):
    out = [0] * prec
    la = min(len(a), prec)
    lb = min(len(b), prec)
    for i in range(la):
        ai = a[i]
        if ai:
            lim = min(lb, prec - i)
            for j in range(lim):
                bj = b[j]
                if bj:
                    out[i + j] = (out[i + j] + ai * bj) % p
    return out


def poly_pow_fp(a, exp, prec, p):
    res = [0] * prec
    res[0] = 1
    base = [x % p for x in a[:prec]] + [0] * max(0, prec - len(a))
    e = exp
    while e > 0:
        if e & 1:
            res = poly_mul_fp(res, base, prec, p)
        base = poly_mul_fp(base, base, prec, p)
        e >>= 1
    return res


def series_inv_fp(u, prec, p):
    assert u[0] % p != 0
    inv0 = pow(u[0] % p, p - 2, p)
    res = [0] * prec
    res[0] = inv0
    lu = len(u)
    for k in range(1, prec):
        s = 0
        for j in range(1, min(k + 1, lu)):
            if u[j] and res[k - j]:
                s += u[j] * res[k - j]
        res[k] = (-s * inv0) % p
    return res


def fp_rank(rows, ncols, p):
    """Exact rank over F_p (bitmask fast path for p=2, exact Gaussian elim for p>=3)."""
    if p == 2:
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
    else:
        pivots = {}
        rk = 0
        for r in rows:
            cur = [x % p for x in r]
            for col in range(ncols):
                v = cur[col]
                if v != 0:
                    if col in pivots:
                        prow = pivots[col]
                        for j in range(col, ncols):
                            cur[j] = (cur[j] - v * prow[j]) % p
                    else:
                        inv_v = pow(v, p - 2, p)
                        pivots[col] = [(x * inv_v) % p for x in cur]
                        rk += 1
                        break
        return rk


def fp_affine_consistent(rows, rhs, ncols, p):
    """Check if linear system A x = rhs over F_p is consistent; returns (consistent, rank)."""
    aug_rows = [list(r) + [b % p] for r, b in zip(rows, rhs)]
    rk_a = fp_rank(rows, ncols, p)
    rk_aug = fp_rank(aug_rows, ncols + 1, p)
    return (rk_a == rk_aug), rk_a


# ---------------------------------------------------------------------------
# 2. Exact L'_m = F_p((t))(y), y^p - y = t^{-m} Uniformizer pi Representation
# ---------------------------------------------------------------------------

class ArtinSchreierLocalField:
    """
    Exact representation of L'_m = F_p((t))[y] / (y^p - y - t^{-m}) (p ∤ m, p in {2, 3})
    in terms of its uniformizer pi (v_pi(t) = p, v_pi(y) = -m):
      t(pi) = pi^p * u_t(pi),   y(pi) = pi^{-m} * u_y(pi)
    Verifies exact identity (y^p - y) * t^m == 1 mod pi^{check_prec}!
    """

    def __init__(self, p, m, pi_prec):
        assert p in (2, 3) and m >= 1 and (m % p != 0)
        self.p = p
        self.m = m
        self.c = ((p - 1) * m + p - 1) // p  # ceil((p-1)m/p)
        self.pi_prec = pi_prec

        if p == 2:
            # pi = t^c y => t = pi^2 + pi * t^c
            t_ser = [0] * pi_prec
            t_ser[2] = 1
            for _ in range(pi_prec):
                tc = poly_pow_fp(t_ser, self.c, pi_prec, 2)
                nxt = [0] * pi_prec
                nxt[2] = 1
                for k in range(pi_prec - 1):
                    if tc[k]:
                        nxt[k + 1] ^= 1
                if nxt == t_ser:
                    break
                t_ser = nxt
            assert t_ser[0] == 0 and t_ser[1] == 0 and t_ser[2] == 1
            u_prec = pi_prec - 2
            u_t = t_ser[2:]
            u_t_inv = series_inv_fp(u_t, u_prec, 2)
            # y = pi * t^{-c} = pi^{1 - 2c} u_t^{-c} = pi^{-m} u_y
            u_y = poly_pow_fp(u_t_inv, self.c, u_prec, 2)
        else:
            # p == 3
            q = m // 3
            rem = m % 3
            t_ser = [0] * pi_prec
            t_ser[3] = 1
            if rem == 2:
                # m = 3q + 2, c = 2q + 2, pi = t^{q+1} y => t = pi^3 - pi * t^c
                for _ in range(pi_prec):
                    tc = poly_pow_fp(t_ser, self.c, pi_prec, 3)
                    nxt = [0] * pi_prec
                    nxt[3] = 1
                    for k in range(pi_prec - 1):
                        if tc[k]:
                            nxt[k + 1] = (nxt[k + 1] - tc[k]) % 3
                    if nxt == t_ser:
                        break
                    t_ser = nxt
                assert t_ser[:3] == [0, 0, 0] and t_ser[3] == 1
                u_prec = pi_prec - 3
                u_t = t_ser[3:]
                u_t_inv = series_inv_fp(u_t, u_prec, 3)
                # y = pi * t^{-(q+1)} = pi^{-m} u_t^{-(q+1)}
                u_y = poly_pow_fp(u_t_inv, q + 1, u_prec, 3)
            else:
                # rem == 1: m = 3q + 1, c = 2q + 1, pi = t^{-q} y^{-1} => t = pi^3 + pi^2 * t^c
                for _ in range(pi_prec):
                    tc = poly_pow_fp(t_ser, self.c, pi_prec, 3)
                    nxt = [0] * pi_prec
                    nxt[3] = 1
                    for k in range(pi_prec - 2):
                        if tc[k]:
                            nxt[k + 2] = (nxt[k + 2] + tc[k]) % 3
                    if nxt == t_ser:
                        break
                    t_ser = nxt
                assert t_ser[:3] == [0, 0, 0] and t_ser[3] == 1
                u_prec = pi_prec - 3
                u_t = t_ser[3:]
                u_t_inv = series_inv_fp(u_t, u_prec, 3)
                # y = pi^{-1} * t^{-q} = pi^{-m} u_t^{-q}
                u_y = poly_pow_fp(u_t_inv, q, u_prec, 3)

        # EXACT VERIFICATION: (y^p - y) * t^m == 1 mod pi^{check_prec}!
        # pi^{pm} (y^p - y) = u_y^p - pi^{(p-1)m} u_y; multiply by u_t^m == 1!
        u_y_p = poly_pow_fp(u_y, p, u_prec, p)
        lhs = list(u_y_p)
        shift = (p - 1) * m
        for k in range(u_prec - shift):
            lhs[k + shift] = (lhs[k + shift] - u_y[k]) % p
        u_t_m = poly_pow_fp(u_t, m, u_prec, p)
        prod = poly_mul_fp(lhs, u_t_m, u_prec, p)
        check_prec = u_prec - shift
        assert check_prec >= 6, f"pi_prec too small for p={p}, m={m}"
        assert prod[0] == 1 and all(prod[k] == 0 for k in range(1, check_prec)), (
            f"AS verification failed for p={p}, m={m}!"
        )

        # Verify exact t(pi) error depth == (p-1)*m!
        first_err = next((k for k in range(1, u_prec) if u_t[k] != 0), None)
        assert first_err == (p - 1) * m, f"Expected first error at {(p-1)*m}, got {first_err}"

        self.u_prec = u_prec
        self.u_t = u_t
        self.u_t_inv = u_t_inv
        self.u_y = u_y
        self._u_t_pows = {0: [1] + [0] * (u_prec - 1)}
        self._u_t_inv_pows = {0: [1] + [0] * (u_prec - 1)}
        self._u_y_pows = {0: [1] + [0] * (u_prec - 1)}

    def u_t_pow(self, k):
        if k not in self._u_t_pows:
            self._u_t_pows[k] = poly_pow_fp(self.u_t, k, self.u_prec, self.p)
        return self._u_t_pows[k]

    def u_t_inv_pow(self, k):
        if k not in self._u_t_inv_pows:
            self._u_t_inv_pows[k] = poly_pow_fp(self.u_t_inv, k, self.u_prec, self.p)
        return self._u_t_inv_pows[k]

    def u_y_pow(self, r):
        if r not in self._u_y_pows:
            self._u_y_pows[r] = poly_pow_fp(self.u_y, r, self.u_prec, self.p)
        return self._u_y_pows[r]

    def elem_from_t_y(self, t_exp, y_exp=0):
        """Return exact Laurent dict {pi_exp: coeff} for t^{t_exp} * y^{y_exp} up to pi^0."""
        p = self.p
        v0 = p * t_exp - self.m * y_exp
        if v0 > 0:
            return {}
        need = -v0 + 1
        assert need <= self.u_prec
        if t_exp >= 0:
            u = self.u_t_pow(t_exp)
        else:
            u = self.u_t_inv_pow(-t_exp)
        if y_exp > 0:
            u = poly_mul_fp(u, self.u_y_pow(y_exp), need, p)
        return {v0 + j: u[j] for j in range(need) if u[j] != 0}

    def elem_pi_mono(self, pi_exp, coeff=1):
        c = coeff % self.p
        return {} if c == 0 else {pi_exp: c}

    def add_elems(self, e1, e2):
        p = self.p
        out = dict(e1)
        for k, v in e2.items():
            nv = (out.get(k, 0) + v) % p
            if nv == 0:
                out.pop(k, None)
            else:
                out[k] = nv
        return out

    def mul_elem_by_tk(self, elem, k):
        """Multiply Laurent dict elem (known up to pi^0) by t^k, returning terms up to pi^0."""
        p = self.p
        if not elem:
            return {}
        min_e = min(elem.keys())
        if min_e + p * k > 0:
            return {}
        max_need = -(min_e + p * k) + 1
        assert max_need <= self.u_prec
        u = self.u_t_pow(k)
        out = {}
        for e, c in elem.items():
            base = e + p * k
            if base > 0:
                continue
            lim = -base + 1
            for j in range(lim):
                uj = u[j]
                if uj:
                    idx = base + j
                    out[idx] = (out.get(idx, 0) + c * uj) % p
        return {idx: v for idx, v in out.items() if v != 0}

    def wp_constraints_vector(self, elem, odd_rs):
        """
        Compute exact Artin-Schreier functionals in L'/wp(L') for Laurent dict elem (up to pi^0):
          [c_0, Psi_{r_1}, Psi_{r_2}, ...] where p ∤ r_i and Psi_r = sum_{s >= 0} c_{-r * p^s} mod p.
        """
        p = self.p
        vec = [elem.get(0, 0) % p]
        min_e = min(elem.keys()) if elem else 0
        max_pole = max(0, -min_e)
        for r in odd_rs:
            s = 0
            idx = r
            while idx <= max_pole:
                s += elem.get(-idx, 0)
                idx *= p
            vec.append(s % p)
        return vec


def exact_M_lock_poly(poly_dict, p):
    """
    Compute EXACT canonical wp-reduced polynomial and M_lock(f) in L'[W]
    where poly_dict maps degree j -> Laurent dict {pi_exp: coeff} (up to pi^0).
    Returns (M_lock_K: Fraction, max_pi_pole: int, reduced_poly_dict).
    """
    # Deep copy keeping only pi_exp <= 0
    red = {}
    for j, d in poly_dict.items():
        red[j] = {e: c % p for e, c in d.items() if e <= 0 and (c % p) != 0}

    changed = True
    while changed:
        changed = False
        for j in sorted(list(red.keys()), reverse=True):
            if j % p != 0:
                continue
            d = red[j]
            peel_exps = [e for e in d.keys() if e < 0 and (e % p == 0)]
            if not peel_exps:
                continue
            changed = True
            target_j = j // p
            if target_j not in red:
                red[target_j] = {}
            for e in peel_exps:
                c = d.pop(e, 0)
                if c == 0:
                    continue
                # c * pi^{e} W^{j} - wp(c * pi^{e/p} W^{j/p}) adds + c * pi^{e/p} W^{j/p}
                ne = e // p
                red[target_j][ne] = (red[target_j].get(ne, 0) + c) % p
                if red[target_j][ne] == 0:
                    del red[target_j][ne]

    min_pi = 0
    for j, d in red.items():
        for e, c in d.items():
            if c != 0 and e < min_pi:
                min_pi = e
    max_pi_pole = -min_pi
    return Fraction(max_pi_pole, p), max_pi_pole, red


# ---------------------------------------------------------------------------
# 3. Exact Linear Map Rank W -> alpha * W mod wp(L'_m)
# ---------------------------------------------------------------------------

def exact_linear_rank_and_mu(F, alpha_dict):
    """
    Compute EXACT rank and Haar measure mu({W in F_p[[t]] : alpha * W in wp(L'_m)}).
    Also checks exact M_lock(alpha * W) = -v_K(alpha).
    """
    p = F.p
    if not alpha_dict:
        return 0, Fraction(1), Fraction(0)
    min_e = min(alpha_dict.keys())
    if min_e > 0:
        return 0, Fraction(1), Fraction(0)
    A = -min_e
    M_lock = Fraction(A, p)
    # t^k * alpha has valuation p*k - A <= 0 <=> k <= A // p
    K_vars = (A // p) + 1
    coprime_rs = [r for r in range(1, A + 1) if r % p != 0]
    n_eq = 1 + len(coprime_rs)

    # Columns of matrix are constraints of alpha * t^k (k = 0..K_vars-1)
    # Rank of M (n_eq x K_vars) equals rank of its transpose (K_vars rows x n_eq cols)
    col_vecs = []
    for k in range(K_vars):
        ak = F.mul_elem_by_tk(alpha_dict, k)
        col_vecs.append(F.wp_constraints_vector(ak, coprime_rs))
    rk = fp_rank(col_vecs, n_eq, p)
    return rk, Fraction(1, p ** rk), M_lock


def exact_linear_rank_from_base_vectors(F, alpha_dict, base_col_cache=None):
    """Fast helper using precomputed constraints of pi^{-n} * t^k."""
    return exact_linear_rank_and_mu(F, alpha_dict)


# ---------------------------------------------------------------------------
# 4. Exact Nonlinear Tree DFS (and Multi-Cover Union) for f(W) in wp(L'_m)
# ---------------------------------------------------------------------------

def exact_nonlinear_haar_dfs(F, poly_list, max_nodes=400000):
    """
    Compute EXACT Haar measure of the UNION:
        U = union_{idx} {W in F_p[[t]] : f_idx(W) in wp(L'_m)}
    where each f_idx in poly_list is a dict {deg j: {pi_exp: coeff}} (all pi_exp <= 0).
    Uses exact pruning on t-coefficients w_0, w_1, ..., w_{K-1}:
      At depth k (having fixed w_0..w_{k-1}, so W = W_cur + t^k * W_rem):
      any term of f_idx(W) depending on w_k, w_{k+1}, ... has pi-valuation >= v_min_rem(k).
      Therefore ALL constraints Psi_r with r > -v_min_rem(k) (wait: careful! Psi_r sums
      over -r, -r*p, -r*p^2, ... so Psi_r is FIXED as soon as v_min_rem(k) > -r, i.e., r > -v_min_rem(k)!)
      ARE ALREADY 100% DETERMINED!
    WAIT: DOUBLE-CHECK THAT PRUNING CONDITION!
      Suppose W = W_cur + t^k * U (v_pi(t^k U) >= p * k).
      In W^j = sum_{i=0}^j C(j,i) W_cur^{j-i} (t^k U)^i:
      Every term with i >= 1 has pi-valuation >= p * k!
      So a_j * (W^j - W_cur^j) has pi-valuation >= v_pi(a_j) + p * k!
      Let B(k) = min_{j >= 1, a_j != 0} (v_pi(a_j) + p * k).
      Then f(W) - f(W_cur) ONLY has pi-exponents >= B(k)!
      Therefore:
        - If B(k) > 0: f(W) - f(W_cur) in pi O_{L'} subset wp(L'), so ALL constraints are FIXED!
        - For any r with -r < B(k) (i.e., r > -B(k)): EVERY -r * p^s <= -r < B(k), so f(W) - f(W_cur)
          has ZERO contribution to Psi_r! Hence Psi_r(f(W)) == Psi_r(f(W_cur)) is 100% FIXED!
      This pruning is 100% SOUND and EXACT!
    Returns exact Fraction measure mu(U), and node count.
    """
    p = F.p
    n_cov = len(poly_list)
    # Precompute max_pole and degree for each cover
    cov_info = []
    global_K = 0
    for poly in poly_list:
        min_all = 0
        min_nonconst = 10**9
        max_deg = 0
        for j, d in poly.items():
            if not d:
                continue
            mj = min(d.keys())
            if mj < min_all:
                min_all = mj
            if j >= 1:
                if mj < min_nonconst:
                    min_nonconst = mj
                if j > max_deg:
                    max_deg = j
        A_all = max(0, -min_all)
        A_nc = max(0, -min_nonconst) if min_nonconst < 10**9 else 0
        K_cov = (A_nc // p) + 1 if min_nonconst <= 0 else 0
        if K_cov > global_K:
            global_K = K_cov
        coprime_rs = [r for r in range(1, A_all + 1) if r % p != 0]
        cov_info.append((poly, A_all, A_nc, max_deg, K_cov, coprime_rs))

    # Precompute t^k truncated in pi up to precision needed
    max_A = max([c[1] for c in cov_info] + [0])
    # Represent series up to pi^0 as array of length max_A + 1 where idx i corresponds to pi^{-i} (0..max_A)
    # Even cleaner: W_cur(pi) mod pi^{max_A + 1} as list of length L = max_A + 1!
    L = max_A + 1
    t_pi_pows = []
    for k in range(global_K + 1):
        arr = [0] * L
        shift = p * k
        if shift < L:
            u = F.u_t_pow(k)
            for j in range(L - shift):
                arr[shift + j] = u[j]
        t_pi_pows.append(arr)

    # Convert each cover's coefficients a_j into arrays of length L representing pi^{A_all} * a_j (shifted by A_all)
    # Actually just store dict {j: [(pi_exp, coeff), ...]} for fast sparse eval!
    cov_sparse = []
    for poly, A_all, A_nc, max_deg, K_cov, coprime_rs in cov_info:
        items = {}
        for j, d in poly.items():
            if d:
                items[j] = sorted(d.items())
        cov_sparse.append((items, A_all, A_nc, max_deg, K_cov, coprime_rs))

    def eval_cov_at_Wpi(items, A_all, max_deg, W_pi):
        """Return array val[0..A_all] where val[i] = coeff of pi^{-i} in f(W)."""
        # Compute W_pi^j mod pi^{A_all + 1} for j = 1..max_deg
        prec = A_all + 1
        pows = {0: [1] + [0] * (prec - 1)}
        if max_deg >= 1:
            pows[1] = W_pi[:prec]
            for j in range(2, max_deg + 1):
                pows[j] = poly_mul_fp(pows[j - 1], pows[1], prec, p)
        val = [0] * prec  # val[i] = coeff of pi^{-i}
        for j, terms in items.items():
            pj = pows[j]
            for e, c in terms:
                # e <= 0; term c * pi^e * sum_{m >= 0} pj[m] pi^m
                # contributes to pi^{e + m} <= 0 when m <= -e
                lim = -e + 1
                for m in range(lim):
                    pm = pj[m]
                    if pm:
                        idx = -(e + m)  # in 0..A_all
                        val[idx] = (val[idx] + c * pm) % p
        return val

    def check_cov_status(cov_idx, depth, W_pi):
        """
        Return:
          +1 if GUARANTEED in wp(L') for all continuations at this depth
          -1 if GUARANTEED NOT in wp(L') for all continuations at this depth
           0 if UNDECIDED
        """
        items, A_all, A_nc, max_deg, K_cov, coprime_rs = cov_sparse[cov_idx]
        val = eval_cov_at_Wpi(items, A_all, max_deg, W_pi)
        # B(depth) = -A_nc + p * depth
        if depth >= K_cov:
            # Fully decided! Check c_0 and ALL Psi_r!
            if val[0] != 0:
                return -1
            for r in coprime_rs:
                s = 0
                idx = r
                while idx <= A_all:
                    s += val[idx]
                    idx *= p
                if s % p != 0:
                    return -1
            return 1
        else:
            # B(depth) <= 0; any r > A_nc - p * depth is 100% FIXED!
            cut = A_nc - p * depth
            for r in coprime_rs:
                if r > cut:
                    s = 0
                    idx = r
                    while idx <= A_all:
                        s += val[idx]
                        idx *= p
                    if s % p != 0:
                        return -1
            return 0

    nodes = [0]
    total_good = [Fraction(0)]

    def dfs(depth, W_pi, active_covs):
        nodes[0] += 1
        if nodes[0] > max_nodes:
            raise RuntimeError(f"DFS exceeded {max_nodes} nodes")

        next_active = []
        for cidx in active_covs:
            st = check_cov_status(cidx, depth, W_pi)
            if st == 1:
                # Entire cylinder of measure p^{-depth} is in the union!
                total_good[0] += Fraction(1, p ** depth)
                return
            elif st == 0:
                next_active.append(cidx)
        if not next_active:
            return
        assert depth < global_K
        tk = t_pi_pows[depth]
        for digit in range(p):
            if digit == 0:
                dfs(depth + 1, W_pi, next_active)
            else:
                W_next = [(W_pi[i] + digit * tk[i]) % p for i in range(L)]
                dfs(depth + 1, W_next, next_active)

    dfs(0, [0] * L, list(range(n_cov)))
    return total_good[0], nodes[0]


def brute_force_verify_nonlinear(F, poly_list, K_depth):
    """Exact brute-force enumeration over all p^{K_depth} truncated W in F_p[t]/(t^{K_depth})."""
    p = F.p
    max_A = 0
    for poly in poly_list:
        for d in poly.values():
            if d:
                max_A = max(max_A, -min(d.keys()))
    L = max_A + 1
    t_pi = []
    for k in range(K_depth):
        arr = [0] * L
        sh = p * k
        if sh < L:
            u = F.u_t_pow(k)
            for j in range(L - sh):
                arr[sh + j] = u[j]
        t_pi.append(arr)

    good = 0
    total = p ** K_depth
    for mask in range(total):
        W_pi = [0] * L
        tmp = mask
        for k in range(K_depth):
            d = tmp % p
            tmp //= p
            if d:
                tk = t_pi[k]
                for i in range(L):
                    W_pi[i] = (W_pi[i] + d * tk[i]) % p
        hit = False
        for poly in poly_list:
            max_deg = max(poly.keys()) if poly else 0
            pows = {0: [1] + [0] * max_A}
            if max_deg >= 1:
                pows[1] = W_pi
                for j in range(2, max_deg + 1):
                    pows[j] = poly_mul_fp(pows[j - 1], W_pi, L, p)
            val = [0] * L
            for j, ddict in poly.items():
                pj = pows[j]
                for e, c in ddict.items():
                    for m in range(-e + 1):
                        if pj[m]:
                            val[-(e + m)] = (val[-(e + m)] + c * pj[m]) % p
            ok = (val[0] == 0)
            if ok:
                for r in range(1, max_A + 1):
                    if r % p == 0:
                        continue
                    s = 0
                    idx = r
                    while idx <= max_A:
                        s += val[idx]
                        idx *= p
                    if s % p != 0:
                        ok = False
                        break
            if ok:
                hit = True
                break
        if hit:
            good += 1
    return Fraction(good, total)


def fmt_frac_p(frac, p):
    if frac == 0:
        return "0"
    if frac == 1:
        return "1"
    # Check if exact power p^{-k}
    num, den = frac.numerator, frac.denominator
    k = 0
    d = den
    while d % p == 0:
        d //= p
        k += 1
    if num == 1 and d == 1:
        return f"{p}^(-{k})"
    if d == 1:
        return f"{num}/{p}^{k}"
    return f"{num}/{den}"


# ---------------------------------------------------------------------------
# Main Probe 4B Suite
# ---------------------------------------------------------------------------

def main():
    print("=" * 90)
    print("PROBE 4B — NON-STANDARD SHALLOW-WINDOW d = 1 HAAR-MEASURE LAB (p = 2, 3)")
    print("=" * 90)

    # -----------------------------------------------------------------------
    # EXP 1: Exact Linear Spectrum W -> alpha * W mod wp(L'_m) across Shallow Window
    # -----------------------------------------------------------------------
    print("\n[EXP 1] EXACT LINEAR RANK & HAAR MEASURE mu(alpha * W in wp(L'_m)) IN SHALLOW WINDOW")
    print("        Comparing M_lock vs exact F_p-rank as m grows (p=2: m=3..15; p=3: m=2..8)")

    for p, ms in [(2, [3, 5, 7, 9, 11, 15]), (3, [2, 4, 5, 7, 8])]:
        print(f"\n--- Prime p = {p} ---")
        for m in ms:
            c = ((p - 1) * m + p - 1) // p
            max_M = 2 * m
            pi_prec = p * max_M + (p - 1) * m + 30
            F = ArtinSchreierLocalField(p, m, pi_prec)

            # Test structured adversarial families at key ratios M / m
            test_Ms = sorted(set([1, max(1, m // 4), max(1, m // 2), c, m, m + 1, (3 * m) // 2, 2 * m]))
            print(f"\n  L'_m: p={p}, m={m}, c={c} (t = pi^{p}*(1 + O(pi^{(p-1)*m}))):")
            print(f"    {'M':>3s} {'M/m':>6s} | {'t^-M':>12s} | {'t^-M*y':>12s} | {'pi^-pM':>12s} | {'pi^-(pM-1)':>12s} | {'wp(pi^-M)':>12s}")
            print("    " + "-" * 80)
            for M in test_Ms:
                # 1. t^{-M} (Tr = 0!)
                e_tM = F.elem_from_t_y(-M, 0)
                rk_tM, _, ml_tM = exact_linear_rank_and_mu(F, e_tM)
                assert ml_tM == Fraction(M)
                # 2. t^{-M} y (M_lock = M + m/p)
                e_tMy = F.elem_from_t_y(-M, 1)
                rk_tMy, _, ml_tMy = exact_linear_rank_and_mu(F, e_tMy)
                # 3. pi^{-pM} (p | A, M_lock = M)
                e_pipM = F.elem_pi_mono(-p * M, 1)
                rk_pipM, _, ml_pipM = exact_linear_rank_and_mu(F, e_pipM)
                assert ml_pipM == Fraction(M)
                # 4. pi^{-(pM - 1)} (p ∤ A, M_lock = M - 1/p)
                e_piodd = F.elem_pi_mono(-(p * M - 1), 1)
                rk_piodd, _, ml_piodd = exact_linear_rank_and_mu(F, e_piodd)
                # 5. wp(pi^{-M}) = pi^{-pM} - pi^{-M} (alpha ITSELF in wp(L'_m)!, M_lock = M)
                e_wp = F.add_elems(F.elem_pi_mono(-p * M, 1), F.elem_pi_mono(-M, p - 1))
                rk_wp, _, ml_wp = exact_linear_rank_and_mu(F, e_wp)
                assert ml_wp == Fraction(M)

                # Theoretical prediction check for p ∤ A: rank MUST be >= ceil(A/p) = M!
                assert rk_piodd >= M, f"Triangular theorem violated: rk={rk_piodd} < {M}!"
                ratio = Fraction(M, m)
                print(
                    f"    {M:3d} {str(ratio):>6s} | "
                    f"rk={rk_tM:2d} (M={M:2d}) | "
                    f"rk={rk_tMy:2d} ({str(ml_tMy):>4s}) | "
                    f"rk={rk_pipM:2d} (M={M:2d}) | "
                    f"rk={rk_piodd:2d} ({str(ml_piodd):>4s}) | "
                    f"rk={rk_wp:2d} (M={M:2d})"
                )

    # -----------------------------------------------------------------------
    # EXP 2: EXHAUSTIVE GLOBAL MINIMUM RANK over ALL alpha in L'_m with v_pi(alpha) = -A!
    # -----------------------------------------------------------------------
    print("\n" + "=" * 90)
    print("[EXP 2] EXHAUSTIVE ADVERSARIAL SEARCH: GLOBAL MIN RANK OVER *ALL* alpha WITH v_pi(alpha) = -A")
    print("        (Zero guessing: enumerates EVERY alpha = pi^{-A} + sum_{j=0}^{A-1} a_j pi^{-j}!)")

    for p, m, A_max in [(2, 3, 10), (2, 5, 11), (2, 7, 11), (2, 9, 10), (3, 2, 6), (3, 4, 6), (3, 5, 6)]:
        c = ((p - 1) * m + p - 1) // p
        pi_prec = A_max + (p - 1) * m + 20
        F = ArtinSchreierLocalField(p, m, pi_prec)
        print(f"\n  EXHAUSTIVE p={p}, m={m} (c={c}):")
        print(f"    {'A':>3s} {'M_lock':>7s} {'p|A?':>5s} {'#tested':>8s} | {'min_rk':>6s} {'max_rk':>6s} | {'min_rk/M_lock':>14s} | worst alpha (terms <= 0)")
        print("    " + "-" * 86)

        # Precompute constraint vectors for pi^{-n} * t^k for n = 0..A_max, k = 0..(A_max//p)
        coprime_all = [r for r in range(1, A_max + 1) if r % p != 0]
        n_eq_all = 1 + len(coprime_all)
        K_max = (A_max // p) + 1
        # basis_vec[n][k] = constraint vector of pi^{-n} * t^k
        basis_vec = []
        for n in range(A_max + 1):
            row_n = []
            en = F.elem_pi_mono(-n, 1)
            for k in range(K_max):
                ek = F.mul_elem_by_tk(en, k)
                row_n.append(F.wp_constraints_vector(ek, coprime_all))
            basis_vec.append(row_n)

        for A in range(1, A_max + 1):
            K_vars = (A // p) + 1
            total_alphas = p ** A
            # For p=2, A<=11 -> <=2048; for p=3, A<=6 -> <=729!
            min_rk = 10**9
            max_rk = -1
            worst_alpha = None
            # For p=2 use ultra-fast integer bitmasks directly!
            if p == 2:
                # Pack basis_vec[n][k] into int bitmask
                bmask = [[0] * K_vars for _ in range(A + 1)]
                for n in range(A + 1):
                    for k in range(K_vars):
                        mval = 0
                        v = basis_vec[n][k]
                        for idx, bit in enumerate(v):
                            if bit:
                                mval |= (1 << idx)
                        bmask[n][k] = mval
                for cfg in range(total_alphas):
                    # alpha = pi^{-A} + sum_{n=0}^{A-1} ((cfg >> n) & 1) * pi^{-n}
                    # Compute K_vars column bitmasks
                    basis = {}
                    rk = 0
                    for k in range(K_vars):
                        cm = bmask[A][k]
                        tmp = cfg
                        n = 0
                        while tmp:
                            if tmp & 1:
                                cm ^= bmask[n][k]
                            tmp >>= 1
                            n += 1
                        while cm:
                            lsb = cm & -cm
                            if lsb in basis:
                                cm ^= basis[lsb]
                            else:
                                basis[lsb] = cm
                                rk += 1
                                break
                    if rk < min_rk:
                        min_rk = rk
                        worst_alpha = cfg
                    if rk > max_rk:
                        max_rk = rk
                w_terms = [f"pi^-{A}"] + [f"pi^-{n}" for n in range(A - 1, -1, -1) if (worst_alpha >> n) & 1]
                w_str = " + ".join(w_terms[:6]) + (" + ..." if len(w_terms) > 6 else "")
            else:
                # p == 3
                for cfg in range(total_alphas):
                    digits = []
                    tmp = cfg
                    for _ in range(A):
                        digits.append(tmp % 3)
                        tmp //= 3
                    cols = []
                    for k in range(K_vars):
                        vec = list(basis_vec[A][k])
                        for n, dig in enumerate(digits):
                            if dig:
                                bv = basis_vec[n][k]
                                for idx in range(n_eq_all):
                                    vec[idx] = (vec[idx] + dig * bv[idx]) % 3
                        cols.append(vec)
                    rk = fp_rank(cols, n_eq_all, 3)
                    if rk < min_rk:
                        min_rk = rk
                        worst_alpha = list(digits)
                    if rk > max_rk:
                        max_rk = rk
                w_terms = [f"pi^-{A}"] + [
                    f"{'' if worst_alpha[n]==1 else str(worst_alpha[n])+'*'}pi^-{n}"
                    for n in range(A - 1, -1, -1) if worst_alpha[n]
                ]
                w_str = " + ".join(w_terms[:6]) + (" + ..." if len(w_terms) > 6 else "")

            ml = Fraction(A, p)
            ratio = Fraction(min_rk, 1) / ml
            # Verify our theoretical theorem for p ∤ A: min_rk >= ceil(A/p) ALWAYS!
            if A % p != 0:
                assert min_rk >= (A + p - 1) // p, f"p ∤ A bound broken at p={p}, m={m}, A={A}: {min_rk}!"
            print(
                f"    {A:3d} {str(ml):>7s} {('YES' if A%p==0 else 'NO'):>5s} {total_alphas:8d} | "
                f"{min_rk:6d} {max_rk:6d} | {str(ratio):>14s} | {w_str}"
            )

    # -----------------------------------------------------------------------
    # EXP 2B: Larger-m Randomized + Structured Adversarial Search for p | A (A = p*M up to 2m)
    # -----------------------------------------------------------------------
    print("\n[EXP 2B] LARGER-m ADVERSARIAL RANK TEST FOR p | A (M = 1..15, p = 2, m = 15, c = 8):")
    p, m = 2, 15
    c = 8
    F15 = ArtinSchreierLocalField(2, 15, 100)
    rng = random.Random(20261130)
    print(f"    {'M':>3s} {'M/m':>6s} | {'pi^-2M':>7s} {'wp(pi^-M)':>9s} {'t^-M':>6s} {'(pi^-2M+Tr=0)':>13s} {'min_rand(200)':>13s} {'ceil(M/2)':>9s}")
    print("    " + "-" * 78)
    for M in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15]:
        A = 2 * M
        rk_pure, _, _ = exact_linear_rank_and_mu(F15, F15.elem_pi_mono(-A, 1))
        rk_wp, _, _ = exact_linear_rank_and_mu(F15, F15.add_elems(F15.elem_pi_mono(-A, 1), F15.elem_pi_mono(-M, 1)))
        rk_tM, _, _ = exact_linear_rank_and_mu(F15, F15.elem_from_t_y(-M, 0))
        # Adversarial wp-sum: sum_{k=1}^M c_k wp(pi^{-k}) (ENTIRELY in wp(L'_{15})!)
        best_wp_sum = 10**9
        for _ in range(100):
            elem = F15.add_elems(F15.elem_pi_mono(-2 * M, 1), F15.elem_pi_mono(-M, 1))
            for k in range(1, M):
                if rng.getrandbits(1):
                    elem = F15.add_elems(elem, F15.elem_pi_mono(-2 * k, 1))
                    elem = F15.add_elems(elem, F15.elem_pi_mono(-k, 1))
            rk, _, _ = exact_linear_rank_and_mu(F15, elem)
            if rk < best_wp_sum:
                best_wp_sum = rk
        # Random alpha with v_pi = -2M (200 trials, both arbitrary and even-only!)
        best_rand = 10**9
        for trial in range(200):
            d = {-A: 1}
            even_only = (trial < 100)
            for n in range(0, A):
                if even_only and (n % 2 == 1):
                    continue
                if rng.getrandbits(1):
                    d[-n] = 1
            rk, _, _ = exact_linear_rank_and_mu(F15, d)
            if rk < best_rand:
                best_rand = rk
        min_all_here = min(rk_pure, rk_wp, rk_tM, best_wp_sum, best_rand)
        print(
            f"    {M:3d} {str(Fraction(M, m)):>6s} | {rk_pure:7d} {rk_wp:9d} {rk_tM:6d} "
            f"{best_wp_sum:13d} {best_rand:13d} {(M+1)//2:9d}"
        )

    # -----------------------------------------------------------------------
    # EXP 3: EXACT NONLINEAR d = 2, 3, 4 HAAR MEASURE & MULTI-COVER UNIONS IN SHALLOW WINDOW!
    # -----------------------------------------------------------------------
    print("\n" + "=" * 90)
    print("[EXP 3] EXACT NONLINEAR (d = 2, 3, 4) HAAR MEASURE & MULTI-COVER UNIONS IN SHALLOW WINDOW")
    print("        (Cross-checking DFS against brute force on small cases!)")

    # Cross-check DFS vs brute force first!
    F_chk = ArtinSchreierLocalField(2, 5, 50)
    f_chk = {2: F_chk.elem_from_t_y(-3, 0), 1: F_chk.elem_from_t_y(-3, 0)}  # t^{-3}(W^2 + W)
    mu_dfs, _ = exact_nonlinear_haar_dfs(F_chk, [f_chk])
    mu_bf = brute_force_verify_nonlinear(F_chk, [f_chk], 4)
    assert mu_dfs == mu_bf, f"DFS vs BF mismatch: {mu_dfs} != {mu_bf}"

    f_chk2 = {3: F_chk.elem_from_t_y(-2, 1), 1: F_chk.elem_from_t_y(-2, 0)}  # t^{-2} y W^3 + t^{-2} W
    mu_dfs2, _ = exact_nonlinear_haar_dfs(F_chk, [f_chk2])
    mu_bf2 = brute_force_verify_nonlinear(F_chk, [f_chk2], 5)
    assert mu_dfs2 == mu_bf2, f"DFS vs BF mismatch 2: {mu_dfs2} != {mu_bf2}"

    F_chk3 = ArtinSchreierLocalField(3, 4, 50)
    f_chk3 = {2: F_chk3.elem_from_t_y(-2, 1), 1: F_chk3.elem_from_t_y(-2, 0)}
    mu_dfs3, _ = exact_nonlinear_haar_dfs(F_chk3, [f_chk3])
    mu_bf3 = brute_force_verify_nonlinear(F_chk3, [f_chk3], 4)
    assert mu_dfs3 == mu_bf3, f"DFS vs BF mismatch p=3: {mu_dfs3} != {mu_bf3}"
    print("  PASS: Exact DFS verified 100% identical to brute-force enumeration for p=2 and p=3!")

    # (3A) p = 2 nonlinear families as m grows (m = 3, 5, 7, 9, 11, 15) at M = m, m/2, c!
    print("\n  [3A] Prime p = 2 — Nonlinear Shallow-Window Decay as m -> 15 (M_lock = Theta(m)):")
    print(
        f"    {'m':>2s} {'c':>2s} | "
        f"{'t^-m(W^2+W)':>18s} | "
        f"{'t^-m(W^2+W+1)':>18s} | "
        f"{'t^-c*y*W^3':>18s} | "
        f"{'t^-m+t^-c*W^2':>18s} | "
        f"{'t^-m(W^2+W)^2':>18s}"
    )
    print("    " + "-" * 108)
    for m in [3, 5, 7, 9, 11, 15]:
        c = (m + 1) // 2
        F = ArtinSchreierLocalField(2, m, 2 * m + 40)
        tm = F.elem_from_t_y(-m, 0)
        tc = F.elem_from_t_y(-c, 0)
        tcy = F.elem_from_t_y(-c, 1)

        fams = [
            {2: tm, 1: tm},                  # t^{-m}(W^2 + W)
            {2: tm, 1: tm, 0: tm},           # t^{-m}(W^2 + W + 1)
            {3: tcy},                        # t^{-c} y W^3
            {2: tc, 0: tm},                  # t^{-m} + t^{-c} W^2
            {4: tm, 2: tm},                  # t^{-m}(W^4 + W^2) = t^{-m}(W^2+W)^2!
        ]
        cells = []
        for fpoly in fams:
            ml, _, _ = exact_M_lock_poly(fpoly, 2)
            mu, _ = exact_nonlinear_haar_dfs(F, [fpoly])
            cells.append(f"{fmt_frac_p(mu,2):>9s}(M={str(ml):>4s})")
        print(f"    {m:2d} {c:2d} | " + " | ".join(cells))

    # (3B) p = 2 Adversarial Frobenius/Shallow-Window Polynomials:
    #      Exploiting W = W_tilde^2 + O(pi^{m+2}) AND testing M_lock <= m/2 vs M_lock = m!
    print("\n  [3B] Prime p = 2 — Adversarial Frobenius-Aligned & (W^2+W)^k Families (m = 7, 11, 15):")
    for m in [7, 11, 15]:
        c = (m + 1) // 2
        F = ArtinSchreierLocalField(2, m, 3 * m + 40)
        print(f"    m={m} (c={c}):")
        adv_cases = [
            ("pi^{-2c} W^2 (reduces via wp!)", {2: F.elem_pi_mono(-2 * c, 1)}),
            ("pi^{-(2c-1)} W^2 (p ∤ A!)", {2: F.elem_pi_mono(-(2 * c - 1), 1)}),
            ("pi^{-2(c-1)} W^3 + pi^{-(c-1)} W", {3: F.elem_pi_mono(-2 * (c - 1), 1), 1: F.elem_pi_mono(-(c - 1), 1)}),
            ("pi^{-2(c-1)} (W^2 + W)^2 = pi^{-2(c-1)}(W^4+W^2)", {4: F.elem_pi_mono(-2 * (c - 1), 1), 2: F.elem_pi_mono(-2 * (c - 1), 1)}),
            ("t^{-c} (W^2 + W)^2 (Frobenius trap!)", {4: F.elem_from_t_y(-c, 0), 2: F.elem_from_t_y(-c, 0)}),
            ("t^{-(c+1)} (W^3 + W^2 + W)", {3: F.elem_from_t_y(-(c + 1), 0), 2: F.elem_from_t_y(-(c + 1), 0), 1: F.elem_from_t_y(-(c + 1), 0)}),
            ("t^{-m} + pi^{-2c} W", {1: F.elem_pi_mono(-2 * c, 1), 0: F.elem_from_t_y(-m, 0)}),
            ("t^{-m} W^2 (v_pi=-2m, wp-reduces!)", {2: F.elem_from_t_y(-m, 0)}),
            ("t^{-m} W^4 (double wp-reduction!)", {4: F.elem_from_t_y(-m, 0)}),
        ]
        for label, fpoly in adv_cases:
            ml, _, _ = exact_M_lock_poly(fpoly, 2)
            mu, nd = exact_nonlinear_haar_dfs(F, [fpoly])
            print(f"      {label:<48s} | M_lock={str(ml):>5s} | mu={fmt_frac_p(mu, 2):>12s} | nodes={nd}")

    # (3C) p = 3 nonlinear families across m = 2, 4, 5, 7, 8!
    print("\n  [3C] Prime p = 3 — Nonlinear Shallow-Window Decay as m -> 8:")
    print(
        f"    {'m':>2s} {'c':>2s} | "
        f"{'t^-m(W^3-W)':>20s} | "
        f"{'t^-c*y*W^2':>20s} | "
        f"{'t^-m+t^-c*W^2':>20s} | "
        f"{'pi^-(3c-1)*W^3':>20s}"
    )
    print("    " + "-" * 98)
    for m in [2, 4, 5, 7, 8]:
        c = (2 * m + 2) // 3
        F = ArtinSchreierLocalField(3, m, 3 * m + 40)
        tm = F.elem_from_t_y(-m, 0)
        tc = F.elem_from_t_y(-c, 0)
        tcy = F.elem_from_t_y(-c, 1)
        fams = [
            {3: tm, 1: {e: (-v) % 3 for e, v in tm.items()}},  # t^{-m}(W^3 - W)
            {2: tcy},                                           # t^{-c} y W^2
            {2: tc, 0: tm},                                     # t^{-m} + t^{-c} W^2
            {3: F.elem_pi_mono(-(3 * c - 1), 1)},              # pi^{-(3c-1)} W^3
        ]
        cells = []
        for fpoly in fams:
            ml, _, _ = exact_M_lock_poly(fpoly, 3)
            mu, _ = exact_nonlinear_haar_dfs(F, [fpoly])
            cells.append(f"{fmt_frac_p(mu, 3):>10s}(M={str(ml):>4s})")
        print(f"    {m:2d} {c:2d} | " + " | ".join(cells))

    # (3D) MULTI-COVER UNIONS N = 1, 2, 4, 8 IN THE SHALLOW WINDOW!
    print("\n  [3D] MULTI-COVER UNIONS N = 1, 2, 4, 8 IN SHALLOW WINDOW (p = 2, m = 7, 11, 15):")
    for m in [7, 11, 15]:
        c = (m + 1) // 2
        F = ArtinSchreierLocalField(2, m, 3 * m + 40)
        # Adversarial multi-cover attempts trying to cover 100% of F_2[[t]]:
        # Attempt 1: N covers t^{-c}(W + a_j)^2 + t^{-c}(W + a_j) shifted by polynomials a_j(t)
        # Attempt 2: N covers pi^{-2c} W + b_j (distinct coset shifts b_j in L'/wp(L')!)
        # Attempt 3: N covers t^{-m} (W - r_j)^2 (different roots r_j mod t^2)
        tm = F.elem_from_t_y(-m, 0)
        tc = F.elem_from_t_y(-c, 0)
        # Build 8 shifted covers f_j(W) = t^{-m}*(W + a_j)^2 + t^{-m}*(W + a_j) + const_j
        # Actually: W^2 + W is additive! Shifting W -> W + a_j only adds a constant!
        # Better: f_j(W) = t^{-c} * (W - a_j)^3 (nonlinear, vanishes to order 3 at W = a_j!)
        # Choose a_0..a_7 as ALL 8 residue classes mod t^3 (0, 1, t, 1+t, t^2, 1+t^2, t+t^2, 1+t+t^2)!
        # WAIT: (W - a_j)^3 = W^3 + a_j W^2 + a_j^2 W + a_j^3!
        covers_cubic = []
        for mask in range(8):
            # a = b0 + b1*t + b2*t^2
            a_el = {}
            for bit in range(3):
                if (mask >> bit) & 1:
                    a_el = F.add_elems(a_el, F.elem_from_t_y(bit, 0))
            # f_mask(W) = t^{-c} * (W + a)^3 = t^{-c} W^3 + (t^{-c} a) W^2 + (t^{-c} a^2) W + (t^{-c} a^3)
            # Compute exact t^{-c} * a^r using exact t-polynomials!
            # a(t) = b0 + b1*t + b2*t^2 -> exact powers in F_2[t]
            b0, b1, b2 = mask & 1, (mask >> 1) & 1, (mask >> 2) & 1
            a_t = [b0, b1, b2]
            a2_t = poly_mul_fp(a_t, a_t, 5, 2)
            a3_t = poly_mul_fp(a2_t, a_t, 7, 2)
            def tc_times_poly(pt):
                res = {}
                for deg, coef in enumerate(pt):
                    if coef:
                        res = F.add_elems(res, F.elem_from_t_y(-c + deg, 0))
                return res
            cov = {
                3: tc,
                2: tc_times_poly(a_t),
                1: tc_times_poly(a2_t),
                0: tc_times_poly(a3_t),
            }
            covers_cubic.append(cov)

        ml_cub = [exact_M_lock_poly(cov, 2)[0] for cov in covers_cubic]
        mus = []
        for N in (1, 2, 4, 8):
            muN, _ = exact_nonlinear_haar_dfs(F, covers_cubic[:N])
            mus.append(f"N={N}: {fmt_frac_p(muN, 2)}")
        print(f"    m={m:2d}, c={c} | f_j = t^{{-c}}(W - a_j)^3 (M_lock={ml_cub[0]}): " + " | ".join(mus))

        # Also test adversarial coset-shifted linear covers f_j(W) = pi^{-2c} W + c_j
        # (can 8 affine translates of a rank-r linear map cover more than 8 * 2^{-r}?)
        # Answer: by union bound <= N * 2^{-r}, equality when disjoint cosets!
        rk_lin, mu1_lin, _ = exact_linear_rank_and_mu(F, F.elem_pi_mono(-2 * c, 1))
        print(f"    m={m:2d}, c={c} | f_j = pi^{{-2c}} W + b_j (M_lock={c}): rank={rk_lin}, union(N=8) <= {fmt_frac_p(min(Fraction(1), 8 * mu1_lin), 2)}")

    # -----------------------------------------------------------------------
    # EXP 4: TWO-STEP RAMIFIED TOWER e = p^2 = 4 (p = 2) TEST!
    # -----------------------------------------------------------------------
    print("\n" + "=" * 90)
    print("[EXP 4] TWO-STEP RAMIFIED TOWER L''/L'/F_2((t)) (e = 4, t = pi^4(1 + pi^{m_2} u)):")
    print("        Testing whether higher degree e = p^s causes ANY shallow-window breakdown!")
    # Build explicit degree-4 wild extension L'' = F_2((pi)) where t = pi^4 + pi^{4 + 2m + 1} (exact model of
    # e = 4 wild tower with large conductor c_2 >> 1: e.g. t = pi^4 + pi^19, error depth 15!).
    p = 2
    err_depth = 15
    pi_prec = 70
    u_t4 = [0] * pi_prec
    u_t4[0] = 1
    u_t4[err_depth] = 1  # t = pi^4 * (1 + pi^15) => exact e=4 wildly ramified local field F_2((pi))/F_2((t))!

    # Compute exact rank of W -> pi^{-A} W mod wp(F_2((pi))) for A = 1..20 (M_lock = A / 4)!
    print(f"    Tower t = pi^4 * (1 + pi^{err_depth}) [v_pi(dt/dpi) = {err_depth + 3}, trace conductor c_K ~ {err_depth//4}]:")
    print(f"    {'A':>3s} {'M_lock=A/4':>10s} {'v_2(A)':>6s} | {'rk(pi^-A W)':>11s} {'rk/M_lock':>10s} | {'rk(wp(pi^-A/2)W)':>16s}")
    print("    " + "-" * 68)
    for A in [1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16, 20]:
        # K_vars = (A // 4) + 1
        K_vars = (A // 4) + 1
        odd_rs = [r for r in range(1, A + 1, 2)]
        n_eq = 1 + len(odd_rs)
        cols = []
        for k in range(K_vars):
            uk = poly_pow_fp(u_t4, k, A + 5, 2)
            # pi^{-A} * t^k = pi^{4k - A} * uk
            elem = {}
            base = 4 * k - A
            if base <= 0:
                for j in range(-base + 1):
                    if uk[j]:
                        elem[base + j] = 1
            vec = [elem.get(0, 0)]
            for r in odd_rs:
                s = 0
                idx = r
                while idx <= A:
                    s ^= elem.get(-idx, 0)
                    idx *= 2
                vec.append(s)
            cols.append(vec)
        rk = fp_rank(cols, n_eq, 2)
        # Also test wp(pi^{-A//2}) * W when A is even
        if A % 2 == 0:
            cols_wp = []
            for k in range(K_vars):
                uk = poly_pow_fp(u_t4, k, A + 5, 2)
                elem = {}
                for sh_a in (-A, -(A // 2)):
                    base = 4 * k + sh_a
                    if base <= 0:
                        for j in range(-base + 1):
                            if uk[j]:
                                elem[base + j] = elem.get(base + j, 0) ^ 1
                vec = [elem.get(0, 0)]
                for r in odd_rs:
                    s = 0
                    idx = r
                    while idx <= A:
                        s ^= elem.get(-idx, 0)
                        idx *= 2
                    vec.append(s)
                cols_wp.append(vec)
            rk_wp_str = str(fp_rank(cols_wp, n_eq, 2))
        else:
            rk_wp_str = "n/a"
        v2 = 0
        tmp = A
        while tmp % 2 == 0:
            tmp //= 2
            v2 += 1
        ml = Fraction(A, 4)
        print(f"    {A:3d} {str(ml):>10s} {v2:6d} | {rk:11d} {str(Fraction(rk, 1)/ml):>10s} | {rk_wp_str:>16s}")

    print("\nPROBE 4B COMPLETE — ALL SHALLOW-WINDOW TESTS EXECUTED WITH 100% EXACT ARITHMETIC.")


if __name__ == "__main__":
    main()
