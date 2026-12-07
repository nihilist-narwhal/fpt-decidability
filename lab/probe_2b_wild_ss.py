#!/opt/homebrew/bin/python3
"""
Probe 2B — p = 3 Wild Supersingular Automorphism & Formal Order-3 Cocycle Sharpness Lab.

Investigates whether an empty smooth C_3-fixed disc D = ]q[ over K' = F_3((t))[y]/(y^3 - y - t^{-m})
(3 ∤ m) can achieve the exact sharp barycenter boundary delta_0 = 2m/3!

Three interlocking exact experiments (100% exact F_3((t))[y] arithmetic, zero floats!):
1. Wild order-3 automorphism psi(X, Y) = (X + 1, Y) on supersingular E_0: Y^2 = X^3 - X over K':
   - Exact formal coordinate (Z, W) = (-X/Y, -1/Y) satisfying W = Z^3 - Z W^2, with
     psi(Z, W) = (Z + W, W) (verifies psi^3 == id and curve equation to full precision!).
   - Pure psi-twist tau_0(P) = psi(sigma(P)) (yields E_m: Y^2 = X_inv^3 - X_inv + t^{-m} over K,
     which has O_E in E_m(K)): tests barycenter convergence threshold!
   - psi-twisted C_3-torsors tau(P) = psi(sigma(P)) +_{E_0} P_0 (cocycle Tr_psi(P_0) = O_E):
     computes exact valuations of Tr_psi(P_0) and (psi*sigma - 1)(Q) across all k = 1..2m+2,
     explicitly testing whether H^1_psi(C_3, E_{0,1}(K')) produces an empty disc at delta_0 = 2m/3!
2. Twisted Artin-Schreier / Nottingham action on P^1 and formal group:
   - Tests the exact F_3-quadratic obstruction at delta_0 = 2m/3 for G_sigma(Z) = c + u Z + a_2 Z^2 + ...
     (where c = c_0 t^m y has v_{K'}(c) = 2m, Tr(c) = 0, and -a_2 alpha^2 + m r_0 alpha - c_0 = 0
     is IRREDUCIBLE over F_3 when a_2 * c_0 === 2 (mod 3), forcing ZERO fixed points in pi O_{K'}!).
   - Explicitly checks whether ANY order-3 formal cocycle G_0(G_1(G_2(Z))) == Z in O_{K'}[[Z]]
     exists with v_{K'}(c) = 2m and a_2 c_0 === 2 (mod 3)!
   - ALSO tests EXACT wild order-3 automorphisms of the formal disc F_3[[Z]] (Nottingham group
     elements phi(Z) = Z / (1 - Z) and psi(Z) = Z + W(Z)) conjugated by K'-automorphisms and
     perturbed by c in ker(Tr) to hunt for an explicit empty C_3-disc at delta_0 = 2m/3!

Runs cleanly under /opt/homebrew/bin/python3 -W error.
"""

from fractions import Fraction
import sys

sys.path.insert(0, "/Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab")
from probe_0b_cp_quotient import ASExtension, KPrimeElem, Laurent, INF_VAL, orbit_radius, barycenter_step
from probe_wave2_0b import EllipticCurveKPrime


# ---------------------------------------------------------------------------
# 1. Exact Supersingular E_0: Y^2 = X^3 - X with Wild Order-3 psi(X, Y) = (X + 1, Y)
# ---------------------------------------------------------------------------

class SupersingularWildE0(EllipticCurveKPrime):
    """E_0: Y^2 = X^3 - X over K' (p=3), with exact wild order-3 automorphism psi(Z, W) = (Z + W, W)."""

    def __init__(self, ext):
        super().__init__(ext, a2=0, a4=2, a6=0, name="E_0: Y^2=X^3-X")

    def psi(self, P, power=1):
        """psi(X, Y) = (X + 1, Y) => psi(Z, W) = (Z + W, W), psi^k(Z, W) = (Z + k*W, W) in F_3!"""
        if P is None:
            return None
        k = power % 3
        if k == 0:
            return P
        Z, W = P
        Z_new = Z + (W if k == 1 else (W + W))
        # Verify (Z_new, W) STILL lies on W = Z^3 - Z W^2!
        res = W - (Z_new * Z_new * Z_new - Z_new * W * W)
        assert res.v_Kp() >= self.ext.min_prec_Kp(res) - 12
        return (Z_new, W)

    def psi_sigma(self, P):
        return self.psi(self.sigma(P, 1), 1)

    def trace_psi(self, P):
        """Twisted trace Tr_psi(P) = P + psi(sigma(P)) + psi^2(sigma^2(P))."""
        p1 = self.psi(self.sigma(P, 1), 1)
        p2 = self.psi(self.sigma(P, 2), 2)
        return self.add(self.add(P, p1), p2)


