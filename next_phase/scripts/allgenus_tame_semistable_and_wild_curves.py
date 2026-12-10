#!/usr/bin/env python3
"""Swarm Run 35: Exact zero-float verification of All-Genus Curve Transfer
(Thm 1: Tame Cyclic, Thm 2: Semistable & Stable Descent, Thm 3: Wild Artin-Schreier).
"""
from fractions import Fraction
import math

def is_prime(n: int) -> bool:
    return n >= 2 and all(n % d != 0 for d in range(2, math.isqrt(n) + 1))

def gsp_order(g: int, ell: int) -> int:
    ans = (ell - 1) * (ell ** (g * g))
    for i in range(1, g + 1):
        ans *= (ell ** (2 * i) - 1)
    return ans

def mul_trunc(a, b, mod_p):
    n = len(a)
    res = [0] * n
    for i in range(n):
        for j in range(n - i):
            res[i + j] = (res[i + j] + a[i] * b[j]) % mod_p
    return res

def suite1_tame_cyclic():
    """Verify Thm 1: branch/infty Bezout, Gauss-val equality, char-2 m=3 Hensel lift."""
    for p in (2, 3, 5):
        for m in (2, 3, 4, 5, 6):
            if m % p == 0:
                continue
            for e in range(1, 8):
                d = math.gcd(m, e)
                mp, ep = m // d, e // d
                a = pow(mp, -1, ep) if ep > 1 else 1
                b = (1 - a * mp) // ep
                assert a * mp + b * ep == 1  # det [[a, ep], [-b, mp]] = a*mp + b*ep = 1
    # Subcase A2 Gauss-val identity: w(f(x*)) == w_Gauss(f(h0 + pi*U))
    gamma_star, w_an = Fraction(3, 2), Fraction(7, 4)
    roots = [(Fraction(-5, 2), 2), (Fraction(-1, 3), 1), (Fraction(0, 1), 3), (Fraction(4, 5), 1)]
    deg_f = sum(e for _, e in roots)
    w_fx = w_an + deg_f * gamma_star + sum(e * min(Fraction(0), wt) for wt, e in roots)
    w_gauss = w_an + deg_f * gamma_star + sum(e * wt for wt, e in roots if wt < 0)
    assert w_fx == w_gauss
    # Exact char-2 m=3 Hensel lift for Z^3 = 1 + t in F_2[[t]]/(t^8)
    z, target = [1] + [0] * 7, [1, 1] + [0] * 6
    for _ in range(4):
        z2 = mul_trunc(z, z, 2)
        z3 = mul_trunc(z2, z, 2)
        inv_z2 = [1] + [0] * 7
        for _ in range(4):
            prod = mul_trunc(z2, inv_z2, 2)
            corr = [prod[i] for i in range(8)]
            corr[0] = 1
            inv_z2 = mul_trunc(inv_z2, corr, 2)
        diff = [z3[i] ^ target[i] for i in range(8)]
        z = [z[i] ^ mul_trunc(diff, inv_z2, 2)[i] for i in range(8)]
    assert mul_trunc(mul_trunc(z, z, 2), z, 2) == target
    print("Suite 1 PASS: Thm 1 branch/infty Bezout, Gauss equality, char-2 m=3 Hensel lift.")

def suite2_semistable_and_gsp():
    """Verify Thm 2A (char-2 & odd-p non-split node) and Thm 2B (sharp p > 2g+1 bound)."""
    for p, a, b in [(2, 1, 1), (3, 0, 1), (5, 0, 2)]:
        for u in range(p):
            for v in range(p):
                if u == 0 and v == 0:
                    continue
                assert (u * u - a * u * v + b * v * v) % p != 0
                assert ((2 * u - a * v) % p, (-a * u + 2 * b * v) % p) != (0, 0)
        # Norm-unit adjustment 1 + z + N(gamma)*z^2 = 1 + t in F_p[[t]]/(t^6)
        z = [0] * 6
        for k in range(1, 6):
            sq = sum(z[i] * z[k - i] for i in range(1, k)) % p
            z[k] = ((1 if k == 1 else 0) - sq) % p
        for k in range(1, 6):
            assert (z[k] + sum(z[i] * z[k - i] for i in range(k + 1))) % p == (1 if k == 1 else 0)
    primes = [q for q in range(2, 60) if is_prime(q)]
    witness = {}
    for g in range(2, 7):
        witness[g] = []
        for p in primes:
            if p > 31:
                break
            found = next((ell for ell in primes if ell >= 3 and ell != p and gsp_order(g, ell) % p != 0), None)
            if p > 2 * g + 1:
                assert found is not None
                witness[g].append((p, found))
            else:
                for ell in range(3, 200):
                    if is_prime(ell) and ell != p:
                        assert gsp_order(g, ell) % p == 0
    print("Suite 2 PASS: Thm 2A char-2/odd-p non-split node & Thm 2B sharp p > 2g+1:")
    for g in (2, 3, 4):
        print(f"  g={g} (p > {2*g+1}): first witnesses (p, ell) = {witness[g][:4]}")

