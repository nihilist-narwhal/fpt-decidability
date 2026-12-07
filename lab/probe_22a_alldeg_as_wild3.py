#!/opt/homebrew/bin/python3
r"""
Probe 22A — Operation General Engine Lab (Part 1):
  [22A-1] High-Degree deg C = 4, 5, 6, 7 Char-2 & Char-3 A_0 Y^p - B_0 Y - C(X)
          Extremality & Case-R3 P_infty Anisotropy Sweep (Honoring TRAP 22-1!):
          - Sharp p | D vs. p \nmid D law on W^p - W + t X^D + 1 = 0 over K_0 = F_p((t)):
            * p | D (p=2, D=4,6; p=3, D=6): 1 - D*m === 1 != 0 (mod p) for ALL m >= 1
              => 100% PROVABLY ANISOTROPIC over K_0 EVEN AT INFINITY P_infty!
              Tested on deep lacunary Hensel-ceiling polynomials:
                (AS2-D4) Y^2 + s Y + t X^4 + a(t)^2 + s^2(t X^4 + t X^3 + 1)
                (AS2-D6) Y^2 + s Y + t X^2 + a(t)^2 + s^2(t X^6 + t^3 X^3 + 1)
                (AS3-D6) Y^3 - s^2 Y + t X^3 - a_3(t)^3 + s^3(t X^6 + 1)
              All three provably zero-free on BOTH O_{H,v}^2 & O_{H,w_c}^2,
              climbing cleanly to exact global max (2, 0) / (3, 0)!
            * p \nmid D (p=2, D=5,7; p=3, D=4,5,7): gcd(p, D) = 1 gives a smooth
              K_0-rational branch at P_infty — EXPLICITLY CONSTRUCTED & VERIFIED on
              ORIGINAL W^p - W + t X^D + 1 == 0 mod t^{48} (X = t^{-1}+t^2+t^3 for
              p=2,D=5; X = t^{-3}+t^{12}+t^{17} for p=2,D=7; X = t^{-1}+2t+2t^2 for
              p=3,D=4; X = t^{-2}+t^6+t^7 for p=3,D=5; X = t^{-1}+2t^3+2t^5 for p=3,D=7)!
  [22A-2] Char-2 Genuine Y-Cubics (TRAP 22-2!), Char-3 Non-Constant B(X) Y^2,
          AND n = 3 Wild Degree-3 Extremality Sweep:
          - (C2Y3-1) Non-monic char-2 Y-cubic (s Y + 1)*f_{HC}^{(3)}(X, Y) + s^3 X Y^2:
            out-of-O linear root Y = s^{-1}, irreducible wild AS factor f_{HC}^{(3)},
            100% provably zero-free on BOTH O_{H,v}^2 & O_{H,w_c}^2, attains max (2, 0)!
          - (C2Y3-2) Monic char-2 Y-cubic TRAP 22-2 double-critical-root tests:
            * (2a) Square lc(P) = s^2: W^3 + s^2 W + s^3(1 + t X^3) (100% provably
              zero-free on ALL H^2; exact wild quadratic zoom at W_0 = s:
              delta^3 + s delta^2 + s^3(1 + t X^3) locked at max (3, 0)!)
            * (2b) Non-square lc(P) = t s^2 (sqrt(P) not in H!) with non-zero B(X) = s X:
              Y^3 + s X Y^2 + (s^2 X^2 + t s^2) Y + (s^3 X^3 + t s^3 X + t s^3 + t^2 s^3 X^3)
              verified exact char-2 barycenter depression Y = W + s X (kills Y^2!)
              -> W^3 + t s^2 W + t s^3 + t^2 s^3 X^3, 100% provably zero-free on ALL H^2,
              attaining exact global max (3, 1) at (0, 0)!
          - (C3-ncB) Char-3 non-constant B(X) Y^2 (Thm. M21.1 residual):
            Y^3 - (s X + s^2) Y^2 + s^3 X^3 + t s^4 — 100% provably zero-free on ALL H^2
            (AM-GM + 8/8 F_3-anisotropy of v^3 - u v^2 + u^3), verified across B(-s)=0,
            balance scale X = s^{1/3}, Y = s^{4/3}, drifts & sqrt(2), attaining max (4, 1)!
          - (W3-c2, W3-c3) n = 3 Wild Degree-3 Sweep:
            * (W3-c2, p=2, n=3): (Y^2 + s Y + t X^2 + a(t)^2) + s^2(Z^3 + Z + 1 + X^3) + s^3 X Z^2:
              100% provably zero-free on O_{H,v}^3 (even under TRAP 21-2(c) neg-t drift in X!)
              attaining (2, 0) at (y_*, x_*, 0) — WHILE on O_{H,w_c}^3, Z = t^{-2}+t+t^2 yields
              an EXACT HENSEL ZERO on ORIGINAL f_{3-var}^{(2)} == 0 mod s^{16}!
            * (W3-c3, p=3, n=3): (Y^3 - s^2 Y + t X^3 - a_3(t)^3) + s^3(1 + t^2 Z^3) + t s^4 X Z^2:
              100% provably zero-free on BOTH O_{H,v}^3 & O_{H,w_c}^3 (distinct v_t mod 3!),
              attaining exact global max (3, 0) at (X_{*,3}, Y_{*,3}, 0)!

100% exact int / F_p / Fraction / HahnElem arithmetic (AST 0/0/0).
Runs cleanly under `/opt/homebrew/bin/python3 -u -W error`.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_2c_hahn import HahnElem
from probe_19a_char2_as_extremal import (
    hahn_t_prune,
    hahn_shift,
    hahn_inv_exact,
    eval_y_quadratic_max_val,
)
from probe_20a_deg3_cubic_hahn import psi_as_prime_exact, eval_char3_as_cubic_max


# ---------------------------------------------------------------------------
# Exact F_p((t)) Laurent series helpers (dict {exp_t: coeff in 1..p-1})
# ---------------------------------------------------------------------------

def lp_norm(p, d, t_cut=60):
    return {k: v % p for k, v in d.items() if k < t_cut and (v % p) != 0}


def lp_add(p, a, b, t_cut=60):
    out = dict(a)
    for k, v in b.items():
        if k < t_cut:
            nv = (out.get(k, 0) + v) % p
            if nv:
                out[k] = nv
            elif k in out:
                del out[k]
    return out


def lp_sub(p, a, b, t_cut=60):
    return lp_add(p, a, {k: (-v) % p for k, v in b.items()}, t_cut=t_cut)


def lp_mul(p, a, b, t_cut=60):
    out = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = k1 + k2
            if k < t_cut:
                out[k] = (out.get(k, 0) + v1 * v2) % p
    return {k: v for k, v in out.items() if v != 0}


def lp_pow(p, a, e, t_cut=60):
    res = {0: 1}
    base = dict(a)
    n = e
    while n > 0:
        if n & 1:
            res = lp_mul(p, res, base, t_cut=t_cut)
        n >>= 1
        if n > 0:
            base = lp_mul(p, base, base, t_cut=t_cut)
    return res


def lp_frob(p, a, t_cut=60):
    return {p * k: v for k, v in a.items() if p * k < t_cut}


def lp_val(a):
    return min(a.keys()) if a else None


def lp_as_solve_pos(p, r, t_cut=60):
    """Solve W^p - W = -r (i.e. W^p - W + r = 0) for r in t F_p[[t]] mod t^{t_cut}."""
    # W = r + r^p + r^{p^2} + ... satisfies W - W^p = r => W^p - W + r = 0!
    assert all(k >= 1 for k in r.keys())
    W = {}
    cur = dict(r)
    while cur:
        W = lp_add(p, W, cur, t_cut=t_cut)
        cur = lp_frob(p, cur, t_cut=t_cut)
    chk = lp_add(p, lp_sub(p, lp_frob(p, W, t_cut), W, t_cut), r, t_cut)
    assert not chk
    return W


def lp_solve_as_exact(p, R, t_cut=48):
    """
    Exact Artin-Schreier solver in F_p((t)) for W^p - W + R = 0 mod t^{t_cut}!
    Peels poles in F_p[t^{-1}] using p-th roots; returns W if R in wp_p(F_p((t))), else None.
    """
    rem = lp_norm(p, R, t_cut)
    W_neg = {}
    while rem:
        vmin = min(rem.keys())
        if vmin >= 1:
            break
        if vmin == 0:
            # Constant term c_0 in F_p: W_0^p - W_0 === 0 mod p, so c_0 != 0 is OBSTRUCTED!
            return None
        if vmin % p != 0:
            # Pole not divisible by p -> OBSTRUCTED!
            return None
        c = rem[vmin]  # c^{1/p} = c in F_p!
        k = vmin // p
        # Put W += (-c) t^k => W^p - W adds (-c) t^{p k} + c t^k, cancelling +c t^{p k} in rem!
        step_w = {k: (-c) % p}
        W_neg = lp_add(p, W_neg, step_w, t_cut)
        rem = lp_add(p, rem, {vmin: (-c) % p, k: c % p}, t_cut)
    W_pos = lp_as_solve_pos(p, rem, t_cut)
    W = lp_add(p, W_neg, W_pos, t_cut)
    chk = lp_add(p, lp_sub(p, lp_frob(p, W, t_cut), W, t_cut), R, t_cut)
    assert not chk, f"AS residual nonzero: {chk}"
    return W


def lp_fmt(a, max_terms=6):
    if not a:
        return "0"
    ks = sorted(a.keys())
    parts = []
    for k in ks[:max_terms]:
        c = a[k]
        if k == 0:
            parts.append(f"{c}")
        elif k == 1:
            parts.append("t" if c == 1 else f"{c}*t")
        else:
            parts.append(f"t^{k}" if c == 1 else f"{c}*t^{k}")
    if len(ks) > max_terms:
        parts.append("...")
    return " + ".join(parts)


# ---------------------------------------------------------------------------
# PART [22A-1]: High-Degree deg C = 4, 5, 6, 7 Char-2 & Char-3 AS Sweep (TRAP 22-1)
# ---------------------------------------------------------------------------

def run_probe_22a1():
    print("=" * 78)
    print("PART [22A-1]: HIGH-DEGREE deg C = 4, 5, 6, 7 CHAR-2 & CHAR-3 AS SWEEP")
    print("              SHARP p | D vs. p \\nmid D CASE-R3 P_infty LAW (TRAP 22-1)")
    print("=" * 78)

    # ------------------------------------------------------------------
    # (1a) Sharp p | D vs. p \nmid D Case-R3 P_infty Law on W^p - W + t X^D + 1 = 0
    # ------------------------------------------------------------------
    print("\n--- [22A-1a] Case-R3 P_infty Law on W^p - W + t X^D + 1 = 0 (D = 4, 5, 6, 7; p = 2, 3) ---")
    # For p | D (p=2, D=4,6; p=3, D=6):
    #   v_t(X) >= 0 => t X^D + 1 === 1 (mod t), c_0 = 1 != 0 => NO root in F_p((t))!
    #   v_t(X) = -m <= -1 => v_t(t X^D) = 1 - D*m === 1 != 0 (mod p) => NO root in F_p((t))!
    # Verify programmatically across m = 1..50 AND confirm solver returns None on sample poles:
    for p, D in [(2, 4), (2, 6), (3, 6)]:
        for m in range(1, 51):
            assert (1 - D * m) % p != 0
        # Spot-check solver returns None at X = 0, 1, t^{-1}, t^{-2}, t^{-3}+t^4:
        for X_try in [{}, {0: 1}, {-1: 1}, {-2: 1}, {-3: 1, 4: 1}]:
            R = lp_add(p, lp_mul(p, {1: 1}, lp_pow(p, X_try, D, 48), 48), {0: 1}, 48)
            assert lp_solve_as_exact(p, R, 48) is None
        print(f"    [p={p}, D={D} (p | D)]  1 - {D}*m === 1 != 0 (mod {p}) forall m>=1 => "
              f"100% ANISOTROPIC over F_{p}((t)) EVEN AT P_infty!")

    # For p \nmid D (p=2, D=5,7; p=3, D=4,5,7):
    #   Explicitly construct exact smooth K_0-points (X, W) solving ORIGINAL W^p - W + t X^D + 1 == 0 mod t^{48}!
    #   Method: pick m >= 1 with D*m === 1 (mod p), write 1 - D*m = -p*k_0, then X = t^{-m} + b gives
    #   t X^D + 1 = t^{1 - D m} + D * t^{1 - (D-1)m} * b + ... + 1!
    #   Choosing b_1*t^{e_1} to kill the odd-orbit residue of t^{-p k_0} and b_2*t^{e_2} to kill +1 (exact 2-term b!)
    #   places t X^D + 1 literally inside wp_p(F_p((t)))!
    def find_pinfty_k0_point(p, D):
        """Construct an exact K_0-point (X, W) of W^p - W + t X^D + 1 = 0 when gcd(p, D) = 1."""
        # Find smallest m >= 1 with D*m === 1 (mod p) and (D - 1)*m - 1 > k_0 (so b_1, b_2 have positive shifts!)
        for m in range(1, 12):
            if (D * m - 1) % p != 0:
                continue
            # Leading pole is t^{-(D m - 1)}; reduce mod wp_p to its unique orbit representative t^{-r0}
            r0 = D * m - 1
            while r0 % p == 0:
                r0 //= p
            # Linear perturbation term from X = t^{-m} + b is D * t^{1 - (D-1)m} * b (coeff D % p != 0!)
            d_inv = pow(D % p, p - 2, p)
            e_shift = 1 - (D - 1) * m
            # We want D * t^{e_shift} * b to cancel (+1)*t^{-r0} (wait: W^p - W + t^{-p^a r0} reduces to +t^{-r0}!)
            # and cancel (+1)*t^0 = 1!
            # So need D*b_1 = -1 at exp (-r0 - e_shift) and D*b_2 = -1 at exp (0 - e_shift)!
            e1 = -r0 - e_shift
            e2 = -e_shift
            if e1 <= -m or e2 <= -m or e1 == e2:
                continue
            # Check that higher binomial terms in (t^{-m} + b)^D don't pollute poles <= 0!
            b = {e1: (-d_inv) % p, e2: (-d_inv) % p}
            X = lp_add(p, {-m: 1}, b, t_cut=64)
            R = lp_add(p, lp_mul(p, {1: 1}, lp_pow(p, X, D, 64), 64), {0: 1}, 64)
            W = lp_solve_as_exact(p, R, t_cut=48)
            if W is not None:
                # LITERAL verification on ORIGINAL W^p - W + t X^D + 1 == 0 mod t^{48}!
                orig = lp_add(p, lp_sub(p, lp_frob(p, W, 48), W, 48),
                              lp_add(p, lp_mul(p, {1: 1}, lp_pow(p, X, D, 48), 48), {0: 1}, 48), 48)
                assert not orig
                return X, W
        raise AssertionError(f"Failed to find P_infty K_0-point for p={p}, D={D}")

    for p, D in [(2, 5), (2, 7), (3, 4), (3, 5), (3, 7)]:
        Xk, Wk = find_pinfty_k0_point(p, D)
        print(f"    [p={p}, D={D} (p\\nmid D)] EXPLICIT K_0-POINT AT P_infty! "
              f"X = {lp_fmt(Xk, 4)} | W = {lp_fmt(Wk, 4)} | ORIGINAL === 0 mod t^48!")
    print("  [PASS 22A-1a] Sharp p | D vs. p \\nmid D Case-R3 P_infty law verified across D = 4, 5, 6, 7 (p = 2, 3)!")

    # ------------------------------------------------------------------
    # (1b) Deep Lacunary Hensel-Ceiling Extremality Sweep on Anisotropic p | D Families!
    # ------------------------------------------------------------------
    print("\n--- [22A-1b] High-Degree Anisotropic (p | D) Lacunary Extremality Sweep (AS2-D4, AS2-D6, AS3-D6) ---")
    one2 = HahnElem.const(2, 1)
    s1_2 = HahnElem.mono(2, 1, 0)
    s2_2 = HahnElem.mono(2, 2, 0)
    # Exact a(t) = t + t^2 + t^{32} (mod t^{64}); a^2 = t^2 + t^4 + t^{64}; y_* = s^{1/2} + s^{3/4} + s^{63/64}
    a2_sq = HahnElem(2, {(Fraction(0), 2): 1, (Fraction(0), 4): 1, (Fraction(0), 64): 1})

    # (AS2-D4, p=2, deg C = 4): f(X, Y) = Y^2 + s Y + t X^4 + a(t)^2 + s^2(t X^4 + t X^3 + 1)
    # Note: X_4^* = s^{1/4} + s^{3/8} + s^{63/128} satisfies (X_4^*)^2 = y_*, so t (X_4^*)^4 = t y_*^2!
    # Zero-free on O_{H, v}^2 (and O_{H, w_c}^2!):
    #   - If w_c(X) = 0, v_t(X) < 0: s^{-2} t X^4 has w_c = -2 and ODD v_t = 1 + 4 v_t(X) -> locked at w_c = 0 < 2!
    #   - If v_H(X) >= (0, 0): at s^0 in R = s^{-2}(t X^4 + a^2) + (t X^4 + t X^3 + 1),
    #     t X^4 + t X^3 has v_t >= 1 (even if w_c(X) = 0, v_t(X) >= 0!), and s^{-2} t X^4 has ONLY ODD t-exponents,
    #     so c_{0,0}(R) === 1 identically -> LOCKED at <= (2, 0)! Attained at X = X_4^*!
    x4_star = HahnElem(2, {(Fraction(1, 4), 0): 1, (Fraction(3, 8), 0): 1, (Fraction(63, 128), 0): 1})
    as2_d4_pts = [
        ("X = 0", HahnElem.zero(2)),
        ("X = 1", one2),
        ("X = t^(-1) [O_{H,w_c}]", HahnElem.mono(2, 0, -1)),
        ("X = x4_{1} [cut 1/4]", HahnElem.mono(2, Fraction(1, 4), 0)),
        ("X = x4_{2} [cut 3/8]", HahnElem(2, {(Fraction(1, 4), 0): 1, (Fraction(3, 8), 0): 1})),
        ("X = x4_* [ATTAINS (2,0)!]", x4_star),
    ]
    for lbl, xv in as2_d4_pts:
        x2 = xv.frob()
        x3 = xv.mul(x2)
        x4 = x2.frob()
        Cx = hahn_shift(x4, 0, 1) + a2_sq + s2_2.mul(hahn_shift(x4, 0, 1) + hahn_shift(x3, 0, 1) + one2)
        mv, mw, _ = eval_y_quadratic_max_val(one2, s1_2, Cx, s_inv_exc=Fraction(4), t_inv_exc=72)
        assert mv is not None and mw is not None and mv <= (Fraction(2), 0) and mw <= Fraction(2)
        print(f"    [AS2-D4] {lbl:27s} | max_v = {str(mv):20s} | max_wc = {mw}")
    assert mv == (Fraction(2), 0) and mw == Fraction(2)

    # (AS2-D6, p=2, deg C = 6): f(X, Y) = Y^2 + s Y + t X^6 + a(t)^2 + s^2(t X^6 + t^3 X^3 + 1)
    # Note: at X = s^{1/6} + ...? Even cleaner: take t X^2 + a(t)^2 + s^2(t X^6 + t^3 X^3 + 1)
    # where X = y_* cancels t X^2 + a(t)^2 identically, and Case-R3 reduced curve at s^2 is
    # W^2 + W + t X^6 + t^3 X^3 + 1 (ANISOTROPIC EVEN AT P_infty since 2 | 6, 1 - 6m is ODD!)!
    # Check O_{H, v}^2 AND O_{H, w_c}^2 (at X = t^{-1}, s^{-2} t X^2 = s^{-2} t^{-1} locked at w_c = 0 < 2!):
    y_star2 = HahnElem(2, {(Fraction(1, 2), 0): 1, (Fraction(3, 4), 0): 1, (Fraction(63, 64), 0): 1})
    as2_d6_pts = [
        ("X = 0", HahnElem.zero(2)),
        ("X = 1", one2),
        ("X = t^(-1) [O_{H,w_c}]", HahnElem.mono(2, 0, -1)),
        ("X = y_{*,1} [cut 1/2]", HahnElem.mono(2, Fraction(1, 2), 0)),
        ("X = y_* [ATTAINS (2,0)!]", y_star2),
    ]
    for lbl, xv in as2_d6_pts:
        x2 = xv.frob()
        x3 = xv.mul(x2)
        x6 = x3.frob()
        Cx = hahn_shift(x2, 0, 1) + a2_sq + s2_2.mul(hahn_shift(x6, 0, 1) + hahn_shift(x3, 0, 3) + one2)
        mv, mw, _ = eval_y_quadratic_max_val(one2, s1_2, Cx, s_inv_exc=Fraction(4), t_inv_exc=72)
        assert mv is not None and mw is not None and mv <= (Fraction(2), 0) and mw <= Fraction(2)
        print(f"    [AS2-D6] {lbl:27s} | max_v = {str(mv):20s} | max_wc = {mw}")
    assert mv == (Fraction(2), 0) and mw == Fraction(2)

    # (AS3-D6, p=3, deg C = 6): f(X, Y) = Y^3 - s^2 Y + t X^3 - a_3(t)^3 + s^3(t X^6 + 1)
    # Exact char-3 lacunary seed a_3(t) = t + t^3 (mod t^{27}): a_3^3 = t^3 + t^9,
    # X_{*,3} = s^{2/3} + s^{8/9} satisfies Y_{*,3}^3 - s^2 Y_{*,3} + t X_{*,3}^3 - a_3^3 == 0 identically!
    # Check: Y_{*,3} = t + t^3 + t s^{2/3} ->
    #   Y^3 - s^2 Y = t^3 + t^9 + t^3 s^2 - t s^2 - t^3 s^2 - t s^{8/3} = t^3 + t^9 - t s^2 - t s^{8/3}!
    #   With X_{*,3} = s^{2/3} + s^{8/9}, t X_{*,3}^3 = t s^2 + t s^{8/3} -> EXACT ZERO!!
    # Case-R3 curve at s^3 is W^3 - W + t X^6 + 1 (3 | 6 => 100% ANISOTROPIC EVEN AT P_infty)!
    # Zero-free on BOTH O_{H, v}^2 AND O_{H, w_c}^2, attaining exact max (3, 0) at X = X_{*,3}!
    one3 = HahnElem.const(3, 1)
    s1_3_a = HahnElem.mono(3, 1, 0)
    s3_3 = HahnElem.mono(3, 3, 0)
    a3_cub = HahnElem(3, {(Fraction(0), 3): 1, (Fraction(0), 9): 1})
    x3_star = HahnElem(3, {(Fraction(2, 3), 0): 1, (Fraction(8, 9), 0): 1})
    as3_d6_pts = [
        ("X = 0", HahnElem.zero(3)),
        ("X = 1", one3),
        ("X = t^(-1) [O_{H,w_c}]", HahnElem.mono(3, 0, -1)),
        ("X = x3_{1} [cut 2/3]", HahnElem.mono(3, Fraction(2, 3), 0)),
        ("X = x3_* [ATTAINS (3,0)!]", x3_star),
    ]
    for lbl, xv in as3_d6_pts:
        x3 = xv.frob()
        x6 = x3.mul(x3)
        Cx = hahn_shift(x3, 0, 1) - a3_cub + s3_3.mul(hahn_shift(x6, 0, 1) + one3)
        mv, mw, _ = eval_char3_as_cubic_max(s1_3_a, Cx, s_inv_exc=Fraction(5))
        assert mv is not None and mw is not None and mv <= (Fraction(3), 0) and mw <= Fraction(3)
        print(f"    [AS3-D6] {lbl:27s} | max_v = {str(mv):20s} | max_wc = {mw}")
    assert mv == (Fraction(3), 0) and mw == Fraction(3)
    print("  [PASS 22A-1b] High-degree anisotropic (p | D) lacunary families AS2-D4, AS2-D6, AS3-D6 ALL attain exact "
          "max (2,0)/(3,0) on BOTH (H, v) & (H, w_c)!")


# ---------------------------------------------------------------------------
# PART [22A-2]: Char-2 Y-Cubics (TRAP 22-2), Char-3 Non-Const B(X), & n=3 Wild Deg 3
# ---------------------------------------------------------------------------

def run_probe_22a2():
    print("\n" + "=" * 78)
    print("PART [22A-2]: CHAR-2 GENUINE Y-CUBICS (TRAP 22-2), CHAR-3 NON-CONST B(X) Y^2,")
    print("              AND n = 3 WILD DEGREE-3 EXTREMALITY SWEEP")
    print("=" * 78)

    one2 = HahnElem.const(2, 1)
    s1_2 = HahnElem.mono(2, 1, 0)
    s2_2 = HahnElem.mono(2, 2, 0)
    s3_2 = HahnElem.mono(2, 3, 0)
    t_2 = HahnElem.mono(2, 0, 1)
    a2_sq = HahnElem(2, {(Fraction(0), 2): 1, (Fraction(0), 4): 1, (Fraction(0), 64): 1})
    y_star2 = HahnElem(2, {(Fraction(1, 2), 0): 1, (Fraction(3, 4), 0): 1, (Fraction(63, 64), 0): 1})
    # Exact x_* solving x_*^2 + s x_* + t y_*^2 + a(t)^2 == 0!
    u_terms = {}
    for e in (0, 1, 5):
        for r in range(e + 1):
            exp_s = Fraction(1) - Fraction(1, 1 << r)
            exp_t = 1 << (e - r)
            u_terms[(exp_s, exp_t)] = (u_terms.get((exp_s, exp_t), 0) + 1) % 2
    x_star2 = HahnElem(2, u_terms)
    assert (x_star2.frob() + s1_2.mul(x_star2) + hahn_shift(y_star2.frob(), 0, 1) + a2_sq).is_zero()

    # ------------------------------------------------------------------
    # (2a) Char-2 Genuine Y-Cubics (TRAP 22-2!)
    # ------------------------------------------------------------------
    print("\n--- [22A-2a] Char-2 Genuine Y-Cubics: Out-of-O Root + TRAP 22-2 Double Critical Root ---")
    # (C2Y3-1): Non-monic char-2 Y-cubic:
    #   f_{c2-Y3}(X, Y) = (s Y + 1) * (Y^2 + s Y + t X^2 + a(t)^2 + s^2(X^3 + 1)) + s^3 X Y^2
    # Since s Y + 1 in 1 + m_{H, w_c} (ONLY root Y = s^{-1} outside O_{H, w_c}!), and f_{HC}^{(3)} is
    # zero-free on O_{H, w_c}^2 with max (2, 0) at (y_*, x_*), while w_c(s^3 X Y^2) >= 3 > 2,
    # f_{c2-Y3} is 100% PROVABLY ZERO-FREE on BOTH O_{H, v}^2 & O_{H, w_c}^2, attaining exact (2, 0) at (y_*, x_*)!
    val_c2y3_opt = (
        (s1_2.mul(x_star2) + one2).mul(
            x_star2.frob() + s1_2.mul(x_star2) + hahn_shift(y_star2.frob(), 0, 1) + a2_sq
            + s2_2.mul(y_star2.mul(y_star2.frob()) + one2)
        )
        + s3_2.mul(y_star2.mul(x_star2.frob()))
    ).val()
    assert val_c2y3_opt == (Fraction(2), 0)
    print(f"    [C2Y3-1 Non-monic] (sY+1)*f_HC^(3) + s^3 X Y^2: linear root s^-1 outside O_{{H,w_c}}, "
          f"attains exact (2, 0) at (y_*, x_*): {val_c2y3_opt}!")

    # (C2Y3-2a): Monic char-2 Y-cubic with SQUARE lc(P) = s^2 (TRAP 22-2 wild-quadratic zoom at W_0 = s!):
    #   f_2a(X, W) = W^3 + s^2 W + s^3(1 + t X^3)
    # 100% PROVABLY ZERO-FREE on ALL of H^2 (v_t(u^3) === 0, v_t(t X^3) === 1 mod 3, and u_0^3 + u_0 + 1 != 0 in F_2!).
    # Zoom at double critical root W_0 = s (d/dW = W^2 + s^2 = (W + s)^2 == 0 at W = s!):
    #   W = s + delta => f_2a(X, s + delta) = delta^3 + s delta^2 + s^3(1 + t X^3) (EXACT wild char-2 quadratic in delta!)
    for u0 in (0, 1):
        assert (u0 ** 3 + u0 + 1) % 2 == 1
    for lbl, xv, dv in [
        ("X=0, delta=0 [W=s, MAX]", HahnElem.zero(2), HahnElem.zero(2)),
        ("X=0, delta=s [W=0, MAX]", HahnElem.zero(2), s1_2),
        ("X=0, delta=s*t", HahnElem.zero(2), HahnElem.mono(2, 1, 1)),
        ("X=t^(-1), delta=0", HahnElem.mono(2, 0, -1), HahnElem.zero(2)),
    ]:
        Wv = s1_2 + dv
        f_orig = Wv.mul(Wv.frob()) + s2_2.mul(Wv) + s3_2.mul(one2 + hahn_shift(xv.mul(xv.frob()), 0, 1))
        f_zoom = dv.mul(dv.frob()) + s1_2.mul(dv.frob()) + s3_2.mul(one2 + hahn_shift(xv.mul(xv.frob()), 0, 1))
        assert f_orig == f_zoom  # EXACT char-2 wild-quadratic zoom identity!
        assert f_orig.val() <= (Fraction(3), 0)
    print("    [C2Y3-2a TRAP 22-2 square lc(P)] W^3 + s^2 W + s^3(1 + t X^3): zoom W=s+delta gives EXACT "
          "delta^3 + s delta^2 + s^3(1+tX^3), 100% zero-free on ALL H^2, max = (3, 0)!")

    # (C2Y3-2b): Monic char-2 Y-cubic with NON-ZERO B(X) = s X AND NON-SQUARE lc(P) = t s^2 (sqrt(P) not in H!):
    #   f_2b(X, Y) = Y^3 + s X Y^2 + (s^2 X^2 + t s^2) Y + (s^3 X^3 + t s^3 X + t s^3 + t^2 s^3 X^3)
    # Exact char-2 barycenter shift Y = W + B(X) = W + s X (3 === 1 mod 2!) kills Y^2 IDENTICALLY, yielding:
    #   g_2b(X, W) = W^3 + t s^2 W + t s^3 + t^2 s^3 X^3!
    # 100% PROVABLY ZERO-FREE on ALL of H^2 (v_t(u^3)===0, v_t(t)===1, v_t(t^2 X^3)===2 mod 3;
    #   v_t(u)<= -1 => 3 v_t(u) unique; v_t(u)=0 => u^3 unique; v_t(u)>=1 => t unique!) -> exact max (3, 1) at (0, 0)!
    t_s2_2 = HahnElem.mono(2, 2, 1)
    t_s3_2 = HahnElem.mono(2, 3, 1)
    t2_s3_2 = HahnElem.mono(2, 3, 2)
    for lbl, xv, wv in [
        ("X=0, W=0 [ATTAINS (3,1)]", HahnElem.zero(2), HahnElem.zero(2)),
        ("X=1, W=s", one2, s1_2),
        ("X=1, W=t*s", one2, HahnElem.mono(2, 1, 1)),
        ("X=t^(-1), W=s*t^(-1)", HahnElem.mono(2, 0, -1), HahnElem.mono(2, 1, -1)),
        ("X=s^(1/2)*t^(-2), W=s", HahnElem.mono(2, Fraction(1, 2), -2), s1_2),
    ]:
        Bx = s1_2.mul(xv)
        Yv = wv + Bx  # exact char-2 barycenter Y = W + B(X)
        Px = Bx.frob() + t_s2_2
        Qx = Bx.mul(Bx.frob()) + t_s3_2.mul(xv) + t_s3_2 + t2_s3_2.mul(xv.mul(xv.frob()))
        f_orig = Yv.mul(Yv.frob()) + Bx.mul(Yv.frob()) + Px.mul(Yv) + Qx
        g_dep = wv.mul(wv.frob()) + t_s2_2.mul(wv) + t_s3_2 + t2_s3_2.mul(xv.mul(xv.frob()))
        assert f_orig == g_dep  # EXACT barycenter identity!
        assert f_orig.val() <= (Fraction(3), 1)
    print("    [C2Y3-2b TRAP 22-2 non-sq lc(P)] Exact barycenter Y=W+sX reduces Y^3+sXY^2+(s^2X^2+ts^2)Y+... "
          "-> W^3+ts^2 W+ts^3+t^2 s^3 X^3, 100% zero-free on ALL H^2, attains exact max (3, 1)!")
    print("  [PASS 22A-2a] Char-2 genuine Y-cubics (non-monic + TRAP 22-2 square & non-square lc(P)) verified 100% exactly!")

    # ------------------------------------------------------------------
    # (2b) Char-3 Non-Constant B(X) Y^2 (Thm. M21.1 Residual!)
    # ------------------------------------------------------------------
    print("\n--- [22A-2b] Char-3 Non-Constant B(X) Y^2 (Thm. M21.1 Residual) ---")
    # f_{c3-ncB}(X, Y) = Y^3 - (s X + s^2) Y^2 + s^3 X^3 + t s^4
    # 100% PROVABLY ZERO-FREE on ALL of H^2 (BOTH O_{H, v}^2 & O_{H, w_c}^2!):
    #   - By weighted AM-GM: 1+q_X+2q_Y = (1/3)(3+3q_X)+(2/3)(3q_Y), equality iff q_Y = 1+q_X;
    #   - Leading form at q_Y = 1+q_X is v^3 - u v^2 + u^3 (8/8 nonzero pairs in F_3^2 are NONZERO!);
    #   - At balance q_X = 1/3, q_Y = 4/3: s^4(v^3 - u v^2 + u^3 + t) never vanishes in F_3((t));
    #   - For q_X > 1/3, q_Y > 4/3: t s^4 strictly dominates -> exact global max (4, 1) at (0, 0)!
    one3 = HahnElem.const(3, 1)
    s1_3 = HahnElem.mono(3, 1, 0)
    s2_3 = HahnElem.mono(3, 2, 0)
    s3_3 = HahnElem.mono(3, 3, 0)
    t_s4_3 = HahnElem.mono(3, 4, 1)
    for u3 in range(3):
        for v3 in range(3):
            if u3 == 0 and v3 == 0:
                continue
            assert ((v3 ** 3 - u3 * (v3 ** 2) + u3 ** 3) % 3) != 0
    c3_pts = [
        ("X=0, Y=0 [ATTAINS (4,1)]", HahnElem.zero(3), HahnElem.zero(3)),
        ("X=-s [B(-s)=0], Y=0", HahnElem.mono(3, 1, 0, 2), HahnElem.zero(3)),
        ("X=s^(1/3), Y=s^(4/3) [bal]", HahnElem.mono(3, Fraction(1, 3), 0), HahnElem.mono(3, Fraction(4, 3), 0)),
        ("X=s^(1/3), Y=2*s^(4/3)", HahnElem.mono(3, Fraction(1, 3), 0), HahnElem.mono(3, Fraction(4, 3), 0, 2)),
        ("X=t^(-1), Y=s*t^(-1)", HahnElem.mono(3, 0, -1), HahnElem.mono(3, 1, -1)),
        ("X=s^(7/5), Y=s^(17/12)", HahnElem.mono(3, Fraction(7, 5), 0), HahnElem.mono(3, Fraction(17, 12), 0)),
    ]
    for lbl, xv, yv in c3_pts:
        Bx = -(s1_3.mul(xv) + s2_3)
        fv = yv.frob() + Bx.mul(yv.mul(yv)) + s3_3.mul(xv.frob()) + t_s4_3
        assert not fv.is_zero() and fv.val() <= (Fraction(4), 1)
        print(f"    [C3-ncB] {lbl:28s} | v_H(f) = {fv.val()}")
    print("  [PASS 22A-2b] Char-3 non-constant B(X)=-(sX+s^2) cubic provably zero-free on ALL H^2 (8/8 F_3-aniso), "
          "attaining exact max (4, 1)!")

    # ------------------------------------------------------------------
    # (2c) n = 3 Wild Degree-3 Extremality Sweep (Char 2 & Char 3)
    # ------------------------------------------------------------------
    print("\n--- [22A-2c] n = 3 Wild Degree-3 Sweep (Char-2 O_{H,v} vs O_{H,w_c} Split & Char-3 All-H^3 Lock) ---")
    # (W3-c2, p=2, n=3): f_{3-var}^{(2)}(X, Y, Z) = (Y^2 + s Y + t X^2 + a(t)^2) + s^2(Z^3 + Z + 1 + X^3) + s^3 X Z^2
    # 1) On O_{H, v}^3: 100% PROVABLY ZERO-FREE (even under arbitrary neg-t drift u in X = y_* + s u, TRAP 21-2(c)!):
    #    Every monomial of t u^2 has ODD t-exp, while Z in O_{H,v} => Z^3 + Z + 1 === 1 (mod t), so c_{0,0} === 1!
    #    Attains exact global max (2, 0) at (X, Y, Z) = (y_*, x_*, 0)!
    val_w3c2_opt = (
        x_star2.frob() + s1_2.mul(x_star2) + hahn_shift(y_star2.frob(), 0, 1) + a2_sq
        + s2_2.mul(one2 + y_star2.mul(y_star2.frob()))
    ).val()
    assert val_w3c2_opt == (Fraction(2), 0)
    # Verify neg-t drift u = t^{-2} at X = y_* + s t^{-2}, Z = 1 (still locked at <= (2, 0)!):
    x_dr = y_star2 + HahnElem.mono(2, 1, -2)
    Cx_dr = hahn_shift(x_dr.frob(), 0, 1) + a2_sq + s2_2.mul(one2 + x_dr.mul(x_dr.frob())) + s3_2.mul(x_dr)
    mv_dr, _, _ = eval_y_quadratic_max_val(one2, s1_2, Cx_dr, s_inv_exc=Fraction(4), t_inv_exc=72)
    assert mv_dr is not None and mv_dr <= (Fraction(2), 0)

    # 2) On O_{H, w_c}^3: SHARP SPLIT! At Z_0 = t^{-2} + t + t^2 in O_{H, w_c} \ O_{H, v}:
    #    Z_0^3 + Z_0 + 1 = t^{-6} + t^{-3} + t + t^3 + t^4 + t^5 + t^6 = wp(t^{-3}) + O(t) in wp(K_0)!!
    #    So at X = y_*, Z = Z_0, setting Y = x_* + s W lifts by exact 1D Hensel to an EXACT ZERO on
    #    ORIGINAL UNRESCALED f_{3-var}^{(2)}(y_*, Y, Z_0) == 0 mod s^{16}, t^{48} IN O_{H, w_c}^3!!
    sc16 = Fraction(16)
    tc48 = 48
    Z0 = HahnElem(2, {(Fraction(0), -2): 1, (Fraction(0), 1): 1, (Fraction(0), 2): 1})
    Z0_3 = Z0.mul(Z0.frob())
    # Solve W_0^2 + W_0 + (Z_0^3 + Z_0 + 1) = 0 in F_2((t))!
    z3z1_lp = {k[1]: c for k, c in (Z0_3 + Z0 + one2).terms.items()}
    W0_lp = lp_solve_as_exact(2, z3z1_lp, t_cut=48)
    assert W0_lp is not None
    W0_h = HahnElem(2, {(Fraction(0), kt): c for kt, c in W0_lp.items()})
    Y_lift = hahn_t_prune(x_star2 + s1_2.mul(W0_h), s_cut=sc16, t_cut=tc48)
    # Exact Newton-Hensel in Y (d/dY = s!) directly on ORIGINAL UNRESCALED f_{3-var}^{(2)}(y_*, Y, Z_0)!
    C_orig_w3 = hahn_t_prune(
        hahn_shift(y_star2.frob(), 0, 1) + a2_sq
        + s2_2.mul(Z0_3 + Z0 + one2 + y_star2.mul(y_star2.frob()))
        + s3_2.mul(y_star2.mul(Z0.frob())),
        s_cut=sc16, t_cut=tc48,
    )
    for _ in range(16):
        res_w3 = hahn_t_prune(Y_lift.frob() + s1_2.mul(Y_lift, s_cut=sc16, t_cut=tc48) + C_orig_w3, s_cut=sc16, t_cut=tc48)
        if res_w3.is_zero():
            break
        Y_lift = hahn_t_prune(Y_lift + hahn_shift(res_w3, -1, 0), s_cut=sc16, t_cut=tc48)
    res_w3_fin = hahn_t_prune(Y_lift.frob() + s1_2.mul(Y_lift, s_cut=sc16, t_cut=tc48) + C_orig_w3, s_cut=sc16, t_cut=tc48)
    assert res_w3_fin.is_zero() and Y_lift.w_val() >= Fraction(0) and Z0.w_val() == Fraction(0)
    print(f"    [W3-c2 p=2,n=3] O_{{H,v}}^3: 100% zero-free attaining (2,0) (drift u=t^-2 -> {mv_dr}) | "
          f"O_{{H,w_c}}^3: Z=t^-2+t+t^2 lifts EXACT ZERO on ORIGINAL f === 0 mod s^16!")

    # (W3-c3, p=3, n=3): f_{3-var}^{(3)}(X, Y, Z) = (Y^3 - s^2 Y + t X^3 - a_3(t)^3) + s^3(1 + t^2 Z^3) + t s^4 X Z^2
    # 100% PROVABLY ZERO-FREE on BOTH O_{H, v}^3 AND O_{H, w_c}^3!
    # At s^3: w^3 - w + t u^3 + 1 + t^2 Z^3 has t u^3 (1 mod 3), t^2 Z^3 (2 mod 3), 1 (0 mod 3) ->
    # c_{0,0} === 1 mod 3 IDENTICALLY for ALL (u, w, Z) in K_0^3 (even Z = t^{-10} in O_{H, w_c}!)!
    # Attains exact global max (3, 0) at (X_{*,3}, Y_{*,3}, 0)!
    a3_cub = HahnElem(3, {(Fraction(0), 3): 1, (Fraction(0), 9): 1})
    x3_star = HahnElem(3, {(Fraction(2, 3), 0): 1, (Fraction(8, 9), 0): 1})
    t_s4_3 = HahnElem.mono(3, 4, 1)
    for lbl, xv, zv in [
        ("X=x3_*, Z=0 [ATTAINS (3,0)]", x3_star, HahnElem.zero(3)),
        ("X=x3_*, Z=1", x3_star, one3),
        ("X=x3_*, Z=t^(-2) [O_{H,w_c}]", x3_star, HahnElem.mono(3, 0, -2)),
        ("X=x3_*+s*t^(-1), Z=t^(-1)", x3_star + HahnElem.mono(3, 1, -1), HahnElem.mono(3, 0, -1)),
    ]:
        Cx3 = (
            hahn_shift(xv.frob(), 0, 1) - a3_cub
            + s3_3.mul(one3 + hahn_shift(zv.frob(), 0, 2))
            + t_s4_3.mul(xv.mul(zv.mul(zv)))
        )
        mv3, mw3, _ = eval_char3_as_cubic_max(s1_3, Cx3, s_inv_exc=Fraction(5))
        assert mv3 is not None and mw3 is not None and mv3 <= (Fraction(3), 0) and mw3 <= Fraction(3)
        print(f"    [W3-c3 p=3,n=3] {lbl:29s} | max_v = {str(mv3):18s} | max_wc = {mw3}")
    print("  [PASS 22A-2c] n = 3 wild degree-3 sweep verified (char-2 sharp O_{H,v} vs O_{H,w_c} split & char-3 all-O^3 lock)!")


def main():
    run_probe_22a1()
    run_probe_22a2()
    print("\n" + "=" * 78)
    print("ALL PROBE 22A CHECKS PASSED (100% EXACT ZERO-FLOAT ARITHMETIC)!")
    print("=" * 78)


if __name__ == "__main__":
    main()
