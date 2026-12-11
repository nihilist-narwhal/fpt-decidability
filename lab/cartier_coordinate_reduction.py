"""Round 2 verification: Cartier cross-product coordinate reduction for
coupled additive equations L_a(D) - t * mu(t) * L_a(Z) = -t^{a+1} over F_3[[t]],
and the p=5 cubic-compression obstruction.

Covers:
  1. Exact resolution of mu(t) = 1 + t^2 (t + t^3 case) via D = Y + t Z ->
     L_a(Y) - t L_{a+2}(Z), verifying all a = 4..200 and explaining flips at a = 12, 33.
  2. Main target mu(t) = 1 + t (t + t^2 case) and arbitrary units mu(t) with [t^1]mu != 0:
     independent sparse linear algebra oracle vs Theorem A/B (soluble iff a = 3^r + 2,
     exact first failing precision (3a-m)/2 + (1 if m=2 mod 3 else 2)), plus explicit
     monomial-Z power-series solutions and Cartier (u; U, V) lower-triangular verification.
  3. Spillover-vs-linear collision test for mu(t) = 1 +- t^4 (e = 1):
     soluble iff m in {1, 4, 7} for 1 + t^4 and m in {1, 4, 7, 10} for 1 - t^4.
  4. Symbolic verification of the Cartier cross-product identity and determinant
     det(M) = tilde_mu_0 * u(t) on random units mu(t) in F_3[[t]]^x.
  5. Exhaustive verification of the p = 5 obstruction: no nonzero u in F_5((t))
     compresses D^5 - (t + t^2 + t^3) Z^5 into 2 residue classes mod 5.

Run from the repository root:
    python3 lab/cartier_coordinate_reduction.py
"""

from __future__ import annotations

from itertools import combinations
import random
from typing import Dict, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# 1. Independent sparse linear algebra oracle over F_p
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


def original_mu_mod_n(a: int, mu: Dict[int, int], n: int) -> bool:
    """Independent oracle for L_a(D) - t * mu(t) * L_a(Z) = -t^{a+1} (mod t^n) over F_3."""
    if a + 1 >= n:
        return True
    cols: List[Dict[int, int]] = []
    for j in range(n):
        v1: Dict[int, int] = {}
        if 3 * j < n:
            v1[3 * j] = (v1.get(3 * j, 0) + 1) % 3
        if a + j < n:
            v1[a + j] = (v1.get(a + j, 0) + 1) % 3
        if any(v1.values()):
            cols.append(v1)

        v2: Dict[int, int] = {}
        for d, c in mu.items():
            if c % 3 == 0:
                continue
            for base in (3 * j + 1, a + j + 1):
                e = base + d
                if e < n:
                    v2[e] = (v2.get(e, 0) - c) % 3
        if any(v2.values()):
            cols.append(v2)
    return sparse_in_span(3, cols, {a + 1: 2})


def original_mu_oracle(a: int, mu: Dict[int, int]) -> Tuple[bool, Optional[int]]:
    """Exact integral solubility and first failing precision via original coordinates."""
    C = (3 * a + 1) // 2
    if original_mu_mod_n(a, mu, C):
        return True, None
    lo, hi = 1, C
    while lo < hi:
        mid = (lo + hi) // 2
        if original_mu_mod_n(a, mu, mid):
            lo = mid + 1
        else:
            hi = mid
    return False, lo


def uv_transformed_t_plus_t2_mod_n(a: int, n: int) -> bool:
    """Independent check of the transformed (U, V) equation for mu = 1 + t:
       U^3 - t V^3 + t^a [(1 + t + t^2) U + t(1 - t) V] = -(1 - t) t^{a+1} (mod t^n).
    """
    cols: List[Dict[int, int]] = []
    for j in range(n):
        # Column U_j: t^{3j} + t^{a+j} + t^{a+j+1} + t^{a+j+2}
        v1: Dict[int, int] = {}
        for e in (3 * j, a + j, a + j + 1, a + j + 2):
            if e < n:
                v1[e] = (v1.get(e, 0) + 1) % 3
        if any(v1.values()):
            cols.append(v1)
        # Column V_j: -t^{3j+1} + t^{a+j+1} - t^{a+j+2}
        v2: Dict[int, int] = {}
        if 3 * j + 1 < n:
            v2[3 * j + 1] = (v2.get(3 * j + 1, 0) + 2) % 3
        if a + j + 1 < n:
            v2[a + j + 1] = (v2.get(a + j + 1, 0) + 1) % 3
        if a + j + 2 < n:
            v2[a + j + 2] = (v2.get(a + j + 2, 0) + 2) % 3
        if any(v2.values()):
            cols.append(v2)
    rhs: Dict[int, int] = {}
    if a + 1 < n:
        rhs[a + 1] = 2
    if a + 2 < n:
        rhs[a + 2] = 1
    return sparse_in_span(3, cols, rhs)