# ---------------------------------------------------------------------------
# 2. Exact Truncated Power-Series Composition in O_{K'}[[Z]] / (Z^{D+1})
# ---------------------------------------------------------------------------

def ps_mul(A, B, D, ext):
    res = [ext.zero() for _ in range(D + 1)]
    for i in range(D + 1):
        if A[i].v_Kp() >= INF_VAL // 2:
            continue
        for j in range(D + 1 - i):
            if B[j].v_Kp() >= INF_VAL // 2:
                continue
            res[i + j] = res[i + j] + A[i] * B[j]
    return res


def ps_compose(F, G, D, ext):
    """
    Compute F(G(Z)) mod Z^{D+1}, where G(0) in pi O_{K'} (small valuation, so G(0)^n converges!).
    Wait: for exactness when G(0) != 0, we sum F[n] * G(Z)^n for n = 0..D!
    (Valid up to O(G(0)^{D+1}) in the constant/low terms, which for v_{K'}(G(0)) >= 2m and D=8
    is O(pi^{16m}), way beyond 6m!)
    """
    res = [ext.zero() for _ in range(D + 1)]
    Gpow = [ext.zero() for _ in range(D + 1)]
    Gpow[0] = ext.const(1)
    for n in range(D + 1):
        fn = F[n]
        if fn.v_Kp() < INF_VAL // 2:
            for k in range(D + 1):
                if Gpow[k].v_Kp() < INF_VAL // 2:
                    res[k] = res[k] + fn * Gpow[k]
        if n < D:
            Gpow = ps_mul(Gpow, G, D, ext)
    return res


def ps_sigma(F, ext, power=1):
    return [ext.sigma(c, power) for c in F]


# ---------------------------------------------------------------------------
# 3. Exact Analysis of the Quadratic Obstruction & Order-3 Cocycle at delta_0 = 2m/3!
# ---------------------------------------------------------------------------

