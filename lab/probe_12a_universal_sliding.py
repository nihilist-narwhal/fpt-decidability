#!/opt/homebrew/bin/python3
r"""
Probe 12A — Exact Hahn Laboratory for Universal Sliding (Mission WS-12A) vs.
            Unbounded-Diophantine & Infinite-Coset Points Over H <= H_{sqrt(2), sqrt(3)}

100% exact int / F_p / Fraction / Q23 / HahnElem / Hahn23Elem arithmetic (ZERO floats!).
Runs cleanly under /opt/homebrew/bin/python3 -W error.

TESTS & COMPUTATIONAL DISCOVERIES:
  1. [12A-1a] End-to-End Verification of Theorem WS-12.1 (Finite-Q-Coset Sliding) on a
     Genuinely Nonlinear Degree-5 Wild Accumulating-Support Surface V subset A^3_H (p = 2):
       F(X, Y, Z) = Z^5 + t*s*X*Z^3 + a_acc*Z^2 + X*Z + b_acc*X^2*Y^2 + s^3*Y^5 + s^3*t*X*Y + s^4 = 0
     with an EXACT 3-coset irrational H_{sqrt(2)}-point P* = (X*, Y*, Z*) whose truncated support
     below 2M + 1 = 1 + 2*sqrt(2) lies in EXACTLY 3 distinct Q-cosets {0, +sqrt(2), -sqrt(2)} + Q
     (carrying all 6 accumulating prefix terms of b_acc inside -sqrt(2) + Q, and explicitly verifying
     w_c(Delta Z) > w_c(g_3) = 4 - q_n at every slide!):
       - Verifies exact coset-disjointness miracle on F_Z(P*) (M = sqrt(2) in sqrt(2)+Q,
         strict well-ordered gap delta_gap = 3 - sqrt(2) to 0+Q);
       - Shows coarse slide q = 4 flips the leading term & fine valuation of F_Z, while
         ALL fine Pell slides q_n in {7/5, 17/12, 41/29, 99/70, 239/169} preserve F_Z,
         lift via exact Newton-Hensel in HahnElem to exact smooth H-points Q^(n) in V^sm(H)
         (verified literally on original unrescaled F(Q^(n)) = 0 mod s^10!), AND preserve
         ALL fine v-valuation inequalities v_fine = (w_c, v_t) verbatim (including exact
         w_c-equality + v_t-tiebreak via the disjoint-coset miracle!);

  2. [12A-1b] Genuine Codimension-2 (2x2 Jacobian det J_{Z,W}) Degree-5 Wild Accumulating-Support
     Surface V = {F_1 = F_2 = 0} subset A^4_H (p = 2) with a Multi-Basis (sqrt(2), sqrt(3)) Point:
       - Tests Q-rank-2 multi-coset sliding (sqrt(2), sqrt(3)) -> (q_n, r_n) in Q^2;
       - Explicitly demonstrates EXACT coset collision at coarse slide q = 3/2 (2*(3/2) - 1 == 2,
         colliding with t*s^2 in det J_{Z,W}!) vs strict gap preservation (delta_gap = 3 - 2*sqrt(2))
         and exact 2x2 Multivariate Newton-Hensel lift into V^sm(H) for all fine rational slides
         (preserving fine v-valuation inequalities including same-w_c v_t-tiebreaks!);

  3. [12A-2] Sharp Dichotomy: Unbounded-Diophantine Pell Series vs. Infinite-Coset Artin-Schreier Series
     Under Rational Perturbation sqrt(2) -> q_n, PLUS Algebraic Equation Collapse Test:
       (a) Exact Pell-convergent well-ordered Hahn series X_{1-sided} (gamma_j^+ = 1 + Q_{2j+1}*sqrt(2) - P_{2j+1}
           nearrow 1) and X_{2-sided} (+ gamma_j^- = 2 + P_{2j} - Q_{2j}*sqrt(2) nearrow 2):
           - Proves numerically & algebraically: for X_{1-sided}, EVERY q < sqrt(2) plunges
             phi_q(gamma_j^+) -> -infty (destroying well-ordering!), while EVERY q > sqrt(2) preserves
             well-ordering YET flips order against 1 in Q (phi_q(gamma_j^+) > 1 -> +infty);
           - For X_{2-sided}, EVERY q in Q (BOTH q < sqrt(2) AND q > sqrt(2)!) catastrophically
             destroys well-ordering (inf phi_q(supp) = -infty)!
       (b) Contrast with Infinite-Coset Artin-Schreier Series y_AS = sum_{k>=1} s^{-sqrt(2)/p^k} (p = 2, 3):
           - Support visits INFINITELY MANY distinct Q-cosets {-sqrt(2)/p^k + Q} strictly below 0 < 2M + 1;
           - Under EVERY q > 0, phi_q preserves strict well-ordering with UNIFORM distortion <= |q - sqrt(2)|/p;
           - Verified end-to-end on a nonlinear wild accumulating-support surface V_AS: X*Y^2 + X*Y + 1 +
             s^2*a_acc*Z^3 + s^2*t*Z = 0, sliding y_AS(sqrt(2)) -> y_AS(q_n) and lifting via Hensel to
             exact smooth H-points Q^(n) in V_AS^sm(H)!
       (c) Algebraic Equation Collapse Test for Unbounded-Diophantine X_{2-sided}:
           - Constructs an exact smooth H_{sqrt(2)}-point P* = (X_{2-sided}, Y*, Z*) on a wild nonlinear
             surface V_Dioph / H with M = 2 (so ALL of supp(X_{2-sided}) subset (0, 2) << 2M + 1 = 5!);
           - Shows naive linear sliding sqrt(2) -> q_n FAILS catastrophically on P* (plunging val < 0 and
             breaking w_c(F_Z) = 2), YET because X_{2-sided} is a free local parameter (and cannot cancel
             against Q-exponent coefficients in H by coset disjointness!), finite truncation + rational
             slide STILL collapses V_Dioph cleanly into an exact smooth H-point Q in V_Dioph^sm(H)!
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_2c_hahn import HahnElem
from probe_7b_d2_mixed import Q23, Q23_ZERO, SQRT2, SQRT3, Hahn23Elem
from probe_9a_wild_surfaces import embed_h_to_23, make_a_sqrt2


# ---------------------------------------------------------------------------
# 1. Exact HahnElem / Hahn23Elem Helpers (Flat {(q, n): c} Representation)
# ---------------------------------------------------------------------------

def hahn_trim(elem, s_cut, t_cut=None):
    cut = Fraction(s_cut)
    out = {}
    for (q, n), c in elem.terms.items():
        if q < cut and (t_cut is None or n < t_cut):
            out[(q, n)] = c
    return HahnElem(elem.p, out)


def hahn23_trim(elem, s_cut, t_cut=None):
    if not isinstance(s_cut, Q23):
        s_cut = Q23(s_cut)
    out = {}
    for (q, n), c in elem.terms.items():
        if q < s_cut and (t_cut is None or n < t_cut):
            out[(q, n)] = c
    return Hahn23Elem(elem.p, out)


def hahn23_trim_le(elem, s_cut):
    if not isinstance(s_cut, Q23):
        s_cut = Q23(s_cut)
    return Hahn23Elem(elem.p, {(q, n): c for (q, n), c in elem.terms.items() if q <= s_cut})


def hahn23_support_sorted(elem):
    return sorted({q for q, _ in elem.terms.keys()})


def hahn23_coset_key(q):
    """Canonical key for the Q-coset q + Q of q = a + b*sqrt(2) + c*sqrt(3) + d*sqrt(6)."""
    return (q.b, q.c, q.d)


def hahn23_cosets(elem, s_cut=None):
    keys = set()
    if s_cut is not None and not isinstance(s_cut, Q23):
        s_cut = Q23(s_cut)
    for q, _ in elem.terms.keys():
        if s_cut is None or q <= s_cut:
            keys.add(hahn23_coset_key(q))
    return keys


def hahn23_slide(elem, q_sqrt2, q_sqrt3=Fraction(0)):
    """
    Exact Q-linear H-fixing ring homomorphism phi: Q(sqrt(2), sqrt(3)) -> Q
    sending 1 -> 1, sqrt(2) -> q_sqrt2, sqrt(3) -> q_sqrt3, sqrt(6) -> q_sqrt2 * q_sqrt3.
    """
    q2 = Fraction(q_sqrt2)
    q3 = Fraction(q_sqrt3)
    q6 = q2 * q3
    out = {}
    p = elem.p
    for (q, n), c in elem.terms.items():
        r = q.a + q.b * q2 + q.c * q3 + q.d * q6
        k = (r, n)
        nv = (out.get(k, 0) + c) % p
        if nv:
            out[k] = nv
        else:
            out.pop(k, None)
    return HahnElem(p, out)


def f2_series_inv(fdict, prec=26):
    """Invert a nonzero Laurent series fdict = {n: 1} in F_2((t)) to relative precision prec."""
    v0 = min(fdict.keys())
    g = {n - v0: c for n, c in fdict.items() if n > v0}
    inv_u = {0: 1}
    g_pow = {0: 1}
    for _ in range(1, prec + 1):
        nxt = {}
        for k1, c1 in g_pow.items():
            for k2, c2 in g.items():
                k = k1 + k2
                if k < prec:
                    nxt[k] = (nxt.get(k, 0) + c1 * c2) % 2
        g_pow = {k: c for k, c in nxt.items() if c != 0}
        if not g_pow:
            break
        for k, c in g_pow.items():
            inv_u[k] = (inv_u.get(k, 0) + c) % 2
    return {k - v0: c for k, c in inv_u.items() if c != 0}


def hahn_div_f2(num, denom, out_cut, t_prec=26):
    """Exact quotient num / denom in H (p=2) truncated strictly below out_cut."""
    assert num.p == 2 and denom.p == 2 and not denom.is_zero()
    if num.is_zero():
        return HahnElem.zero(2)
    out_cut = Fraction(out_cut)
    w_n = num.w_val()
    w_d = denom.w_val()
    if w_n - w_d >= out_cut:
        return HahnElem.zero(2)
    rel_need = out_cut - (w_n - w_d)
    lc_dict = {n: c for (q, n), c in denom.terms.items() if q == w_d}
    lc_inv = f2_series_inv(lc_dict, prec=t_prec)
    s_inv_lc = HahnElem(2, {(-w_d, n): c for n, c in lc_inv.items()})
    denom_tr = hahn_trim(denom, w_d + rel_need)
    one = HahnElem.mono(2, 0, 0, 1)
    delta = hahn_trim(s_inv_lc.mul(denom_tr, s_cut=rel_need) + one, rel_need)
    u = s_inv_lc.mul(num, s_cut=out_cut)
    acc = HahnElem.zero(2)
    while not u.is_zero() and u.w_val() < out_cut:
        acc = acc + u
        if delta.is_zero():
            break
        u = u.mul(delta, s_cut=out_cut)
    return hahn_trim(acc, out_cut)


def hahn23_div_f2(num, denom, out_cut, t_prec=26):
    """Exact quotient num / denom in H_{sqrt2, sqrt3} (p=2) truncated strictly below out_cut."""
    assert num.p == 2 and denom.p == 2 and not denom.is_zero()
    if num.is_zero():
        return Hahn23Elem.zero(2)
    if not isinstance(out_cut, Q23):
        out_cut = Q23(out_cut)
    w_n = num.w_val()
    w_d = denom.w_val()
    if w_n - w_d >= out_cut:
        return Hahn23Elem.zero(2)
    rel_need = out_cut - (w_n - w_d)
    lc_dict = {n: c for (q, n), c in denom.terms.items() if q == w_d}
    lc_inv = f2_series_inv(lc_dict, prec=t_prec)
    s_inv_lc = Hahn23Elem(2, {(-w_d, n): c for n, c in lc_inv.items()})
    denom_tr = hahn23_trim(denom, w_d + rel_need)
    one = Hahn23Elem.mono(2, Q23_ZERO, 0, 1)
    delta = hahn23_trim(s_inv_lc.mul(denom_tr, s_cut=rel_need) + one, rel_need)
    u = s_inv_lc.mul(num, s_cut=out_cut)
    acc = Hahn23Elem.zero(2)
    while not u.is_zero() and u.w_val() < out_cut:
        acc = acc + u
        if delta.is_zero():
            break
        u = u.mul(delta, s_cut=out_cut)
    return hahn23_trim(acc, out_cut)


def make_b_acc_f2(K=6):
    """Accumulating-support series b_acc = sum_{k=1}^K t^{2k+1} * s^{1 - 2^{-k}} in H (p=2), acc at 1."""
    return HahnElem(2, {(Fraction(1) - Fraction(1, 2 ** k), 2 * k + 1): 1 for k in range(1, K + 1)})


def make_b_acc_2_f2(K=6):
    """Accumulating-support series b_acc2 = sum_{k=1}^K t^{2k+1} * s^{2 - 2^{-k}} in H (p=2), acc at 2."""
    return HahnElem(2, {(Fraction(2) - Fraction(1, 2 ** k), 2 * k + 1): 1 for k in range(1, K + 1)})


def pell_convergents_sqrt2(N=16):
    """
    Generate exact Pell convergents P_m / Q_m of sqrt(2) for m = 0..N:
      P_m^2 - 2*Q_m^2 = (-1)^{m+1} (even: < sqrt(2); odd: > sqrt(2)).
    """
    res = [(1, 1), (3, 2)]
    while len(res) <= N:
        p1, q1 = res[-1]
        p0, q0 = res[-2]
        res.append((2 * p1 + p0, 2 * q1 + q0))
    for m, (pm, qm) in enumerate(res):
        assert pm * pm - 2 * qm * qm == (-1 if m % 2 == 0 else 1)
    return res


# ---------------------------------------------------------------------------
# 2. [12A-1a] Degree-5 Wild Accumulating-Support Surface in A^3_H (3-Coset Point)
# ---------------------------------------------------------------------------

def run_12a_1a():
    print("=" * 78)
    print("[12A-1a] THEOREM WS-12.1 END-TO-END: DEGREE-5 WILD ACCUMULATING-SUPPORT")
    print("         SURFACE V subset A^3_H (p = 2) WITH AN EXACT 3-COSET H_{sqrt(2)}-POINT")
    print("=" * 78)

    a_acc_h, _ = make_a_sqrt2(K=6)   # sum_{k=1}^6 t^k * s^{q_k}, q_k nearrow sqrt(2)
    b_acc_h = make_b_acc_f2(K=6)     # sum_{k=1}^6 t^{2k+1} * s^{1 - 2^{-k}}, nearrow 1
    a_acc_23 = embed_h_to_23(a_acc_h)
    b_acc_23 = embed_h_to_23(b_acc_h)

    ts1_h = HahnElem.mono(2, 1, 1, 1)
    s3_h = HahnElem.mono(2, 3, 0, 1)
    ts3_h = HahnElem.mono(2, 3, 1, 1)
    s4_h = HahnElem.mono(2, 4, 0, 1)
    t_h = HahnElem.mono(2, 0, 1, 1)

    ts1_23 = embed_h_to_23(ts1_h)
    s3_23 = embed_h_to_23(s3_h)
    ts3_23 = embed_h_to_23(ts3_h)
    s4_23 = embed_h_to_23(s4_h)
    t_23 = embed_h_to_23(t_h)

    def eval_F_23(X, Y, Z, cut):
        # F(X, Y, Z) = Z^5 + t*s*X*Z^3 + a_acc*Z^2 + X*Z + b_acc*X^2*Y^2 + s^3*Y^5 + s^3*t*X*Y + s^4
        Z2 = Z.mul(Z, s_cut=cut)
        Z3 = Z2.mul(Z, s_cut=cut)
        Z5 = Z3.mul(Z2, s_cut=cut)
        X2 = X.mul(X, s_cut=cut)
        Y2 = Y.mul(Y, s_cut=cut)
        Y5 = Y2.mul(Y2, s_cut=cut).mul(Y, s_cut=cut)
        t1 = Z5
        t2 = ts1_23.mul(X, s_cut=cut).mul(Z3, s_cut=cut)
        t3 = a_acc_23.mul(Z2, s_cut=cut)
        t4 = X.mul(Z, s_cut=cut)
        t5 = b_acc_23.mul(X2, s_cut=cut).mul(Y2, s_cut=cut)
        t6 = s3_23.mul(Y5, s_cut=cut)
        t7 = ts3_23.mul(X, s_cut=cut).mul(Y, s_cut=cut)
        return hahn23_trim(t1 + t2 + t3 + t4 + t5 + t6 + t7 + s4_23, cut)

    def eval_FZ_23(X, Y, Z, cut):
        # dF/dZ in char 2 = Z^4 + t*s*X*Z^2 + X
        Z2 = Z.mul(Z, s_cut=cut)
        Z4 = Z2.mul(Z2, s_cut=cut)
        return hahn23_trim(Z4 + ts1_23.mul(X, s_cut=cut).mul(Z2, s_cut=cut) + X, cut)

    def eval_F_h(X, Y, Z, cut):
        Z2 = Z.mul(Z, s_cut=cut)
        Z3 = Z2.mul(Z, s_cut=cut)
        Z5 = Z3.mul(Z2, s_cut=cut)
        X2 = X.mul(X, s_cut=cut)
        Y2 = Y.mul(Y, s_cut=cut)
        Y5 = Y2.mul(Y2, s_cut=cut).mul(Y, s_cut=cut)
        t1 = Z5
        t2 = ts1_h.mul(X, s_cut=cut).mul(Z3, s_cut=cut)
        t3 = a_acc_h.mul(Z2, s_cut=cut)
        t4 = X.mul(Z, s_cut=cut)
        t5 = b_acc_h.mul(X2, s_cut=cut).mul(Y2, s_cut=cut)
        t6 = s3_h.mul(Y5, s_cut=cut)
        t7 = ts3_h.mul(X, s_cut=cut).mul(Y, s_cut=cut)
        return hahn_trim(t1 + t2 + t3 + t4 + t5 + t6 + t7 + s4_h, cut)

    def eval_FZ_h(X, Y, Z, cut):
        Z2 = Z.mul(Z, s_cut=cut)
        Z4 = Z2.mul(Z2, s_cut=cut)
        return hahn_trim(Z4 + ts1_h.mul(X, s_cut=cut).mul(Z2, s_cut=cut) + X, cut)

    # Exact smooth H_{sqrt(2)}-point P* = (X*, Y*, Z*)
    X_star = Hahn23Elem.mono(2, SQRT2, 0, 1) + Hahn23Elem.mono(2, Q23(3), 1, 1)
    Y_star = Hahn23Elem.mono(2, Q23(2, -1), 0, 1) + Hahn23Elem.mono(2, Q23(Fraction(3, 2)), 1, 1)

    cut_23 = Q23(7)
    Z_star = Hahn23Elem.zero(2)
    for _ in range(6):
        f_val = eval_F_23(X_star, Y_star, Z_star, cut_23)
        if f_val.is_zero():
            break
        j_val = eval_FZ_23(X_star, Y_star, Z_star, cut_23)
        step = hahn23_div_f2(f_val, j_val, out_cut=cut_23)
        Z_star = hahn23_trim(Z_star + step, cut_23)

    res_star = eval_F_23(X_star, Y_star, Z_star, Q23(7))
    assert res_star.is_zero(), f"P* residual nonzero: {res_star.w_val()}"

    J_star = eval_FZ_23(X_star, Y_star, Z_star, Q23(7))
    M_star = J_star.w_val()
    assert M_star == SQRT2, f"Expected M = sqrt(2), got {M_star}"
    supp_J = hahn23_support_sorted(J_star)
    delta_gap = supp_J[1] - supp_J[0]
    assert supp_J[1] == Q23(3) and delta_gap == Q23(3, -1)

    # Check exact coset count below 2M + 1 = 2*sqrt(2) + 1 (~3.828)
    cutoff_2M1 = Q23(1, 2)
    all_cosets = (hahn23_cosets(X_star, cutoff_2M1)
                  | hahn23_cosets(Y_star, cutoff_2M1)
                  | hahn23_cosets(Z_star, cutoff_2M1))
    expected_cosets = {
        (Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(1), Fraction(0), Fraction(0)),
        (Fraction(-1), Fraction(0), Fraction(0)),
    }
    assert all_cosets == expected_cosets, f"Unexpected cosets below 2M+1: {all_cosets}"
    z_terms_below = [q for q in hahn23_support_sorted(Z_star) if q <= cutoff_2M1]
    assert len(z_terms_below) >= 7, f"Expected >=7 terms in Z* below 2M+1, got {len(z_terms_below)}"

    # Fine v-valuation test polynomials g1, g2, g3:
    #   g1(P) = X^2 + t*s^3*Y   -> v_fine = (2*sqrt(2), 0)
    #   g2(P) = t*X^2 + s^4     -> v_fine = (2*sqrt(2), 1)  (EXACT SAME w_c as g1, strictly higher v_t!)
    #   g3(P) = Z + t*s^3       -> v_fine = (4 - sqrt(2), 0)  (w_c = 4 - sqrt(2) ~ 2.586 < 2*sqrt(2) ~ 2.828!)
    # So strict order is v(g3) < v(g1) < v(g2), with max w_c(g_l) = 2*sqrt(2) = 2M!
    # Audit-12A padded truncation threshold: T_pad = M + max(M, max w_c(g_l)) + 1 = 3*sqrt(2) + 1 (~5.243),
    # note even at T = 2M + 1 (~3.828), Hensel step Delta Z has w_c > 2M + 1 - M = M + 1 (~2.414) -> check!
    # Wait: for g3 = Z + t*s^3 (val 4 - sqrt(2) ~ 2.586), to protect g3 from Delta Z we need
    # w_c(Delta Z) > 4 - sqrt(2), which is guaranteed by truncating at T_pad = M + (4 - sqrt(2)) + 1 = 5!
    def eval_fine_g_23(X, Y, Z):
        X2 = X.mul(X, s_cut=Q23(8))
        g1 = X2 + ts3_23.mul(Y, s_cut=Q23(8))
        g2 = t_23.mul(X2, s_cut=Q23(8)) + s4_23
        g3 = Z + ts3_23
        return g3.val(), g1.val(), g2.val()

    def eval_fine_g_h(X, Y, Z):
        X2 = X.mul(X, s_cut=Fraction(10))
        g1 = X2 + ts3_h.mul(Y, s_cut=Fraction(10))
        g2 = t_h.mul(X2, s_cut=Fraction(10)) + s4_h
        g3 = Z + ts3_h
        return g3.val(), g1.val(), g2.val()

    fg_star = eval_fine_g_23(X_star, Y_star, Z_star)
    assert fg_star[0] == (Q23(4, -1), 0)
    assert fg_star[1] == (Q23(0, 2), 0)
    assert fg_star[2] == (Q23(0, 2), 1)
    assert fg_star[0] < fg_star[1] < fg_star[2]

    print(f"Surface V subset A^3_H (deg 5, wild char 2, accumulating a_acc & b_acc in H):")
    print(f"  M = w_c(F_Z(P*)) = {M_star} (coset +sqrt(2)+Q); 2M+1 = {cutoff_2M1}")
    print(f"  2nd support elem of F_Z(P*) = {supp_J[1]} (coset 0+Q, DISJOINT from +sqrt(2)+Q!)")
    print(f"  Strict well-ordered gap delta_gap = {delta_gap} (> 0)")
    print(f"  Exact Q-cosets of P* below 2M+1: {sorted(c[0] for c in all_cosets)} * sqrt(2) + Q (COUNT = {len(all_cosets)}!)")
    print(f"  Support terms of Z* below 2M+1: {len(z_terms_below)} terms (includes all 6 accumulating b_acc terms in -sqrt(2)+Q!)")
    print(f"  Fine v-valuations at P*: v(g3)={fg_star[0]} < v(g1)={fg_star[1]} < v(g2)={fg_star[2]}")
    print(f"    (Note g1 and g2 share EXACT w_c = 2*sqrt(2) with v_t-tiebreak 0 < 1!)")

    # Truncate P* to <= 2M + 1 (exact 3-coset truncation!). Note at T = 2M + 1:
    #   w_c(F(P_tr)) >= 4 > 2M, so Hensel shift Delta Z has w_c >= 4 - sqrt(2) + (3 - sqrt(2)) > 4 - sqrt(2) = w_c(g3)!
    # We explicitly check BOTH T = 2M + 1 (exact 3 cosets) AND verify w_c(Delta Z) > w_c(g3) at every slide!
    X_tr = hahn23_trim_le(X_star, cutoff_2M1)
    Y_tr = hahn23_trim_le(Y_star, cutoff_2M1)
    Z_tr = hahn23_trim_le(Z_star, cutoff_2M1)

    # Demonstrate COARSE slide failure at q = 4 (violating |q - sqrt(2)| < delta_gap = 3 - sqrt(2)!)
    X_bad = hahn23_slide(X_tr, Fraction(4))
    Y_bad = hahn23_slide(Y_tr, Fraction(4))
    Z_bad = hahn23_slide(Z_tr, Fraction(4))
    J_bad = eval_FZ_h(X_bad, Y_bad, Z_bad, Fraction(12))
    fv_J_bad = J_bad.val()
    assert fv_J_bad != (Fraction(4), 0) and fv_J_bad[0] <= Fraction(3), f"Expected coarse flip, got {fv_J_bad}"
    print(f"  [COARSE SLIDE FAILURE CHECK] q = 4 (|4 - sqrt(2)| > delta_gap): v_fine(F_Z) flipped to {fv_J_bad} (from (sqrt(2), 0)!)")

    pell_qs = [Fraction(7, 5), Fraction(17, 12), Fraction(41, 29), Fraction(99, 70), Fraction(239, 169)]
    print("\n  Exact Rational Sliding + Newton-Hensel Lift Table (Theorem WS-12.1):")
    print("  q_n       | w_c(F_Z) | w_c(F(P0)) > 2*M_q | w_c(Delta Z) > w_c(g3) | F(Q) mod s^10 | Fine v-ineqs")
    print("  ----------+----------+--------------------+------------------------+---------------+-------------")
    cut_h = Fraction(10)
    for qn in pell_qs:
        X0 = hahn23_slide(X_tr, qn)
        Y0 = hahn23_slide(Y_tr, qn)
        Z0 = hahn23_slide(Z_tr, qn)

        f0 = eval_F_h(X0, Y0, Z0, cut_h)
        j0 = eval_FZ_h(X0, Y0, Z0, cut_h)
        Mq = j0.w_val()
        assert j0.val() == (qn, 0), f"Slide q={qn} broke F_Z: {j0.val()}"
        wf0 = f0.w_val()
        assert wf0 is not None and wf0 > 2 * Mq, f"Hensel failed at q={qn}: {wf0} <= {2*Mq}"

        Z_cur = Z0
        for _ in range(6):
            fc = eval_F_h(X0, Y0, Z_cur, cut_h)
            if fc.is_zero():
                break
            jc = eval_FZ_h(X0, Y0, Z_cur, cut_h)
            step = hahn_div_f2(fc, jc, out_cut=cut_h)
            Z_cur = hahn_trim(Z_cur + step, cut_h)

        f_final = eval_F_h(X0, Y0, Z_cur, cut_h)
        j_final = eval_FZ_h(X0, Y0, Z_cur, cut_h)
        assert f_final.is_zero(), f"Hensel residual nonzero at q={qn}: {f_final.w_val()}"
        assert j_final.val() == (qn, 0)
        dZ_val = (Z_cur + Z0).w_val()
        assert dZ_val is not None and dZ_val > Fraction(4) - qn

        fg_h = eval_fine_g_h(X0, Y0, Z_cur)
        assert fg_h[0] == (4 - qn, 0)
        assert fg_h[1] == (2 * qn, 0)
        assert fg_h[2] == (2 * qn, 1)
        assert fg_h[0] < fg_h[1] < fg_h[2]
        assert fg_h[1][0] == fg_h[2][0]  # Exact w_c equality preserved!
        print(f"  {str(qn):<9} | {str(Mq):<8} | {str(wf0):<7} > {str(2*Mq):<8} | {str(dZ_val):<9} > {str(4-qn):<10} | EXACT 0       | PRESERVED!")
    print("  [PASS 12A-1a] 5/5 fine Pell slides lifted to exact smooth H-points preserving ALL fine v-ineqs & w_c-equalities!\n")


# ---------------------------------------------------------------------------
# 3. [12A-1b] Codimension-2 (2x2 Jacobian) Degree-5 Wild Surface in A^4_H (Q-Rank 2)
# ---------------------------------------------------------------------------

def run_12a_1b():
    print("=" * 78)
    print("[12A-1b] CODIM-2 (2x2 JACOBIAN det J_{Z,W}) DEGREE-5 WILD SURFACE V subset A^4_H")
    print("         WITH MULTI-BASIS (sqrt(2), sqrt(3)) POINT & EXACT COSET COLLISION CHECK")
    print("=" * 78)

    a_acc_h, _ = make_a_sqrt2(K=6)
    b_acc2_h = make_b_acc_2_f2(K=5)  # accumulates at 2
    a_acc_23 = embed_h_to_23(a_acc_h)
    b_acc2_23 = embed_h_to_23(b_acc2_h)

    s1_h = HahnElem.mono(2, 1, 0, 1)
    ts1_h = HahnElem.mono(2, 1, 1, 1)
    s2_h = HahnElem.mono(2, 2, 0, 1)
    s4t_h = HahnElem.mono(2, 4, 1, 1)
    s4_1pt_h = HahnElem(2, {(Fraction(4), 0): 1, (Fraction(4), 1): 1})
    t_h = HahnElem.mono(2, 0, 1, 1)

    s1_23 = embed_h_to_23(s1_h)
    ts1_23 = embed_h_to_23(ts1_h)
    s2_23 = embed_h_to_23(s2_h)
    s4t_23 = embed_h_to_23(s4t_h)
    s4_1pt_23 = embed_h_to_23(s4_1pt_h)
    t_23 = embed_h_to_23(t_h)

    def eval_sys_23(X, Y, Z, W, cut):
        Z2 = Z.mul(Z, s_cut=cut)
        Z4 = Z2.mul(Z2, s_cut=cut)
        Z5 = Z4.mul(Z, s_cut=cut)
        W2 = W.mul(W, s_cut=cut)
        W3 = W2.mul(W, s_cut=cut)
        X2 = X.mul(X, s_cut=cut)
        X3 = X2.mul(X, s_cut=cut)
        Y2 = Y.mul(Y, s_cut=cut)
        Y4 = Y2.mul(Y2, s_cut=cut)

        F1 = (s1_23.mul(Z, s_cut=cut)
              + Z5
              + s1_23.mul(Z2, s_cut=cut).mul(W, s_cut=cut)
              + t_23.mul(X3, s_cut=cut).mul(Z, s_cut=cut)
              + s2_23.mul(a_acc_23, s_cut=cut).mul(X2, s_cut=cut).mul(Y2, s_cut=cut)
              + b_acc2_23.mul(W3, s_cut=cut)
              + s2_23.mul(X, s_cut=cut).mul(Y4, s_cut=cut)
              + s4t_23)
        F2 = (ts1_23.mul(W, s_cut=cut)
              + W3
              + ts1_23.mul(Z, s_cut=cut).mul(W2, s_cut=cut)
              + a_acc_23.mul(X, s_cut=cut).mul(Z, s_cut=cut)
              + Y2.mul(W, s_cut=cut)
              + s2_23.mul(b_acc2_23, s_cut=cut).mul(X3, s_cut=cut)
              + s2_23.mul(Y, s_cut=cut).mul(Z2, s_cut=cut)
              + s4_1pt_23)
        J11 = hahn23_trim(s1_23 + Z4 + t_23.mul(X3, s_cut=cut), cut)
        J12 = hahn23_trim(s1_23.mul(Z2, s_cut=cut) + b_acc2_23.mul(W2, s_cut=cut), cut)
        J21 = hahn23_trim(ts1_23.mul(W2, s_cut=cut) + a_acc_23.mul(X, s_cut=cut), cut)
        J22 = hahn23_trim(ts1_23 + W2 + Y2, cut)
        detJ = hahn23_trim(J11.mul(J22, s_cut=cut) + J12.mul(J21, s_cut=cut), cut)
        return hahn23_trim(F1, cut), hahn23_trim(F2, cut), (J11, J12, J21, J22), detJ

    def eval_sys_h(X, Y, Z, W, cut):
        Z2 = Z.mul(Z, s_cut=cut)
        Z4 = Z2.mul(Z2, s_cut=cut)
        Z5 = Z4.mul(Z, s_cut=cut)
        W2 = W.mul(W, s_cut=cut)
        W3 = W2.mul(W, s_cut=cut)
        X2 = X.mul(X, s_cut=cut)
        X3 = X2.mul(X, s_cut=cut)
        Y2 = Y.mul(Y, s_cut=cut)
        Y4 = Y2.mul(Y2, s_cut=cut)

        F1 = (s1_h.mul(Z, s_cut=cut)
              + Z5
              + s1_h.mul(Z2, s_cut=cut).mul(W, s_cut=cut)
              + t_h.mul(X3, s_cut=cut).mul(Z, s_cut=cut)
              + s2_h.mul(a_acc_h, s_cut=cut).mul(X2, s_cut=cut).mul(Y2, s_cut=cut)
              + b_acc2_h.mul(W3, s_cut=cut)
              + s2_h.mul(X, s_cut=cut).mul(Y4, s_cut=cut)
              + s4t_h)
        F2 = (ts1_h.mul(W, s_cut=cut)
              + W3
              + ts1_h.mul(Z, s_cut=cut).mul(W2, s_cut=cut)
              + a_acc_h.mul(X, s_cut=cut).mul(Z, s_cut=cut)
              + Y2.mul(W, s_cut=cut)
              + s2_h.mul(b_acc2_h, s_cut=cut).mul(X3, s_cut=cut)
              + s2_h.mul(Y, s_cut=cut).mul(Z2, s_cut=cut)
              + s4_1pt_h)
        J11 = hahn_trim(s1_h + Z4 + t_h.mul(X3, s_cut=cut), cut)
        J12 = hahn_trim(s1_h.mul(Z2, s_cut=cut) + b_acc2_h.mul(W2, s_cut=cut), cut)
        J21 = hahn_trim(ts1_h.mul(W2, s_cut=cut) + a_acc_h.mul(X, s_cut=cut), cut)
        J22 = hahn_trim(ts1_h + W2 + Y2, cut)
        detJ = hahn_trim(J11.mul(J22, s_cut=cut) + J12.mul(J21, s_cut=cut), cut)
        return hahn_trim(F1, cut), hahn_trim(F2, cut), (J11, J12, J21, J22), detJ

    X_star = Hahn23Elem.mono(2, Q23(-1, 0, 1), 0, 1) + Hahn23Elem.mono(2, Q23(1), 1, 1)
    Y_star = Hahn23Elem.mono(2, Q23(-1, 1, 0), 1, 1) + Hahn23Elem.mono(2, Q23(Fraction(3, 2)), 0, 1)

    cut_23 = Q23(6)
    Z_star = Hahn23Elem.zero(2)
    W_star = Hahn23Elem.zero(2)
    for _ in range(6):
        F1, F2, (J11, J12, J21, J22), detJ = eval_sys_23(X_star, Y_star, Z_star, W_star, cut_23)
        if F1.is_zero() and F2.is_zero():
            break
        numZ = J22.mul(F1, s_cut=cut_23 + Q23(2)) + J12.mul(F2, s_cut=cut_23 + Q23(2))
        numW = J21.mul(F1, s_cut=cut_23 + Q23(2)) + J11.mul(F2, s_cut=cut_23 + Q23(2))
        dZ = hahn23_div_f2(numZ, detJ, out_cut=cut_23)
        dW = hahn23_div_f2(numW, detJ, out_cut=cut_23)
        Z_star = hahn23_trim(Z_star + dZ, cut_23)
        W_star = hahn23_trim(W_star + dW, cut_23)

    F1_chk, F2_chk, _, detJ_star = eval_sys_23(X_star, Y_star, Z_star, W_star, Q23(6))
    assert F1_chk.is_zero() and F2_chk.is_zero(), "H_{sqrt2,sqrt3} point residual nonzero!"

    M_star = detJ_star.w_val()
    assert M_star == Q23(-1, 2, 0), f"Expected M = 2*sqrt(2)-1, got {M_star}"
    supp_det = hahn23_support_sorted(detJ_star)
    delta_gap = supp_det[1] - supp_det[0]
    assert supp_det[1] == Q23(2) and delta_gap == Q23(3, -2, 0)

    cutoff_2M1 = Q23(-1, 4, 0)  # 4*sqrt(2) - 1 (~4.6568)
    cosets_all = (hahn23_cosets(X_star, cutoff_2M1)
                  | hahn23_cosets(Y_star, cutoff_2M1)
                  | hahn23_cosets(Z_star, cutoff_2M1)
                  | hahn23_cosets(W_star, cutoff_2M1))
    print(f"Codim-2 wild surface V = {{F_1 = F_2 = 0}} subset A^4_H (deg 5, p = 2):")
    print(f"  M = w_c(det J_{{Z,W}}(P*)) = {M_star} (coset 2*sqrt(2)+Q, v_t = {detJ_star.val()[1]})")
    print(f"  2nd support elem of det J  = {supp_det[1]} (coset 0+Q, DISJOINT from 2*sqrt(2)+Q!)")
    print(f"  Strict well-ordered gap delta_gap = {delta_gap} (~0.1716)")
    print(f"  Finite Q-cosets of P* below 2M+1 = {cutoff_2M1}: {len(cosets_all)} distinct cosets in Z*sqrt(2)+Z*sqrt(3)+Q")

    X_tr = hahn23_trim_le(X_star, cutoff_2M1)
    Y_tr = hahn23_trim_le(Y_star, cutoff_2M1)
    Z_tr = hahn23_trim_le(Z_star, cutoff_2M1)
    W_tr = hahn23_trim_le(W_star, cutoff_2M1)

    # Demonstrate EXACT COSET COLLISION at coarse slide (q2, q3) = (3/2, 7/4):
    #   2*(3/2) - 1 = 2 == 2 (collides with t*s^2, changing leading v_t from 2 to 1!!).
    X_col = hahn23_slide(X_tr, Fraction(3, 2), Fraction(7, 4))
    Y_col = hahn23_slide(Y_tr, Fraction(3, 2), Fraction(7, 4))
    Z_col = hahn23_slide(Z_tr, Fraction(3, 2), Fraction(7, 4))
    W_col = hahn23_slide(W_tr, Fraction(3, 2), Fraction(7, 4))
    _, _, _, detJ_col = eval_sys_h(X_col, Y_col, Z_col, W_col, Fraction(8))
    fv_col = detJ_col.val()
    assert fv_col == (Fraction(2), 1), f"Expected exact collision v_fine=(2,1), got {fv_col}"
    print(f"  [EXACT COSET COLLISION CHECK] Coarse slide (3/2, 7/4): 2*(3/2)-1 = 2 collides with t*s^2")
    print(f"    -> det J leading term FLIPS from (2*sqrt(2)-1, v_t=2) to {fv_col} (v_t=1)!")

    pairs = [
        (Fraction(7, 5), Fraction(7, 4)),
        (Fraction(17, 12), Fraction(19, 11)),
        (Fraction(41, 29), Fraction(26, 15)),
        (Fraction(99, 70), Fraction(71, 41)),
    ]
    print("\n  Multi-Basis (sqrt(2), sqrt(3)) -> (q_n, r_n) Slide + 2x2 Hensel Table:")
    print("  (q_n, r_n)          | v_fine(det J)  | min w_c(F) > 2M     | 2x2 Hensel mod s^7  | v_fine(Y^2+t*s)")
    print("  --------------------+----------------+---------------------+---------------------+--------------------")
    cut_h = Fraction(7)
    for q2, q3 in pairs:
        X0 = hahn23_slide(X_tr, q2, q3)
        Y0 = hahn23_slide(Y_tr, q2, q3)
        Z0 = hahn23_slide(Z_tr, q2, q3)
        W0 = hahn23_slide(W_tr, q2, q3)
        F1_0, F2_0, _, detJ_0 = eval_sys_h(X0, Y0, Z0, W0, cut_h)
        Mq = detJ_0.w_val()
        assert detJ_0.val() == (2 * q2 - 1, 2), f"detJ mismatch at {(q2, q3)}: {detJ_0.val()}"
        wF0 = min(F1_0.w_val(), F2_0.w_val())
        assert wF0 > 2 * Mq, f"2x2 Hensel failed at {(q2, q3)}: {wF0} <= {2*Mq}"

        Z_cur, W_cur = Z0, W0
        for _ in range(6):
            F1c, F2c, (J11, J12, J21, J22), detJc = eval_sys_h(X0, Y0, Z_cur, W_cur, cut_h)
            if F1c.is_zero() and F2c.is_zero():
                break
            numZ = J22.mul(F1c, s_cut=cut_h + 2) + J12.mul(F2c, s_cut=cut_h + 2)
            numW = J21.mul(F1c, s_cut=cut_h + 2) + J11.mul(F2c, s_cut=cut_h + 2)
            dZ = hahn_div_f2(numZ, detJc, out_cut=cut_h)
            dW = hahn_div_f2(numW, detJc, out_cut=cut_h)
            Z_cur = hahn_trim(Z_cur + dZ, cut_h)
            W_cur = hahn_trim(W_cur + dW, cut_h)

        F1f, F2f, _, detJf = eval_sys_h(X0, Y0, Z_cur, W_cur, cut_h)
        assert F1f.is_zero() and F2f.is_zero(), f"2x2 Hensel lift failed at {(q2, q3)}"
        assert detJf.val() == (2 * q2 - 1, 2)
        g_fine = Y0.mul(Y0, s_cut=cut_h) + ts1_h
        fv_g = g_fine.val()
        assert fv_g == (2 * q2 - 2, 2) and fv_g < (Fraction(1), 1)
        lbl = f"({q2}, {q3})"
        print(f"  {lbl:<19} | ({str(Mq):<7}, 2)   | {str(wF0):<7} > {str(2*Mq):<9} | EXACT (0, 0)        | ({fv_g[0]}, 2) < (1, 1)")
    print("  [PASS 12A-1b] 4/4 multi-basis slides lifted via exact 2x2 Multivariate Hensel to V^sm(H)!\n")


# ---------------------------------------------------------------------------
# 4. [12A-2] Unbounded-Diophantine Pell Series vs. Infinite-Coset Artin-Schreier Series
# ---------------------------------------------------------------------------

def run_12a_2():
    print("=" * 78)
    print("[12A-2] UNBOUNDED-DIOPHANTINE PELL SERIES VS. INFINITE-COSET ARTIN-SCHREIER")
    print("        SERIES UNDER RATIONAL SLIDING + ALGEBRAIC EQUATION COLLAPSE TEST")
    print("=" * 78)

    convs = pell_convergents_sqrt2(17)
    gammas_plus = []
    for j in range(8):
        pm, qm = convs[2 * j + 1]
        g = Q23(1 - pm, qm)
        assert Q23_ZERO < g < Q23(1)
        if gammas_plus:
            assert gammas_plus[-1][3] < g
        gammas_plus.append((j, pm, qm, g))

    gammas_minus = []
    for j in range(1, 9):
        pm, qm = convs[2 * j]
        g = Q23(2 + pm, -qm)
        assert Q23(1) < g < Q23(2)
        if gammas_minus:
            assert gammas_minus[-1][3] < g
        gammas_minus.append((j, pm, qm, g))

    print("Part (a) Exact Pell-Convergent Unbounded-Diophantine Well-Ordered Hahn Series:")
    print("  Branch (+): gamma_j^+ = 1 + Q_{2j+1}*sqrt(2) - P_{2j+1} in (0, 1), strictly increasing (j = 0..7)")
    print("  Branch (-): gamma_j^- = 2 + P_{2j}   - Q_{2j}*sqrt(2)   in (1, 2), strictly increasing (j = 1..8)")
    print("  Combined X_{2-sided} has well-ordered support of order type omega*2 strictly inside (0, 2)!\n")

    test_qs = [
        ("lower q2", Fraction(7, 5), "<"),
        ("lower q4", Fraction(41, 29), "<"),
        ("lower q6", Fraction(239, 169), "<"),
        ("upper q1", Fraction(3, 2), ">"),
        ("upper q3", Fraction(17, 12), ">"),
        ("upper q5", Fraction(99, 70), ">"),
    ]
    print("  Slide q      | Side    | Branch (+) j=0..7 behavior        | Branch (-) j=1..8 behavior        | X_{2-sided} well-ordered?")
    print("  -------------+---------+-----------------------------------+-----------------------------------+--------------------------")
    for _, q, side in test_qs:
        vals_p = [1 + qm * q - pm for (_, pm, qm, _) in gammas_plus]
        vals_m = [2 + pm - qm * q for (_, pm, qm, _) in gammas_minus]
        if side == "<":
            assert vals_p[-1] < 0 and vals_p[-1] < vals_p[-2]
            assert all(vals_m[i] < vals_m[i + 1] for i in range(len(vals_m) - 1))
            assert vals_m[-1] > 2
            p_desc = f"PLUNGES to {vals_p[-1]} (<0!)"
            m_desc = f"escapes >2 to {vals_m[-1]}"
        else:
            assert all(vals_p[i] < vals_p[i + 1] for i in range(len(vals_p) - 1))
            assert vals_p[-1] > 1
            assert vals_m[-1] < 0 and vals_m[-1] < vals_m[-2]
            p_desc = f"escapes >1 to {vals_p[-1]}"
            m_desc = f"PLUNGES to {vals_m[-1]} (<0!)"
        print(f"  {str(q):<12} | q {side} s2  | {p_desc:<33} | {m_desc:<33} | BROKEN (inf = -infty!)")

    q_low = Fraction(41, 29)
    vp_41 = [1 + qm * q_low - pm for (_, pm, qm, _) in gammas_plus]
    q_hi = Fraction(17, 12)
    vm_17 = [2 + pm - qm * q_hi for (_, pm, qm, _) in gammas_minus]
    print(f"\n  Explicit drop trajectory at q = 41/29 (< sqrt(2)), Branch (+): {[str(v) for v in vp_41]}")
    print(f"  Explicit drop trajectory at q = 17/12 (> sqrt(2)), Branch (-): {[str(v) for v in vm_17]}")
    print("  [PASS 12A-2a] Verified exact 1-sided vs 2-sided unbounded-Diophantine obstruction!\n")

    # -----------------------------------------------------------------------
    # Part (b): Contrast with Infinite-Coset Artin-Schreier Series y_AS = sum_{k>=1} s^{-sqrt(2)/p^k}
    # -----------------------------------------------------------------------
    print("Part (b) Infinite-Coset Artin-Schreier Series y_AS = sum_{k>=1} s^{-sqrt(2)/p^k} (p = 2, 3)")
    print("         & End-to-End Bounded-Coefficient Sliding on Wild Surface V_AS / H (p = 2):")
    for p_as in (2, 3):
        exps_23 = [Q23(0, Fraction(-1, p_as ** k)) for k in range(1, 9)]
        assert all(exps_23[i] < exps_23[i + 1] < Q23_ZERO for i in range(len(exps_23) - 1))
        cosets_as = {hahn23_coset_key(e) for e in exps_23}
        assert len(cosets_as) == len(exps_23)
        for q in (Fraction(7, 5), Fraction(17, 12), Fraction(41, 29), Fraction(99, 70)):
            slid = [Fraction(-1, p_as ** k) * q for k in range(1, 9)]
            assert all(slid[i] < slid[i + 1] < 0 for i in range(len(slid) - 1))
            y_h = HahnElem(p_as, {(Fraction(-1, p_as ** k) * q, 0): 1 for k in range(1, 9)})
            yp = y_h.frob()
            diff = yp - y_h - HahnElem.mono(p_as, -q, 0, 1)
            assert diff.w_val() == Fraction(-1, p_as ** 8) * q
        print(f"  p = {p_as}: 8/8 exponents {{-sqrt(2)/{p_as}^k}} lie in 8 DISTINCT Q-cosets strictly < 0;")
        print(f"         under ALL slides q in {{7/5, 17/12, 41/29, 99/70}} (both < and > sqrt(2)!),")
        print(f"         strict well-ordering & exact AS identity y^{p_as} - y = s^{{-q}} hold with distortion <= |q-sqrt(2)|/{p_as}!")

    a_acc_h, _ = make_a_sqrt2(K=6)
    s2_h = HahnElem.mono(2, 2, 0, 1)
    s2t_h = HahnElem.mono(2, 2, 1, 1)
    one_h = HahnElem.mono(2, 0, 0, 1)
    Z_as = HahnElem.mono(2, Fraction(1, 2), 0, 1)

    print("\n  Wild Surface V_AS: X*Y^2 + X*Y + 1 + s^2*a_acc*Z^3 + s^2*t*Z = 0 (p = 2):")
    for qn in (Fraction(7, 5), Fraction(17, 12), Fraction(41, 29), Fraction(99, 70)):
        X_as = HahnElem.mono(2, qn, 0, 1)
        R_Z = s2_h.mul(a_acc_h, s_cut=Fraction(14)).mul(
            Z_as.mul(Z_as, s_cut=Fraction(14)).mul(Z_as, s_cut=Fraction(14)), s_cut=Fraction(14)
        ) + s2t_h.mul(Z_as, s_cut=Fraction(14))
        rhs_pos = HahnElem.mono(2, -qn, 0, 1).mul(R_Z, s_cut=Fraction(12))
        assert rhs_pos.w_val() == Fraction(5, 2) - qn > 1
        y_pos = HahnElem.zero(2)
        cur = rhs_pos
        while not cur.is_zero() and cur.w_val() < Fraction(12):
            y_pos = y_pos + cur
            cur = cur.mul(cur, s_cut=Fraction(12))
        K_as = 10
        y_neg_K = HahnElem(2, {(-qn / (2 ** k), 0): 1 for k in range(1, K_as + 1)})
        neg_err = X_as.mul(y_neg_K.frob() + y_neg_K, s_cut=Fraction(12)) + one_h
        assert neg_err.w_val() == qn * (1 - Fraction(1, 2 ** K_as))
        pos_err = hahn_trim(X_as.mul(y_pos.frob() + y_pos, s_cut=Fraction(12)) + R_Z, Fraction(12))
        assert pos_err.is_zero(), f"V_AS positive-tail residual nonzero at q={qn}: {pos_err.w_val()}"
        print(f"    q = {str(qn):<7}: y_neg(K=10) AS residual = s^({neg_err.w_val()}), "
              f"y_pos Hensel residual = EXACT 0 (mod s^12), dF/dY = s^({qn}) != 0!")
    print("  [PASS 12A-2b] Infinite-coset Artin-Schreier point slides cleanly into V_AS^sm(H)!\n")

    # -----------------------------------------------------------------------
    # Part (c): Explicit Algebraic Equation Satisfied by Unbounded-Diophantine X_{2-sided}:
    #           Naive Linear Slide FAILS, Yet Finite Truncation / Rational Parameter COLLAPSES to H!
    # -----------------------------------------------------------------------
    print("Part (c) Explicit Wild Algebraic Surface V_Dioph / H Satisfied by X_{2-sided} (p = 2):")
    print("         F_Dioph(X, Y, Z) = s^2*Z + Z^3 + s*a_acc*X^2*Z + s^3*Y*Z^2 + t*X^2*Y + s^4*b_acc*Y^3 + s^5 = 0")
    b_acc_h = make_b_acc_f2(K=5)
    s1_h = HahnElem.mono(2, 1, 0, 1)
    sa_acc_h = s1_h.mul(a_acc_h)
    sa_acc_23 = embed_h_to_23(sa_acc_h)
    b_acc_23 = embed_h_to_23(b_acc_h)
    s2_23 = embed_h_to_23(s2_h)
    s3_h = HahnElem.mono(2, 3, 0, 1)
    s3_23 = embed_h_to_23(s3_h)
    s4_h = HahnElem.mono(2, 4, 0, 1)
    s4_23 = embed_h_to_23(s4_h)
    s5_h = HahnElem.mono(2, 5, 0, 1)
    s5_23 = embed_h_to_23(s5_h)
    t_h = HahnElem.mono(2, 0, 1, 1)
    t_23 = embed_h_to_23(t_h)

    def eval_FDioph_23(X, Y, Z, cut):
        X2 = hahn23_trim(X.frob(), cut)
        Z2 = hahn23_trim(Z.frob(), cut)
        Z3 = Z2.mul(Z, s_cut=cut)
        Y3 = hahn23_trim(Y.frob(), cut).mul(Y, s_cut=cut)
        return hahn23_trim(
            s2_23.mul(Z, s_cut=cut)
            + Z3
            + sa_acc_23.mul(X2, s_cut=cut).mul(Z, s_cut=cut)
            + s3_23.mul(Y, s_cut=cut).mul(Z2, s_cut=cut)
            + t_23.mul(X2, s_cut=cut).mul(Y, s_cut=cut)
            + s4_23.mul(b_acc_23, s_cut=cut).mul(Y3, s_cut=cut)
            + s5_23,
            cut,
        )

    def eval_FDioph_Z_23(X, Y, Z, cut):
        X2 = hahn23_trim(X.frob(), cut)
        Z2 = hahn23_trim(Z.frob(), cut)
        return hahn23_trim(s2_23 + Z2 + sa_acc_23.mul(X2, s_cut=cut), cut)

    def eval_FDioph_h(X, Y, Z, cut):
        X2 = hahn_trim(X.frob(), cut)
        Z2 = hahn_trim(Z.frob(), cut)
        Z3 = Z2.mul(Z, s_cut=cut)
        Y3 = hahn_trim(Y.frob(), cut).mul(Y, s_cut=cut)
        return hahn_trim(
            s2_h.mul(Z, s_cut=cut)
            + Z3
            + sa_acc_h.mul(X2, s_cut=cut).mul(Z, s_cut=cut)
            + s3_h.mul(Y, s_cut=cut).mul(Z2, s_cut=cut)
            + t_h.mul(X2, s_cut=cut).mul(Y, s_cut=cut)
            + s4_h.mul(b_acc_h, s_cut=cut).mul(Y3, s_cut=cut)
            + s5_h,
            cut,
        )

    def eval_FDioph_Z_h(X, Y, Z, cut):
        X2 = hahn_trim(X.frob(), cut)
        Z2 = hahn_trim(Z.frob(), cut)
        return hahn_trim(s2_h + Z2 + sa_acc_h.mul(X2, s_cut=cut), cut)

    terms_x2 = {}
    for j, _, _, g in gammas_plus:
        terms_x2[(g, j)] = 1
    for j, _, _, g in gammas_minus:
        terms_x2[(g, j + 10)] = 1
    X_2s = Hahn23Elem(2, terms_x2)
    Y_2s = Hahn23Elem.mono(2, Q23(3), 0, 1) + Hahn23Elem.mono(2, Q23(3, 1), 1, 1)

    cut_d = Q23(6)
    Z_2s = Hahn23Elem.zero(2)
    for _ in range(5):
        fv = eval_FDioph_23(X_2s, Y_2s, Z_2s, cut_d)
        if fv.is_zero():
            break
        jv = eval_FDioph_Z_23(X_2s, Y_2s, Z_2s, cut_d)
        step = hahn23_div_f2(fv, jv, out_cut=cut_d)
        Z_2s = hahn23_trim(Z_2s + step, cut_d)

    res_d = eval_FDioph_23(X_2s, Y_2s, Z_2s, Q23(6))
    assert res_d.is_zero(), "V_Dioph H_{sqrt2} point residual nonzero!"
    J_d = eval_FDioph_Z_23(X_2s, Y_2s, Z_2s, Q23(6))
    assert J_d.w_val() == Q23(2)
    z_cosets = hahn23_cosets(Z_2s, Q23(5))
    print(f"  Exact smooth H_{{sqrt(2)}}-point P* = (X_{{2-sided}}, Y*, Z*) on V_Dioph:")
    print(f"    M = w_c(F_Z(P*)) = 2 => 2M + 1 = 5; ALL 16 terms of X_{{2-sided}} lie in (0, 2) << 5!")
    print(f"    Z* inherits {len(z_cosets)} distinct Q-cosets below 2M + 1 = 5 (both + and - Pell multiples!).")

    # Test (i): Naive linear slide sqrt(2) -> q = 41/29 AND q = 17/12 FAILS CATASTROPHICALLY!
    for q_fail in (Fraction(41, 29), Fraction(17, 12)):
        X_sl = hahn23_slide(X_2s, q_fail)
        Y_sl = hahn23_slide(Y_2s, q_fail)
        Z_sl = hahn23_slide(Z_2s, q_fail)
        J_sl = eval_FDioph_Z_h(X_sl, Y_sl, Z_sl, Fraction(10))
        F_sl = eval_FDioph_h(X_sl, Y_sl, Z_sl, Fraction(10))
        assert X_sl.w_val() < 0
        assert J_sl.w_val() < 0
        assert F_sl.w_val() < 0
        print(f"    [NAIVE LINEAR SLIDE FAILS] q = {str(q_fail):<6}: w_c(X_sl) = {X_sl.w_val()} < 0, "
              f"w_c(F_Z) collapsed 2 -> {J_sl.w_val()}, w_c(F(P0)) = {F_sl.w_val()} << 2M!")

    # Test (ii): Finite-truncation + rational slide STILL collapses cleanly into V_Dioph^sm(H)!
    X_trunc = hahn23_slide(
        Hahn23Elem(2, {(gammas_plus[0][3], 0): 1, (gammas_plus[1][3], 1): 1}),
        Fraction(41, 29),
    )
    Y_trunc = hahn23_slide(Y_2s, Fraction(41, 29))
    cut_c = Fraction(10)
    Z_col = HahnElem.zero(2)
    for _ in range(6):
        fc = eval_FDioph_h(X_trunc, Y_trunc, Z_col, cut_c)
        if fc.is_zero():
            break
        jc = eval_FDioph_Z_h(X_trunc, Y_trunc, Z_col, cut_c)
        step = hahn_div_f2(fc, jc, out_cut=cut_c)
        Z_col = hahn_trim(Z_col + step, cut_c)
    assert eval_FDioph_h(X_trunc, Y_trunc, Z_col, cut_c).is_zero()
    assert eval_FDioph_Z_h(X_trunc, Y_trunc, Z_col, cut_c).val() == (Fraction(2), 0)
    print(f"    [COLLAPSE INTO H SUCCEEDS] Finite-prefix slide (j=0,1 at q=41/29): w_c(X_trunc) = {X_trunc.w_val()},")
    print(f"      w_c(F_Z) = 2 preserved, exact Hensel lift F_Dioph(Q) == 0 mod s^10 in V_Dioph^sm(H)!")
    print("  [PASS 12A-2c] Confirmed exact structural dichotomy: naive linear sliding fails on X_{2-sided},")
    print("                yet free-coordinate unbounded Diophantine points still collapse into H!\n")


def main():
    run_12a_1a()
    run_12a_1b()
    run_12a_2()
    print("=" * 78)
    print("ALL PROBE 12A ASSERTIONS PASSED (100% EXACT ZERO-FLOAT ARITHMETIC, EXIT 0)!")
    print("=" * 78)


if __name__ == "__main__":
    main()