# ---------------------------------------------------------------------------
# 2. Power-series helpers over F_3[[t]]/(t^prec)
# ---------------------------------------------------------------------------

def series_add(f: Dict[int, int], g: Dict[int, int], sign: int = 1) -> Dict[int, int]:
    out = dict(f)
    for e, c in g.items():
        out[e] = (out.get(e, 0) + sign * c) % 3
    return {e: c for e, c in out.items() if c % 3}


def series_mul(f: Dict[int, int], g: Dict[int, int], prec: int) -> Dict[int, int]:
    out: Dict[int, int] = {}
    for i, ci in f.items():
        for j, cj in g.items():
            if i + j < prec:
                out[i + j] = (out.get(i + j, 0) + ci * cj) % 3
    return {e: c for e, c in out.items() if c % 3}


def series_inv(f: Dict[int, int], prec: int) -> Dict[int, int]:
    """Invert a unit f in F_3[[t]] mod t^prec."""
    c0 = f.get(0, 0) % 3
    assert c0 != 0
    inv0 = 1 if c0 == 1 else 2
    res = {0: inv0}
    for k in range(1, prec):
        s = 0
        for i, ci in f.items():
            if 0 < i <= k:
                s = (s + ci * res.get(k - i, 0)) % 3
        if s:
            res[k] = (-inv0 * s) % 3
    return {e: c for e, c in res.items() if c % 3}


def series_cube(f: Dict[int, int], prec: int) -> Dict[int, int]:
    return {3 * e: c % 3 for e, c in f.items() if 3 * e < prec and c % 3}


def eval_L_a(a: int, f: Dict[int, int], prec: int) -> Dict[int, int]:
    out: Dict[int, int] = {}
    for j, c in f.items():
        c %= 3
        if not c:
            continue
        if 3 * j < prec:
            out[3 * j] = (out.get(3 * j, 0) + c) % 3
        if a + j < prec:
            out[a + j] = (out.get(a + j, 0) + c) % 3
    return {e: c for e, c in out.items() if c % 3}


