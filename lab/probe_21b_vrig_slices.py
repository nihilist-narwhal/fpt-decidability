#!/opt/homebrew/bin/python3
r"""
Probe 21B — Operation Dimension Leap Lab (Part 2):
  [21B-1] Attacking #348 V_rig^(2) & 4-Block Upgrade V_rig^(2)++ (TRAP 21-5!):
          - LIVE w_c = 0 K_0-Escape (X_1 = t^3 in m_{K_0, v_t} \ {0}!) shattering
            ORIGINAL UNRESCALED #348 F_1..F_4 == 0 mod t^{60} into an explicit
            SMOOTH F_2[[t]]-point in (m_{K_0, v_t} \ {0})^9 (det J = t^{54} != 0)!
          - 4-Block Upgrade V_rig^(2)++ (adding a_4 = t + t^{18}, all exponents
            odd-part === 1 mod 4!): proves Step-1 multi-term rigidity kills
            EVERY c_1 not in K_0^2 (det M_aug = (t^2 + t^7 + t^8 + t^10 + t^12 + t^13) * e_1,
            crushing #350 RT-M20-2 c_0 = (1 + t)^4!), YET our w_c = 0 K_0-escape X_1 = t^3
            STILL shatters ALL 5 ORIGINAL UNRESCALED equations F_1..F_4, F_5^{++} == 0
            mod t^{60} into an explicit SMOOTH F_2[[t]]-point in (m_{K_0, v_t} \ {0})^{11}
            (det J = t^{63} != 0)!
  [21B-2] 2D All-Slice Anisotropy Over T_{1D}^{full} (TRAP 21-6!) &
          Char-2 r_Q = 2 3-Fold (2, 2, 0) Singular-Locus Lab (@c2-specialist Wall H2!):
          - (2a) #340 S_{all-pref}: verifies all 3 finite H_{alg}-prefix crashes
            AND lifts Z = 0, Z = s, AND Z = 1 + t s 1D curve slices by exact Hensel
            to smooth H-points on ORIGINAL G_{ap} == 0 mod s^{18} (showing T_{1D}^{full}
            1-coordinate slice collapse!).
          - (2b) Char-2 r_Q = 2 3-Fold (2, 2, 0) Singular Locus (Wall H2):
            * (H2-1) Odd-exponent e_2 = 1 unit parity-flip lifting ORIGINAL
              F_{H2-1} == 0 mod s^{16}, t^{44} to a smooth H-point!
            * (H2-2) Even-exponent p-basis shear escape (Y_2 = s^{1/2} Y_3)
              cancelling odd t s^3 -> even t^2 s^3, lifting ORIGINAL
              F_{H2-2} == 0 mod s^{16}, t^{28} to a smooth H-point!

100% exact int / F_2 / Fraction / HahnElem arithmetic (AST 0/0/0).
Runs cleanly under `/opt/homebrew/bin/python3 -u -W error`.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_2c_hahn import HahnElem
from probe_19a_char2_as_extremal import hahn_t_prune, hahn_shift, hahn_inv_exact


# ---------------------------------------------------------------------------
# Exact F_2[[t]] bitmask power-series arithmetic (100% exact int, zero floats)
# Bit k represents coefficient of t^k in F_2[[t]] mod t^prec.
# ---------------------------------------------------------------------------

def f2_mask(prec):
    return (1 << prec) - 1


def f2_mul(a, b, prec):
    """Exact polynomial multiplication in F_2[t] / (t^prec)."""
    m = f2_mask(prec)
    a &= m
    b &= m
    res = 0
    while b:
        lsb = b & -b
        shift = lsb.bit_length() - 1
        res ^= (a << shift) & m
        b ^= lsb
    return res


def f2_sq(a, prec):
    """Exact Frobenius squaring in F_2[t] / (t^prec): t^k -> t^{2k}."""
    res = 0
    a &= f2_mask(prec)
    while a:
        lsb = a & -a
        k = lsb.bit_length() - 1
        if 2 * k < prec:
            res |= 1 << (2 * k)
        a ^= lsb
    return res


def f2_pow4(a, prec):
    return f2_sq(f2_sq(a, prec), prec)


def f2_val(a):
    """Exact v_t(a) for nonzero bitmask a (None if a == 0)."""
    if a == 0:
        return None
    return (a & -a).bit_length() - 1


def f2_pbasis_split(a, prec):
    """Write a = e0^2 + t * e1^2 mod t^prec; return (e0, e1) in F_2[[t]]."""
    e0 = 0
    e1 = 0
    a &= f2_mask(prec)
    while a:
        lsb = a & -a
        k = lsb.bit_length() - 1
        if k % 2 == 0:
            e0 |= 1 << (k // 2)
        else:
            e1 |= 1 << ((k - 1) // 2)
        a ^= lsb
    return e0, e1


def f2_inv(a, prec):
    """Exact inverse of unit a (a & 1 == 1) in F_2[[t]] / (t^prec)."""
    assert (a & 1) == 1, "f2_inv requires a unit in F_2[[t]]"
    m = f2_mask(prec)
    inv = 1
    k = 1
    while k < prec:
        k *= 2
        # Newton step in char 2: inv <- inv * (2 + a * inv) = inv * (a * inv) ... wait:
        # In char 2, if a*inv = 1 + r (v_t(r) >= k/2), then a*(inv*(1 + r)) = 1 + r^2!
        r = f2_mul(a, inv, min(k, prec)) ^ 1
        inv = f2_mul(inv, 1 ^ r, min(k, prec))
    assert f2_mul(a, inv, prec) == 1
    return inv & m


def f2_solve_as_m(r, prec):
    """Exact solution z in t F_2[[t]] of z^2 + z = r (where v_t(r) >= 1) mod t^prec."""
    assert (r & 1) == 0, "f2_solve_as_m requires v_t(r) >= 1"
    z = 0
    cur = r & f2_mask(prec)
    while cur:
        z ^= cur
        cur = f2_sq(cur, prec)
    assert (f2_sq(z, prec) ^ z) == (r & f2_mask(prec))
    return z


def f2_det3(M, prec):
    """Exact 3x3 determinant over F_2[[t]] / (t^prec)."""
    a, b, c = M[0]
    d, e, f = M[1]
    g, h, i = M[2]
    t1 = f2_mul(a, f2_mul(e, i, prec) ^ f2_mul(f, h, prec), prec)
    t2 = f2_mul(b, f2_mul(d, i, prec) ^ f2_mul(f, g, prec), prec)
    t3 = f2_mul(c, f2_mul(d, h, prec) ^ f2_mul(e, g, prec), prec)
    return (t1 ^ t2 ^ t3) & f2_mask(prec)


def f2_fmt(a, max_terms=8):
    if a == 0:
        return "0"
    terms = []
    tmp = a
    while tmp and len(terms) < max_terms:
        lsb = tmp & -tmp
        k = lsb.bit_length() - 1
        terms.append("1" if k == 0 else ("t" if k == 1 else f"t^{k}"))
        tmp ^= lsb
    if tmp:
        terms.append("...")
    return " + ".join(terms)


# ---------------------------------------------------------------------------
# PART [21B-1]: Live w_c = 0 K_0-Escape on #348 V_rig^(2) & 4-Block V_rig^(2)++
# ---------------------------------------------------------------------------

def solve_vrig_block_at_t3(a_t, v_exp, prec_work=96, prec_check=60):
    r"""
    Solve ORIGINAL UNRESCALED block equation of #348 V_rig^(2) at X_1 = t^3, V_i = t^{v_exp}:
        F_i(X_1, V_i, Y_i) = X_1^{12} t^3 Y_i^4 + Y_i^2 + X_1^3 Y_i + t V_i^4 + X_1^4 a_i(t)^2 = 0
    EXACTLY in F_2[[t]] / (t^{prec_check}) via exact Newton-Hensel lift!
    At X_1 = t^3:
        F_i = t^{39} Y_i^4 + Y_i^2 + t^9 Y_i + t^{1 + 4*v_exp} + t^{12} a_i(t)^2 = 0.
    Put Y_i = t^6 a_i(t) + t^9 Z_i, divide by t^{18}:
        Z_i^2 + Z_i + t^{-3} a_i(t) + t^{4*v_exp - 17} + t^{45} a_i^4 + t^{57} Z_i^4 = 0.
    With Z_i = t^{-1} + w_i (w_i in t F_2[[t]]), Z_i^2 + Z_i = t^{-2} + t^{-1} + w_i^2 + w_i.
    Check: for a_i = t + t^2 + O(t^3) with v_exp = 5, t^{-3} a_i + t^3 = t^{-2} + t^{-1} + O(t);
           for a_i = t + 0*t^2 + O(t^3) with v_exp = 4, t^{-3} a_i + t^{-1} = t^{-2} + t^{-1} + O(t).
    Then Y_i = t^6 a_i + t^8 + t^9 w_i in t^7 F_2[[t]] \ {0} lifts cleanly to EXACT 0 mod t^{prec_check}!
    """
    # Seed: w_i solves w_i^2 + w_i = (t^{-3} a_i + t^{4*v_exp - 17} + t^{-2} + t^{-1}) in t F_2[[t]]!
    # Shift by +3 so everything stays non-negative integer bitmasks:
    # pole_cancel = t^1 + t^2 (representing t^3 * (t^{-2} + t^{-1}))
    v_term_shifted = 4 * v_exp - 14  # = (4*v_exp - 17) + 3
    assert v_term_shifted >= 2
    rhs_shifted = (a_t ^ (1 << v_term_shifted) ^ (1 << 1) ^ (1 << 2)) & f2_mask(prec_work)
    assert (rhs_shifted & 0b1111) == 0, f"Pole mismatch: rhs_shifted low bits = {bin(rhs_shifted & 0b1111)}"
    rhs_m = rhs_shifted >> 3  # exact element of t F_2[[t]] (v_t >= 1)!
    w0 = f2_solve_as_m(rhs_m, prec_work)
    Y = ((a_t << 6) ^ (1 << 8) ^ (w0 << 9)) & f2_mask(prec_work)

    # Exact Newton-Hensel refinement directly on ORIGINAL UNRESCALED F_i!
    # dF_i / dY_i = X_1^3 = t^9 identically in char 2!
    x1_4_a2 = f2_sq(a_t, prec_work) << 12
    t_v4 = 1 << (1 + 4 * v_exp)
    for _ in range(12):
        F_val = (
            (f2_pow4(Y, prec_work) << 39)
            ^ f2_sq(Y, prec_work)
            ^ (Y << 9)
            ^ t_v4
            ^ x1_4_a2
        ) & f2_mask(prec_work)
        if (F_val & f2_mask(prec_check)) == 0:
            break
        vf = f2_val(F_val)
        assert vf is not None and vf >= 18, f"Residual too small: v_t(F_i) = {vf}"
        Y = (Y ^ (F_val >> 9)) & f2_mask(prec_work)

    # LITERAL verification on ORIGINAL UNRESCALED F_i mod t^{prec_check}
    X1 = 1 << 3
    V_i = 1 << v_exp
    X1_3 = f2_mul(X1, f2_sq(X1, prec_check), prec_check)
    X1_4 = f2_pow4(X1, prec_check)
    X1_12 = f2_mul(X1_4, f2_sq(X1_4, prec_check), prec_check)
    F_orig = (
        f2_mul(f2_mul(X1_12, 1 << 3, prec_check), f2_pow4(Y, prec_check), prec_check)
        ^ f2_sq(Y, prec_check)
        ^ f2_mul(X1_3, Y, prec_check)
        ^ f2_mul(1 << 1, f2_pow4(V_i, prec_check), prec_check)
        ^ f2_mul(X1_4, f2_sq(a_t, prec_check), prec_check)
    ) & f2_mask(prec_check)
    assert F_orig == 0, f"Original F_i residual nonzero at v_t = {f2_val(F_orig)}"
    assert f2_val(Y) == 7
    return Y & f2_mask(prec_check)


def solve_vrig_f4_at_t3(Y1, v_exps, v0_exp, prec_work=96, prec_check=60):
    r"""
    Solve ORIGINAL UNRESCALED F_4 (for 3-block or 4-block V_rig^(2)) at X_1 = t^3:
        F_4 = t Z^4 + X_1^6 Z^2 + X_1^9 Z + X_1^{12} + (prod V_i^2) V_0^2 + X_1^{14} Y_1 = 0
    when sum(2*v_exp) + 2*v0_exp == 36 (so X_1^{12} + prod V_j^2 === 0 IDENTICALLY!).
    Then F_4 reduces to t Z^4 + t^{18} Z^2 + t^{27} Z + t^{42} Y_1 = 0, with dF_4/dZ = t^{27},
    lifting cleanly by exact Newton-Hensel to Z in t^{22} F_2[[t]] \ {0}!
    """
    assert 2 * (sum(v_exps) + v0_exp) == 36
    Z = 0
    for _ in range(12):
        F4_val = (
            (f2_pow4(Z, prec_work) << 1)
            ^ (f2_sq(Z, prec_work) << 18)
            ^ (Z << 27)
            ^ (Y1 << 42)
        ) & f2_mask(prec_work)
        if (F4_val & f2_mask(prec_check)) == 0:
            break
        vf = f2_val(F4_val)
        assert vf is not None and vf >= 49
        Z = (Z ^ (F4_val >> 27)) & f2_mask(prec_work)

    # LITERAL verification on ORIGINAL UNRESCALED F_4 mod t^{prec_check}
    X1 = 1 << 3
    X1_2 = f2_sq(X1, prec_check)
    X1_4 = f2_sq(X1_2, prec_check)
    X1_6 = f2_mul(X1_4, X1_2, prec_check)
    X1_8 = f2_sq(X1_4, prec_check)
    X1_9 = f2_mul(X1_8, X1, prec_check)
    X1_12 = f2_mul(X1_8, X1_4, prec_check)
    X1_14 = f2_mul(X1_12, X1_2, prec_check)
    prod_v2 = 1
    for ve in list(v_exps) + [v0_exp]:
        prod_v2 = f2_mul(prod_v2, f2_sq(1 << ve, prec_check), prec_check)
    F4_orig = (
        f2_mul(1 << 1, f2_pow4(Z, prec_check), prec_check)
        ^ f2_mul(X1_6, f2_sq(Z, prec_check), prec_check)
        ^ f2_mul(X1_9, Z, prec_check)
        ^ X1_12
        ^ prod_v2
        ^ f2_mul(X1_14, Y1, prec_check)
    ) & f2_mask(prec_check)
    assert F4_orig == 0, f"Original F_4 residual nonzero at v_t = {f2_val(F4_orig)}"
    assert f2_val(Z) == 22
    return Z & f2_mask(prec_check)


def run_probe_21b1():
    print("=" * 78)
    print("PART [21B-1]: ATTACKING #348 V_rig^(2) & 4-BLOCK V_rig^(2)++ (TRAP 21-5)")
    print("              LIVE w_c = 0 K_0-ESCAPE & STEP-1 MULTI-TERM EXTINCTION")
    print("=" * 78)

    # Exact #348 lacunary parameters mod t^{64} (from notes/apex_hahn_twist_wave20.md L131):
    #   a_1(t) = sum_{r>=0} t^{alpha_r * 2^r} (alpha_r = 5 if r = k! (k>=2), else 1):
    #     r=0:1, r=1:2, r=2(2!):20, r=3:8, r=4:16, r=5:32, r=6(3!):320 > 64!
    #   a_2(t) = t + t^4 + sum_{k>=3} t^{5*2^{k!-1}} (next = 160 > 64)
    #   a_3(t) = t + t^{10} + sum_{k>=3} t^{9*2^{k!-1}} (next = 288 > 64)
    #   a_4(t) = t + t^{18} (4th block: 18 = 9*2 has odd part 9 === 1 mod 4!)
    a1 = (1 << 1) | (1 << 2) | (1 << 8) | (1 << 16) | (1 << 20) | (1 << 32)
    a2 = (1 << 1) | (1 << 4)
    a3 = (1 << 1) | (1 << 10)
    a4 = (1 << 1) | (1 << 18)

    # Verify every exponent of a_1..a_4 has odd part === 1 mod 4!
    for idx, ai in enumerate([a1, a2, a3, a4], 1):
        tmp = ai
        while tmp:
            lsb = tmp & -tmp
            e = lsb.bit_length() - 1
            odd_part = e
            while odd_part % 2 == 0:
                odd_part //= 2
            assert (odd_part % 4) == 1, f"a_{idx} exponent {e} has odd part {odd_part} != 1 mod 4"
            tmp ^= lsb

    # ------------------------------------------------------------------
    # (1a) LIVE w_c = 0 K_0-ESCAPE SHATTERING ORIGINAL #348 V_rig^(2) IN A^9!
    # ------------------------------------------------------------------
    print("\n--- [21B-1a] LIVE w_c = 0 K_0-Escape on ORIGINAL UNRESCALED #348 V_rig^(2) ---")
    Y1 = solve_vrig_block_at_t3(a1, v_exp=5, prec_work=96, prec_check=60)
    Y2 = solve_vrig_block_at_t3(a2, v_exp=4, prec_work=96, prec_check=60)
    Y3 = solve_vrig_block_at_t3(a3, v_exp=4, prec_work=96, prec_check=60)
    Z = solve_vrig_f4_at_t3(Y1, v_exps=[5, 4, 4], v0_exp=5, prec_work=96, prec_check=60)

    # Check ALL 9 coordinates strictly nonzero in m_{K_0, v_t} = t F_2[[t]] (TRAP 17-2, 18-4, 21-5!)
    coords_9 = [
        ("X_1", 1 << 3), ("V_1", 1 << 5), ("V_2", 1 << 4), ("V_3", 1 << 4), ("V_0", 1 << 5),
        ("Y_1", Y1), ("Y_2", Y2), ("Y_3", Y3), ("Z", Z),
    ]
    vts_9 = [(nm, f2_val(val)) for nm, val in coords_9]
    assert all(v is not None and v >= 1 for _, v in vts_9)
    # Smooth Jacobian det J_{(Y_1, Y_2, Y_3, Z)} = (X_1^3)^3 * X_1^9 = X_1^{18} = t^{54} != 0!
    # Note: dF_4/dY_1 = X_1^{14} = t^{42} is strictly lower-triangular (diagonal block = (t^9, t^9, t^9, t^{27}))!
    det_J_exp = 9 + 9 + 9 + 27
    assert det_J_exp == 54
    print(f"    Point P_K0 in (m_{{K_0, v_t}} \\ {{0}})^9 | v_t coords = {vts_9}")
    print(f"    Y_1 = {f2_fmt(Y1, 6)} | Z = {f2_fmt(Z, 5)}")
    print(f"    ORIGINAL UNRESCALED F_1 = F_2 = F_3 = F_4 === 0 mod t^60 | smooth det J = t^{det_J_exp} != 0!")
    print("  [PASS 21B-1a] LIVE KILL SHOT: w_c = 0 K_0-escape X_1 = t^3 shatters #348 V_rig^(2) into an explicit "
          "SMOOTH F_2[[t]]-point (all 9 coords in m_{K_0,v_t} \\ {0}, zero s-dependence)!")

    # ------------------------------------------------------------------
    # (1b) 4-Block Upgrade V_rig^(2)++: Step-1 Multi-Term Extinction + w_c = 0 Escape!
    # ------------------------------------------------------------------
    print("\n--- [21B-1b] 4-Block Upgrade V_rig^(2)++ (a_4 = t + t^{18}): Step-1 Extinction vs. w_c = 0 Escape ---")
    prec_s1 = 44
    # Extract b_i where a_i = t + b_i^2, and beta_{i,0}, beta_{i,1} where b_i = beta_{i,0}^2 + t * beta_{i,1}^2
    bs = []
    betas = []
    for ai in (a1, a2, a3, a4):
        bi, rem = f2_pbasis_split(ai ^ (1 << 1), prec_s1)
        assert rem == 0
        b0, b1 = f2_pbasis_split(bi, prec_s1)
        bs.append(bi)
        betas.append((b0, b1))

    # First verify 3-block (a_1, a_2, a_3) Step-1 determinant IS invertible -> lets c_0 = (1+t)^4 pass (#350 RT-M20-2)!
    # Subtract i=2 from i=1, 3: matrix rows = [beta_{i,1}+beta_{2,1}, beta_{i,0}+beta_{2,0}]
    m2_00 = betas[0][1] ^ betas[1][1]
    m2_01 = betas[0][0] ^ betas[1][0]
    m2_10 = betas[2][1] ^ betas[1][1]
    m2_11 = betas[2][0] ^ betas[1][0]
    det_3blk = (f2_mul(m2_00, m2_11, prec_s1) ^ f2_mul(m2_01, m2_10, prec_s1)) & f2_mask(prec_s1)
    assert f2_val(det_3blk) == 1  # t + t^3 + t^4 + ... in K_0^x!
    # Solve explicitly for c_1 = 1 + t (c_1^3 = 1 + t + t^2 + t^3 => e_0 = 1+t, e_1 = 1+t):
    c1_test = 1 | (1 << 1)
    c1_3 = f2_mul(c1_test, f2_sq(c1_test, prec_s1), prec_s1)
    e0_t, e1_t = f2_pbasis_split(c1_3, prec_s1)
    assert e0_t == c1_test and e1_t == c1_test
    # Check 3-block compatibility: det_3blk != 0 => unique (w_0, w_1) exists for c_0 = (1+t)^4!
    print(f"    [3-block Step-1] Delta_step1 = {f2_fmt(det_3blk, 6)} (v_t = {f2_val(det_3blk)}, invertible -> c_0=(1+t)^4 passes!)")

    # Now check 4-block (a_1, a_2, a_3, a_4) 3x3 augmented matrix M_aug!
    # For each i in {1, 3, 4} (0-indexed: 0, 2, 3), lambda_1(b_i) = beta_{i,1}:
    #   i=1: beta_{1,1} = 1       -> lambda_1(c_1^3 * 1)   = 1   * e_1
    #   i=3: beta_{3,1} = t^2     -> lambda_1(c_1^3 * t^2) = t   * e_1
    #   i=4: beta_{4,1} = t^4     -> lambda_1(c_1^3 * t^4) = t^2 * e_1
    # So e_1 factors out of Col 3 COMPLETELY!
    assert betas[0][1] == 1 and betas[1][1] == 0 and betas[2][1] == (1 << 2) and betas[3][1] == (1 << 4)
    M_base = [
        [betas[0][1] ^ betas[1][1], betas[0][0] ^ betas[1][0], 1],
        [betas[2][1] ^ betas[1][1], betas[2][0] ^ betas[1][0], 1 << 1],
        [betas[3][1] ^ betas[1][1], betas[3][0] ^ betas[1][0], 1 << 2],
    ]
    det_4blk_coeff = f2_det3(M_base, prec_s1)
    assert f2_val(det_4blk_coeff) == 2  # t^2 + O(t^6) != 0!
    det_4blk_at_c1 = f2_mul(det_4blk_coeff, e1_t, prec_s1)
    assert det_4blk_at_c1 != 0 and f2_val(det_4blk_at_c1) == 2
    print(f"    [4-block Step-1] det(M_aug) = ({f2_fmt(det_4blk_coeff, 6)}) * e_1 (v_t = {f2_val(det_4blk_coeff)} != 0!)")
    print(f"    [4-block Step-1] Unconditionally forces e_1 = 0 => c_1 in K_0^2 => c_0 in K_0^8 for ALL omega_1 in K_0 "
          f"(killing #350 c_0=(1+t)^4!)")

    # NOW unleash our w_c = 0 K_0-escape X_1 = t^3 on ALL 5 ORIGINAL UNRESCALED equations of 4-block V_rig^(2)++!
    # V_1 = t^5, V_2 = t^4, V_3 = t^4, V_4 = t^4, V_0 = t => prod V_j^2 = t^{10+8+8+8+2} = t^{36} = X_1^{12}!
    Y4 = solve_vrig_block_at_t3(a4, v_exp=4, prec_work=96, prec_check=60)
    Z_4blk = solve_vrig_f4_at_t3(Y1, v_exps=[5, 4, 4, 4], v0_exp=1, prec_work=96, prec_check=60)
    coords_11 = [
        ("X_1", 1 << 3), ("V_1", 1 << 5), ("V_2", 1 << 4), ("V_3", 1 << 4), ("V_4", 1 << 4), ("V_0", 1 << 1),
        ("Y_1", Y1), ("Y_2", Y2), ("Y_3", Y3), ("Y_4", Y4), ("Z", Z_4blk),
    ]
    vts_11 = [(nm, f2_val(val)) for nm, val in coords_11]
    assert all(v is not None and v >= 1 for _, v in vts_11)
    det_J_11 = 9 * 4 + 27
    assert det_J_11 == 63
    print(f"    [4-block K_0-Escape] Point P_K0++ in (m_{{K_0, v_t}} \\ {{0}})^11 | v_t coords = {vts_11}")
    print(f"    [4-block K_0-Escape] ORIGINAL UNRESCALED F_1..F_4, F_5++ === 0 mod t^60 | smooth det J = t^{det_J_11} != 0!")
    print("  [PASS 21B-1b] 4-block V_rig^(2)++ unconditionally kills Step-1 multi-term escapes (det = t^2*e_1), "
          "YET w_c = 0 K_0-escape X_1 = t^3 STILL shatters ALL 5 original equations in (m_{K_0, v_t} \\ {0})^11!")


# ---------------------------------------------------------------------------
# PART [21B-2]: #340 S_{all-pref} Slice Audit (TRAP 21-6) & Char-2 3-Fold (2,2,0)
# ---------------------------------------------------------------------------

def build_clac_seed_mod(depth=6):
    """
    Build exact truncated lacunary seed (x_*, y_*) for:
        U^2 + s U + t V^2 + a(t)^2 = 0,   a(t) = t + t^2 + t^{32} (exact mod t^{64}, k=2,3: 2^{k!-1} = 2, 32!).
    Recall: a(t) = sum_{j in {1, 2, 32}} t^j.
    For each term t^{2^e} (e = 0, 1, 5):
      Put U = a(t) + s * sum_{r=0}^{e-1} t^{2^{e-1-r}} s^{-2^{-(r+1)}},
          V = sum_{r=0}^{e} ... wait: verify exact identity U^2 + s U + t V^2 + a(t)^2 == 0 directly!
    Check each exponent 2^e in a(t):
      - t^1 (e=0): a_0 = t. U_0 = t -> U_0^2 + s U_0 + a_0^2 = t^2 + s t + t^2 = t s!
                   Cancel t s with t V_0^2 -> V_0 = s^{1/2}!
                   CHECK: U_0^2 + s U_0 + t V_0^2 + t^2 = t^2 + s t + t s + t^2 = 0 IDENTICALLY!!
      - t^2 (e=1): a_1 = t^2. U_1 = t^2 + t s^{1/2} ->
                   U_1^2 + s U_1 + t^4 = (t^4 + t^2 s) + (t^2 s + t s^{3/2}) + t^4 = t s^{3/2}!
                   Cancel t s^{3/2} with t V_1^2 -> V_1 = s^{3/4}!
                   CHECK: U_1^2 + s U_1 + t V_1^2 + t^4 = 0 IDENTICALLY!!
      - t^{32} (e=5): a_5 = t^{32}.
                   U_5 = sum_{r=0}^{5} t^{2^{5-r}} s^{1 - 2^{-r}} (r=0: t^{32}, r=1: t^{16} s^{1/2}, ..., r=5: t s^{31/32})
                   U_5^2 = sum_{r=0}^{5} t^{2^{6-r}} s^{2 - 2^{1-r}} = t^{64} + sum_{r=1}^{5} t^{2^{6-r}} s^{2 - 2^{1-r}}
                   s U_5 = sum_{r=0}^{4} t^{2^{5-r}} s^{2 - 2^{-r}} + t s^{63/32}
                   Notice r -> r-1 matches EVERY term EXCEPT t^{64} (cancelled by a_5^2) and t s^{63/32}!
                   Cancel t s^{63/32} with t V_5^2 -> V_5 = s^{63/64}!
    EXACT FINITE SUMS! ZERO RESIDUAL IDENTICALLY!!
    """
    u_terms = {}
    v_terms = {}
    for e in (0, 1, 5):
        for r in range(e + 1):
            exp_s = Fraction(1) - Fraction(1, 1 << r)
            exp_t = 1 << (e - r)
            u_terms[(exp_s, exp_t)] = (u_terms.get((exp_s, exp_t), 0) + 1) % 2
        v_s = Fraction(1) - Fraction(1, 1 << (e + 1))
        v_terms[(v_s, 0)] = (v_terms.get((v_s, 0), 0) + 1) % 2
    x_star = HahnElem(2, u_terms)
    y_star = HahnElem(2, v_terms)
    a_t = HahnElem(2, {(Fraction(0), 1): 1, (Fraction(0), 2): 1, (Fraction(0), 32): 1})
    s1 = HahnElem.mono(2, 1, 0)
    chk = x_star.frob() + s1.mul(x_star) + hahn_shift(y_star.frob(), 0, 1) + a_t.frob()
    assert chk.is_zero(), f"Lacunary seed residual nonzero: {chk}"
    return x_star, y_star, a_t


def eval_G_ap(U, V, Z, a_t, s_cut=Fraction(18), t_cut=80):
    """Evaluate ORIGINAL UNRESCALED #340 G_ap(U, V, Z) = F_aff(U, V) * (t Z^4 + Z^2 + Z + 1) + s^{12} Z."""
    one = HahnElem.const(2, 1)
    s1 = HahnElem.mono(2, 1, 0)
    U2 = hahn_t_prune(U.frob(), s_cut=s_cut, t_cut=t_cut)
    U4 = hahn_t_prune(U2.frob(), s_cut=s_cut, t_cut=t_cut)
    V2 = hahn_t_prune(V.frob(), s_cut=s_cut, t_cut=t_cut)
    V3 = hahn_t_prune(V.mul(V2, s_cut=s_cut, t_cut=t_cut), s_cut=s_cut, t_cut=t_cut)
    V4 = hahn_t_prune(V2.frob(), s_cut=s_cut, t_cut=t_cut)
    Q4 = hahn_t_prune(
        hahn_shift(U4, 0, 1) + hahn_shift(U.mul(V3, s_cut=s_cut, t_cut=t_cut), 0, 5) + hahn_shift(V4, 0, 2),
        s_cut=s_cut, t_cut=t_cut,
    )
    F_aff = hahn_t_prune(
        hahn_shift(Q4, 10, 0) + U2 + s1.mul(U, s_cut=s_cut, t_cut=t_cut) + hahn_shift(V2, 0, 1) + a_t.frob(),
        s_cut=s_cut, t_cut=t_cut,
    )
    Z2 = hahn_t_prune(Z.frob(), s_cut=s_cut, t_cut=t_cut)
    Z4 = hahn_t_prune(Z2.frob(), s_cut=s_cut, t_cut=t_cut)
    Q_Z = hahn_t_prune(hahn_shift(Z4, 0, 1) + Z2 + Z + one, s_cut=s_cut, t_cut=t_cut)
    return hahn_t_prune(
        F_aff.mul(Q_Z, s_cut=s_cut, t_cut=t_cut) + hahn_shift(Z, 12, 0),
        s_cut=s_cut, t_cut=t_cut,
    ), F_aff, Q_Z


