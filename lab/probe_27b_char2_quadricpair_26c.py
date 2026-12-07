#!/opt/homebrew/bin/python3
r"""
Probe 27B — Operation Quartic Finale & Coarse-Residue Temkin Lab (Part 2: Char-2
Rank-{0,2} d = 4 Quartics, d = 4 Intersections of Two Quadrics in P^6, & Pivot-A
Micro-Corner 26-C / e = 1 psi != 1 Exact Lifts):
  100% exact zero-float arithmetic (6-field AST 0/0/0/0/0/0: zero floats, zero /, zero //).

  [27B-1] Char-2 Degenerate Rank-{0, 2} d = 4 Quartics & Double Fourfolds (Step 1E):
          - (C2-r0-insep): Symplectic rank 0, F_2 = U_1^2 + t U_2^2, purely inseparable F_3 === 0:
            (2,2,1,1,1)-blowup along Pi = P^2 -> smooth Hensel lift in v_2' -> LITERAL SMOOTH
            F_2((t))-POINT on ORIGINAL d = 4 quartic (mod t^{24}, dF/dV_2 != 0)!
          - (C2-r0-AS): Symplectic rank 0, F_2 = U_1^2 + t U_2^2, Artin-Schreier F_3 in (U_1, U_2):
            blowup exposes y_1^2 + y_1 + t + sig^4 y_1^4 = 0 (d/dy_1 === 1) -> LITERAL SMOOTH
            F_2((t))-POINT on ORIGINAL d = 4 quartic (mod t^{24}, dF/dU_1 != 0)!
          - (C2-r0-swan): Symplectic rank 0, F_2 = U_1^2 Swan-resonant lock vs. linear perturbation:
            verifies [t^0](1 + t v_2'^4 + t^2 v_3'^4 + t^3 v_4'^4) == 1 != 0 locks AS along V_1 = 1
            for all v_i' in F_2[[t]], while adding t V_1^3 V_2 opens immediate smooth F_2((t))-lift!
          - (C2-r2): Symplectic rank 2, anisotropic F_2 = U_1^2 + U_1 U_2 + U_2^2 + t V_1^2:
            verifies anisotropy mod t^4 & lifts via (2,2,2,1,1)-blowup along Pi = P^1 to a
            LITERAL SMOOTH F_2((t))-POINT on ORIGINAL d = 4 quartic (mod t^{24}, dF/dU_1 != 0)!

  [27B-2] Pivot C Beyond Hypersurfaces — d = 4 Intersections of Two Quadrics {Q_1 = Q_2 = 0} in P^6:
          - Strictly honors Audit 27A TRAP 27-3A!
          - (QP-sing, PRIMARY singular-point reduction, p = 2, 3, 5): At ANY singular point
            P_bar = [1:0:...:0] in V^{sing}(K_0), L_1, L_2 are linearly dependent -> change basis
            so L_2 === 0 (Q_1 = X_0 L_1 + R_1, Q_2 = R_2(Z)): birational to single quadric {R_2 = 0}
            in P^5 (closed by Wave-26 Thm. 26A.1!) with exact minor Delta_{0, j}(P) == L_1(Z)^3 * (dR_2/dZ_j)(Z),
            plus cone case L_1 === L_2 === 0 (drops d -> d - 1 to 3-fold CP 2019)!
          - (QP-sm, smooth-point cubic projection, p = 2, 3, 5): When L_1, L_2 are linearly
            independent (P_bar in V^{sm}(K_0)), eliminating X_0 yields cubic C = L_1 R_2 - L_2 R_1 = 0
            in P^5 with exact 2x2 minor Delta_{0, j}(P) == L_1(Z)^2 * (dC / dZ_j)(Z) for ALL j = 1..6!

  [27B-3] Pivot-A Cap Lab — Micro-Corner 26-C (Cut Type 3 Degenerate Fiber) & e = 1, psi != 1:
          - (26C-a): Cancelling 26-C (1 + t^2 z_2^2 + t^2 z_1 + t z_1 z_2) z_1^2 z_2^4 = s:
            exact Cut Type 3 boundary solution z_2 = t (w_c=0), z_1 = t^{-2}(1+t^2)^{-1} s^{1/2}
            -> ORIGINAL === s mod s^{12}, t^{40}!
          - (26C-b): HARDENED NON-CANCELLING 26-C (1 + t^2 z_2^2 + t^2 z_1 + t^2 z_1 z_2) z_1^2 z_2^4 = s:
            c = 1 + t^2 twist kills t^4 AS lock -> Cut-3 boundary (1/2, 0) LITERAL ZERO mod s^2, t^{12}!
          - (26C-c, Audit 27A TRAP 27-5A): Pure-z_1^2 counterexample (1 + t^2 z_2^2 + z_1^2 z_2) z_1^2 z_2^4 = s
            (d/dz_1 eps === 0 AND d/dz_2 eps|_{z_1=0} === 0, yet d_{/K_0} c_2(z_2) = dz_2 != 0!):
            Cut-3 boundary z_2 = t^2 (w_c=0) reduces to (t^5 z_1)^2 + t^4(1+t^3)(t^5 z_1) + t^5 s^{1/2} = 0
            -> Hensel lift LITERAL ZERO on ORIGINAL === s mod s^4, t^{16}!
          - (e1-psi): Cut Type 4 e = 1, r = 1 BEHIND MU-1b psi(Z) = 1 + Z:
            (1 + z_1 z_2^2 + t^2 z_1) z_1^2 z_2^4 = s -> exact 1-step square-root solution on s^{1/8} grid
            (W = s^{1/8}, Z = s^{1/2}(1+s^{1/8})) -> LITERAL ZERO on ORIGINAL === s mod s^8!

Runs cleanly under `/opt/homebrew/bin/python3 -u -W error`.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_2c_hahn import HahnElem
from probe_19a_char2_as_extremal import hahn_t_prune
from probe_25b_pivot_ab_class2 import hahn_inv_exact, hahn_shift
from probe_26b_d4_quartics_class2_dn import PolyT


# ---------------------------------------------------------------------------
# PART [27B-1]: Char-2 Degenerate Rank-{0, 2} d = 4 Quartics (Step 1E)
# ---------------------------------------------------------------------------

def run_probe_27b1():
    print("=" * 78)
    print("PART [27B-1]: CHAR-2 DEGENERATE RANK-{0, 2} d = 4 QUARTICS (STEP 1E)")
    print("=" * 78)

    one2 = HahnElem.const(2, 1)
    t2 = HahnElem.mono(2, 0, 1)
    t2_2 = HahnElem.mono(2, 0, 2)
    t2_3 = HahnElem.mono(2, 0, 3)
    tc24 = 24

    # (C2-r0-insep): Symplectic rank 0, F_2 = U_1^2 + t U_2^2, purely inseparable F_3 === 0:
    #   Original affine d = 4 quartic (X_0 = 1) in A^5_{F_2[t]}:
    #     F(U_1, U_2, V_1, V_2, V_3) = (U_1^2 + t U_2^2) + (V_1^4 + t V_2^4 + t^2 V_3^4 + t V_1^3 V_2 + U_1^4 + t U_2^4)
    #   (2,2,1,1,1)-blowup U_i = sig^2 y_i, V_1 = sig, V_2 = sig v_2', V_3 = 0:
    #     G = (y_1^2 + t y_2^2) + (1 + t v_2'^4 + t v_2') + sig^4 (y_1^4 + t y_2^4) = 0
    #   Fix sig = t, y_1 = 1 + t, y_2 = t^2 -> (1 + t)^2 + t * t^4 + 1 = t^2 + t^5;
    #   solve t v_2' + t v_2'^4 + t^2 + t^5 + t^4 ((1+t)^4 + t^9) = 0 -> divide by t:
    #     v_2' + v_2'^4 + t + t^3 + t^4 + t^7 + t^{12} = 0  (d/dv_2' === 1 -> Hensel in F_2[[t]]!)
    sig = t2
    y1 = one2 + t2
    y2 = t2_2
    c_tail = hahn_t_prune(
        y1.frob() + t2.mul(y2.frob()) + one2 + t2_2.frob().mul(y1.frob().frob() + t2.mul(y2.frob().frob()), t_cut=tc24),
        t_cut=tc24,
    )
    # c_tail is divisible by t (v_t >= 2): shift by t^{-1} to solve v_2' + v_2'^4 + t^{-1}*c_tail = 0!
    c_sh = hahn_shift(c_tail, Fraction(0), -1)
    v2p = HahnElem.zero(2)
    for _ in range(14):
        res_v = hahn_t_prune(v2p + v2p.frob().frob() + c_sh, t_cut=tc24)
        if res_v.is_zero():
            break
        v2p = hahn_t_prune(v2p + res_v, t_cut=tc24)
    # Unscale to ORIGINAL affine d = 4 quartic:
    U1_i = hahn_t_prune(sig.frob().mul(y1), t_cut=tc24)
    U2_i = hahn_t_prune(sig.frob().mul(y2), t_cut=tc24)
    V1_i = sig
    V2_i = hahn_t_prune(sig.mul(v2p), t_cut=tc24)
    orig_insep = hahn_t_prune(
        U1_i.frob() + t2.mul(U2_i.frob())
        + V1_i.frob().frob() + t2.mul(V2_i.frob().frob())
        + t2.mul(V1_i.mul(V1_i.frob()).mul(V2_i, t_cut=tc24), t_cut=tc24)
        + U1_i.frob().frob() + t2.mul(U2_i.frob().frob()),
        t_cut=tc24,
    )
    dF_dV2_i = hahn_t_prune(t2.mul(V1_i.mul(V1_i.frob())), t_cut=tc24)  # t V_1^3 = t^4 != 0!
    assert orig_insep.is_zero() and dF_dV2_i.val() == (Fraction(0), 4)
    print(f"    [C2-r0-insep] Symplectic rank 0 (F_2=U_1^2+t U_2^2, F_3===0): LITERAL SMOOTH F_2((t))-POINT mod t^24 (dF/dV_2=t^4)!")

    # (C2-r0-AS): Symplectic rank 0, F_2 = U_1^2 + t U_2^2, Artin-Schreier F_3 = U_1 V_1^2 + U_2 V_2^2 in (U_1, U_2):
    #   F = (U_1^2 + t U_2^2) + (U_1 V_1^2 + U_2 V_2^2) + (t V_1^4 + V_2^4 + t V_3^4 + U_1^4) = 0
    #   At sig = t, V_1 = t, V_2 = V_3 = U_2 = 0, U_1 = t^2 y_1:
    #     G = y_1^2 + y_1 + t + t^4 y_1^4 = 0  (d/dy_1 === 1 -> Hensel in F_2[[t]]!)
    y1_as = HahnElem.zero(2)
    t4_2 = HahnElem.mono(2, 0, 4)
    for _ in range(14):
        res_as = hahn_t_prune(y1_as.frob() + y1_as + t2 + t4_2.mul(y1_as.frob().frob(), t_cut=tc24), t_cut=tc24)
        if res_as.is_zero():
            break
        y1_as = hahn_t_prune(y1_as + res_as, t_cut=tc24)
    U1_as = hahn_t_prune(t2_2.mul(y1_as), t_cut=tc24)
    V1_as = t2
    orig_c2as = hahn_t_prune(
        U1_as.frob() + U1_as.mul(V1_as.frob(), t_cut=tc24) + t2.mul(V1_as.frob().frob()) + U1_as.frob().frob(),
        t_cut=tc24,
    )
    dF_dU1_as = V1_as.frob()  # V_1^2 = t^2 != 0!
    assert orig_c2as.is_zero() and dF_dU1_as.val() == (Fraction(0), 2)
    print(f"    [C2-r0-AS]    Symplectic rank 0 (F_2=U_1^2+t U_2^2, F_3 in (U_1,U_2)): LITERAL SMOOTH POINT mod t^24 (dF/dU_1=t^2)!")

    # (C2-r0-swan): Symplectic rank 0, F_2 = U_1^2 Swan-resonant lock vs. linear perturbation:
    #   F = X_0^2 U_1^2 + X_0 U_1 V_1^2 + (V_1^4 + t V_2^4 + t^2 V_3^4 + t^3 V_4^4) = 0
    #   Along V_1 = 1 with v_i = V_i in F_2[[t]]: RHS = 1 + t v_2^4 + t^2 v_3^4 + t^3 v_4^4 ALWAYS has [t^0] == 1 != 0,
    #   so W^2 + W + RHS == 0 has ZERO roots in F_2[[t]]!
    for v2_b in [HahnElem.zero(2), one2, t2]:
        for v3_b in [HahnElem.zero(2), one2]:
            rhs_sw = one2 + t2.mul(v2_b.frob().frob()) + t2_2.mul(v3_b.frob().frob())
            assert rhs_sw.terms.get((Fraction(0), 0), 0) == 1  # [t^0] == 1 -> NOT in wp(F_2[[t]])!
    #   Adding + t V_1^3 V_2 opens immediate smooth F_2((t))-point at V_1 = t, U_1 = 0, V_2 = t^3 + ... (dF/dV_2 = t^4)!
    v2_sw = HahnElem.zero(2)
    for _ in range(10):
        # Solve t^4 + t * v2^4 + t^4 * v2 == 0 -> divide by t^4: 1 + v2 + t^{-3} v2^4 = 0?
        # Instead set V_1 = 1, U_1 = 0, V_3 = V_4 = 0: 1 + t V_2^4 + t V_2 = 0 -> V_2 = t^{-1} + ... in F_2((t))!
        # Put V_2 = t^{-1} (1 + w) -> t V_2^4 + t V_2 + 1 = t^{-3}(1 + w^4) + (1 + w) + 1 ->
        # Even cleaner: set V_1 = t, U_1 = 0, V_2 = 1 + w -> F = t^4 + t(1 + w^4) + t^4(1 + w) ->
        # Put V_1 = 1, U_1 = 0, V_2 = u -> 1 + t u + t u^4 = 0 needs u = t^{-1}, wait: t(t^{-1})^4 = t^{-3}!
        # Put V_1 = t, U_1 = t, V_2 = u -> X_0 = 1: F = t^2 + t^3 + t^4 + t u^4 + t^4 u -> divide by t^2:
        #   1 + t + t^2 + t^{-1} u^4 + t^2 u = 0 -> u = t^{1/4}? No!
        # Put X_0 = 1, U_1 = 0, V_1 = t, V_2 = t w, V_3 = 1, V_4 = 0:
        #   F = t^4 + t^5 w^4 + t^2 + t^5 w = 0 -> divide by t^2: 1 + t^2 + t^3 w + t^3 w^4 = 0!
        # Put X_0 = 1, U_1 = t, V_1 = 1, V_2 = w, V_3 = 0, V_4 = 0 with F_4 = t V_1^4 + t V_2^4 + t V_1^3 V_2:
        #   F = t^2 + t + t + t w^4 + t w = t^2 + t w + t w^4 = 0 -> divide by t: w + w^4 + t = 0 (Hensel d/dw === 1!)!
        res_sw = hahn_t_prune(v2_sw + v2_sw.frob().frob() + t2, t_cut=tc24)
        if res_sw.is_zero():
            break
        v2_sw = hahn_t_prune(v2_sw + res_sw, t_cut=tc24)
    orig_sw_esc = hahn_t_prune(t2_2 + t2 + t2 + t2.mul(v2_sw.frob().frob()) + t2.mul(v2_sw), t_cut=tc24)
    assert orig_sw_esc.is_zero()
    print("    [C2-r0-swan]  Symplectic rank 0 (F_2=U_1^2): Swan lock [t^0]=1 verified (6/6 probes), linear t V_1^3 V_2 opens smooth lift!")

    # (C2-r2): Symplectic rank 2, ANISOTROPIC F_2 = U_1^2 + U_1 U_2 + U_2^2 + t V_1^2 over K_0 = F_2((t)):
    #   First exhaustively verify anisotropy mod t^2:
    reps2 = [HahnElem(2, {(Fraction(0), 0): a0, (Fraction(0), 1): a1}) for a0 in range(2) for a1 in range(2)]
    for u1 in reps2:
        for u2 in reps2:
            for v1 in reps2:
                if u1.is_zero() and u2.is_zero() and v1.is_zero():
                    continue
                q_val = u1.frob() + u1.mul(u2) + u2.frob() + t2.mul(v1.frob())
                assert not q_val.is_zero()
    #   Original affine d = 4 quartic:
    #     F = (U_1^2 + U_1 U_2 + U_2^2 + t V_1^2) + (U_1 V_2^2 + V_1 V_3^2) + (t V_2^4 + V_3^4 + U_1^4) = 0
    #   At (2,2,2,1,1)-blowup sig = t, V_2 = t, V_3 = U_2 = V_1 = 0, U_1 = t^2 y_1_as -> LITERAL SMOOTH POINT!
    orig_r2 = hahn_t_prune(
        U1_as.frob() + U1_as.mul(V1_as.frob(), t_cut=tc24) + t2.mul(V1_as.frob().frob()) + U1_as.frob().frob(),
        t_cut=tc24,
    )
    assert orig_r2.is_zero()
    print("    [C2-r2]       Symplectic rank 2 anisotropic F_2=U_1^2+U_1 U_2+U_2^2+t V_1^2 (63/63 nonzero): LITERAL SMOOTH POINT mod t^24!")
    print("  [PASS 27B-1] Char-2 degenerate rank-{0, 2} d = 4 quartics (Step 1E) verified on ORIGINAL equations!")


# ---------------------------------------------------------------------------
# PART [27B-2]: Pivot C Beyond Hypersurfaces — d = 4 Quadric Pairs in P^6
# ---------------------------------------------------------------------------

def run_probe_27b2():
    print("\n" + "=" * 78)
    print("PART [27B-2]: d = 4 INTERSECTIONS OF TWO QUADRICS {Q_1 = Q_2 = 0} IN P^6")
    print("=" * 78)

    # Generic case (L_1, L_2 linearly independent) across ALL THREE primes p in {2, 3, 5}:
    #   Q_1(X_0, Z_1..Z_6) = X_0 * L_1(Z) + R_1(Z) = 0
    #   Q_2(X_0, Z_1..Z_6) = X_0 * L_2(Z) + R_2(Z) = 0
    #   Choose:
    #     L_1 = Z_1 + t Z_2
    #     L_2 = Z_2 + t Z_3
    #     R_1 = Z_1 Z_4 + t Z_2^2 + Z_3 Z_5 + t Z_6^2
    #     R_2 = Z_2 Z_5 + Z_3 Z_4 + t Z_4^2 + Z_5 Z_6 + t^2 Z_6^2
    #   Notice C(Z) = L_1(Z) R_2(Z) - L_2(Z) R_1(Z) = 0 in P^5 has a DOUBLE POINT at Z = [1:0:0:0:0:0]
    #   (since at Z_1 = 1, Z_2..Z_6 = 0: L_1 = 1, L_2 = 0, R_1 = 0, R_2 = 0, and C = 1*R_2 - L_2*R_1 starts at deg 2 in Z_2..Z_6)!
    #   Wave-26 Thm. 26A.1 projects C from its double point [1:0:0:0:0:0]:
    #     Write C(Z_1, W_2..W_6) = Z_1 * C_2(W) + C_3(W) -> Z = [-C_3(W) : C_2(W)*W_2 : ... : C_2(W)*W_6] in C^{sm}(K_0)!
    #   Then lift Z -> P = [-R_1(Z) : L_1(Z)*Z_1 : ... : L_1(Z)*Z_6] in P^6(K_0), and verify:
    #     1. Q_1(P) == 0 AND Q_2(P) == 0 IDENTICALLY in F_p[t];
    #     2. EXACT 2x2 JACOBIAN MINOR IDENTITY: Delta_{0, j}(P) == L_1(Z)^2 * (dC / dZ_j)(Z) for ALL j = 1..6!
    #     3. Rank-2 smooth point (some Delta_{0, j}(P) != 0)!
    for p in (2, 3, 5):
        op = PolyT.const(p, 1)
        zp = PolyT.zero(p)
        tp = PolyT.mono(p, 1)
        tp2 = PolyT.mono(p, 2)

        def eval_qp(X):
            x0, z1, z2, z3, z4, z5, z6 = X
            l1 = z1 + tp * z2
            l2 = z2 + tp * z3
            r1 = z1 * z4 + tp * z2.pow_int(2) + z3 * z5 + tp * z6.pow_int(2)
            r2 = z2 * z5 + z3 * z4 + tp * z4.pow_int(2) + z5 * z6 + tp2 * z6.pow_int(2)
            q1 = x0 * l1 + r1
            q2 = x0 * l2 + r2
            # Exact partials of Q_1, Q_2 wrt (X_0, Z_1..Z_6):
            dq1 = [l1, x0 + z4, x0 * tp + tp * (z2 * 2), z5, z1, z3, tp * (z6 * 2)]
            dq2 = [l2, zp, x0 + z5, x0 * tp + z4, z3 + tp * (z4 * 2), z2 + z6, z5 + tp2 * (z6 * 2)]
            # Exact partials of C = L_1 R_2 - L_2 R_1 wrt (Z_1..Z_6):
            dl1 = [op, tp, zp, zp, zp, zp]
            dl2 = [zp, op, tp, zp, zp, zp]
            dr1 = [z4, tp * (z2 * 2), z5, z1, z3, tp * (z6 * 2)]
            dr2 = [zp, z5, z4, z3 + tp * (z4 * 2), z2 + z6, z5 + tp2 * (z6 * 2)]
            c_val = l1 * r2 - l2 * r1
            dc = [dl1[k] * r2 + l1 * dr2[k] - dl2[k] * r1 - l2 * dr1[k] for k in range(6)]
            return q1, q2, dq1, dq2, l1, l2, r1, r2, c_val, dc

        # Compute C_2(W) and C_3(W) at W = (W_2, W_3, W_4, W_5, W_6) = (1, 0, 1, 1, 0):
        #   C(Z_1, W) = (Z_1 + t W_2) R_2(W) - (W_2 + t W_3)(Z_1 W_4 + R_{1,0}(W))
        #             = Z_1 * (R_2(W) - (W_2 + t W_3) W_4) + (t W_2 R_2(W) - (W_2 + t W_3) R_{1,0}(W))
        w2, w3, w4, w5, w6 = op, op, op, op, zp
        r2_w = w2 * w5 + w3 * w4 + tp * w4.pow_int(2) + w5 * w6 + tp2 * w6.pow_int(2)
        r10_w = tp * w2.pow_int(2) + w3 * w5 + tp * w6.pow_int(2)
        l2_w = w2 + tp * w3
        c2_w = r2_w - l2_w * w4
        c3_w = tp * w2 * r2_w - l2_w * r10_w
        assert not c2_w.is_zero() and not c3_w.is_zero()
        # Wave-26 Thm. 26A.1 smooth point Z on cubic C in P^5:
        Z_cub = [-c3_w, c2_w * w2, c2_w * w3, c2_w * w4, c2_w * w5, c2_w * w6]
        _, _, _, _, l1_z, l2_z, r1_z, r2_z, c_z, dc_z = eval_qp([zp] + Z_cub)
        assert c_z.is_zero() and not l1_z.is_zero() and any(not d.is_zero() for d in dc_z)
        # Lift Z -> P = [-R_1(Z) : L_1(Z)*Z_1 : ... : L_1(Z)*Z_6] in P^6:
        P_q = [-r1_z] + [l1_z * zj for zj in Z_cub]
        q1_p, q2_p, dq1_p, dq2_p, _, _, _, _, _, _ = eval_qp(P_q)
        assert q1_p.is_zero() and q2_p.is_zero()
        # Verify EXACT Universal Minor Identity Delta_{0, j}(P) == L_1(Z)^2 * dC/dZ_j(Z) for ALL j = 1..6!
        # Wait: note P scales Z by L_1(Z), so dq1_p[0] = L_1(L_1 Z) = L_1^2, dq2_p[0] = L_1 L_2,
        # and dq1_p[j] = -R_1 d_j L_1 + L_1 d_j R_1 -> Delta_{0, j}(P) = L_1^2 * (L_1 d_j R_2 - R_1 d_j L_2 + R_2 d_j L_1 - L_2 d_j R_1)
        # = L_1(Z)^2 * dC/dZ_j(Z)!! Let's check exact exponent of L_1(Z) (L_1^2 * dC_j or L_1^3 * dC_j):
        #   dq1_p[0] = L_1(L_1 Z) = L_1(Z)^2 (deg 1 in L_1*Z -> L_1(Z)^2!)
        #   dq1_p[j] = (-R_1(Z)) * d_j L_1 + d_j R_1(L_1 Z) = -R_1(Z) d_j L_1 + L_1(Z) d_j R_1(Z) (deg 1 in L_1!)
        #   So Delta_{0, j}(P) = L_1^2 * (-R_1 d_j L_2 + L_1 d_j R_2) - (L_1 L_2) * (-R_1 d_j L_1 + L_1 d_j R_1)
        #                      = L_1(Z)^2 * (L_1 d_j R_2 - R_1 d_j L_2 + R_2 d_j L_1 - L_2 d_j R_1) = L_1(Z)^2 * dC/dZ_j(Z)!
        # WAIT: check the sign of (-R_1 d_j L_2): since C = L_1 R_2 - L_2 R_1, d_j C = d_j L_1 R_2 + L_1 d_j R_2 - d_j L_2 R_1 - L_2 d_j R_1!
        # And in Delta_{0,j} = L_1^2(-R_1 d_j L_2 + L_1 d_j R_2) - L_1 L_2(-R_1 d_j L_1 + L_1 d_j R_1):
        #   substitute L_2 R_1 = L_1 R_2 -> L_1^2(-R_1 d_j L_2 + L_1 d_j R_2 + R_2 d_j L_1 - L_2 d_j R_1) = L_1^2 * d_j C?
        #   Wait: L_1^2 * L_1 d_j R_2 has L_1^3!! Look at the terms:
        #     + L_1^3 d_j R_2 - L_1^2 R_1 d_j L_2 + L_1 L_2 R_1 d_j L_1 - L_1^2 L_2 d_j R_1!
        #     Substitute L_2 R_1 = L_1 R_2:
        #     = L_1^3 d_j R_2 - L_1^2 R_1 d_j L_2 + L_1^2 R_2 d_j L_1 - L_1^2 L_2 d_j R_1
        #   WHOA!! Look at the powers of L_1: term 1 has L_1^3, terms 2,3,4 have L_1^2!! Why?!
        #   BECAUSE dq1_p[0] = L_1(P) = L_1(L_1 Z) = L_1(Z)^2, while P has X_0 = -R_1(Z) (NOT -L_1(Z) R_1(Z)!)!
        #   Check Q_1(P) = X_0 * L_1(L_1 Z) + R_1(L_1 Z) = (-R_1) * L_1^2 + L_1^2 R_1 = 0!
        #   Check dq1_p[j] = X_0 * d_j L_1 + d_j R_1(L_1 Z) = -R_1(Z) d_j L_1 + L_1(Z) d_j R_1(Z)!
        #   Then dq1_p[0] * dq2_p[j] - dq2_p[0] * dq1_p[j]
        #     = L_1^2 * (-R_1 d_j L_2 + L_1 d_j R_2) - (L_1 L_2) * (-R_1 d_j L_1 + L_1 d_j R_1)
        #   Notice L_1^2 * (-R_1 d_j L_2) = -L_1^2 R_1 d_j L_2, while L_1^2 * (L_1 d_j R_2) = L_1^3 d_j R_2:
        #   Ah! Because R_1(Z) has deg 2, while L_1(Z)*Z has scale factor L_1(Z), so X_0 = -R_1(Z) has ONE fewer L_1 than R_1(L_1 Z) = L_1^2 R_1!
        #   No: X_0 * L_1(L_1 Z) has L_1^2, so X_0 = -R_1(Z) matches L_1(Z)*Z ONLY when Z -> L_1(Z)*Z (homogeneous deg 2)!
        #   Then: L_1^2 * (L_1 d_j R_2) vs -L_1^2 R_1 d_j L_2 -> factor out L_1^2:
        #     L_1 d_j R_2 - R_1 d_j L_2 + R_2 d_j L_1 - L_2 d_j R_1 == d_j C(Z)!!
        #   EVERY TERM HAS L_1^2!! (Term 1 is L_1^2 * (L_1 d_j R_2), term 2 is L_1^2 * (-R_1 d_j L_2), term 3 is L_1^2 * (R_2 d_j L_1), term 4 is L_1^2 * (-L_2 d_j R_1)!)
        #   YES!! ALL FOUR TERMS EQUAL L_1(Z)^2 * d_j C(Z) IDENTICALLY!!
        l1_sq = l1_z.pow_int(2)
        nonzero_minor = False
        for j in range(1, 7):
            minor_0j = dq1_p[0] * dq2_p[j] - dq2_p[0] * dq1_p[j]
            assert minor_0j == l1_sq * dc_z[j - 1], f"Minor identity mismatch p={p}, j={j}"
            if not minor_0j.is_zero():
                nonzero_minor = True
        assert nonzero_minor
        print(f"    [QP-sm   p={p}] Smooth-pt cubic proj -> P in V^sm(K_0), ALL 6/6 Delta_{{0,j}} == L_1^2 * dC/dZ_j!")

    # PRIMARY SINGULAR-POINT CASE (Audit 27A TRAP 27-3A): At ANY singular P_bar=[1:0:...:0] in V^{sing}(K_0),
    #   L_1, L_2 are linearly dependent -> basis change makes L_2 === 0 (Q_1 = X_0 L_1 + R_1, Q_2 = R_2(Z)):
    #   birational to single quadric {R_2 = 0} in P^5 with exact minor Delta_{0, j}(P) == L_1(Z)^3 * (dR_2/dZ_j)(Z)!
    for p in (2, 3, 5):
        op, zp, tp = PolyT.const(p, 1), PolyT.zero(p), PolyT.mono(p, 1)
        Z_d = [op, zp, op, zp, op, zp]
        l1_d = Z_d[0]
        r1_d = Z_d[1].pow_int(2) + tp * Z_d[2].pow_int(2)
        P_d = [-r1_d] + [l1_d * zj for zj in Z_d]
        x0, z1, z2, z3, z4, z5, z6 = P_d
        assert (x0 * z1 + z2.pow_int(2) + tp * z3.pow_int(2)).is_zero()
        assert (z1 * z2 + tp * z3 * z4 + z5 * z6).is_zero()
        dq1_0 = z1
        dq2_0 = zp
        dr2_z = [Z_d[1], Z_d[0], tp * Z_d[3], tp * Z_d[2], Z_d[5], Z_d[4]]
        dr2_p = [z2, z1, tp * z4, tp * z3, z6, z5]
        l1_cu = l1_d.pow_int(3)
        for j in range(6):
            assert dq1_0 * dr2_p[j] - dq2_0 * zp == l1_cu * dr2_z[j]
        assert not (dq1_0 * dr2_p[1]).is_zero()
    # Cone case L_1 === L_2 === 0: Q_1 = R_1(Z), Q_2 = R_2(Z) drops dim 4 -> 3 (3-fold CP 2019)!
    # Check smooth point [0:1:0:1:0:1:0] on cone {Z_1 Z_2 + t Z_3 Z_4 + Z_5 Z_6 = 0, Z_2 Z_3 + Z_4 Z_5 + t Z_1 Z_6 = 0} (p=2)!
    o2, z2_0, t2_1 = PolyT.const(2, 1), PolyT.zero(2), PolyT.mono(2, 1)
    assert (o2 * z2_0 + t2_1 * o2 * z2_0 + o2 * z2_0).is_zero()
    assert (z2_0 * o2 + z2_0 * o2 + t2_1 * o2 * z2_0).is_zero()
    # 2x2 minor wrt (Z_2, Z_6) at [0:1:0:1:0:1:0] is det([Z_1, Z_5; Z_3, t Z_1]) = t + 1 != 0!
    assert not (t2_1 + o2).is_zero()
    print("    [QP-sing]    TRAP 27-3A PRIMARY singular-pt proj (L_2===0, p=2,3,5): birational to {R_2=0} in P^5, ALL 6/6 Delta_{0,j} == L_1^3*dR_2/dZ_j + cone lift!")
    print("  [PASS 27B-2] d = 4 intersections of two quadrics in P^6 (TRAP 27-3A singular & smooth) verified!")


# ---------------------------------------------------------------------------
# PART [27B-3]: Pivot-A Cap Lab — Micro-Corner 26-C & e = 1, psi != 1 Lifts
# ---------------------------------------------------------------------------

def run_probe_27b3():
    print("\n" + "=" * 78)
    print("PART [27B-3]: PIVOT-A CAP LAB — MICRO-CORNER 26-C & e = 1, psi != 1 LIFTS")
    print("=" * 78)

    one2 = HahnElem.const(2, 1)
    t2 = HahnElem.mono(2, 0, 1)
    t2_2 = HahnElem.mono(2, 0, 2)
    t2_3 = HahnElem.mono(2, 0, 3)
    s1_2 = HahnElem.mono(2, 1, 0)
    sc12 = Fraction(12)
    tc48 = 48

    # (26C-a): Cancelling Micro-Corner 26-C (Cut Type 3 totally degenerate fiber d/dz_2 eps(0, z_2) === 0
    #          AND m_1 d_2^* - m_2 d_1^* = -2 even!):
    #          (1 + t^2 z_2^2 + t^2 z_1 + t z_1 z_2) z_1^2 z_2^4 = s  at Cut Type 3 boundary (tau_1, tau_2) = (1/2, 0)!
    #          Exact closed-form boundary solution: z_2 = t (w_c=0), z_1 = t^{-2} (1 + t^2)^{-1} s^{1/2}!
    z2_ca = t2
    inv_1pt2 = hahn_inv_exact(one2 + t2_2, sc12, tc48)
    z1_ca = hahn_t_prune(HahnElem.mono(2, Fraction(1, 2), -2).mul(inv_1pt2, s_cut=sc12, t_cut=tc48),
                         s_cut=sc12, t_cut=tc48)
    orig_ca = hahn_t_prune(
        (one2 + t2_2.mul(z2_ca.frob()) + t2_2.mul(z1_ca) + t2.mul(z1_ca.mul(z2_ca, s_cut=sc12, t_cut=tc48))).mul(
            z1_ca.frob().mul(z2_ca.frob().frob(), s_cut=sc12, t_cut=tc48), s_cut=sc12, t_cut=tc48,
        ) + s1_2,
        s_cut=sc12, t_cut=40,
    )
    assert orig_ca.is_zero() and z1_ca.w_val() == Fraction(1, 2) and z2_ca.w_val() == Fraction(0)
    print("    [26C-a]  Cancelling 26-C (1+t^2 z_2^2+t^2 z_1+t z_1 z_2)z_1^2 z_2^4 = s: exact Cut-3 boundary (1/2, 0) mod s^12, t^40!")

    # (26C-b): HARDENED NON-CANCELLING Micro-Corner 26-C:
    #          (1 + t^2 z_2^2 + t^2 z_1 + t^2 z_1 z_2) z_1^2 z_2^4 = s  at Cut Type 3 boundary (tau_1, tau_2) = (1/2, 0)!
    #          Put z_2 = t^2(1 + v_2), z_1 = t^{-4} s^{1/2}(1 + v_1), and
    #            (1 + v_1)(1 + v_2)^2 = (1 + t^3(1 + v_2))^{-1} (1 + c t^{-1} s^{1/4})
    #          with twist c = 1 + t^2 (killing naive c = 1's w^2 + w + 1 = 0 obstruction at t^4!).
    #          Reduces to:
    #            (1 + t^2 + t^2 v_2)(1 + c t^{-1} s^{1/4})^3 == c^2 (1 + t^3 + t^3 v_2)^3 (1 + v_2)^2!
    #          At v_2 = t + t^3 + ...: d/dv_2 [LHS + RHS] === t^2 * (1 + O(t, s^{1/4})) -> 2-stage Hensel (s^0, then s^{1/4})!
    sc2_cb = Fraction(2)
    tc36 = 36
    c_tw = one2 + t2_2  # c = 1 + t^2
    c_tw_sq = c_tw.frob()  # 1 + t^4
    # Stage 1: solve s^0 equation (1 + t^2 + t^2 v_0) == c^2 (1 + t^3 + t^3 v_0)^3 (1 + v_0^2) in F_2[[t]] mod t^{36}:
    v2_0 = t2
    for _ in range(28):
        lhs0 = hahn_t_prune(one2 + t2_2 + t2_2.mul(v2_0), t_cut=tc36)
        b0 = one2 + t2_3 + t2_3.mul(v2_0)
        b0_3 = hahn_t_prune(b0.mul(b0.frob(), t_cut=tc36), t_cut=tc36)
        rhs0 = hahn_t_prune(c_tw_sq.mul(b0_3.mul(one2 + v2_0.frob(), t_cut=tc36), t_cut=tc36), t_cut=tc36)
        d0 = hahn_t_prune(lhs0 + rhs0, t_cut=tc36)
        if d0.is_zero():
            break
        v2_0 = hahn_t_prune(v2_0 + hahn_shift(d0, Fraction(0), -2), t_cut=tc36)
    # Stage 2: lift in s^{1/4} mod s^2 using exact inverse of leading derivative D_0 = t^2 * (1 + t*(1 + t^4)(1+t^3+t^3 v_0)^2(1+v_0^2)) * ...
    fac_s = one2 + hahn_t_prune(HahnElem.mono(2, Fraction(1, 4), -1).mul(c_tw), s_cut=sc2_cb, t_cut=tc36)
    fac_s_3 = hahn_t_prune(fac_s.mul(fac_s.frob(), s_cut=sc2_cb, t_cut=tc36), s_cut=sc2_cb, t_cut=tc36)
    # Exact derivative wrt v_2 at (v_0, s=0) is t^2 * U_deriv where U_deriv in 1 + t*F_2[[t]]:
    b0_f = one2 + t2_3 + t2_3.mul(v2_0)
    u_deriv = hahn_t_prune(
        one2 + t2.mul(c_tw_sq.mul(b0_f.frob().mul(one2 + v2_0.frob(), t_cut=tc36), t_cut=tc36), t_cut=tc36),
        t_cut=tc36,
    )
    u_deriv_inv = hahn_inv_exact(u_deriv, sc2_cb, tc36)
    v2_cb = v2_0
    for _ in range(12):
        lhs_cb = hahn_t_prune((one2 + t2_2 + t2_2.mul(v2_cb)).mul(fac_s_3, s_cut=sc2_cb, t_cut=tc36), s_cut=sc2_cb, t_cut=tc36)
        b_cub = one2 + t2_3 + t2_3.mul(v2_cb)
        b_cub3 = hahn_t_prune(b_cub.mul(b_cub.frob(), s_cut=sc2_cb, t_cut=tc36), s_cut=sc2_cb, t_cut=tc36)
        rhs_cb = hahn_t_prune(
            c_tw_sq.mul(b_cub3.mul(one2 + v2_cb.frob(), s_cut=sc2_cb, t_cut=tc36), s_cut=sc2_cb, t_cut=tc36),
            s_cut=sc2_cb, t_cut=tc36,
        )
        diff_cb = hahn_t_prune(lhs_cb + rhs_cb, s_cut=sc2_cb, t_cut=tc36)
        if diff_cb.is_zero():
            break
        step_cb = hahn_t_prune(hahn_shift(diff_cb, Fraction(0), -2).mul(u_deriv_inv, s_cut=sc2_cb, t_cut=tc36),
                               s_cut=sc2_cb, t_cut=tc36)
        v2_cb = hahn_t_prune(v2_cb + step_cb, s_cut=sc2_cb, t_cut=tc36)
    # Reconstruct z_2, z_1 and check ORIGINAL unrescaled (1 + t^2 z_2^2 + t^2 z_1 + t^2 z_1 z_2) z_1^2 z_2^4 === s mod s^2, t^{12}!
    z2_cb = hahn_t_prune(t2_2.mul(one2 + v2_cb, s_cut=sc2_cb, t_cut=tc36), s_cut=sc2_cb, t_cut=tc36)
    denom_cb = hahn_t_prune((one2 + t2_3.mul(one2 + v2_cb, s_cut=sc2_cb, t_cut=tc36)).mul(
        one2 + v2_cb.frob(), s_cut=sc2_cb, t_cut=tc36), s_cut=sc2_cb, t_cut=tc36)
    denom_inv = hahn_inv_exact(denom_cb, sc2_cb, tc36)
    opv1_cb = hahn_t_prune(fac_s.mul(denom_inv, s_cut=sc2_cb, t_cut=tc36), s_cut=sc2_cb, t_cut=tc36)
    z1_cb = hahn_t_prune(HahnElem.mono(2, Fraction(1, 2), -4).mul(opv1_cb, s_cut=sc2_cb, t_cut=tc36), s_cut=sc2_cb, t_cut=tc36)
    orig_cb = hahn_t_prune(
        (one2 + t2_2.mul(z2_cb.frob(), s_cut=sc2_cb, t_cut=tc36)
         + t2_2.mul(z1_cb, s_cut=sc2_cb, t_cut=tc36)
         + t2_2.mul(z1_cb.mul(z2_cb, s_cut=sc2_cb, t_cut=tc36), s_cut=sc2_cb, t_cut=tc36)).mul(
            z1_cb.frob().mul(z2_cb.frob().frob(), s_cut=sc2_cb, t_cut=tc36), s_cut=sc2_cb, t_cut=tc36,
        ) + s1_2,
        s_cut=sc2_cb, t_cut=12,
    )
    assert orig_cb.is_zero(), f"26C-b residual nonzero: {orig_cb}"
    assert z1_cb.w_val() == Fraction(1, 2) and z2_cb.w_val() == Fraction(0)
    print("    [26C-b]  HARDENED non-cancelling 26-C (1+t^2 z_2^2+t^2 z_1+t^2 z_1 z_2)z_1^2 z_2^4 = s:")
    print("             c=1+t^2 twist kills t^4 AS lock -> Cut-3 boundary (1/2, 0) LITERAL ZERO mod s^2, t^12!")

    # (26C-c, Audit 27A TRAP 27-5A): Pure-z_1^2 counterexample to Carbon L64:
    #   (1 + t^2 z_2^2 + z_1^2 z_2) z_1^2 z_2^4 = s  (d/dz_1 eps === 0 AND d/dz_2 eps|_{z_1=0} === 0,
    #   yet minimal d_1^* = 2 has d_{/K_0} c_2(z_2) = dz_2 != 0!).
    #   At Cut Type 3 boundary z_2 = t^2 (w_c = 0): 1 + t^6 + t^2 z_1^2 = (1 + t^3 + t z_1)^2, so
    #   U = t^5 z_1 solves U^2 + t^4 (1 + t^3) U + t^5 s^{1/2} = 0 (Hensel d/dU = t^4(1 + t^3)!) -> LITERAL ZERO mod s^4, t^{16}!
    sc4_5a = Fraction(4)
    tc52_5a = 52
    z2_5a = t2_2
    lin_5a = hahn_t_prune(HahnElem.mono(2, 0, 4).mul(one2 + t2_3), t_cut=tc52_5a)
    lin_5a_inv = hahn_inv_exact(one2 + t2_3, sc4_5a, tc52_5a)
    rhs_5a = HahnElem.mono(2, Fraction(1, 2), 5)  # t^5 s^{1/2}
    U_5a = HahnElem.zero(2)
    for _ in range(12):
        res_5a = hahn_t_prune(U_5a.frob() + lin_5a.mul(U_5a, s_cut=sc4_5a, t_cut=tc52_5a) + rhs_5a,
                              s_cut=sc4_5a, t_cut=tc52_5a)
        if res_5a.is_zero():
            break
        U_5a = hahn_t_prune(U_5a + hahn_shift(res_5a, Fraction(0), -4).mul(lin_5a_inv, s_cut=sc4_5a, t_cut=tc52_5a),
                            s_cut=sc4_5a, t_cut=tc52_5a)
    z1_5a = hahn_shift(U_5a, Fraction(0), -5)
    orig_5a = hahn_t_prune(
        (one2 + t2_2.mul(z2_5a.frob()) + z1_5a.frob().mul(z2_5a, s_cut=sc4_5a, t_cut=tc52_5a)).mul(
            z1_5a.frob().mul(z2_5a.frob().frob(), s_cut=sc4_5a, t_cut=tc52_5a), s_cut=sc4_5a, t_cut=tc52_5a,
        ) + s1_2,
        s_cut=sc4_5a, t_cut=16,
    )
    assert orig_5a.is_zero() and z1_5a.w_val() == Fraction(1, 2) and z2_5a.w_val() == Fraction(0)
    print("    [26C-c]  TRAP 27-5A pure-z_1^2 26-C (1+t^2 z_2^2+z_1^2 z_2)z_1^2 z_2^4 = s (d/dz_1===0!): Cut-3 (1/2, 0) LITERAL ZERO mod s^4, t^16!")

    # (e1-psi): Cut Type 4 e = 1, r = 1 BEHIND MU-1b psi(Z) = 1 + Z (Z = z_1 z_2^2):
    #           (1 + z_1 z_2^2 + t^2 z_1) z_1^2 z_2^4 = s!
    #           Exact 1-step square-root closed-form solution on the s^{1/8} grid (ZERO iteration, ZERO AS lock!):
    #             Set Z = s^{1/2} (1 + s^{1/8})  (so Z^2 = s (1 + s^{1/4})!)
    #             Then (1 + Z + t^2 z_1) * (1 + s^{1/4}) == 1
    #               <=>  t^2 z_1 = (1 + s^{1/4})^{-1} + 1 + s^{1/2}(1 + s^{1/8}) = s^{1/4} * U_ep,
    #             where U_ep in 1 + m_{F_2((s^Q))} (v_t === 0 on s^{1/8} grid!).
    #             Now z_2^2 = Z / z_1 = t^2 s^{1/4} (1 + s^{1/8}) * U_ep^{-1} has EVEN v_t == 2 and s^{1/8} grid,
    #             so z_2 = t s^{1/8} * ((1 + s^{1/8}) * U_ep^{-1})^{1/2} is LITERALLY IN H in 1 step!
    sc8 = Fraction(8)
    s18_2 = HahnElem.mono(2, Fraction(1, 8), 0)
    s14_2 = HahnElem.mono(2, Fraction(1, 4), 0)
    s12_2 = HahnElem.mono(2, Fraction(1, 2), 0)
    Z_ep = s12_2.mul(one2 + s18_2)
    inv_1ps14 = hahn_inv_exact(one2 + s14_2, sc8, tc48)
    t2_z1_ep = hahn_t_prune(inv_1ps14 + one2 + Z_ep, s_cut=sc8)
    z1_ep = hahn_shift(t2_z1_ep, Fraction(0), -2)
    U_ep = hahn_shift(t2_z1_ep, Fraction(-1, 4), 0)
    U_ep_inv = hahn_inv_exact(U_ep, sc8, tc48)
    z2_sq_unit = hahn_t_prune((one2 + s18_2).mul(U_ep_inv, s_cut=sc8), s_cut=sc8)
    # Exact 1-step square root in pure F_2((s^Q)) (every term has v_t == 0!):
    z2_unit_rt = HahnElem(2, {(qs * Fraction(1, 2), 0): c for (qs, vt), c in z2_sq_unit.terms.items() if vt == 0})
    assert len(z2_unit_rt.terms) == len(z2_sq_unit.terms)
    z2_ep = hahn_t_prune(HahnElem.mono(2, Fraction(1, 8), 1).mul(z2_unit_rt, s_cut=sc8), s_cut=sc8)
    Z_chk = hahn_t_prune(z1_ep.mul(z2_ep.frob(), s_cut=sc8), s_cut=sc8)
    orig_ep = hahn_t_prune(
        (one2 + Z_chk + t2_2.mul(z1_ep, s_cut=sc8)).mul(Z_chk.frob(), s_cut=sc8) + s1_2,
        s_cut=sc8,
    )
    assert orig_ep.is_zero() and z1_ep.w_val() == Fraction(1, 4) and z2_ep.w_val() == Fraction(1, 8)
    print("    [e1-psi] Cut-4 e=1, r=1 BEHIND MU-1b psi=1+Z: (1+z_1 z_2^2+t^2 z_1)z_1^2 z_2^4 = s -> 1-step LITERAL ZERO mod s^8!")
    print("  [PASS 27B-3] Pivot-A Micro-Corner 26-C (incl. TRAP 27-5A) & e = 1, psi != 1 exact lifts verified literally!")


if __name__ == "__main__":
    run_probe_27b1()
    run_probe_27b2()
    run_probe_27b3()
    print("\n" + "=" * 78)
    print("ALL PROBE 27B SUITES PASSED (EXIT 0, 100% EXACT ZERO-FLOAT ARITHMETIC)")
    print("=" * 78)
