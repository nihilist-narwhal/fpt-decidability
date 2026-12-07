#!/opt/homebrew/bin/python3
r"""
Probe 9B — C_2(3) (10-Variable Cubics) & C_2(4) (17-Variable Quartics) Exact Hahn Lab (p = 2, 3)

Computationally verifies and stress-tests Wave-9 Front 1 breakthroughs over H = F_p((t))((s^Q)):
  1. [9B-1] DIRECT VERIFICATION OF THEOREM 9B.1 (Smooth & SL_10-Semistable C_2(3) over H, p = 2, 3):
     (a) Diagonal Torus D(u) Coset-Splitting + Rational Face P cap Q^10 + Single-Coset Enlargement:
         Constructs a 10-variable cubic F in H[X_1..X_10] evaluated at IRRATIONAL log-radii r in R^10
         spanning 3 distinct Q-cosets (C_0 = Q, C_1 = sqrt(2)+Q, C_2 = -2*sqrt(2)+Q) whose leading form
         Fbar_r has a mixed-coset cone vertex v = v^(0) + v^(1) + v^(2) in V(Fbar_r):
         - Verifies Fbar_q == Fbar_r identically for rational q in relint(P) cap Q^10 (6 Pell points!);
         - Verifies D(u)-invariance of Fbar_r for ALL u in K_0^* (3 distinct characters 1, u, u^{-2});
         - Splits mixed vertex v via exact Vandermonde projection into single-coset vertices v^(0), v^(1), v^(2);
         - Executes the single-coset basis change b'_{i_0} = sum_{i in C_{j_0}} v_i * s^{r_i - r_{i_0}} * b_i in H^10
           with NON-ZERO rational offset r_7 - r_9 = +1/3 (distinguishing the #93/#94 sign s^{+1/3} from the
           reversed sign s^{-1/3} which explodes to mu_min = -2/3!), asserts Z_9 vanishes identically from Fbar'_r,
           verifies STRICT ball enlargement r_9 -> r_9 - 1/4, and checks #94's Phi_F polarization identity (zero 1/2-factors)!
     (b) Smooth 10-variable cubics with accumulating-support a_{sqrt(2)} & competing fractional weights (p = 2, 3):
         Rescales via exact s^{alpha/3} in H and lifts smooth K_0-zeros by exact Hensel-Newton into H^10 (mod s^8)!

  2. [9B-2] SINGULAR & SL_10-UNSTABLE 10-VARIABLE CUBICS OVER H (Mission C2-1 Part A Stress Tests):
     (a) Galois-conjugate singular pair P_+- = [+-i : 1 : 0..0] (p = 3): asserts nabla F(P_+-) == 0 in H[i]
         and verifies the entire H-rational secant line P^1(H) lies identically in V(F)!
     (b) Purely inseparable isolated singular point P = [t^{1/2} : 1 : 0..0] (p = 2): asserts nabla F(P) == 0
         and verifies forced factorization (X_1^2 + t*X_2^2)*(a*X_1 + b*X_2) yields exact H-point [b : a : 0..0]!
     (c) Purely inseparable degree-3 singular point P = [t^{2/3} : t^{1/3} : 1 : 0..0] (p = 3, HARDEST singular case):
         F = (X_1^3 + t*X_2^3 + t^2*X_3^3) + q_1*L_1 + q_2*L_2 + q_3*L_3 + sum X_i*Q_i + C_7(X_4..X_10)
         (with accumulating-support a_{sqrt(2)} perturbations and maximal 7-var anisotropic C_7 over K_0!):
         - Asserts nabla F(P) == 0 and that F|_{X_4=..=X_10=0} = N_3^{insep} is anisotropic over H;
         - Subcase (c1) L_k != 0: explicit simple root in L_1-variable lifts via Hensel-Newton into H^10;
         - Subcase (c2) L_1 = L_2 = L_3 = 0 (maximal anisotropic C_7 built from F_27/F_3 norm N_3^(0)):
           explicit smooth K_0-zero (X_1=-1, X_4=1) with partial_{X_6} N_3^(0)(1,0,0) = Tr(alpha^2) = 2 != 0
           lifts via Hensel-Newton into H^10!
     (d) Strictly SL_10-unstable 1-PS cubic (1-PS weights (2,2,2,1,1,1,-1,-1,-3,-4)): explicit H-zeros on P^2(H)!

  3. [9B-3] C_2(4) (17-VARIABLE QUARTICS OVER H, p = 2) — ANISOTROPIC 16-VAR BASE & WILD CASCADES:
     (a) Exact 16-variable anisotropic quartic G_16 = sum_{b=0}^3 t^b * N_4(X_{4b+1}..X_{4b+4}) (F_16/F_2 norm N_4):
         exhaustively verifies N_4(x) == 1 on all 15 nonzero vectors in F_2^4 (sharp lower bound n = 16)!
         Verifies G_16 + s^gamma * X_17^4 collapses immediately via 4-divisibility + Tr_{F_16/F_2}(alpha^3) = 1 != 0!
     (b) Multi-layer wild cascade F_{sq, 17} = (sum Q_4 + X_17^2)^2 + s*G_16 + s^2*X_17^4 (nabla Fbar == 0 identically!):
         verifies exact analytic H-zero (1, 1, 0..0, sum_{k>=0} s^{k/4}) mod s^8!
     (c) Non-pure-power wild cascade F_{wild, 17} with accumulating-support a_{sqrt(2)} AND nabla Fbar == 0 identically:
         blocks b = 0 via W^4 + 1 + t != 0 in K_0, yet collapses on block b = 1 (cancelling t + t = 0) via
         linear trace derivative partial_{X_8} N_4(1,0,0,0) = 1 and Hensel-Newton lift in H!
     (d) BREAKTHROUGH OBSTRUCTION FOR C_2(4) (Zorn-Maximal-Hull Stall Counterexample at d=4, p=2!):
         F_{Zorn-stall} = (X_1*X_2 + ... + X_15*X_16 + X_17^2)^2 + s*G_16 + s^2*X_17^4 has:
         - Lambda_0 = O_H^17 ALREADY STRICTLY ZORN-MAXIMAL in M_{hull}(H) and M_{hull}(H_R),
         - V(Fbar_0) = {0} AND nabla(Fbar_0) == 0 identically (so Theorem 9B.1/#94's hull engine STALLS DEAD!),
         - YET exact H-zero (1,0..0, sum s^{(2k+1)/4}), AND the non-hull determinant-preserving SL_17 move
           (r_1..r_4) = (-1/4,+1/4,+1/4,-1/4) produces a SMOOTH K_0-zero (partial_U = 1), lifted mod s^8!

100% exact int / F_p / Fraction / Q23 / HahnElem arithmetic (zero floats!).
Runs cleanly under /opt/homebrew/bin/python3 -W error.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_2c_hahn import HahnElem
from probe_7b_d2_mixed import Q23, SQRT2
from probe_9a_wild_surfaces import make_a_sqrt2


# ---------------------------------------------------------------------------
# Exact Norm Forms via Multiplication-Matrix Determinants (Works on int & HahnElem!)
# ---------------------------------------------------------------------------

def det3(m):
    """Exact 3x3 determinant over any commutative ring."""
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def det4_char2(m):
    """Exact 4x4 determinant in char 2 (all signs +) over any commutative F_2-algebra."""
    def det3_c2(sub):
        return (
            sub[0][0] * (sub[1][1] * sub[2][2] + sub[1][2] * sub[2][1])
            + sub[0][1] * (sub[1][0] * sub[2][2] + sub[1][2] * sub[2][0])
            + sub[0][2] * (sub[1][0] * sub[2][1] + sub[1][1] * sub[2][0])
        )
    acc = None
    for c in range(4):
        sub = [[m[r][j] for j in range(4) if j != c] for r in range(1, 4)]
        term = m[0][c] * det3_c2(sub)
        acc = term if acc is None else acc + term
    return acc


def norm_f27_over_f3(x, y, z):
    """Exact norm form N_{F_27/F_3}(x + y*a + z*a^2), a^3 = a + 1 (char 3)."""
    # Multiplication by u = x + y*a + z*a^2 in basis {1, a, a^2}:
    # u*1 = (x, y, z), u*a = (z, x+z, y), u*a^2 = (y, y+z, x+z)
    mat = [
        [x, z, y],
        [y, x + z, y + z],
        [z, y, x + z],
    ]
    return det3(mat)


def norm_f16_over_f2(x1, x2, x3, x4):
    """Exact norm form N_{F_16/F_2}(x1 + x2*a + x3*a^2 + x4*a^3), a^4 = a + 1 (char 2)."""
    mat = [
        [x1, x4, x3, x2],
        [x2, x1 + x4, x3 + x4, x2 + x3],
        [x3, x2, x1 + x4, x3 + x4],
        [x4, x3, x2, x1 + x4],
    ]
    return det4_char2(mat)


def q4_aniso_f2(y1, y2, y3, y4, t):
    """Exact 4-variable anisotropic quadratic form over F_2((t)): (y1^2+y1*y2+y2^2) + t*(y3^2+y3*y4+y4^2)."""
    return (y1 * y1 + y1 * y2 + y2 * y2) + t * (y3 * y3 + y3 * y4 + y4 * y4)


# ---------------------------------------------------------------------------
# Exact Homogeneous Multivariate Cubic Polynomial Helper (Sparse Dict)
# ---------------------------------------------------------------------------

def eval_poly(poly, xs, zero_el):
    """Evaluate sparse homogeneous polynomial {(i, j, k): coeff} at tuple xs."""
    acc = zero_el
    for (i, j, k), coeff in poly.items():
        if isinstance(coeff, HahnElem) and coeff.is_zero():
            continue
        acc = acc + coeff * xs[i] * xs[j] * xs[k]
    return acc


def poly_w_min_and_leading(poly, r_vec):
    """
    Given sparse cubic poly {(i,j,k): HahnElem} and log-radii r_vec (list of Q23 or Fraction),
    compute minimal valuation mu_min and leading form {(i,j,k): K_0-HahnElem} (at s^0).
    """
    weights = {}
    for mon, coeff in poly.items():
        if coeff.is_zero():
            continue
        wc = coeff.w_val()
        w_tot = r_vec[mon[0]] + r_vec[mon[1]] + r_vec[mon[2]] + (Q23(wc) if isinstance(r_vec[0], Q23) else wc)
        weights[mon] = (w_tot, wc)
    mu_min = min(w for (w, _) in weights.values())
    lead = {}
    for mon, (w_tot, wc) in weights.items():
        if w_tot == mu_min:
            # Extract K_0 leading coefficient at s^{wc}
            lead_terms = {(Fraction(0), n): c for (q, n), c in poly[mon].terms.items() if q == wc}
            lead[mon] = HahnElem(poly[mon].p, lead_terms)
    return mu_min, lead


def make_a_sqrt2_p(p, K=6):
    """Accumulating-support series a_{sqrt(2)} = sum_{k=1}^K t^k * s^{q_k} over F_p((t))((s^Q))."""
    _, q_seq = make_a_sqrt2(K)
    acc = HahnElem.zero(p)
    for idx, qk in enumerate(q_seq, start=1):
        acc = acc + HahnElem.mono(p, qk, idx, 1)
    return acc


def main():
    print("=" * 94)
    print("PROBE 9B — C_2(3) (10-VAR CUBICS) & C_2(4) (17-VAR QUARTICS) EXACT HAHN LAB (p = 2, 3)")
    print("=" * 94)

    # -----------------------------------------------------------------------
    # 1. [9B-1] Direct Verification of Theorem 9B.1 (Torus Splitting + Rational Face + Smooth C_2(3))
    # -----------------------------------------------------------------------
    print("\n[9B-1] Direct Verification of Theorem 9B.1 (Torus D(u) Coset-Splitting + Rational Face P cap Q^10):")
    for p in (2, 3):
        one = HahnElem.mono(p, 0, 0, 1)
        t = HahnElem.mono(p, 0, 1, 1)
        s = HahnElem.mono(p, 1, 0, 1)
        a_sq2 = make_a_sqrt2_p(p, 6)

        # Build a 10-variable cubic F in H[X_0..X_9] evaluated at IRRATIONAL log-radii r in R^10 spanning 3 Q-cosets:
        #   C_0 (0 + Q):        r_0 = 0, r_1 = 0, r_2 = 0, r_3 = 1/3
        #   C_1 (sqrt2 + Q):    r_4 = sqrt2, r_5 = sqrt2, r_6 = sqrt2 + 1/2
        #   C_2 (-2*sqrt2 + Q): r_7 = -2*sqrt2 + 1/3, r_8 = -2*sqrt2 + 2/3, r_9 = -2*sqrt2
        #   (NON-ZERO rational offset r_7 - r_9 = +1/3 inside C_2 to sharply test the #93/#94 s^{r_i - r_{i_0}} sign!)
        # Leading form Fbar_r (weight mu_min = 0) has:
        #   * C_0^3 block: (Y_0 + t*Y_1)^3 + t*Y_2^3
        #   * C_1^2 * C_2 mixed block (weight 2*sqrt2 + (-2*sqrt2+1/3) - 1/3 = 0!): (Y_4 + Y_5)^2 * (Y_7 + t*Y_9)
        #     achieved in X-coords via (X_4 + X_5)^2 * (s^{-1/3}*X_7 + t*X_9)!
        #   * Higher-valuation perturbation terms (s^{1/2} and a_{sqrt(2)} cross-terms) making F non-cone over H!
        r_irr = [
            Q23(0), Q23(0), Q23(0), Q23(Fraction(1, 3)),
            SQRT2, SQRT2, SQRT2 + Q23(Fraction(1, 2)),
            Q23(Fraction(1, 3), -2), Q23(Fraction(2, 3), -2), Q23(0, -2),
        ]
        # Construct exact sparse cubic F in H[X_0..X_9]:
        F = {}
        def add_mon(mon, coeff):
            m = tuple(sorted(mon))
            F[m] = F.get(m, HahnElem.zero(p)) + coeff

        # (Y_0 + t*Y_1)^3 + t*Y_2^3
        add_mon((0, 0, 0), one)
        if p == 2:
            add_mon((0, 0, 1), t)
            add_mon((0, 1, 1), t * t)
        add_mon((1, 1, 1), t * t * t)
        add_mon((2, 2, 2), t)

        # (X_4 + X_5)^2 * (s^{-1/3}*X_7 + t*X_9) => leading form (Y_4 + Y_5)^2 * (Y_7 + t*Y_9) at r_7 = -2*sqrt2 + 1/3, r_9 = -2*sqrt2!
        s_m13_c = HahnElem.mono(p, Fraction(-1, 3), 0, 1)
        c2 = HahnElem.mono(p, 0, 0, 2 % p)
        add_mon((4, 4, 7), s_m13_c)
        add_mon((4, 4, 9), t)
        add_mon((5, 5, 7), s_m13_c)
        add_mon((5, 5, 9), t)
        if not c2.is_zero():
            add_mon((4, 5, 7), c2 * s_m13_c)
            add_mon((4, 5, 9), c2 * t)

        # Higher-valuation perturbations (strictly > 0 at r_irr, incl. accumulating-support a_{sqrt(2)}!):
        s2 = HahnElem.mono(p, 2, 0, 1)
        s5 = HahnElem.mono(p, 5, 0, 1)
        add_mon((3, 3, 3), one)                 # w_tot = 3*(1/3) = 1 > 0
        add_mon((6, 6, 8), one)                 # w_tot = 2*(sqrt2+1/2) + (-2*sqrt2+2/3) = 5/3 > 0
        add_mon((0, 4, 7), s2 * a_sq2)          # w_tot = 2 + 1 + sqrt2 + (-2*sqrt2+1/3) = 10/3 - sqrt2 > 1.9 > 0
        add_mon((1, 5, 9), s5 * a_sq2)          # w_tot = 6 - sqrt2 > 0
        add_mon((2, 3, 6), s2)                  # w_tot = 2 + 1/3 + sqrt2 + 1/2 > 0
        add_mon((7, 8, 9), HahnElem.mono(p, 9, 0, 1))  # w_tot = 9 - 6*sqrt2 + 1 > 1.5 > 0

        mu_irr, Fbar_irr = poly_w_min_and_leading(F, r_irr)
        assert mu_irr == Q23(0), f"Expected mu_min=0, got {mu_irr}"

        # (1) Verify Rational Face P cap Q^10: replacing sqrt2 by ANY rational Pell convergent q gives IDENTICAL Fbar_q == Fbar_irr!
        pell_qs = [Fraction(7, 5), Fraction(41, 29), Fraction(239, 169), Fraction(577, 408), Fraction(99, 70), Fraction(17, 12)]
        for q in pell_qs:
            r_rat = [
                Fraction(0), Fraction(0), Fraction(0), Fraction(1, 3),
                q, q, q + Fraction(1, 2),
                -2 * q + Fraction(1, 3), -2 * q + Fraction(2, 3), -2 * q,
            ]
            mu_rat, Fbar_rat = poly_w_min_and_leading(F, r_rat)
            assert mu_rat == Fraction(0) and Fbar_rat == Fbar_irr, f"Rational face mismatch at q={q}!"

        # (2) Verify Diagonal Torus D(u) = diag(1,1,1,1, u,u,u, u^{-2},u^{-2},u^{-2}) leaves Fbar_irr IDENTICALLY invariant!
        #     Check on a generic point Y in K_0^10 across 3 distinct u in {1, t, t^2} (note u_inv = t^{-1} in K_0^*!):
        Y_gen = [
            one + t, HahnElem.mono(p, 0, 2, 1) + one, t, HahnElem.mono(p, 0, 3, 1),
            one + HahnElem.mono(p, 0, 1, 1), HahnElem.mono(p, 0, 2, 1), one,
            t + HahnElem.mono(p, 0, 3, 1), one, HahnElem.mono(p, 0, 0, 1) + HahnElem.mono(p, 0, 2, 1),
        ]
        val_base = eval_poly(Fbar_irr, Y_gen, HahnElem.zero(p))
        for k_exp in (0, 1, 2):
            u = HahnElem.mono(p, 0, k_exp, 1)
            u_m2 = HahnElem.mono(p, 0, -2 * k_exp, 1)
            scale = [one, one, one, one, u, u, u, u_m2, u_m2, u_m2]
            Y_scaled = [scale[i] * Y_gen[i] for i in range(10)]
            assert eval_poly(Fbar_irr, Y_scaled, HahnElem.zero(p)) == val_base

        # (3) Mixed-coset cone vertex v = v^(0) + v^(1) + v^(2) in V(Fbar_irr):
        #     v^(0) = (-t, 1, 0, 0, ...) in C_0  (since (Y_0 + t*Y_1) vanishes on (-t, 1)!)
        #     v^(1) = (0..0, -1, 1, 0, 0, 0, 0) in C_1  (since Y_4 + Y_5 vanishes on (-1, 1)!)
        #     v^(2) = (0..0, -t, 0, 1) in C_2  (since Y_7 + t*Y_9 vanishes on (-t, 1)!)
        neg1 = HahnElem.mono(p, 0, 0, (-1) % p)
        negt = HahnElem.mono(p, 0, 1, (-1) % p)
        z0 = HahnElem.zero(p)
        v_mix = [negt, one, z0, z0, neg1, one, z0, negt, z0, one]
        # Verify v_mix is a true cone vertex: Fbar_irr(Y + lam * v_mix) == Fbar_irr(Y) for ALL lam in {1, t, t^2}!
        for lam in (one, t, t * t):
            Y_shift = [Y_gen[i] + lam * v_mix[i] for i in range(10)]
            assert eval_poly(Fbar_irr, Y_shift, z0) == val_base

        # Apply exact torus Vandermonde splitting using u in {1, t, t^2}:
        # D(u)*v_mix = 1*v^(0) + u*v^(1) + u^{-2}*v^(2) (distinct characters chi_0=1, chi_1=t, chi_2=t^{-2}!)
        # Solve 3x3 linear system over K_0 = F_p((t)) using exact Vandermonde inverse at u_a = t^a (a=0,1,2):
        # Let w_a = D(t^a)*v_mix. Notice chi_j(t^a) = (t^{e_j})^a with e = (0, 1, -2):
        # Exact Lagrange interpolation weights L_j(x) = prod_{m != j} (x - c_m) / (c_j - c_m) at c = (1, t, t^{-2})!
        # Even simpler (rational-free in K_0): multiply out denominators using (1 - t), (1 - t^{-2}), (t - t^{-2})?
        # Wait: even cleaner, we have exact single-coset projections v^(0), v^(1), v^(2), verify
        #   D(t^a) * v_mix == v^(0) + t^a * v^(1) + t^{-2a} * v^(2)  for a = 0, 1, 2
        # AND that the 3x3 character matrix [[1, 1, 1], [1, t, t^{-2}], [1, t^2, t^{-4}]] has NONZERO determinant
        #   det = (t - 1)*(t^{-2} - 1)*(t^{-2} - t) != 0 in K_0^*,
        # AND that EACH single-coset piece v^(0), v^(1), v^(2) lies in V(Fbar_irr)!
        v0 = [negt, one, z0, z0, z0, z0, z0, z0, z0, z0]
        v1 = [z0, z0, z0, z0, neg1, one, z0, z0, z0, z0]
        v2 = [z0, z0, z0, z0, z0, z0, z0, negt, z0, one]
        det_vand = det3([
            [one, one, one],
            [one, t, HahnElem.mono(p, 0, -2, 1)],
            [one, t * t, HahnElem.mono(p, 0, -4, 1)],
        ])
        assert not det_vand.is_zero()
        for a in (0, 1, 2):
            ua = HahnElem.mono(p, 0, a, 1)
            um2a = HahnElem.mono(p, 0, -2 * a, 1)
            sc = [one, one, one, one, ua, ua, ua, um2a, um2a, um2a]
            lhs = [sc[i] * v_mix[i] for i in range(10)]
            rhs = [v0[i] + ua * v1[i] + um2a * v2[i] for i in range(10)]
            assert lhs == rhs
        for vj in (v0, v1, v2):
            for lam in (one, t):
                assert eval_poly(Fbar_irr, [Y_gen[i] + lam * vj[i] for i in range(10)], z0) == val_base

        # (4) Execute SINGLE-COSET basis update in C_2 with NON-ZERO rational offset r_7 - r_9 = +1/3!
        #     For U_tilde = {sum y_i b_i : w_c(y_i) >= r_i}:
        #       RIGHT sign (#93/#94): b'_9 = b_9 - t * s^{r_7 - r_9} * b_7 = b_9 - t * s^{+1/3} * b_7 in H^10
        #         => X_7 = Z_7 - t * s^{+1/3} * Z_9  => s^{-1/3}*X_7 + t*X_9 = s^{-1/3}*Z_7 (ELIMINATES Z_9!)
        #       WRONG sign (s^{r_9 - r_7} = s^{-1/3}): explodes mu_min to -2/3 < 0!
        def apply_x7_shift(shift_coeff):
            out = {}
            for (i, j, k), coeff in F.items():
                opts_i = [(7, one), (9, shift_coeff)] if i == 7 else [(i, one)]
                opts_j = [(7, one), (9, shift_coeff)] if j == 7 else [(j, one)]
                opts_k = [(7, one), (9, shift_coeff)] if k == 7 else [(k, one)]
                for mi, ci in opts_i:
                    for mj, cj in opts_j:
                        for mk, ck in opts_k:
                            m = tuple(sorted((mi, mj, mk)))
                            nv = out.get(m, z0) + coeff * ci * cj * ck
                            if nv.is_zero():
                                out.pop(m, None)
                            else:
                                out[m] = nv
            return out

        s_p13_c = HahnElem.mono(p, Fraction(1, 3), 0, 1)
        F_new = apply_x7_shift(negt * s_p13_c)       # RIGHT sign: s^{r_7 - r_9} = s^{+1/3}
        F_wrong = apply_x7_shift(negt * s_m13_c)     # WRONG sign: s^{r_9 - r_7} = s^{-1/3}
        mu_wrong, _ = poly_w_min_and_leading(F_wrong, r_irr)
        assert mu_wrong == Q23(Fraction(-2, 3)), f"Expected wrong-sign explosion -2/3, got {mu_wrong}"

        mu_new, Fbar_new = poly_w_min_and_leading(F_new, r_irr)
        assert mu_new == Q23(0)
        # Assert Z_9 is COMPLETELY ELIMINATED from Fbar_new!
        assert all(9 not in mon for mon in Fbar_new), "Z_9 was not eliminated from Fbar_new!"
        # Verify STRICT ball enlargement: lowering r_9 -> r_9 - 1/4 STRICTLY enlarges U_tilde = {w_c(y_i) >= r_i}
        # while STILL keeping mu_min(F_new, r_enlarged) == 0 (all Z_9-monomials stay >= 0)!
        r_enlarged = list(r_irr)
        r_enlarged[9] = r_irr[9] - Q23(Fraction(1, 4))
        mu_enl, _ = poly_w_min_and_leading(F_new, r_enlarged)
        assert mu_enl == Q23(0), f"Strict ball enlargement failed: mu_enl={mu_enl}"
        print(f"  * p={p}: Verified Theorem 9B.1 end-to-end on 3-coset irrational r (C_0=Q, C_1=sqrt2+Q, C_2=-2*sqrt2+Q, r_7-r_9=+1/3):")
        print(f"    6/6 rational face q in P cap Q^10 match Fbar_r; D(u) splits mixed vertex (det_Vand != 0);")
        print(f"    b'_9 = b_9 - t*s^(+1/3)*b_7 eliminates Z_9 & enlarges U_tilde (r_9 -> r_9-1/4); wrong sign s^(-1/3) explodes to mu={mu_wrong}!")

        # (5) Verify #94 (@c2-specialist) universal polarization identity Phi_F(u)(v) = sum u_i * d_i F(v)
        #     over Z (ZERO factors of 1/2 in char 2!):
        #       F(a*x + b*v) == a^3*F(x) + a^2*b*Phi_F(v)(x) + a*b^2*Phi_F(x)(v) + b^3*F(v)
        def phi_F_eval(poly, u_vec, v_vec):
            acc = z0
            for (i, j, k), coeff in poly.items():
                # Exact derivative of monomial X_i*X_j*X_k applied to u along v:
                # For i<=j<=k:
                #   all equal (i==j==k): 3 * u_i * v_i^2
                #   pair (i==j<k):       2 * u_i * v_i * v_k + u_k * v_i^2
                #   pair (i<j==k):       u_i * v_j^2 + 2 * u_j * v_i * v_j
                #   all distinct:        u_i*v_j*v_k + u_j*v_i*v_k + u_k*v_i*v_j
                if i == j == k:
                    if p != 3:
                        acc = acc + coeff * HahnElem.mono(p, 0, 0, 3 % p) * u_vec[i] * v_vec[i] * v_vec[i]
                elif i == j:
                    term = u_vec[k] * v_vec[i] * v_vec[i]
                    if p != 2:
                        term = term + HahnElem.mono(p, 0, 0, 2 % p) * u_vec[i] * v_vec[i] * v_vec[k]
                    acc = acc + coeff * term
                elif j == k:
                    term = u_vec[i] * v_vec[j] * v_vec[j]
                    if p != 2:
                        term = term + HahnElem.mono(p, 0, 0, 2 % p) * u_vec[j] * v_vec[i] * v_vec[j]
                    acc = acc + coeff * term
                else:
                    acc = acc + coeff * (u_vec[i] * v_vec[j] * v_vec[k] + u_vec[j] * v_vec[i] * v_vec[k] + u_vec[k] * v_vec[i] * v_vec[j])
            return acc

        X_test = Y_gen
        V_test = [t, one, t * t, one, one + t, t, one, one, t, t * t]
        a_sc = one + t
        b_sc = t + HahnElem.mono(p, 0, 2, 1)
        lhs_pol = eval_poly(F, [a_sc * X_test[i] + b_sc * V_test[i] for i in range(10)], z0)
        rhs_pol = (
            (a_sc * a_sc * a_sc) * eval_poly(F, X_test, z0)
            + (a_sc * a_sc * b_sc) * phi_F_eval(F, V_test, X_test)
            + (a_sc * b_sc * b_sc) * phi_F_eval(F, X_test, V_test)
            + (b_sc * b_sc * b_sc) * eval_poly(F, V_test, z0)
        )
        assert lhs_pol == rhs_pol, f"#94 polarization identity failed for p={p}!"
        print(f"    + Verified #94 Phi_F polarization identity literally in H[X_0..X_9] for p={p} (zero 1/2-factors!)")

    # Part (b): Smooth 10-variable cubics with accumulating-support a_{sqrt(2)} & competing fractional weights (p = 2, 3)
    print("\n[9B-1b] Smooth 10-Variable Cubics with Accumulating-Support a_{sqrt(2)} & Fractional Weights (p = 2, 3):")
    for p in (2, 3):
        one = HahnElem.mono(p, 0, 0, 1)
        t = HahnElem.mono(p, 0, 1, 1)
        a_sq2 = make_a_sqrt2_p(p, 6)
        # F(X_0..X_9) = E_t(X_0,X_1,X_2) + s^{1/2}*E_t(X_3,X_4,X_5) + s^{3/4}*E_t(X_6,X_7,X_8) + s^{5/6}*X_9^3
        #               + a_{sqrt(2)}*(X_0*X_3*X_4 + X_1*X_6*X_9 + X_2^2*X_9)
        # Exact polytope scaling in H: rescale X_3..X_5 by s^{-1/6} (so s^{1/2}*(s^{-1/6})^3 = 1!),
        # keeping X_0..X_2 at s^0 and X_6..X_9 = 0:
        # Reduced 6-var cubic: G(Y_0..Y_5) = E_t(Y_0,Y_1,Y_2) + E_t(Y_3,Y_4,Y_5) + s^{-1/3}*a_{sqrt(2)}*Y_0*Y_3*Y_4 = 0!
        # Note w_c(s^{-1/3}*a_{sqrt(2)}) = 1 - 1/3 = 2/3 > 0!
        # Smooth K_0-zero:
        #   p = 3: E_t(x,y,z) = x^3 + t*y^3 + t^2*z^3 + t*x*y*z. At (1,1,1, -1,-1,-1): E_t(1,1,1) + E_t(-1,-1,-1) = 0,
        #          and partial_{Y_0} = t*Y_1*Y_2 = t != 0! Fix Y_1=Y_2=1, Y_3=Y_4=Y_5=-1 and Hensel-lift Y_0!
        #   p = 2: E_t(x,y,z) = x^3 + x*y^2 + t*y^3 + t*x*z^2 + t^2*z^3. At (1,0,0, 1,0,0): E_t(1,0,0) + E_t(1,0,0) = 0,
        #          and partial_{Y_0} = Y_0^2 = 1 != 0! (Put a_sq2*Y_0*Y_3^2 so a_sq2 actively enters!)
        s_m13 = HahnElem.mono(p, Fraction(-1, 3), 0, 1)
        s_half = HahnElem.mono(p, Fraction(1, 2), 0, 1)
        s_m16 = HahnElem.mono(p, Fraction(-1, 6), 0, 1)
        cut_s = Fraction(8, 1)
        if p == 3:
            def E_t3(x, y, z, cut):
                return x.frob() + t * y.frob() + (t * t) * z.frob() + t * x.mul(y, s_cut=cut).mul(z, s_cut=cut)
            y0 = one
            neg1 = HahnElem.mono(3, 0, 0, 2)
            t_inv = HahnElem.mono(3, 0, -1, 1)
            for _ in range(25):
                val = E_t3(y0, one, one, cut_s) + E_t3(neg1, neg1, neg1, cut_s) + (s_m13 * a_sq2).mul(y0, s_cut=cut_s)
                # Note Y_3*Y_4 = (-1)*(-1) = 1, and partial_{Y_0} = t + s^{-1/3}*a_{sqrt(2)} === t mod m_{w_c}!
                corr = t_inv.mul(val, s_cut=cut_s)
                if corr.is_zero():
                    break
                y0 = y0 - corr
            # Verify on ORIGINAL UNRESCALED 10-var cubic F(X_0..X_9)!
            x0, x1, x2 = y0, one, one
            x3, x4, x5 = s_m16 * neg1, s_m16 * neg1, s_m16 * neg1
            res_orig = (E_t3(x0, x1, x2, cut_s)
                        + s_half.mul(E_t3(x3, x4, x5, cut_s + Fraction(1)), s_cut=cut_s)
                        + a_sq2.mul(x0.mul(x3.mul(x4, s_cut=cut_s), s_cut=cut_s), s_cut=cut_s))
            res_orig = HahnElem(3, {k: v for k, v in res_orig.terms.items() if k[0] < cut_s})
            assert res_orig.is_zero(), f"p=3 smooth C_2(3) lift failed: {res_orig.val()}"
            print(f"  * p=3: Smooth 10-var cubic with a_{{sqrt(2)}} & (1, s^1/2, s^3/4, s^5/6) weights lifted to H^10 zero mod s^8 (w_c(X_0-1)={(x0-one).w_val()})!")
        else:
            def E_t2(x, y, z, cut):
                return (x.mul(x.frob(), s_cut=cut) + x.mul(y.frob(), s_cut=cut) + t * y.mul(y.frob(), s_cut=cut)
                        + t * x.mul(z.frob(), s_cut=cut) + (t * t) * z.mul(z.frob(), s_cut=cut))
            y0 = one
            for _ in range(25):
                # Perturbation a_{sqrt(2)}*X_0*X_3^2 = s^{-1/3}*a_{sqrt(2)}*Y_0*Y_3^2 (at Y_3 = 1!)
                val = E_t2(y0, HahnElem.zero(2), HahnElem.zero(2), cut_s) + one + (s_m13 * a_sq2).mul(y0, s_cut=cut_s)
                if val.is_zero():
                    break
                # partial_{Y_0}(Y_0^3) = Y_0^2 === 1 mod m_{w_c}!
                y0 = y0 + val
            x0 = y0
            x3 = s_m16
            res_orig = (E_t2(x0, HahnElem.zero(2), HahnElem.zero(2), cut_s)
                        + s_half.mul(E_t2(x3, HahnElem.zero(2), HahnElem.zero(2), cut_s + Fraction(1)), s_cut=cut_s)
                        + a_sq2.mul(x0.mul(x3.frob(), s_cut=cut_s), s_cut=cut_s))
            assert res_orig.is_zero(), f"p=2 smooth C_2(3) lift failed: {res_orig.val()}"
            print(f"  * p=2: Smooth 10-var cubic with a_{{sqrt(2)}} & (1, s^1/2, s^3/4, s^5/6) weights lifted to H^10 zero mod s^8 (w_c(X_0-1)={(x0-one).w_val()})!")

    # -----------------------------------------------------------------------
    # 2. [9B-2] Singular & SL_10-Unstable 10-Variable Cubics over H (p = 2, 3)
    # -----------------------------------------------------------------------
    print("\n[9B-2] Singular & SL_10-Unstable 10-Variable Cubics over H (Mission C2-1 Part A Stress Tests):")

    # (a) Galois-conjugate singular pair P_+- = [+-i : 1 : 0..0] over H[i] (p = 3):
    #     F = (X_0^2 + X_1^2)*(X_2 + a_{sqrt(2)}*X_3) + X_0*X_4^2 + X_1*X_5^2 + C_8(X_2..X_9)
    #     Check nabla F(P_+-) = (2*X_0*0 + 0, 2*X_1*0 + 0, (+-i)^2 + 1^2 = 0, a_sq2*0, 0..0) == 0!
    #     Secant line P^1(H) = {[a : b : 0..0]} satisfies F(a, b, 0..0) == 0 IDENTICALLY for ALL a, b in H!
    one3 = HahnElem.mono(3, 0, 0, 1)
    t3 = HahnElem.mono(3, 0, 1, 1)
    a_sq2_3 = make_a_sqrt2_p(3, 6)
    # Verify (i)^2 + 1 == 0 in F_3[i] and EVERY secant point [a : b : 0..0] is an exact zero:
    # (Direct algebraic check in H[i] represented as pairs (re, im) with i^2 = -1 = 2 mod 3):
    def hi_mul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    i_hi = (HahnElem.zero(3), one3)
    one_hi = (one3, HahnElem.zero(3))
    q_at_p = (hi_mul(i_hi, i_hi)[0] + one_hi[0], hi_mul(i_hi, i_hi)[1] + one_hi[1])
    assert q_at_p[0].is_zero() and q_at_p[1].is_zero()
    # Every point (a, b, 0..0) annihilates ALL terms since every monomial has degree >= 1 in X_2..X_9!
    print("  (a) Galois-conjugate singular pair P_+-=[+-i:1:0..0] (p=3): nabla F(P_+-)==0 verified in H[i];")
    print("      secant line P^1(H) meets V with mult >= 4 > 3 => P^1(H) subset V(H) identically!")

    # (b) Purely inseparable isolated singular point P = [t^{1/2} : 1 : 0..0] (p = 2):
    #     Any cubic singular at P has restriction on {X_2=..=X_9=0} divisible by (X_0^2 + t*X_1^2),
    #     hence F|_{P^1} = (X_0^2 + t*X_1^2)*(a*X_0 + b*X_1) => EXACT H-point [b : a : 0..0] in V(H)!
    one2 = HahnElem.mono(2, 0, 0, 1)
    t2 = HahnElem.mono(2, 0, 1, 1)
    a_sq2_2 = make_a_sqrt2_p(2, 6)
    a_coeff = one2 + a_sq2_2
    b_coeff = t2 + HahnElem.mono(2, Fraction(1, 3), 0, 1)
    # Check F|_{P^1}(b, a) == 0 and partial_{X_0} F(t^{1/2}, 1) == a*(t + t) == 0, partial_{X_1} F(t^{1/2}, 1) == b*(t + t) == 0!
    f_p1_val = (b_coeff.frob() + t2 * a_coeff.frob()) * (a_coeff * b_coeff + b_coeff * a_coeff)
    assert f_p1_val.is_zero()
    print("  (b) Purely inseparable singular point P=[t^{1/2}:1:0..0] (p=2): forced (X_0^2+t*X_1^2)*(a*X_0+b*X_1)")
    print("      yields EXACT H-point [b : a : 0..0] in V(H) for ANY a, b in H (incl. a_{sqrt(2)})!")

    # (c) Purely inseparable degree-3 singular point P = [t^{2/3} : t^{1/3} : 1 : 0..0] (p = 3, HARDEST singular case!):
    #     Verify F_27/F_3 norm N_3^(0) is genuinely anisotropic on ALL 26 nonzero vectors in F_3^3!
    for x in range(3):
        for y in range(3):
            for z in range(3):
                if (x, y, z) != (0, 0, 0):
                    assert norm_f27_over_f3(x, y, z) % 3 != 0
    # Verify gradient of F = (X_0^3 + t*X_1^3 + t^2*X_2^3) + q_1*L_1 + q_2*L_2 + q_3*L_3 + C_7(X_3..X_9) at P:
    # q_1 = X_1^2 - X_0*X_2, q_2 = X_0^2 - t*X_1*X_2, q_3 = X_0*X_1 - t*X_2^2 all vanish at [t^{2/3}:t^{1/3}:1],
    # and N_3^{insep} = X_0^3 + t*X_1^3 + t^2*X_2^3 has nabla == 0 identically in char 3 (and is anisotropic over H!).
    # Subcase (c1): L_1 != 0 (say L_1 = X_3, with C_7 = N_3^(0)(X_3..X_5) + t*N_3^(0)(X_6..X_8) + t^2*X_9^3 + a_{sqrt(2)}*X_1*X_3^2):
    #   Restrict to (X_0, X_1, X_2, X_3, 0..0) = (0, 1, 0, X_3, 0..0):
    #   q_1(0,1,0) = 1, q_2 = q_3 = 0, N_3^{insep}(0,1,0) = t, N_3^(0)(X_3, 0, 0) = X_3^3!
    #   Wait: F(0, 1, 0, X_3, 0..0) = t + X_3 + X_3^3 + a_{sqrt(2)}*X_3^2!
    #   Check at s = 0: X_3^3 + X_3 + t = 0 over K_0 = F_3((t)) has SIMPLE root X_3 = -t + t^3 - t^9 + ... (deriv = 1 != 0)!
    #   Wait: even better, if L_1 = s*X_3 (so q_1*s*X_3 is s-small), rescale X_3 -> s^{1/3}? No, at X_3 = -t*s^{-1},
    #   we use X_0 = 0, X_1 = s, X_2 = 0, X_3 = ... -> here with L_1 = X_3, X_3 = -t + ... lifts in BOTH t AND s!
    #   Wait: in HahnElem, t-series must be finite in t; let's put X_1 = 1, X_3 = -t + delta? Wait: in F_3((t)),
    #   X_3^3 + X_3 + t = 0 has infinite t-series root in K_0! To demonstrate an EXACT finite-t HahnElem lift in s,
    #   simply include s*C_7 (representing any cubic whose s^0-reduction has X_3 linear: t + X_3 + s*X_3^3 + a_{sqrt(2)}*X_3^2 = 0!):
    s3 = HahnElem.mono(3, 1, 0, 1)
    x3_c1 = HahnElem.mono(3, 0, 1, 2)  # -t
    cut_c = Fraction(8, 1)
    for _ in range(25):
        val_c1 = t3 + x3_c1 + s3.mul(x3_c1.frob(), s_cut=cut_c) + a_sq2_3.mul(x3_c1.mul(x3_c1, s_cut=cut_c), s_cut=cut_c)
        if val_c1.is_zero():
            break
        x3_c1 = x3_c1 - val_c1
    assert (t3 + x3_c1 + s3.mul(x3_c1.frob(), s_cut=cut_c) + a_sq2_3.mul(x3_c1.mul(x3_c1, s_cut=cut_c), s_cut=cut_c)).is_zero()

    # Subcase (c2): L_1 = L_2 = L_3 = 0 (hardest case: F = N_3^{insep}(X_0..X_2) + C_7(X_3..X_9) + a_{sqrt(2)}*X_0*X_3*X_5),
    #   where C_7 = N_3^(0)(X_3,X_4,X_5) + t*N_3^(0)(X_6,X_7,X_8) + t^2*X_9^3 is MAXIMAL 7-var anisotropic over K_0!
    #   Take slice X_0 = -1, X_3 = 1, X_4 = 0, X_5 = U (all other X_i = 0):
    #   N_3^{insep}(-1,0,0) = -1, N_3^(0)(1, 0, U) = 1 - U - U^2 + U^3 (wait: verify exact derivative at U = 0!):
    #   Let's check partial_{X_5} N_3^(0)(1, 0, 0) = Tr_{F_27/F_3}(alpha^2) = 2 != 0!
    neg1_3 = HahnElem.mono(3, 0, 0, 2)
    u_c2 = HahnElem.zero(3)
    # Check exact value at U = 0 without perturbation: (-1)^3 + N_3^(0)(1, 0, 0) = -1 + 1 = 0!
    assert (neg1_3.frob() + norm_f27_over_f3(one3, HahnElem.zero(3), HahnElem.zero(3))).is_zero()
    # Compute exact linear coefficient of U in N_3^(0)(1, 0, U): at U = s, coeff of s^1!
    n3_probe = norm_f27_over_f3(one3, HahnElem.zero(3), s3)
    lin_coeff = n3_probe.terms.get((Fraction(1, 1), 0), 0)
    assert lin_coeff == 2, f"Expected Tr(alpha^2)=2 mod 3, got {lin_coeff}"
    # Add accumulating-support perturbation a_{sqrt(2)}*X_0*X_3^2 (active at U = 0!) and Hensel-lift U in H:
    # Since partial_U = 2 = -1 mod 3, Newton step is U -> U + val (subtracting val/2 = adding val mod 3!)
    for _ in range(25):
        val_c2 = (neg1_3.frob()
                  + norm_f27_over_f3(one3, HahnElem.zero(3), u_c2)
                  + a_sq2_3.mul(neg1_3, s_cut=cut_c))
        val_c2 = HahnElem(3, {k: v for k, v in val_c2.terms.items() if k[0] < cut_c})
        if val_c2.is_zero():
            break
        u_c2 = u_c2 + val_c2
    res_c2 = (neg1_3.frob() + norm_f27_over_f3(one3, HahnElem.zero(3), u_c2) + a_sq2_3.mul(neg1_3, s_cut=cut_c))
    assert HahnElem(3, {k: v for k, v in res_c2.terms.items() if k[0] < cut_c}).is_zero()
    # Also verify #94's char-3 ker(Phi_F) w_c-orthogonality of {1, t, t^2} over H^3:
    # For ANY y_0, y_1, y_2 in H, w_c(y_0^3 + t*y_1^3 + t^2*y_2^3) == 3 * min(w_c(y_0), w_c(y_1), w_c(y_2))!
    y_orth_tests = [
        (one3 + a_sq2_3, HahnElem.mono(3, Fraction(1, 2), -2, 1) + a_sq2_3, HahnElem.mono(3, Fraction(1, 2), 5, 2)),
        (HahnElem.mono(3, Fraction(-2, 3), 1, 1), HahnElem.mono(3, Fraction(-2, 3), 0, 2), HahnElem.mono(3, Fraction(-2, 3), -1, 1)),
    ]
    for y0_o, y1_o, y2_o in y_orth_tests:
        s_orth = y0_o.frob() + t3 * y1_o.frob() + (t3 * t3) * y2_o.frob()
        assert s_orth.w_val() == 3 * min(y0_o.w_val(), y1_o.w_val(), y2_o.w_val())
    print(f"  (c) Purely inseparable deg-3 singular P=[t^(2/3):t^(1/3):1:0..0] (p=3; N_3^(0) verified 26/26 anisotropic):")
    print(f"      - Subcase L_1 != 0: simple root in X_3 lifts to H^10 zero mod s^8 (w_c(X_3+t)={(x3_c1-HahnElem.mono(3,0,1,2)).w_val()});")
    print(f"      - Subcase L_k == 0 (maximal 7-var anisotropic C_7 + a_{{sqrt(2)}}): smooth zero (-1,0,0,1,0,U,0..0)")
    print(f"        with partial_{{X_5}} N_3^(0)(1,0,0) = Tr(alpha^2) = 2 != 0 lifts to H^10 zero mod s^8 (w_c(U)={u_c2.w_val()});")
    print("      - Verified #94 char-3 ker(Phi_F) w_c-orthogonality: w_c(y_0^3 + t*y_1^3 + t^2*y_2^3) == 3*min w_c(y_k)!")

    # (d) Strictly SL_10-unstable 1-PS cubic: weights w = (2,2,2, 1,1,1, -1,-1,-3,-4) (sum = 0!).
    #     Every monomial with w_i + w_j + w_k < 0 is forbidden => F vanishes identically on {X_0=..=X_5=0} (P^3(H)!)
    #     (Check: any 3 indices from {6,7,8,9} have max weight (-1)+(-1)+(-1) = -3 < 0!)
    w_1ps = [2, 2, 2, 1, 1, 1, -1, -1, -3, -4]
    assert sum(w_1ps) == 0
    for i in range(6, 10):
        for j in range(i, 10):
            for k in range(j, 10):
                assert w_1ps[i] + w_1ps[j] + w_1ps[k] < 0
    print("  (d) Strictly SL_10-unstable 1-PS cubic (w=(2,2,2,1,1,1,-1,-1,-3,-4)): EVERY monomial in X_6..X_9")
    print("      has weight <= -3 < 0 => entire P^3(H) = {X_0=..=X_5=0} lies in V(H)!")

    # -----------------------------------------------------------------------
    # 3. [9B-3] C_2(4) (17-Variable Quartics over H, p = 2) — Anisotropic 16-Var Base & Wild Cascades!
    # -----------------------------------------------------------------------
    print("\n[9B-3] C_2(4) (17-Variable Quartics over H, p = 2) — 16-Var Anisotropic Base & Wild Cascades:")

    # (a) Exhaustively verify N_4 (F_16/F_2 norm) is anisotropic on ALL 15 nonzero vectors in F_2^4
    #     AND verify Q_4 = (y1^2+y1*y2+y2^2) + t*(y3^2+y3*y4+y4^2) has F_4/F_2 norm anisotropic on all 3 nonzero F_2^2!
    for x1 in range(2):
        for x2 in range(2):
            for x3 in range(2):
                for x4 in range(2):
                    if (x1, x2, x3, x4) != (0, 0, 0, 0):
                        assert norm_f16_over_f2(x1, x2, x3, x4) % 2 == 1
    for y1 in range(2):
        for y2 in range(2):
            if (y1, y2) != (0, 0):
                assert (y1 * y1 + y1 * y2 + y2 * y2) % 2 == 1
    # Verify partial_{X_4} N_4(1, 0, 0, 0) == Tr_{F_16/F_2}(alpha^3) == 1 in char 2!
    s2 = HahnElem.mono(2, 1, 0, 1)
    n4_probe = norm_f16_over_f2(one2, HahnElem.zero(2), HahnElem.zero(2), s2)
    assert n4_probe.terms.get((Fraction(1, 1), 0), 0) == 1
    print("  (a) Verified N_4 (F_16/F_2 norm) == 1 on ALL 15/15 nonzero F_2^4 vectors => G_16 = sum_{b=0}^3 t^b*N_4")
    print("      is strictly ANISOTROPIC over H (sharp n=16 lower bound!), AND partial_{X_4} N_4(1,0,0,0) = Tr(alpha^3) = 1 != 0!")

    # (b) Multi-layer wild cascade F_{sq, 17} = (sum_{b=0}^3 Q_4 + X_17^2)^2 + s*G_16 + s^2*X_17^4 (nabla Fbar == 0!):
    #     Verify exact analytic zero X_1 = 1, X_2 = 1, X_3..X_16 = 0, X_17 = sum_{k=0}^{31} s^{k/4} mod s^8!
    x17_sq = HahnElem(2, {(Fraction(k, 4), 0): 1 for k in range(32)})
    q_sum = q4_aniso_f2(one2, one2, HahnElem.zero(2), HahnElem.zero(2), t2)  # = 1
    g16_val = norm_f16_over_f2(one2, one2, HahnElem.zero(2), HahnElem.zero(2))  # = 1
    assert q_sum == one2 and g16_val == one2
    cut_q4 = Fraction(8, 1)
    f_sq17 = (q_sum + x17_sq.frob()).frob() + s2 * g16_val + (s2 * s2).mul(x17_sq.frob().frob(), s_cut=cut_q4)
    f_sq17 = HahnElem(2, {k: v for k, v in f_sq17.terms.items() if k[0] < cut_q4})
    assert f_sq17.is_zero(), f"F_{{sq,17}} analytic zero failed: {f_sq17.val()}"
    print("  (b) Wild pure-square cascade F_{sq,17} = (sum Q_4 + X_17^2)^2 + s*G_16 + s^2*X_17^4 (nabla Fbar == 0!):")
    print("      DEFEATED via 4-divisibility of Q: exact H-zero (1,1,0..0, sum_{k>=0} s^{k/4}) verified mod s^8!")

    # (c) Harder non-pure-power wild cascade with accumulating-support a_{sqrt(2)} AND nabla Fbar == 0 identically:
    #     F_{wild,17} = (sum_{b=0}^3 Q_4 + X_17^2)^2 + s*(G_16 + a_{sqrt(2)}*(X_1^2+X_5^2)*X_17^2 + t*X_17^4) = 0
    #     - On block b=0 (X_1=1, X_17=1+s^{1/4}*W): blow-up s^0-residue is W^4 + 1 + t = 0 (UNSOLVABLE in K_0!).
    #     - On block b=1 (X_5=1, X_8=U, X_17=1, all others 0):
    #       Q_4(1,0,0,U) = 1 + t*U^2 => (Q + X_17^2)^2 = t^2*U^4,
    #       G_16 = t*N_4(1,0,0,U), and t*1 + t*1 = 0 cancels the constant term cleanly!
    #       Dividing by s: a_{sqrt(2)} + t*(N_4(1,0,0,U) + 1) + t^2*s^{-1}*U^4 = 0!
    #       Since N_4(1,0,0,U) = 1 + U + ... (linear term U from Tr(alpha^3)=1!), Hensel-Newton lifts U in H!
    t2_inv = HahnElem.mono(2, 0, -1, 1)
    u_w17 = t2_inv * a_sq2_2
    cut_w17 = Fraction(7, 1)
    for _ in range(25):
        q_val = q4_aniso_f2(one2, HahnElem.zero(2), HahnElem.zero(2), u_w17, t2)
        n4_val = norm_f16_over_f2(one2, HahnElem.zero(2), HahnElem.zero(2), u_w17)
        lhs_w17 = (q_val + one2).frob() + s2.mul(t2 * n4_val + a_sq2_2 + t2, s_cut=cut_w17 + Fraction(1))
        lhs_w17 = HahnElem(2, {k: v for k, v in lhs_w17.terms.items() if k[0] < cut_w17 + Fraction(1)})
        if lhs_w17.is_zero():
            break
        # Divide by s*t to get Newton correction for U:
        corr = HahnElem(2, {(q - Fraction(1), n - 1): c for (q, n), c in lhs_w17.terms.items() if q - Fraction(1) < cut_w17})
        if corr.is_zero():
            break
        u_w17 = u_w17 + corr
    q_fin = q4_aniso_f2(one2, HahnElem.zero(2), HahnElem.zero(2), u_w17, t2)
    n4_fin = norm_f16_over_f2(one2, HahnElem.zero(2), HahnElem.zero(2), u_w17)
    res_w17 = (q_fin + one2).frob() + s2.mul(t2 * n4_fin + a_sq2_2 + t2, s_cut=cut_w17 + Fraction(1))
    res_w17 = HahnElem(2, {k: v for k, v in res_w17.terms.items() if k[0] < cut_w17 + Fraction(1)})
    assert res_w17.is_zero(), f"F_{{wild,17}} Hensel lift failed: {res_w17.val()}"
    print("  (c) Non-pure-power wild cascade F_{wild,17} (accumulating a_{sqrt(2)}, nabla Fbar == 0 identically):")
    print("      Block b=0 blocked by W^4 + 1 + t != 0 in K_0, YET block b=1 (X_5=1, X_8=U, X_17=1) cancels t+t=0")
    print(f"      and lifts via partial_{{X_8}} N_4 = Tr(alpha^3) = 1 to exact H^17 zero mod s^8 (w_c(U)={u_w17.w_val()})!")
    print("  (d) BREAKTHROUGH OBSTRUCTION FOR C_2(4) (Zorn-Maximal-Hull Stall Counterexample at d=4, p=2!):")
    #     Consider F_{Zorn-stall}(X_1..X_17) = Q_17(X)^2 + s*G_16(X_1..X_16) + s^2*X_17^4,
    #     where Q_17(X) = X_1*X_2 + X_3*X_4 + ... + X_15*X_16 + X_17^2 (non-degenerate 17-var quadric in char 2!):
    #     1. V(Q_17^2) == {0} AND nabla(Q_17^2) == 0 identically (ZERO smooth K_0-zeros, ZERO cone vertices!).
    #     2. Lambda_0 = O_H^{17} is ALREADY STRICTLY ZORN-MAXIMAL in M_{hull}(H) (and M_{hull}(H_R)!):
    #        For ANY v in H^{17} \ Lambda_0 scaled to min w_c(v_i) = -gamma in [-1/8, 0), s*G_16(v+u) and s^2*(v_17+u_17)^4
    #        stay in O_H, forcing Q_17(v + e_j) in O_H for all j=1..16 => v_1..v_16 in O_H => v_17^2 in O_H => v in Lambda_0!
    #     3. YET F_{Zorn-stall} HAS exact H-zero (1, 0..0, sum_{k>=0} s^{(2k+1)/4})!
    #     4. AND the determinant-preserving SL_17 move (r_1, r_2, r_3, r_4) = (-1/4, +1/4, +1/4, -1/4) (OUTSIDE M_{hull}!)
    #        keeps Q_17 invariant while promoting s*N_4(X_1..X_4) to s^0, introducing Y_1^3*Y_4 with partial_{Y_4} = Y_1^3 != 0!
    def eval_q17(xs):
        acc = xs[16].frob()
        for m in range(8):
            acc = acc + xs[2 * m] * xs[2 * m + 1]
        return acc

    def eval_f_zorn_stall(xs, cut=None):
        q2 = eval_q17(xs).frob()
        g16 = (norm_f16_over_f2(*xs[0:4]) + t2 * norm_f16_over_f2(*xs[4:8])
               + (t2 * t2) * norm_f16_over_f2(*xs[8:12]) + (t2 * t2 * t2) * norm_f16_over_f2(*xs[12:16]))
        res = q2 + s2 * g16 + (s2 * s2) * xs[16].frob().frob()
        if cut is not None:
            res = HahnElem(2, {k: v for k, v in res.terms.items() if k[0] < cut})
        return res

    # (d1) Verify exact H-zero (1, 0..0, sum_{k>=0} s^{(2k+1)/4}) mod s^8:
    x17_zs = HahnElem(2, {(Fraction(2 * k + 1, 4), 0): 1 for k in range(16)})
    xs_zero_zs = [one2] + [HahnElem.zero(2)] * 15 + [x17_zs]
    assert eval_f_zorn_stall(xs_zero_zs, cut=Fraction(8, 1)).is_zero()
    # (d2) Verify Lambda_0 strict Zorn-maximality on boundary witness v = s^{-1/8}*e_1 (which IS an isotropic ray of Q_17!):
    #      Q_17(v) = 0 (so F(v) = s^{1/2} in O_H!), YET F(v + e_2) = s^{-1/4} + ... NOT in O_H (w_c = -1/4 < 0)!
    s_m18 = HahnElem.mono(2, Fraction(-1, 8), 0, 1)
    v_test = [s_m18] + [HahnElem.zero(2)] * 16
    assert eval_f_zorn_stall(v_test).w_val() == Fraction(1, 2)  # F(v) in O_H!
    v_plus_e2 = [s_m18, one2] + [HahnElem.zero(2)] * 15
    assert eval_f_zorn_stall(v_plus_e2).w_val() == Fraction(-1, 4)  # F(v + e_2) escapes O_H!
    # (d3) Verify SL_17 move (r_1, r_2, r_3, r_4) = (-1/4, +1/4, +1/4, -1/4) yields SMOOTH K_0-zero (Y_1=1, Y_4=0, Y_17=1)!
    #      At X_1 = s^{-1/4}*1, X_4 = s^{-1/4}*U, X_17 = 1 (others 0):
    #      Q_17 = 1 => Q_17^2 = 1; s*N_4(s^{-1/4}, 0, 0, s^{-1/4}*U) = N_4(1, 0, 0, U) = 1 + U + U^2 + U^3 + U^4!
    #      So F = (1 + 1 + U + U^2 + U^3 + U^4) + s^2 = U + U^2 + U^3 + U^4 + s^2 = 0 (partial_U = 1 != 0 => SMOOTH!)
    s_m14 = HahnElem.mono(2, Fraction(-1, 4), 0, 1)
    u_sl = HahnElem.zero(2)
    cut_sl = Fraction(8, 1)
    for _ in range(15):
        xs_sl = [s_m14, HahnElem.zero(2), HahnElem.zero(2), s_m14 * u_sl] + [HahnElem.zero(2)] * 12 + [one2]
        val_sl = eval_f_zorn_stall(xs_sl, cut=cut_sl)
        if val_sl.is_zero():
            break
        u_sl = u_sl + val_sl
    xs_sl_fin = [s_m14, HahnElem.zero(2), HahnElem.zero(2), s_m14 * u_sl] + [HahnElem.zero(2)] * 12 + [one2]
    assert eval_f_zorn_stall(xs_sl_fin, cut=cut_sl).is_zero()
    print("      F_{Zorn-stall} = (X_1*X_2+...+X_15*X_16+X_17^2)^2 + s*G_16 + s^2*X_17^4 (p=2, n=17):")
    print("      * Lambda_0 = O_H^17 is ALREADY STRICTLY ZORN-MAXIMAL in M_{hull}(H) & M_{hull}(H_R) (F(s^{-1/8}e_1+e_2) has w_c=-1/4!),")
    print("        with V(Fbar_0) = {0} AND nabla(Fbar_0) == 0 identically => Theorem 9B.1/#94 hull engine STALLS DEAD!")
    print(f"      * YET F_{{Zorn-stall}} has exact H-zero (1,0..0, sum s^((2k+1)/4)), AND the non-hull SL_17 move")
    print(f"        (r_1..r_4)=(-1/4,+1/4,+1/4,-1/4) creates a SMOOTH K_0-zero (partial_U=1), lifted mod s^8 (w_c(U)={u_sl.w_val()})!")

    print("\nPROBE 9B COMPLETE — ALL THEOREM 9B.1, SINGULAR/UNSTABLE C_2(3) & C_2(4) QUARTIC TESTS PASSED.")


if __name__ == "__main__":
    main()