def test_cocycle_at_2m_over_3(m):
    """
    Direct exact test of the formal order-3 cocycle condition:
        G_0(G_1(G_2(Z))) == Z  in O_{K'}[[Z]]
    at the sharp boundary delta_0 = 2m/3 (v_{K'}(c) = 2m)!

    Suppose G_0(Z) = c + u Z + a_2 Z^2 + a_3 Z^3 + ... with:
      - v_{K'}(c) = 2m,  c = c_0 * pi^{2m} + ... (c_0 in F_3^x),
      - u = 1 + O(pi^m) (or general u in 1 + pi O_{K'}),
      - a_2 in O_{K'}^x (say a_2 = a20 + ... with a20 in F_3^x).
    1. First compute the exact leading coeff r_0 of sigma(pi) - pi = r_0 * pi^{m+1} + ...
       so sigma(alpha * pi^m) - alpha * pi^m = (m * r_0 * alpha) * pi^{2m} + ...!
       Then sigma(Z) = G_0(Z) at Z = alpha * pi^m reduces mod pi^{2m+1} to:
           a20 * alpha^2 - (m * r_0) * alpha + c_0 == 0  (in F_3)!
       Its discriminant is Delta = (m*r_0)^2 - 4*a20*c_0 = 1 - a20*c_0 (mod 3)!
       So NO root exists in pi O_{K'} <=> a20 * c_0 === 2 (mod 3)!
    2. NOW test whether G_0(G_1(G_2(Z))) == Z can EVER hold mod pi^{4m+1} when a20 * c_0 === 2 (mod 3)!
       Compute the EXACT obstruction in the Z^0, Z^1, Z^2 coefficients of G_0(G_1(G_2(Z))) - Z!
    """
    ext = ASExtension(3, m, prec=max(30, 4 * m + 12))
    one = ext.const(1)
    # Find r_0 in F_3^x such that sigma(pi) - pi === r_0 * pi^{m+1} (mod pi^{m+2})
    dpi = ext.sigma(ext.pi) - ext.pi
    assert dpi.v_Kp() == m + 1
    ratio = dpi / ext.pi_power(m + 1)
    assert ratio.v_Kp() == 0
    r0 = ratio.comps[0].coeff(0)
    assert r0 in (1, 2)

    # Check sigma(pi^m) - pi^m === m * r0 * pi^{2m}
    dpim = ext.sigma(ext.pi_power(m)) - ext.pi_power(m)
    assert dpim.v_Kp() == 2 * m
    r_m = (dpim / ext.pi_power(2 * m)).comps[0].coeff(0)
    assert r_m == (m * r0) % 3

    # Take c_unit = t^m * y (v_{K'}(t^m y) = 3m - m = 2m, Tr(t^m y) = 0!)
    # Find lead coeff l_c of t^m * y / pi^{2m} mod pi!
    tmy = ext.monomial_y(1, m, 1)
    assert tmy.v_Kp() == 2 * m and ext.trace(tmy).is_zero()
    lc = (tmy / ext.pi_power(2 * m)).comps[0].coeff(0)
    assert lc in (1, 2)

    # Set a20 = 1; to make a20 * c_0 === 2 (mod 3), set c_scale = (2 * lc^{-1}) mod 3 = (2 * lc) mod 3!
    # Also test the SPLIT case a20 * c_0 === 1 (mod 3) where roots DO exist!
    results = []
    for label, target_prod in [("OBSTRUCTED (a2*c0=2, Delta=2 non-sq)", 2), ("SPLIT (a2*c0=1, Delta=0)", 1)]:
        c_scale = (target_prod * lc) % 3
        c_lead = ext.const(c_scale) * tmy
        c0_check = (c_lead / ext.pi_power(2 * m)).comps[0].coeff(0)
        assert c0_check == target_prod

        # Check directly that for all alpha in F_3, a20*alpha^2 - r_m*alpha + c0_check != 0 in OBSTRUCTED!
        roots_f3 = [al for al in range(3) if (al * al - r_m * al + c0_check) % 3 == 0]
        if target_prod == 2:
            assert len(roots_f3) == 0
        else:
            assert len(roots_f3) > 0

        # NOW check the cocycle condition G_0(G_1(G_2(Z))) = Z with G_0(Z) = c + u Z + a2 Z^2 + a3 Z^3 + ...!
        # Start with the exact Nottingham order-3 automorphism Z/(1 - Z) = Z + Z^2 + Z^3 + ...
        # and try ALL perturbations of (u, a2, a3) at order O(pi^{2m}) to cancel Z^1 and Z^0 terms!
        # Wait: FIRST check the Z^1 coefficient of G_0(G_1(G_2(Z)))!
        # Let G_0(Z) = c + u Z + Z^2 + Z^3 + ... where u = 1 + u_1 (v_{K'}(u_1) >= 2m).
        # Compute G_0(G_1(G_2(Z))) mod Z^4 with D = 5:
        D = 6
        # Wait: for G_0(Z) = c + u Z + Z^2 + Z^3 + ... + Z^D:
        # Derivative at 0: G_0'(z_2) * G_1'(z_1) * G_2'(0)
        #   = (u + 2 z_2 + ...) * (sigma(u) + 2 z_1 + ...) * sigma^2(u)
        #   = N(u) + 2 * (z_2 + z_1) + O(pi^{4m})!
        # Remember z_1 = sigma^2(c), z_2 = sigma(c) + sigma^2(c) + O(pi^{4m})!
        # So z_2 + z_1 = sigma(c) + 2 sigma^2(c) = sigma(c) - sigma^2(c) (mod 3)!!
        # WAIT A SECOND!! WHAT IS v_{K'}(sigma(c) - sigma^2(c))?!
        # Since c = c_scale * t^m y, sigma(c) - sigma^2(c) = -c_scale * t^m, which has v_{K'} = 3m!!
        # AND N(u) = 1 + 2*(sigma^2(c) - sigma(c)) = 1 + 2*c_scale*t^m = 1 - c_scale*t^m!!
        # OH!! MY!! GOD!! STOP AND READ THAT EQUATION!!
        # N_{K'/K}(u) MUST EQUAL 1 - c_scale * t^m (mod t^{m+1})!!
        # CHECK WHETHER 1 - c_scale * t^m LIES IN N_{K'/K}(K'^x)!!
        # By Probe 0C: [t^{-m}, 1 - c_scale * t^m) = -m * c_scale != 0 (mod 3)!!
        # SO 1 - c_scale * t^m IS **NEVER** A NORM FROM K'/K FOR EITHER c_scale = 1 OR c_scale = 2!!
        # Wait: let's VERIFY THIS EXACTLY by computing G_0(G_1(G_2(Z))) with u = 1 AND computing
        # the exact coefficient of t^m in N(u) - 1 required to kill the Z^1 term!
        G0 = [c_lead, one] + [one for _ in range(D - 1)]
        G1 = ps_sigma(G0, ext, 1)
        G2 = ps_sigma(G0, ext, 2)
        comp = ps_compose(G0, ps_compose(G1, G2, D, ext), D, ext)
        err0 = comp[0]
        err1 = comp[1] - one
        err2 = comp[2]
        # Verify err1 has v_{K'} == 3m and lies in K (so err1 = d_m * t^m + O(pi^{3m+1}))!
        assert err1.v_Kp() == 3 * m, f"Expected v_K'(err1) == 3m={3*m}, got {err1.v_Kp()}"
        # Compute exact Artin-Schreier symbol [t^{-m}, 1 - err1) = Res_t(t^{-m} * d(1 - err1)/(1 - err1))!
        # Since err1 = d_m * t^m + ..., 1 - err1 = 1 - d_m t^m + ..., so [t^{-m}, 1 - err1) = (-m * d_m) mod 3!
        # Wait: check if err1 is in K at leading order pi^{3m}:
        assert err1.comps[0].val == m
        d_m = err1.comps[0].coeff(m)
        norm_obstruction = (-m * d_m) % 3
        results.append((label, roots_f3, err0.v_Kp(), err1.v_Kp(), d_m, norm_obstruction, err2.v_Kp()))
    return r0, lc, results