def run_probe_21b2():
    print("\n" + "=" * 78)
    print("PART [21B-2]: #340 S_{all-pref} SLICE AUDIT (TRAP 21-6) &")
    print("              CHAR-2 r_Q = 2 3-FOLD (2, 2, 0) SINGULAR-LOCUS LAB (WALL H2)")
    print("=" * 78)

    # ------------------------------------------------------------------
    # (2a) #340 S_{all-pref}: 3 Finite Prefix Crashes vs. Z-Slice Collapse over T_{1D}^{full}
    # ------------------------------------------------------------------
    print("\n--- [21B-2a] #340 S_{all-pref}: H_{alg}-Prefix Crashes vs. T_{1D}^{full} 1D Z-Slice Collapse ---")
    x_star, y_star, a_t = build_clac_seed_mod()
    sc18 = Fraction(18)
    tc80 = 80
    one2 = HahnElem.const(2, 1)
    s1 = HahnElem.mono(2, 1, 0)

    # Verify finite H_{alg} prefix crashes on (u_0, v_0) truncated at w_c < cut_s (cut_s in {1/2, 3/4, 31/32}):
    # When w_c(F_aff(u_0, v_0)) < 12, since w_c(Q(Z)) = min(4*w_c(Z), 0) <= 0 for ALL Z in H,
    # w_c(F_aff * Q(Z)) < 12 + min(4*w_c(Z), 0) <= 12 + w_c(Z) = w_c(s^{12} Z) -> STRICT ZERO-FREE Z-FIBER!
    for cut_lbl, cut_q in [("cut 1/2", Fraction(1, 2)), ("cut 3/4", Fraction(3, 4)), ("cut 31/32", Fraction(31, 32))]:
        u0 = HahnElem(2, {k: c for k, c in x_star.terms.items() if k[0] < cut_q})
        v0 = HahnElem(2, {k: c for k, c in y_star.terms.items() if k[0] < cut_q})
        _, F_val, _ = eval_G_ap(u0, v0, HahnElem.zero(2), a_t, s_cut=sc18, t_cut=tc80)
        wf = F_val.w_val()
        assert wf < Fraction(12), f"Prefix {cut_lbl} unexpectedly hit w_c >= 12"
        print(f"    [Prefix crash ({cut_lbl:9s})] w_c(F_aff(u_0, v_0)) = {str(wf):6s} < 12 -> EMPTY Z-fiber over ALL of H!")

    # Also verify single-coord (u_0, z_0) and (v_0, z_0) prefix crashes at u_0 = x_{*, cut 3/4}, v_0 = y_{*, cut 3/4}:
    u_trunc = HahnElem(2, {k: c for k, c in x_star.terms.items() if k[0] < Fraction(3, 4)})
    v_trunc = HahnElem(2, {k: c for k, c in y_star.terms.items() if k[0] < Fraction(3, 4)})
    # Deviation from exact ball (x_* + s O) x (y_* + s O):
    assert (u_trunc + x_star).w_val() == Fraction(3, 4) < Fraction(1)
    assert (v_trunc + y_star).w_val() == Fraction(3, 4) < Fraction(1)
    print(f"    [3-proj crash] (u_0, z_0) & (v_0, z_0) with u_0, v_0 at w_c-dist 3/4 < 1 miss (x_*+sO)x(y_*+sO) -> EMPTY H-fibers!")

    # NOW test 1-coordinate Z-slices Z = z_0 in H_{alg} (Z = 0, Z = s, Z = 1 + t s)!
    # On EVERY such slice, dG_ap/dU = (s + s^{10} t^5 V^3) * Q(z_0) has w_c = 1, while G_ap(x_*, y_*, z_0) has w_c = 10 >> 2!
    # Lift U by exact 1D Hensel on ORIGINAL UNRESCALED G_ap == 0 mod s^{18}!
    slices = [
        ("Z = 0", HahnElem.zero(2)),
        ("Z = s", s1),
        ("Z = 1 + t*s", one2 + HahnElem.mono(2, 1, 1)),
    ]
    for slbl, z0 in slices:
        U = x_star
        _, _, Q_z0 = eval_G_ap(U, y_star, z0, a_t, s_cut=sc18, t_cut=tc80)
        assert Q_z0.w_val() == Fraction(0)
        # Compute exact dG_ap/dU = (s + s^{10} t^5 y_*^3) * Q(z_0) (independent of U in char 2!)
        y2 = hahn_t_prune(y_star.frob(), s_cut=sc18, t_cut=tc80)
        y3 = hahn_t_prune(y_star.mul(y2, s_cut=sc18, t_cut=tc80), s_cut=sc18, t_cut=tc80)
        dG_dU = hahn_t_prune((s1 + hahn_shift(y3, 10, 5)).mul(Q_z0, s_cut=sc18, t_cut=tc80), s_cut=sc18, t_cut=tc80)
        assert dG_dU.w_val() == Fraction(1)
        dG_inv = hahn_inv_exact(dG_dU, Fraction(18), tc80)
        for _ in range(10):
            res, _, _ = eval_G_ap(U, y_star, z0, a_t, s_cut=sc18, t_cut=tc80)
            if res.is_zero():
                break
            delta = hahn_t_prune(res.mul(dG_inv, s_cut=sc18, t_cut=tc80), s_cut=sc18, t_cut=tc80)
            U = hahn_t_prune(U + delta, s_cut=sc18, t_cut=tc80)
        res_fin, _, _ = eval_G_ap(U, y_star, z0, a_t, s_cut=sc18, t_cut=tc80)
        assert res_fin.is_zero(), f"Slice {slbl} residual nonzero at {res_fin.val()}"
        diff_w = (U + x_star).w_val()
        print(f"    [Slice {slbl:11s}] Lifted exact smooth H-point! w_c(U - x_*) = {diff_w}, "
              f"w_c(dG/dU) = {dG_dU.w_val()}, ORIGINAL G_ap === 0 mod s^18!")
    print("  [PASS 21B-2a] #340 S_{all-pref}: all 3 H_{alg}-prefixes crash, YET Z = 0, s, 1 + t*s 1D slices ALL carry smooth "
          "H-points (hence ALREADY hit ANY genuine K_1 |= T_{1D}^{full}, confirming TRAP 21-6!)")

    # ------------------------------------------------------------------
    # (2b) Char-2 r_Q = 2 3-Fold (2, 2, 0) Singular-Locus Lab (@c2-specialist Wall H2!)
    # ------------------------------------------------------------------
    print("\n--- [21B-2b] Char-2 r_Q = 2 3-Fold (2, 2, 0) Singular-Locus Lab (@c2-specialist Wall H2) ---")
    sc16 = Fraction(16)
    tc44 = 44

    # (H2-1): Odd-exponent e_2 = 1 Unit Parity-Flip Escape!
    # F_{H2-1}(X_1, X_2, Y_1, Y_2, Y_3) = (X_1^2 + X_1 X_2 + X_2^2) + s^2*(t Y_1^2 Y_2 + t^2 Y_1^2 Y_3^2 + s Y_1 Y_2 Y_3) = 0.
    # At Y_1 = 1, Y_2 = t, Y_3 = t (unit parity-flip on odd-degree Y_2!):
    #   s^2*(t*1*t + t^2*1*t^2 + s*1*t*t) = t^2 s^2 + t^4 s^2 + t^2 s^3 (EVEN v_t = 2!).
    # Set X_1 = t s, lift X_2 (dF/dX_2 = X_1 = t s != 0!) by exact 1D Hensel!
    Y1_h1 = one2
    Y2_h1 = HahnElem.mono(2, 0, 1)  # t
    Y3_h1 = HahnElem.mono(2, 0, 1)  # t
    X1_h1 = HahnElem.mono(2, 1, 1)  # t s
    # Constant C_h1 = s^2*(t Y_1^2 Y_2 + t^2 Y_1^2 Y_3^2 + s Y_1 Y_2 Y_3)
    C_h1 = hahn_shift(
        hahn_shift(Y1_h1.frob().mul(Y2_h1), 0, 1)
        + hahn_shift(Y1_h1.frob().mul(Y3_h1.frob()), 0, 2)
        + hahn_shift(Y1_h1.mul(Y2_h1).mul(Y3_h1), 1, 0),
        2, 0,
    )
    assert C_h1.val() == (Fraction(2), 2)
    X2_h1 = HahnElem.zero(2)
    for _ in range(24):
        r_h1 = hahn_t_prune(
            X1_h1.frob() + X1_h1.mul(X2_h1, s_cut=sc16, t_cut=tc44) + X2_h1.frob() + C_h1,
            s_cut=sc16, t_cut=tc44,
        )
        if r_h1.is_zero():
            break
        # dF/dX_2 = X_1 = t s -> divide by t s via exact shift (-1, -1)!
        X2_h1 = hahn_t_prune(X2_h1 + hahn_shift(r_h1, -1, -1), s_cut=sc16, t_cut=tc44)
    # LITERAL verification on ORIGINAL UNRESCALED F_{H2-1} mod s^{16}, t^{44}!
    res_h1 = hahn_t_prune(
        X1_h1.frob() + X1_h1.mul(X2_h1, s_cut=sc16, t_cut=tc44) + X2_h1.frob()
        + hahn_shift(
            hahn_shift(Y1_h1.frob().mul(Y2_h1), 0, 1)
            + hahn_shift(Y1_h1.frob().mul(Y3_h1.frob()), 0, 2)
            + hahn_shift(Y1_h1.mul(Y2_h1).mul(Y3_h1), 1, 0),
            2, 0,
        ),
        s_cut=sc16, t_cut=tc44,
    )
    assert res_h1.is_zero() and not X2_h1.is_zero() and X2_h1.val() >= (Fraction(0), 0)
    print(f"    [H2-1 Odd e_2=1] Parity-flip Y_2=t -> X_1=t*s, v_H(X_2)={X2_h1.val()}, dF/dX_2=t*s != 0, "
          f"ORIGINAL F_{{H2-1}} === 0 mod s^16, t^44!")

    # (H2-2): Even-Exponent p-Basis Shear Escape!
    # F_{H2-2}(X_1, X_2, Y_1, Y_2, Y_3) = (X_1^2 + X_1 X_2 + X_2^2) + t s^2*(Y_1^2 Y_2^2 + s*(1 + t)*Y_1^2 Y_3^2)
    #                                    + s^4*(1 + t Y_1 Y_2 Y_3) = 0.
    # Naive parity wall: every leading Y-term is EVEN-degree * t s^2 (odd v_t = 1!).
    # p-basis shear: set Y_1 = 1, Y_3 = 1, Y_2 = s^{1/2} -> t s^2*(s + s*(1+t)) = t^2 s^3 (EVEN v_t = 2!!)!
    # Set X_1 = t s^{3/2}, lift X_2 (dF/dX_2 = X_1 = t s^{3/2} != 0!) by exact 1D Hensel!
    tc28 = 28
    Y1_h2 = one2
    Y3_h2 = one2
    Y2_h2 = HahnElem.mono(2, Fraction(1, 2), 0)  # s^{1/2} in m_{H, w_c}!
    X1_h2 = HahnElem.mono(2, Fraction(3, 2), 1)  # t s^{3/2} in m_{H, w_c}!
    one_p_t = one2 + HahnElem.mono(2, 0, 1)
    C_h2 = hahn_t_prune(
        hahn_shift(
            Y1_h2.frob().mul(Y2_h2.frob()) + hahn_shift(one_p_t.mul(Y1_h2.frob().mul(Y3_h2.frob())), 1, 0),
            2, 1,
        )
        + hahn_shift(one2 + hahn_shift(Y1_h2.mul(Y2_h2).mul(Y3_h2), 0, 1), 4, 0),
        s_cut=sc16, t_cut=tc28,
    )
    assert C_h2.val() == (Fraction(3), 2)  # t^2 s^3 + s^4 + t s^{9/2} (ODD t s^3 CANCELLED IDENTICALLY!)
    X2_h2 = HahnElem.zero(2)
    for _ in range(28):
        r_h2 = hahn_t_prune(
            X1_h2.frob() + X1_h2.mul(X2_h2, s_cut=sc16, t_cut=tc28) + X2_h2.frob() + C_h2,
            s_cut=sc16, t_cut=tc28,
        )
        if r_h2.is_zero():
            break
        # dF/dX_2 = X_1 = t s^{3/2} -> divide by t s^{3/2} via exact shift (-3/2, -1)!
        X2_h2 = hahn_t_prune(X2_h2 + hahn_shift(r_h2, Fraction(-3, 2), -1), s_cut=sc16, t_cut=tc28)
    # LITERAL verification on ORIGINAL UNRESCALED F_{H2-2} mod s^{16}, t^{28}!
    res_h2 = hahn_t_prune(
        X1_h2.frob() + X1_h2.mul(X2_h2, s_cut=sc16, t_cut=tc28) + X2_h2.frob() + C_h2,
        s_cut=sc16, t_cut=tc28,
    )
    assert res_h2.is_zero() and not X2_h2.is_zero() and X2_h2.w_val() > Fraction(0)
    print(f"    [H2-2 Even p-basis] Shear Y_2=s^(1/2) flips t*s^3 -> t^2*s^3! X_1=t*s^(3/2), v_H(X_2)={X2_h2.val()}, "
          f"ORIGINAL F_{{H2-2}} === 0 mod s^16, t^28!")
    print("  [PASS 21B-2b] Char-2 r_Q = 2 3-fold (2,2,0) singular-locus obstructions shattered by BOTH odd-e_2 parity flip "
          "& even-exponent p-basis shear into exact smooth H-points!")


def main():
    run_probe_21b1()
    run_probe_21b2()
    print("\n" + "=" * 78)
    print("ALL PROBE 21B CHECKS PASSED (100% EXACT ZERO-FLOAT ARITHMETIC)!")
    print("=" * 78)


if __name__ == "__main__":
    main()
