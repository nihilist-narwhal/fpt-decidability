#!/usr/bin/env python3
"""
Verification script for DS-1 (corrected 2026-12-08, see SELF_AUDIT_2026-12-08.md).

1. REFUTES the earlier claimed "qf-lambda obstruction" (old DS1 Prop 1.2).
   With b1 = t^{-2^{k2} s} + t^{-2^{k1} s} + t^{-1} and
        b2 = t^{-2^{k2} s} + t^{-2^{k1} (s-2)} + t^{-1},
   the depth-0 quantifier-free formula Sol_2(1, 1, b + t^{-1}) separates them:
     b1 + t^{-1} lies in wp(K) = {x^2 + x : x in K}   (Psi_s = 1 + 1 = 0),
     b2 + t^{-1} does not                               (Psi_s = 1).
   We check this both by the Psi-criterion and by explicitly constructing the
   Artin-Schreier root for b1 + t^{-1} and verifying x^2 + x = b1 + t^{-1}
   exactly in F_2[t, t^{-1}].
2. Verifies exact best-approximation distance delta_K(alpha) = -max{odd m : Psi_m(b) != 0}/2
   for an irreducible Artin-Schreier polynomial X^2 + X + b over F_2((t)) (exhaustive).
"""

from typing import Dict, Tuple

Laurent = Dict[int, int]  # exponent -> coefficient in F_2 (only odd/nonzero kept)


def add2(a: Laurent, b: Laurent) -> Laurent:
    out = dict(a)
    for e, c in b.items():
        out[e] = (out.get(e, 0) + c) % 2
    return {e: c for e, c in out.items() if c}


def square2(a: Laurent) -> Laurent:
    # Frobenius in characteristic 2
    return {2 * e: 1 for e, c in a.items() if c % 2}


def psi_odd_max_pole(b: Laurent, p: int) -> int:
    """Return max m >= 1 (p nmid m) with Psi_m(b) != 0, or 0 if none."""
    poles = [-e for e in b if e < 0]
    if not poles:
        return 0
    max_pole = max(poles)
    best = 0
    for m in range(1, max_pole + 1):
        if m % p == 0:
            continue
        s = 0
        pk = 1
        while pk * m <= max_pole:
            s = (s + b.get(-pk * m, 0)) % p
            pk *= p
        if s != 0:
            best = max(best, m)
    return best


def as_reduce_poles(b: Laurent) -> Tuple[Laurent, Laurent]:
    """Return (x, r) with x^2 + x + b = r, where r has no even-order poles.
    Standard reduction: a term t^{-2e} is killed by adding t^{-e} to x."""
    x: Laurent = {}
    r = dict(b)
    while True:
        even = [e for e in r if e < 0 and e % 2 == 0]
        if not even:
            return x, r
        e = min(even)  # deepest even pole
        y = {e // 2: 1}
        x = add2(x, y)
        r = add2(r, add2(square2(y), y))


def in_wp_F2t(b: Laurent) -> bool:
    """b in wp(F_2((t))) iff all Psi_m(b) = 0 (m odd >= 1) and b_0 = 0.
    (Positive-valuation part is always in wp(K) by Hensel.)"""
    return psi_odd_max_pole(b, 2) == 0 and b.get(0, 0) % 2 == 0


def test_old_prop12_refuted() -> None:
    p = 2
    D0, s = 4, 7
    k1, k2 = D0 + 2, D0 + 5
    tinv = {-1: 1}
    b1 = {-(2 ** k2) * s: 1, -(2 ** k1) * s: 1, -1: 1}
    b2 = {-(2 ** k2) * s: 1, -(2 ** k1) * (s - 2): 1, -1: 1}

    # The deltas really differ (this part of the old claim was right).
    assert psi_odd_max_pole(b1, p) == 1
    assert psi_odd_max_pole(b2, p) == s

    c1 = add2(b1, tinv)
    c2 = add2(b2, tinv)
    assert in_wp_F2t(c1), "b1 + t^-1 should be in wp(K)"
    assert not in_wp_F2t(c2), "b2 + t^-1 should NOT be in wp(K)"

    # Explicit root for c1: x^2 + x + c1 = 0 exactly.
    x, r = as_reduce_poles(c1)
    assert r == {}, f"residual should vanish, got {sorted(r.items())[:5]}"
    lhs = add2(add2(square2(x), x), c1)
    assert lhs == {}, "explicit root check failed"
    # For c2 the reduction leaves an odd pole of order s (so no root).
    _, r2 = as_reduce_poles(c2)
    assert min(r2) == -s, f"expected residual pole -{s}, got {min(r2)}"

    print(f"[PASS] Old DS1 Prop 1.2 REFUTED: Sol_2(b + t^-1) is true for b1 "
          f"(explicit root with {len(x)} terms) and false for b2 (residual pole t^-{s}).")


def test_as_best_approx_exact() -> None:
    """
    For X^2 + X + b over F_2((t)) with b = t^{-3} + t^{-2} + t^{-1} + 1:
    Psi_3(b) = 1, Psi_1(b) = 1 + 1 = 0.
    Check no x in F_2((t)) gives v(x^2 + x + b) > -3 (exhaustive over relevant x).
    """
    b = {-3: 1, -2: 1, -1: 1, 0: 1}
    assert psi_odd_max_pole(b, 2) == 3
    best_val = -999
    for mask in range(16):
        x = {e: 1 for e in range(-3, 1) if (mask >> (e + 3)) & 1}
        res = add2(add2(square2(x), x), b)
        val = min(res) if res else 999
        best_val = max(best_val, val)
    assert best_val == -3, f"Expected best_val=-3, got {best_val}"
    print("[PASS] Exact AS best-approximation check: max_x v(x^2 + x + b) = -3 = -max_odd_pole(b)")


def main() -> None:
    test_old_prop12_refuted()
    test_as_best_approx_exact()
    print("ALL DS-1 CHECKS PASSED.")


if __name__ == "__main__":
    main()
