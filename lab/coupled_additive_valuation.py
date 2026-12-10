"""Exact oracle, recurrence/DFA verification, explicit witnesses, and widened
family tests for coupled additive equations over F_p[[t]].

Seed system over R = F_3[[t]] (a >= 4), with L_a(U) = U^3 + t^a U:
    L_a(Z) = t X - t^2,
    L_a(W) = t^2 X.

Eliminating X and setting D = W - t gives:
    Phi_a(D, Z) = L_a(D) - t L_a(Z) = -t^{a+1}.

Run from the repository root:
    python3 lab/coupled_additive_valuation.py
"""

from __future__ import annotations

import math
import random
import re
from typing import Dict, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# 1. Exact sparse linear algebra oracle over F_p
# ---------------------------------------------------------------------------

def sparse_in_span(p: int, cols: Sequence[Dict[int, int]], rhs: Dict[int, int]) -> bool:
    """Decide whether sparse vector `rhs` lies in the F_p-span of `cols`."""
    basis: Dict[int, Dict[int, int]] = {}
    for raw in cols:
        vec = {k: v % p for k, v in raw.items() if v % p}
        while vec:
            piv = min(vec)
            v = vec[piv]
            if piv not in basis:
                inv = pow(v, -1, p)
                basis[piv] = {k: (val * inv) % p for k, val in vec.items()}
                break
            b = basis[piv]
            for k, bv in b.items():
                nv = (vec.get(k, 0) - v * bv) % p
                if nv:
                    vec[k] = nv
                elif k in vec:
                    del vec[k]

    rem = {k: v % p for k, v in rhs.items() if v % p}
    while rem:
        piv = min(rem)
        if piv not in basis:
            return False
        v = rem[piv]
        b = basis[piv]
        for k, bv in b.items():
            nv = (rem.get(k, 0) - v * bv) % p
            if nv:
                rem[k] = nv
            elif k in rem:
                del rem[k]
    return True


def seed_eliminated_mod_n(a: int, n: int) -> bool:
    """Exact oracle for Phi_a(D, Z) = -t^{a+1} (mod t^n) over F_3."""
    if a + 1 >= n:
        return True
    cols: List[Dict[int, int]] = []
    for j in range(n):
        vec: Dict[int, int] = {}
        if 3 * j < n:
            vec[3 * j] = (vec.get(3 * j, 0) + 1) % 3
        if a + j < n:
            vec[a + j] = (vec.get(a + j, 0) + 1) % 3
        if any(vec.values()):
            cols.append(vec)
    for k in range(n):
        vec = {}
        if 3 * k + 1 < n:
            vec[3 * k + 1] = (vec.get(3 * k + 1, 0) + 2) % 3
        if a + 1 + k < n:
            vec[a + 1 + k] = (vec.get(a + 1 + k, 0) + 2) % 3
        if any(vec.values()):
            cols.append(vec)
    return sparse_in_span(3, cols, {a + 1: 2})


def seed_original_system_mod_n(a: int, n: int) -> bool:
    """Exact sparse linear algebra oracle for the UNELIMINATED two-equation system:
       L_a(Z) - t X = -t^2   (mod t^n)
       L_a(W) - t^2 X = 0    (mod t^n)
    """
    cols: List[Dict[int, int]] = []
    # Z_j in rows 0..n-1
    for j in range(n):
        vec: Dict[int, int] = {}
        if 3 * j < n:
            vec[3 * j] = (vec.get(3 * j, 0) + 1) % 3
        if a + j < n:
            vec[a + j] = (vec.get(a + j, 0) + 1) % 3
        if any(vec.values()):
            cols.append(vec)
    # W_j in rows n..2n-1
    for j in range(n):
        vec = {}
        if 3 * j < n:
            vec[n + 3 * j] = (vec.get(n + 3 * j, 0) + 1) % 3
        if a + j < n:
            vec[n + a + j] = (vec.get(n + a + j, 0) + 1) % 3
        if any(vec.values()):
            cols.append(vec)
    # X_j coupling eq1 (-t^{j+1}) and eq2 (-t^{j+2})
    for j in range(n):
        vec = {}
        if j + 1 < n:
            vec[j + 1] = 2
        if j + 2 < n:
            vec[n + j + 2] = 2
        if vec:
            cols.append(vec)
    rhs = {2: 2} if 2 < n else {}
    return sparse_in_span(3, cols, rhs)


