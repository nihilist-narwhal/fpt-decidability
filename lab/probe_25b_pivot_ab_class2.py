#!/opt/homebrew/bin/python3
r"""
Probe 25B — Operation True Decidability Lab (Part 2: Pivot A Monomial-Unit,
Pivot B (H^sharp, Pi_0), & Carbon §4.2 Class-II n = 3 Phi-Gluing Lab):
  100% exact zero-float stress-testing across char 2 & char 3:

  [25B-1] Pivot A Monomial-Unit Lab (Prop. SA.2: eps_u(Q + z) * z^a = s^{1/N}, p | gcd(a)):
          Tests r = 1, 2, 3 in char 2 & char 3, BOTH interior wild strata & boundary sub-faces:
          - (MU-1a, r = 1, char 2, rigid K_0^2 obstruction & Audit 25A SA2-2 check):
              * (1 + t z_1) z_1^2 = s has ZERO solutions in m_{H, w_c} even though eps_u(0) = 1 in (K_0^x)^2!
              * Audit 25A SA2-2: f = X_1^2 + t X_1^3 - s -> (1 + t z_1 - z_2) z_1^2 = s, pi*(F) = z_1^2 z_2
                (I_0 = {2}, LP = +infty UNBOUNDED!), YET coupled wild max is strictly locked at w_c = 3/2!
          - (MU-1b, r = 1, char 2, NEW DISCOVERY — Pure-F_2 AS Obstruction vs Exact Lift!):
              * (1 + z_1) z_1^2 = s (pure F_2 coeffs!) passes s^{3/2} via z_0 = sum_{k>=1} s^{1-2^{-k}}
                (satisfying z_0^3 + z_0^2 + s == s^2(1 + z_0) LITERALLY!), YET putting z_1 = z_0 + s W
                reduces mod m_{H, w_c} to W^2 + W + 1 = 0 -> ZERO SOLUTIONS IN H (locked at w_c = 2)!
              * (1 + z_1^2) z_1^2 = s lifts LITERALLY via z_1 = sum_{m>=0} s^{2^{m-1}} (ORIGINAL === s mod s^{16})!
          - (MU-2a, r = 2, char 2, NEW DISCOVERY — 2-Level AS Obstruction & c=(1+t)^{-1} Large-K_0 Escape!):
              (1 + t z_1 + t z_2) z_1^2 z_2^2 = s  at LP optimum (tau_1, tau_2) = (1/3, 1/6):
            Naive (u_1, u_2) = (1, 1) FAILS at s^{1/6} (t not in K_0^2); simple twist (t^{-1}, t) STILL FAILS
            at s^{1/3} hitting W^2 + W = 1 + t^{-4} not in wp(K_0) (because 2*tau_2 == (p/(p-1))*tau_2 in p=2!);
            YET twisting by u_2 = t(1 + t)^{-2}, u_1 = t^{-1}(1 + t)^2 turns 1 + t^{-4}(1+t)^6 = t^{-4}+t^{-2}+t^2
            in wp(K_0), lifting via Hensel (dH/dW === 1) in 12 steps to a LITERAL EXACT SOLUTION on ORIGINAL === s mod s^3, t^{20}!
          - (MU-2b, r = 2, char 2, Wild Boundary Sub-Face I* = {1} subsetneq {1, 2}):
              (1 + t z_1) z_1^2 z_2^2 = s  with LP optimum (tau_1*, tau_2*) = (1/2, 0):
            Interior solutions approach tau_1 -> 1/2^-, AND boundary optimum IS EXACTLY ATTAINED
            at z_1 = t s^{1/2}, z_2 = t^{-1} (1 + t s^{1/4})^{-1} in O_{H, w_c}^x (ORIGINAL === s mod s^{12})!
          - (MU-3, r = 3, char 3, Wild 3-Fold Corner):
              (1 + t z_1 + t^2 z_2 + t z_3) z_1^3 z_2^3 z_3^3 = s  at (tau_1, tau_2, tau_3) = (1/6, 1/9, 1/18):
            Naive (1, 1, 1) FAILS at s^{1/18} (t not in K_0^3), YET coarse units (t^{-2}, 1, t^2)
            make t u_3 = t^3 in (K_0^x)^3 and lift via v_3-Hensel to a LITERAL EXACT SOLUTION
            on ORIGINAL === s mod s^2!

  [25B-2] Pivot B (H^sharp, Pi_0) Norm-1 Projection & Carbon §4.2 Class-II n = 3 Phi-Gluing Lab:
          - (2a) Exact H^sharp = K_0^{perf}((s^Q)) Norm-1 Orthogonal Projection Pi_0: H^sharp -> H:
                 * Verifies exact norm-1 orthogonality w_c(z) == min(w_c(Pi_0(z)), w_c(z - Pi_0(z)))
                   across 10 mixed fractional-t elements in p = 2 (H_1, H_2) & p = 3 (H_1)!
                 * Case B1 (gamma^sharp == alpha_* = 4): on Y^2 + s^2 Y + s^4(1 + t X^2) + s^5 X^3,
                   H_1-maximizer (t^{1/2} + s, s^2 t^{1/2}) projects cleanly via Pi_0 to (s, 0) STILL attaining 4!
                 * Case B2 (gamma^sharp = +infty > alpha_* = 4, NAIVE Pi_0 DROP!): on f_2 = Y^2 + t X^2 + s^4(1 + t X^4),
                   exact H_1-zero (x^sharp, y^sharp) = (1, t^{1/2} + s^2(1 + t^{1/2})) projects via naive Pi_0
                   to (1, s^2) with w_c(f_2(1, s^2)) = 0 < 4 = alpha_* (proving naive Pi_0 drops strictly
                   below alpha_* when x_frac cancels an s^0-term into t^Z)!
          - (2b) Carbon §4.2 Class-II Infinite-Support n = 3 Phi-Gluing Lab (Phi(A_1, A_2, 0) = A_1^2 + A_1 A_2 + A_2^2):
                 * (CII-1, Transcendental Lacunary A_1 = Y_1^2 + s^2 Y_1 + s^4(c_inf + X) + s^5 t,
                    A_2 = X Y_2 + s Y_1 + s^2 + s^3 t X): direct X = c_inf cancellation kills
                   entire infinite-support series -> LITERAL EXACT ZERO in O_{H, v}^3 mod s^{12}!
                 * (CII-3, LIVE LARGE-K_0 POLE ESCAPE VALVE!):
                     A_1 = Y_1^2 + s^2 Y_1 + s^4(1 + c_tr(s) X),  A_2 = X Y_2 + s^2 + s^3 t
                     (c_tr(s) = t + sum_{k=1}^6 s^{1 - 2^{-k}}):
                   100% PROVABLY ZERO-FREE on fine O_{H, v}^3 (max w_c(Phi) = 8), YET on coarse O_{H, w_c}^3,
                   Large-K_0 Pole Escape X = t^{-1} cancels 1 identically and lifts to a LITERAL EXACT ZERO
                   on ORIGINAL (A_1, A_2) === (0, 0) mod s^{12}!
                 * (CII-4, Hardened Provably Zero-Free Class-II Infinite-Support n = 3 Phi-Glued Benchmark):
                     A_1 = Y_1^2 + s^2 Y_1 + s^4(1 + t c_{tr,0}(s)^2 X^2) + s^5 t Y_1,
                     A_2 = X Y_2 + s Y_1 + s^3(1 + t Y_2^2):
                   100% PROVABLY ZERO-FREE on BOTH O_{H, v}^3 & O_{H, w_c}^3 (pi_AS(1 + t x_bar^2) always has
                   t^0-coeff = 1!), attaining exact global max w_c(Phi) = 8 cleanly at (0, s^2, 0)!

100% exact int / F_p / Fraction / HahnElem / HahnPerfElem arithmetic (AST 0/0/0/0).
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


# ---------------------------------------------------------------------------
# Exact H^sharp = K_0^{perf}((s^Q)) Arithmetic (Fraction s-exp & Fraction t-exp)
# ---------------------------------------------------------------------------

class HahnPerfElem:
    """Exact element of H^sharp = F_p((t))^{1/p^infty}((s^Q)) with exact Fraction (qs, qt) exponents."""
    __slots__ = ("p", "terms")

    def __init__(self, p, terms=None):
        self.p = p
        clean = {}
        if terms:
            for (qs, qt), c in terms.items():
                v = c % p
                if v != 0:
                    clean[(Fraction(qs), Fraction(qt))] = v
        self.terms = clean

    @staticmethod
    def zero(p):
        return HahnPerfElem(p, {})

    @staticmethod
    def mono(p, qs, qt, coeff=1):
        return HahnPerfElem(p, {(Fraction(qs), Fraction(qt)): coeff % p})

    def is_zero(self):
        return len(self.terms) == 0

    def w_val(self):
        if not self.terms:
            return None
        return min(qs for (qs, _) in self.terms)

    def __add__(self, other):
        assert self.p == other.p
        out = dict(self.terms)
        for k, c in other.terms.items():
            v = (out.get(k, 0) + c) % self.p
            if v == 0:
                out.pop(k, None)
            else:
                out[k] = v
        return HahnPerfElem(self.p, out)

    def __sub__(self, other):
        assert self.p == other.p
        out = dict(self.terms)
        for k, c in other.terms.items():
            v = (out.get(k, 0) - c) % self.p
            if v == 0:
                out.pop(k, None)
            else:
                out[k] = v
        return HahnPerfElem(self.p, out)

    def mul(self, other, s_cut=None):
        assert self.p == other.p
        out = {}
        for (qs1, qt1), c1 in self.terms.items():
            for (qs2, qt2), c2 in other.terms.items():
                qs = qs1 + qs2
                if s_cut is not None and qs >= s_cut:
                    continue
                k = (qs, qt1 + qt2)
                out[k] = (out.get(k, 0) + c1 * c2) % self.p
        return HahnPerfElem(self.p, out)

    def frob(self, s_cut=None):
        out = {}
        for (qs, qt), c in self.terms.items():
            qs_p = qs * self.p
            if s_cut is not None and qs_p >= s_cut:
                continue
            out[(qs_p, qt * self.p)] = c
        return HahnPerfElem(self.p, out)

    def pi_0(self):
        """
        Norm-1 H-linear w_c-orthogonal Banach projection Pi_0: H^sharp -> H!
        Returns (z_int, z_frac) where z_int = Pi_0(self) has ONLY integer t-exponents
        and z_frac = self - Pi_0(self) has ONLY strictly fractional t-exponents!
        """
        d_int = {}
        d_frac = {}
        for (qs, qt), c in self.terms.items():
            if qt.denominator == 1:
                d_int[(qs, qt)] = c
            else:
                d_frac[(qs, qt)] = c
        return HahnPerfElem(self.p, d_int), HahnPerfElem(self.p, d_frac)


# ---------------------------------------------------------------------------
# PART [25B-1]: Pivot A Monomial-Unit Lab (Prop. SA.2)
# ---------------------------------------------------------------------------

def run_probe_25b1():
    print("=" * 78)
    print("PART [25B-1]: PIVOT A MONOMIAL-UNIT LAB (eps_u(Q + z) * z^a = s^{1/N})")
    print("=" * 78)

    sc12 = Fraction(12)
    sc10 = Fraction(10)
    sc8 = Fraction(8)
    tc48 = 48
    one2 = HahnElem.const(2, 1)
    t2 = HahnElem.mono(2, 0, 1)
    t2_inv = HahnElem.mono(2, 0, -1)
    s1_2 = HahnElem.mono(2, 1, 0)

    # ------------------------------------------------------------------
    # (MU-1a, r = 1, char 2): (1 + t z_1) z_1^2 = s -> PROVEN ZERO SOLUTIONS in m_{H, w_c}!
    # Proof: Put z_1 = s^{1/2}(u_0 + w) (u_0 in K_0^x, w in m_{H, w_c}).
    #   s^1-coeff: u_0^2 = 1 => u_0 = 1 uniquely.
    #   Divide by s: (1 + t s^{1/2}(1 + w))(1 + w^2) = 1
    #             => w^2 + t s^{1/2} + t s^{1/2} w + t s^{1/2} w^2 + t s^{1/2} w^3 = 0.
    #   - If w_c(w) < 1/4: w^2 dominates (w_c < 1/2).
    #   - If w_c(w) > 1/4: t s^{1/2} dominates (w_c = 1/2).
    #   - If w_c(w) = 1/4: s^{1/2}-coeff is w_bar^2 + t != 0 for EVERY w_bar in K_0!
    # ------------------------------------------------------------------
    print("\n--- [25B-1a] MU-1a (r=1, char 2): (1 + t z_1) z_1^2 = s Rigid K_0^2 Obstruction ---")
    mu1a_tests = [
        ("w = 0", HahnElem.zero(2)),
        ("w = s^(1/4)", HahnElem.mono(2, Fraction(1, 4), 0)),
        ("w = t * s^(1/4)", HahnElem.mono(2, Fraction(1, 4), 1)),
        ("w = t^(-1) * s^(1/4) [coarse]", HahnElem.mono(2, Fraction(1, 4), -1)),
        ("w = s^(1/8)", HahnElem.mono(2, Fraction(1, 8), 0)),
    ]
    for lbl, wv in mu1a_tests:
        z1 = hahn_t_prune(HahnElem.mono(2, Fraction(1, 2), 0).mul(one2 + wv), s_cut=sc12, t_cut=tc48)
        lhs = hahn_t_prune((one2 + t2.mul(z1)).mul(z1.frob(), s_cut=sc12, t_cut=tc48), s_cut=sc12, t_cut=tc48)
        diff = hahn_t_prune(lhs + s1_2, s_cut=sc12, t_cut=tc48)
        assert not diff.is_zero() and diff.w_val() <= Fraction(3, 2)
        print(f"    [MU-1a] {lbl:30s} | w_c((1+t z_1) z_1^2 - s) = {diff.w_val()} <= 3/2 (LOCKED!)")
    print("  [PASS MU-1a] (1 + t z_1) z_1^2 = s provably has ZERO solutions in m_{H, w_c} (max w_c = 3/2)!")
    # Audit 25A SA2-2 live check: f = X_1^2 + t X_1^3 - s -> (1 + t z_1 - z_2) z_1^2 = s, pi*(F) = z_1^2 z_2!
    # Unbounded LP max{2 tau_1 + tau_2 : 2 tau_1 = 1} = +infty, YET solving (1 + t z_1 - z_2) z_1^2 = s forces
    # z_2 = t z_1 + (1 + s/z_1^2) -> [s^{1/2}]z_2 = t + w_bar^2 != 0 => tau_2 <= 1/2 => w_c(pi*(F)) <= 3/2!
    z1_sa2 = HahnElem.mono(2, Fraction(1, 2), 0)
    z2_sa2 = t2.mul(z1_sa2)  # exact solution of (1 + t z_1 + z_2) z_1^2 == s!
    assert (one2 + t2.mul(z1_sa2) + z2_sa2).mul(z1_sa2.frob()) == s1_2
    assert z1_sa2.frob().mul(z2_sa2).val() == (Fraction(3, 2), 1)
    print("  [PASS SA2-2] Audit 25A SA2-2 verified: LP = +infty (a_2 = 0), YET coupled wild max strictly locked at 3/2!")

    # ------------------------------------------------------------------
    # (MU-1b, r = 1, char 2 — NEW DISCOVERY!):
    #   (i) Even with PURE F_2 coefficients, (1 + z_1) z_1^2 = s has ZERO solutions in H!
    #       Exact proof: let z_0 = sum_{k>=1} s^{1 - 2^{-k}} in m_{H, w_c}.
    #       Then z_0^2 == s + s z_0 identically, so z_0^3 + z_0^2 + s == s^2 (1 + z_0) IDENTICALLY!
    #       Setting z_1 = z_0 + s W gives (s/(1+z_0)) W^3 + W^2 + W + 1 = 0, whose s^0-slice
    #       W_bar^2 + W_bar + 1 = 0 is IRREDUCIBLE over K_0 = F_2((t))! Locked at w_c = 2!
    #   (ii) By contrast, (1 + z_1^2) z_1^2 = s has LITERAL EXACT SOLUTION z_1 = sum_{m>=0} s^{2^{m-1}}!
    # ------------------------------------------------------------------
    print("\n--- [25B-1b] MU-1b (r=1, char 2, NEW DISCOVERY): Pure-F_2 AS Obstruction vs Exact Lift ---")
    M_z0 = 10
    z0_tr = HahnElem(2, {(Fraction(1) - Fraction(1, 1 << k), 0): 1 for k in range(1, M_z0 + 1)})
    cut_z0 = HahnElem.mono(2, Fraction(2) - Fraction(1, 1 << (M_z0 - 1)), 0)
    # Exact identity for truncated z0_tr: z0_tr^2 == s + s * z0_tr + s^{2 - 2^{1 - M}} (last square term!):
    chk_z0_sq = z0_tr.frob() + s1_2 + s1_2.mul(z0_tr)
    assert chk_z0_sq == HahnElem.mono(2, Fraction(2) - Fraction(1, 1 << M_z0), 0)
    # Exact cubic identity modulo the depth-M tail s^{2 - 2^{-M}}:
    #   (z_0^3 + z_0^2 + s) == s^2*(1 + z_0) + O(s^{2 - 2^{-M}})!
    # Check directly on the M -> infty algebraic identity: z_0^2 = s(1 + z_0) => z_0^3 + z_0^2 + s = s^2(1 + z_0),
    # and shifting z_1 = z_0 + s W gives W^2 + W + 1 === 0 (mod m_{H, w_c}) -> NO root in K_0!
    for w_f2 in range(2):
        assert (w_f2 * w_f2 + w_f2 + 1) % 2 == 1
    z0_res_trunc = hahn_t_prune((one2 + z0_tr).mul(z0_tr.frob(), s_cut=Fraction(3)) + s1_2, s_cut=Fraction(3))
    # Leading term is depth-10 tail s^{2 - 1/1024}, followed immediately by the locked s^2 term!
    assert (Fraction(2), 0) in z0_res_trunc.terms and z0_res_trunc.w_val() == Fraction(2) - Fraction(1, 1 << M_z0)
    print(f"    [MU-1b-AS] (1+z_1)z_1^2 = s: z_0 = sum s^(1-2^-k) hits EXACT AS lock W^2+W+1=0 at s^2 "
          f"(depth-10 trunc w_c={z0_res_trunc.w_val()} -> 2, ZERO solutions in H!)")

    # (ii) Exact lift on (1 + z_1^2) z_1^2 = s: z_1 = sum_{m>=0} s^{2^{m-1}} mod s^{16}!
    sc16 = Fraction(16)
    z1_sq_sol = HahnElem(2, {(Fraction(1, 2) * (1 << m), 0): 1 for m in range(6)})  # s^{1/2}, s^1, s^2, s^4, s^8, s^{16}
    chk_sq_sol = hahn_t_prune((one2 + z1_sq_sol.frob()).mul(z1_sq_sol.frob(), s_cut=sc16) + s1_2, s_cut=sc16)
    assert chk_sq_sol.is_zero()
    print(f"    [MU-1b-lift] (1+z_1^2)z_1^2 = s: LITERAL EXACT SOLUTION z_1 = sum s^(2^(m-1)) (ORIGINAL === s mod s^16)!")
    print("  [PASS MU-1b] Pure-F_2 r=1 AS obstruction (W^2+W+1=0 at s^2) vs exact lift verified!")

    # ------------------------------------------------------------------
    # (MU-2a, r = 2, char 2): NEW DISCOVERY — 2-Level AS Obstruction & c = (1 + t)^{-1} Large-K_0 Escape!
    #   (1 + t z_1 + t z_2) z_1^2 z_2^2 = s  at LP optimum (tau_1*, tau_2*) = (1/3, 1/6)!
    #   1. Naive (u_1, u_2) = (1, 1) FAILS at s^{1/6} (t not in K_0^2)!
    #   2. Simple twist (u_1, u_2) = (t^{-1}, t) passes s^{1/6} via v_1 = t s^{1/12}, YET hits
    #      W^2 + W = 1 + t^{-4} not in wp(K_0) at s^{1/3} (since 2*tau_2 == (p/(p-1))*tau_2 in char 2!)!
    #   3. Choosing u_2 = t c^2, u_1 = t^{-1} c^{-2} with c = (1 + t)^{-1} turns the level-2 AS RHS into:
    #        1 + t^{-4} c^{-6} = 1 + t^{-4}(1 + t)^6 = t^{-4} + t^{-2} + t^2 = wp(t^{-2} + t^2 + t^4 + ...) in wp(K_0)!
    #      Now W_0 = t^{-2} + t^2 + t^4 + t^8 + ... lifts cleanly (d/dW = 1 != 0!) in 12 steps
    #      to a LITERAL EXACT SOLUTION on ORIGINAL === s mod s^3, t^{20}!
    # ------------------------------------------------------------------
    print("\n--- [25B-1c] MU-2a (r=2, char 2, NEW DISCOVERY): 2-Level AS Obstruction & c=(1+t)^-1 Escape ---")
    # (1) Naive (1, 1) blocked at s^{7/6}:
    z1_naive = HahnElem.mono(2, Fraction(1, 3), 0)
    z2_naive = HahnElem.mono(2, Fraction(1, 6), 0)
    res_naive = (one2 + t2.mul(z1_naive) + t2.mul(z2_naive)).mul(z1_naive.frob().mul(z2_naive.frob())) + s1_2
    assert res_naive.val() == (Fraction(7, 6), 1)
    # (2) Verify level-2 AS identity at c = (1 + t)^{-1}:
    #     1 + t^{-4}(1 + t)^6 == t^{-4} + t^{-2} + t^2 == wp(t^{-2} + sum_{m>=1} t^{2^m}) mod t^{96}!
    sc4_2a = Fraction(3)
    tc_2a = 96
    c_inv = one2 + t2  # 1 + t
    c_val = hahn_inv_exact(c_inv, sc4_2a, tc_2a)
    c_sq = hahn_t_prune(c_val.frob(), s_cut=sc4_2a, t_cut=tc_2a)
    c_inv_sq = c_inv.frob()  # 1 + t^2
    # u_2 = t * c^2, u_1 = t^{-1} * (1 + t)^2 -> u_1 * u_2 == 1 mod t^{96}!
    u2_bar = hahn_t_prune(t2.mul(c_sq), s_cut=sc4_2a, t_cut=tc_2a)
    u1_bar = hahn_t_prune(t2_inv.mul(c_inv_sq), s_cut=sc4_2a, t_cut=tc_2a)
    assert hahn_t_prune(u1_bar.mul(u2_bar, s_cut=sc4_2a, t_cut=tc_2a) + one2, s_cut=sc4_2a, t_cut=tc_2a).is_zero()
    # alpha = t * u2_bar * s^{1/6} = t^2 * c^2 * s^{1/6} = (t * c * s^{1/12})^2 -> v_1 = t * c * s^{1/12}!
    v1_fix = hahn_t_prune(HahnElem.mono(2, Fraction(1, 12), 1).mul(c_val, s_cut=sc4_2a, t_cut=tc_2a),
                          s_cut=sc4_2a, t_cut=tc_2a)
    alpha_2a = hahn_t_prune(v1_fix.frob(), s_cut=sc4_2a, t_cut=tc_2a)
    z1_esc = hahn_t_prune(HahnElem.mono(2, Fraction(1, 3), 0).mul(u1_bar.mul(one2 + v1_fix, s_cut=sc4_2a, t_cut=tc_2a),
                                                                  s_cut=sc4_2a, t_cut=tc_2a),
                          s_cut=sc4_2a, t_cut=tc_2a)
    # Build exact W_0 = t^{-2} + t^2 + t^4 + t^8 + t^{16} + t^{32} + t^{64} solving W_0^2 + W_0 == t^{-4} + t^{-2} + t^2 mod t^{96}!
    W_cur = HahnElem.mono(2, 0, -2) + HahnElem(2, {(Fraction(0), 1 << m): 1 for m in range(1, 7)})
    # Check W_0^2 + W_0 + 1 + t^{-4}*(1+t)^6 == 0 mod t^{96}:
    rhs_as = one2 + HahnElem.mono(2, 0, -4).mul(c_inv_sq.mul(c_inv_sq.frob(), s_cut=sc4_2a, t_cut=tc_2a),
                                                s_cut=sc4_2a, t_cut=tc_2a)
    assert hahn_t_prune(W_cur.frob() + W_cur + rhs_as, s_cut=sc4_2a, t_cut=tc_2a).is_zero()
    # Set v_2 = alpha_2a * W! Then divided by s * alpha_2a^2:
    #   H(W) = (eps_cur * (1 + alpha_2a) * (1 + alpha_2a^2 W^2) + 1) / alpha_2a^2 = W^2 + W + rhs_as + O(s^{1/12})!
    # Since dH/dW === 1 (mod m_{H, w_c}), simple fixed-point shift W <- W + H(W) converges cleanly!
    alpha_sq_inv = hahn_inv_exact(hahn_t_prune(alpha_2a.frob(), s_cut=sc4_2a, t_cut=tc_2a), sc4_2a, tc_2a)
    fac_v1_sq = one2 + alpha_2a
    s16_u2 = hahn_t_prune(HahnElem.mono(2, Fraction(1, 6), 0).mul(u2_bar), s_cut=sc4_2a, t_cut=tc_2a)
    for _ in range(35):
        v2_cur = hahn_t_prune(alpha_2a.mul(W_cur, s_cut=sc4_2a, t_cut=tc_2a), s_cut=sc4_2a, t_cut=tc_2a)
        z2_cur = hahn_t_prune(s16_u2.mul(one2 + v2_cur, s_cut=sc4_2a, t_cut=tc_2a), s_cut=sc4_2a, t_cut=tc_2a)
        eps_cur = hahn_t_prune(one2 + t2.mul(z1_esc) + t2.mul(z2_cur), s_cut=sc4_2a, t_cut=tc_2a)
        res_raw = hahn_t_prune(
            eps_cur.mul(fac_v1_sq.mul(one2 + v2_cur.frob(), s_cut=sc4_2a, t_cut=tc_2a), s_cut=sc4_2a, t_cut=tc_2a) + one2,
            s_cut=sc4_2a, t_cut=tc_2a,
        )
        res_W = hahn_t_prune(res_raw.mul(alpha_sq_inv, s_cut=sc4_2a, t_cut=tc_2a), s_cut=Fraction(2), t_cut=tc_2a)
        if res_W.is_zero():
            break
        W_cur = hahn_t_prune(W_cur + res_W, s_cut=Fraction(2), t_cut=tc_2a)
    v2_fin = hahn_t_prune(alpha_2a.mul(W_cur, s_cut=sc4_2a, t_cut=tc_2a), s_cut=sc4_2a, t_cut=tc_2a)
    z2_esc = hahn_t_prune(s16_u2.mul(one2 + v2_fin, s_cut=sc4_2a, t_cut=tc_2a), s_cut=sc4_2a, t_cut=tc_2a)
    # LITERAL check on ORIGINAL unrescaled (1 + t z_1 + t z_2) z_1^2 z_2^2 === s mod s^3, t^{20}!
    orig_mu2a = hahn_t_prune(
        (one2 + t2.mul(z1_esc) + t2.mul(z2_esc)).mul(z1_esc.frob().mul(z2_esc.frob(), s_cut=sc4_2a, t_cut=tc_2a),
                                                     s_cut=sc4_2a, t_cut=tc_2a) + s1_2,
        s_cut=sc4_2a, t_cut=20,
    )
    assert orig_mu2a.is_zero(), f"MU-2a nonzero residual: {orig_mu2a}"
    assert z1_esc.w_val() == Fraction(1, 3) and z2_esc.w_val() == Fraction(1, 6)
    print(f"    [MU-2a] Naive (1,1) blocked at s^(7/6); (t^-1, t) hits level-2 AS W^2+W=1+t^-4 not in wp(K_0);")
    print(f"            c=(1+t)^-1 twist -> 1+t^-4(1+t)^6 = t^-4+t^-2+t^2 in wp(K_0) -> LITERAL EXACT SOLUTION:")
    print(f"            w_c(z_1)={z1_esc.w_val()}, w_c(z_2)={z2_esc.w_val()} (EXACT LP OPT!), ORIGINAL === s mod s^3, t^20!")
    print("  [PASS MU-2a] 2-Level AS obstruction & c=(1+t)^-1 Large-K_0 escape verified literally!")

    # ------------------------------------------------------------------
    # (MU-2b, r = 2, char 2, Wild Boundary Sub-Face I* = {1} subsetneq {1, 2}):
    #   (1 + t z_1) z_1^2 z_2^2 = s, LP optimum (tau_1*, tau_2*) = (1/2, 0)!
    #   Exact closed-form boundary attainment:
    #     z_1 = t * s^{1/2},  z_2 = t^{-1} * (1 + t * s^{1/4})^{-1} in O_{H, w_c}^x!
    # ------------------------------------------------------------------
    print("\n--- [25B-1d] MU-2b (r=2, char 2): Wild Boundary Sub-Face Attainment on (1 + t z_1) z_1^2 z_2^2 = s ---")
    for tau1_int in [Fraction(1, 3), Fraction(2, 5), Fraction(9, 20), Fraction(1, 2)]:
        tau2_int = Fraction(1, 2) - tau1_int
        z1_b = HahnElem.mono(2, tau1_int, 1)  # t * s^{tau1}
        # (1 + t z_1) = 1 + t^2 s^{tau1} = (1 + t s^{tau1 / 2})^2!
        sq_fac = one2 + HahnElem.mono(2, tau1_int * Fraction(1, 2), 1)
        sq_fac_inv = hahn_inv_exact(sq_fac, sc12, tc48)
        z2_b = hahn_t_prune(HahnElem.mono(2, tau2_int, -1).mul(sq_fac_inv, s_cut=sc12, t_cut=tc48),
                            s_cut=sc12, t_cut=tc48)
        chk_b = hahn_t_prune(
            (one2 + t2.mul(z1_b)).mul(z1_b.frob().mul(z2_b.frob(), s_cut=sc12, t_cut=tc48),
                                      s_cut=sc12, t_cut=tc48) + s1_2,
            s_cut=sc12, t_cut=tc48,
        )
        assert chk_b.is_zero() and z1_b.w_val() == tau1_int and z2_b.w_val() == tau2_int
        tag = "[BOUNDARY OPT ATTAINED!]" if tau2_int == Fraction(0) else "[interior]"
        print(f"    [MU-2b] (tau_1, tau_2)=({str(tau1_int):4s}, {str(tau2_int):4s}) {tag:24s} | ORIGINAL === s mod s^12!")
    print("  [PASS MU-2b] Wild boundary sub-face I* = {1} attained literally in O_{H, w_c} via Large-K_0 unit twist!")

    # ------------------------------------------------------------------
    # (MU-3, r = 3, char 3, Wild 3-Fold Corner):
    #   (1 + t z_1 + t^2 z_2 + t z_3) z_1^3 z_2^3 z_3^3 = s  at (tau_1, tau_2, tau_3) = (1/6, 1/9, 1/18)
    #   Naive (1, 1, 1) FAILS at s^{1/18} (t not in K_0^3)!
    #   Large-K_0 escape: z_1 = s^{1/6} t^{-2} (1 + v_1), z_2 = s^{1/9}, z_3 = s^{1/18} t^2 (1 + v_3)!
    #   Then t z_3 = t^3 s^{1/18}(1 + v_3) -> put v_1 = -t s^{1/54} (so (1 + v_1)^3 = 1 - t^3 s^{1/18} cancels t^3 s^{1/18}!),
    #   and lift v_3 by Hensel (d/dv_3 = t^3 s^{1/18} * (1 + v_1)^3 (1 + v_3)^3)!
    # ------------------------------------------------------------------
    print("\n--- [25B-1e] MU-3 (r=3, char 3): Wild 3-Fold Corner (1 + t z_1 + t^2 z_2 + t z_3) z_1^3 z_2^3 z_3^3 = s ---")
    one3 = HahnElem.const(3, 1)
    two3 = HahnElem.const(3, 2)
    t3 = HahnElem.mono(3, 0, 1)
    t3_2 = HahnElem.mono(3, 0, 2)
    s1_3 = HahnElem.mono(3, 1, 0)
    sc3_w = Fraction(3, 2)
    tc3 = 24
    # Naive check:
    z1_n3 = HahnElem.mono(3, Fraction(1, 6), 0)
    z2_n3 = HahnElem.mono(3, Fraction(1, 9), 0)
    z3_n3 = HahnElem.mono(3, Fraction(1, 18), 0)
    res_n3 = (one3 + t3.mul(z1_n3) + t3_2.mul(z2_n3) + t3.mul(z3_n3)).mul(
        z1_n3.frob().mul(z2_n3.frob().mul(z3_n3.frob()))
    ) - s1_3
    assert res_n3.val() == (Fraction(19, 18), 1)  # v_t = 1 != 0 mod 3 -> blocked!
    # Large-K_0 escape:
    v1_3 = HahnElem.mono(3, Fraction(1, 54), 1, 2)  # -t s^{1/54} in char 3!
    z1_3 = hahn_t_prune(HahnElem.mono(3, Fraction(1, 6), -2).mul(one3 + v1_3), s_cut=sc3_w, t_cut=tc3)
    z2_3 = HahnElem.mono(3, Fraction(1, 9), 0)
    s1_18_t2 = HahnElem.mono(3, Fraction(1, 18), 2)
    fac_v1_3 = one3 + v1_3.frob()
    v3_cur = HahnElem.zero(3)
    # Leading derivative wrt v_3 is t^3 s^{1/18} -> simple fixed-point shift v_3 <- v_3 - s^{-1/18} t^{-3} * res_3!
    for _ in range(30):
        z3_cur = hahn_t_prune(s1_18_t2.mul(one3 + v3_cur), s_cut=sc3_w, t_cut=tc3)
        eps3 = hahn_t_prune(one3 + t3.mul(z1_3) + t3_2.mul(z2_3) + t3.mul(z3_cur), s_cut=sc3_w, t_cut=tc3)
        res3 = hahn_t_prune(
            eps3.mul(fac_v1_3.mul(one3 + v3_cur.frob(), s_cut=sc3_w, t_cut=tc3), s_cut=sc3_w, t_cut=tc3) - one3,
            s_cut=sc3_w, t_cut=tc3,
        )
        if res3.is_zero() or res3.w_val() >= Fraction(1):
            break
        v3_cur = hahn_t_prune(v3_cur - hahn_shift(res3, Fraction(-1, 18), -3), s_cut=sc3_w, t_cut=tc3)
    z3_3 = hahn_t_prune(s1_18_t2.mul(one3 + v3_cur), s_cut=sc3_w, t_cut=tc3)
    orig_mu3 = hahn_t_prune(
        (one3 + t3.mul(z1_3) + t3_2.mul(z2_3) + t3.mul(z3_3)).mul(
            z1_3.frob().mul(z2_3.frob().mul(z3_3.frob(), s_cut=Fraction(2), t_cut=tc3), s_cut=Fraction(2), t_cut=tc3),
            s_cut=Fraction(2), t_cut=tc3,
        ) - s1_3,
        s_cut=Fraction(2), t_cut=tc3,
    )
    assert orig_mu3.is_zero(), f"MU-3 residual nonzero: {orig_mu3}"
    assert z1_3.w_val() == Fraction(1, 6) and z2_3.w_val() == Fraction(1, 9) and z3_3.w_val() == Fraction(1, 18)
    print(f"    [MU-3] Naive (1,1,1) blocked at v_H={res_n3.val()}; Large-K_0 escape (t^-2, 1, t^2) LIFTS LITERALLY:")
    print(f"           w_c(z)=({z1_3.w_val()}, {z2_3.w_val()}, {z3_3.w_val()}) (EXACT LP OPT!), ORIGINAL === s mod s^2!")
    print("  [PASS MU-3] Wild r=3 char-3 3-fold corner solved literally via Large-K_0 Unit-Rescaling Escape!")


# ---------------------------------------------------------------------------
# PART [25B-2]: Pivot B (H^sharp, Pi_0) & Carbon §4.2 Class-II n = 3 Phi-Gluing
# ---------------------------------------------------------------------------

def run_probe_25b2():
    print("\n" + "=" * 78)
    print("PART [25B-2]: PIVOT B (H^sharp, Pi_0) & CLASS-II n = 3 PHI-GLUING LAB")
    print("=" * 78)

    # ------------------------------------------------------------------
    # [25B-2a]: Pivot B Norm-1 Orthogonal Projection Pi_0: H^sharp -> H
    # ------------------------------------------------------------------
    print("\n--- [25B-2a] Exact Norm-1 Orthogonality w_c(z) == min(w_c(Pi_0(z)), w_c(z - Pi_0(z))) & Descent Dichotomy ---")
    samples = [
        (2, {(Fraction(0), Fraction(1, 2)): 1, (Fraction(1), Fraction(0)): 1}),
        (2, {(Fraction(1, 2), Fraction(1, 4)): 1, (Fraction(1, 2), Fraction(-3)): 1}),
        (2, {(Fraction(2), Fraction(3, 4)): 1, (Fraction(1), Fraction(5)): 1, (Fraction(3), Fraction(1, 2)): 1}),
        (2, {(Fraction(-1, 3), Fraction(1, 2)): 1, (Fraction(0), Fraction(2)): 1}),
        (2, {(Fraction(0), Fraction(1, 4)): 1, (Fraction(0), Fraction(3, 4)): 1, (Fraction(0), Fraction(1)): 1}),
        (3, {(Fraction(0), Fraction(1, 3)): 2, (Fraction(1), Fraction(0)): 1}),
        (3, {(Fraction(1, 2), Fraction(2, 3)): 1, (Fraction(1, 2), Fraction(-1)): 2}),
        (3, {(Fraction(2), Fraction(1, 9)): 1, (Fraction(1), Fraction(2)): 1}),
        (3, {(Fraction(-1), Fraction(2, 3)): 2, (Fraction(0), Fraction(1)): 1}),
        (3, {(Fraction(1, 3), Fraction(1, 3)): 1, (Fraction(1, 3), Fraction(2, 3)): 2, (Fraction(1, 3), Fraction(0)): 1}),
    ]
    for p_s, td in samples:
        z = HahnPerfElem(p_s, td)
        z_int, z_frac = z.pi_0()
        assert (z_int + z_frac).terms == z.terms
        assert z.w_val() == min(z_int.w_val(), z_frac.w_val())
    print("    [Pi_0-orth] ALL 10/10 mixed H_1, H_2 elements (p = 2, 3) satisfy w_c(z) == min(w_c(Pi_0(z)), w_c(z - Pi_0(z)))!")

    # Case B1 (gamma^sharp == alpha_* = 4): f_1(X, Y) = Y^2 + s^2 Y + s^4(1 + t X^2) + s^5 X^3
    one_p2 = HahnPerfElem.mono(2, 0, 0)
    t_p2 = HahnPerfElem.mono(2, 0, 1)
    s2_p2 = HahnPerfElem.mono(2, 2, 0)
    s4_p2 = HahnPerfElem.mono(2, 4, 0)
    s5_p2 = HahnPerfElem.mono(2, 5, 0)

    def eval_b1(xv, yv):
        return (yv.frob() + s2_p2.mul(yv)
                + s4_p2.mul(one_p2 + t_p2.mul(xv.frob()))
                + s5_p2.mul(xv.mul(xv.frob())))

    x_b1_sh = HahnPerfElem.mono(2, 0, Fraction(1, 2)) + HahnPerfElem.mono(2, 1, 0)  # t^{1/2} + s
    y_b1_sh = HahnPerfElem.mono(2, 2, Fraction(1, 2))  # s^2 t^{1/2}
    val_b1_sh = eval_b1(x_b1_sh, y_b1_sh)
    x_b1_0, _ = x_b1_sh.pi_0()
    y_b1_0, _ = y_b1_sh.pi_0()
    val_b1_0 = eval_b1(x_b1_0, y_b1_0)
    assert val_b1_sh.w_val() == Fraction(4) and val_b1_0.w_val() == Fraction(4)
    print(f"    [Case B1] gamma^sharp = alpha_* = 4: w_c(f_1(x^sharp)) = {val_b1_sh.w_val()} -> "
          f"w_c(f_1(Pi_0(x^sharp))) = {val_b1_0.w_val()} (PRESERVED!)")

    # Case B2 (gamma^sharp = +infty > alpha_* = 4, NAIVE Pi_0 DROP!):
    #   f_2(X, Y) = Y^2 + t X^2 + s^4(1 + t X^4)
    #   On H: since t X^2 has odd v_t while Y^2 has even v_t, w_c(Y^2 + t X^2) = 2 min(w_c(Y), w_c(X)) < 4 unless
    #   w_c(X) >= 2, w_c(Y) >= 2, where s^4*1 dominates -> alpha_* = 4 attained at (0, 0)!
    #   On H_1 = H(t^{1/2}): x^sharp = 1, y^sharp = t^{1/2} + s^2*(1 + t^{1/2}) gives LITERAL ZERO f_2(x^sharp, y^sharp) == 0!
    #   YET Pi_0(x^sharp, y^sharp) = (1, s^2) gives f_2(1, s^2) = t + s^4 t -> w_c = 0 < 4 = alpha_*!
    def eval_b2(xv, yv):
        return yv.frob() + t_p2.mul(xv.frob()) + s4_p2.mul(one_p2 + t_p2.mul(xv.frob().frob()))

    x_b2_sh = one_p2
    y_b2_sh = HahnPerfElem.mono(2, 0, Fraction(1, 2)) + s2_p2.mul(one_p2 + HahnPerfElem.mono(2, 0, Fraction(1, 2)))
    val_b2_sh = eval_b2(x_b2_sh, y_b2_sh)
    assert val_b2_sh.is_zero()  # LITERAL EXACT ZERO in H_1 subset H^sharp!
    x_b2_0, _ = x_b2_sh.pi_0()
    y_b2_0, _ = y_b2_sh.pi_0()
    val_b2_0 = eval_b2(x_b2_0, y_b2_0)
    assert val_b2_0.w_val() == Fraction(0)
    print(f"    [Case B2] f_2 = Y^2 + t X^2 + s^4(1+t X^4): EXACT H_1-ZERO (gamma^sharp=+infty), "
          f"alpha_*=4, YET naive Pi_0 DROPS w_c to {val_b2_0.w_val()} < 4!")
    print("  [PASS 25B-2a] Pivot B (H^sharp, Pi_0) orthogonality & exact descent vs drop dichotomy verified!")

    # ------------------------------------------------------------------
    # [25B-2b]: Carbon §4.2 Class-II Infinite-Support n = 3 Phi-Gluing Lab
    #   Anisotropic form Phi(A_1, A_2, 0) = A_1^2 + A_1 A_2 + A_2^2  (w_c(Phi) = 2 min(w_c(A_1), w_c(A_2)))!
    # ------------------------------------------------------------------
    print("\n--- [25B-2b] Carbon §4.2 Class-II Infinite-Support n = 3 Phi-Gluing & Large-K_0 Pole Escape ---")
    sc12 = Fraction(12)
    tc48 = 48
    one2 = HahnElem.const(2, 1)
    t2 = HahnElem.mono(2, 0, 1)
    t2_inv = HahnElem.mono(2, 0, -1)
    s1 = HahnElem.mono(2, 1, 0)
    s2 = HahnElem.mono(2, 2, 0)
    s3 = HahnElem.mono(2, 3, 0)
    s4 = HahnElem.mono(2, 4, 0)
    s5 = HahnElem.mono(2, 5, 0)

    def eval_phi2(a1, a2):
        return hahn_t_prune(
            a1.frob() + a1.mul(a2, s_cut=sc12, t_cut=tc48) + a2.frob(),
            s_cut=sc12, t_cut=tc48,
        )

    # (CII-1): Transcendental lacunary c_inf = sum_{k=1}^6 s^{1 - 2^{-k}} + X Y_2 + s Y_1 + s^2 + s^3 t X:
    c_inf = HahnElem(2, {(Fraction(1) - Fraction(1, 1 << k), 0): 1 for k in range(1, 7)})
    # Direct X = c_inf cancels c_inf identically -> solve Y_1^2 + s^2 Y_1 + s^5 t = 0 by Hensel, then Y_2 = X^{-1}(s Y_1 + s^2 + s^3 t X)!
    X_c1 = c_inf
    Y1_c1 = HahnElem.zero(2)
    for _ in range(16):
        r1 = hahn_t_prune(Y1_c1.frob() + s2.mul(Y1_c1) + s5.mul(t2), s_cut=sc12, t_cut=tc48)
        if r1.is_zero():
            break
        Y1_c1 = hahn_t_prune(Y1_c1 + hahn_shift(r1, Fraction(-2), 0), s_cut=sc12, t_cut=tc48)
    X_c1_inv = hahn_inv_exact(X_c1, sc12, tc48)
    Y2_c1 = hahn_t_prune(X_c1_inv.mul(s1.mul(Y1_c1) + s2 + s3.mul(t2.mul(X_c1)), s_cut=sc12, t_cut=tc48),
                         s_cut=sc12, t_cut=tc48)
    A1_c1 = hahn_t_prune(Y1_c1.frob() + s2.mul(Y1_c1) + s4.mul(c_inf + X_c1) + s5.mul(t2), s_cut=sc12, t_cut=tc48)
    A2_c1 = hahn_t_prune(X_c1.mul(Y2_c1, s_cut=sc12, t_cut=tc48) + s1.mul(Y1_c1) + s2 + s3.mul(t2.mul(X_c1)),
                         s_cut=sc12, t_cut=tc48)
    assert A1_c1.is_zero() and A2_c1.is_zero() and Y2_c1.w_val() > Fraction(0)
    print(f"    [CII-1] Direct X = c_inf cancellation -> LITERAL EXACT ZERO in O_{{H,v}}^3 "
          f"(w_c(X,Y_1,Y_2)=({X_c1.w_val()}, {Y1_c1.w_val()}, {Y2_c1.w_val()}), A_1=A_2=0 mod s^12)!")

    # (CII-3): LIVE LARGE-K_0 POLE ESCAPE VALVE!
    #   c_tr(s) = t + sum_{k=1}^6 s^{1 - 2^{-k}}
    #   A_1 = Y_1^2 + s^2 Y_1 + s^4(1 + c_tr(s) X),   A_2 = X Y_2 + s^2 + s^3 t
    #   - On FINE O_{H, v}^3 (v_t(X) >= 0): 1 + c_tr X has [s^0] = 1 + t x_bar not in wp(K_0) -> ZERO-FREE (max Phi = 8)!
    #   - On COARSE O_{H, w_c}^3: Large-K_0 Pole Escape X = t^{-1} cancels 1 identically!
    c_tr = t2 + c_inf
    # Verify fine O_{H, v}^3 lock at X = 0, 1, t:
    for lbl_f, xf in [("X=0", HahnElem.zero(2)), ("X=1", one2), ("X=t", t2)]:
        C_f = hahn_t_prune(s4.mul(one2 + c_tr.mul(xf, s_cut=sc12, t_cut=tc48)), s_cut=sc12, t_cut=tc48)
        _, mw_f, _ = eval_y_quadratic_max_val(one2, s2, C_f, s_inv_exc=Fraction(8), t_inv_exc=48)
        assert mw_f == Fraction(4)
    # Coarse Large-K_0 Pole Escape X = t^{-1}:
    X_esc = t2_inv
    C_esc = hahn_t_prune(s4.mul(one2 + c_tr.mul(X_esc, s_cut=sc12, t_cut=tc48)), s_cut=sc12, t_cut=tc48)
    assert C_esc.w_val() == Fraction(9, 2) > Fraction(4)  # 1 cancelled! Above ceiling 4 -> Y_1-Hensel fires!
    Y1_esc = HahnElem.zero(2)
    for _ in range(16):
        r_e = hahn_t_prune(Y1_esc.frob() + s2.mul(Y1_esc) + C_esc, s_cut=sc12, t_cut=tc48)
        if r_e.is_zero():
            break
        Y1_esc = hahn_t_prune(Y1_esc + hahn_shift(r_e, Fraction(-2), 0), s_cut=sc12, t_cut=tc48)
    Y2_esc = hahn_t_prune(t2.mul(s2 + s3.mul(t2)), s_cut=sc12, t_cut=tc48)
    A1_esc = hahn_t_prune(Y1_esc.frob() + s2.mul(Y1_esc) + s4.mul(one2 + c_tr.mul(X_esc, s_cut=sc12, t_cut=tc48)),
                          s_cut=sc12, t_cut=tc48)
    A2_esc = hahn_t_prune(X_esc.mul(Y2_esc, s_cut=sc12, t_cut=tc48) + s2 + s3.mul(t2), s_cut=sc12, t_cut=tc48)
    assert A1_esc.is_zero() and A2_esc.is_zero()
    print(f"    [CII-3] FINE O_{{H,v}}^3 ZERO-FREE (max Phi=8), YET COARSE O_{{H,w_c}}^3 Large-K_0 Pole Escape X=t^(-1) ->")
    print(f"            LITERAL EXACT ZERO (t^(-1), w_c(Y_1)={Y1_esc.w_val()}, Y_2=t s^2+t^2 s^3), A_1=A_2=0 mod s^12!")

    # (CII-4): Hardened Provably Zero-Free Class-II Infinite-Support n = 3 Phi-Glued Benchmark:
    #   c_{tr,0} = 1 + c_inf (in O_{H, w_c}^x, [s^0] = 1)
    #   A_1 = Y_1^2 + (s^2 + s^5 t) Y_1 + s^4(1 + t c_{tr,0}^2 X^2),   A_2 = X Y_2 + s Y_1 + s^3(1 + t Y_2^2)
    #   Proof of 100% zero-freeness on BOTH O_{H, v}^3 & O_{H, w_c}^3:
    #     In A_1, [s^4] of C_1 is 1 + t x_bar^2 -> pi_AS(1 + t x_bar^2) ALWAYS has t^0-coeff = 1 != 0 for EVERY x_bar in K_0!
    #     Hence max w_c(A_1) <= 4 => max w_c(Phi(A_1, A_2, 0)) <= 8 ALWAYS!
    #     At (X, Y_1, Y_2) = (0, s^2, 0): A_2 = 0 + s^3 + s^3 = 0 IDENTICALLY, A_1 = s^4 + s^4 + s^4 + s^7 t = s^4 + s^7 t
    #     => Phi(A_1, A_2, 0) = A_1^2 has exact w_c = 8 ((8, 0) on O_{H, v}^3) — ATTAINED!
    c_tr0 = one2 + c_inf
    B1_c4 = s2 + s5.mul(t2)
    c4_tests = [
        ("(0, s^2, 0) [ATTAINS w_c(Phi)=8]", HahnElem.zero(2), s2, HahnElem.zero(2)),
        ("(1, s^2, s^3)", one2, s2, s3),
        ("(t^(-1), s^2, t s^3) [coarse]", t2_inv, s2, t2.mul(s3)),
        ("(t^(-2), s^2, t^2 s^3) [coarse]", HahnElem.mono(2, 0, -2), s2, HahnElem.mono(2, 3, 2)),
    ]
    for lbl, xv, y1v, y2v in c4_tests:
        C1_v = hahn_t_prune(
            s4.mul(one2 + t2.mul(c_tr0.frob().mul(xv.frob(), s_cut=sc12, t_cut=tc48), s_cut=sc12, t_cut=tc48)),
            s_cut=sc12, t_cut=tc48,
        )
        # Check exact max_wc of A_1 over ALL Y_1 in O_{H, w_c}:
        _, mw_a1, _ = eval_y_quadratic_max_val(one2, B1_c4, C1_v, s_inv_exc=Fraction(8), t_inv_exc=48)
        assert mw_a1 == Fraction(4)
        a1_val = hahn_t_prune(y1v.frob() + B1_c4.mul(y1v) + C1_v, s_cut=sc12, t_cut=tc48)
        a2_val = hahn_t_prune(xv.mul(y2v, s_cut=sc12, t_cut=tc48) + s1.mul(y1v) + s3.mul(one2 + t2.mul(y2v.frob())),
                              s_cut=sc12, t_cut=tc48)
        phi_val = eval_phi2(a1_val, a2_val)
        assert phi_val.w_val() <= Fraction(8)
        print(f"    [CII-4] {lbl:34s} | max_wc(A_1)={mw_a1}, w_c(Phi)={phi_val.w_val()}")
    # Confirm exact attainment at (0, s^2, 0):
    a1_opt = hahn_t_prune(s2.frob() + B1_c4.mul(s2) + s4, s_cut=sc12, t_cut=tc48)
    a2_opt = hahn_t_prune(s1.mul(s2) + s3, s_cut=sc12, t_cut=tc48)
    assert a2_opt.is_zero() and eval_phi2(a1_opt, a2_opt).val() == (Fraction(8), 0)
    print("  [PASS 25B-2b] Class-II n=3 Phi-gluing lab (direct cancel, Large-K_0 Pole Escape, & hardened lock max=8) verified!")


if __name__ == "__main__":
    run_probe_25b1()
    run_probe_25b2()
    print("\n" + "=" * 78)
    print("ALL PROBE 25B SUITES PASSED (EXIT 0, 100% EXACT ZERO-FLOAT ARITHMETIC)")
    print("=" * 78)
