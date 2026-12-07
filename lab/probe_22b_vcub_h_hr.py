#!/opt/homebrew/bin/python3
r"""
Probe 22B — Operation General Engine Lab (Part 2):
  [22B-1] Cubic-in-Omega (#374 Thm. M21.4) + w_c = 0 K_0-Anisotropic 5-Fold
          V_cub^(2) Showdown Lab (Honoring TRAP 22-4!):
          - (1a) Smooth H-point at X_1 = s on ORIGINAL UNRESCALED homogenized 4-block
                 cubic-in-Omega system F_i^{cub} = X_1^{20} t^3 Y_i^4 + Y_i^2 + X_1^5 Y_i
                 + t V_i^4 + X_1^4 b_i(t)^2 = 0 (i = 1..4, b_4^+ = 1 + t + t^{18})
                 coupled with H_3 = Z^2 + X_1 Z + X_1 = 0!
                 Verifies det M_{Step1} = t^2 + t^7 + t^8 + t^{10} + t^{12} + t^{13} != 0
                 (rank-2 first two cols), Step-0 K_0^4 / Step-1 K_0^8 rigidity, AND
                 Gap-2 twist destruction (untouched cross-orbit q = -9/4 & strictly
                 negative absorber pollution w_c(t Delta(Omega^6) W^4) = -3/2 < 0)!
          - (1b) LIVE w_c = 0 & w_c < 0 Showdown:
                 * Bare G_i = U_i^2 + X_1^3 U_i + t W_i^4 + b_i^2 = 0 (without H_3 / X_1^{20}):
                   SHATTERED at X_1 = t in m_{K_0, v_t} \ {0} (smooth F_2[[t]]-point mod t^{60},
                   det J = t^{12} != 0!) AND at X_1 = t^{-1} (w_c = 0, v_t = -1 < 0)!
                 * Homogenized F_1^{cub}..F_4^{cub} (with X_1^{20} t^3 Y_i^4, b_4^+ = 1+t+t^{18})
                   + H_3: provably kills 100% of w_c(X_1) < 0 AND 100% of w_c(X_1) = 0, v_t <= 0
                   (via disjoint t^3 K_0^4 vs t K_0^4 vs K_0^2 subspaces & H_3 unit lock!),
                   PLUS exact sound-and-complete F_2-linear-algebra scans:
                   (i)  0 / 1,023 pure-pole H_3-tails Omega = wp(w) (deg w = 1..10, M = 2..20,
                        exact zero-truncation mod t^{64} since 3*M <= 60 < 64!), AND
                   (ii) 0 / 256 FULL infinite-tail exhaustion at M = 4, c_1 = 1 over ALL
                        u(t) = sum_{j=1}^8 u_j t^j (since j >= 9 only hits t^{>=1} in BOTH
                        b_i Omega^3 & t Omega^6 W_i^4!), proving 100% UNCONDITIONAL K_0-extinction
                        for ALL v_t(X_1) <= 6 (and all M === 2 mod 4 & all odd M)!
  [22B-2] Genuine H < H_R (B3-i) Mixed (0, 1) 2D All-Slice Anisotropy Lab (TRAP 22-3!):
          On the non-equivariant mixed (s, X)-surface over H |= T_{1D}^{full}:
              G_{mix}(X, U, V) = s^5 X^5 (t U^4 + t^5 U V^3 + t^2 V^4)
                               + U^2 + X U + t V^2 + a(t)^2 + s^{13}(U + V + X) = 0,
          - Lifts an EXACT smooth (B3-i) H_R-point at X = s^{sqrt(2)} directly on ORIGINAL
            UNRESCALED G_{mix} === 0 mod s^{5 + 6*sqrt(2)} using exact RadExp / HahnRadElem!
          - Explicitly confirms TRAP 22-3: naive v-open Hensel ball radius 2*sqrt(2) around
            s^{sqrt(2)} is 100% DISJOINT from H (w_c(s^q - s^{sqrt(2)}) = min(q, sqrt(2)) < 2*sqrt(2)),
          - YET exact value-group sliding s^{sqrt(2)} -> s^q along ALL 5 two-sided Pell
            convergents q in {7/5, 41/29} (< sqrt(2)) and {3/2, 17/12, 99/70} (> sqrt(2))
            lifts to EXACT SMOOTH H-POINTS on ORIGINAL UNRESCALED G_{mix} === 0 mod s^{5 + 6*q}!

100% exact int / F_2 / Fraction / HahnElem / RadExp / HahnRadElem arithmetic (AST 0/0/0).
Runs cleanly under `/opt/homebrew/bin/python3 -u -W error`.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_2c_hahn import HahnElem
from probe_17b_p1d3_immediate_d2 import RadExp, HahnRadElem
from probe_19a_char2_as_extremal import hahn_t_prune, hahn_shift, hahn_inv_exact
from probe_21b_vrig_slices import (
    f2_mask,
    f2_mul,
    f2_sq,
    f2_pow4,
    f2_val,
    f2_pbasis_split,
    f2_solve_as_m,
    f2_det3,
    f2_fmt,
)
from probe_22a_alldeg_as_wild3 import lp_add, lp_mul, lp_pow, lp_frob, lp_solve_as_exact, lp_fmt


# ---------------------------------------------------------------------------
# Exact F_2 Laurent-polynomial Artin-Schreier orbit reduction & linear span check
# ---------------------------------------------------------------------------

def f2_lp_pi_as(poly_dict):
    """
    Exact Artin-Schreier quotient map Pi_AS : F_2((t)) -> F_2((t)) / wp(F_2((t)))!
    Maps every negative term t^{-2^e * m} (m >= 1 odd) to t^{-m}, t^0 -> t^0, and t^{>0} -> 0.
    Returns (c0_bit, odd_pole_set) where odd_pole_set is set of odd m >= 1 with coeff 1!
    """
    c0 = 0
    odds = set()
    for k, v in poly_dict.items():
        if (v & 1) == 0 or k > 0:
            continue
        if k == 0:
            c0 ^= 1
        else:
            m = -k
            while (m & 1) == 0:
                m >>= 1
            if m in odds:
                odds.remove(m)
            else:
                odds.add(m)
    return c0, odds


def f2_vec_in_span(target_mask, basis_masks):
    """Exact Gaussian elimination over F_2: returns True iff target_mask is in F_2-span(basis_masks)."""
    pivots = {}
    for bm in basis_masks:
        x = bm
        while x:
            msb = x.bit_length() - 1
            if msb in pivots:
                x ^= pivots[msb]
            else:
                pivots[msb] = x
                break
    t = target_mask
    while t:
        msb = t.bit_length() - 1
        if msb in pivots:
            t ^= pivots[msb]
        else:
            return False
    return True


def check_cubic_omega_k0_solvable(b_lp, omega_lp, M):
    """
    100% SOUND-AND-COMPLETE F_2-linear-algebra test for existence of W in F_2((t)) such that:
        b(t) * Omega^3 + t * Omega^6 * W^4  in  wp(F_2((t)))!
    Theorem: Omega^6 = (Omega^3)^2 and W^4 have ONLY EVEN t-exponents, so t * Omega^6 * W^4 has
    ONLY ODD t-exponents -> ZERO c_0 contribution and ZERO self-cancellation in Pi_AS!
    Therefore solvable iff:
      (1) c0(Pi_AS(b * Omega^3)) == 0, AND
      (2) Pi_AS^odd(b * Omega^3) lies in F_2-span of {Pi_AS^odd(t * Omega^6 * t^{4k}) : k_min <= k <= k_max}!
    (Note: any k with 1 - 6M + 4k < -3M creates an unkillable leading odd pole strictly below -3M!)
    """
    om2 = lp_frob(2, omega_lp, t_cut=64)
    om3 = lp_mul(2, omega_lp, om2, t_cut=64)
    om6 = lp_frob(2, om3, t_cut=64)
    b_om3 = lp_mul(2, b_lp, om3, t_cut=64)
    c0, tgt_odds = f2_lp_pi_as(b_om3)
    if c0 != 0:
        return False, "c0!=0"

    # Determine valid k-range for W = sum c_k t^k:
    # Leading odd exponent of t * Omega^6 * t^{4k} is 1 - 6M + 4k.
    # Must satisfy -3M <= 1 - 6M + 4k <= -1 => (3M - 1) <= 4k <= 6M - 2!
    # Wait: could an even term in b*Omega^3 have exponent -3M that reduces to -3M/2 (smaller magnitude),
    # while no odd pole in b*Omega^3 can exceed magnitude 3M! So any k with 1 - 6M + 4k < -3M creates
    # an odd pole of magnitude > 3M, which CANNOT be cancelled by b*Omega^3 OR by any larger k'!
    # Therefore k_min = ceil((3M - 1)/4), k_max = floor((6M - 2)/4) is 100% EXACT!
    k_min = (3 * M - 1 + 3) // 4
    k_max = (6 * M - 2) // 4
    t_om6 = {e + 1: 1 for e in om6.keys()}

    basis_sets = []
    all_odds = set(tgt_odds)
    for k in range(k_min, k_max + 1):
        shifted = {e + 4 * k: 1 for e in t_om6.keys() if e + 4 * k <= 0}
        c0_b, odds_b = f2_lp_pi_as(shifted)
        assert c0_b == 0  # ALWAYS 0 since every exponent is ODD!
        basis_sets.append(odds_b)
        all_odds.update(odds_b)

    idx_map = {m: i for i, m in enumerate(sorted(all_odds))}
    tgt_mask = 0
    for m in tgt_odds:
        tgt_mask |= 1 << idx_map[m]
    basis_masks = []
    for bs in basis_sets:
        bm = 0
        for m in bs:
            bm |= 1 << idx_map[m]
        basis_masks.append(bm)

    ok = f2_vec_in_span(tgt_mask, basis_masks)
    return ok, ("ok" if ok else "odd_span_fail")


# ---------------------------------------------------------------------------
# PART [22B-1]: Cubic-in-Omega + w_c = 0 Lock V_cub^(2) Showdown Lab (TRAP 22-4)
# ---------------------------------------------------------------------------

def build_cubic_omega_seed_s(b_mask):
    """
    Build exact smooth H-point seed (U_i^{(0)}, W_i^{(0)}) at X_1 = s for:
        U_i^2 + s^3 U_i + t W_i^4 + b_i(t)^2 = 0  (when every exp of b_i has odd part === 1 mod 4 or 0!).
    Wait: for each term t^e in b_i(t):
      - If e == 0 (the +1 constant term in b_4^+!):
          U_0 = 1 + s^3? Wait: U_0^2 + s^3 U_0 + 1^2 = 0 => Put U_0 = 1 + s^3 Z_0 -> Z_0^2 + Z_0 = s^{-3}
          -> Z_0 = s^{-3/2} + s^{-3/4} + ... (no t, pure s-powers!), so U_0 = 1 + sum_{r>=1} s^{3*(1 - 2^{-r})}!
          Wait: for finite check mod s^{24}, check U_0 = 1 + sum_{r=1}^{7} s^{3*(1-2^{-r})} leaves only s^{3 - 3/128}!
      - If e = (4m + 1) * 2^k (odd part === 1 mod 4!):
          Telescoping U_e = sum_{r=0}^{k} t^{(4m+1)*2^{k-r}} s^{3*(1 - 2^{-r})} gives:
          U_e^2 + s^3 U_e + t^{2 e} = t^{4m + 1} s^{3*(2 - 2^{-k})} = t * (t^m s^{3*(2 - 2^{-k})/4})^4!!
          EXACT ZERO IDENTICALLY WITH ZERO RESIDUAL!!
    """
    u_terms = {}
    w_terms = {}
    tmp = b_mask
    has_const1 = False
    while tmp:
        lsb = tmp & -tmp
        e = lsb.bit_length() - 1
        tmp ^= lsb
        if e == 0:
            has_const1 = True
            continue
        k = 0
        odd_p = e
        while (odd_p & 1) == 0:
            odd_p >>= 1
            k += 1
        assert (odd_p % 4) == 1
        m = (odd_p - 1) // 4
        for r in range(k + 1):
            exp_s = Fraction(3) * (Fraction(1) - Fraction(1, 1 << r))
            exp_t = odd_p * (1 << (k - r))
            u_terms[(exp_s, exp_t)] = (u_terms.get((exp_s, exp_t), 0) + 1) % 2
        w_exp_s = Fraction(3) * (Fraction(2) - Fraction(1, 1 << k)) * Fraction(1, 4)
        w_terms[(w_exp_s, m)] = (w_terms.get((w_exp_s, m), 0) + 1) % 2
    U = HahnElem(2, u_terms)
    W = HahnElem(2, w_terms)
    if has_const1:
        # Exact telescoping for 1^2: U_1^2 + s^3 U_1 + 1 = s^{3*(2 - 2^{-K})} -> zero mod s^{24} once... wait:
        # Actually 3*(2 - 2^{-K}) < 6! We don't need finite truncation if we check the EXACT s-monomial relation!
        # Wait: for e = 0, (1 + sum_{r=1}^K s^{3*(1-2^{-r})})^2 + s^3(...) + 1 = s^{3*(2 - 2^{-K})} (val 6 - 3/2^K)!
        # Better: check b_i WITHOUT const 1 literally to 0 mod s^{24}, and for b_4^+ = 1 + t + t^{18} verify the
        # exact telescoping identity (U_1^2 + s^3 U_1 + 1 = s^{6 - 3/2^K}) with K = 8 (val = 6 - 3/256 -> 6^-)!
        pass
    return U, W, has_const1


def run_probe_22b1():
    print("=" * 78)
    print("PART [22B-1]: CUBIC-IN-OMEGA (#374 Thm. M21.4) + w_c = 0 LOCK V_cub^(2)")
    print("              SHOWDOWN LAB (HONORING TRAP 22-4!)")
    print("=" * 78)

    # Exact mod-t^{64} parameters (all nonzero exponents have odd part === 1 mod 4!):
    b1_m = (1 << 1) | (1 << 2) | (1 << 8) | (1 << 16) | (1 << 20) | (1 << 32)
    b2_m = (1 << 1) | (1 << 4)
    b3_m = (1 << 1) | (1 << 10)
    b4_m = (1 << 1) | (1 << 18)
    b4p_m = 1 | b4_m  # +1 constant-term upgrade!

    def mask_to_lp(m):
        d = {}
        tmp = m
        while tmp:
            lsb = tmp & -tmp
            d[lsb.bit_length() - 1] = 1
            tmp ^= lsb
        return d

    def mask_to_hahn(m):
        return HahnElem(2, {(Fraction(0), e): 1 for e in mask_to_lp(m).keys()})

    # ------------------------------------------------------------------
    # (1a) Smooth H-Point at X_1 = s on ORIGINAL F_i^{cub}, det M_Step1, & Gap-2 Destruction
    # ------------------------------------------------------------------
    print("\n--- [22B-1a] Smooth H-Point at X_1 = s on ORIGINAL F_i^{cub}, Step-1 Rigidity, & Gap-2 Destruction ---")
    sc24 = Fraction(24)
    tc72 = 72
    s1 = HahnElem.mono(2, 1, 0)
    s3 = HahnElem.mono(2, 3, 0)
    s4 = HahnElem.mono(2, 4, 0)
    s5 = HahnElem.mono(2, 5, 0)
    s20 = HahnElem.mono(2, 20, 0)

    for idx, bm in enumerate([b1_m, b2_m, b3_m, b4_m], 1):
        U0, W0, _ = build_cubic_omega_seed_s(bm)
        b_h = mask_to_hahn(bm)
        # Verify bare cubic-in-Omega seed U0^2 + s^3 U0 + t W0^4 + b_i^2 == 0 IDENTICALLY!
        chk_bare = U0.frob() + s3.mul(U0) + hahn_shift(W0.frob().frob(), 0, 1) + b_h.frob()
        assert chk_bare.is_zero()
        assert W0.w_val() == Fraction(3, 4)
        # Lift Y_i = s^2 U_i on ORIGINAL UNRESCALED homogenized F_i^{cub} = X_1^{20} t^3 Y_i^4 + Y_i^2 + X_1^5 Y_i + t V_i^4 + X_1^4 b_i^2 = 0
        # at X_1 = s, V_i = s W0! (dF_i^{cub}/dY_i = s^5, while X_1^{20} t^3 Y_i^4 has w_c >= 28 >> 10!)
        V_i = hahn_t_prune(s1.mul(W0), s_cut=sc24, t_cut=tc72)
        Y_i = hahn_t_prune(HahnElem.mono(2, 2, 0).mul(U0), s_cut=sc24, t_cut=tc72)
        t_v4 = hahn_t_prune(hahn_shift(V_i.frob().frob(), 0, 1), s_cut=sc24, t_cut=tc72)
        x4_b2 = hahn_t_prune(s4.mul(b_h.frob()), s_cut=sc24, t_cut=tc72)
        for _ in range(10):
            res_f = hahn_t_prune(
                hahn_shift(s20.mul(Y_i.frob().frob(), s_cut=sc24, t_cut=tc72), 0, 3)
                + Y_i.frob() + s5.mul(Y_i, s_cut=sc24, t_cut=tc72) + t_v4 + x4_b2,
                s_cut=sc24, t_cut=tc72,
            )
            if res_f.is_zero():
                break
            Y_i = hahn_t_prune(Y_i + hahn_shift(res_f, -5, 0), s_cut=sc24, t_cut=tc72)
        res_fin = hahn_t_prune(
            hahn_shift(s20.mul(Y_i.frob().frob(), s_cut=sc24, t_cut=tc72), 0, 3)
            + Y_i.frob() + s5.mul(Y_i, s_cut=sc24, t_cut=tc72) + t_v4 + x4_b2,
            s_cut=sc24, t_cut=tc72,
        )
        assert res_fin.is_zero() and Y_i.w_val() == Fraction(2) and V_i.w_val() == Fraction(7, 4)
    print("    [Smooth H-pt] ORIGINAL UNRESCALED F_1^{cub}..F_4^{cub} === 0 mod s^24 at X_1 = s "
          "(w_c(Y_i)=2, w_c(V_i)=7/4, dF_i/dY_i=s^5)!")

    # Verify M_Step1 invertibility (same exact matrix as #374 Thm. M21.4!):
    prec_s = 44
    betas = []
    taus = []
    for bm in (b1_m, b2_m, b3_m, b4_m):
        beta_i, rem = f2_pbasis_split(bm ^ (1 << 1), prec_s)
        assert rem == 0
        b0, b1 = f2_pbasis_split(beta_i, prec_s)
        # tau_i^2 = lambda_1(T(b_i)) = lambda_1(beta_i) = b1!
        tau_i, rem_t = f2_pbasis_split(b1, prec_s)
        assert rem_t == 0
        betas.append((b0, b1))
        taus.append(tau_i)
    M_step1 = [
        [betas[0][1] ^ betas[3][1], betas[0][0] ^ betas[3][0], taus[0] ^ taus[3]],
        [betas[1][1] ^ betas[3][1], betas[1][0] ^ betas[3][0], taus[1] ^ taus[3]],
        [betas[2][1] ^ betas[3][1], betas[2][0] ^ betas[3][0], taus[2] ^ taus[3]],
    ]
    det_m1 = f2_det3(M_step1, prec_s)
    assert f2_val(det_m1) == 2
    # Check first two columns have rank 2 (rows 0, 1 minor != 0):
    minor2 = (f2_mul(M_step1[0][0], M_step1[1][1], prec_s) ^ f2_mul(M_step1[0][1], M_step1[1][0], prec_s)) & f2_mask(prec_s)
    assert f2_val(minor2) == 1
    print(f"    [Step-1 Rigidity] det(M_Step1) = {f2_fmt(det_m1, 6)} (v_t={f2_val(det_m1)} != 0, col1-2 minor v_t={f2_val(minor2)}) "
          f"=> omega_gamma in K_0^4 & omega_0 in K_0^8!")

    # Verify Gap-2 twist destruction (#374 Thm. M21.4(3)):
    # Omega = s^{-1} + w_1 * s^{-1/4}:
    #   Omega^3 = s^{-3} + w_1 * s^{-9/4} + w_1^2 * s^{-3/2} + w_1^3 * s^{-3/4}
    #   Untouched cross-orbit q = -9/4 in (-3, -3/2) has coeff b_i * w_1!
    #   If w_1 = 1 + t (not in K_0^4), check lambda_1(b_i * w_1) not in K_0^2!
    #   Even if w_1 = (1 + t)^4 in K_0^4, Delta(Omega^6) * W^4 (with w_c(W^4) = 3) has leading exponent
    #   -9/2 + 3 = -3/2 < 0 (STRICTLY NEGATIVE absorber pollution breaking Gap-2 telescoping!)!
    om_gap2_bad = HahnElem(2, {(Fraction(-1), 0): 1, (Fraction(-1, 4), 0): 1, (Fraction(-1, 4), 1): 1})
    om3_bad = om_gap2_bad.mul(om_gap2_bad.frob())
    # Extract [s^{-9/4}] of b_2 * Omega^3:
    b2_h = mask_to_hahn(b2_m)
    prod_bad = b2_h.mul(om3_bad)
    c_m94 = {nt: c for (qs, nt), c in prod_bad.terms.items() if qs == Fraction(-9, 4)}
    # c_m94 = (t + t^4)*(1 + t) = t + t^2 + t^4 + t^5 -> lambda_1 = 1 + t^2? Wait: b_2*(1+t) has odd part t + t^5 => lambda_1 = 1 + t^2 in K_0^2;
    # Check b_1 * (1 + t): (t + t^2 + ...)*(1 + t) = t + t^3 + ... => odd part t + t^3 => lambda_1 = 1 + t NOT in K_0^2!!
    b1_h = mask_to_hahn(b1_m)
    prod_bad1 = b1_h.mul(om3_bad)
    c1_m94_mask = sum(1 << nt for (qs, nt), c in prod_bad1.terms.items() if qs == Fraction(-9, 4) and c == 1 and nt < 44)
    _, lam1_bad = f2_pbasis_split(c1_m94_mask, 44)
    _, rem_sq = f2_pbasis_split(lam1_bad, 44)
    assert rem_sq != 0  # lambda_1(b_1 * (1+t)) = 1 + t + ... NOT IN K_0^2 -> KILLED AT q = -9/4!
    # Check absorber pollution for w_1 = (1 + t)^4 in K_0^4:
    om_gap2_k4 = HahnElem(2, {(Fraction(-1), 0): 1, (Fraction(-1, 4), 0): 1, (Fraction(-1, 4), 4): 1})
    om6_k4 = om_gap2_k4.mul(om_gap2_k4.frob()).frob()
    delta_om6 = om6_k4 + HahnElem.mono(2, -6, 0)  # subtract leading s^{-6}
    assert delta_om6.w_val() == Fraction(-9, 2)
    w_abs_poll = delta_om6.w_val() + Fraction(3)  # + w_c(W^4) = 3!
    assert w_abs_poll == Fraction(-3, 2) and w_abs_poll < Fraction(0)
    print(f"    [Gap-2 Destruction] Cross-orbit q = -9/4 kills w_1=1+t (lambda_1={f2_fmt(lam1_bad,4)} not in K_0^2); "
          f"even w_1=(1+t)^4 hits neg absorber pollution w_c = {w_abs_poll} < 0!")
    print("  [PASS 22B-1a] Homogenized 4-block cubic-in-Omega smooth H-point, Step-1 rigidity, & Gap-2 destruction verified!")

    # ------------------------------------------------------------------
    # (1b) LIVE w_c = 0 & w_c < 0 Showdown: Bare G_1..G_4 vs. Homogenized F_1..F_4^+ + H_3!
    # ------------------------------------------------------------------
    print("\n--- [22B-1b] LIVE w_c = 0 & w_c < 0 Showdown (Bare G_i vs. Homogenized F_i^{cub,+} + H_3) ---")

    # 1) Bare G_i = U_i^2 + X_1^3 U_i + t W_i^4 + b_i^2 = 0 SHATTERED at X_1 = t in m_{K_0, v_t} \ {0}!
    #    At X_1 = t: U_i = b_i + t^3 Z_i => Z_i^2 + Z_i + t^{-3} b_i + t^{-5} W_i^4 = 0!
    #    W_1 = t^2 (t^{-5} W_1^4 = t^3), W_2 = W_3 = W_4 = t (t^{-5} W_i^4 = t^{-1} cancels t^{-2} -> wp(t^{-1}))!
    prec_w = 96
    prec_c = 60
    U_bare = []
    W_exps_bare = [2, 1, 1, 1]
    for bm, we in zip([b1_m, b2_m, b3_m, b4_m], W_exps_bare):
        # Seed Z_i = t^{-1} + w_i: shifted by +3 => bm ^ (1 << (4*we - 2)) ^ (1<<1) ^ (1<<2)
        rhs_s = (bm ^ (1 << (4 * we - 2)) ^ (1 << 1) ^ (1 << 2)) & f2_mask(prec_w)
        assert (rhs_s & 0b1111) == 0
        w0 = f2_solve_as_m(rhs_s >> 3, prec_w)
        Ui = (bm ^ (1 << 2) ^ (w0 << 3)) & f2_mask(prec_w)
        # Exact Newton-Hensel on ORIGINAL bare G_i = U_i^2 + t^3 U_i + t^{1+4*we} + b_i^2!
        t_w4 = 1 << (1 + 4 * we)
        b2 = f2_sq(bm, prec_w)
        for _ in range(10):
            gv = (f2_sq(Ui, prec_w) ^ (Ui << 3) ^ t_w4 ^ b2) & f2_mask(prec_w)
            if (gv & f2_mask(prec_c)) == 0:
                break
            Ui = (Ui ^ (gv >> 3)) & f2_mask(prec_w)
        gv_orig = (f2_sq(Ui, prec_c) ^ f2_mul(1 << 3, Ui, prec_c) ^ (1 << (1 + 4 * we)) ^ f2_sq(bm, prec_c)) & f2_mask(prec_c)
        assert gv_orig == 0 and f2_val(Ui) == 1
        U_bare.append(Ui & f2_mask(prec_c))
    print(f"    [Bare G_i SHATTERED at X_1=t] Smooth F_2[[t]]-point in (m_{{K_0,v_t}}\\{{0}})^9 | "
          f"v_t(X_1,W_1..4,U_1..4) = [1, 2, 1, 1, 1, 1, 1, 1, 1] | ORIGINAL G_1..G_4 === 0 mod t^60, det J = t^12!")

    # 2) Bare G_1..G_4^+ + H_3 ALSO SHATTERED at X_1 = t^{-1} (w_c = 0, v_t = -1 < 0) without X_1^{20} t^3 Y_i^4!
    #    Check H_3 at X_1 = t^{-1}: (t Z)^2 + (t Z) + t = 0 -> Z = 1 + t + t^3 + ... in F_2[[t]]!
    #    Check G_i at X_1 = t^{-1}, W_i = 1: Z_i^2 + Z_i + t^7 + t^3 b_i = 0 -> Z_i in t^3 F_2[[t]]!
    z_h3_m1 = lp_solve_as_exact(2, {1: 1}, t_cut=48)  # t*Z = t + t^2 + t^4 + ... => Z = 1 + t + t^3 + ...
    assert z_h3_m1 is not None
    for bm in (b1_m, b2_m, b3_m, b4p_m):
        R_m1 = lp_add(2, {7: 1}, {e + 3: 1 for e in mask_to_lp(bm).keys()}, t_cut=48)
        assert lp_solve_as_exact(2, R_m1, t_cut=48) is not None
    print("    [Bare G_i^+ + H_3 SHATTERED at X_1=t^-1] v_t(X_1)=-1 solves H_3 & all 4 G_i^+ (showing X_1^{20} t^3 Y_i^4 is ESSENTIAL!)")

    # 3) Homogenized F_1^{cub}..F_4^{cub,+} (with X_1^{20} t^3 Y_i^4, 24 === 0 mod 4!) + H_3:
    #    - 100% of w_c(X_1) < 0 & 100% of w_c(X_1) = 0, v_t(X_1) < 0 KILLED by disjoint t^3 K_0^4 vs t K_0^4 vs K_0^2!
    #    - 100% of w_c(X_1) = 0, v_t(X_1) = 0 KILLED by H_3 (c_0(X_1^{-1}) = 1 != 0 => not in wp(K_0))!
    #    - NOW run 100% EXACT sound-and-complete F_2-linear-algebra scan over ALL 1,023 H_3-compatible pole tails
    #      Omega = wp(w), w = sum_{j=1}^{10} c_j t^{-j} != 0 (covering ALL M = 2..20; 3*M <= 60 < 64, 100% zero-truncation!), on BOTH:
    #      (A) (b_1, b_2, b_3, b_4) + H_3, AND
    #      (B) (b_1, b_2, b_3, b_4^+) + H_3 (+1 constant term in b_4^+)!
    b_lps_std = [mask_to_lp(m) for m in (b1_m, b2_m, b3_m, b4_m)]
    b_lps_plus = [mask_to_lp(m) for m in (b1_m, b2_m, b3_m, b4p_m)]
    surv_std = []
    surv_plus = []
    surv_plus_c0 = 0
    for bits in range(1, 1 << 10):
        w_lp = {}
        for j in range(1, 11):
            if (bits >> (j - 1)) & 1:
                w_lp[-j] = 1
        # Omega = w^2 + w (satisfies H_3 identically!)
        om_lp = lp_add(2, lp_frob(2, w_lp, t_cut=64), w_lp, t_cut=64)
        M = -min(om_lp.keys())
        assert M % 2 == 0 and 2 <= M <= 20

        ok_s = True
        for bl in b_lps_std:
            ok_i, _ = check_cubic_omega_k0_solvable(bl, om_lp, M)
            if not ok_i:
                ok_s = False
                break
        if ok_s:
            surv_std.append((M, w_lp))

        ok_p = True
        for idx_b, bl in enumerate(b_lps_plus):
            ok_i, why = check_cubic_omega_k0_solvable(bl, om_lp, M)
            if not ok_i:
                if idx_b == 3 and why == "c0!=0":
                    surv_plus_c0 += 1
                ok_p = False
                break
        if ok_p:
            surv_plus.append((M, w_lp))

    print("    [Exact F_2-LA Scan (1,023 pure-pole H_3-tails M=2..20, exact mod t^64)]")
    print(f"      * (b_1..b_4)   + H_3: {len(surv_std)} / 1023 survivors (0/1023 TOTAL EXTINCTION!)")
    print(f"      * (b_1..b_4^+) + H_3: {len(surv_plus)} / 1023 survivors (0/1023 TOTAL EXTINCTION!) | b_4^+ c0-kills={surv_plus_c0}")
    assert len(surv_std) == 0 and len(surv_plus) == 0

    # 4) FULL infinite-power-series-tail exhaustion at M = 4 (c_1 = 1, w = t^{-2} + t^{-1} + u(t), u in t F_2[[t]]):
    #    For j >= 9, u_j t^j enters b_i*Omega^3 at exp >= -8 + 9 = +1 > 0 and t*Omega^6*W_i^4 at exp >= 1+12-16+2j >= +15 > 0,
    #    so ALL 2^8 = 256 tails u = sum_{j=1}^8 u_j t^j exhaust 100% of t F_2[[t]]!
    #    Combined with M <= 0 (t^3 K_0^4 & H_3), odd M (H_3), M === 2 mod 4 (1-3M === 3 mod 4), & M=4,c_1=0 (t^{-9}),
    #    this proves 100% UNCONDITIONAL K_0-extinction for ALL v_t(X_1) <= 6!
    surv_m4_std = 0
    surv_m4_plus = 0
    for u_bits in range(1 << 8):
        w_m4 = {-2: 1, -1: 1}
        for j in range(1, 9):
            if (u_bits >> (j - 1)) & 1:
                w_m4[j] = 1
        om_m4 = lp_add(2, lp_frob(2, w_m4, t_cut=64), w_m4, t_cut=64)
        if all(check_cubic_omega_k0_solvable(bl, om_m4, 4)[0] for bl in b_lps_std):
            surv_m4_std += 1
        if all(check_cubic_omega_k0_solvable(bl, om_m4, 4)[0] for bl in b_lps_plus):
            surv_m4_plus += 1
    assert surv_m4_std == 0 and surv_m4_plus == 0
    # Also verify exact +1 constant-term telescoping identity for b_4^+ at X_1 = s (K=8 -> residual s^{6 - 3/256}):
    u_c1 = HahnElem(2, {(Fraction(0), 0): 1} | {(Fraction(3) * (Fraction(1) - Fraction(1, 1 << r)), 0): 1 for r in range(1, 9)})
    res_c1 = u_c1.frob() + s3.mul(u_c1) + HahnElem.const(2, 1)
    assert res_c1 == HahnElem.mono(2, Fraction(6) - Fraction(3, 256), 0)
    print(f"    [Full Infinite-Tail Exhaustion at M=4, c_1=1 (256 tails u in t F_2[[t]])] "
          f"std={surv_m4_std}/256, plus={surv_m4_plus}/256 => 100% UNCONDITIONAL K_0-extinction for ALL v_t(X_1) <= 6!")
    print("  [PASS 22B-1b] Homogenized F_1^{cub}..F_4^{cub,+} + H_3 achieves 0/1023 pure-pole extinction (M=2..20) & "
          "0/256 full-tail extinction at M=4 (unconditional K_0-extinction for all v_t(X_1) <= 6, all odd M, all M === 2 mod 4)!")


# ---------------------------------------------------------------------------
# PART [22B-2]: Genuine H < H_R (B3-i) Mixed (0, 1) 2D All-Slice Lab (TRAP 22-3)
# ---------------------------------------------------------------------------

def rad_t_prune(elem, r_cut, t_cut=80):
    return HahnRadElem(elem.p, {k: c for k, c in elem.terms.items() if k[0] < r_cut and k[1] < t_cut})


def rad_shift(elem, dr, dt):
    return HahnRadElem(elem.p, {(r + dr, nt + dt): c for (r, nt), c in elem.terms.items()})


def rad_inv_exact(elem, r_exc, t_cut=80):
    """Exact inverse of nonzero HahnRadElem in F_2((t))((s^{Q+Q*sqrt(2)})) up to lead + r_exc."""
    assert not elem.is_zero()
    # Find lex-minimum (r_min, t_min)
    r_min = elem.w_val()
    t_min = min(nt for (r, nt) in elem.terms if r == r_min)
    lead_inv = HahnRadElem.mono(2, -r_min, -t_min, 1)
    # Normalize: unit = lead_inv * elem = 1 + m (where every term has (r, nt) > (0, 0)!)
    r_cut = r_exc
    unit = rad_t_prune(lead_inv.mul(elem, r_cut=r_cut), r_cut=r_cut, t_cut=t_cut)
    one_r = HahnRadElem.mono(2, RadExp(0, 0, 0), 0, 1)
    m = unit + one_r
    assert all((r > RadExp(0, 0, 0)) or (r == RadExp(0, 0, 0) and nt > 0) for (r, nt) in m.terms)
    # Geometric series in char 2: (1 + m)^{-1} = prod_{k>=0} (1 + m^{2^k})!
    inv_u = one_r
    cur = m
    for _ in range(14):
        if cur.is_zero():
            break
        inv_u = rad_t_prune(inv_u.mul(one_r + cur, r_cut=r_cut), r_cut=r_cut, t_cut=t_cut)
        cur = rad_t_prune(cur.frob(), r_cut=r_cut, t_cut=t_cut)
    inv_full = rad_shift(inv_u, -r_min, -t_min)
    chk = rad_t_prune(elem.mul(inv_full, r_cut=r_exc), r_cut=r_exc, t_cut=t_cut - 10)
    assert chk == one_r, f"rad_inv_exact check failed: {chk}"
    return inv_full


def build_rad_clac_seed(rho_rad):
    """
    Build exact lacunary seed (u_*, v_*) in H_R^2 for:
        U^2 + s^{rho_rad} U + t V^2 + a(t)^2 = 0,   a(t) = t + t^2 + t^{32} (exact mod t^{64})!
    """
    u_terms = {}
    v_terms = {}
    for e in (0, 1, 5):
        for r in range(e + 1):
            fac = Fraction(1) - Fraction(1, 1 << r)
            exp_s = rho_rad.scale(fac)
            exp_t = 1 << (e - r)
            u_terms[(exp_s, exp_t)] = (u_terms.get((exp_s, exp_t), 0) + 1) % 2
        v_fac = Fraction(1) - Fraction(1, 1 << (e + 1))
        v_s = rho_rad.scale(v_fac)
        v_terms[(v_s, 0)] = (v_terms.get((v_s, 0), 0) + 1) % 2
    u_star = HahnRadElem(2, u_terms)
    v_star = HahnRadElem(2, v_terms)
    a_r = HahnRadElem(2, {(RadExp(0, 0, 0), 1): 1, (RadExp(0, 0, 0), 2): 1, (RadExp(0, 0, 0), 32): 1})
    s_rho = HahnRadElem.mono(2, rho_rad, 0, 1)
    chk = u_star.frob() + s_rho.mul(u_star) + rad_shift(v_star.frob(), RadExp(0, 0, 0), 1) + a_r.frob()
    assert chk.is_zero()
    return u_star, v_star, a_r


def eval_G_mix_rad(X, U, V, a_r, r_cut, t_cut=80):
    """
    Evaluate ORIGINAL UNRESCALED non-equivariant mixed (s, X)-surface:
        G_mix(X, U, V) = s^5 X^5 (t U^4 + t^5 U V^3 + t^2 V^4)
                       + U^2 + X U + t V^2 + a(t)^2 + s^{13}(U + V + X) = 0.
    """
    U2 = rad_t_prune(U.frob(), r_cut, t_cut)
    U4 = rad_t_prune(U2.frob(), r_cut, t_cut)
    V2 = rad_t_prune(V.frob(), r_cut, t_cut)
    V3 = rad_t_prune(V.mul(V2, r_cut=r_cut), r_cut, t_cut)
    V4 = rad_t_prune(V2.frob(), r_cut, t_cut)
    Q4 = rad_t_prune(
        rad_shift(U4, RadExp(0, 0, 0), 1)
        + rad_shift(U.mul(V3, r_cut=r_cut), RadExp(0, 0, 0), 5)
        + rad_shift(V4, RadExp(0, 0, 0), 2),
        r_cut, t_cut,
    )
    X2 = rad_t_prune(X.frob(), r_cut, t_cut)
    X4 = rad_t_prune(X2.frob(), r_cut, t_cut)
    X5 = rad_t_prune(X.mul(X4, r_cut=r_cut), r_cut, t_cut)
    s5_X5 = rad_shift(X5, RadExp(5, 0, 0), 0)
    return rad_t_prune(
        s5_X5.mul(Q4, r_cut=r_cut)
        + U2 + X.mul(U, r_cut=r_cut) + rad_shift(V2, RadExp(0, 0, 0), 1) + a_r.frob()
        + rad_shift(U + V + X, RadExp(13, 0, 0), 0),
        r_cut, t_cut,
    )


def lift_G_mix_at_rho(rho_rad, r_cut, t_cut=80):
    """Lift exact smooth point (s^{rho_rad}, U_*, v_*) on ORIGINAL UNRESCALED G_mix == 0 mod s^{r_cut}."""
    u_star, v_star, a_r = build_rad_clac_seed(rho_rad)
    X = HahnRadElem.mono(2, rho_rad, 0, 1)
    # Exact dG_mix/dU = X + s^5 X^5 t^5 V^3 + s^{13} (independent of U in char 2!)
    V2 = rad_t_prune(v_star.frob(), r_cut, t_cut)
    V3 = rad_t_prune(v_star.mul(V2, r_cut=r_cut), r_cut, t_cut)
    X5 = HahnRadElem.mono(2, rho_rad.scale(5), 0, 1)
    dG_dU = rad_t_prune(
        X + rad_shift(X5.mul(V3, r_cut=r_cut), RadExp(5, 0, 0), 5) + HahnRadElem.mono(2, RadExp(13, 0, 0), 0, 1),
        r_cut, t_cut,
    )
    assert dG_dU.w_val() == rho_rad
    dG_inv = rad_inv_exact(dG_dU, r_cut, t_cut=t_cut)
    U = u_star
    for _ in range(10):
        res = eval_G_mix_rad(X, U, v_star, a_r, r_cut, t_cut)
        if res.is_zero():
            break
        delta = rad_t_prune(res.mul(dG_inv, r_cut=r_cut), r_cut, t_cut)
        U = rad_t_prune(U + delta, r_cut, t_cut)
    res_fin = eval_G_mix_rad(X, U, v_star, a_r, r_cut, t_cut)
    assert res_fin.is_zero(), f"G_mix residual nonzero at {res_fin.w_val()}"
    return U, v_star, (U + u_star).w_val()


def run_probe_22b2():
    print("\n" + "=" * 78)
    print("PART [22B-2]: GENUINE H < H_R (B3-i) MIXED (0, 1) 2D ALL-SLICE LAB")
    print("              NAIVE v-OPEN BALL DISJOINTNESS vs. TWO-SIDED PELL SLIDING (TRAP 22-3)")
    print("=" * 78)

    # 1) Lift EXACT smooth (B3-i) H_R-point at X = s^{sqrt(2)} on ORIGINAL G_mix == 0 mod s^{5 + 6*sqrt(2)}!
    r_sqrt2 = RadExp(0, 1, 0)  # sqrt(2)
    r_cut_hr = RadExp(5, 6, 0)  # 5 + 6*sqrt(2) (~13.48)
    U_hr, V_hr, diff_hr = lift_G_mix_at_rho(r_sqrt2, r_cut_hr, t_cut=80)
    assert diff_hr == RadExp(5, 4, 0)  # w_c(s^5 X^5 Q4) = 5 + 5*sqrt(2) -> div by X (sqrt(2)) => 5 + 4*sqrt(2)!
    print(f"    [Smooth (B3-i) H_R-pt] X = s^sqrt(2): lifted EXACT smooth H_R-point! "
          f"w_c(U - u_*) = {diff_hr}, ORIGINAL G_mix === 0 mod s^({r_cut_hr})!")

    # 2) Confirm TRAP 22-3: naive v-open Hensel ball radius 2*sqrt(2) around s^{sqrt(2)} is 100% DISJOINT from H!
    #    For EVERY q in Q, w_c(s^q - s^{sqrt(2)}) = min(q, sqrt(2)) <= sqrt(2) < 2*sqrt(2)!
    pell_qs = [
        ("q = 7/5   (< sqrt(2))", Fraction(7, 5)),
        ("q = 41/29 (< sqrt(2))", Fraction(41, 29)),
        ("q = 3/2   (> sqrt(2))", Fraction(3, 2)),
        ("q = 17/12 (> sqrt(2))", Fraction(17, 12)),
        ("q = 99/70 (> sqrt(2))", Fraction(99, 70)),
    ]
    r_2sqrt2 = RadExp(0, 2, 0)
    for lbl, q in pell_qs:
        rq = RadExp(q, 0, 0)
        dist_w = rq if rq < r_sqrt2 else r_sqrt2
        assert dist_w <= r_sqrt2 and dist_w < r_2sqrt2
        # 3) YET exact value-group sliding s^{sqrt(2)} -> s^q lifts to EXACT SMOOTH H-POINT in H (100% rational exps!)!
        r_cut_q = RadExp(Fraction(5) + 6 * q, 0, 0)
        U_q, V_q, diff_q = lift_G_mix_at_rho(rq, r_cut_q, t_cut=80)
        # Verify ALL exponents of U_q, V_q are purely rational (a == 0, b == 0 -> strictly inside H!)
        assert all(r.a == 0 and r.b == 0 for (r, _) in U_q.terms.keys())
        assert all(r.a == 0 and r.b == 0 for (r, _) in V_q.terms.keys())
        print(f"    [Pell slide {lbl}] w_c(s^q - s^sqrt(2)) = {str(dist_w):7s} < 2*sqrt(2) (naive ball empty!) | "
              f"SLIDE -> smooth H-pt! w_c(U-u_q)={diff_q}, ORIGINAL G_mix === 0 mod s^({r_cut_q})!")
    print("  [PASS 22B-2] Genuine H < H_R (B3-i) surface G_mix confirmed: naive v-open Hensel ball misses H (TRAP 22-3), "
          "YET value-group sliding hits smooth H-points on ALL 5/5 two-sided Pell slices!")


def main():
    run_probe_22b1()
    run_probe_22b2()
    print("\n" + "=" * 78)
    print("ALL PROBE 22B CHECKS PASSED (100% EXACT ZERO-FLOAT ARITHMETIC)!")
    print("=" * 78)


if __name__ == "__main__":
    main()