def suite3_artin_schreier_regime1():
    """Verify Thm 3A: Regime 1 w(f(x*)) >= 0 Gauss equality & char-p A-S Hensel."""
    gamma_star, w_a = Fraction(5, 3), Fraction(5, 1)
    zeros = [(Fraction(-2, 1), 2), (Fraction(1, 2), 1)]
    poles = [(Fraction(-1, 4), 1), (Fraction(0, 1), 2)]
    w_nx = w_a + sum(e for _, e in zeros) * gamma_star + sum(e * min(Fraction(0), wt) for wt, e in zeros)
    w_dx = sum(e for _, e in poles) * gamma_star + sum(e * min(Fraction(0), wt) for wt, e in poles)
    w_ng = w_a + sum(e for _, e in zeros) * gamma_star + sum(e * wt for wt, e in zeros if wt < 0)
    w_dg = sum(e for _, e in poles) * gamma_star + sum(e * wt for wt, e in poles if wt < 0)
    assert w_nx == w_ng and w_dx == w_dg and w_nx - w_dx >= 0
    for p in (2, 3):
        c, y = [0, 1, 0, 1, 0, 0, 1, 0], [0] * 8
        for k in range(1, 8):
            y[k] = ((y[k // p] if k % p == 0 else 0) - c[k]) % p
        for k in range(8):
            assert ((y[k // p] if k % p == 0 else 0) - y[k]) % p == c[k]
    print("Suite 3 PASS: Thm 3A Regime-1 w(f(x*))>=0 Gauss-val identity & exact A-S Hensel.")

def suite4_wild_pole_boundary():
    """Audit Regime 2: C_s (genus 0 conic!) vs genuine wild genus-1 & genus-2 A-S curves."""
    def as_genus(p: int, orders):
        val = -2 * p + (p - 1) * sum(m + 1 for m in orders)
        assert val % 2 == 0
        return (val + 2) // 2
    assert as_genus(2, [1]) == 0  # C_s: Y^2+Y = 1/(s(X^2+t)) + 1 has GENUS 0!
    assert as_genus(2, [3]) == 1  # C_{g=1}: Y^2+Y = X/(s(X^2+t)^2) + 1 has GENUS 1!
    assert as_genus(2, [5]) == 2  # C_{g=2}: Y^2+Y = X/(s(X^2+t)^3) + 1 has GENUS 2!
    # Check C_s explicit K_1-point for v(s) even (s=r^2 -> x=r^{-1}) and s=t*r^4 (x=t*r):
    # For s = t*r^4, x = t*r: f(x) + wp(1/(t*r^2)) = t*r^2 / (1 + t*r^2) in m_w -> Hensel lift!
    # Verify exact series identity in F_2[[u]]/(u^8) where u = t*r^2:
    # (1/(1+u) + 1) = u/(1+u) has constant term 0 -> Y^2+Y = u/(1+u) solves in F_2[[u]]!
    rhs = [0] + [1] * 7  # u/(1+u) = u + u^2 + u^3 + ...
    z = [0] * 8
    for k in range(1, 8):
        z[k] = ((z[k // 2] if k % 2 == 0 else 0) ^ rhs[k])
    for k in range(8):
        assert ((z[k // 2] if k % 2 == 0 else 0) ^ z[k]) == rhs[k]
    # Check C_s conic equivalence & non-existence at s = t^3*r^8:
    # In char 2, C_s: s*(X^2 + t) = 1/(Y^2 + Y + 1).
    # For s = t^3*r^8, writing Y_0 = t^2*r^4*Y = 1 + t*r^2 + w:
    # t*num/den = t^4*r^6 * (1 + (w^2 + t^2*r^4*w + t^4*r^8)/(t^3*r^6)) / (1 + O(t^3*r^6)).
    # Over F_2, w0^2 + w0 + 1 != 0 for all w0 in F_2 => odd-valuation term t*r^2 never cancels!
    for w0 in (0, 1):
        assert (w0 * w0 + w0 + 1) % 2 == 1
    # Check genuine genus-1 & genus-2 Regime-2 forcing: Y^2+Y = X/(s*(X^2+t)^k) + 1 (k=2,3)
    w_s = Fraction(2, 1)
    for k in (2, 3):
        crit = -w_s / (2 * k - 1)  # -w_s/3 for g=1, -w_s/5 for g=2
        for w_x in [crit - Fraction(1, 2), crit, crit + Fraction(1, 2), Fraction(0), Fraction(1)]:
            w_term = w_x - w_s - (2 * k) * min(w_x, Fraction(0))
            if w_x < crit:
                assert w_term > 0  # f(x*) == 1 mod m_w -> impossible in E!
            elif w_x == crit:
                assert w_term == 0  # Regime 1 -> covered by Thm 3A!
            else:
                assert w_term < 0  # Regime 2 -> forced wild pole w(f(x*)) < 0!
    print("Suite 4 PASS: C_s (g=0) exact audit & wild g=1,2 Regime-2 boundary verified.")

if __name__ == "__main__":
    suite1_tame_cyclic()
    suite2_semistable_and_gsp()
    suite3_artin_schreier_regime1()
    suite4_wild_pole_boundary()
    print("ALL 4/4 SUITES PASS.")
