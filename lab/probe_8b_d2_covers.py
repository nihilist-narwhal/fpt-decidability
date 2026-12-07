#!/opt/homebrew/bin/python3
r"""
Probe 8B — d = 2 Mixed Subcase B1 WITH N = 1, 3 Simultaneous Artin-Schreier Covers (p = 2, 3)

Tests two-stage descent H_{sqrt(2)} -> L = H(x_1)^{h, v} -> H for genuine d = 2 Mixed-B1 surfaces
(rat.rk(Gamma_F / Gamma_H) = 1, non-Z-group Gamma_L = (Q (+) Z*sqrt(2)) x_{lex} Z, immediate
transcendental-modeled accumulating-support second coordinate z_2) WITH N = 3 simultaneous
Artin-Schreier covers + adversarial cross-resonance covers + Counterexample 7A-Aud pair:

  1. [8B-1] Characteristic p = 2, degree-3 fiber S_2: y^3 + x_1*y + z^2 + t*x_1*z = 1 + t*z^3 + x_1^2
     (2 ∤ 3 => 2 ∤ I_L(C_{eta_1}) automatically!):
     - Irrational base x_1 = s^{sqrt(2)}, immediate accumulating-support z_2 = sum_{k=1}^5 s^{1-2^{-k}}*t^k + s^{sqrt(2)+1/3}*t
       (v_c(z_2) = 1/2 in Q), exact Hensel lift y_2 in H_{sqrt(2)} mod s^4.
     - N = 3 simultaneous locked covers f_1, f_2, f_3 + adversarial resonance cover f_{res} = t*x_1^{-1} + t^2*z^{-1}
       + #71 Counterexample 7A-Aud pair (f_A = t^{-1}*x_1^{-1} + t*z^{-1}, f_B = x_1^{-1} + 1 + t*x_1*y).
     - Stage 1 (H_{sqrt(2)} -> L): replacing immediate z_2 by finite L-truncation z_L = s^{1/2}*t + s^{3/4}*t^2
       lifts y_L in L while keeping ALL 6 covers strictly outside wp(H_{sqrt(2)})!
     - Stage 2 (L -> H):
       * Demonstrates exact RESONANCE COLLAPSE at q = 1/2 (colliding with v_c(z) = 1/2): f_{res} collapses into wp(H)!
       * Across ALL 6/6 Pell convergents of sqrt(2) (7/5, 41/29, 239/169, 577/408, 99/70, 17/12):
         exact smooth H-points (s^q, y_q, z_L) lift in S_2(H) with ALL 6 covers simultaneously outside wp(H)!

  2. [8B-2] Characteristic p = 3, degree-2 fiber S_3: y^2 = 1 + x_1 + z^3 + t*x_1*z
     (3 ∤ 2 => 3 ∤ I_L(C_{eta_1}) automatically!):
     - Irrational base x_1 = s^{sqrt(2)}, immediate accumulating-support z_2 = sum_{k=1}^5 s^{1-3^{-k}}*t^k + s^{sqrt(2)+1/4}*t
       (v_c(z_2) = 2/3 in Q), exact Hensel lift y_2 in H_{sqrt(2)} mod s^4.
     - N = 3 simultaneous locked covers g_1, g_2, g_3 + adversarial resonance cover g_{res} = t*x_1^{-1} - t^2*z^{-1}.
     - Stage 1 (H_{sqrt(2)} -> L): z_L = s^{2/3}*t + s^{8/9}*t^2 lifts y_L in L keeping all 4 covers outside wp!
     - Stage 2 (L -> H): exact resonance collapse at q = 2/3 (g_{res} in wp(H)!), while ALL 6/6 Pell convergents
       of sqrt(2) lift to exact smooth H-points of S_3(H) with ALL 4 covers simultaneously outside wp(H)!

100% exact int / F_p / Fraction / Q23 / HahnElem / Hahn23Elem arithmetic (zero floats!).
Runs cleanly under /opt/homebrew/bin/python3 -W error.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_2c_hahn import HahnElem, hahn_in_wp
from probe_7b_d2_mixed import Q23, Q23_ZERO, SQRT2, Hahn23Elem, hahn23_in_wp


def inv_mono_times_1_plus_23(elem, s_cut_excess=Q23(3)):
    """Exact inverse of c*s^{q0}*t^{n0}*(1 + delta) in Hahn23Elem (v_s(delta) > 0) up to -q0 + s_cut_excess."""
    p = elem.p
    (q0, n0) = elem.val()
    c0 = elem.terms[(q0, n0)]
    inv_c0 = pow(c0, p - 2, p)
    lead_inv = Hahn23Elem.mono(p, -q0, -n0, inv_c0)
    unit = elem * lead_inv  # 1 + delta
    delta = unit - Hahn23Elem.mono(p, Q23_ZERO, 0, 1)
    assert delta.is_zero() or delta.w_val() > Q23_ZERO
    neg_d = -delta
    geom = Hahn23Elem.mono(p, Q23_ZERO, 0, 1)
    cur = Hahn23Elem.mono(p, Q23_ZERO, 0, 1)
    while not delta.is_zero():
        cur = cur.mul(neg_d, s_cut=s_cut_excess)
        if cur.is_zero():
            break
        geom = geom + cur
    return lead_inv * geom


def inv_mono_times_1_plus_h(elem, s_cut_excess=Fraction(3, 1)):
    """Exact inverse of c*s^{q0}*t^{n0}*(1 + delta) in HahnElem (v_s(delta) > 0) up to -q0 + s_cut_excess."""
    p = elem.p
    (q0, n0) = elem.val()
    c0 = elem.terms[(q0, n0)]
    inv_c0 = pow(c0, p - 2, p)
    lead_inv = HahnElem.mono(p, -q0, -n0, inv_c0)
    unit = elem * lead_inv
    delta = unit - HahnElem.mono(p, 0, 0, 1)
    assert delta.is_zero() or delta.w_val() > Fraction(0)
    neg_d = -delta
    geom = HahnElem.mono(p, 0, 0, 1)
    cur = HahnElem.mono(p, 0, 0, 1)
    while not delta.is_zero():
        cur = cur.mul(neg_d, s_cut=s_cut_excess)
        if cur.is_zero():
            break
        geom = geom + cur
    return lead_inv * geom


def lift_s2_y_23(x1, z, s_cut):
    """Exact Hensel lift of y = 1 + m_{v_c} solving y^3 + x_1*y + z^2 + t*x_1*z = 1 + t*z^3 + x_1^2 in char 2."""
    t2 = Hahn23Elem.mono(2, Q23_ZERO, 1, 1)
    one2 = Hahn23Elem.mono(2, Q23_ZERO, 0, 1)
    rhs_const = z.mul(z, s_cut=s_cut) + t2 * x1.mul(z, s_cut=s_cut) + one2 + t2 * z.mul(z.mul(z, s_cut=s_cut), s_cut=s_cut) + x1.mul(x1, s_cut=s_cut)
    y = one2
    for _ in range(30):
        y2 = y.mul(y, s_cut=s_cut)
        y3 = y2.mul(y, s_cut=s_cut)
        res = y3 + x1.mul(y, s_cut=s_cut) + rhs_const
        low = {k: v for k, v in res.terms.items() if k[0] < s_cut}
        if not low:
            break
        # partial_y = y^2 + x_1 === 1 (mod m_{v_c}) in char 2 => y <- y + low_res cancels lowest term!
        y = y + Hahn23Elem(2, low)
    final_res = y.mul(y.mul(y, s_cut=s_cut), s_cut=s_cut) + x1.mul(y, s_cut=s_cut) + rhs_const
    assert all(k[0] >= s_cut for k in final_res.terms), f"S2 lift failed: {final_res.val()}"
    return y


def lift_s2_y_h(x1, z, s_cut):
    """Exact Hensel lift of y = 1 + m_{v_c} on S_2 in HahnElem(2)."""
    t2 = HahnElem.mono(2, 0, 1, 1)
    one2 = HahnElem.mono(2, 0, 0, 1)
    rhs_const = z.mul(z, s_cut=s_cut) + t2 * x1.mul(z, s_cut=s_cut) + one2 + t2 * z.mul(z.mul(z, s_cut=s_cut), s_cut=s_cut) + x1.mul(x1, s_cut=s_cut)
    y = one2
    for _ in range(30):
        y2 = y.mul(y, s_cut=s_cut)
        y3 = y2.mul(y, s_cut=s_cut)
        res = y3 + x1.mul(y, s_cut=s_cut) + rhs_const
        low = {k: v for k, v in res.terms.items() if k[0] < s_cut}
        if not low:
            break
        y = y + HahnElem(2, low)
    final_res = y.mul(y.mul(y, s_cut=s_cut), s_cut=s_cut) + x1.mul(y, s_cut=s_cut) + rhs_const
    assert all(k[0] >= s_cut for k in final_res.terms), f"S2 H-lift failed: {final_res.val()}"
    return y


def lift_s3_y_23(x1, z, s_cut):
    """Exact Hensel lift of y = 1 + m_{v_c} solving y^2 = 1 + x_1 + z^3 + t*x_1*z in char 3."""
    t3 = Hahn23Elem.mono(3, Q23_ZERO, 1, 1)
    one3 = Hahn23Elem.mono(3, Q23_ZERO, 0, 1)
    target = one3 + x1 + z.frob() + t3 * x1.mul(z, s_cut=s_cut)
    y = one3
    for _ in range(35):
        err = y.mul(y, s_cut=s_cut) - target
        low = {k: v for k, v in err.terms.items() if k[0] < s_cut}
        if not low:
            break
        # In F_3: (1 + h)^2 = 1 - h + h^2 => y <- y + low_err cancels lowest term!
        y = y + Hahn23Elem(3, low)
    final_err = y.mul(y, s_cut=s_cut) - target
    assert all(k[0] >= s_cut for k in final_err.terms), f"S3 lift failed: {final_err.val()}"
    return y


def lift_s3_y_h(x1, z, s_cut):
    """Exact Hensel lift of y = 1 + m_{v_c} on S_3 in HahnElem(3)."""
    t3 = HahnElem.mono(3, 0, 1, 1)
    one3 = HahnElem.mono(3, 0, 0, 1)
    target = one3 + x1 + z.frob() + t3 * x1.mul(z, s_cut=s_cut)
    y = one3
    for _ in range(35):
        err = y.mul(y, s_cut=s_cut) - target
        low = {k: v for k, v in err.terms.items() if k[0] < s_cut}
        if not low:
            break
        y = y + HahnElem(3, low)
    final_err = y.mul(y, s_cut=s_cut) - target
    assert all(k[0] >= s_cut for k in final_err.terms), f"S3 H-lift failed: {final_err.val()}"
    return y


def main():
    print("=" * 94)
    print("PROBE 8B — d = 2 MIXED SUBCASE B1 WITH N = 1, 3 SIMULTANEOUS ARTIN-SCHREIER COVERS (p=2,3)")
    print("=" * 94)

    pell_list = [Fraction(7, 5), Fraction(41, 29), Fraction(239, 169), Fraction(577, 408), Fraction(99, 70), Fraction(17, 12)]

    # -----------------------------------------------------------------------
    # 1. [8B-1] Characteristic p = 2, S_2: y^3 + x_1*y + z^2 + t*x_1*z = 1 + t*z^3 + x_1^2 (2 ∤ I_L!)
    # -----------------------------------------------------------------------
    print("\n[8B-1] p = 2 Mixed-B1 Surface S_2: y^3 + x_1*y + z^2 + t*x_1*z = 1 + t*z^3 + x_1^2 (N = 3 + res + 7A-Aud):")

    def eval_s2_covers(x1, x1i, y, z, zi, t_el, ti_el, sinv_el, one_el, fn_in_wp):
        t2_el = t_el * t_el
        t3_el = t2_el * t_el
        f1 = t_el * x1i * y + t3_el * zi + t_el * sinv_el * z
        f2 = t_el * x1i * x1i + t_el * x1i * zi + t3_el * x1i * y
        f3 = t3_el * zi * zi + t_el * sinv_el * x1i + t_el * zi * y
        f_res = t_el * x1i + t2_el * zi
        # #71 Counterexample 7A-Aud simultaneous pair on S_2:
        f_A = ti_el * x1i + t_el * zi
        f_B = x1i + one_el + t_el * x1 * y
        return [fn_in_wp(f)[0] for f in (f1, f2, f3, f_res, f_A, f_B)]

    t2_23 = Hahn23Elem.mono(2, Q23_ZERO, 1, 1)
    ti2_23 = Hahn23Elem.mono(2, Q23_ZERO, -1, 1)
    sinv2_23 = Hahn23Elem.mono(2, Q23(-1), 0, 1)
    one2_23 = Hahn23Elem.mono(2, Q23_ZERO, 0, 1)
    x1_23 = Hahn23Elem.mono(2, SQRT2, 0, 1)
    x1i_23 = Hahn23Elem.mono(2, -SQRT2, 0, 1)

    # Full immediate accumulating-support z_2 in H_{sqrt(2)} (v_c = 1/2 in Q):
    z2_imm = sum((Hahn23Elem.mono(2, Q23(1 - Fraction(1, 2**k)), k, 1) for k in range(1, 6)), Hahn23Elem.zero(2))
    z2_imm = z2_imm + Hahn23Elem.mono(2, SQRT2 + Fraction(1, 3), 1, 1)
    z2i_imm = inv_mono_times_1_plus_23(z2_imm, Q23(4))
    y2_imm = lift_s2_y_23(x1_23, z2_imm, Q23(4))
    res_imm_p2 = eval_s2_covers(x1_23, x1i_23, y2_imm, z2_imm, z2i_imm, t2_23, ti2_23, sinv2_23, one2_23, hahn23_in_wp)
    assert res_imm_p2 == [False] * 6, f"Expected all 6 locked at immediate pt, got {res_imm_p2}"

    # Stage 1 (H_{sqrt(2)} -> L = H(x_1)^{h, v}): replace z2_imm by finite truncation z_L = s^{1/2}*t + s^{3/4}*t^2 in L!
    zL_23 = Hahn23Elem.mono(2, Q23(Fraction(1, 2)), 1, 1) + Hahn23Elem.mono(2, Q23(Fraction(3, 4)), 2, 1)
    zLi_23 = inv_mono_times_1_plus_23(zL_23, Q23(4))
    yL_23 = lift_s2_y_23(x1_23, zL_23, Q23(4))
    res_L_p2 = eval_s2_covers(x1_23, x1i_23, yL_23, zL_23, zLi_23, t2_23, ti2_23, sinv2_23, one2_23, hahn23_in_wp)
    assert res_L_p2 == [False] * 6, f"Stage 1 failed: {res_L_p2}"

    # Stage 2a: Exact resonance collapse in H at q = 1/2 (colliding with v_c(z) = 1/2)!
    t2_h = HahnElem.mono(2, 0, 1, 1)
    ti2_h = HahnElem.mono(2, 0, -1, 1)
    sinv2_h = HahnElem.mono(2, -1, 0, 1)
    one2_h = HahnElem.mono(2, 0, 0, 1)
    z_mono_h = HahnElem.mono(2, Fraction(1, 2), 1, 1)
    zi_mono_h = HahnElem.mono(2, Fraction(-1, 2), -1, 1)
    x_res_h = HahnElem.mono(2, Fraction(1, 2), 0, 1)
    xi_res_h = HahnElem.mono(2, Fraction(-1, 2), 0, 1)
    y_res_h = lift_s2_y_h(x_res_h, z_mono_h, Fraction(4, 1))
    res_bad_p2 = eval_s2_covers(x_res_h, xi_res_h, y_res_h, z_mono_h, zi_mono_h, t2_h, ti2_h, sinv2_h, one2_h, hahn_in_wp)
    assert res_bad_p2[3] is True  # f_res collapses identically to 0 in wp(H) at q = 1/2!

    # Stage 2b: Slide sqrt(2) -> q across ALL 6 Pell convergents in H with z_L = s^{1/2}*t + s^{3/4}*t^2!
    zL_h = HahnElem.mono(2, Fraction(1, 2), 1, 1) + HahnElem.mono(2, Fraction(3, 4), 2, 1)
    zLi_h = inv_mono_times_1_plus_h(zL_h, Fraction(4, 1))
    p2_ok = 0
    for qp in pell_list:
        xq = HahnElem.mono(2, qp, 0, 1)
        xqi = HahnElem.mono(2, -qp, 0, 1)
        yq = lift_s2_y_h(xq, zL_h, Fraction(4, 1))
        res_q = eval_s2_covers(xq, xqi, yq, zL_h, zLi_h, t2_h, ti2_h, sinv2_h, one2_h, hahn_in_wp)
        assert res_q == [False] * 6, f"Cover unlocked at Pell q={qp}: {res_q}"
        p2_ok += 1
    assert p2_ok == 6
    print("  * Stage 0 (H_{sqrt(2)}, immediate z_2 with accumulating support + s^(sqrt2+1/3)*t): ALL 6/6 covers locked!")
    print("  * Stage 1 (H_{sqrt(2)} -> non-Z-group L = H(s^sqrt2)^h, finite z_L): ALL 6/6 covers locked!")
    print(f"  * Stage 2a (Resonance q = 1/2 == v_c(z)): f_res COLLAPSES into wp(H) (in_wp = {res_bad_p2[3]})!")
    print(f"  * Stage 2b (L -> H across {p2_ok}/6 Pell convergents): ALL 6/6 smooth H-points keep ALL 6 covers (incl. 7A-Aud pair) locked!")

    # -----------------------------------------------------------------------
    # 2. [8B-2] Characteristic p = 3, S_3: y^2 = 1 + x_1 + z^3 + t*x_1*z (3 ∤ 2 => 3 ∤ I_L!)
    # -----------------------------------------------------------------------
    print("\n[8B-2] p = 3 Mixed-B1 Surface S_3: y^2 = 1 + x_1 + z^3 + t*x_1*z (N = 3 + res):")

    def eval_s3_covers(x1i, y, z, zi, t_el, sinv_el, fn_in_wp):
        t2_el = t_el * t_el
        g1 = t_el * x1i * y + t2_el * zi + t_el * sinv_el * z
        g2 = t2_el * x1i * x1i + t_el * x1i * zi + t2_el * x1i * y
        g3 = t_el * zi * zi + t2_el * sinv_el * x1i + t_el * zi * y
        g_res = t_el * x1i - t2_el * zi
        return [fn_in_wp(g)[0] for g in (g1, g2, g3, g_res)]

    t3_23 = Hahn23Elem.mono(3, Q23_ZERO, 1, 1)
    sinv3_23 = Hahn23Elem.mono(3, Q23(-1), 0, 1)
    x1_3_23 = Hahn23Elem.mono(3, SQRT2, 0, 1)
    x1i_3_23 = Hahn23Elem.mono(3, -SQRT2, 0, 1)

    z3_imm = sum((Hahn23Elem.mono(3, Q23(1 - Fraction(1, 3**k)), k, 1) for k in range(1, 6)), Hahn23Elem.zero(3))
    z3_imm = z3_imm + Hahn23Elem.mono(3, SQRT2 + Fraction(1, 4), 1, 1)
    z3i_imm = inv_mono_times_1_plus_23(z3_imm, Q23(4))
    y3_imm = lift_s3_y_23(x1_3_23, z3_imm, Q23(4))
    assert eval_s3_covers(x1i_3_23, y3_imm, z3_imm, z3i_imm, t3_23, sinv3_23, hahn23_in_wp) == [False] * 4

    # Stage 1 (H_{sqrt(2)} -> L): z_L = s^{2/3}*t + s^{8/9}*t^2 in L
    z3L_23 = Hahn23Elem.mono(3, Q23(Fraction(2, 3)), 1, 1) + Hahn23Elem.mono(3, Q23(Fraction(8, 9)), 2, 1)
    z3Li_23 = inv_mono_times_1_plus_23(z3L_23, Q23(4))
    y3L_23 = lift_s3_y_23(x1_3_23, z3L_23, Q23(4))
    assert eval_s3_covers(x1i_3_23, y3L_23, z3L_23, z3Li_23, t3_23, sinv3_23, hahn23_in_wp) == [False] * 4

    # Stage 2a: Exact resonance collapse at q = 2/3 (colliding with v_c(z) = 2/3)
    t3_h = HahnElem.mono(3, 0, 1, 1)
    sinv3_h = HahnElem.mono(3, -1, 0, 1)
    z3_mono = HahnElem.mono(3, Fraction(2, 3), 1, 1)
    z3i_mono = HahnElem.mono(3, Fraction(-2, 3), -1, 1)
    x3_bad = HahnElem.mono(3, Fraction(2, 3), 0, 1)
    x3i_bad = HahnElem.mono(3, Fraction(-2, 3), 0, 1)
    y3_bad = lift_s3_y_h(x3_bad, z3_mono, Fraction(4, 1))
    res_bad_p3 = eval_s3_covers(x3i_bad, y3_bad, z3_mono, z3i_mono, t3_h, sinv3_h, hahn_in_wp)
    assert res_bad_p3[3] is True

    # Stage 2b: Slide sqrt(2) -> q across ALL 6 Pell convergents in H!
    z3L_h = HahnElem.mono(3, Fraction(2, 3), 1, 1) + HahnElem.mono(3, Fraction(8, 9), 2, 1)
    z3Li_h = inv_mono_times_1_plus_h(z3L_h, Fraction(4, 1))
    p3_ok = 0
    for qp in pell_list:
        xq = HahnElem.mono(3, qp, 0, 1)
        xqi = HahnElem.mono(3, -qp, 0, 1)
        yq = lift_s3_y_h(xq, z3L_h, Fraction(4, 1))
        res_q = eval_s3_covers(xqi, yq, z3L_h, z3Li_h, t3_h, sinv3_h, hahn_in_wp)
        assert res_q == [False] * 4, f"p=3 cover unlocked at Pell q={qp}: {res_q}"
        p3_ok += 1
    assert p3_ok == 6
    print("  * Stage 0 (H_{sqrt(2)}, immediate z_2) & Stage 1 (L = H(s^sqrt2)^h, finite z_L): ALL 4/4 covers locked!")
    print(f"  * Stage 2a (Resonance q = 2/3 == v_c(z)): g_res COLLAPSES into wp(H) (in_wp = {res_bad_p3[3]})!")
    print(f"  * Stage 2b (L -> H across {p3_ok}/6 Pell convergents): ALL 6/6 smooth H-points keep ALL 4 covers locked!")

    print("\nPROBE 8B COMPLETE — ALL d=2 MIXED-B1 TWO-STAGE COVER DESCENT TESTS PASSED (p=2, 3).")


if __name__ == "__main__":
    main()