def cartier_decompose(f: Dict[int, int]) -> Tuple[Dict[int, int], Dict[int, int], Dict[int, int]]:
    """Return (tilde_f0, tilde_f1, tilde_f2) such that
       f(t) = tilde_f0(t)^3 + t * tilde_f1(t)^3 + t^2 * tilde_f2(t)^3 over F_3[[t]].
    """
    parts: List[Dict[int, int]] = [{}, {}, {}]
    for e, c in f.items():
        c %= 3
        if c:
            parts[e % 3][e // 3] = c
    return parts[0], parts[1], parts[2]


# ---------------------------------------------------------------------------
# 3. Proved theorems & explicit solution builders
# ---------------------------------------------------------------------------

def predict_t_plus_t3(a: int) -> Tuple[bool, Optional[int]]:
    """Exact unequal-drift Forest Theorem for L_a(Y) - t L_{a+2}(Z) = -t^{a+1}."""
    C = (3 * a + 1) // 2
    v = a + 1
    while v < C:
        r = v % 3
        if r == 2:
            return False, v + 1
        elif r == 0:
            v = a + v // 3
        else:
            v = a + 3 + (v - 1) // 3
    return True, None


def predict_e0(a: int) -> Tuple[bool, Optional[int]]:
    """Exact classification for L_a(D) - t * mu(t) * L_a(Z) = -t^{a+1}
    whenever mu(0) != 0 and [t^1]mu != 0 (including mu = 1 + t).
    """
    m = a - 2
    while m % 3 == 0:
        m //= 3
    if m == 1:
        return True, None
    if m % 3 == 2:
        return False, (3 * a - m) // 2 + 1
    return False, (3 * a - m) // 2 + 2


def construct_and_verify_t_plus_t2_solution(r: int, prec: int = 160) -> Tuple[Dict[int, int], Dict[int, int]]:
    """Construct explicit (D, Z) with single-monomial Z = (-1)^r t^{(3^r+1)/2}
    solving L_a(D) - (t + t^2) L_a(Z) = -t^{a+1} mod t^prec for a = 3^r + 2.
    """
    a = 3 ** r + 2
    C = (3 * a + 1) // 2
    D: Dict[int, int] = {}
    v = a + 1
    for i in range(r):
        assert v % 3 == 0
        D[v // 3] = ((-1) ** (i + 1)) % 3
        v = a + v // 3
    assert v == C - 1

    Z: Dict[int, int] = {(3 ** r + 1) // 2: ((-1) ** r) % 3}

    # Exact sum is -t^{a+1} + (-1)^r (t^C - t^{C+1}); add (-1)^{r+1} U_C + (-1)^r U_{C+1}
    sign_r = ((-1) ** r) % 3
    for base_exp, coeff in ((C, (-sign_r) % 3), (C + 1, sign_r)):
        w = base_exp
        s = 0
        while w - a < prec:
            D[w - a] = (D.get(w - a, 0) + coeff * ((-1) ** s)) % 3
            w = 3 * (w - a)
            s += 1
    D = {e: c for e, c in D.items() if c % 3}

    # Verify directly in the ORIGINAL equation mod t^prec
    lhs = series_add(eval_L_a(a, D, prec), series_mul({1: 1, 2: 1}, eval_L_a(a, Z, prec), prec), sign=-1)
    assert lhs == {a + 1: 2}, f"Explicit solution verification failed at r={r}, a={a}"
    return D, Z


def verify_cartier_discovery_identities(prec: int = 45) -> None:
    """Test the Cartier cross-product transformation (u; U, V) symbolically on
    mu = 1+t^2, mu = 1+t, mu = 1+-t^4, and 20 random units in F_3[[t]]^x.
    """
    rng = random.Random(20261210)
    samples: List[Tuple[str, Dict[int, int]]] = [
        ("1+t^2", {0: 1, 2: 1}),
        ("1+t", {0: 1, 1: 1}),
        ("1+t^4", {0: 1, 4: 1}),
        ("1-t^4", {0: 1, 4: 2}),
    ]
    for idx in range(20):
        mu = {0: rng.choice([1, 2])}
        for d in range(1, 15):
            c = rng.choice([0, 1, 2])
            if c:
                mu[d] = c
        samples.append((f"rand_{idx}", mu))

    for name, mu in samples:
        tmu0, tmu1, tmu2 = cartier_decompose(mu)
        inv_tmu0 = series_inv(tmu0, prec)
        Q = series_mul(tmu1, inv_tmu0, prec)
        q_cubed = series_cube(Q, prec)
        u = series_add({0: 1}, {e + 1: c for e, c in q_cubed.items() if e + 1 < prec}, sign=-1)

        # Transformation matrix M: [U; V] = [[m11, m12], [m21, m22]] [D; Z]
        m11 = {0: 1}
        q_tmu1_minus_tmu2 = series_add(series_mul(Q, tmu1, prec), tmu2, sign=-1)
        m12 = {e + 1: c for e, c in q_tmu1_minus_tmu2.items() if e + 1 < prec}
        m21 = Q
        t_q_tmu2 = {e + 1: c for e, c in series_mul(Q, tmu2, prec).items() if e + 1 < prec}
        m22 = series_add(tmu0, t_q_tmu2, sign=-1)

        # Verify determinant identity: det(M) == tmu0 * u(t) (mod t^prec)
        det_M = series_add(series_mul(m11, m22, prec), series_mul(m12, m21, prec), sign=-1)
        expected_det = series_mul(tmu0, u, prec)
        assert det_M == expected_det, f"Determinant identity failed for {name}"

        # Verify cubic diagonalization on random (D, Z):
        # u(t) * (D^3 - t * mu(t) * Z^3) == U^3 - t * V^3 (mod t^prec)
        D = {d: rng.choice([0, 1, 2]) for d in range(prec)}
        Z = {d: rng.choice([0, 1, 2]) for d in range(prec)}
        D = {d: c for d, c in D.items() if c}
        Z = {d: c for d, c in Z.items() if c}
        U = series_add(series_mul(m11, D, prec), series_mul(m12, Z, prec))
        V = series_add(series_mul(m21, D, prec), series_mul(m22, Z, prec))

        B = {e + 1: (-c) % 3 for e, c in mu.items() if e + 1 < prec}
        lhs_cubic = series_mul(
            u,
            series_add(series_cube(D, prec), series_mul(B, series_cube(Z, prec), prec)),
            prec,
        )
        rhs_cubic = series_add(
            series_cube(U, prec),
            {e + 1: c for e, c in series_cube(V, prec).items() if e + 1 < prec},
            sign=-1,
        )
        assert lhs_cubic == rhs_cubic, f"Cubic diagonalization failed for {name}"

        # Verify linear part u(t)*(D + B(t)*Z) = P(t)*U + t*S(t)*V has v(coeff of V) >= 1
        # From M^{-1} * u = tmu0^{-1} * [[m22, -m12], [-m21, m11]]
        coeff_V = series_mul(
            inv_tmu0,
            series_add({e: (-c) % 3 for e, c in m12.items()}, B),
            prec,
        )
        assert coeff_V.get(0, 0) == 0, f"v(coeff of V) < 1 failed for {name}"


# ---------------------------------------------------------------------------
# 4. Exhaustive check of p = 5 cubic-compression obstruction
# ---------------------------------------------------------------------------

def verify_p5_compression_obstruction() -> None:
    """Verify over F_5((t^5)) that for B(t) = t + t^2 + t^3 (and t + t^2 + 2t^3),
    all 10 pairs {r1, r2} subset Z/5Z yield rank-2 3x2 Cartier matrices, so NO
    nonzero u in F_5((t)) can make both u and u*B supported on <= 2 residue classes mod 5.
    """
    def poly_mul(p1: Dict[int, int], p2: Dict[int, int]) -> Dict[int, int]:
        out: Dict[int, int] = {}
        for d1, c1 in p1.items():
            for d2, c2 in p2.items():
                out[d1 + d2] = (out.get(d1 + d2, 0) + c1 * c2) % 5
        return {d: c for d, c in out.items() if c}

    def poly_sub(p1: Dict[int, int], p2: Dict[int, int]) -> Dict[int, int]:
        out = dict(p1)
        for d, c in p2.items():
            out[d] = (out.get(d, 0) - c) % 5
        return {d: c for d, c in out.items() if c}

    def det2(m: Sequence[Sequence[Dict[int, int]]]) -> Dict[int, int]:
        return poly_sub(poly_mul(m[0][0], m[1][1]), poly_mul(m[0][1], m[1][0]))

    for label, b in [("t+t^2+t^3", [0, 1, 1, 1, 0]), ("t+t^2+2t^3", [0, 1, 1, 2, 0])]:
        for r1, r2 in combinations(range(5), 2):
            others = [r for r in range(5) if r not in (r1, r2)]
            rows = []
            for r in others:
                row = []
                for i in (r1, r2):
                    j = (r - i) % 5
                    if b[j] == 0:
                        row.append({})
                    else:
                        deg = (i + j - r) // 5
                        row.append({deg: b[j]})
                rows.append(row)
            minors = [det2([rows[0], rows[1]]), det2([rows[0], rows[2]]), det2([rows[1], rows[2]])]
            assert any(bool(m) for m in minors), f"Rank drop for {label} on ({r1},{r2})"


# ---------------------------------------------------------------------------
# 5. Main runner
# ---------------------------------------------------------------------------

def main() -> None:
    print("=" * 74)
    print("1. EXACT RESOLUTION OF t + t^3 (mu = 1 + t^2) VIA D = Y + t Z")
    print("=" * 74)
    mu_t3 = {0: 1, 2: 1}
    flips = []
    for a in range(4, 201):
        pred_sol, pred_fail = predict_t_plus_t3(a)
        act_sol, act_fail = original_mu_oracle(a, mu_t3)
        assert pred_sol == act_sol and pred_fail == act_fail, f"t+t^3 mismatch at a={a}"
        if a in (12, 33):
            flips.append((a, act_sol, act_fail))
    print(f"  Verified L_a(D) - (t+t^3)L_a(Z) = -t^(a+1) against L_a(Y) - t L_(a+2)(Z) for ALL a=4..200.")
    print(f"  Key flips confirmed: a=12 -> soluble={flips[0][1]}; a=33 -> soluble={flips[1][1]}, fail={flips[1][2]}.")

    print("\n" + "=" * 74)
    print("2. MAIN TARGET: L_a(D) - (t + t^2) L_a(Z) = -t^(a+1) (ALL a = 4..260)")
    print("=" * 74)
    mu_t2 = {0: 1, 1: 1}
    sol_main = []
    for a in range(4, 261):
        pred_sol, pred_fail = predict_e0(a)
        C = (3 * a + 1) // 2
        act_sol = original_mu_mod_n(a, mu_t2, C)
        assert act_sol == pred_sol, f"Main target sol mismatch at a={a}"
        if a <= 120:
            # Cross-check transformed (U, V) matrix oracle at precision C and failing precision
            assert uv_transformed_t_plus_t2_mod_n(a, C) == pred_sol
        if not act_sol:
            if a <= 150:
                assert original_mu_mod_n(a, mu_t2, pred_fail - 1) is True
                assert original_mu_mod_n(a, mu_t2, pred_fail) is False
                if a <= 120:
                    assert uv_transformed_t_plus_t2_mod_n(a, pred_fail - 1) is True
                    assert uv_transformed_t_plus_t2_mod_n(a, pred_fail) is False
        else:
            sol_main.append(a)
    print(f"  Soluble a in 4..260: {sol_main} (= 3^r + 2 for r=1..5).")
    print("  Exact match on solvability (a=4..260) and exact first failing precision (a=4..150),")
    print("  and exact equivalence with the transformed (U, V) system (a=4..120).")

    for r in (1, 2, 3, 4):
        _, Z = construct_and_verify_t_plus_t2_solution(r, prec=max(160, 2 * (3 ** r + 2) + 20))
        print(f"  Explicit solution verified for a = 3^{r}+2 = {3**r+2:2d} with monomial Z = {Z}.")

    print("\n" + "=" * 74)
    print("3. UNIVERSAL THEOREM FOR ALL UNITS mu(t) WITH [t^1]mu != 0, & e=1 COLLISION")
    print("=" * 74)
    for name, mu in [
        ("1+t+t^2", {0: 1, 1: 1, 2: 1}),
        ("1+2t+t^2+2t^3+t^5", {0: 1, 1: 2, 2: 1, 3: 2, 5: 1}),
        ("2+t+t^4+t^7", {0: 2, 1: 1, 4: 1, 7: 1}),
    ]:
        for a in range(4, 100):
            pred_sol, pred_fail = predict_e0(a)
            act_sol, act_fail = original_mu_oracle(a, mu)
            assert act_sol == pred_sol and act_fail == pred_fail, f"Universal mismatch {name} at a={a}"
        print(f"  mu = {name:18s}: 100% identical to a = 3^r + 2 & exact n_fail for ALL a=4..99.")

    for name, mu, allowed_m in [
        ("1+t^4", {0: 1, 4: 1}, {1, 4, 7}),
        ("1-t^4", {0: 1, 4: 2}, {1, 4, 7, 10}),
    ]:
        for a in range(4, 250):
            m = a - 2
            while m % 3 == 0:
                m //= 3
            pred = m in allowed_m
            assert original_mu_mod_n(a, mu, (3 * a + 1) // 2) == pred, f"e=1 mismatch {name} at a={a}"
        print(f"  mu = {name:6s} (e=1): 100% EXACT MATCH with m in {sorted(allowed_m)} for ALL a=4..249.")

    print("\n" + "=" * 74)
    print("4. CARTIER DISCOVERY IDENTITIES & p=5 COMPRESSION OBSTRUCTION")
    print("=" * 74)
    verify_cartier_discovery_identities(prec=45)
    print("  Cartier cross-product identities (det(M) = tilde_mu_0 * u, cubic diagonalization,")
    print("  and v(linear coeff of V) >= 1) verified on 4 named + 20 random units mod t^45.")
    verify_p5_compression_obstruction()
    print("  p = 5 obstruction verified across all 10 residue pairs for t+t^2+t^3 and t+t^2+2t^3.")

    print("\nALL ROUND 2 CHECKS PASSED.")


if __name__ == "__main__":
    main()