def seed_bruteforce_mod_n(a: int, n: int) -> bool:
    """Direct brute-force enumeration of X, Z, W in F_3[t]/(t^n) for small n."""
    img = set()
    for z in range(3 ** n):
        digits = [(z // (3 ** j)) % 3 for j in range(n)]
        out = [0] * n
        for j in range(n):
            if 3 * j < n:
                out[3 * j] = (out[3 * j] + digits[j]) % 3
            if a + j < n:
                out[a + j] = (out[a + j] + digits[j]) % 3
        val = 0
        pw = 1
        for d in out:
            val += d * pw
            pw *= 3
        img.add(val)

    for x in range(3 ** n):
        digits = [(x // (3 ** j)) % 3 for j in range(n)]
        r1 = [0] + digits[:-1]
        if n > 2:
            r1[2] = (r1[2] - 1) % 3
        v1 = sum(r1[j] * (3 ** j) for j in range(n))
        if v1 not in img:
            continue
        r2 = ([0, 0] + digits[:-2]) if n >= 2 else [0] * n
        v2 = sum(r2[j] * (3 ** j) for j in range(n))
        if v2 in img:
            return True
    return False


def seed_oracle(a: int) -> Tuple[bool, Optional[int]]:
    """Exact integral solubility and first failing precision via sparse linear algebra."""
    C = (3 * a + 1) // 2  # ceil(3a/2)
    if seed_eliminated_mod_n(a, C):
        return True, None
    # Binary search / linear scan for exact first failing precision
    lo, hi = 1, C
    while lo < hi:
        mid = (lo + hi) // 2
        if seed_eliminated_mod_n(a, mid):
            lo = mid + 1
        else:
            hi = mid
    return False, lo


# ---------------------------------------------------------------------------
# 2. Proved orbit recurrence, 2-state / 3-state DFAs, and base-3 regex
# ---------------------------------------------------------------------------

def to_base_p(x: int, p: int) -> str:
    if x == 0:
        return "0"
    digits = []
    while x:
        digits.append(str(x % p))
        x //= p
    return "".join(reversed(digits))


def seed_orbit(a: int) -> Tuple[bool, Optional[int], List[int]]:
    """Deterministic upward orbit v_0 = a+1, v_{i+1} = a + ceil(v_i / 3)."""
    C = (3 * a + 1) // 2
    v = a + 1
    path = [v]
    while v < C:
        if v % 3 == 2:
            return False, v + 1, path
        v = a + (v + 2) // 3
        path.append(v)
    return True, None, path


def seed_dfa_delta(a: int) -> Tuple[bool, Optional[int], Optional[int]]:
    """2-state DFA on LSB-to-MSB base-3 digits of Delta = a - 2.

    Returns (soluble, first_failing_step_i, first_failing_precision).
    """
    delta = a - 2
    eps = 0
    q = delta
    i = 0
    while q > 0:
        c = q % 3
        eps_next = c - eps
        if eps_next not in (0, 1):
            delta_i = q - eps
            return False, i, (3 * a - delta_i) // 2 + 1
        eps = eps_next
        q //= 3
        i += 1
    return True, None, None


SEED_BASE3_REGEX = re.compile(r"^(10+|(2*10*)?(12*10*)*20*)$")


def seed_regex(a: int) -> bool:
    assert a >= 4
    return bool(SEED_BASE3_REGEX.match(to_base_p(a, 3)))


# ---------------------------------------------------------------------------
# 3. Constructive witnesses: explicit power-series solutions & dual functionals
# ---------------------------------------------------------------------------

def eval_L_a_mod(a: int, series: Dict[int, int], prec: int) -> Dict[int, int]:
    """Compute L_a(U) = U^3 + t^a U mod t^prec over F_3."""
    out: Dict[int, int] = {}
    for j, c in series.items():
        c %= 3
        if not c:
            continue
        if 3 * j < prec:
            out[3 * j] = (out.get(3 * j, 0) + c) % 3
        if a + j < prec:
            out[a + j] = (out.get(a + j, 0) + c) % 3
    return {k: v for k, v in out.items() if v}


def construct_seed_solution(a: int, prec: int) -> Tuple[Dict[int, int], Dict[int, int], Dict[int, int]]:
    """Construct explicit (X, Z, W) mod t^prec solving the original two equations."""
    sol, _, path = seed_orbit(a)
    assert sol, f"a={a} is insoluble"
    D: Dict[int, int] = {}
    Z: Dict[int, int] = {}
    # Telescoping finite path: sum_{i=0}^{r-1} (-1)^{i+1} g_i = -t^{a+1} + (-1)^r t^{v_r}
    r = len(path) - 1
    for i in range(r):
        v = path[i]
        sign = (-1) ** (i + 1) % 3
        if v % 3 == 0:
            j = v // 3
            D[j] = (D.get(j, 0) + sign) % 3
        else:
            k = (v - 1) // 3
            # g_i = Phi_a(0, -t^k) = t^v + t^{f(v)}, so Z gets -sign
            Z[k] = (Z.get(k, 0) - sign) % 3

    # Cancel (-1)^r t^{v_r} using explicit preimage U_{v_r} of L_a
    vr = path[-1]
    tail_coeff = (-((-1) ** r)) % 3  # want L_a(D_tail) = -(-1)^r t^{vr}
    if a % 2 == 0 and vr == 3 * a // 2:
        # L_a(-t^{a/2}) = t^{3a/2}
        D[a // 2] = (D.get(a // 2, 0) - tail_coeff) % 3
    else:
        w = vr
        s = 0
        while w - a < prec:
            c = (tail_coeff * ((-1) ** s)) % 3
            D[w - a] = (D.get(w - a, 0) + c) % 3
            w = 3 * (w - a)
            s += 1

    D = {k: v for k, v in D.items() if v % 3}
    Z = {k: v for k, v in Z.items() if v % 3}
    # Recover W = D + t and X = t + L_a(Z)/t
    W = dict(D)
    W[1] = (W.get(1, 0) + 1) % 3
    W = {k: v for k, v in W.items() if v % 3}

    LaZ = eval_L_a_mod(a, Z, prec + 1)
    assert 0 not in LaZ, "Z must lie in tR"
    X: Dict[int, int] = {1: 1}
    for e, c in LaZ.items():
        if e - 1 < prec:
            X[e - 1] = (X.get(e - 1, 0) + c) % 3
    X = {k: v for k, v in X.items() if v % 3}
    return X, Z, W


def verify_seed_solution(a: int, prec: int = 120) -> None:
    """Verify explicit (X, Z, W) satisfies BOTH original equations mod t^prec."""
    X, Z, W = construct_seed_solution(a, prec)
    # Check eq1: L_a(Z) == t X - t^2 (mod t^prec)
    lhs1 = eval_L_a_mod(a, Z, prec)
    rhs1: Dict[int, int] = {2: 2} if 2 < prec else {}
    for e, c in X.items():
        if e + 1 < prec:
            rhs1[e + 1] = (rhs1.get(e + 1, 0) + c) % 3
    rhs1 = {k: v for k, v in rhs1.items() if v % 3}
    assert lhs1 == rhs1, f"Eq1 failed at a={a}"

    # Check eq2: L_a(W) == t^2 X (mod t^prec)
    lhs2 = eval_L_a_mod(a, W, prec)
    rhs2 = {e + 2: c % 3 for e, c in X.items() if e + 2 < prec and c % 3}
    assert lhs2 == rhs2, f"Eq2 failed at a={a}"


def construct_and_verify_obstruction(a: int) -> int:
    """Construct the explicit dual functional Lambda on R/(t^{v_k+1}) and verify
    it vanishes on all generators of Im(Phi_a) while Lambda(-t^{a+1}) != 0,
    and verify a solution exists mod t^{v_k}.
    """
    sol, fail_prec, path = seed_orbit(a)
    assert not sol and fail_prec is not None
    vk = path[-1]
    assert fail_prec == vk + 1

    # Downward recursion for chi on 0..vk
    chi = [0] * (vk + 1)
    chi[vk] = 1
    for v in range(vk - 1, -1, -1):
        if v % 3 != 2:
            fv = a + (v + 2) // 3
            if fv <= vk:
                chi[v] = (-chi[fv]) % 3

    # Verify Lambda vanishes on every D-generator and Z-generator mod t^{vk+1}
    for j in range(vk + 1):
        val = 0
        if 3 * j <= vk:
            val = (val + chi[3 * j]) % 3
        if a + j <= vk:
            val = (val + chi[a + j]) % 3
        assert val == 0, f"Dual failed on D_{j} at a={a}"

        val = 0
        if 3 * j + 1 <= vk:
            val = (val + 2 * chi[3 * j + 1]) % 3
        if a + 1 + j <= vk:
            val = (val + 2 * chi[a + 1 + j]) % 3
        assert val == 0, f"Dual failed on Z_{j} at a={a}"

    # Verify Lambda(-t^{a+1}) != 0
    rhs_val = (2 * chi[a + 1]) % 3
    k_steps = len(path) - 1
    assert rhs_val == ((-1) ** (k_steps + 1)) % 3 and rhs_val != 0

    # Verify explicit solution exists mod t^{vk}
    D: Dict[int, int] = {}
    Z: Dict[int, int] = {}
    for i in range(k_steps):
        v = path[i]
        sign = (-1) ** (i + 1) % 3
        if v % 3 == 0:
            D[v // 3] = (D.get(v // 3, 0) + sign) % 3
        else:
            Z[(v - 1) // 3] = (Z.get((v - 1) // 3, 0) - sign) % 3
    LaD = eval_L_a_mod(a, D, vk)
    LaZ = eval_L_a_mod(a, Z, vk)
    diff = dict(LaD)
    for e, c in LaZ.items():
        if e + 1 < vk:
            diff[e + 1] = (diff.get(e + 1, 0) - c) % 3
    diff = {k: v for k, v in diff.items() if v % 3}
    expected = {a + 1: 2} if a + 1 < vk else {}
    assert diff == expected, f"Mod t^vk witness failed at a={a}"
    return fail_prec


# ---------------------------------------------------------------------------
# 4. General Forest Theorem (arbitrary p, distinct shifts mod p, unequal drifts)
# ---------------------------------------------------------------------------

def single_conductor(p: int, a: int, lam: int, s: int = 0) -> int:
    """Least C with t^C R subseteq t^s (U^p + lam t^a U)(R) over F_p[[t]]."""
    if a % (p - 1) == 0:
        B = (p * a) // (p - 1) + s
        return B if (1 + lam) % p != 0 else B + 1
    return (p * a) // (p - 1) + 1 + s


def forest_oracle(
    p: int,
    terms: Sequence[Tuple[int, int, int, int]],
    rhs: Dict[int, int],
) -> Tuple[bool, Optional[int]]:
    """Exact Forest Theorem decision procedure for
       sum_l beta_l t^{s_l} (Z_l^p + lam_l t^{a_l} Z_l) = F(t)
    when the shifts s_l are pairwise distinct modulo p.
    `terms` is a sequence of (s_l, a_l, lam_l, beta_l).
    Returns (soluble, first_failing_precision).
    """
    mods = [s % p for (s, _, _, _) in terms]
    assert len(set(mods)) == len(mods), "Shifts must be pairwise distinct mod p"
    C = min(single_conductor(p, a, lam, s) for (s, a, lam, _) in terms)
    by_mod = {s % p: (s, a, lam, beta) for (s, a, lam, beta) in terms}

    root_acc: Dict[int, int] = {}
    for exp, coeff in rhs.items():
        w_coeff = coeff % p
        if w_coeff == 0 or exp >= C:
            continue
        v = exp
        while v < C:
            r = v % p
            if r not in by_mod:
                break
            s, a, lam, _ = by_mod[r]
            if v < s:
                break
            j = (v - s) // p
            nxt = a + s + j
            if nxt <= v:  # hits dead self-loop B_l when 1 + lam == 0
                break
            v = nxt
            w_coeff = (-lam * w_coeff) % p
        if v < C:
            root_acc[v] = (root_acc.get(v, 0) + w_coeff) % p

    bad_roots = [r for r, val in root_acc.items() if val % p != 0]
    if not bad_roots:
        return True, None
    return False, min(bad_roots) + 1


def general_matrix_mod_n(
    p: int,
    terms: Sequence[Tuple[int, int, int, int]],
    rhs: Dict[int, int],
    n: int,
) -> bool:
    cols: List[Dict[int, int]] = []
    for (s, a, lam, beta) in terms:
        for j in range(n):
            u = p * j + s
            w = a + s + j
            vec: Dict[int, int] = {}
            if u < n:
                vec[u] = (vec.get(u, 0) + beta) % p
            if w < n:
                vec[w] = (vec.get(w, 0) + beta * lam) % p
            if any(vec.values()):
                cols.append(vec)
    rhs_trunc = {e: c for e, c in rhs.items() if e < n}
    return sparse_in_span(p, cols, rhs_trunc)


def two_row_coupled_check(
    p: int,
    a1: int,
    lam1: int,
    alpha1: int,
    r1: int,
    h1: Dict[int, int],
    a2: int,
    lam2: int,
    alpha2: int,
    r2: int,
    h2: Dict[int, int],
) -> Tuple[bool, Optional[int]]:
    """Exact decision via integrality shift + Forest Theorem for:
       L_{a1, lam1}(Z) = alpha1 t^{r1} X + h1(t),
       L_{a2, lam2}(W) = alpha2 t^{r2} X + h2(t),
    assuming 1 <= r1 <= a1, r2 > r1, p does not divide (r2 - r1),
    and a1 > (p - 1) * ceil(r1 / p).
    """
    assert 1 <= r1 <= a1 and r2 > r1 and (r2 - r1) % p != 0
    k0 = (r1 + p - 1) // p
    a1_shift = a1 - (p - 1) * k0
    assert a1_shift >= 1

    # Step 1: check row 1 mod t^{r1}: Z^p == h1 (mod t^{r1})
    z0: Dict[int, int] = {}
    for e, c in h1.items():
        if e < r1 and c % p != 0:
            if e % p != 0:
                return False, e + 1
            z0[e // p] = c % p

    # Step 2: build F(t) = h2 - mu * t^s * (h1 - L_{a1, lam1}(z0))
    s = r2 - r1
    mu = (alpha2 * pow(alpha1, -1, p)) % p
    rhs: Dict[int, int] = {}
    for e, c in h2.items():
        rhs[e] = (rhs.get(e, 0) + c) % p
    for e, c in h1.items():
        rhs[e + s] = (rhs.get(e + s, 0) - mu * c) % p
    for j, c in z0.items():
        rhs[p * j + s] = (rhs.get(p * j + s, 0) + mu * c) % p
        rhs[a1 + j + s] = (rhs.get(a1 + j + s, 0) + mu * lam1 * c) % p
    rhs = {e: c % p for e, c in rhs.items() if c % p}

    terms = [
        (0, a2, lam2, 1),
        (s + p * k0, a1_shift, lam1, (-mu) % p),
    ]
    return forest_oracle(p, terms, rhs)


def two_row_original_matrix_mod_n(
    p: int,
    a1: int,
    lam1: int,
    alpha1: int,
    r1: int,
    h1: Dict[int, int],
    a2: int,
    lam2: int,
    alpha2: int,
    r2: int,
    h2: Dict[int, int],
    n: int,
) -> bool:
    """Direct sparse linear algebra check on the UNELIMINATED two-row system mod t^n."""
    cols: List[Dict[int, int]] = []
    # Z_j in rows 0..n-1
    for j in range(n):
        vec: Dict[int, int] = {}
        if p * j < n:
            vec[p * j] = (vec.get(p * j, 0) + 1) % p
        if a1 + j < n:
            vec[a1 + j] = (vec.get(a1 + j, 0) + lam1) % p
        if any(vec.values()):
            cols.append(vec)
    # W_j in rows n..2n-1
    for j in range(n):
        vec = {}
        if p * j < n:
            vec[n + p * j] = (vec.get(n + p * j, 0) + 1) % p
        if a2 + j < n:
            vec[n + a2 + j] = (vec.get(n + a2 + j, 0) + lam2) % p
        if any(vec.values()):
            cols.append(vec)
    # X_j
    for j in range(n):
        vec = {}
        if j + r1 < n:
            vec[j + r1] = (-alpha1) % p
        if j + r2 < n:
            vec[n + j + r2] = (-alpha2) % p
        if vec:
            cols.append(vec)
    rhs: Dict[int, int] = {}
    for e, c in h1.items():
        if e < n and c % p:
            rhs[e] = c % p
    for e, c in h2.items():
        if e < n and c % p:
            rhs[n + e] = c % p
    return sparse_in_span(p, cols, rhs)


# ---------------------------------------------------------------------------
# 5. Main verification & reporting suite
# ---------------------------------------------------------------------------

def main() -> None:
    print("=" * 74)
    print("1. REPRODUCING PRELIMINARY CHECKS & FULL SEED ORACLE (p=3, a=4..200)")
    print("=" * 74)
    prelim_expected = {8: 12, 12: 18, 17: 24, 20: 30, 21: 30}
    for a, exp_fail in prelim_expected.items():
        sol, fail = seed_oracle(a)
        o_sol, o_fail, path = seed_orbit(a)
        d_sol, d_step, d_fail = seed_dfa_delta(a)
        assert not sol and fail == exp_fail == o_fail == d_fail
        print(
            f"  a={a:2d} (base3={to_base_p(a, 3):>3s}, Delta={a-2:2d}={to_base_p(a-2, 3):>3s}_3): "
            f"insoluble, first failing precision = {fail}, orbit = {path}"
        )

    # Brute-force check on original (X, Z, W) system for small cases
    for a, ns in [(4, (5, 6)), (5, (7, 8)), (6, (8, 9)), (7, (8, 9))]:
        for n in ns:
            bf = seed_bruteforce_mod_n(a, n)
            orig = seed_original_system_mod_n(a, n)
            elim = seed_eliminated_mod_n(a, n)
            assert bf == orig == elim, f"Brute-force mismatch at a={a}, n={n}"
    print("  Brute-force (X,Z,W) enumeration matches linear oracles on a=4..7.")

    # Full uneliminated two-equation sparse check for a = 4..30 at ALL precisions 1..C+1
    for a in range(4, 31):
        C = (3 * a + 1) // 2
        o_sol, o_fail, _ = seed_orbit(a)
        for n in range(1, C + 2):
            expected = True if o_sol else (n < o_fail)
            assert seed_original_system_mod_n(a, n) == expected
            assert seed_eliminated_mod_n(a, n) == expected
    print("  Uneliminated 2-equation system matches eliminated oracle for a=4..30, all n=1..C+1.")

    # Full eliminated sparse oracle + explicit solutions/obstructions for a = 4..200
    soluble_up_to_200 = []
    for a in range(4, 201):
        sol, fail = seed_oracle(a)
        o_sol, o_fail, _ = seed_orbit(a)
        d_sol, _, d_fail = seed_dfa_delta(a)
        r_sol = seed_regex(a)
        assert sol == o_sol == d_sol == r_sol, f"Rule mismatch at a={a}"
        assert fail == o_fail == d_fail, f"Fail precision mismatch at a={a}"
        if sol:
            soluble_up_to_200.append(a)
            if a <= 80:
                verify_seed_solution(a, prec=max(120, 2 * a + 20))
        else:
            if a <= 80:
                assert construct_and_verify_obstruction(a) == fail
    print(
        f"  Exact match across oracle, orbit, 2-state DFA, and base-3 regex for ALL a=4..200 "
        f"({len(soluble_up_to_200)} soluble)."
    )
    print("  Explicit power-series solutions (mod t^120+) and dual obstructions verified for a=4..80.")

    print("\n" + "=" * 74)
    print("2. EXACT COUNTING FORMULA, CONGRUENCE WITNESSES, & SENSITIVITY")
    print("=" * 74)
    for k in range(1, 9):
        cnt = sum(1 for delta in range(3 ** k, 3 ** (k + 1)) if seed_dfa_delta(delta + 2)[0])
        assert cnt == 3 * (2 ** (k - 1))
        cum = sum(1 for a in range(4, 3 ** (k + 1) + 2) if seed_dfa_delta(a)[0])
        assert cum == 3 * (2 ** k - 1)
        print(
            f"  k={k}: soluble Delta in [3^{k}, 3^{k+1}) = {cnt:4d} (= 3*2^{k-1}), "
            f"cumulative in [4, 3^{k+1}+2) = {cum:4d} (= 3*(2^{k}-1))"
        )

    # Verify explicit congruence counterexample for every modulus M in 1..60
    for M in range(1, 61):
        r = 0
        u = M
        while u % 3 == 0:
            u //= 3
            r += 1
        # Euler totient phi(u)
        d = sum(1 for x in range(1, u + 1) if math.gcd(x, u) == 1)
        a_plus = 3 ** (r + d) + 2
        a_minus = 2 * (3 ** (r + 2 * d)) - 3 ** (r + d) + 2
        assert (a_minus - a_plus) % M == 0
        assert seed_dfa_delta(a_plus)[0] is True
        assert seed_dfa_delta(a_minus)[0] is False
    print("  Explicit modulus counterexample (a_+ === a_- mod M) verified for ALL M=1..60.")

    # Verify full-digit sensitivity at a = 3^m + 2 for m = 1..10
    for m in range(1, 11):
        a = 3 ** m + 2
        assert seed_dfa_delta(a)[0] is True
        # Flip d_0: 2 -> 1
        assert seed_dfa_delta(3 ** m + 1)[0] is False
        # Flip d_j (1 <= j < m): 0 -> 2
        for j in range(1, m):
            assert seed_dfa_delta(a + 2 * (3 ** j))[0] is False
        # Flip d_m: 1 -> 2
        assert seed_dfa_delta(2 * (3 ** m) + 2)[0] is False
    print("  Full base-3 digit sensitivity (m+1 sensitive digits at a=3^m+2) verified for m=1..10.")

    print("\n" + "=" * 74)
    print("3. WIDENED FAMILIES: GENERAL FOREST THEOREM & PRIME VARIATIONS")
    print("=" * 74)

    # 3a. p = 2 seed: always insoluble at 2a+1
    for a in range(3, 30):
        C = 2 * a + 1
        assert not general_matrix_mod_n(2, [(0, a, 1, 1), (1, a, 1, 1)], {a + 1: 1}, C)
        assert general_matrix_mod_n(2, [(0, a, 1, 1), (1, a, 1, 1)], {a + 1: 1}, C - 1)
        f_sol, f_fail = forest_oracle(2, [(0, a, 1, 1), (1, a, 1, 1)], {a + 1: 1})
        assert (not f_sol) and f_fail == 2 * a + 1
    print("  p=2 seed: insoluble for ALL a=3..29 with exact first failing precision 2a+1.")

    # 3b. p = 3, lambda = -1 (U^3 - t^a U)
    for a in range(4, 60):
        terms = [(0, a, 2, 1), (1, a, 2, 2)]
        f_sol, f_fail = forest_oracle(3, terms, {a + 1: 2})
        C = single_conductor(3, a, 2, 0)
        assert general_matrix_mod_n(3, terms, {a + 1: 2}, C) == f_sol
        if a % 2 == 0:
            assert not f_sol
        else:
            assert f_sol == seed_dfa_delta(a)[0]
    print("  p=3, lambda=-1: identical to lambda=+1 on odd a, ALWAYS insoluble on even a (a=4..59).")

    # 3c. General odd p in {5, 7}: seed L_a(D) - t L_a(Z) = -t^{a+1} and exact count p*2^{k-1}
    for p in (5, 7):
        for a in range(p, 5 * p + 15):
            terms = [(0, a, 1, 1), (1, a, 1, p - 1)]
            rhs = {a + 1: p - 1}
            f_sol, f_fail = forest_oracle(p, terms, rhs)
            C = single_conductor(p, a, 1, 0)
            assert general_matrix_mod_n(p, terms, rhs, C) == f_sol
            if not f_sol:
                assert general_matrix_mod_n(p, terms, rhs, f_fail - 1)
                assert not general_matrix_mod_n(p, terms, rhs, f_fail)
        # Verify exact interval count p * 2^{k-1} for Delta in [p^k, p^{k+1})
        for k in range(1, 4):
            cnt = 0
            for delta in range(p ** k, p ** (k + 1)):
                d = delta
                while d > 0:
                    if d % p == 0:
                        d //= p
                    elif d % p == 1:
                        d = (d - (p - 1) ** 2) // p
                    else:
                        break
                if d <= 0:
                    cnt += 1
            assert cnt == p * (2 ** (k - 1))
    print("  p=5,7 seeds: Forest Theorem matches matrix oracle and exact count p*2^{k-1} verified.")

    # 3d. Randomized two-row coupled affine systems (unequal drifts, r1 >= 1, arbitrary h1, h2)
    rng = random.Random(20261210)
    for trial in range(60):
        p = rng.choice([3, 5, 7])
        r1 = rng.randint(1, 5)
        k0 = (r1 + p - 1) // p
        a1 = rng.randint(max(r1, (p - 1) * k0 + 1), max(r1, (p - 1) * k0 + 1) + 12)
        s = rng.choice([x for x in range(1, 2 * p) if x % p != 0])
        r2 = r1 + s
        a2 = rng.randint(4, 18)
        lam1 = rng.randint(1, p - 1)
        lam2 = rng.randint(1, p - 1)
        alpha1 = rng.randint(1, p - 1)
        alpha2 = rng.randint(1, p - 1)
        C_bound = min(single_conductor(p, a2, lam2, 0), single_conductor(p, a1, lam1, s))
        # Build h1 (sometimes failing mod t^{r1}, mostly passing mod t^{r1})
        h1: Dict[int, int] = {}
        if rng.random() < 0.85:
            for e in range(0, r1, p):
                if rng.random() < 0.5:
                    h1[e] = rng.randint(1, p - 1)
            for _ in range(rng.randint(0, 3)):
                h1[rng.randint(r1, C_bound + 2)] = rng.randint(1, p - 1)
        else:
            h1[rng.randint(0, C_bound)] = rng.randint(1, p - 1)
        h2 = {rng.randint(0, C_bound + 2): rng.randint(1, p - 1) for _ in range(rng.randint(1, 4))}

        f_sol, f_fail = two_row_coupled_check(p, a1, lam1, alpha1, r1, h1, a2, lam2, alpha2, r2, h2)
        m_sol = two_row_original_matrix_mod_n(p, a1, lam1, alpha1, r1, h1, a2, lam2, alpha2, r2, h2, C_bound)
        assert f_sol == m_sol, f"Two-row coupled mismatch on trial {trial}"
        if not f_sol and f_fail is not None:
            # Verify failure at f_fail (for row-1 failure, check directly on eq1 mod f_fail)
            assert not two_row_original_matrix_mod_n(p, a1, lam1, alpha1, r1, h1, a2, lam2, alpha2, r2, h2, f_fail)
    print("  60/60 randomized two-row coupled affine systems (unequal drifts, r1>=1, multi-term RHS) EXACT MATCH.")

    print("\n" + "=" * 74)
    print("4. SHARP BOUNDARY COUNTEREXAMPLES (WHERE FOREST HYPOTHESES ARE NECESSARY)")
    print("=" * 74)

    # 4a. Congruent shifts s = (0, 3) over F_3: out-degree 2 bridges every a >= 4
    for a in range(4, 30):
        C = (3 * a + 1) // 2
        assert general_matrix_mod_n(3, [(0, a, 1, 1), (3, a, 1, 2)], {a + 1: 2}, C)
    print("  Boundary A (congruent shifts s0=0, s1=3 mod 3): ALL a=4..29 soluble via shift-difference bridge.")

    # 4b. Non-constant unit multiplier mu(t) = 1 + t^2 over F_3:
    # At a=12, seed is INSOLUBLE (dead root 17), but mu=1+t^2 is SOLUBLE via cancellation of t^17!
    # At a=33, seed is SOLUBLE, but mu=1+t^2 is INSOLUBLE!
    def check_mu_1_plus_t2(a: int) -> bool:
        C = (3 * a + 1) // 2
        cols = []
        for j in range(C):
            v1 = {}
            if 3 * j < C:
                v1[3 * j] = (v1.get(3 * j, 0) + 1) % 3
            if a + j < C:
                v1[a + j] = (v1.get(a + j, 0) + 1) % 3
            cols.append(v1)
            v2 = {}
            for e in (3 * j + 1, 3 * j + 3, a + j + 1, a + j + 3):
                if e < C:
                    v2[e] = (v2.get(e, 0) + 2) % 3
            cols.append(v2)
        return sparse_in_span(3, cols, {a + 1: 2})

    assert (not seed_dfa_delta(12)[0]) and check_mu_1_plus_t2(12)
    assert seed_dfa_delta(33)[0] and (not check_mu_1_plus_t2(33))
    print("  Boundary B (unit multiplier mu=1+t^2): flips a=12 (False->True via t^17 cancellation) and a=33 (True->False).")

    # 4c. Integrality constraint necessity when r1 >= 2:
    # p=3, a1=a2=5, r1=4, r2=5, h1=0, h2=t^4:
    # Naive eliminated equation L_5(W) - t L_5(Z) = t^4 IS soluble (Z=-t moves t^4 -> -t^6 -> t^7 -> -t^8 = C),
    # whereas coupled system L_5(Z) = t^4 X, L_5(W) = t^5 X + t^4 is INSOLUBLE (Z in t^2 R forbids Z=-t)!
    naive_sol = general_matrix_mod_n(3, [(0, 5, 1, 1), (1, 5, 1, 2)], {4: 1}, 8)
    true_sol_matrix = two_row_original_matrix_mod_n(3, 5, 1, 1, 4, {}, 5, 1, 1, 5, {4: 1}, 8)
    true_sol_forest, true_fail = two_row_coupled_check(3, 5, 1, 1, 4, {}, 5, 1, 1, 5, {4: 1})
    assert naive_sol is True and true_sol_matrix is False and true_sol_forest is False and true_fail == 5
    print("  Boundary C (r1=4, r2=5, h1=0, h2=t^4, a=5): naive elimination True, true coupled system False (fails at n=5).")

    # 4d. Non-prime residue field F_9 = F_3[i]/(i^2+1) at a = 6:
    # Represent F_9 elements as (x0, x1) in F_3^2; Frobenius (x0, x1)^3 = (x0, -x1).
    # Solve L_6(D) - t L_6(Z) = gamma * t^7 mod t^10 over F_9 (as an F_3-linear system of dim 20).
    def check_F9_a6(gamma: Tuple[int, int]) -> bool:
        n = 10  # C = 10 over F_9 since c^3 + c is NOT surjective on F_9 at v=9!
        cols: List[Dict[int, int]] = []
        # For each j and each F_3-basis element of F_9: e0=(1,0), e1=(0,1)
        # e0^3 = (1,0), e1^3 = (0,2)
        for shift, sign in [(0, 1), (1, 2)]:
            for j in range(n):
                for (c0, c1), (f0, f1) in [((1, 0), (1, 0)), ((0, 1), (0, 2))]:
                    vec: Dict[int, int] = {}
                    u = 3 * j + shift
                    w = 6 + j + shift
                    if u < n:
                        vec[2 * u] = (vec.get(2 * u, 0) + sign * f0) % 3
                        vec[2 * u + 1] = (vec.get(2 * u + 1, 0) + sign * f1) % 3
                    if w < n:
                        vec[2 * w] = (vec.get(2 * w, 0) + sign * c0) % 3
                        vec[2 * w + 1] = (vec.get(2 * w + 1, 0) + sign * c1) % 3
                    if any(vec.values()):
                        cols.append(vec)
        rhs = {2 * 7: gamma[0] % 3, 2 * 7 + 1: gamma[1] % 3}
        return sparse_in_span(3, cols, rhs)

    assert check_F9_a6((1, 0)) is True   # gamma = 1 in F_3 -> soluble
    assert check_F9_a6((0, 1)) is False  # gamma = i in F_9 \ F_3 -> INSOLUBLE at v=9!
    print("  Boundary D (F_9[[t]] at a=6): gamma=1 soluble, gamma=i insoluble (Im(c^3+c) = F_3 != F_9).")

    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
