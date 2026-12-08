#!/usr/bin/env python3
"""
Verification script for DS-1(b):
1. Verifies the counterexample to literal bounded-depth quantifier-free
   lambda-definability of delta_K(alpha) > r in F_2((t)):
   b1 = t^{-2^{k2}*s} + t^{-2^{k1}*s} + t^{-1}  (delta_K(alpha1) = -1/2)
   b2 = t^{-2^{k2}*s} + t^{-2^{k1}*(s-2)} + t^{-1}  (delta_K(alpha2) = -s/2)
   have IDENTICAL lambda_1(lambda_0^j(b)) for all 0 <= j <= D0 and identical
   valuations of lambda_0^j(b) for all 0 <= j <= D0 (when k1 > D0).
2. Verifies exact best-approximation distance delta_K(alpha) = -max{odd m : Psi_m(b) != 0}/2
   for irreducible Artin-Schreier polynomials X^2 + X + b over F_2((t)).
"""

from typing import Dict


def lambda0(a: Dict[int, int], p: int) -> Dict[int, int]:
    return {e // p: c % p for e, c in a.items() if e % p == 0 and c % p != 0}


def lambda1(a: Dict[int, int], p: int) -> Dict[int, int]:
    return {(e - 1) // p: c % p for e, c in a.items() if e % p == 1 and c % p != 0}


def psi_odd_max_pole(b: Dict[int, int], p: int) -> int:
    """Return max m >= 1 (p nmid m) with Psi_m(b) != 0, or 0 if none."""
    if not b:
        return 0
    max_pole = max(-e for e in b if e < 0) if any(e < 0 for e in b) else 0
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


def test_ds1b_qf_counterexample() -> None:
    p = 2
    D0 = 4
    s = 7
    k1 = D0 + 2  # 6
    k2 = D0 + 5  # 9
    b1 = {-(2**k2) * s: 1, -(2**k1) * s: 1, -1: 1}
    b2 = {-(2**k2) * s: 1, -(2**k1) * (s - 2): 1, -1: 1}

    # Check exact delta_K(alpha) = -max_odd_pole / 2
    m1 = psi_odd_max_pole(b1, p)
    m2 = psi_odd_max_pole(b2, p)
    assert m1 == 1, f"Expected m1=1, got {m1}"
    assert m2 == s, f"Expected m2={s}, got {m2}"

    # Check lambda_0^j and lambda_1(lambda_0^j) up to depth D0
    cur1, cur2 = dict(b1), dict(b2)
    for j in range(D0 + 1):
        assert min(cur1.keys()) == min(cur2.keys()), f"Valuation mismatch at depth {j}"
        assert lambda1(cur1, p) == lambda1(cur2, p), f"lambda1 mismatch at depth {j}"
        cur1 = lambda0(cur1, p)
        cur2 = lambda0(cur2, p)

    print(f"[PASS] DS-1(b) qf-lambda obstruction verified: b1 (delta=-1/2) vs b2 (delta=-{s}/2) "
          f"indistinguishable by lambda_1(lambda_0^j) and v(lambda_0^j) for all j=0..{D0}")


def test_as_best_approx_exact() -> None:
    """
    For X^2 + X + b over F_2((t)) with b = t^{-3} + t^{-2} + t^{-1} + 1:
    Psi_3(b) = 1, Psi_1(b) = 1 + 1 = 0, Psi_0(b) = 1.
    Check best approx x = t^{-1} gives x^2 + x + b = t^{-3} + 1 (val -3),
    and no x in F_2((t)) gives val > -3.
    """
    b = {-3: 1, -2: 1, -1: 1, 0: 1}
    assert psi_odd_max_pole(b, 2) == 3
    # Exhaustive check over all x = sum_{e=-3}^{0} c_e t^e
    best_val = -999
    for mask in range(16):
        x = {e: (mask >> (e + 3)) & 1 for e in range(-3, 1)}
        # x^2 + x + b
        res: Dict[int, int] = dict(b)
        for e, c in x.items():
            if c:
                res[e] = (res.get(e, 0) + 1) % 2
                res[2 * e] = (res.get(2 * e, 0) + 1) % 2
        nz = [e for e, c in res.items() if c % 2 != 0]
        val = min(nz) if nz else 999
        best_val = max(best_val, val)
    assert best_val == -3, f"Expected best_val=-3, got {best_val}"
    print("[PASS] Exact AS best-approximation check: max_x v(x^2 + x + b) = -3 = -max_odd_pole(b)")


def main() -> None:
    test_ds1b_qf_counterexample()
    test_as_best_approx_exact()
    print("ALL DS-1 CHECKS PASSED.")


if __name__ == "__main__":
    main()
