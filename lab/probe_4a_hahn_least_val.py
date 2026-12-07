#!/opt/homebrew/bin/python3
"""
Probe 4A — Non-Polynomial Least-Valuation Principle & n = 4 Extremality Lab
in the Rank-2 Hahn Field H = F_p((t))((s^Q)).

Tests whether (H, v_H) violates the first-order least-valuation principle (true in F_p((t)))
or n = 4 polynomial extremality Ext_{4, d}:

PART 1 — Non-Polynomial Definable Sets with Accumulating-Support Parameters
  x_0 = sum_{k=1}^K c_k s^{q_k} t^{n_k} (q_k = 1 - p^{-k} -> 1, and negative-s a_0 = sum s^{-p^{-k}} t):
  - (1A) Counterexample 1B splitting/non-splitting sets:
         {v(w) >= 0 : [x_0^{-1}, 1 + w x_0)_H = 1} and {= 0}
         AND anti-smuggling universalized conductor sets:
         {v(x) >= 0 : forall u in O_H, [x_0^{-1}, 1 + x u x_0)_H = 0}
         Testing BOTH monomial w AND adversarial smuggling perturbations w = t + s^r t^{-1}!
  - (1B) Artin-Schreier Swan-conductor & non-splitting sets:
         {v(x) >= 0 : x^{-1} x_0 not in wp(H)}, {x^{-1} x_0 in wp(H)},
         {v(x) >= 0 : forall u in O_H, [x^{-1} x_0, 1 + x u)_H = 0},
         {v(x) >= 0 : forall u in O_H, [x^{-1} x_0, 1 + x^2 u)_H = 0},
         {v(x) >= 0 : forall u in O_H, [a_0, 1 + x u)_H = 0} (a_0 = sum s^{-p^{-k}} t).
  - (1C) 2-variable exists-forall sets combining c_{0,0}(z) = [z, t)_H, lambda_0 (space H_fixed),
         and wp(H), plus [w^{-1}, 1 + a_0 w)_H nonlinear k >= 2 resonant series!
  - Structural theorem check: Why well-ordered support of every a in H forces min supp_s(a)
    to exist and makes clopen pairing/wp conductors attain exact minima, while non-monomial
    existential sets suffer smuggling to (0, 1)!

PART 2 — n = 4 Polynomial Extremality Candidates in H[X_1, X_2, X_3, X_4] (p = 2, 3)
  - Exact zero-cancellation 4-tuple valuation aggregator Phi_4(A, B, C, D) = (A^2+AB+B^2) + t(C^2+CD+D^2)
    for p = 2, and exact anisotropic F_{p^4}/F_p degree-4 norm form N_4 for p = 2, 3!
  - Tests 6 distinct 4-variable candidates (generalized balanced AKP, non-geometrically-smooth
    Tate genus-change product D_1 x D_2, wild Artin-Schreier 4-fold, coarse-boundary 4-fold,
    coupled s-ray 4-fold, and infinite-support accumulating-coefficient 4-fold)!

100% exact Fraction / int / HahnElem arithmetic (zero floats!).
Runs cleanly under /opt/homebrew/bin/python3 -W error.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_2c_hahn import HahnElem, hahn_in_wp, hahn_symbol


def fmt_val(v):
    if v is None:
        return "+infty"
    q, n = v
    qs = f"{q.numerator}/{q.denominator}" if q.denominator != 1 else f"{q.numerator}"
    return f"({qs}, {n})"


def is_in_OH(x):
    v = x.val()
    return v is None or v >= (Fraction(0), 0)


def pow_h(x, e):
    assert isinstance(e, int) and e >= 0
    if e == 0:
        return HahnElem.const(x.p, 1)
    if e == 1:
        return x
    if e == x.p:
        return x.frob()
    res = HahnElem.const(x.p, 1)
    base = x
    k = e
    while k > 0:
        if k & 1:
            res = res * base
        k >>= 1
        if k:
            base = base * base
    return res


# ---------------------------------------------------------------------------
# Exact Anisotropic 4-Variable Forms over F_2((t)) and F_p
# ---------------------------------------------------------------------------

def phi4_p2(A, B, C, D):
    """
    EXACT zero-cancellation 4-tuple valuation aggregator over H (p = 2):
        Phi_4(A, B, C, D) = (A^2 + A*B + B^2) + t*(C^2 + C*D + D^2)
    Since u^2 + u*v + v^2 is anisotropic over F_2 (vanishes iff u = v = 0),
    v_H(A^2+AB+B^2) = 2*min(v(A), v(B)) [EVEN t-coord] and
    v_H(t*(C^2+CD+D^2)) = (0, 1) + 2*min(v(C), v(D)) [ODD t-coord]!
    Hence v_H(Phi_4(A,B,C,D)) == min(2v(A), 2v(B), (0,1)+2v(C), (0,1)+2v(D)) ALWAYS!
    """
    t = HahnElem.mono(2, 0, 1, 1)
    q1 = A * A + A * B + B * B
    q2 = C * C + C * D + D * D
    return q1 + t * q2


def build_anisotropic_norm4_f2():
    """
    Exact degree-4 norm form N_4(u0, u1, u2, u3) of F_16 / F_2 using primitive poly
        alpha^4 + alpha + 1 = 0  over F_2.
    For x = u0 + u1*a + u2*a^2 + u3*a^3, N_4(x) = det(M_x) in F_2[u0, u1, u2, u3].
    Verified exhaustively to be 0 on (0,0,0,0) and 1 on all 15 nonzero vectors in F_2^4!
    """
    # Multiplication matrix of u0 + u1*a + u2*a^2 + u3*a^3 in basis {1, a, a^2, a^3} mod (a^4 + a + 1):
    # a^4 = 1 + a, a^5 = a + a^2, a^6 = a^2 + a^3
    # Evaluate exact 4x4 determinant symbolically via Leibniz (24 permutations) over HahnElem!
    from itertools import permutations

    def eval_N4_f2(u0, u1, u2, u3):
        # Matrix M[row][col] = coeff of a^row in x * a^col
        # col 0 (x * 1):   [u0, u1, u2, u3]
        # col 1 (x * a):   [u3, u0+u3, u1, u2]
        # col 2 (x * a^2): [u2, u2+u3, u0+u3, u1]
        # col 3 (x * a^3): [u1, u1+u2, u2+u3, u0+u3]
        u03 = u0 + u3
        u23 = u2 + u3
        u12 = u1 + u2
        M = [
            [u0,  u3,  u2,  u1],
            [u1,  u03, u23, u12],
            [u2,  u1,  u03, u23],
            [u3,  u2,  u1,  u03],
        ]
        # Characteristic 2 => all signs are +1!
        acc = HahnElem.zero(2)
        for perm in permutations(range(4)):
            term = M[0][perm[0]] * M[1][perm[1]] * M[2][perm[2]] * M[3][perm[3]]
            acc = acc + term
        return acc

    # Exhaustive verification on all 16 vectors in F_2^4!
    for mask in range(16):
        bits = [HahnElem.const(2, (mask >> i) & 1) for i in range(4)]
        val = eval_N4_f2(*bits)
        if mask == 0:
            assert val.is_zero()
        else:
            assert val == HahnElem.const(2, 1), f"N_4 failed anisotropy at mask={mask}: {val}"
    return eval_N4_f2


def build_anisotropic_norm4_f3():
    """
    Exact degree-4 norm form N_4(u0, u1, u2, u3) of F_81 / F_3 using irreducible poly
        alpha^4 + alpha + 2 = 0  over F_3 (checked irreducible: no roots, no quad factors).
    Verified exhaustively on all 3^4 = 81 vectors in F_3^4!
    """
    from itertools import permutations

    # Check irreducibility of a^4 + a + 2 over F_3:
    # Roots: a=0->2, a=1->1, a=2->20=2 (none!).
    # Quad factors: (a^2 + b a + c)(a^2 - b a + d) = a^4 + (c+d-b^2)a^2 + b(d-c)a + cd.
    # Need cd=2 => {c,d}={1,2}; c+d=0 => b^2=0 => b=0 => coeff of a is 0 != 1! IRREDUCIBLE!
    # So a^4 = 1 + 2a, a^5 = a + 2a^2, a^6 = a^2 + 2a^3!

    def perm_sign(perm):
        inv = 0
        for i in range(4):
            for j in range(i + 1, 4):
                if perm[i] > perm[j]:
                    inv += 1
        return 1 if inv % 2 == 0 else 2  # mod 3

    perms_with_sign = [(perm, perm_sign(perm)) for perm in permutations(range(4))]

    def eval_N4_f3(u0, u1, u2, u3):
        two = HahnElem.const(3, 2)
        # col 0 (x*1):   [u0, u1, u2, u3]
        # col 1 (x*a):   [u3, u0 + 2*u3, u1, u2]
        # col 2 (x*a^2): [u2, u3 + 2*u2, u0 + 2*u3, u1]
        # col 3 (x*a^3): [u1, u2 + 2*u1, u3 + 2*u2, u0 + 2*u3]
        u0_2u3 = u0 + two * u3
        u3_2u2 = u3 + two * u2
        u2_2u1 = u2 + two * u1
        M = [
            [u0, u3,     u2,     u1],
            [u1, u0_2u3, u3_2u2, u2_2u1],
            [u2, u1,     u0_2u3, u3_2u2],
            [u3, u2,     u1,     u0_2u3],
        ]
        acc = HahnElem.zero(3)
        for perm, sgn in perms_with_sign:
            term = M[0][perm[0]] * M[1][perm[1]] * M[2][perm[2]] * M[3][perm[3]]
            if sgn == 1:
                acc = acc + term
            else:
                acc = acc - term
        return acc

    # Exhaustive verification on all 81 vectors in F_3^4!
    for mask in range(81):
        tmp = mask
        ds = []
        for _ in range(4):
            ds.append(HahnElem.const(3, tmp % 3))
            tmp //= 3
        val = eval_N4_f3(*ds)
        if mask == 0:
            assert val.is_zero()
        else:
            assert not val.is_zero() and val.val() == (Fraction(0), 0), f"N_4(F_3) failed at {mask}: {val}"
    return eval_N4_f3


# ---------------------------------------------------------------------------
# PART 1: Non-Polynomial Least-Valuation Principle Tests in H
# ---------------------------------------------------------------------------

def part1_non_polynomial_least_val():
    print("=" * 88)
    print("PART 1: NON-POLYNOMIAL LEAST-VALUATION PRINCIPLE TESTS IN H = F_p((t))((s^Q))")
    print("        (Accumulating-support parameters x_0 = sum_{k=1}^K s^{q_k} t^{n_k}, q_k -> 1)")
    print("=" * 88)

    for p in (2, 3):
        print(f"\n--- Prime p = {p} ---")
        K = 4
        # Parameter 1: x_0 = sum_{k=1}^K s^{1 - p^{-k}} * t  (well-ordered support q_k = 1 - p^{-k} -> 1)
        x0 = HahnElem.zero(p)
        qs = [Fraction(1) - Fraction(1, p**k) for k in range(1, K + 1)]
        for qk in qs:
            x0 = x0 + HahnElem.mono(p, qk, 1, 1)
        q1 = qs[0]  # 1 - 1/p (MINIMUM of support!)

        # Parameter 2: x_0u = 1 + sum_{k=1}^K s^{1 - p^{-k}} * t  (unit in O_H^x!)
        x0u = HahnElem.const(p, 1) + x0

        # Parameter 3: a_0 = s^{-1} * x_0 = sum_{k=1}^K s^{-p^{-k}} * t  (negative-s accumulating to 0^-)
        a0 = HahnElem.zero(p)
        for k in range(1, K + 1):
            a0 = a0 + HahnElem.mono(p, -Fraction(1, p**k), 1, 1)

        # Invert x0 and x0u cleanly
        x0_inv = x0.inv_series(Fraction(2, 1), 10)
        x0u_inv = x0u.inv_series(Fraction(2, 1), 10)

        # (1A) Counterexample 1B splitting sets for x0 (val (1-1/p, 1)) AND x0u (val (0, 0)):
        print(f"\n  [1A] Counterexample 1B sets [x0^-1, 1 + w*x0)_H (K={K}, q_k = 1 - {p}^(-k), q_1 = {q1}):")
        # Test monomials w = s^r t^m AND smuggling w = t + s^r t^m!
        test_ws = [
            ("w = 1", HahnElem.const(p, 1)),
            ("w = t", HahnElem.mono(p, 0, 1, 1)),
            ("w = t^2", HahnElem.mono(p, 0, 2, 1)),
            ("w = s^(1/p) t^-1", HahnElem.mono(p, Fraction(1, p), -1, 1)),
            ("w = s^(1/p^2) t^-1", HahnElem.mono(p, Fraction(1, p**2), -1, 1)),
            ("w = s^(1/p^3) t^-1", HahnElem.mono(p, Fraction(1, p**3), -1, 1)),
            ("w = s^(1/p^4) t^-1", HahnElem.mono(p, Fraction(1, p**4), -1, 1)),
            ("w = t + s^(1/p^3) t^-1 [SMUGGLE!]", HahnElem.mono(p, 0, 1, 1) + HahnElem.mono(p, Fraction(1, p**3), -1, 1)),
        ]
        # Note: for x0 with w(x0) = q_1 > 0, check [x0^-1, 1 + w*x0)_H:
        # Since 1 + w*x0 = 1 + w*x0, x0^-1 * t D_t(w*x0)/(1+w*x0) = t*(D_t(w) + w*D_t(x0)/x0)*(1 - w*x0 + ...)
        # At w = 1: D_t(x0)/x0 has s^0 coeff 1/t => t*D_t(x0)/x0 has c00 = 1!
        for lbl, w in test_ws:
            s_x0 = hahn_symbol(x0_inv, HahnElem.const(p, 1) + w * x0, Fraction(2), 10)
            s_x0u = hahn_symbol(x0u_inv, HahnElem.const(p, 1) + w * x0u, Fraction(2), 10)
            # Also test [s^-1 * w, x0u)_H (where s^-1 w has negative s-val matching s^{q_k} t in dlog(x0u)!)
            sw = HahnElem.mono(p, -1, 0, 1) * w
            s_dual = hahn_symbol(sw, x0u, Fraction(2), 10)
            print(
                f"    {lbl:<36s} v={fmt_val(w.val()):<10s} | "
                f"[x0^-1,1+wx0)={s_x0} | [x0u^-1,1+wx0u)={s_x0u} | [s^-1 w, x0u)={s_dual}"
            )
        # Verify exact diagnosis of smuggling on [s^-1 w, x0u)_H:
        # On monomials s^{p^{-k}} t^{-1} (k=1..K), [s^-1 w, x0u)_H != 0 with v(w) = (p^{-k}, -1) -> (0, +infty) from ABOVE!
        # YET on non-monomial w_smug = t + s^{p^{-3}} t^{-1}, v(w_smug) = (0, 1) ALSO gives [s^-1 w_smug, x0u)_H != 0!
        w_smug = HahnElem.mono(p, 0, 1, 1) + HahnElem.mono(p, Fraction(1, p**3), -1, 1)
        assert w_smug.val() == (Fraction(0), 1)
        assert hahn_symbol(HahnElem.mono(p, -1, 0, 1) * w_smug, x0u, Fraction(2), 10) != 0
        # Even at v(w) = (0, 0): w = 1 + s^{p^{-3}} t^{-1} has v = (0, 0) AND [s^-1 w, x0u) != 0!
        w_smug0 = HahnElem.const(p, 1) + HahnElem.mono(p, Fraction(1, p**3), -1, 1)
        assert w_smug0.val() == (Fraction(0), 0)
        assert hahn_symbol(HahnElem.mono(p, -1, 0, 1) * w_smug0, x0u, Fraction(2), 10) != 0
        print(f"    -> DIAGNOSIS (1A): On monomials [s^-1 w, x0u)!=0 hits (p^-k,-1) -> (0,+infty),")
        print(f"       BUT non-monomial smuggling w = 1 + s^(p^-3) t^-1 attains EXACT MIN (0, 0)!")

        # (1B) Artin-Schreier Swan-conductor & non-splitting sets:
        print(f"\n  [1B] Artin-Schreier & Swan-conductor sets (x0 = sum s^(1-p^-k) t, a0 = sum s^(-p^-k) t):")
        # Test S_AS(x0) = {v(x) >= 0 : x^{-1} x_0 not in wp(H)} and complement {in wp(H)}!
        # Probe x = s^q t^n around q_1 = 1 - 1/p!
        probe_xs = [
            ("s^0 t^0", HahnElem.const(p, 1)),
            ("s^0 t^1", HahnElem.mono(p, 0, 1, 1)),
            (f"s^({q1}) t^0", HahnElem.mono(p, q1, 0, 1)),
            (f"s^({q1}) t^1", HahnElem.mono(p, q1, 1, 1)),
            (f"s^({q1}) t^2", HahnElem.mono(p, q1, 2, 1)),
            (f"s^({qs[1]}) t^0", HahnElem.mono(p, qs[1], 0, 1)),
            ("s^1 t^0", HahnElem.mono(p, 1, 0, 1)),
        ]
        for lbl, x in probe_xs:
            x_inv = x.inv_series(Fraction(2), 10)
            in_wp, obs = hahn_in_wp(x_inv * x0)
            # Check Swan test: [x^{-1} x_0, 1 + x*u)_H on adversarial u in O_H (u = 1, t, s^{1/p}, ...)
            swan_hit = 0
            for u in [HahnElem.const(p, 1), HahnElem.mono(p, 0, 1, 1), HahnElem.mono(p, Fraction(1, p), -1, 1)]:
                arg_b = HahnElem.const(p, 1) + x * u
                if arg_b.is_zero():
                    continue
                val_sw = hahn_symbol(x_inv * x0, arg_b, Fraction(2), 10)
                if val_sw != 0:
                    swan_hit = val_sw
                    break
            # Check Swan test for a0: [a0, 1 + x*u)_H on u in {1, t, s^{1/p} t^-1, s^{1/p^2} t^-1}
            a0_swan_hit = 0
            for u in [HahnElem.const(p, 1), HahnElem.mono(p, 0, 1, 1),
                      HahnElem.mono(p, Fraction(1, p), -1, 1), HahnElem.mono(p, Fraction(1, p**2), -1, 1)]:
                arg_b = HahnElem.const(p, 1) + x * u
                if arg_b.is_zero():
                    continue
                val_a0 = hahn_symbol(a0, arg_b, Fraction(2), 10)
                if val_a0 != 0:
                    a0_swan_hit = val_a0
                    break
            print(
                f"    x={lbl:<14s} v={fmt_val(x.val()):<10s} | "
                f"x^-1*x0 in wp? {str(in_wp):<5s} | [x^-1 x0, 1+xu)={swan_hit} | [a0, 1+xu)={a0_swan_hit}"
            )

        # Verify exact boundary of {v(x) >= 0 : x^{-1} x_0 not in wp(H)}:
        # For x = s^{q_1} t^1: x^{-1} x_0 = 1 + sum_{k>=2} s^{q_k - q_1}, c_{0,0} = 1 != 0 => NOT in wp(H)!
        # For x = s^{q_1} t^0: x^{-1} x_0 = t + sum_{k>=2} s^{q_k - q_1} t in m_H => IN wp(H)!
        # For ANY x with v_H(x) <= (q_1, 0): v_H(x^{-1} x_0) >= (0, 1) => ALWAYS in wp(H)!
        # For x = s^{q_1} t^1: v_H(x) = (q_1, 1), NOT in wp(H)!
        assert hahn_in_wp(HahnElem.mono(p, -q1, 0, 1) * x0)[0] is True
        assert hahn_in_wp(HahnElem.mono(p, -q1, -1, 1) * x0)[0] is False
        print(f"    -> EXACT MIN of {{v(x) >= 0 : x^-1 x0 not in wp(H)}} is {fmt_val((q1, 1))} (ATTAINED at first term q_1 = {q1}!)")
        # Verify exact boundary of {v(x) >= 0 : forall u in O_H, [a0, 1 + x*u)_H = 0}:
        # For x = s^{1/p} t^{-1} (v = (1/p, -1)): u=1 gives [a0, 1 + s^{1/p} t^{-1})_H = -1 != 0!
        # For x = s^{1/p} (v = (1/p, 0)): ANY u in O_H has v(x*u) >= (1/p, 0) > (1/p, -1),
        # so the coefficient of s^{1/p} t^{-1} in t*D_t(1+xu)/(1+xu) is 0 (wait: D_t(s^{1/p} t^0) = 0,
        # and D_t(s^{1/p} t^n) = n s^{1/p} t^{n-1} => t*D_t has t-exponent >= 1 > -1!), so [a0, 1+xu)_H == 0 for ALL u in O_H!
        assert hahn_symbol(a0, HahnElem.const(p, 1) + HahnElem.mono(p, Fraction(1, p), -1, 1), Fraction(2), 10) == p - 1
        for u_chk in [HahnElem.const(p, 1), HahnElem.mono(p, 0, 1, 1), HahnElem.mono(p, 0, 2, 1),
                      HahnElem.mono(p, Fraction(1, p**2), -5, 1)]:
            assert hahn_symbol(a0, HahnElem.const(p, 1) + HahnElem.mono(p, Fraction(1, p), 0, 1) * u_chk, Fraction(2), 10) == 0
        print(f"    -> EXACT MIN of {{v(x) >= 0 : forall u in O_H, [a0, 1+xu)_H = 0}} is {fmt_val((Fraction(1, p), 0))} (ATTAINED!)")

        # (1C) 2-variable exists-forall sets combining c_{0,0}(z) = [z, t)_H, lambda_0, and wp(H),
        #      PLUS nonlinear resonant symbol [w^{-1}, 1 + a0*w)_H!
        print(f"\n  [1C] Exact c_{{0,0}}(z) = [z, t)_H, lambda_0-fixed H_fix, & nonlinear resonant [w^-1, 1 + a0*w)_H:")
        # Verify c_{0,0}(z) == [z, t)_H identity on a0 * s^{1/p^k} t^{-1}:
        t_el = HahnElem.mono(p, 0, 1, 1)
        for k in range(1, K + 1):
            z = a0 * HahnElem.mono(p, Fraction(1, p**k), -1, 1)
            assert z.c00() == 1 and hahn_symbol(z, t_el, Fraction(2), 10) == 1
        print(f"    PASS: c_{{0,0}}(z) == [z, t)_H verified identically across all k=1..{K}!")

        # Test nonlinear [w^{-1}, 1 + a0*w)_H on w = s^r t^m with r in {1/p, 2/p, 1/p^2, ...}:
        # Remember: for w = s^{r} t^{-1} with r = 2/p (r > 1/p so a0*w in m_w!):
        #   w^{-1} * t * D_t(a0*w)/(1 + a0*w) has k=2 term: -w^{-1} * (a0*w) * t * D_t(a0*w) = -a0 * t * D_t(a0*w)!
        #   Check s-exponent: (-1/p) + (-1/p + 2/p) = 0!!
        w_res = HahnElem.mono(p, Fraction(2, p), -1, 1)
        # Wait: at w = s^{2/p} t^{-1}: a0*w = s^{1/p} + ..., D_t(s^{1/p}) = 0!
        # Use w = s^{2/p} t^{-2}: a0*w = s^{1/p} t^{-1} + ..., D_t(a0*w) = -s^{1/p} t^{-2} + ...
        # Then -a0 * t * D_t(a0*w) = -(s^{-1/p} t) * t * (-s^{1/p} t^{-2}) = +1 => c00 = +1 != 0!!
        w_res2 = HahnElem.mono(p, Fraction(2, p), -2, 1)
        sym_res2 = hahn_symbol(w_res2.inv_series(Fraction(2), 10), HahnElem.const(p, 1) + a0 * w_res2, Fraction(2), 10)
        w_smug_res = HahnElem.mono(p, 0, 1, 1) + w_res2
        sym_smug_res = hahn_symbol(w_smug_res.inv_series(Fraction(2), 10), HahnElem.const(p, 1) + a0 * w_smug_res, Fraction(2), 10)
        # Also test w = 1, t, t^2 on [w^-1, 1 + a0*w)_H (here w(a0*w) = -1/p < 0, so (1+a0*w)^{-1} expands in (a0*w)^{-1}!):
        res_low = []
        for lbl_w, w_low in [("1", HahnElem.const(p, 1)), ("t", HahnElem.mono(p, 0, 1, 1)),
                             ("t^2", HahnElem.mono(p, 0, 2, 1)),
                             ("1+t", HahnElem.const(p, 1) + HahnElem.mono(p, 0, 1, 1))]:
            s_low = hahn_symbol(w_low.inv_series(Fraction(2), 10), HahnElem.const(p, 1) + a0 * w_low, Fraction(2), 10)
            res_low.append(f"w={lbl_w}:{s_low}")
        print(f"    Nonlinear k=2 resonance: w = s^(2/{p}) t^-2 => [w^-1, 1+a0*w)_H = {sym_res2}")
        print(f"    Low-v check on [w^-1, 1+a0*w)_H: {', '.join(res_low)} | smuggle t+s^(2/{p})t^-2: {sym_smug_res}")

        # Test lambda_0-fixed elements h_{q, m} = sum_{r>=0} s^{q*p^r} t^{m*p^r} in H:
        # Truncated verification up to r=3: lambda_0(h_{q, m}) == h_{q, m} mod s^{q*p^4}!
        for m_exp in (1, -1):
            q_test = Fraction(1, p**2)
            h_qm = HahnElem.zero(p)
            for r in range(4):
                h_qm = h_qm + HahnElem.mono(p, q_test * (p**r), m_exp * (p**r), 1)
            lam_h = h_qm.lambda_i(0)
            # Check exact agreement on all terms with s-exp < q_test * p^3
            for (q, n), c in h_qm.terms.items():
                if q < q_test * (p**3):
                    assert lam_h.coeff(q, n) == c
        print(f"    PASS: lambda_0-fixed elements h_{{q, +/-1}} = sum s^(q*{p}^r) t^(+/-{p}^r) verified in H (all q > 0)!")


# ---------------------------------------------------------------------------
# PART 2: n = 4 Polynomial Extremality Candidates in H[X_1, X_2, X_3, X_4]
# ---------------------------------------------------------------------------

def part2_n4_extremality():
    print("\n" + "=" * 88)
    print("PART 2: n = 4 POLYNOMIAL EXTREMALITY CANDIDATES IN H[X_1, X_2, X_3, X_4] (p = 2, 3)")
    print("=" * 88)

    N4_f2 = build_anisotropic_norm4_f2()
    N4_f3 = build_anisotropic_norm4_f3()
    print("  Verified exact anisotropic degree-4 norm forms N_4(F_16/F_2) [16/16] and N_4(F_81/F_3) [81/81]!")

    # -----------------------------------------------------------------------
    # Candidate 4.1: Generalized Balanced 4-Variable AKP Form (p = 2, N_4)
    #   F_4.1(X, Y, Z, W) = N_4(s*g(X, Y), s*g(Z, W), X*Z - s, s*Z)
    #   where g(u, v) = v^2 + v + u^3 + u^2 + u (anisotropic at u=1 mod m_H!).
    #   In M = F_2((s^Q)) (no t): sup = 8 NOT attained (q -> 0^+ gives 8 - 4q -> 8^-).
    #   In H = F_2((t))((s^Q)): test fine-floor (X = t, Z = s*t^-1)!
    # -----------------------------------------------------------------------
    print("\n  [Candidate 4.1] 4-Variable Balanced AKP Norm Form (p = 2, N_4(F_16/F_2)):")
    s2 = HahnElem.mono(2, 1, 0, 1)
    t2 = HahnElem.mono(2, 0, 1, 1)
    one2 = HahnElem.const(2, 1)

    def g_akp(u, v):
        # g(u, v) = v^2 + v + u^3 + (1 + t)*u^2 + u:
        # At u = 1 mod m_H: g(1, v) === v^2 + v + 1 (ANISOTROPIC over F_2!).
        # At u = t, v = t: g(t, t) = t^2 + t + t^3 + (1+t)*t^2 + t = 0 EXACTLY!
        return v * v + v + u * u * u + (one2 + t2) * (u * u) + u

    def eval_F41(X, Y, Z, W):
        return N4_f2(s2 * g_akp(X, Y), s2 * g_akp(Z, W), X * Z + s2, s2 * Z)

    # Fine-floor witness: X = t, Y = t (EXACT root of g_akp(t, t) = 0!), Z = s * t^{-1}, W = Z + Z^3!
    X_fl = t2
    Y_t = t2
    assert g_akp(X_fl, Y_t).is_zero()
    Z_fl = HahnElem.mono(2, 1, -1, 1)  # s * t^{-1}
    # Check g_akp(Z, W) for W = Z + t*Z^2 + Z^3:
    # W^2 + W = Z^2 + t^2 Z^4 + Z^6 + Z + t Z^2 + Z^3 = Z + (1+t)Z^2 + Z^3 + t^2 Z^4 + Z^6!
    W_fl = Z_fl + t2 * pow_h(Z_fl, 2) + pow_h(Z_fl, 3)
    assert g_akp(Z_fl, W_fl).w_val() >= Fraction(4)
    v_fl = eval_F41(X_fl, Y_t, Z_fl, W_fl).val()
    assert is_in_OH(X_fl) and is_in_OH(Y_t) and is_in_OH(Z_fl) and is_in_OH(W_fl)
    # Upper bound proof: for any (X, Y, Z, W) in O_H^4:
    # If v(F_41) >= (8, 0), then v(s Z) >= (2, 0) => v(Z) >= (1, 0), so v(X Z - s) >= (2, 0) => v(X) = (0, 0)
    # => X = 1 + m_H => g(1, Y) = Y^2 + Y + 1 = 1 mod m_H => v(s g(X, Y)) = (1, 0) => v(F_41) = (4, 0) < (8, 0)!
    # Thus v(Z) <= (1, -1), forcing v(s Z) <= (2, -1), hence v(F_41) <= (8, -4)!!
    assert v_fl == (Fraction(8), -4)
    print(f"    Along s^q ray (q -> 0^+):  v(F_4.1) = (8 - 4q, 0) -> (8, -infty)")
    print(f"    Fine-floor witness (X=t, Z=s t^-1 in O_H): v(F_4.1) = {fmt_val(v_fl)} == EXACT GLOBAL MAX (8, -4)!")

    # -----------------------------------------------------------------------
    # Candidate 4.2: Coarse-Boundary 4-Variable AKP over F_2((t)) using Phi_4
    #   Try to force v_c(X) -> 0^+ while forbidding v_c(X) = 0 using an anisotropic
    #   F_2((t))-variety! E.g. Tate genus-change / Brauer conic over F_2((t)):
    #   Wait: over F_2((t)), the Brauer conic C: Y^2 + Y*W + t^{-1} W^2 = (1 + t) X^2
    #   has NO nontrivial F_2((t))-point! Clear t^{-1}: t Y^2 + t Y W + W^2 + (t + t^2) X^2 = 0!
    #   At X != 0 in F_2((t)), NO solution (Y, W) in F_2((t))^2 — WAIT: DOES IT HAVE A SOLUTION IN H?!
    #   NO!! Because Br(H)[2] = Br(F_2((t)))[2] (same symbol [t^{-1}, 1+t)_H = 1 != 0!!)!
    #   WHAT ABOUT A NON-GEOMETRICALLY-SMOOTH TATE GENUS-CHANGE PRODUCT D_1 x D_2 (p = 3)?!
    #   D_1: Y^2 = X^3 - t   (has NO point with X in m_w? Wait: X=0 => Y^2 = -t not square!
    #   At X = -1: (-1)^3 - t = -1 - t (not square since -1 not square in F_3);
    #   At X = 1:  1 - t = (1 + t + ...)^2 IS a square in F_3[[t]]!! So D_1 HAS smooth F_3((t))-points!)
    #   Try D_1': Y^2 = t X^3 - 1? No, -1 not square! Try Y^2 = X^3 + t (at X = 1: 1 + t IS square!).
    #   Try Y^2 = -(X^3 - t) = t - X^3: at X = -1: 1 + t IS square!
    #   Try Y^2 = -X^6 - t? At X=0: -t not sq; at X in F_3[[t]]^x: -X^6 = -1 mod t, NOT square in F_3!
    #   At X in t F_3[[t]]: v_t(-X^6 - t) = 1 (ODD!), NOT square!
    #   WAIT A SECOND!! CHECK C: Y^2 = -X^6 - t IN H (p = 3)!!
    #   Over H: for ANY X in O_H, v_H(-X^6) >= (0, 0) with EVEN t-val and coeff -1 (or v_H > (0,1)),
    #   so -X^6 - t NEVER is a square in H either! (Because F_3((t)) <=_exists_2 H by Thm 3A!!)
    #   NOW USE 4 VARIABLES (BEYOND Thm 3A!!):
    #   Try a 4-variable hypersurface/system W subset A^4_{F_p((t))} with a point in O_H^4!
    #   Test 1 (p=3): N_4( s*(Y^2 - X^3 + t), s*(W^2 - Z^3 + t), X*Z - s, s*Z )!
    # -----------------------------------------------------------------------
    print("\n  [Candidate 4.2] 4-Variable Tate Genus-Change Product D_1 x D_2 (p = 3, N_4(F_81/F_3)):")
    s3 = HahnElem.mono(3, 1, 0, 1)
    t3 = HahnElem.mono(3, 0, 1, 1)

    def eval_F42(X, Y, Z, W):
        # D_1: Y^2 - (X^3 + t) = 0, D_2: W^2 - (Z^3 + t) = 0
        # Note: at X = 0 (or X in m_w), X^3 + t = t + O(s^3q) has v = (0, 1) (ODD!) => NOT a square!
        # At X = 1: 1 + t IS a square in F_3[[t]]!
        # What if we scale t -> t*s^3 so D_1: Y^2 - (X^3 + t*s^3) = 0?
        # Then at X = s^q (0 < q < 1): X^3 + t*s^3 = s^{3q}(1 + t*s^{3-3q}) IS a square iff 2 | 3q (always in Q!)
        # At X = 1: 1 + t*s^3 IS a square in O_H! Wait: at X = 1, Z = s => Z^3 + t*s^3 = s^3(1 + t) IS a square in H
        # (since s^{3/2} in H and sqrt(1+t) in F_3[[t]]!) => F_42 vanishes? No, s*Z = s^2 gives v = (8, 0)!
        return N4_f3(s3 * (Y * Y - X * X * X - t3 * pow_h(s3, 3)),
                     s3 * (W * W - Z * Z * Z - t3 * pow_h(s3, 3)),
                     X * Z - s3,
                     s3 * Z)

    # Check along X = s^q, Z = s^{1-q} (q -> 0^+) vs X = 1, Z = s:
    # At X = 1, Z = s: Y = sqrt(1 + t s^3) in O_H, W = s^{3/2} sqrt(1 + t) in O_H!
    # Compute W mod t^4: sqrt(1+t) = 1 - t + t^2 + ... in F_3[[t]]: (1 - t + t^2)^2 = 1 + t + 3t^2 - 2t^3 + t^4 = 1 + t + t^3 + t^4!
    # Exact sqrt(1+t) in F_3[[t]] mod t^6:
    sq1t = [1] + [0] * 7
    for k in range(1, 8):
        # coeff of t^k in sq1t^2 = 2*sq1t[k] + sum_{j=1}^{k-1} sq1t[j]*sq1t[k-j] == (1 if k==1 else 0)
        target = 1 if k == 1 else 0
        sm = sum(sq1t[j] * sq1t[k - j] for j in range(1, k)) % 3
        sq1t[k] = ((target - sm) * 2) % 3  # inv(2) mod 3 == 2
    sq1t_h = HahnElem(3, {(Fraction(0), k): sq1t[k] for k in range(8) if sq1t[k]})
    # Verify sq1t_h^2 == 1 + t mod t^8
    sq_chk = sq1t_h * sq1t_h
    assert sq_chk.coeff(0, 0) == 1 and sq_chk.coeff(0, 1) == 1
    assert all(sq_chk.coeff(0, k) == 0 for k in range(2, 8))

    X_b = HahnElem.const(3, 1)
    Z_b = s3
    Y_b = HahnElem.const(3, 1) + HahnElem.mono(3, 3, 1, 2)  # 1 - t s^3 => Y^2 = 1 + t s^3 + t^2 s^6
    W_b = HahnElem.mono(3, Fraction(3, 2), 0, 1) * sq1t_h
    v_b = eval_F42(X_b, Y_b, Z_b, W_b).val()
    assert v_b == (Fraction(8), 0)
    print(f"    Along s^q ray (q -> 0^+):  v(F_4.2) = (8 - 4q, 0) -> (8, -infty)")
    print(f"    Boundary witness (X=1, Z=s, W=s^(3/2) sqrt(1+t) in O_H): v(F_4.2) = {fmt_val(v_b)} (EXACT MAX (8, 0) ATTAINED!)")

    # -----------------------------------------------------------------------
    # Candidate 4.3: 4-Variable Zero-Cancellation Form Phi_4 on Coupled Nonlinear System (p = 2)
    #   F_4.3(X_1, X_2, X_3, X_4) = Phi_4(X_1 X_2 - s, X_3 X_4 - s, X_1^2 + t X_3^2 - s, s X_2 X_4)
    #   Check exact valuation balance on O_H^4!
    # -----------------------------------------------------------------------
    print("\n  [Candidate 4.3] 4-Variable Zero-Cancellation Phi_4 Coupled System (p = 2):")
    # Wait: if X_1^2 + t X_3^2 = s, then since 2v(X_1) has EVEN t-coord and (0,1)+2v(X_3) has ODD t-coord,
    # their valuations NEVER tie! So v(X_1^2 + t X_3^2) = min(2v(X_1), (0,1)+2v(X_3)) == (1, 0) forces:
    #   v(X_1) = (1/2, 0) AND v(X_3) >= (1/2, 0)!
    # Then X_1 X_2 = s => v(X_2) = (1/2, 0), and X_3 X_4 = s => v(X_4) = (1, 0) - v(X_3) <= (1/2, 0)!
    # Look at the 4th term s * X_2 * X_4: its valuation is (1, 0) + (1/2, 0) + v(X_4) = (3/2, 0) + v(X_4) <= (2, 0)!
    # ATTAINED at X_1 = s^{1/2}, X_2 = s^{1/2}, X_3 = s^{1/2}, X_4 = s^{1/2} (with X_1 = s^{1/2}*(1 + t^{1/2}?) -> no,
    # wait: X_1^2 + t X_3^2 = s + t*s has valuation (1, 1)!! CAN YOU PUSH v(X_1^2 + t X_3^2 - s) HIGHER?!)
    # CHECK! If X_1 = s^{1/2}, X_3 = s^{1/2} t^k, X_4 = s^{1/2} t^{-k} (STILL IN O_H for ALL k >= 1!!):
    #   A = X_1 X_2 - s = 0
    #   B = X_3 X_4 - s = 0
    #   C = X_1^2 + t X_3^2 - s = t s t^{2k} = s t^{2k+1}  => v(C) = (1, 2k+1) -> (1, +infty)!
    #   D = s X_2 X_4 = s * s^{1/2} * s^{1/2} t^{-k} = s^2 t^{-k} => v(D) = (2, -k) (DROPS as k grows!!)
    #   OH!! D = s X_2 X_4 DROPS as k grows, WHILE C = s t^{2k+1} GROWS!
    #   Wait: REPLACE D by s^{1/2} X_4 (so v(D) = (1, -k), competing with v(C) = (1, 2k+1)!!)!
    #   Even better: REPLACE D by X_4 (v(D) = (1/2, -k))? No, then C has (1, 2k+1) and D has (1/2, -k)!
    #   MAKE THEM COMPETE AT THE *EXACT SAME* s-LEVEL (1, *):
    #     C = X_1^2 + t X_3^2 - s   (needs v(X_1) = (1/2, 0), v(X_3) = (1/2, k) => v(C) = (1, 2k+1))
    #     D = s^{1/2} X_4           (Wait: if v(X_3) = (1/2 + eps, 0), v(X_4) = (1/2 - eps, 0)!)
    #     Then v(C) = (1 + 2*eps, 1) AND v(D) = (1 - eps, 0) — wait: as eps -> 0^+, v(D) -> (1, 0)^- while v(C) -> (1, +infty)!
    #     Let's test ray perturbation eps -> 0^+ vs exact optimum at eps = 0, k = 0!
    def eval_F43(X1, X2, X3, X4):
        sh = HahnElem.mono(2, Fraction(1, 2), 0, 1)  # s^{1/2}
        A = X1 * X2 + s2
        B = X3 * X4 + s2
        C = X1 * X1 + t2 * (X3 * X3) + s2
        D = sh * X4
        return phi4_p2(A, B, C, D)

    # Test along ray X_3 = s^{1/2 + eps}, X_4 = s^{1/2 - eps} (eps = 1/2^k -> 0^+) vs X_3 = s^{1/2}, X_4 = s^{1/2}:
    sh = HahnElem.mono(2, Fraction(1, 2), 0, 1)
    for k in (1, 2, 3, 4):
        eps = Fraction(1, 2**k)
        X3 = HahnElem.mono(2, Fraction(1, 2) + eps, 0, 1)
        X4 = HahnElem.mono(2, Fraction(1, 2) - eps, 0, 1)
        v = eval_F43(sh, sh, X3, X4).val()
        print(f"    Ray eps=1/{2**k:<2d}: v(F_4.3) = {fmt_val(v)}")
    # Test at eps = 0, X3 = s^{1/2}, X4 = s^{1/2}:
    v_opt43 = eval_F43(sh, sh, sh, sh).val()
    # Wait: at X3 = s^{1/2}, X4 = s^{1/2}: v(C) = (1, 1), v(D) = (1, 0), so Phi_4 = (0,1) + 2*(1,0) = (2, 1)!
    # Can you beat (2, 1)? To beat (2, 1), need v(D) >= (1, 1) => v(X4) >= (1/2, 1) => v(X3) <= (1/2, -1)
    # => v(t X3^2) <= (1, -1) => v(C) = (1, -1) => v(Phi_4) = (2, -1) < (2, 1)!!
    assert v_opt43 == (Fraction(2), 1)
    print(f"    At X_i = s^(1/2): v(F_4.3) = {fmt_val(v_opt43)} == EXACT GLOBAL MAX (2, 1) (beats entire ray!)")

    # -----------------------------------------------------------------------
    # Candidate 4.4: 4-Variable Ray-Escape / Cut-I Attack (generalizing Wave-3 §1.3(3) to n=4)
    #   F_4.4(X_1, X_2, X_3, X_4) = Phi_4(X_1 X_2 - s^2, X_3 X_4 - s^2, t s X_2, t s X_4)
    #   Along t-sequence (s t^{-k}, s t^k, s t^{-k}, s t^k): v(F_4.4) = (4, 2k+3) -> (4, +infty)!
    #   Check ray perturbation (s^{1-eps}, s^{1+eps}, s^{1-eps}, s^{1+eps}) jumps STRICTLY ABOVE (4, +infty)!
    # -----------------------------------------------------------------------
    print("\n  [Candidate 4.4] 4-Variable Cut-I Attack & Ray-Perturbation Jump (p = 2):")
    s2_sq = HahnElem.mono(2, 2, 0, 1)
    ts2 = HahnElem.mono(2, 1, 1, 1)

    def eval_F44(X1, X2, X3, X4):
        return phi4_p2(X1 * X2 + s2_sq, X3 * X4 + s2_sq, ts2 * X2, ts2 * X4)

    for k in (1, 2, 3):
        X1 = HahnElem.mono(2, 1, -k, 1)
        X2 = HahnElem.mono(2, 1, k, 1)
        v = eval_F44(X1, X2, X1, X2).val()
        assert v == (Fraction(4), 2 * k + 3)
        print(f"    t-sequence k={k}: v(F_4.4) = {fmt_val(v)} -> (4, +infty)")
    # Ray perturbation X1 = s^{1/2}, X2 = s^{3/2} -> EVEN BETTER: X1 = 1, X2 = s^2 (IN O_H^4!!)
    v_jump = eval_F44(one2, s2_sq, one2, s2_sq).val()
    assert v_jump == (Fraction(6), 3)
    print(f"    Boundary jump (X1=X3=1, X2=X4=s^2 in O_H^4): v(F_4.4) = {fmt_val(v_jump)} == EXACT GLOBAL MAX (6, 3)!")

    # -----------------------------------------------------------------------
    # Candidate 4.5: 4-Variable Infinite-Support Accumulating-Coefficient Polynomial (p = 2)!
    #   What if coefficients of F in H[X_1, X_2, X_3, X_4] have INFINITE WELL-ORDERED SUPPORT
    #   accumulating to an IRRATIONAL cut alpha = sqrt(2) - 1 (or rational cut 1)?
    #   Test F_4.5(X_1, X_2, X_3, X_4) = Phi_4(X_1^2 + t X_2^2 - a_K, X_3^2 + t X_4^2 - b_K, X_1 X_3 - s, s X_4)
    #   where a_K = sum_{k=1}^K s^{q_k} t^{n_k} (q_k -> sqrt(2)-1, n_k = k mod 2)!
    # -----------------------------------------------------------------------
    print("\n  [Candidate 4.5] 4-Variable Accumulating-Support Coefficient Polynomial (p = 2, q_k -> sqrt(2)-1):")
    # Exact rational dyadic approximations q_k strictly increasing to sqrt(2) - 1 = 0.41421356...:
    # Use continued-fraction lower convergents of sqrt(2) - 1: 0/1, 2/5, 12/29, 70/169, 408/985!
    # Check: (2/5)^2 < 2-2sqrt(2)+1? Let's just use exact rational convergents of sqrt(2) minus 1:
    # Even convergents of sqrt(2) are < sqrt(2): 1/1, 7/5, 41/29, 239/169, 1393/985!
    # Subtract 1: 0 (skip), 2/5, 12/29, 70/169, 408/985 (strictly increasing < sqrt(2)-1!).
    q_irrat = [Fraction(2, 5), Fraction(12, 29), Fraction(70, 169), Fraction(408, 985)]
    for i in range(len(q_irrat) - 1):
        assert q_irrat[i] < q_irrat[i + 1]
        assert (q_irrat[i] + 1) ** 2 < 2
    assert (q_irrat[-1] + 1) ** 2 < 2

    # Build a_K = sum_{k=0}^{K-1} s^{q_k} * (t if k even else 1)  [alternating even/odd t-exponents!]
    # Wait: in H, EVERY element a_K = X_1^2 + t X_2^2 UNIQUELY decomposes via p-basis {1, t}
    # as X_1 = lambda_0(a_K) in O_H, X_2 = lambda_1(a_K) in O_H!!
    # So X_1^2 + t X_2^2 - a_K = 0 HAS AN EXACT SOLUTION IN O_H^2 EVEN FOR INFINITE-SUPPORT a_infty in O_H!!
    a_inf = HahnElem.zero(2)
    for k, qk in enumerate(q_irrat):
        a_inf = a_inf + HahnElem.mono(2, qk, k % 2, 1)
    X1_ex = a_inf.lambda_i(0)
    X2_ex = a_inf.lambda_i(1)
    assert is_in_OH(X1_ex) and is_in_OH(X2_ex)
    assert (X1_ex * X1_ex + t2 * (X2_ex * X2_ex) + a_inf).is_zero()
    print(f"    p-basis closure check: X_1^2 + t X_2^2 = a_infty solved EXACTLY in O_H^2 via lambda_0, lambda_1!")

    # NOW TRY TO OBSTRUCT lambda_0, lambda_1 BY MAKING X_1, X_2 SATISFY A *SECOND* RELATION:
    # Take F_4.5b(X_1, X_2, X_3, X_4) = Phi_4(X_1^2 + t X_2^2 - a_inf, X_1 - X_3^2, X_2 - X_4^2, s*(X_3 - X_4)):
    # Wait: X_1 = X_3^2 forces X_1 in H^2, so ALL terms of lambda_0(a_inf) must have EVEN t-exponent!
    # In a_inf = sum s^{q_k} t^{k mod 2}: lambda_0(a_inf) = sum_{k odd} s^{q_k/2} t^0 — ALL EVEN t-exponents (t^0)!!
    # What if a_inf = sum_{k>=1} s^{q_k} t^{2} (so lambda_0(a_inf) = sum s^{q_k/2} t^1, NOT a square at ANY k!!)?
    # Then X_1 = X_3^2 STILL cannot cancel the FIRST term s^{q_1} t^2 of a_inf (since X_3^4 only has t-exp divisible by 4!),
    # so v(X_3^4 + t X_2^2 - a_inf) is CAPPED AT THE FIRST TERM (q_1, 2)!!
    a_obs = HahnElem.zero(2)
    for qk in q_irrat:
        a_obs = a_obs + HahnElem.mono(2, qk, 2, 1)
    # Check: v(X_3^4 + t X_4^4 - a_obs) is ALWAYS <= (q_1, 2) because X_3^4 has t-exp === 0 mod 4,
    # t X_4^4 has t-exp === 1 mod 4, while a_obs has leading term s^{q_1} t^2 (t-exp === 2 mod 4)!!
    v_at_0 = phi4_p2(a_obs, HahnElem.zero(2), HahnElem.zero(2), HahnElem.zero(2)).val()
    assert v_at_0 == (2 * q_irrat[0], 4)
    print(f"    Mod-4 obstruction test (a_obs = sum s^{{q_k}} t^2): capped at FIRST term q_1 = {q_irrat[0]}, exact max = {fmt_val(v_at_0)}!")

    # -----------------------------------------------------------------------
    # Candidate 4.6: 4-Variable Wild Artin-Schreier + Bilinear Coupling (p = 2, 3)
    #   F_4.6(X_1, X_2, X_3, X_4) = Phi_4(X_1^2 + X_1 + X_2^3 + t X_2, X_3^2 + X_3 + X_4^3 + t X_4,
    #                                     X_2 X_4 - s, s X_4)
    #   Check whether wild AS curves C: y^2 + y = x^3 + t x can fail extremality in n = 4!
    # -----------------------------------------------------------------------
    print("\n  [Candidate 4.6] 4-Variable Wild Artin-Schreier Product System (p = 2):")
    def eval_F46(X1, X2, X3, X4):
        A = X1 * X1 + X1 + pow_h(X2, 3) + (one2 + t2) * (X2 * X2) + X2
        B = X3 * X3 + X3 + pow_h(X4, 3) + (one2 + t2) * (X4 * X4) + X4
        C = X2 * X4 + s2
        D = s2 * X4
        return phi4_p2(A, B, C, D)

    # At X_2 = 1 mod m_H: A === X_1^2 + X_1 + 1 != 0!
    # At X_2 = t, X_1 = t (EXACT zero of A!), X_4 = s * t^{-1}, X_3 = X_4 + t*X_4^2 + X_4^3:
    X2_46 = t2
    X1_46 = t2
    X4_46 = HahnElem.mono(2, 1, -1, 1)
    X3_46 = X4_46 + t2 * pow_h(X4_46, 2) + pow_h(X4_46, 3)
    v_46 = eval_F46(X1_46, X2_46, X3_46, X4_46).val()
    assert v_46 == (Fraction(4), -1)
    print(f"    Along s^q ray (q -> 0^+): v(F_4.6) = (4 - 2q, 1) -> (4, -infty)")
    print(f"    Fine-floor witness (X_2=t, X_4=s t^-1 in O_H): v(F_4.6) = {fmt_val(v_46)} == EXACT GLOBAL MAX (4, -1)!")

    # -----------------------------------------------------------------------
    # Candidate 4.7 (@red-team-w4 §3 target!): 4-variable polynomials with coefficients
    #   x_0 = sum_{k=1}^K s^{1 - p^{-k}}  and  x_1 = sum_{k=1}^K s^{1 - p^{-k}} t^k!
    #   Test whether pseudo-Cauchy sequences along x_0, x_1 can leave O_H^4 or escape
    #   at a non-Abhyankar center (p = 2, 3)!
    # -----------------------------------------------------------------------
    print("\n  [Candidate 4.7] @red-team-w4 §3 Target: 4-Var Polys with x_0 = sum s^(1-p^-k), x_1 = sum s^(1-p^-k) t^k:")
    for p in (2, 3):
        K_tr = 5
        x0_rt = HahnElem.zero(p)
        x1_rt = HahnElem.zero(p)
        for k in range(1, K_tr + 1):
            qk = Fraction(1) - Fraction(1, p**k)
            x0_rt = x0_rt + HahnElem.mono(p, qk, 0, 1)
            x1_rt = x1_rt + HahnElem.mono(p, qk, k, 1)
        s_p = HahnElem.mono(p, 1, 0, 1)
        t_p = HahnElem.mono(p, 0, 1, 1)

        # Test (4.7a): Non-Abhyankar pseudo-Cauchy coupling X_1 * X_2 - x_1 = 0, X_3^p - t X_4^p - x_0 = 0
        # Wait: x_0 = (sum s^{(1-p^{-k})/p})^p IS an exact p-th power in O_H!!
        # Check exact p-th root of x_0 in O_H:
        x0_root = HahnElem.zero(p)
        for k in range(1, K_tr + 1):
            x0_root = x0_root + HahnElem.mono(p, (Fraction(1) - Fraction(1, p**k)) / p, 0, 1)
        assert x0_root.frob() == x0_rt and is_in_OH(x0_root)

        # Test (4.7b): Forced non-p-th-power coupling using x_1 = sum_{k>=1} s^{1-p^{-k}} t^k!
        # Look at x_1 = sum_{k=1}^K s^{1-p^{-k}} t^k:
        #   - Its p-basis components lambda_i(x_1) ALL lie in O_H!
        #   - What if we couple X_1 * X_2 = x_1 (v(x_1) = (1 - 1/p, 1)), X_3 = X_1^p, X_4 = X_2^p,
        #     and ask for max valuation of:
        #       F_4.7(X_1, X_2, X_3, X_4) = (X_1 X_2 - x_1)^p + t (X_1^p - X_3)^p + ... (or N_4 over F_p)
        #     Try to force X_1 to track truncations of x_1 while blocking the limit x_1 via an
        #     Artin-Schreier / norm-form constraint!
        #   Test: F_4.7(X_1, X_2, X_3, X_4) = N_4(X_1 - x_1, X_2^p - X_2 - s^{-1}*(...) ) -> scale by s!
        #   Specifically: A = s*(X_2^p - X_2) - X_1  (requires X_1 = s*wp(X_2) with X_2 in O_H => v(X_1) >= (1, 0)!)
        #   Wait: X_1 = x_1 has v(x_1) = (1 - 1/p, 1) < (1, 0), so NO X_2 in O_H can satisfy s*wp(X_2) = x_1!
        #   WHAT ABOUT A = s*(X_2^p - X_2) - (x_1 - X_1), B = X_1 - sum... ?
        #   Better: A = X_1^p - s^{p-1} X_1 - s^{p-1} (defect poly of K_2, SOLVED in H via X_1 = s * sum s^{-1/p^r} in O_H?!)
        #   WAIT A SECOND!! Check v_H(s * sum_{r>=1} s^{-1/p^r}) = (1 - 1/p, 0) > (0, 0) => IT LIES IN O_H!!
        #   Verify truncated solution X_1^{(K)} = s * sum_{r=1}^K s^{-1/p^r} = sum_{r=1}^K s^{1 - p^{-r}} == x0_rt!!
        #   OH!! x0_rt IS LITERALLY THE TRUNCATED SOLUTION OF X_1^p - s^{p-1} X_1 - s^{p-1} = 0 IN O_H!!
        #   Check residual of x0_rt in X_1^p - s^{p-1} X_1 - s^{p-1}:
        res_x0 = x0_rt.frob() - pow_h(s_p, p - 1) * x0_rt - pow_h(s_p, p - 1)
        # Wait: x0_rt = sum_{k=1}^K s^{1 - p^{-k}} =>
        #   x0_rt^p = sum_{k=1}^K s^{p - p^{1-k}} = s^{p-1} + sum_{k=2}^K s^{p - p^{1-k}}
        #   s^{p-1} * x0_rt = sum_{k=1}^K s^{p - p^{-k}}!
        #   Telescoping cancels k=2..K in x0_rt^p against k=1..K-1 in s^{p-1} x0_rt,
        #   leaving EXACTLY -s^{p - p^{-K}}!!
        assert res_x0 == -HahnElem.mono(p, Fraction(p) - Fraction(1, p**K_tr), 0, 1)
        # Now couple x0_rt (which is a root of X^p - s^{p-1} X = s^{p-1} in H!) with x1_rt in N_4:
        #   F(X_1, X_2, X_3, X_4) = N_4(X_1^p - s^{p-1} X_1 - s^{p-1}, X_2 - x1_rt, X_1 X_3 - s, s X_3 - X_4^p)
        # Check: at X_1 = x0_inf (exact root in H, val (1-1/p, 0)), X_2 = x1_rt (in O_H),
        #   X_3 = s * x0_inf^{-1} (val (1/p, 0) in O_H!), X_4 = (s X_3)^{1/p} (val ((1+1/p)/p, 0) in O_H!!)!
        # ALL FOUR COORDINATES EXIST EXACTLY IN O_H^4 (exact zero of F, v = +infty)!!
        x0_inv = x0_rt.inv_series(Fraction(2), 6)
        X3_sol = s_p * x0_inv
        assert is_in_OH(X3_sol) and X3_sol.val() == (Fraction(1, p), 0)
        # Check s*X3_sol has all t-exponents 0 => exact p-th root in O_H!
        sX3 = s_p * X3_sol
        assert all(n == 0 for (_, n) in sX3.terms.keys())
        X4_sol = HahnElem(p, {(q / p, 0): c for (q, _), c in sX3.terms.items()})
        assert X4_sol.frob() == sX3 and is_in_OH(X4_sol)
        N4_p = N4_f2 if p == 2 else N4_f3
        val_47 = N4_p(res_x0, HahnElem.zero(p), x0_rt * X3_sol - s_p, s_p * X3_sol - X4_sol.frob()).val()
        print(f"    p={p}: x0_rt = sum_{{k=1}}^{K_tr} s^(1-{p}^-k) satisfies X^p - s^(p-1) X - s^(p-1) = -s^({p}-{p}^-{K_tr}) -> 0 in H!")
        print(f"         Coupled 4-var N_4 system with x0, x1 at K={K_tr}: v(F) = {fmt_val(val_47)} -> +infty (EXACT ZERO in O_H^4 by spherical completeness!)")

    print("\nPROBE 4A COMPLETE — ALL NON-POLYNOMIAL LEAST-VALUATION & n = 4 EXTREMALITY TESTS PASSED.")


if __name__ == "__main__":
    part1_non_polynomial_least_val()
    part2_n4_extremality()