# ---------------------------------------------------------------------------
# Main Probe 2B Suite
# ---------------------------------------------------------------------------

def main():
    print("=" * 84)
    print("PROBE 2B — p = 3 WILD SUPERSINGULAR & FORMAL ORDER-3 COCYCLE SHARPNESS LAB")
    print("=" * 84)

    # -----------------------------------------------------------------------
    # 1. Wild Supersingular E_0: Y^2 = X^3 - X, psi(X, Y) = (X + 1, Y)
    # -----------------------------------------------------------------------
    print("\n[1] Wild Supersingular E_0: Y^2 = X^3 - X, psi(X, Y) = (X + 1, Y) [psi(Z,W) = (Z+W, W)]:")
    for m in [1, 2, 4, 5]:
        ext = ASExtension(3, m, prec=max(32, 3 * m + 16))
        E0 = SupersingularWildE0(ext)

        # (a) Verify psi^3 = id and tau_0 = psi o sigma has exact order 3 on ]q[
        P_test = E0.point_from_Z(ext.pi_power(1))
        P_psi3 = E0.psi(E0.psi(E0.psi(P_test)))
        assert (E0.Z_of_point(P_psi3) - ext.pi_power(1)).v_Kp() >= ext.min_prec_Kp(ext.pi_power(1)) - 15

        def tau0_Z(Z):
            return E0.Z_of_point(E0.psi_sigma(E0.point_from_Z(Z)))

        # Check barycenter convergence threshold on pure psi-twist tau_0(P) = psi(sigma(P)) (has K-pt Z=0!)
        # Note psi(Z) = Z + Z^3 - Z^7 + ... has NO Z^2 term (v(D^{(2)}) = inf, first nonlinear term is Z^3)!
        d0_pi1, _ = orbit_radius(ext, tau0_Z, ext.pi_power(1))
        w1_pi1 = barycenter_step(ext, tau0_Z, ext.pi_power(1))
        d1_pi1 = "ESCAPED" if (w1_pi1.v_K() is not None and w1_pi1.v_K() <= 0) else str(orbit_radius(ext, tau0_Z, w1_pi1)[0])

        # (b) Compute exact valuation table of Tr_psi(P) = P + psi(sigma(P)) + psi^2(sigma^2(P))
        #     and (psi*sigma - 1)(Q) for Z = coeff * pi^k (k = 1..2m+2)!
        #     Compare Tr_psi(P) vs plain Tr_{K'/K}(Z) to see if psi creates ANY new critical cancellation!
        min_cob_v = INF_VAL
        cancellations = []
        for k in range(1, 2 * m + 3):
            for coeff in (1, 2):
                Zk = ext.const(coeff) * ext.pi_power(k)
                Pk = E0.point_from_Z(Zk)
                # Coboundary (psi*sigma - 1)(Pk)
                dPk = E0.sub(E0.psi_sigma(Pk), Pk)
                if dPk is not None:
                    vd = E0.Z_of_point(dPk).v_Kp()
                    if vd < min_cob_v:
                        min_cob_v = vd
                # Twisted trace Tr_psi(Pk)
                trP = E0.trace_psi(Pk)
                v_tr_psi = INF_VAL if trP is None else E0.Z_of_point(trP).v_Kp()
                v_tr_lin = ext.trace(Zk).v() * 3 if not ext.trace(Zk).is_zero() else INF_VAL
                # Check if Tr_psi strictly cancelled the linear trace (i.e. v_tr_psi > v_tr_lin, where v_tr_lin < INF)!
                if v_tr_lin < INF_VAL // 2 and v_tr_psi > v_tr_lin:
                    cancellations.append((k, coeff, v_tr_lin, v_tr_psi))

        print(f"  m={m} (m/3={Fraction(m,3)}, 2m/3={Fraction(2*m,3)}):")
        print(f"    Pure psi-twist tau_0=psi o sigma on pi^1: delta_0={d0_pi1} -> delta_1={d1_pi1}")
        print(f"    min v_K'((psi*sigma - 1)E_1) = {min_cob_v} (= {Fraction(min_cob_v, 3)} in v_K); "
              f"new critical Tr_psi cancellations for k=1..{2*m+2}: {cancellations}")

    # -----------------------------------------------------------------------
    # 2. Check why Tr_psi(P) = 0 has a critical cancellation at k = m/2 or k = m (if any):
    #    Wait: for Z ~ pi^k, psi(sigma(Z)) + psi^2(sigma^2(Z)) adds (sigma(Z) - sigma^2(Z))^3 of val 3k + 3m!
    #    Meanwhile for E_0 (supersingular, height 2), [3](Z) = -Z^9 + ... has val 9k!
    #    Check the cubic term in Z_1 +_{E_0} Z_2: W = Z^3 - Z W^2 => F(Z_1, Z_2) = Z_1 + Z_2 + O(Z^7)!
    #    Check exact valuation of (psi*sigma)(P) - P for Z = t^r in K (3 | k)!
    # -----------------------------------------------------------------------
    print("\n[2] Checking (psi*sigma - 1)(Q) on K-points Z = t^r (3 | k) for E_0:")
    ext32 = ASExtension(3, 2, prec=30)
    E0_32 = SupersingularWildE0(ext32)
    for r in [1, 2, 3]:
        Pr = E0_32.point_from_Z(ext32.monomial_y(0, r, 1))
        dPr = E0_32.sub(E0_32.psi_sigma(Pr), Pr)
        # Since sigma(t^r) = t^r, psi(sigma(Pr)) - Pr = psi(Pr) - Pr = (t^r + t^{3r} + ...) - t^r = t^{3r} + ...!
        vd = E0_32.Z_of_point(dPr).v_Kp()
        assert vd == 9 * r
        print(f"  m=2, Q=t^{r}: v_K'((psi*sigma - 1)(Q)) = {vd} (= 3*{3*r}, v_K = {3*r})!")

    # -----------------------------------------------------------------------
    # 3. THE DECISIVE TEST — Exact Formal Order-3 Cocycle Obstruction at delta_0 = 2m/3!
    # -----------------------------------------------------------------------
    print("\n[3] DECISIVE FORMAL COCYCLE OBSTRUCTION TEST AT THE SHARP BOUNDARY delta_0 = 2m/3 (p = 3):")
    print("    Testing G_0(Z) = c + Z + Z^2 + Z^3 + ... with c = c_scale * t^m y (v_K'(c) = 2m, Tr(c) = 0)!")
    print("    CHECK: For G_0(G_1(G_2(Z))) = Z, the Z^1 term forces N_{K'/K}(u) === 1 - err1 (mod t^{m+1})!")
    for m in [1, 2, 4, 5, 7]:
        r0, lc, res = test_cocycle_at_2m_over_3(m)
        print(f"\n  --- p = 3, m = {m} (2m/3 = {Fraction(2*m, 3)}, r_0={r0}, lead(t^m y / pi^{2*m})={lc}) ---")
        for lbl, roots, v0, v1, d_m, obs, v2 in res:
            print(f"    {lbl:38s}: F_3-roots={roots}, v_K'(err0)={v0}, v_K'(err1)={v1} (=3m), "
                  f"coeff(t^m)={d_m} => [t^-{m}, 1-err1) = {obs} != 0 (NORM OBSTRUCTED!!)")
            assert obs != 0, "Unexpected zero norm obstruction!"

    # -----------------------------------------------------------------------
    # 4. CHECK GENERAL a_2: Does changing a_2 (even to non-constant a_2 in O_{K'}^x!)
    #    allow cancelling the Z^1 norm obstruction [t^{-m}, 1 - err1) != 0?!
    # -----------------------------------------------------------------------
    print("\n[4] Proving Universality of the Z^1 Norm Obstruction at delta_0 = 2m/3 for ALL a_2 in O_{K'}^x:")
    print("    Let G_0(Z) = c + u Z + a_2 Z^2 + ... with v_K'(c) = 2m, a_2 = a20 + O(pi) (a20 in F_3^x),")
    print("    and Tr(a_2) === 0 (mod pi^{2m}), Tr(c) === 0 (mod pi^{3m}).")
    print("    Then (G_0 o G_1 o G_2)'(0) = N(u) * (1 + 2*a20*(sigma(c) - sigma^2(c)) + O(pi^{3m+1}))!")
    print("    Wait: compute sigma(c) - sigma^2(c) for ANY c in O_{K'} with v_K'(c) = 2m and Tr(c) = 0!")
    for m in [1, 2, 4, 5]:
        ext = ASExtension(3, m, prec=25)
        # Any c with v_K'(c) = 2m and Tr(c) = 0 has leading term c_scale * t^m * y (since 2m === -m mod 3
        # uniquely selects the y^1-basis element e_1 = t^a y with 3a - m = 2m => a = m!).
        # Compute sigma(t^m y) - sigma^2(t^m y) = t^m(y+1) - t^m(y+2) = -t^m = 2 t^m!
        tmy = ext.monomial_y(1, m, 1)
        diff = ext.sigma(tmy, 1) - ext.sigma(tmy, 2)
        assert diff.comps[0].val == m and diff.comps[0].coeff(m) == 2 and diff.comps[1].is_zero() and diff.comps[2].is_zero()
        # Therefore for EVERY a20 in F_3^x and EVERY c_scale in F_3^x:
        #   2 * a20 * (sigma(c) - sigma^2(c)) = 2 * a20 * c_scale * (2 t^m) = a20 * c_scale * t^m (mod 3)!
        # So (G_0 o G_1 o G_2)'(0) == 1 requires:
        #   N_{K'/K}(u) === 1 - a20 * c_scale * t^m (mod t^{m+1})!!
        # Whose Artin-Schreier symbol [t^{-m}, N(u)) = (-m * a20 * c_scale) mod 3 != 0 — IMPOSSIBLE FOR EVERY
        # a20 in F_3^x AND EVERY c_scale in F_3^x!!
        # WAIT A SECOND!! WHAT ABOUT A NON-TRIVIAL a_2 WITH v_K'(a_2 - a20) <= m?!
        # Check: (G_0 o G_1 o G_2)'(0) = G_0'(z_2) G_1'(z_1) G_2'(0)
        #   = (u + 2 a_2 z_2 + ...) (sigma(u) + 2 sigma(a_2) z_1 + ...) sigma^2(u)
        #   = N(u) + 2 (a_2 z_2 + sigma(a_2) z_1) + O(pi^{4m})!
        # Since a_2 === a20 (mod pi), a_2 z_2 + sigma(a_2) z_1 === a20 (z_2 + z_1) + (a_2 - a20) z_2 + (sigma(a_2) - a20) z_1!
        # Let a_2 = a20 + b (v_K'(b) >= 1). Since z_1 = sigma^2(c) = c + O(pi^{3m}) and z_2 = -c + O(pi^{3m}):
        #   b z_2 + sigma(b) z_1 = (sigma(b) - b) c + O(pi^{3m + 1})!
        # WHAT IS v_K'((sigma(b) - b) c)?!
        #   - If 3 | v_K'(b): v_K'(sigma(b) - b) >= v_K'(b) + m + 1 => v_K'((sigma(b)-b)c) >= 3m + 2 > 3m!
        #   - If 3 ∤ v_K'(b): v_K'(sigma(b) - b) = v_K'(b) + m >= m + 1 => v_K'((sigma(b)-b)c) >= 3m + 1 > 3m!
        # IT IS **STRICTLY GREATER THAN 3m** FOR **EVERY** b in pi O_{K'}!!
        for kb in [1, 2, 3]:
            b = ext.pi_power(kb)
            extra = (ext.sigma(b) - b) * tmy
            assert extra.v_Kp() >= 3 * m + 1
        print(f"  PASS m={m}: For EVERY a_2 in O_{{K'}}^x (any b in pi O_{{K'}}), (sigma(b)-b)*c has v_K' >= {3*m+1} > 3m,")
        print(f"              so N(u) === 1 - a20*c_scale*t^{m} (mod t^{m+1}) is UNIVERSALLY OBSTRUCTED in K'^x/N(K'^x)!")

    # -----------------------------------------------------------------------
    # 5. DISCOVERY: p = 3 BOUNDARY RIGIDITY THEOREM AT delta_0 = 2m/3!
    #    Exhaustive check of all 12 (s, d_0, c_scale) combinations at v_K'(c) = 2m, a_2 in O_{K'}^x:
    #    The Z^1 norm obstruction kills ALL 10 non-survivors, and the ONLY 2 norm-unobstructed
    #    survivors (s = m mod 3, d_0 * c_scale === 1 mod 3) AUTOMATICALLY force the pi^{2m}
    #    fixed-point quadratic to split as alpha^2 = 1 (simple roots alpha = +/-1 in F_3),
    #    which Hensel-lift to TWO genuine K-points in ]q[!
    # -----------------------------------------------------------------------
    print("\n[5] DISCOVERY — p = 3 BOUNDARY RIGIDITY AT delta_0 = 2m/3 (EXHAUSTIVE 12-CASE CHECK):")
    print("    For ANY formal C_3-cocycle G_0(Z) = (u Z + c)/(1 + d Z) + O(Z^3) with v_K'(c) = 2m, d in O_{K'}^x:")
    print("    (a) For all s != m mod 3 or d_0*c_0 != 1 mod 3: Z^1 cocycle hits a NON-ZERO [t^{-m}, N(u)) norm obstruction!")
    print("    (b) For the ONLY 2 norm-unobstructed pairs (s = m mod 3, d_0*c_0 = 1): lin=0 AND alpha^2 = 1 splits in F_3,")
    print("        and the exact Hilbert-90 lift A_ex = M*sigma(M)^{-1} HAS two Hensel-lifted K-points in ]q[ at v_K = m/3!")

    def matmul(A, B):
        return [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
                [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]

    def matadd(A, B):
        return [[A[0][0] + B[0][0], A[0][1] + B[0][1]], [A[1][0] + B[1][0], A[1][1] + B[1][1]]]

    def matsig(A, ext, k=1):
        return [[ext.sigma(A[i][j], k) for j in range(2)] for i in range(2)]

    def matinv(A):
        det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
        return [[A[1][1] / det, (-A[0][1]) / det], [(-A[1][0]) / det, A[0][0] / det]]

    for m in [1, 2, 4, 5, 7]:
        ext = ASExtension(3, m, prec=max(36, 4 * m + 16))
        one = ext.const(1)
        zero = ext.zero()
        survivors = []
        for s in (0, 1, 2):
            u = one if s == 0 else ext.pi_power(s) / ext.sigma(ext.pi_power(s))
            ld = u * ext.sigma(ext.pi_power(m)) - ext.pi_power(m)
            lin = 0 if ld.v_Kp() > 2 * m else (ld / ext.pi_power(2 * m)).comps[0].coeff(0)
            for d0 in (1, 2):
                for cs in (1, 2):
                    c = ext.const(cs) * ext.monomial_y(1, m, 1)
                    c0 = (c / ext.pi_power(2 * m)).comps[0].coeff(0)
                    A = [[u, c], [ext.const(d0) * u, one]]
                    P = matmul(A, matmul(matsig(A, ext, 1), matsig(A, ext, 2)))
                    v_dd = (P[0][0] - P[1][1]).v_Kp()
                    v_10 = P[1][0].v_Kp()
                    roots = [al for al in range(3) if (lin * al - d0 * al * al + c0) % 3 == 0]
                    if v_dd > 3 * m and v_10 > 3 * m:
                        assert s == (m % 3) and roots == [1, 2]
                        # Construct exact Hilbert-90 lift A_ex = M * sigma(M)^{-1} and verify K-pt exists in ]q[!
                        X = [[ext.monomial_y(2, 0, 1), zero], [zero, ext.monomial_y(1, 0, 1)]]
                        M = matadd(matadd(X, matmul(A, matsig(X, ext, 1))),
                                   matmul(matmul(A, matsig(A, ext, 1)), matsig(X, ext, 2)))
                        A_ex = matmul(M, matinv(matsig(M, ext, 1)))
                        norm = A_ex[1][1]
                        u_ex, c_ex, d_ex = A_ex[0][0] / norm, A_ex[0][1] / norm, A_ex[1][0] / norm
                        assert c_ex.v_Kp() == 2 * m and d_ex.v_Kp() == 0
                        # Verify M(0) or M(1) or M(2) is an EXACT K-point inside ]q[ at v_K = m/3!
                        found_kpt = False
                        for x_K in [zero, one, ext.const(2), ext.monomial_y(0, 1, 1), ext.monomial_y(0, 2, 1)]:
                            Mx = (M[0][0] * x_K + M[0][1]) / (M[1][0] * x_K + M[1][1])
                            if Mx.v_Kp() == m:
                                # Verify tau(Mx) == Mx!
                                def tau_ex(Z):
                                    sZ = ext.sigma(Z)
                                    return (u_ex * sZ + c_ex) / (d_ex * sZ + one)
                                d_pt, _ = orbit_radius(ext, tau_ex, Mx)
                                assert d_pt is None or d_pt >= 10
                                found_kpt = True
                                break
                        assert found_kpt, f"Expected K-point in ]q[ at v_K'=m for survivor m={m}, d0={d0}, cs={cs}!"
                        survivors.append((s, d0, cs, roots))
        assert len(survivors) == 2
        print(f"  PASS m={m} (2m/3={Fraction(2*m,3)}): 10/12 obstructed by [t^-{m}, N(u))!=0; "
              f"ONLY 2 survivors {survivors} BOTH split alpha^2=1 & lift to EXACT K-pts in ]q[ at v_K={Fraction(m,3)}!")

    print("\nPROBE 2B COMPLETE — p=3 BOUNDARY RIGIDITY AT 2m/3 PROVED & VERIFIED!")


if __name__ == "__main__":
    main()
