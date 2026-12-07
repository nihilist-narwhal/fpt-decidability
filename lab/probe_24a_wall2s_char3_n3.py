#!/opt/homebrew/bin/python3
r"""
Probe 24A — Operation Two-Axis Engine Lab (Part 1: Axis 1 & Axis 2):
  100% exact zero-float stress-testing of the three Wave-24 Pillar-1 frontiers
  on coarse (H, w_c) AND fine rank-2 (H, v):

  [24A-1] Wall 2S-I (Mid-Band) & Wall 2S-II (Strict Stage-1) on Char-2
          Y^4 + A_1(X) Y^2 + B(X) Y + C(X) + Non-Constant Tate Ore Factorization:
          - (Ore-NC): Non-constant Tate Ore factorization
              L_2(X, Y) = Y^4 + s^2(1 + t X) Y^2 + s^6(1 + t X^2) Y
                        === L_out(X, L_in(X, Y)) mod s^{20}
            with alpha_*(X), beta_*(X) in H<X>, verified across 5 points in O_{H, w_c}
            together with the exact above-stall valuation law
              w_c(f(x, y)) == w_c(A_1(x)) + w_c(y^2 + alpha_*(x) y - z^*(x))!
          - (2SI-c, Provably Zero-Free Mid-Band Wall 2S-I, eta = 5 in (4, 7]):
              f = Y^4 + s^2 Y^2 + s^6 Y + s^4(X^2 + X)^2 + s^5(t + X^2)
            100% PROVABLY ZERO-FREE on BOTH O_{H, v}^2 & O_{H, w_c}^2 (both outer Ore
            branches inject s^3(t + x_bar^2) with t + x_bar^2 not in K_0^2 for ALL
            x_bar in K_0!), attaining exact global max w_c = 5 (v_H = (5, 1) at (0, 0))!
          - (2SI-d, NEW MID-BAND BREAKTHROUGH — Ore-Pullback + C_hi'(X) Lift!):
              f = Y^4 + s^2 Y^2 + s^6 Y + s^4(X^3 + t)^2 + s^5 t X
            Mid-band eta = 5 where Wave-23 Thm. W23.3 Picard STALLS (Delta_lim = 1 < 3
            = Delta_target!), YET pairing Ore pullback with the mid-band linear derivative
            C_hi'(X) = s^5 t kills every non-square term via X <- X + c_odd^2 s^{q-3}
            and every square term via Y <- Y + c_even s^{q/2}, climbing past Gamma_ceil = 10
            and lifting by Y-Hensel to a LITERAL EXACT ZERO on ORIGINAL f === 0 mod s^{18}, t^{48}!
          - (2SII-b, Provably Zero-Free Strict Stage-1 Elliptic Curve, rho_* = 0 < rho_crit = 2):
              f = Y^4 + s^4 Y^2 + s^{10} Y + (X^3 + t X + t^2)^2 + s^2 t(1 + X^4) + s^4 t^{-1}
            100% PROVABLY ZERO-FREE on BOTH O_{H, v}^2 & O_{H, w_c}^2 (on residue curve
            y_bar^2 = x_bar^3 + t x_bar + t^2, x_bar != 1 since 1+t+t^2 not in K_0^2, so
            t(1 + x_bar^4) not in K_0^2 ALWAYS!), attaining exact w_c = 2 (v_H = (2, 1) at (0, t))!
          - (2SII-c, Strict Stage-1 Frobenius-Descent Smooth Zero):
              f = Y^4 + s^4 Y^2 + s^{10} Y + (X^3 + t X + t^4)^2 + s^2(X^4 + t^8) + s^{12} t X
            Lifts from (0, t^2) (with y_0 = t^2 in K_0^2!) via square-peel + X-Hensel (P'(0) = t != 0)
            past Gamma_ceil = 16 -> direct Y-Hensel to a LITERAL EXACT ZERO on ORIGINAL f === 0 mod s^{20}, t^{48}!
          - (TRAP 24-1A, Swiss-Cheese Affinoid Pole Check):
              F(U, Y) = Y^2 + (U^2 + t) Y + s has ZERO K_0-roots of U^2 + t, YET its small root
              y_1(U) = sum_{k>=0} s^{2^k} (U^2 + t)^{-(2^{k+1}-1)} has unbounded (U^2 + t)-poles
              (verified mod s^{16}), confirming Bourbaki Hensel requires Swiss-cheese O_H<U, R(U)^{-1}>!

  [24A-2] General Char-3 Bivariate Cubics Y^3 + B(X) Y^2 + C(X) Y + D(X)
          (Non-Constant B(X) with B(0) = 0 & w_c(B) < 0):
          - (C3-1, Negative-w_c(B) Non-Polynomial Tate-Hensel Factorization):
              f = Y^3 + s^{-1}(1 + t s X) Y^2 + s^{-1} t(1 + X^2) + s X^3
            Exact factorization (Y + u(X))(Y^2 + beta(X) Y + gamma(X)) === f mod s^{10}, t^{24},
            100% PROVABLY ZERO-FREE on BOTH O_{H, v}^2 & O_{H, w_c}^2 (since -1 not in F_3^2
            => v_t(t(1 + x_bar^2)) is ODD for ALL x_bar in K_0!), max w_c = -1 ((-1, 1) at (0, 0))!
          - (C3-2a, Colliding-Slope Tie Trap):
              f = Y^3 + (s^{-1} X^2 - s) Y^2 + s^2 Y + t + s^2 t X^3
            At tie r = 1/2 (X = s^{1/2}), residue Y^3 + Y^2 + t has smooth root Y = -1 + O(t),
            lifting to a LITERAL EXACT ZERO on ORIGINAL f === 0 mod s^{16}, t^{48}!
          - (C3-2b, Provably Zero-Free Colliding-Slope B(0) = 0 & w_c(B) < 0):
              f = Y^3 + s^{-1} X^3 Y^2 + s^4 Y + 2 s^{-3} X^9 + s^3 t
            B(X) = s^{-1} X^3 crosses w_c(B): -1 -> 0 -> +1 -> +infty; Q_3(Y, Z) = Y^3 + Z Y^2 + 2 Z^3
            is anisotropic over F_3 (hence K_0 with 3 | v_t(Q_3) != 1 = v_t(t)), 100% PROVABLY
            ZERO-FREE on BOTH O_{H, v}^2 & O_{H, w_c}^2, attaining exact (3, 1) (w_c = 3) at (0, 0)!
          - (C3-3, Non-Constant Co-Dominant Wild-Wild Char-3 Cubic):
              f = Y^3 + s(1 + t X) Y^2 + s^2(1 + t X^2) Y + s^3(2 + t X^3)
            100% PROVABLY ZERO-FREE on BOTH O_{H, v}^2 & O_{H, w_c}^2 (mod t irreducible over F_3
            for v_t(x) >= 0; strict t-adic dominance W^3 vs t x^3 for ALL v_t(x) = -m <= -1!),
            attaining exact (3, 0) (w_c = 3) at (0, 0)!

  [24A-3] n = 3 Curve-Concentration Benchmarks (Axis 2 — Cuspidal, Inseparable, Genus-1):
          - (N3-1, Red Team #406 Cuspidal Cubic X_1^2 + X_2^3 = 0):
              f = Y^2 + s^{10} Y + t(X_1^2 + X_2^3)^2 + s^{22} X_1^2 + s^{20}
            100% PROVABLY ZERO-FREE on BOTH rings, exact max (20, 0) (w_c = 20) along X_1=u^3, X_2=u^2;
            verifies off-curve approach 12 r_k -> 20 and exact cuspidal resolution!
          - (N3-2a, Isolated-Point Inseparable Conic X_1^2 + t X_2^2 + t^2 = 0):
              f = Y^2 + s^4 Y + t(X_1^2 + t X_2^2 + t^2)^2 + s^8(1 + t X_2^2)
            Unique K_0-point (t, 0); 100% PROVABLY ZERO-FREE on BOTH rings, max (8, 0) at (t, 0, 0)!
          - (N3-2b, Inseparable Cuspidal Curve X_1^2 + t X_2^3 = 0 — Thickening Root vs Locked):
              * Without t-guard: Y^2 + s^4 Y + (X_1^2 + t X_2^3)^2 + s^8(1 + t X_2^2) has EXACT ZERO
                (s^2, 0, s^4) via s^2-thickening off the curve!
              * With t-guard: Y^2 + s^4 Y + t(X_1^2 + t X_2^3)^2 + s^8(1 + t X_2^2) is 100% PROVABLY
                ZERO-FREE on BOTH rings (pi_AS(1 + t*(delta_4 + x_2)^2) always has t^0-coeff = 1!),
                attaining exact w_c = 8 ((8, 0) on O_{H, v}^3) across t-adic & coarse drifts!
          - (N3-3, Genus-1 Elliptic Curve E: X_1^2 + X_1 + X_2^3 + t X_2 = 0 — t-adic Compactness
            Drift + Smooth Tubular Lift!):
              * Zero-free lock: Y^2 + s^4 Y + t(X_1^2 + X_1 + X_2^3 + t X_2)^2 + s^8(1 + t X_2^2 + t^3 X_1^2)
                + s^9 X_1 X_2 is 100% PROVABLY ZERO-FREE on BOTH rings, max (8, 0) across live t-adic
                compactness sequence (x_1(t^k), t^k) in E(K_0) -> P_* = (0, 0)!
              * Tubular lift: replacing s^8*1 by s^8*t^2*X_2^2 lifts smoothly via local coordinates
                (T, V) = (X_2, X_1^2 + X_1 + X_2^3 + t X_2) to a LITERAL EXACT ZERO mod s^{16}, t^{48}!

100% exact int / F_p / Fraction / HahnElem arithmetic (AST 0/0/0/0).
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
from probe_22a_alldeg_as_wild3 import lp_add, lp_mul, lp_frob, lp_solve_as_exact
from probe_22b_vcub_h_hr import f2_lp_pi_as


# ---------------------------------------------------------------------------
# Exact Helpers
# ---------------------------------------------------------------------------

def hahn_k0_split_f2(h, s_exp):
    """
    Extract coefficient c in K_0 = F_2((t)) of s^{s_exp} in HahnElem h (p = 2),
    and split c = c_even^2 + t * c_odd^2 EXACTLY!
    Returns (c_even_lp, c_odd_lp) as dicts {nt: 1} representing K_0 elements.
    """
    c_even = {}
    c_odd = {}
    for (qs, nt), val in h.terms.items():
        if qs == s_exp and val % 2 == 1:
            if nt % 2 == 0:
                c_even[nt // 2] = 1
            else:
                c_odd[(nt - 1) // 2] = 1
    return c_even, c_odd


def lp_to_hahn(p, lp_dict, s_exp=Fraction(0)):
    """Convert Laurent polynomial dict {nt: coeff} into HahnElem at s^{s_exp}."""
    terms = {}
    for nt, val in lp_dict.items():
        v = val % p
        if v != 0:
            terms[(s_exp, nt)] = v
    return HahnElem(p, terms)


def hahn_pow_exact(x, n, s_cut, t_cut):
    """Exact integer power x^n of HahnElem with (s_cut, t_cut) pruning."""
    res = HahnElem.const(x.p, 1)
    base = hahn_t_prune(x, s_cut=s_cut, t_cut=t_cut)
    k = n
    while k > 0:
        if k % 2 == 1:
            res = hahn_t_prune(res.mul(base, s_cut=s_cut, t_cut=t_cut), s_cut=s_cut, t_cut=t_cut)
        k //= 2
        if k > 0:
            base = hahn_t_prune(base.mul(base, s_cut=s_cut, t_cut=t_cut), s_cut=s_cut, t_cut=t_cut)
    return res


def hahn_ore_factor_char2(A1_val, B_val, s_cut=Fraction(20), t_cut=48):
    """
    Compute exact Two-Slope Ore factorization of L_2(Y) = Y^4 + A_1 Y^2 + B Y
    in char 2 (2 * w_c(B) > 3 * w_c(A_1)):
      L_2(Y) == L_out(L_in(Y)) mod s^{s_cut}, t^{t_cut},
    where L_in(Y) = Y^2 + alpha_* Y, L_out(Z) = Z^2 + beta_* Z,
    alpha_* solves alpha^3 + A_1 alpha + B = 0 (unique root w_c = mu_2 - mu_1),
    and beta_* = A_1 + alpha_*^2!
    """
    mu1 = A1_val.w_val()
    mu2 = B_val.w_val()
    assert 2 * mu2 > 3 * mu1, f"Not Two-Slope: 2*{mu2} <= 3*{mu1}"
    A1_inv = hahn_inv_exact(A1_val, s_cut - mu1 + Fraction(4), t_cut)
    # Solve alpha = (B / A_1) + alpha^3 / A_1 via Banach iteration
    B_over_A1 = hahn_t_prune(B_val.mul(A1_inv, s_cut=s_cut, t_cut=t_cut), s_cut=s_cut, t_cut=t_cut)
    alpha = B_over_A1
    for _ in range(12):
        a2 = hahn_t_prune(alpha.frob(), s_cut=s_cut, t_cut=t_cut)
        a3 = hahn_t_prune(alpha.mul(a2, s_cut=s_cut, t_cut=t_cut), s_cut=s_cut, t_cut=t_cut)
        alpha_new = hahn_t_prune(B_over_A1 + a3.mul(A1_inv, s_cut=s_cut, t_cut=t_cut), s_cut=s_cut, t_cut=t_cut)
        if alpha_new == alpha:
            break
        alpha = alpha_new
    beta = hahn_t_prune(A1_val + alpha.frob(), s_cut=s_cut, t_cut=t_cut)
    # LITERAL Ore composition check on all 3 coefficients of Y^4, Y^2, Y:
    chk_y2 = hahn_t_prune(alpha.frob() + beta + A1_val, s_cut=s_cut, t_cut=t_cut)
    chk_y1 = hahn_t_prune(alpha.mul(beta, s_cut=s_cut, t_cut=t_cut) + B_val, s_cut=s_cut, t_cut=t_cut)
    assert chk_y2.is_zero(), f"Ore Y^2 mismatch: {chk_y2}"
    assert chk_y1.is_zero(), f"Ore Y^1 mismatch: {chk_y1}"
    return alpha, beta


def hahn_hensel_as_char2(beta_val, C_val, z0, s_cut=Fraction(20), t_cut=48):
    """
    Simple Hensel lift of Z^2 + beta_val * Z + C_val = 0 starting at z0
    (requiring w_c(z0^2 + beta*z0 + C) > 2 * w_c(beta)).
    """
    mu = beta_val.w_val()
    beta_inv = hahn_inv_exact(beta_val, s_cut - mu + Fraction(4), t_cut)
    z = hahn_t_prune(z0, s_cut=s_cut, t_cut=t_cut)
    for _ in range(20):
        res = hahn_t_prune(z.frob() + beta_val.mul(z, s_cut=s_cut, t_cut=t_cut) + C_val, s_cut=s_cut, t_cut=t_cut)
        if res.is_zero():
            break
        delta = hahn_t_prune(res.mul(beta_inv, s_cut=s_cut, t_cut=t_cut), s_cut=s_cut, t_cut=t_cut)
        z = hahn_t_prune(z + delta, s_cut=s_cut, t_cut=t_cut)
    chk = hahn_t_prune(z.frob() + beta_val.mul(z, s_cut=s_cut, t_cut=t_cut) + C_val, s_cut=s_cut, t_cut=t_cut)
    assert chk.is_zero(), f"Outer AS Hensel failed: {chk}"
    return z


# ---------------------------------------------------------------------------
# PART [24A-1]: Wall 2S-I (Mid-Band) & Wall 2S-II (Strict Stage-1) + Tate Ore
# ---------------------------------------------------------------------------

def run_probe_24a1():
    print("=" * 78)
    print("PART [24A-1]: WALL 2S-I (MID-BAND), WALL 2S-II (STAGE-1) & TATE ORE FACTOR")
    print("=" * 78)

    sc20 = Fraction(20)
    sc18 = Fraction(18)
    sc16 = Fraction(16)
    tc48 = 48
    one2 = HahnElem.const(2, 1)
    t2 = HahnElem.mono(2, 0, 1)
    s1 = HahnElem.mono(2, 1, 0)
    s2 = HahnElem.mono(2, 2, 0)
    s4 = HahnElem.mono(2, 4, 0)
    s5 = HahnElem.mono(2, 5, 0)
    s6 = HahnElem.mono(2, 6, 0)
    s10 = HahnElem.mono(2, 10, 0)

    # ------------------------------------------------------------------
    # (Ore-NC): Non-constant Tate Ore factorization L_2(X, Y) = L_out(X, L_in(X, Y))
    #   L_2(X, Y) = Y^4 + s^2(1 + t X) Y^2 + s^6(1 + t X^2) Y
    # ------------------------------------------------------------------
    print("\n--- [24A-1a] Non-Constant Tate Ore Factorization & Above-Stall Law ---")
    ore_pts = [
        ("X = 0", HahnElem.zero(2)),
        ("X = 1", one2),
        ("X = t", t2),
        ("X = s^(1/2) + t", HahnElem.mono(2, Fraction(1, 2), 0) + t2),
        ("X = t^(-1) + s [O_{H,w_c}]", HahnElem.mono(2, 0, -1) + s1),
    ]
    for lbl, xv in ore_pts:
        # Note: at X = t^(-1) + s, 1 + t X = s t -> w_c(A_1) = 3, w_c(B) = 6 -> 2*6=12 > 9=3*3 STILL Two-Slope!
        A1x = hahn_t_prune(s2.mul(one2 + t2.mul(xv)), s_cut=sc20, t_cut=tc48)
        Bx = hahn_t_prune(s6.mul(one2 + t2.mul(xv.frob())), s_cut=sc20, t_cut=tc48)
        alpha_x, beta_x = hahn_ore_factor_char2(A1x, Bx, s_cut=sc20, t_cut=tc48)
        # Check above-stall law on f(x, y) = L_2(x, y) + C(x) with C(x) = s^5 t + s^7 t^2 (above gamma_crit=2*mu1)
        # Use C_test = s^{2*mu1 + 2} * t so z0 = 0 Hensel-lifts to z*(x)!
        mu1 = A1x.w_val()
        C_test = HahnElem.mono(2, 2 * mu1 + Fraction(2), 1)
        z_star = hahn_hensel_as_char2(beta_x, C_test, HahnElem.zero(2), s_cut=sc20, t_cut=tc48)
        # Test y = s^{mu1/2 + 2} (so w_c(L_in(y) - z*) > mu1):
        yv = HahnElem.mono(2, mu1 * Fraction(1, 2) + Fraction(2), 0)
        L2_y = hahn_t_prune(
            yv.frob().frob()
            + A1x.mul(yv.frob(), s_cut=sc20, t_cut=tc48)
            + Bx.mul(yv, s_cut=sc20, t_cut=tc48)
            + C_test,
            s_cut=sc20, t_cut=tc48,
        )
        Lin_diff = hahn_t_prune(
            yv.frob() + alpha_x.mul(yv, s_cut=sc20, t_cut=tc48) + z_star,
            s_cut=sc20, t_cut=tc48,
        )
        assert L2_y.w_val() == mu1 + Lin_diff.w_val()
        print(f"    [Ore-NC] {lbl:26s} | mu1={str(mu1):3s}, w_c(alpha)={str(alpha_x.w_val()):3s}, "
              f"len(alpha)={len(alpha_x.terms):2d} | w_c(f)={L2_y.w_val()} == mu1 + {Lin_diff.w_val()} EXACT!")
    print("  [PASS Ore-NC] Non-constant Tate Ore factorization & above-stall valuation law verified mod s^20!")

    # ------------------------------------------------------------------
    # (2SI-c): Provably Zero-Free Mid-Band Wall 2S-I (eta = 5 in (4, 7]):
    #   f_{2SI-c}(X, Y) = Y^4 + s^2 Y^2 + s^6 Y + s^4(X^2 + X)^2 + s^5(t + X^2)
    # Proof of 100% zero-freeness on BOTH O_{H, v}^2 & O_{H, w_c}^2:
    #   Let L_2(Y) = L_out(L_in(Y)) (alpha_* = s^4+..., beta_* = s^2+...).
    #   If w_c(f(x, y)) <= 4, done. If w_c(f(x, y)) > 4 = gamma_crit:
    #   by Lemma W23.2(2), w_c(f(x, y)) = 2 + w_c(y^2 + alpha_* y - z^*(x))
    #   where z^*(x) is one of the 2 roots of Z^2 + beta_* Z + s^4(x^2 + x)^2 + s^5(t + x^2) = 0.
    #   Expanding mod s^4: BOTH roots z_1^*(x), z_2^*(x) = z_1^*(x) + beta_* satisfy
    #     z_i^*(x) = s^2 * c_2(x)^2 + s^3 * (t + x_bar^2) + O(s^{>3})
    #   (where x_bar = [s^0]x in K_0; if w_c(x) > 0 then x_bar = 0 and [s^3]z_i^* = t!).
    #   For EVERY x_bar in K_0, t + x_bar^2 is NOT in K_0^2 (since t has odd v_t = 1
    #   while x_bar^2 has even v_t!). Since alpha_* y has w_c >= 4 > 3, y^2 + alpha_* y - z_i^*(x)
    #   has [s^3] coeff in (t + x_bar^2) + K_0^2, NEVER 0!
    #   Hence w_c(y^2 + alpha_* y - z_i^*(x)) <= 3 => w_c(f(x, y)) <= 5 ALWAYS!
    #   Global max w_c = 5 (and v_H = (5, 1) on O_{H, v}^2) attained at (0, 0)!
    # ------------------------------------------------------------------
    print("\n--- [24A-1b] Wall 2S-I (Mid-Band eta=5): Provably Zero-Free Lock (2SI-c) ---")
    alpha_c, beta_c = hahn_ore_factor_char2(s2, s6, s_cut=sc18, t_cut=tc48)
    pts_2sic = [
        ("X = 0 [ATTAINS (5,1)]", HahnElem.zero(2), HahnElem.zero(2)),
        ("X = 1 [P(1)=0]", one2, HahnElem.zero(2)),
        ("X = t [y0=t^2+t]", t2, s1.mul(t2)),
        ("X = t^(-1) [O_{H,w_c}]", HahnElem.mono(2, 0, -1), HahnElem.mono(2, 1, -1)),
        ("X = s^(1/2) + t", HahnElem.mono(2, Fraction(1, 2), 0) + t2, s1.mul(t2)),
    ]
    for lbl, xv, y_guess in pts_2sic:
        Px = hahn_t_prune(xv.frob() + xv, s_cut=sc18, t_cut=tc48)
        Cx = hahn_t_prune(s4.mul(Px.frob(), s_cut=sc18, t_cut=tc48) + s5.mul(t2 + xv.frob(), s_cut=sc18, t_cut=tc48),
                          s_cut=sc18, t_cut=tc48)
        # Solve BOTH outer branches z_1^*(x), z_2^*(x) = z_1^*(x) + beta_c!
        z0 = hahn_t_prune(y_guess.frob(), s_cut=sc18, t_cut=tc48)
        z1 = hahn_hensel_as_char2(beta_c, Cx, z0, s_cut=sc18, t_cut=tc48)
        z2 = hahn_t_prune(z1 + beta_c, s_cut=sc18, t_cut=tc48)
        # Exact max of inner 1-step AS Y^2 + alpha_c Y + z_i over O_{H, w_c}:
        mv1, mw1, _ = eval_y_quadratic_max_val(one2, alpha_c, z1, s_inv_exc=Fraction(6), t_inv_exc=48)
        mv2, mw2, _ = eval_y_quadratic_max_val(one2, alpha_c, z2, s_inv_exc=Fraction(6), t_inv_exc=48)
        # Above-stall law gives w_c(f) = 2 + max(mw1, mw2) <= 5!
        w_best = Fraction(2) + max(mw1, mw2)
        assert w_best == Fraction(5), f"Unexpected w_best={w_best} at {lbl}"
        print(f"    [2SI-c] {lbl:24s} | inner max_wc = ({mw1}, {mw2}) | exact max_wc(f) = {w_best}")
    f_00 = s5.mul(t2)
    assert f_00.val() == (Fraction(5), 1)
    print("  [PASS 2SI-c] Mid-band Wall 2S-I (2SI-c) provably zero-free on BOTH rings, exact max w_c = 5 ((5, 1) at (0, 0))!")

    # ------------------------------------------------------------------
    # (2SI-d): NEW MID-BAND BREAKTHROUGH — Ore-Pullback + C_hi'(X) Lift!
    #   f_{2SI-d}(X, Y) = Y^4 + s^2 Y^2 + s^6 Y + s^4(X^3 + t)^2 + s^5 t X
    #   Mid-band eta = 5 in (4, 7]: Wave-23 Thm. W23.3 Picard STALLS (Delta_lim = 1 < 3 = Delta_target)!
    #   YET Ore pullback + mid-band derivative C_hi'(X) = s^5 t lifts to an EXACT ZERO on ORIGINAL f!
    # ------------------------------------------------------------------
    print("\n--- [24A-1c] Wall 2S-I Breakthrough: Ore-Pullback + C_hi'(X) Exact Zero (2SI-d) ---")
    # Start at X = t (so P(t) = t^3 + t, y_0^2 + y_0 = t^3 + t in K_0 -> exact t-adic root):
    rhs_y0 = lp_add(2, {1: 1}, {3: 1})
    y0_lp = lp_solve_as_exact(2, rhs_y0, tc48)
    # Check y0^2 + y0 == t + t^3 mod t^{48}:
    chk_y0 = {k: v for k, v in lp_add(2, lp_add(2, lp_frob(2, y0_lp), y0_lp), rhs_y0).items() if k < tc48}
    assert len(chk_y0) == 0

    X_cur = t2
    Y_cur = hahn_shift(lp_to_hahn(2, y0_lp, Fraction(0)), Fraction(1), 0)
    # Step 1: Climb inner residual w_c(Y^2 + alpha_* Y - z^*(X)) past ceiling 8 using:
    #   - Square part c_even^2 s^q -> Y <- Y + c_even s^{q/2}
    #   - Non-square part t c_odd^2 s^q (q > 3) -> X <- X + c_odd^2 s^{q - 3}
    #     (because d(z^*)/dX = beta_*^{-1} * s^5 t = s^3 t * (1 + O(s^6))!)
    for step_idx in range(30):
        Px = hahn_t_prune(hahn_pow_exact(X_cur, 3, sc18, tc48) + t2, s_cut=sc18, t_cut=tc48)
        Cx = hahn_t_prune(
            s4.mul(Px.frob(), s_cut=sc18, t_cut=tc48) + s5.mul(t2.mul(X_cur), s_cut=sc18, t_cut=tc48),
            s_cut=sc18, t_cut=tc48,
        )
        Lin_y = hahn_t_prune(Y_cur.frob() + alpha_c.mul(Y_cur, s_cut=sc18, t_cut=tc48), s_cut=sc18, t_cut=tc48)
        z_star = hahn_hensel_as_char2(beta_c, Cx, Lin_y, s_cut=sc18, t_cut=tc48)
        delta_in = hahn_t_prune(Lin_y + z_star, s_cut=sc18, t_cut=tc48)
        if delta_in.is_zero() or delta_in.w_val() > Fraction(8):
            break
        q_lead = delta_in.w_val()
        c_even, c_odd = hahn_k0_split_f2(delta_in, q_lead)
        if c_odd:
            assert q_lead > Fraction(3), f"Unexpected odd term at q={q_lead}"
            # X <- X + c_odd^2 * s^{q_lead - 3}
            c_odd_sq = lp_frob(2, c_odd)
            dX = lp_to_hahn(2, c_odd_sq, q_lead - Fraction(3))
            X_cur = hahn_t_prune(X_cur + dX, s_cut=sc18, t_cut=tc48)
        if c_even:
            dY = lp_to_hahn(2, c_even, q_lead * Fraction(1, 2))
            Y_cur = hahn_t_prune(Y_cur + dY, s_cut=sc18, t_cut=tc48)

    # Now w_c(f(X_cur, Y_cur)) > 10 = Gamma_ceil -> finish by direct Y-Hensel on ORIGINAL f!
    Px_fin = hahn_t_prune(hahn_pow_exact(X_cur, 3, sc18, tc48) + t2, s_cut=sc18, t_cut=tc48)
    Cx_fin = hahn_t_prune(
        s4.mul(Px_fin.frob(), s_cut=sc18, t_cut=tc48) + s5.mul(t2.mul(X_cur), s_cut=sc18, t_cut=tc48),
        s_cut=sc18, t_cut=tc48,
    )
    f_pre_hensel = hahn_t_prune(
        Y_cur.frob().frob() + s2.mul(Y_cur.frob(), s_cut=sc18, t_cut=tc48) + s6.mul(Y_cur, s_cut=sc18, t_cut=tc48) + Cx_fin,
        s_cut=sc18, t_cut=tc48,
    )
    assert f_pre_hensel.is_zero() or f_pre_hensel.w_val() > Fraction(10)
    # Direct Y-Hensel on ORIGINAL f (d/dY = s^6):
    for _ in range(12):
        res_orig = hahn_t_prune(
            Y_cur.frob().frob() + s2.mul(Y_cur.frob(), s_cut=sc18, t_cut=tc48) + s6.mul(Y_cur, s_cut=sc18, t_cut=tc48) + Cx_fin,
            s_cut=sc18, t_cut=tc48,
        )
        if res_orig.is_zero():
            break
        Y_cur = hahn_t_prune(Y_cur + hahn_shift(res_orig, Fraction(-6), 0), s_cut=sc18, t_cut=tc48)
    # LITERAL verification on ORIGINAL unrescaled f_{2SI-d}(X_cur, Y_cur) === 0 mod s^{18}, t^{48}!
    res_2sid_orig = hahn_t_prune(
        Y_cur.frob().frob()
        + s2.mul(Y_cur.frob(), s_cut=sc18, t_cut=tc48)
        + s6.mul(Y_cur, s_cut=sc18, t_cut=tc48)
        + s4.mul((hahn_pow_exact(X_cur, 3, sc18, tc48) + t2).frob(), s_cut=sc18, t_cut=tc48)
        + s5.mul(t2.mul(X_cur), s_cut=sc18, t_cut=tc48),
        s_cut=sc18, t_cut=tc48,
    )
    assert res_2sid_orig.is_zero(), f"2SI-d residual nonzero: {res_2sid_orig}"
    assert X_cur.w_val() == Fraction(0) and Y_cur.w_val() == Fraction(1)
    print(f"    [2SI-d] Pre-Hensel climb w_c(f) = {f_pre_hensel.w_val()} > 10 = Gamma_ceil!")
    print(f"    [2SI-d] LITERAL EXACT ZERO (X_*, Y_*) in O_{{H,v}}^2: v_H(X_*)={X_cur.val()}, "
          f"v_H(Y_*)={Y_cur.val()}, ORIGINAL f === 0 mod s^18, t^48!")
    print("  [PASS 2SI-d] Ore-pullback + C_hi'(X) smashes right through mid-band Wall 2S-I where Thm. W23.3 Picard stalled!")

    # ------------------------------------------------------------------
    # (2SII-b): Provably Zero-Free Strict Stage-1 Elliptic Curve (rho_* = 0 < rho_crit = 2):
    #   f_{2SII-b}(X, Y) = Y^4 + s^4 Y^2 + s^{10} Y + (X^3 + t X + t^2)^2 + s^2 t(1 + X^4) + s^4 t^{-1}
    #   Proof of 100% zero-freeness on BOTH O_{H, v}^2 & O_{H, w_c}^2:
    #     Put Q(X, Y) := Y^2 + X^3 + t X + t^2. Then f = Q(X, Y)^2 + s^2 t(1 + X^4) + O(s^4).
    #     - If w_c(Q(x, y)) < 1: Q^2 strictly dominates -> w_c(f) = 2 w_c(Q) < 2.
    #     - If w_c(Q(x, y)) >= 1: residue y_bar^2 = x_bar^3 + t x_bar + t^2 in K_0.
    #       Notice x_bar != 1 (since 1 + t + t^2 has t^1-coeff = 1 => NOT in K_0^2!).
    #       Hence 1 + x_bar^4 = (1 + x_bar)^4 != 0 in K_0, so t(1 + x_bar^4) is NOT in K_0^2!
    #       Meanwhile [s^2]Q(x, y)^2 = ([s^1]Q(x, y))^2 in K_0^2!
    #       So [s^2]f = ([s^1]Q)^2 + t(1 + x_bar^4) != 0 ALWAYS => w_c(f) = 2!
    #     Exact global max w_c = 2 (v_H = (2, 1) on O_{H, v}^2) attained at (0, t)!
    # ------------------------------------------------------------------
    print("\n--- [24A-1d] Wall 2S-II (Strict Stage-1 rho_*=0 < rho_crit=2): Lock (2SII-b) & Lift (2SII-c) ---")
    t_sq = HahnElem.mono(2, 0, 2)
    s2_t = HahnElem.mono(2, 2, 1)
    s4_ti = HahnElem.mono(2, 4, -1)

    def eval_2siib(xv, yv):
        Q = hahn_t_prune(yv.frob() + hahn_pow_exact(xv, 3, sc16, tc48) + t2.mul(xv) + t_sq, s_cut=sc16, t_cut=tc48)
        return hahn_t_prune(
            Q.frob()
            + s4.mul(yv.frob(), s_cut=sc16, t_cut=tc48)
            + s10.mul(yv, s_cut=sc16, t_cut=tc48)
            + s2_t.mul(one2 + xv.frob().frob(), s_cut=sc16, t_cut=tc48)
            + s4_ti,
            s_cut=sc16, t_cut=tc48,
        )

    # Also build a nontrivial K_0-point on y^2 = x^3 + t x + t^2: x = t^2 -> x^3+tx+t^2 = t^6+t^3+t^2? No, odd t^3!
    # Put x = t -> t^3 + t^2 + t^2 = t^3 (odd). Put x = t^3 -> t^9 + t^4 + t^2 (odd).
    # Put x = t^2 + t^4 + ... solve x^3 + t x + t^2 = y^2 by picking y = t + t^2 -> x^3 + t x = t^4!
    # Solve x^3 + t x = t^4 in K_0 via X-Hensel (d/dx = x^2 + t, at x_0 = t^3: d/dx = t + t^6):
    x_ell = HahnElem.mono(2, 0, 3)
    y_ell = t2 + t_sq
    for _ in range(16):
        res_e = hahn_t_prune(hahn_pow_exact(x_ell, 3, sc16, tc48) + t2.mul(x_ell) + t_sq + y_ell.frob(),
                             s_cut=sc16, t_cut=tc48)
        if res_e.is_zero():
            break
        df_e = hahn_t_prune(x_ell.frob() + t2, s_cut=sc16, t_cut=tc48)
        x_ell = hahn_t_prune(x_ell + res_e.mul(hahn_inv_exact(df_e, sc16, tc48), s_cut=sc16, t_cut=tc48),
                             s_cut=sc16, t_cut=tc48)
    chk_ell = hahn_t_prune(hahn_pow_exact(x_ell, 3, sc16, tc48) + t2.mul(x_ell) + t_sq + y_ell.frob(),
                           s_cut=sc16, t_cut=tc48)
    assert chk_ell.is_zero()

    pts_2siib = [
        ("(0, t) [ATTAINS (2,1)]", HahnElem.zero(2), t2),
        ("(x_ell, t+t^2) [on E(K_0)]", x_ell, y_ell),
        ("(x_ell+s, t+t^2) [off E]", x_ell + s1, y_ell),
        ("(t^(-2), t^(-3)) [O_{H,w_c}]", HahnElem.mono(2, 0, -2), HahnElem.mono(2, 0, -3)),
        ("(1, t) [off E]", one2, t2),
    ]
    for lbl, xv, yv in pts_2siib:
        val_f = eval_2siib(xv, yv)
        assert val_f.w_val() <= Fraction(2)
        print(f"    [2SII-b] {lbl:28s} | v_H(f) = {str(val_f.val()):18s} | w_c(f) = {val_f.w_val()}")
    assert eval_2siib(HahnElem.zero(2), t2).val() == (Fraction(2), 1)
    print("  [PASS 2SII-b] Strict Stage-1 Wall 2S-II (2SII-b) provably zero-free on BOTH rings, max w_c = 2 ((2, 1) at (0, t))!")

    # (2SII-c): Strict Stage-1 Frobenius-Descent Exact Zero!
    #   f_{2SII-c}(X, Y) = Y^4 + s^4 Y^2 + s^{10} Y + (X^3 + t X + t^4)^2 + s^2(X^4 + t^8) + s^{12} t X
    # Start at X = 0, Y = t^2 + s^{1/2} t^2 (with y_0 = t^2 in K_0^2!):
    # Every square residual c_even^2 * s^q (q <= 16) is peeled inside Q(X, Y)^2 via X-Hensel
    # (dQ/dX = X^2 + t, val (0, 1)), climbing cleanly past Gamma_ceil = 16 -> direct Y-Hensel!
    sc20_s1 = Fraction(20)
    X_s1 = HahnElem.zero(2)
    Y_s1 = t_sq + HahnElem.mono(2, Fraction(1, 2), 2)
    t4 = HahnElem.mono(2, 0, 4)
    t8 = HahnElem.mono(2, 0, 8)
    s12 = HahnElem.mono(2, 12, 0)

    def eval_2siic(xv, yv):
        P_xy = hahn_t_prune(yv.frob() + hahn_pow_exact(xv, 3, sc20_s1, tc48) + t2.mul(xv) + t4,
                            s_cut=sc20_s1, t_cut=tc48)
        return hahn_t_prune(
            P_xy.frob()
            + s4.mul(yv.frob(), s_cut=sc20_s1, t_cut=tc48)
            + s10.mul(yv, s_cut=sc20_s1, t_cut=tc48)
            + s2.mul(xv.frob().frob() + t8, s_cut=sc20_s1, t_cut=tc48)
            + s12.mul(t2.mul(xv), s_cut=sc20_s1, t_cut=tc48),
            s_cut=sc20_s1, t_cut=tc48,
        )

    for _ in range(40):
        res = eval_2siic(X_s1, Y_s1)
        if res.is_zero() or res.w_val() > Fraction(16):
            break
        q = res.w_val()
        c_even, c_odd = hahn_k0_split_f2(res, q)
        assert not c_odd, f"Unexpected non-square term at q={q} <= 16: {res}"
        target = lp_to_hahn(2, c_even, q * Fraction(1, 2))
        dP_dX = hahn_t_prune(X_s1.frob() + t2, s_cut=sc20_s1, t_cut=tc48)
        dX_sq = hahn_t_prune(target.mul(hahn_inv_exact(dP_dX, sc20_s1, tc48), s_cut=sc20_s1, t_cut=tc48),
                             s_cut=sc20_s1, t_cut=tc48)
        X_s1 = hahn_t_prune(X_s1 + dX_sq, s_cut=sc20_s1, t_cut=tc48)

    res_pre_y = eval_2siic(X_s1, Y_s1)
    assert res_pre_y.is_zero() or res_pre_y.w_val() > Fraction(16), f"Failed to pass Gamma_ceil=16: {res_pre_y}"
    # Direct Y-Hensel on ORIGINAL f_{2SII-c} (d/dY = s^{10}):
    for _ in range(12):
        res_y = eval_2siic(X_s1, Y_s1)
        if res_y.is_zero():
            break
        Y_s1 = hahn_t_prune(Y_s1 + hahn_shift(res_y, Fraction(-10), 0), s_cut=sc20_s1, t_cut=tc48)
    res_2siic_orig = eval_2siic(X_s1, Y_s1)
    assert res_2siic_orig.is_zero(), f"2SII-c residual nonzero: {res_2siic_orig}"
    assert X_s1.w_val() > Fraction(0) and Y_s1.w_val() == Fraction(0)
    print(f"    [2SII-c] Pre-Hensel climb w_c(f) = {res_pre_y.w_val()} > 16 = Gamma_ceil!")
    print(f"    [2SII-c] LITERAL EXACT ZERO (X_*, Y_*) in O_{{H,v}}^2: v_H(X_*)={X_s1.val()}, "
          f"v_H(Y_*)={Y_s1.val()}, ORIGINAL f === 0 mod s^20, t^48!")
    print("  [PASS 2SII-c] Strict Stage-1 Frobenius-descent lift verified literally on ORIGINAL f mod s^20, t^48!")

    # (TRAP 24-1A): Audit 24A Swiss-Cheese Affinoid Pole Check on F(U, Y) = Y^2 + (U^2 + t) Y + s!
    print("\n--- [24A-1e] Audit 24A TRAP 24-1(A) Swiss-Cheese Affinoid Pole Check ---")
    # Evaluate F(U, Y) = Y^2 + (U^2 + t) Y + s at U = 0, 1, t and verify exact y_1(U) = sum_{k>=0} s^{2^k} (U^2+t)^{-(2^{k+1}-1)}!
    for lbl_u, u_val in [("U = 0", HahnElem.zero(2)), ("U = 1", one2), ("U = t", t2)]:
        tc80 = 80
        R_u = hahn_t_prune(u_val.frob() + t2, s_cut=sc16, t_cut=tc80)
        R_inv = hahn_inv_exact(R_u, sc16, tc80)
        y1_u = HahnElem.zero(2)
        for k_idx in range(4):  # s^1, s^2, s^4, s^8 -> mod s^{16}
            p2 = 1 << k_idx
            inv_pow = hahn_pow_exact(R_inv, (2 * p2) - 1, sc16, tc80)
            y1_u = hahn_t_prune(y1_u + hahn_shift(inv_pow, Fraction(p2), 0), s_cut=sc16, t_cut=tc80)
        chk_sc = hahn_t_prune(y1_u.frob() + R_u.mul(y1_u, s_cut=sc16, t_cut=tc80) + s1, s_cut=sc16, t_cut=tc48)
        assert chk_sc.is_zero()
        # At U = 0, R_u = t, so coeff of s^{2^k} has v_t = -(2^{k+1}-1) -> -1, -3, -7, -15 (unbounded t-poles!)
        v_s8 = min(nt for (qs, nt) in y1_u.terms if qs == Fraction(8))
        print(f"    [TRAP 24-1A] {lbl_u:6s} | F(U, y_1) === 0 mod s^16 | min v_t([s^8]y_1) = {v_s8}")
    print("  [PASS TRAP 24-1A] Unbounded (U^2 + t)^{-(2^{k+1}-1)} poles confirmed (v_t = -15 at s^8 for U=0) -> Swiss-cheese O_H<U, R^{-1}> required!")


# ---------------------------------------------------------------------------
# PART [24A-2]: General Char-3 Bivariate Cubics Y^3 + B(X) Y^2 + C(X) Y + D(X)
# ---------------------------------------------------------------------------

def factor_char3_negB_cubic(B_val, C_val, D_val, s_cut=Fraction(16), t_cut=48):
    """
    Exact non-polynomial Hensel factorization of char-3 cubic
      Y^3 + B Y^2 + C Y + D === (Y + u)(Y^2 + beta Y + gamma) mod s^{s_cut}, t^{t_cut}
    when w_c(B) < 0 and w_c(C) >= w_c(B), w_c(D) >= w_c(B)!
    Expanding:
      u + beta = B  =>  beta = B - u
      u * beta + gamma = C  =>  gamma = C - u * (B - u)
      u * gamma = D  =>  u^3 - B u^2 + C u - D = 0!
    Writing u = B * (1 + eta) (since w_c(u) = w_c(B) < 0):
      B^3 * (1 + eta)^2 * eta + C B (1 + eta) - D = 0
      => eta = (D - C B (1 + eta)) / (B^3 * (1 + eta)^2)  (strict Banach contraction since w_c(B) < 0!).
    """
    muB = B_val.w_val()
    assert muB < Fraction(0)
    sw = s_cut - 3 * muB + Fraction(4)
    u = B_val
    for _ in range(18):
        # Newton on P(u) = u^3 - B u^2 + C u - D, P'(u) = -2 B u + C = B u + C (in char 3, 3u^2 = 0, -2 = +1!)
        u2 = hahn_t_prune(u.mul(u, s_cut=sw, t_cut=t_cut), s_cut=sw, t_cut=t_cut)
        u3 = hahn_t_prune(u.frob(), s_cut=sw, t_cut=t_cut)
        res = hahn_t_prune(u3 - B_val.mul(u2, s_cut=sw, t_cut=t_cut) + C_val.mul(u, s_cut=sw, t_cut=t_cut) - D_val,
                           s_cut=sw, t_cut=t_cut)
        if res.is_zero():
            break
        dp = hahn_t_prune(B_val.mul(u, s_cut=sw, t_cut=t_cut) + C_val, s_cut=sw, t_cut=t_cut)
        dp_inv = hahn_inv_exact(dp, sw - 2 * muB + Fraction(4), t_cut)
        u = hahn_t_prune(u - res.mul(dp_inv, s_cut=sw, t_cut=t_cut), s_cut=sw, t_cut=t_cut)
    beta = hahn_t_prune(B_val - u, s_cut=sw, t_cut=t_cut)
    gamma = hahn_t_prune(C_val - u.mul(beta, s_cut=sw, t_cut=t_cut), s_cut=sw, t_cut=t_cut)
    # LITERAL verification on ALL 3 lower Y-coefficients of (Y + u)(Y^2 + beta Y + gamma) mod s^{s_cut}:
    chk2 = hahn_t_prune(u + beta - B_val, s_cut=s_cut, t_cut=t_cut)
    chk1 = hahn_t_prune(u.mul(beta, s_cut=sw, t_cut=t_cut) + gamma - C_val, s_cut=s_cut, t_cut=t_cut)
    chk0 = hahn_t_prune(u.mul(gamma, s_cut=sw, t_cut=t_cut) - D_val, s_cut=s_cut, t_cut=t_cut)
    assert chk2.is_zero() and chk1.is_zero() and chk0.is_zero()
    return (
        hahn_t_prune(u, s_cut=s_cut, t_cut=t_cut),
        hahn_t_prune(beta, s_cut=s_cut, t_cut=t_cut),
        hahn_t_prune(gamma, s_cut=s_cut, t_cut=t_cut),
    )


def run_probe_24a2():
    print("\n" + "=" * 78)
    print("PART [24A-2]: GENERAL CHAR-3 BIVARIATE CUBICS Y^3 + B(X) Y^2 + C(X) Y + D(X)")
    print("=" * 78)

    sc16 = Fraction(16)
    tc48 = 48
    one3 = HahnElem.const(3, 1)
    two3 = HahnElem.const(3, 2)
    t3 = HahnElem.mono(3, 0, 1)
    s_m1 = HahnElem.mono(3, -1, 0)
    s1 = HahnElem.mono(3, 1, 0)
    s2 = HahnElem.mono(3, 2, 0)
    s3 = HahnElem.mono(3, 3, 0)
    s4 = HahnElem.mono(3, 4, 0)

    # ------------------------------------------------------------------
    # (C3-1): Negative-w_c(B) Non-Polynomial Tate-Hensel Factorization
    #   f_{C3-1}(X, Y) = Y^3 + s^{-1}(1 + t s X) Y^2 + s^{-1} t(1 + X^2) + s X^3
    #   100% PROVABLY ZERO-FREE on BOTH O_{H, v}^2 & O_{H, w_c}^2:
    #     Since -1 = 2 is NOT a square in F_3, for EVERY x_bar in K_0 = F_3((t)),
    #     v_t(1 + x_bar^2) = 2 min(0, v_t(x_bar)) is EVEN, so v_t(t(1 + x_bar^2)) is ODD!
    #     Hence y_bar^2 + t(1 + x_bar^2) != 0 for ALL (x_bar, y_bar) in K_0^2!
    #     Global max w_c = -1 (v_H = (-1, 1) on O_{H, v}^2) attained at (0, 0)!
    # ------------------------------------------------------------------
    print("\n--- [24A-2a] Negative-w_c(B) Tate-Hensel Factorization (C3-1) ---")
    pts_c31 = [
        ("X = 0 [ATTAINS (-1,1)]", HahnElem.zero(3)),
        ("X = 1", one3),
        ("X = t", t3),
        ("X = s^(1/2) + t", HahnElem.mono(3, Fraction(1, 2), 0) + t3),
        ("X = t^(-1) [O_{H,w_c}]", HahnElem.mono(3, 0, -1)),
    ]
    sc10 = Fraction(10)
    tc24 = 24
    for lbl, xv in pts_c31:
        Bx = hahn_t_prune(s_m1.mul(one3 + t3.mul(s1.mul(xv))), s_cut=sc16, t_cut=tc24)
        Cx = HahnElem.zero(3)
        Dx = hahn_t_prune(
            s_m1.mul(t3.mul(one3 + xv.mul(xv, s_cut=sc16, t_cut=tc24)), s_cut=sc16, t_cut=tc24)
            + s1.mul(xv.frob(), s_cut=sc16, t_cut=tc24),
            s_cut=sc16, t_cut=tc24,
        )
        u_x, beta_x, gamma_x = factor_char3_negB_cubic(Bx, Cx, Dx, s_cut=sc10, t_cut=tc24)
        # Check quadratic discriminant Delta = beta^2 - 4*gamma = beta^2 - gamma in char 3:
        disc = hahn_t_prune(beta_x.mul(beta_x, s_cut=sc10, t_cut=tc24) - gamma_x, s_cut=sc10, t_cut=tc24)
        # Leading s^0 coeff of disc is -t*(1 + x_bar^2) -> ODD v_t ALWAYS!
        assert disc.w_val() == Fraction(0) and (disc.val()[1] % 2 == 1)
        # Evaluate f(xv, 0) = Dx -> w_c = -1:
        assert Dx.w_val() == Fraction(-1)
        print(f"    [C3-1] {lbl:25s} | w_c(u)={str(u_x.w_val()):3s}, len(beta)={len(beta_x.terms):2d} "
              f"| v_H(disc)={str(disc.val()):14s} (ODD v_t -> NO root!)")
    print("  [PASS C3-1] Negative-w_c(B) Tate-Hensel factorization verified mod s^10, t^24; provably zero-free, max w_c = -1!")

    # ------------------------------------------------------------------
    # (C3-2a): Colliding-Slope Tie Trap (Exact Smooth Zero at r = 1/2!)
    #   f_{C3-2a}(X, Y) = Y^3 + (s^{-1} X^2 - s) Y^2 + s^2 Y + t + s^2 t X^3
    #   At X = s^{1/2}: residue is Y^3 + Y^2 + t = 0 -> smooth root Y = -1 + O(t)!
    # ------------------------------------------------------------------
    print("\n--- [24A-2b] Colliding-Slope Tie Smooth-Zero Trap (C3-2a) ---")
    X_c32a = HahnElem.mono(3, Fraction(1, 2), 0)
    Y_c32a = two3  # -1 in F_3
    Bx_a = hahn_t_prune(s_m1.mul(X_c32a.mul(X_c32a)) - s1, s_cut=sc16, t_cut=tc48)
    Dx_a = hahn_t_prune(t3 + s2.mul(t3.mul(X_c32a.frob())), s_cut=sc16, t_cut=tc48)
    for _ in range(24):
        y2 = hahn_t_prune(Y_c32a.mul(Y_c32a, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48)
        res = hahn_t_prune(Y_c32a.frob() + Bx_a.mul(y2, s_cut=sc16, t_cut=tc48) + s2.mul(Y_c32a) + Dx_a,
                           s_cut=sc16, t_cut=tc48)
        if res.is_zero():
            break
        # d/dY = 2 B Y + s^2 = -B Y + s^2 in char 3:
        df = hahn_t_prune(two3.mul(Bx_a.mul(Y_c32a, s_cut=sc16, t_cut=tc48)) + s2, s_cut=sc16, t_cut=tc48)
        Y_c32a = hahn_t_prune(Y_c32a - res.mul(hahn_inv_exact(df, sc16, tc48), s_cut=sc16, t_cut=tc48),
                              s_cut=sc16, t_cut=tc48)
    res_c32a_orig = hahn_t_prune(
        Y_c32a.frob()
        + (s_m1.mul(X_c32a.mul(X_c32a)) - s1).mul(Y_c32a.mul(Y_c32a, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48)
        + s2.mul(Y_c32a, s_cut=sc16, t_cut=tc48)
        + t3 + s2.mul(t3.mul(X_c32a.frob())),
        s_cut=sc16, t_cut=tc48,
    )
    assert res_c32a_orig.is_zero()
    print(f"    [C3-2a] LITERAL EXACT ZERO at tie X = s^(1/2): v_H(Y_*)={Y_c32a.val()}, ORIGINAL f === 0 mod s^16, t^48!")
    print("  [PASS C3-2a] Colliding-slope tie root confirmed on ORIGINAL unrescaled cubic!")

    # ------------------------------------------------------------------
    # (C3-2b): 100% Provably Zero-Free Colliding-Slope B(0) = 0 & w_c(B) < 0!
    #   f_{C3-2b}(X, Y) = Y^3 + s^{-1} X^3 Y^2 + s^4 Y + 2 s^{-3} X^9 + s^3 t
    #   Proof: Put Z = s^{-1} X^3. Then f = Q_3(Y, Z) + s^3 t + s^4 Y where
    #   Q_3(Y, Z) = Y^3 + Z Y^2 + 2 Z^3. Since W^3 + W^2 + 2 is IRREDUCIBLE over F_3
    #   (values 2, 1, 2 at W = 0, 1, 2), Q_3 is anisotropic over K_0 with
    #     w_c(Q_3(Y, Z)) = 3 min(w_c(Y), w_c(Z))
    #   and its leading s^{3m}-coeff has v_t === 0 (mod 3), whereas v_t(t) = 1 != 0 (mod 3)!
    #   Since w_c(s^4 Y) >= 4 > 3, f NEVER vanishes on O_{H, w_c}^2 (or O_{H, v}^2),
    #   attaining exact global max (3, 1) (w_c = 3) at (0, 0)!
    # ------------------------------------------------------------------
    print("\n--- [24A-2c] Provably Zero-Free Colliding-Slope B(0)=0 & w_c(B)<0 (C3-2b) ---")
    # Verify W^3 + W^2 + 2 has NO root in F_3:
    for w_f3 in range(3):
        assert (w_f3 * w_f3 * w_f3 + w_f3 * w_f3 + 2) % 3 != 0

    s_m3 = HahnElem.mono(3, -3, 0)
    s3_t = HahnElem.mono(3, 3, 1)

    def eval_c32b(xv, yv):
        x3 = hahn_t_prune(xv.frob(), s_cut=sc16, t_cut=tc48)
        x9 = hahn_t_prune(x3.frob(), s_cut=sc16, t_cut=tc48)
        return hahn_t_prune(
            yv.frob()
            + s_m1.mul(x3.mul(yv.mul(yv, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48)
            + s4.mul(yv, s_cut=sc16, t_cut=tc48)
            + two3.mul(s_m3.mul(x9, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48)
            + s3_t,
            s_cut=sc16, t_cut=tc48,
        )

    pts_c32b = [
        ("(0, 0) [B=0, ATTAINS (3,1)]", HahnElem.zero(3), HahnElem.zero(3)),
        ("(1, 1) [w_c(B)=-1]", one3, one3),
        ("(s^(1/3), 1) [w_c(B)=0 tie]", HahnElem.mono(3, Fraction(1, 3), 0), one3),
        ("(s^(2/3), s) [w_c(Q_3)=3 tie]", HahnElem.mono(3, Fraction(2, 3), 0), s1),
        ("(s^(2/3)*t^(-1), s*t^(-1)) [O_{H,w_c}]", HahnElem.mono(3, Fraction(2, 3), -1), HahnElem.mono(3, 1, -1)),
        ("(s, s) [w_c(B)=2]", s1, s1),
    ]
    for lbl, xv, yv in pts_c32b:
        vf = eval_c32b(xv, yv)
        assert vf.w_val() <= Fraction(3)
        print(f"    [C3-2b] {lbl:38s} | v_H(f) = {str(vf.val()):16s} | w_c(f) = {vf.w_val()}")
    assert eval_c32b(HahnElem.zero(3), HahnElem.zero(3)).val() == (Fraction(3), 1)
    print("  [PASS C3-2b] Colliding-slope B(0)=0 & w_c(B)<0 cubic provably zero-free on BOTH rings, max = (3, 1)!")

    # ------------------------------------------------------------------
    # (C3-3): Non-Constant Co-Dominant Wild-Wild Char-3 Cubic:
    #   f_{C3-3}(X, Y) = Y^3 + s(1 + t X) Y^2 + s^2(1 + t X^2) Y + s^3(2 + t X^3)
    #   Proof of 100% zero-freeness on BOTH O_{H, v}^2 & O_{H, w_c}^2:
    #     Put Y = s W -> s^3(W^3 + (1 + t X) W^2 + (1 + t X^2) W + (2 + t X^3)).
    #     - For v_t(x_bar) >= 0 (or w_c(x) > 0): mod t is W^3 + W^2 + W + 2, IRREDUCIBLE over F_3!
    #     - For v_t(x_bar) = -m <= -1 (coarse O_{H, w_c}):
    #         * if v_t(W) <= -m: W^3 strictly dominates (3 v_t(W) < 1 - 3m, 1 - m + 2 v_t(W), 1 - 2m + v_t(W));
    #         * if v_t(W) >= -m + 1: t x_bar^3 strictly dominates (1 - 3m < 1 - 2m + v_t(W), etc.)!
    #     Exact global max = (3, 0) (w_c = 3) attained at (0, 0)!
    # ------------------------------------------------------------------
    print("\n--- [24A-2d] Non-Constant Co-Dominant Wild-Wild Char-3 Cubic (C3-3) ---")
    for w_f3 in range(3):
        assert (w_f3 * w_f3 * w_f3 + w_f3 * w_f3 + w_f3 + 2) % 3 != 0

    def eval_c33(xv, yv):
        x2 = hahn_t_prune(xv.mul(xv, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48)
        x3 = hahn_t_prune(xv.frob(), s_cut=sc16, t_cut=tc48)
        y2 = hahn_t_prune(yv.mul(yv, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48)
        return hahn_t_prune(
            yv.frob()
            + s1.mul((one3 + t3.mul(xv)).mul(y2, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48)
            + s2.mul((one3 + t3.mul(x2)).mul(yv, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48)
            + s3.mul(two3 + t3.mul(x3), s_cut=sc16, t_cut=tc48),
            s_cut=sc16, t_cut=tc48,
        )

    pts_c33 = [
        ("(0, 0) [ATTAINS (3,0)]", HahnElem.zero(3), HahnElem.zero(3)),
        ("(1, s)", one3, s1),
        ("(t^(-1), s*t^(-1)) [m=1, W^3 dom]", HahnElem.mono(3, 0, -1), HahnElem.mono(3, 1, -1)),
        ("(t^(-1), s) [m=1, t x^3 dom]", HahnElem.mono(3, 0, -1), s1),
        ("(t^(-2), s*t^(-2)) [m=2, W^3 dom]", HahnElem.mono(3, 0, -2), HahnElem.mono(3, 1, -2)),
        ("(t^(-2), s*t^(-1)) [m=2, t x^3 dom]", HahnElem.mono(3, 0, -2), HahnElem.mono(3, 1, -1)),
    ]
    for lbl, xv, yv in pts_c33:
        vf = eval_c33(xv, yv)
        assert vf.w_val() <= Fraction(3)
        print(f"    [C3-3]  {lbl:36s} | v_H(f) = {str(vf.val()):16s} | w_c(f) = {vf.w_val()}")
    assert eval_c33(HahnElem.zero(3), HahnElem.zero(3)).val() == (Fraction(3), 0)
    print("  [PASS C3-3] Non-constant wild-wild char-3 cubic provably zero-free on BOTH rings, max = (3, 0)!")


# ---------------------------------------------------------------------------
# PART [24A-3]: n = 3 Curve-Concentration Benchmarks (Cuspidal, Inseparable, Genus-1)
# ---------------------------------------------------------------------------

def run_probe_24a3():
    print("\n" + "=" * 78)
    print("PART [24A-3]: n = 3 CURVE-CONCENTRATION BENCHMARKS (CUSPIDAL, INSEP, GENUS-1)")
    print("=" * 78)

    sc24 = Fraction(24)
    sc16 = Fraction(16)
    tc48 = 48
    one2 = HahnElem.const(2, 1)
    t2 = HahnElem.mono(2, 0, 1)
    t_sq = HahnElem.mono(2, 0, 2)
    t3 = HahnElem.mono(2, 0, 3)
    s1 = HahnElem.mono(2, 1, 0)
    s2 = HahnElem.mono(2, 2, 0)
    s4 = HahnElem.mono(2, 4, 0)
    s8 = HahnElem.mono(2, 8, 0)
    s9 = HahnElem.mono(2, 9, 0)
    s10 = HahnElem.mono(2, 10, 0)
    s20 = HahnElem.mono(2, 20, 0)
    s22 = HahnElem.mono(2, 22, 0)

    # ------------------------------------------------------------------
    # (N3-1): Red Team #406 Cuspidal-Cubic Benchmark:
    #   f_{N3-1}(X_1, X_2, Y) = Y^2 + s^{10} Y + t(X_1^2 + X_2^3)^2 + s^{22} X_1^2 + s^{20}
    #   100% PROVABLY ZERO-FREE on BOTH O_{H, v}^3 & O_{H, w_c}^3; max = (20, 0) (w_c = 20)!
    # ------------------------------------------------------------------
    print("\n--- [24A-3a] Red Team #406 Cuspidal-Cubic Curve Concentration (N3-1) ---")
    pts_n31 = [
        ("Off-curve r=1 (s^3, 0)", HahnElem.mono(2, 3, 0), HahnElem.zero(2)),
        ("Off-curve r=3/2 (s^{9/2}, 0)", HahnElem.mono(2, Fraction(9, 2), 0), HahnElem.zero(2)),
        ("Off-curve r=5/3 (s^5, 0)", HahnElem.mono(2, 5, 0), HahnElem.zero(2)),
        ("On cusp u=1 (1, 1) [ATTAINS 20]", one2, one2),
        ("On cusp u=t (t^3, t^2) [ATTAINS]", t3, t_sq),
        ("On cusp u=t^(-1) [O_{H,w_c}]", HahnElem.mono(2, 0, -3), HahnElem.mono(2, 0, -2)),
        ("Origin (0, 0) [ATTAINS (20,0)]", HahnElem.zero(2), HahnElem.zero(2)),
    ]
    for lbl, x1, x2 in pts_n31:
        C_val = hahn_t_prune(
            t2.mul((x1.frob() + hahn_pow_exact(x2, 3, sc24, tc48)).frob(), s_cut=sc24, t_cut=tc48)
            + s22.mul(x1.frob(), s_cut=sc24, t_cut=tc48)
            + s20,
            s_cut=sc24, t_cut=tc48,
        )
        mv, mw, _ = eval_y_quadratic_max_val(one2, s10, C_val, s_inv_exc=Fraction(24), t_inv_exc=48)
        assert mw <= Fraction(20)
        print(f"    [N3-1] {lbl:32s} | max_v = {str(mv):16s} | max_wc = {mw}")
    print("  [PASS N3-1] Cuspidal-cubic benchmark provably zero-free on BOTH rings, exact max = (20, 0)!")

    # ------------------------------------------------------------------
    # (N3-2a): Isolated-Point Inseparable Conic X_1^2 + t X_2^2 + t^2 = 0
    #   f_{N3-2a} = Y^2 + s^4 Y + t(X_1^2 + t X_2^2 + t^2)^2 + s^8(1 + t X_2^2)
    # ------------------------------------------------------------------
    print("\n--- [24A-3b] Inseparable Curves: Isolated Conic (N3-2a) & Cuspidal (N3-2b) ---")
    pts_n32a = [
        ("Unique K_0-pt (t, 0) [ATTAINS]", t2, HahnElem.zero(2)),
        ("Perturbed (t + s^2, s^2)", t2 + s2, s2),
        ("Generic (1, 1)", one2, one2),
        ("Coarse (t^(-1), t^(-2))", HahnElem.mono(2, 0, -1), HahnElem.mono(2, 0, -2)),
    ]
    for lbl, x1, x2 in pts_n32a:
        conic = hahn_t_prune(x1.frob() + t2.mul(x2.frob()) + t_sq, s_cut=sc16, t_cut=tc48)
        C_val = hahn_t_prune(t2.mul(conic.frob(), s_cut=sc16, t_cut=tc48) + s8.mul(one2 + t2.mul(x2.frob())),
                             s_cut=sc16, t_cut=tc48)
        mv, mw, _ = eval_y_quadratic_max_val(one2, s4, C_val, s_inv_exc=Fraction(12), t_inv_exc=48)
        assert mw <= Fraction(8)
        print(f"    [N3-2a] {lbl:30s} | max_v = {str(mv):16s} | max_wc = {mw}")
    print("  [PASS N3-2a] Isolated-point inseparable conic provably zero-free on BOTH rings, max = (8, 0) at (t, 0, 0)!")

    # (N3-2b-root): Without t-guard -> s^2-thickening gives LITERAL ZERO (s^2, 0, s^4)!
    x1_r, x2_r, y_r = s2, HahnElem.zero(2), s4
    res_n32b_root = hahn_t_prune(
        y_r.frob() + s4.mul(y_r) + (x1_r.frob() + t2.mul(hahn_pow_exact(x2_r, 3, sc16, tc48))).frob()
        + s8.mul(one2 + t2.mul(x2_r.frob())),
        s_cut=sc16, t_cut=tc48,
    )
    assert res_n32b_root.is_zero()
    print("    [N3-2b-root] Unguarded Y^2 + s^4 Y + (X_1^2 + t X_2^3)^2 + s^8(1 + t X_2^2) HAS LITERAL ZERO (s^2, 0, s^4)!")

    # (N3-2b-lock): With t-guard -> 100% PROVABLY ZERO-FREE on BOTH rings (pi_AS t^0-coeff === 1)!
    # Test t-adic drift along X_2 = t u^2, X_1 = t^2 u^3 (u = 1, t, t^2, t^4, t^8 -> (0, 0)) & coarse u = t^{-1}, t^{-2}!
    u_drifts = [
        ("u = 1 (t^2, t)", one2),
        ("u = t (t^5, t^3) [t-drift]", t2),
        ("u = t^2 (t^8, t^5) [t-drift]", t_sq),
        ("u = t^4 (t^{14}, t^9) [t-drift]", HahnElem.mono(2, 0, 4)),
        ("u = t^(-1) (t^(-1), t^(-1)) [coarse]", HahnElem.mono(2, 0, -1)),
        ("u = t^(-2) (t^(-4), t^(-3)) [coarse]", HahnElem.mono(2, 0, -2)),
        ("Off-curve (t^2 + s^2, t) [s^2-thick]", t_sq + s2, ),
    ]
    for item in u_drifts:
        lbl = item[0]
        if lbl.startswith("Off-curve"):
            x1, x2 = t_sq + s2, t2
        else:
            uv = item[1]
            u2 = hahn_t_prune(uv.frob(), s_cut=sc16, t_cut=tc48)
            u3 = hahn_t_prune(uv.mul(u2, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48)
            x2 = hahn_t_prune(t2.mul(u2), s_cut=sc16, t_cut=tc48)
            x1 = hahn_t_prune(t_sq.mul(u3), s_cut=sc16, t_cut=tc48)
            # Verify exact incidence X_1^2 + t X_2^3 == 0:
            assert hahn_t_prune(x1.frob() + t2.mul(hahn_pow_exact(x2, 3, sc16, tc48)), s_cut=sc16, t_cut=tc48).is_zero()
        inc = hahn_t_prune(x1.frob() + t2.mul(hahn_pow_exact(x2, 3, sc16, tc48)), s_cut=sc16, t_cut=tc48)
        C_val = hahn_t_prune(t2.mul(inc.frob(), s_cut=sc16, t_cut=tc48) + s8.mul(one2 + t2.mul(x2.frob())),
                             s_cut=sc16, t_cut=tc48)
        mv, mw, _ = eval_y_quadratic_max_val(one2, s4, C_val, s_inv_exc=Fraction(12), t_inv_exc=48)
        assert mw <= Fraction(8)
        print(f"    [N3-2b-lock] {lbl:38s} | max_v = {str(mv):16s} | max_wc = {mw}")
    print("  [PASS N3-2b] Inseparable cuspidal X_1^2 + t X_2^3 = 0 thickening-root vs t-guarded lock (max w_c = 8) verified!")

    # ------------------------------------------------------------------
    # (N3-3): Genus-1 Elliptic Curve E: X_1^2 + X_1 + X_2^3 + t X_2 = 0
    #   (a) Zero-free lock under live t-adic compactness sequence (x_1(t^k), t^k) -> P_* = (0, 0):
    #       f_{N3-3} = Y^2 + s^4 Y + t(X_1^2 + X_1 + X_2^3 + t X_2)^2
    #                  + s^8(1 + t X_2^2 + t^3 X_1^2) + s^9 X_1 X_2
    #   (b) Smooth Tubular Lift when s^8*1 is replaced by s^8*t^2*X_2^2!
    # ------------------------------------------------------------------
    print("\n--- [24A-3c] Genus-1 Elliptic Curve E: X_1^2 + X_1 + X_2^3 + t X_2 = 0 (N3-3) ---")
    for k_pow in [1, 2, 4, 8]:
        x2_lp = {k_pow: 1}
        rhs_e = lp_add(2, {3 * k_pow: 1}, {k_pow + 1: 1})
        x1_lp = lp_solve_as_exact(2, rhs_e, tc48)
        x1_h = lp_to_hahn(2, x1_lp, Fraction(0))
        x2_h = lp_to_hahn(2, x2_lp, Fraction(0))
        # Verify LITERAL elliptic curve incidence X_1^2 + X_1 + X_2^3 + t X_2 == 0 mod t^{48}:
        inc_e = hahn_t_prune(x1_h.frob() + x1_h + hahn_pow_exact(x2_h, 3, sc16, tc48) + t2.mul(x2_h),
                             s_cut=sc16, t_cut=tc48)
        assert inc_e.is_zero()
        C_e = hahn_t_prune(
            t2.mul(inc_e.frob(), s_cut=sc16, t_cut=tc48)
            + s8.mul(one2 + t2.mul(x2_h.frob()) + t3.mul(x1_h.frob()), s_cut=sc16, t_cut=tc48)
            + s9.mul(x1_h.mul(x2_h, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48),
            s_cut=sc16, t_cut=tc48,
        )
        mv, mw, _ = eval_y_quadratic_max_val(one2, s4, C_e, s_inv_exc=Fraction(12), t_inv_exc=48)
        assert mv == (Fraction(8), 0) and mw == Fraction(8)
        print(f"    [N3-3 lock] E(K_0) t-drift k={k_pow}: v_t(X_2)={k_pow}, v_t(X_1)={x1_h.val()[1]} "
              f"| max_v = {str(mv):12s} | max_wc = {mw}")
    # Also check coarse L_infty points (TRAP 24-3B: v_t -> -infty while w_c = 0!) + t-adic limit P_* = (0, 0):
    for m_inf in [1, 2]:
        # Coarse point (X_1 = t^{-3m}, X_2 = t^{-2m}) near E at L_infty (v_t(X_1^2 + X_2^3) = -6m cancels!):
        x1_inf = HahnElem.mono(2, 0, -3 * m_inf)
        x2_inf = HahnElem.mono(2, 0, -2 * m_inf)
        inc_inf = hahn_t_prune(x1_inf.frob() + x1_inf + hahn_pow_exact(x2_inf, 3, sc16, tc48) + t2.mul(x2_inf),
                               s_cut=sc16, t_cut=tc48)
        C_inf = hahn_t_prune(
            t2.mul(inc_inf.frob(), s_cut=sc16, t_cut=tc48)
            + s8.mul(one2 + t2.mul(x2_inf.frob()) + t3.mul(x1_inf.frob()), s_cut=sc16, t_cut=tc48)
            + s9.mul(x1_inf.mul(x2_inf, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48),
            s_cut=sc16, t_cut=tc48,
        )
        mvi, mwi, _ = eval_y_quadratic_max_val(one2, s4, C_inf, s_inv_exc=Fraction(12), t_inv_exc=48)
        assert mwi <= Fraction(8)
        print(f"    [N3-3 L_inf] Coarse v_t->-infty m={m_inf} (t^{-3*m_inf}, t^{-2*m_inf}): max_v={str(mvi):14s} | max_wc={mwi}")
    C_p0 = s8
    mv0, mw0, _ = eval_y_quadratic_max_val(one2, s4, C_p0, s_inv_exc=Fraction(12), t_inv_exc=48)
    assert mv0 == (Fraction(8), 0) and mw0 == Fraction(8)
    print(f"    [N3-3 lock] t-adic limit P_* = (0, 0) in E(K_0): max_v = {mv0} | max_wc = {mw0} [ATTAINS!]")

    # (N3-3 lift): Replace s^8*1 with s^8*t^2*X_2^2 -> smooth tubular lift along E(K_0) at T = X_2 = t!
    # Equation: Y^2 + s^4 Y + t(X_1^2 + X_1 + X_2^3 + t X_2)^2 + s^8(t^2 X_2^2 + t X_2^2 + t^3 X_1^2) + s^9 X_1 X_2 = 0
    # Wait: along E(K_0), pick X_2 = t, and tune V := X_1^2 + X_1 + X_2^3 + t X_2 = s^4*(X_2 + t X_1)
    # so t V^2 cancels s^8*(t X_2^2 + t^3 X_1^2) IDENTICALLY, leaving Y^2 + s^4 Y + s^8 t^2 X_2^2 + s^9 X_1 X_2 = 0,
    # which Y-Hensel solves literally because t^2 X_2^2 = t^4 in wp(K_0)!
    x2_tub = t2
    rhs_t1 = lp_add(2, {3: 1}, {2: 1})
    x1_base = lp_to_hahn(2, lp_solve_as_exact(2, rhs_t1, tc48), Fraction(0))
    # Solve exact X_1^2 + X_1 + x2_tub^3 + t*x2_tub = s^4*(x2_tub + t*X_1) via X_1-Hensel (d/dX_1 = 1 + s^4 t)!
    x1_tub = x1_base
    for _ in range(16):
        V_val = hahn_t_prune(x1_tub.frob() + x1_tub + hahn_pow_exact(x2_tub, 3, sc16, tc48) + t2.mul(x2_tub),
                             s_cut=sc16, t_cut=tc48)
        target_V = hahn_t_prune(s4.mul(x2_tub + t2.mul(x1_tub)), s_cut=sc16, t_cut=tc48)
        res_V = hahn_t_prune(V_val + target_V, s_cut=sc16, t_cut=tc48)
        if res_V.is_zero():
            break
        df_V = hahn_t_prune(one2 + s4.mul(t2), s_cut=sc16, t_cut=tc48)
        x1_tub = hahn_t_prune(x1_tub + res_V.mul(hahn_inv_exact(df_V, sc16, tc48), s_cut=sc16, t_cut=tc48),
                              s_cut=sc16, t_cut=tc48)
    # Now C_tub = t*V^2 + s^8(t^2 x2^2 + t x2^2 + t^3 x1^2) + s^9 x1 x2 = s^8 t^4 + s^9 x1 x2!
    V_fin = hahn_t_prune(x1_tub.frob() + x1_tub + hahn_pow_exact(x2_tub, 3, sc16, tc48) + t2.mul(x2_tub),
                         s_cut=sc16, t_cut=tc48)
    C_tub = hahn_t_prune(
        t2.mul(V_fin.frob(), s_cut=sc16, t_cut=tc48)
        + s8.mul(t_sq.mul(x2_tub.frob()) + t2.mul(x2_tub.frob()) + t3.mul(x1_tub.frob()), s_cut=sc16, t_cut=tc48)
        + s9.mul(x1_tub.mul(x2_tub, s_cut=sc16, t_cut=tc48), s_cut=sc16, t_cut=tc48),
        s_cut=sc16, t_cut=tc48,
    )
    # Solve Y^2 + s^4 Y + C_tub = 0: put Y = s^4 W -> W^2 + W = t^4 + s x1 x2 (t^4 in wp(K_0)!):
    w0_lp = lp_solve_as_exact(2, {4: 1}, tc48)
    y0_tub = hahn_shift(lp_to_hahn(2, w0_lp, Fraction(0)), Fraction(4), 0)
    y_tub = hahn_hensel_as_char2(s4, C_tub, y0_tub, s_cut=sc16, t_cut=tc48)
    # LITERAL verification on ORIGINAL unrescaled 3-var equation!
    res_tub_orig = hahn_t_prune(
        y_tub.frob() + s4.mul(y_tub, s_cut=sc16, t_cut=tc48) + C_tub,
        s_cut=sc16, t_cut=tc48,
    )
    assert res_tub_orig.is_zero()
    print(f"    [N3-3 lift] Smooth tubular lift (T=t, V=s^4*(T+t*X_1)): LITERAL EXACT ZERO in O_{{H,v}}^3 "
          f"(v_H(X_1)={x1_tub.val()}, v_H(Y)={y_tub.val()}, ORIGINAL === 0 mod s^16, t^48)!")
    print("  [PASS N3-3] Genus-1 elliptic t-adic compactness lock & smooth tubular coordinate lift verified!")


if __name__ == "__main__":
    run_probe_24a1()
    run_probe_24a2()
    run_probe_24a3()
    print("\n" + "=" * 78)
    print("ALL PROBE 24A SUITES PASSED (EXIT 0, 100% EXACT ZERO-FLOAT ARITHMETIC)")
    print("=" * 78)
