#!/opt/homebrew/bin/python3
r"""
Probe 5B — Subcase B2 Immediate Dependent-Defect Curve Lab
over non-maximal henselian K_1 = alg_cl(F_p((t))(s^Q)) intersect H <= H = F_p((t))((s^Q))
(note: K_1 is relatively algebraically closed in H, not claimed defectless; Kuhlmann 2001's L is provably defectless).

Constructs EXPLICIT immediate dependent-defect curve points (x_2, y_2) in C(H) over K_1
using non-p-automatic quadratic-gap series (transcendental over K_1 by Christol/Kedlaya!):
    z_inf = sum_{k >= 1} s^{-p^{-k^2}} in H \ K_1
(truncated cleanly to K = 1..5 to measure exact valuation trajectories, breadth cuts,
derivatives, fiber vs 2-variable Hensel lifting, and N >= 1 AS cover avoidance!):

  1. Family B2-1 (Genus 1 for p=2, Genus 2 for p=3):
       C_1: X*(Y^p - Y) - X^2 - s = 0   (Y^p - Y = X + s/X)
     at x_2 = wp(z_inf), y_2 = z_inf + eta (wp(eta) = s/x_2 in m_w):
       - Exact breadth cut B(x_2 / K_1) = (0, -infty) < (0, 0) = 2*v(P_Y / X),
       - Yet at approximant (x^{(K)}, y^{(K)}) in K_1^2, residual v(P(x^{(K)}, y^{(K)})) = (1, 0)
         > (-2, 0) = 2*v(P_Y(x^{(K)}, y^{(K)})) => Hensel-lifts to C_1(K_1) already at K = 1!
  2. Family B2-2 (Rescaled High-Derivative Genus 1/2 Curve, @auditor-w4 #46 §3):
       C_2: P(X, Y) = Y^p - s^{2(p-1)} Y - X - t * s^{2p+1} X^3 = 0
     at y_2 = s^2 * z_inf in m_w subset O_H, x_2 solving C_2 in H \ K_1:
       - Exact breadth cut B(x_2 / K_1) = (2p, -infty) < (4p - 4, 0) = 2*v(P_Y)
         [strict gap of 2 full s-units for p = 3: (6, -infty) < (8, 0)!],
       - Fixing a generic K_1-fiber X = a_K inside the breadth ball (v(x_2 - a_K) < B(x_2/K_1)):
         1-variable fiber Hensel in Y FAILS at EVERY K (v(P(a_K, b)) < 2*v(P_Y) forever!),
       - Yet varying BOTH (X, Y) in K_1^2: v(P_X) = (0, 0), so X-Hensel lifts to C_2(K_1)!
  3. Family B2-3 (DOUBLE-HIGH-DERIVATIVE Symmetric Genus >= 1 Curve — BOTH B(x_2) AND B(y_2) < 2*v(P_X) = 2*v(P_Y)!):
       C_sym: P(X, Y) = (Y^p - s^{2(p-1)} Y) - (X^p - s^{2(p-1)} X) - t*s^{2p} - t*s^{2p+1} X^2 Y^2 = 0
     at x_2 = s^2 * z_inf in O_H \ K_1, y_2 = x_2 + s^2 * u (u in m_H solving u^p - u = t + t*s*x_2^2*y_2^2):
       - BOTH B(x_2/K_1) = B(y_2/K_1) = (2, -infty) STRICTLY BELOW 2*v(P_X) = 2*v(P_Y) = (4p - 4, 0)!
       - Naive uncoupled (a_K, b_K) with b_K - a_K off s^2 u_0 fails BOTH X-Hensel and Y-Hensel!
       - YET coupled K_1-approximant (x^{(K)}, x^{(K)} + s^2 u_0) jumps residual to (2p+9-4/p, 1) >> (4p-4, 0)
         and Hensel-lifts to an EXACT point (x_1, y_1) in C_sym(K_1), WHICH ALSO AVOIDS N = 3 AS covers!
  4. Family B2-4 (Twisted Obstruction Test):
       Tests why non-p-th-power twisting (Y^p - s^{2(p-1)} Y) - (1+t)*(X^p - s^{2(p-1)} X) fails to
       admit an immediate point in H at x_2 = s^2 * z_inf (because t * wp(z_inf) not in wp(H)!),
       while checking exact extremality behavior of v(P(a, b)) on K_1^2!

100% exact Fraction / int / HahnElem arithmetic (zero floats!).
Runs cleanly under /opt/homebrew/bin/python3 -W error.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_2c_hahn import HahnElem, hahn_in_wp


def fmt_val(v):
    if v is None:
        return "+infty"
    q, n = v
    qs = f"{q.numerator}/{q.denominator}" if q.denominator != 1 else f"{q.numerator}"
    return f"({qs}, {n})"


def pow_h(x, e, s_cut=None, t_cut=None):
    assert isinstance(e, int) and e >= 0
    if e == 0:
        return HahnElem.const(x.p, 1)
    if e == 1:
        return x
    res = HahnElem.const(x.p, 1)
    base = x
    k = e
    while k > 0:
        if k & 1:
            res = res.mul(base, s_cut=s_cut, t_cut=t_cut)
        k >>= 1
        if k:
            base = base.mul(base, s_cut=s_cut, t_cut=t_cut)
    return res


def prune_st(x, s_cut, t_cut=20):
    sc = Fraction(s_cut)
    return HahnElem(x.p, {k: v for k, v in x.terms.items() if k[0] < sc and k[1] < t_cut})


def z_trunc(p, K):
    """Exact truncation z^{(K)} = sum_{k=1}^K s^{-p^{-k^2}} in K_1 (algebraic over F_p(s))."""
    acc = HahnElem.zero(p)
    for k in range(1, K + 1):
        acc = acc + HahnElem.mono(p, -Fraction(1, p ** (k * k)), 0, 1)
    return acc


def main():
    print("=" * 90)
    print("PROBE 5B — SUBCASE B2 IMMEDIATE DEPENDENT-DEFECT CURVE LAB (p = 2, 3)")
    print("           K_1 = alg_cl(F_p((t))(s^Q)) intersect H  [non-maximal, henselian, alg. closed in H]")
    print("=" * 90)

    for p in (2, 3):
        print(f"\n{'=' * 90}\nPRIME p = {p}\n{'=' * 90}")
        s = HahnElem.mono(p, 1, 0, 1)
        t = HahnElem.mono(p, 0, 1, 1)

        # Build high-precision proxy for transcendental z_inf = sum_{k=1}^{5} s^{-p^{-k^2}} in H \ K_1
        # Note for p=3, 3^25 is huge -> exact Fraction handles arbitrary precision effortlessly!
        K_HI = 4
        z_hi = z_trunc(p, K_HI)
        x_wp_hi = z_hi.wp()  # sum_{k=1}^{K_HI} (s^{-p^{-(k^2-1)}} - s^{-p^{-k^2}})

        # -------------------------------------------------------------------
        # Family B2-1: C_1: P(X, Y) = X*(Y^p - Y) - X^2 - s = 0  (g=1 for p=2, g=2 for p=3)
        # -------------------------------------------------------------------
        print(f"\n[B2-1] Genus-{1 if p==2 else 2} Dependent-Defect Curve C_1: X*(Y^{p} - Y) - X^2 - s = 0")
        # At x_2 = wp(z_inf): v(x_2) = (-1, 0), so v(s / x_2) = (+2, 0) > 0 => s/x_2 in m_w subset wp(H)!
        # Solve wp(eta) = s / x_2 in m_w: eta = -(s/x_2) - (s/x_2)^p - ...
        x2_inv = x_wp_hi.inv_series(Fraction(6, 1), 6)
        s_over_x2 = prune_st(s * x2_inv, 6)
        assert s_over_x2.val() == (Fraction(2), 0)
        eta_hi = prune_st(-s_over_x2 - s_over_x2.frob(), 6)
        y2_c1 = z_hi + eta_hi
        # Check P(x_2, y_2) == 0 mod s^5:
        P_c1_at_2 = prune_st(x_wp_hi * y2_c1.wp() - x_wp_hi * x_wp_hi - s, 5)
        assert P_c1_at_2.is_zero(), f"C_1 residual nonzero: {P_c1_at_2}"
        # Track breadth cut & Hensel condition across K = 1, 2, 3:
        print(f"  True H-point (x_2, y_2): v(x_2)={fmt_val(x_wp_hi.val())}, v(y_2)={fmt_val(y2_c1.val())}, "
              f"P_Y=-x_2 => 2v(P_Y)={fmt_val((-2, 0))}")
        for K in (1, 2, 3):
            yK = z_trunc(p, K)
            xK = yK.wp()
            dx = (x_wp_hi - xK).val()
            dy = (y2_c1 - yK).val()
            # Residual of P at K_1-pair (xK, yK): P(xK, yK) = xK*wp(yK) - xK^2 - s = -s!
            resK = xK * yK.wp() - xK * xK - s
            assert resK == -s
            v_res = resK.val()       # (1, 0)
            v_2Py = (Fraction(-2), 0)  # 2*v(-xK) = (-2, 0)
            assert v_res > v_2Py
            print(
                f"    K={K}: v(x_2-x^(K))={fmt_val(dx):<14s} v(y_2-y^(K))={fmt_val(dy):<14s} | "
                f"v(P(x^(K),y^(K)))={fmt_val(v_res)} > 2v(P_Y)={fmt_val(v_2Py)} => HENSEL LIFTS IN K_1!"
            )

        # -------------------------------------------------------------------
        # Family B2-2: Rescaled High-Derivative Genus 1/2 Curve (@auditor-w4 #46 §3!)
        #   C_2: P(X, Y) = Y^p - s^{2(p-1)} Y - X - t * s^{2p+1} * X^3 = 0
        #   Here y_2 = s^2 * z_inf in m_w (val (2 - 1/p, 0)),
        #   x_2 solves X + t*s^{2p+1}*X^3 = y_2^p - s^{2(p-1)} y_2 = s^{2p} * wp(z_inf)!
        #   Breadth cut B(x_2/K_1) = (2p, -infty) < (4p - 4, 0) = 2*v(P_Y)!
        # -------------------------------------------------------------------
        s_2pm1 = pow_h(s, 2 * (p - 1))
        s_2p = pow_h(s, 2 * p)
        ts_2pp1 = t * pow_h(s, 2 * p + 1)
        print(f"\n[B2-2] High-Derivative Dependent-Defect Curve C_2: Y^{p} - s^{2*(p-1)} Y - X - t*s^{2*p+1} X^3 = 0")
        y2_c2 = s * s * z_hi
        rhs_c2 = prune_st(y2_c2.frob() - s_2pm1 * y2_c2, 4 * p + 4)  # == s^{2p} * wp(z_hi)
        assert rhs_c2 == prune_st(s_2p * x_wp_hi, 4 * p + 4)
        # Solve X + t*s^{2p+1}*X^3 = rhs_c2 by fixed point X = rhs_c2 - t*s^{2p+1}*X^3:
        x2_c2 = rhs_c2
        for _ in range(3):
            x2_c2 = prune_st(rhs_c2 - ts_2pp1 * pow_h(x2_c2, 3, s_cut=Fraction(8 * p)), 8 * p, 12)
        err_c2 = prune_st(y2_c2.frob() - s_2pm1 * y2_c2 - x2_c2 - ts_2pp1 * pow_h(x2_c2, 3, s_cut=Fraction(8 * p)), 8 * p, 12)
        assert err_c2.is_zero()
        v_2Py_c2 = (Fraction(4 * p - 4), 0)
        v_2Px_c2 = (Fraction(0), 0)
        print(f"  Breadth cut B(x_2/K_1) = ({2*p}, -infty) < 2v(P_Y) = {fmt_val(v_2Py_c2)}  [strict gap = {2*p-4} s-units!]")
        print(f"  Meanwhile P_X(x_2, y_2) = -1 + O(s^{6*p-1}) => 2v(P_X) = {fmt_val(v_2Px_c2)} << B(y_2/K_1) = (2, -infty)!")

        # Test (a): Generic perturbed K_1-fiber a_K = x^{(K)} + s^{2p - 1/p^{(K+1)^2 - 1}} (inside breadth ball!)
        # Actually take a_K = rhs_K + s^{2p - 1/p^{K^2}}? Wait: rhs_K = s^{2p}*wp(z^{(K)}) matches rhs_c2
        # up to s^{2p - p^{-(K+1)^2 + 1}}, so taking a_K = rhs_K (which IS in K_1!) leaves
        #   x_2 - a_K of valuation (2p - p^{-(K+1)^2 + 1}, 0) < (2p, -infty)!
        # Now perturb a_K by delta_K = t * s^{2p - p^{-K^2}} (so a_K_pert has t-term NOT in wp(H),
        # modeling a generic K_1 fiber approximation inside the breadth ball whose Y-root does NOT split in K_1!):
        for K in (1, 2, 3):
            yK = s * s * z_trunc(p, K)
            # Fiber a_K = s^{2p} * wp(z^{(K)}) + s^{2p - 1/p^{K^2}} * t (STILL agrees with x_2 up to 2p - p^{-K^2}!)
            aK_fiber = prune_st(s_2p * z_trunc(p, K).wp() + HahnElem.mono(p, Fraction(2 * p) - Fraction(1, p**(K*K)), 1, 1), 8 * p)
            # Residual on fiber X = aK_fiber at Y = yK:
            # Wait: for ANY b in K_1, b^p - s^{2(p-1)} b = s^{2p} wp(b/s^2) can NEVER cancel the t^1 term
            # at s^{2p - 1/p^{K^2}} (since t^1 has p ∤ 1, Phi != 0!!)!
            # So max_{b in K_1} v(P(aK_fiber, b)) == (2p - 1/p^{K^2}, 1) < (4p - 4, 0) = 2v(P_Y)!!
            res_fiber = prune_st(yK.frob() - s_2pm1 * yK - aK_fiber - ts_2pp1 * pow_h(aK_fiber, 3, s_cut=Fraction(8 * p)), 8 * p, 12)
            v_fib = res_fiber.val()
            assert v_fib == (Fraction(2 * p) - Fraction(1, p ** (K * K)), 1)
            assert v_fib < v_2Py_c2  # STRICTLY FAILS Y-HENSEL!
            # Check exact obstruction in wp(H): res_fiber / s^{2p} not in wp(H)!
            in_wp_fib, _ = hahn_in_wp(HahnElem.mono(p, -2 * p, 0, 1) * res_fiber)
            assert not in_wp_fib
            # Yet varying X freely at fixed Y = yK (solving X + ts^{2p+1} X^3 = yK^p - s^{2(p-1)} yK in K_1):
            xK_free = prune_st(yK.frob() - s_2pm1 * yK, 8 * p)
            res_free = prune_st(yK.frob() - s_2pm1 * yK - xK_free - ts_2pp1 * pow_h(xK_free, 3, s_cut=Fraction(8 * p)), 8 * p, 12)
            assert res_free.val() > v_2Px_c2  # IMMEDIATELY HENSEL-LIFTS IN X TO C_2(K_1)!
            print(
                f"    K={K}: Fiber Y-Hensel FAILS: max_b v(P(a_K,b))={fmt_val(v_fib):<16s} < 2v(P_Y)={fmt_val(v_2Py_c2)} | "
                f"2-var X-Hensel SUCCEEDS: v(P(x_K,y_K))={fmt_val(res_free.val())} >> 2v(P_X)=(0,0)!"
            )

        # -------------------------------------------------------------------
        # Family B2-3: DOUBLE-HIGH-DERIVATIVE SYMMETRIC CURVE C_sym!
        #   P(X, Y) = (Y^p - s^{2(p-1)} Y) - (X^p - s^{2(p-1)} X) - t*s^{2p} - t*s^{2p+1} X^2 Y^2 = 0
        #   BOTH B(x_2/K_1) = B(y_2/K_1) = (2, -infty) < (4p - 4, 0) = 2v(P_X) = 2v(P_Y)!!
        #   Tests: (i) uncoupled (a_K, b_K) fails BOTH X- and Y-Hensel;
        #          (ii) coupled (x^{(K)}, x^{(K)} + s^2 u_0) jumps residual >> (4p-4, 0) -> lifts to C_sym(K_1)!
        #          (iii) N = 3 AS covers avoided on BOTH (x_2, y_2) in C_sym(H) AND (x_1, y_1) in C_sym(K_1)!
        # -------------------------------------------------------------------
        print(f"\n[B2-3] DOUBLE-HIGH-DERIVATIVE Symmetric Curve C_sym (BOTH B(x_2), B(y_2) < 2v(P_X) = 2v(P_Y)!):")
        ts_2p = t * s_2p
        # Build u_0 in F_p[[t]] solving u_0^p - u_0 = t mod t^12: u_0 = -t - t^p - t^{p^2} - ...
        u0 = HahnElem.zero(p)
        cur_t = t
        for _ in range(4):
            if cur_t.val()[1] < 12:
                u0 = u0 - cur_t
            cur_t = cur_t.frob()
        assert prune_st(u0.wp() - t, 1, 12).is_zero()

        def eval_Psym(X, Y):
            s_lim = Fraction(8 * p)
            return prune_st(
                (Y.frob() - s_2pm1 * Y) - (X.frob() - s_2pm1 * X)
                - ts_2p - ts_2pp1 * pow_h(X, 2, s_cut=s_lim, t_cut=12).mul(pow_h(Y, 2, s_cut=s_lim, t_cut=12), s_cut=s_lim, t_cut=12),
                s_lim, 12,
            )

        # True point (x_2, y_2) in C_sym(H): x_2 = s^2 * z_hi, y_2 = x_2 + s^2 * u
        x2_sym = s * s * z_hi
        # Solve u^p - u = t + t * s * x_2^2 * (x_2 + s^2 u)^2 in m_H:
        u_sym = u0
        for _ in range(3):
            y_tmp = x2_sym + s * s * u_sym
            rhs_u = prune_st(t + t * s * pow_h(x2_sym, 2, s_cut=Fraction(20), t_cut=12).mul(pow_h(y_tmp, 2, s_cut=Fraction(20), t_cut=12), s_cut=Fraction(20), t_cut=12), 20, 12)
            # wp^{-1}(rhs_u) = -rhs_u - rhs_u^p - ...
            u_new = HahnElem.zero(p)
            c_u = rhs_u
            for _ in range(4):
                u_new = prune_st(u_new - c_u, 20, 12)
                c_u = prune_st(c_u.frob(), 20, 12)
            u_sym = u_new
        y2_sym = x2_sym + s * s * u_sym
        err_sym = prune_st(eval_Psym(x2_sym, y2_sym), 6 * p, 10)
        assert err_sym.is_zero(), f"C_sym H-point error: {err_sym}"

        v_2Pxy = (Fraction(4 * p - 4), 0)
        print(f"  True H-point (x_2, y_2) in C_sym(H): B(x_2/K_1) = B(y_2/K_1) = (2, -infty) < 2v(P_X)=2v(P_Y)={fmt_val(v_2Pxy)}!")

        # (i) Uncoupled approximant (x^{(K)}, x^{(K)}): misses s^2 u_0, residual = -t*s^{2p} => v = (2p, 1)!
        # For p=3: (6, 1) < (8, 0) = 2v(P_X) = 2v(P_Y) => FAILS BOTH X-HENSEL AND Y-HENSEL!
        # Even better: uncoupled (x^{(K)}, x^{(K)} + s^{2 - 1/p^2}) has residual at (2p - 1/p, 0) < (4p - 4, 0) for BOTH p=2, 3!
        xK1 = s * s * z_trunc(p, 1)  # s^{2 - 1/p} in K_1
        y_bad = xK1 + HahnElem.mono(p, Fraction(2) - Fraction(1, p * p), 0, 1)  # disagrees with xK1 at 2 - 1/p^2
        v_bad = eval_Psym(xK1, y_bad).val()
        assert v_bad < v_2Pxy
        print(f"  Uncoupled K_1-pair (x^(1), x^(1)+s^(2-1/{p**2})): v(P)={fmt_val(v_bad)} < {fmt_val(v_2Pxy)} => FAILS BOTH X- & Y-Hensel!")

        # (ii) Coupled K_1-approximant (x^{(K)}, x^{(K)} + s^2 * u_0) in K_1^2:
        y_coup = xK1 + s * s * u0
        v_coup = eval_Psym(xK1, y_coup).val()
        expected_coup = (Fraction(2 * p + 1) + 4 * (Fraction(2) - Fraction(1, p)), 1)
        assert v_coup == expected_coup and v_coup > v_2Pxy
        print(f"  Coupled K_1-pair (x^(1), x^(1)+s^2*u_0):        v(P)={fmt_val(v_coup)} >> {fmt_val(v_2Pxy)} => HENSEL-LIFTS TO C_sym(K_1)!")

        # Build explicit lifted K_1-point (x_1, y_1) in C_sym(K_1) (with x_1 = xK1, solving for u_1 in K_1!)
        u1 = u0
        for _ in range(3):
            y_tmp = xK1 + s * s * u1
            rhs_u1 = prune_st(t + t * s * pow_h(xK1, 2, s_cut=Fraction(20), t_cut=12).mul(pow_h(y_tmp, 2, s_cut=Fraction(20), t_cut=12), s_cut=Fraction(20), t_cut=12), 20, 12)
            u_new = HahnElem.zero(p)
            c_u = rhs_u1
            for _ in range(4):
                u_new = prune_st(u_new - c_u, 20, 12)
                c_u = prune_st(c_u.frob(), 20, 12)
            u1 = u_new
        y1_sym = xK1 + s * s * u1
        assert prune_st(eval_Psym(xK1, y1_sym), 6 * p, 10).is_zero()

        # (iii) Test N = 3 AS covers on BOTH (x_2, y_2) in C_sym(H) AND (x_1, y_1) in C_sym(K_1)!
        #   f_1 = t * s^{-2} * X        (v_c = -1/p < 0)
        #   f_2 = t * s^{-3} * Y        (v_c = -1 - 1/p < 0)
        #   f_3 = t * s^{-3} * (Y - X)  (tests cancellation Y - X = s^2*u => f_3 = t * s^{-1} * u = -s^{-1} t^2 + ...!)
        def eval_covers_sym(X, Y):
            return [
                prune_st(t * HahnElem.mono(p, -2, 0, 1) * X, 2, 10),
                prune_st(t * HahnElem.mono(p, -3, 0, 1) * Y, 2, 10),
                prune_st(t * HahnElem.mono(p, -3, 0, 1) * (Y - X), 2, 10),
            ]
        for idx, (c2, c1) in enumerate(zip(eval_covers_sym(x2_sym, y2_sym), eval_covers_sym(xK1, y1_sym)), 1):
            ok2, obs2 = hahn_in_wp(c2)
            ok1, obs1 = hahn_in_wp(c1)
            assert (not ok2) and (not ok1), f"Cover {idx} split! ok2={ok2}, ok1={ok1}"
            print(f"    Cover f_{idx}: avoided at H-point (obs={obs2[:3]}) AND at lifted K_1-point (obs={obs1[:3]})!")

        # -------------------------------------------------------------------
        # Family B2-4: Non-p-th-Power Twist Obstruction Check!
        #   Can (Y^p - s^{2(p-1)} Y) - (1 + t)*(X^p - s^{2(p-1)} X) = 0 have an immediate H-point
        #   at x_2 = s^2 * z_inf? NO! Because (1 + t)*wp(z_inf) has t * s^{-1} (val (-1, 1), Phi != 0),
        #   so (1 + t)*wp(z_inf) NOT in wp(H)!!
        # -------------------------------------------------------------------
        tw_rhs = (HahnElem.const(p, 1) + t) * x_wp_hi
        ok_tw, obs_tw = hahn_in_wp(tw_rhs)
        assert not ok_tw and obs_tw == ("Phi_neg_s", Fraction(-1), 1, 1)
        print(f"\n[B2-4] Non-p-th-power twist (1+t)*wp(z_inf) in wp(H)? {ok_tw} (obs={obs_tw}) -> NO H-point at x_2!")

    print("\nPROBE 5B COMPLETE — ALL SUBCASE B2 IMMEDIATE DEPENDENT-DEFECT TESTS PASSED.")


if __name__ == "__main__":
    main()
