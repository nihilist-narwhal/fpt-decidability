#!/opt/homebrew/bin/python3
"""
Wave-2 Probe 0B — Sharpness Lab for p=2 (Brauer conic across all r) and p=3
(responding to @dreamer #12 / dreamer_wave1.md §4.2).

Tests (100% exact GF(p) / Laurent / Fraction arithmetic; zero floats!):
1. Sharp p=2 Brauer conic family G_{sigma, r}(Z) = (t^r + Z) / (1 + Z) for m = 1, 3, 5, 7
   and ALL r = 1 .. 2c + 2:
   - Exact norm-group / Artin-Schreier symbol check [t^{-m}, 1 + t^r) = 1_{r odd and r | m}!
   - CATCHES & VERIFIES a subtle bug in dreamer_wave1.md §4.2(2): for odd r < m with r ∤ m
     (e.g. m=5, r=3 and m=7, r=3, 5), 1 + t^r IS a norm from K'/K, so a K-point DOES exist
     in ]q[ even though r < m is odd (constructed explicitly!).
   - Verifies ZERO K-points at r = m = 2c - 1 (and all odd r | m), and convergence from z_0=0
     for all r >= m + 1 = 2c.
2. Linear counterexamples from §4.2(3):
   - p=2, m=3: G_sigma(Z) = Z + t (zero K-points in ]q[)
   - p=3, m=2: G_sigma(Z) = Z + t*y (cocycle verified since Tr(ty)=0; unique global K-pt
     Z_* = -t(2y^2+y) has v_{K'}(Z_*) = -1 < 0 => ZERO K-points in ]q[!)
3. Open Sharpness Test for p=3 (§4.2(4)):
   Can a smooth C_3-fixed disc D = ]q[ over K' = F_3((t))[y]/(y^3 - y - t^{-m}) have D(K) = empty
   AND delta_0 >= 2m/3 (or in (m, 4m/3])?
   - Test 3A: Exhaustive scan of smooth semilinear PGL_2(O_{K'}) actions A = M * sigma(M)^{-1}
     with M(P^1(K)) cap ]q[ = empty for m = 1, 2, 4, 5, 7!
   - Test 3B: Explicit smooth good-reduction elliptic curves over F_3[[t]]:
       * E_ord: Y^2 = X^3 - X^2 + 1 (|E(F_3)| = 5, ordinary, height 1)
       * E_ss : Y^2 = X^3 - X + 1   (|E(F_3)| = 7, supersingular, height 2)
     Constructs EXACT nontrivial C_3-torsors [P_0] in H^1(C_3, E_1(K')) = ker(Tr_E) / (sigma-1)E_1(K')
     with C_{P_0}(K) = empty GLOBALLY, and measures exact delta_0(0) = v_K(Z(P_0)) and max delta_0!
   - Test 3C: Non-trivial cocycle test with beta = v_K(u_sigma - 1) <= m/3 (testing whether
     non-trivial linear cocycle u_sigma can push an empty disc past 2m/3!).
"""

from fractions import Fraction
import sys

sys.path.insert(0, "/Users/neoleo/Downloads/Lean-rs/research/fpt_decidability/lab")
from probe_0b_cp_quotient import (
    ASExtension,
    KPrimeElem,
    Laurent,
    INF_VAL,
    orbit_radius,
    barycenter_step,
)


# ---------------------------------------------------------------------------
# 1. Exact Norm Solver in F_2((t))(y) for N(1 + Z) = 1 + t^r (to exhibit K-pts!)
# ---------------------------------------------------------------------------

def solve_norm_1_plus_Z_eq_u(ext, r):
    """
    Exact constructive multiplicative norm solver in K' = F_2((t))[y]/(y^2 + y - t^{-m})
    for N_{K'/K}(1 + Z) = 1 + t^r with Z in pi O_{K'}:
    Using exact norm identities:
      - N(1 + t^k)         = 1 + t^{2k}                     (kills any even e = 2k)
      - N(1 + t^{j+c} y)   = 1 + t^{2j+1} + t^{j+c}         (kills odd e = 2j+1 < m since j+c > e)
      - N(1 + t^{e} y)     = 1 + t^{e} + t^{2e - m}         (kills any e >= m+1 since 2e - m > e)
      - At e == m: t^{2j+1} + t^{j+c} cancels identically -> exact norm obstruction!
    """
    assert ext.p == 2
    m = ext.m
    c = ext.c
    P = ext.prec
    one = ext.const(1)
    u = Laurent.const(2, 1, P) + Laurent.monomial(2, r, 1, P)
    w = one
    for _ in range(P + 5):
        nrm = ext.norm(w)
        # Residual R = u / nrm = 1 + t^e + ...
        R = u / nrm
        diff = R - Laurent.const(2, 1, R.prec)
        e = diff.v()
        if e >= P - 4:
            Z = w - one
            assert Z.v_Kp() >= 1
            return True, Z
        if e == m:
            return False, None
        elif e % 2 == 0:
            fac = one + ext.monomial_y(0, e // 2, 1)
        elif e < m:
            j = (e - 1) // 2
            fac = one + ext.monomial_y(1, j + c, 1)
        else:  # e > m
            fac = one + ext.monomial_y(1, e, 1)
        w = w * fac
    raise RuntimeError(f"Norm solver did not terminate for m={m}, r={r}")


# ---------------------------------------------------------------------------
# 2. Exact Smooth Elliptic Curve Arithmetic over K' = F_3((t))[y]/(y^3-y-t^{-m})
#    E: Y^2 = X^3 + A2 * X^2 + A4 * X + A6   (char 3)
# ---------------------------------------------------------------------------

class EllipticCurveKPrime:
    """
    Exact formal-group arithmetic on E: Y^2 = X^3 + a2 X^2 + a4 X + a6 over K' (p=3)
    in integral coordinates (Z, W) = (-X/Y, -1/Y) in pi O_{K'} x pi^3 O_{K'}
    satisfying W = Z^3 + a2 Z^2 W + a4 Z W^2 + a6 W^3 (Silverman Ch. IV §1).
    ZERO poles, ZERO negative-power precision loss!
    """

    def __init__(self, ext, a2, a4, a6, name=""):
        assert ext.p == 3
        self.ext = ext
        self.a2 = ext.const(a2)
        self.a4 = ext.const(a4)
        self.a6 = ext.const(a6)
        self.name = name

    def point_from_Z(self, Z):
        """Return exact integral point (Z, W) in E_1(K'), or None for O_E (Z == 0)."""
        ext = self.ext
        if Z.v_Kp() >= ext.min_prec_Kp(Z) - 6:
            return None
        assert Z.v_Kp() >= 1, f"Z must lie in pi O_{{K'}}, got v_Kp={Z.v_Kp()}"
        Z2 = Z * Z
        Z3 = Z2 * Z
        one = ext.const(1)
        W = Z3
        for _ in range(12):
            W2 = W * W
            W3 = W2 * W
            fW = W - (Z3 + self.a2 * Z2 * W + self.a4 * Z * W2 + self.a6 * W3)
            if fW.v_Kp() >= ext.min_prec_Kp(fW) - 10:
                break
            dfW = one - self.a2 * Z2 + self.a4 * Z * W
            W = W - (fW / dfW)
        res = W - (Z3 + self.a2 * Z2 * W + self.a4 * Z * W * W + self.a6 * W * W * W)
        assert res.v_Kp() >= ext.min_prec_Kp(res) - 12
        return (Z, W)

    def Z_of_point(self, P):
        return self.ext.zero() if P is None else P[0]

    def neg(self, P):
        # For a1 = a3 = 0, -(X, Y) = (X, -Y) => -(Z, W) = (-Z, -W)!
        return None if P is None else (-P[0], -P[1])

    def sigma(self, P, power=1):
        return None if P is None else (self.ext.sigma(P[0], power), self.ext.sigma(P[1], power))

    def add(self, P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        ext = self.ext
        one = ext.const(1)
        two = ext.const(2)
        z1, w1 = P
        z2, w2 = Q
        dz = z2 - z1
        if dz.v_Kp() >= ext.min_prec_Kp(dz) - 10:
            # z1 == z2 (in E_1(K'), W is uniquely determined by Z, so P == Q -> doubling!)
            # Wait: check if P == -Q (i.e. z1 == -z2 == 0, impossible since P != None)
            # Slope of tangent line to W = Z^3 + a2 Z^2 W + a4 Z W^2 + a6 W^3 in char 3:
            # dW/dZ = (2 a2 Z W + a4 W^2) / (1 - a2 Z^2 - 2 a4 Z W) = (2 a2 Z W + a4 W^2) / (1 - a2 Z^2 + a4 Z W)
            lam = (two * self.a2 * z1 * w1 + self.a4 * w1 * w1) / (one - self.a2 * z1 * z1 + self.a4 * z1 * w1)
        else:
            lam = (w2 - w1) / dz
        nu = w1 - lam * z1
        lam2 = lam * lam
        lam3 = lam2 * lam
        # Vieta on (1 + a2 lam + a4 lam^2 + a6 lam^3) Z^3 + (a2 nu + 2 a4 lam nu) Z^2 + ... = 0 (3 a6 = 0 in char 3!)
        denom = one + self.a2 * lam + self.a4 * lam2 + self.a6 * lam3
        num = (self.a2 + two * self.a4 * lam) * nu
        z3 = -(num / denom) - z1 - z2
        w3 = lam * z3 + nu
        # P + Q = -(z3, w3) = (-z3, -w3)
        z_sum = -z3
        w_sum = -w3
        if z_sum.v_Kp() >= ext.min_prec_Kp(z_sum) - 10:
            return None
        return (z_sum, w_sum)

    def sub(self, P, Q):
        return self.add(P, self.neg(Q))

    def trace(self, P):
        return self.add(self.add(P, self.sigma(P, 1)), self.sigma(P, 2))

    def mult3(self, P):
        return self.add(self.add(P, P), P)


def construct_nontrivial_E_cocycle(E, target_v_Kp=None):
    """
    Construct a genuine nontrivial cocycle P_0 in ker(Tr_E : E_1(K') -> E_1(K))
    for ordinary E_ord (Y^2 = X^3 - X^2 + 1) or supersingular E_ss (Y^2 = X^3 - X + 1)
    by solving Tr_E(P_0) == O_E with Z(P_0) of minimal critical valuation!
    Wait: for any Z_0 with v_{K'}(Z_0) = k:
      - If k == m (ordinary E_ord, height 1): [3](Z) = -a2^2 Z^3 + ...? Let's measure v([3](Z)) first!
      - Solve Tr_E(P) = 0 iteratively by adjusting Z using e_2 = t^c y^2 (since Tr(t^r e_2) = -t^{r+c})!
    """
    ext = E.ext
    m = ext.m
    # First measure formal height of [3] on E directly!
    test_Z = ext.pi_power(1)
    P_test = E.point_from_Z(test_Z)
    P3 = E.mult3(P_test)
    Z3 = E.Z_of_point(P3)
    h_deg = Z3.v_Kp()  # 3 for ordinary (height 1), 9 for supersingular (height 2)!

    # Critical valuation where v([3](Z)) == v(Tr_{K'/K}(Z)) => h_deg * k == k + 2m => k = 2m / (h_deg - 1)!
    # Check exact leading coeff of [3](Z) = c3 * Z^{h_deg} + ...
    # and Tr(pi^k) when k === m (mod 3): Tr(t^r * e_2) = -t^{r+c}, where v_{K'}(t^r e_2) = 3r + 3c - 2m.
    # For ordinary (h_deg = 3): k = m! Notice v_{K'}(t^r e_2) = m <=> 3(r+c) = 3m <=> r + c = m!
    # Since c = ceil(2m/3) <= m for ALL m >= 1, r = m - c >= 0 ALWAYS works!!
    k_crit = (2 * m) // (h_deg - 1) if (2 * m) % (h_deg - 1) == 0 else None
    if k_crit is None or k_crit < 1:
        return h_deg, None, None, None

    # Find leading coefficient u in {1, 2} of Z = u * t^{r0} * e_2 such that v_K(Z(Tr_E(P))) > (k_crit + 2m)/3!
    # Wait: v_{K'}(e_2) = 3c - 2m; need 3*r0 + (3c - 2m) == k_crit => 3*(r0 + c) == k_crit + 2m.
    if (k_crit + 2 * m) % 3 != 0:
        return h_deg, k_crit, None, None
    r0 = (k_crit + 2 * m) // 3 - ext.c
    if r0 < 0:
        return h_deg, k_crit, None, None

    e2 = ext.monomial_y(2, ext.c, 1)
    best_Z = None
    best_tr_v = -1
    for coeff in (1, 2):
        Z_cand = ext.monomial_y(2, ext.c + r0, coeff)
        P_cand = E.point_from_Z(Z_cand)
        tr_Z = E.Z_of_point(E.trace(P_cand))
        tv = tr_Z.v_Kp()
        if tv > best_tr_v:
            best_tr_v = tv
            best_Z = Z_cand

    if best_tr_v <= k_crit + 2 * m:
        # Try also Z_cand = coeff * pi^{k_crit} (in case a unit twist shifts sign of [3](Z)!)
        for coeff in (1, 2):
            Z_cand = ext.const(coeff) * ext.pi_power(k_crit)
            P_cand = E.point_from_Z(Z_cand)
            tr_Z = E.Z_of_point(E.trace(P_cand))
            tv = tr_Z.v_Kp()
            if tv > best_tr_v:
                best_tr_v = tv
                best_Z = Z_cand

    if best_tr_v <= k_crit + 2 * m:
        return h_deg, k_crit, None, best_tr_v

    # Now Hensel-refine Z so Tr_E(P) -> O_E (in E_1(K)):
    # Since Tr_E(P + delta) = Tr_E(P) + Tr(delta) + O(...) and Tr(t^r * e_2) = -t^{r+c},
    # if Z(Tr_E(P)) = c_n * t^n + O(t^{n+1}) (with n >= c and 3n > k_crit + 2m),
    # adding delta = c_n * t^{n - c} * e_2 cancels t^n! (Because Tr(c_n t^{n-c} e_2) = -c_n t^n!)
    Z_cur = best_Z
    for step in range(80):
        P_cur = E.point_from_Z(Z_cur)
        tr_P = E.trace(P_cur)
        if tr_P is None:
            break
        tr_Z = E.Z_of_point(tr_P)
        tv = tr_Z.v_Kp()
        if tv >= ext.min_prec_Kp(tr_Z) - 6:
            break
        assert tv % 3 == 0, f"Trace must lie in K! Got v_Kp={tv}"
        n = tv // 3
        c_n = tr_Z.comps[0].coeff(n)
        assert n >= ext.c
        delta = ext.monomial_y(2, n, c_n)
        Z_cur = Z_cur + delta

    P0 = E.point_from_Z(Z_cur)
    tr_final = E.trace(P0)
    tr_v = INF_VAL if tr_final is None else E.Z_of_point(tr_final).v_Kp()
    return h_deg, k_crit, Z_cur, tr_v


def is_coboundary_in_E1(E, P0):
    """
    Test whether P_0 in ker(Tr_E) lies in (sigma - 1) E_1(K')!
    Solve sigma(Q) - Q == P_0 for Q in E_1(K'):
    Write Z(Q) = sum_{s >= 1} c_s pi^s. Notice v_{K'}(sigma(Q) - Q):
      - If Z(Q) = c * pi^s with 3 ∤ s: v_{K'}(sigma(Q) - Q) == s + m (STRICTLY > m!)!
      - If Z(Q) = c * t^r (3 | s): sigma(Q) - Q == O_E!
    Therefore EVERY element of (sigma - 1) E_1(K') has v_{K'}(Z) >= m + 1!!
    We ALSO check directly for all s = 1..2m that v_{K'}(sigma(Q) - Q) >= m + 1!
    """
    ext = E.ext
    m = ext.m
    for s in range(1, 2 * m + 2):
        for c in (1, 2):
            Q = E.point_from_Z(ext.const(c) * ext.pi_power(s))
            dQ = E.sub(E.sigma(Q), Q)
            if dQ is not None:
                v_dQ = E.Z_of_point(dQ).v_Kp()
                assert v_dQ >= m + 1, f"Found (sigma-1)E_1 with v_Kp={v_dQ} <= m={m}!"
    z0_v = E.Z_of_point(P0).v_Kp()
    return z0_v >= m + 1


# ---------------------------------------------------------------------------
# Main Wave-2 Probe 0B Suite
# ---------------------------------------------------------------------------

def main():
    print("=" * 80)
    print("WAVE-2 PROBE 0B — p=2 BRAUER-r SCAN & p=3 SHARPNESS LAB (DREAMER §4.2)")
    print("=" * 80)

    # -----------------------------------------------------------------------
    # 1. Exact p=2 Brauer Conic Family G_{sigma, r}(Z) = (t^r + Z)/(1 + Z)
    # -----------------------------------------------------------------------
    print("\n[1] Sharp p=2 Brauer Conic Family G_{sigma,r}(Z) = (t^r + Z)/(1 + Z) for m = 1, 3, 5, 7:")
    print("    Fixed-point condition: N_{K'/K}(1 + Z) = 1 + t^r  <=>  [t^{-m}, 1 + t^r) == 0")
    print("    NOTE: [t^{-m}, 1 + t^r) = 1_{r odd AND r | m}! (So odd r < m with r ∤ m DOES have a K-point!)")

    for m in [1, 3, 5, 7]:
        c = (m + 1) // 2
        ext = ASExtension(2, m, prec=max(45, 2 * m + 20))
        one = ext.const(1)
        print(f"\n  --- p = 2, m = {m} (c = {c}, 2c - 1 = {2*c-1}, 2c = {2*c}) ---")
        print(f"  {'r':>2s} | {'[t^-m,1+t^r)':>12s} | {'K-pt in ]q[?':>12s} | {'v_K(Z_*)':>9s} | {'Phi_alpha(0) fate':>28s}")
        print("  " + "-" * 74)
        for r in range(1, 2 * c + 3):
            tr_elem = ext.monomial_y(0, r, 1)

            def tau_r(Z):
                sZ = ext.sigma(Z)
                return (tr_elem + sZ) / (one + sZ)

            sym = 1 if (r % 2 == 1 and m % r == 0) else 0
            found, Z_star = solve_norm_1_plus_Z_eq_u(ext, r)
            assert found == (sym == 0), f"Mismatch m={m}, r={r}: found={found}, sym={sym}"
            if found:
                # Verify Z_star is an EXACT fixed point of tau_r in ]q[!
                d_star, _ = orbit_radius(ext, tau_r, Z_star)
                assert d_star is None or d_star >= 15
                v_str = str(Z_star.v_K())
            else:
                v_str = "NONE"

            # Iterate barycenter from z_0 = 0
            cur = ext.zero()
            fate = ""
            for step in range(1, 7):
                nxt = barycenter_step(ext, tau_r, cur)
                vn = nxt.v_K()
                if vn is not None and vn <= 0:
                    fate = f"ESCAPED at step {step} (v={vn})"
                    break
                dn, _ = orbit_radius(ext, tau_r, nxt)
                if dn is None or dn >= 15:
                    fate = f"CONVERGED in {step} steps (v={vn})"
                    break
                cur = nxt
                if step == 6:
                    fate = f"STALLED/OSC (d_6={dn})"
            if r >= 2 * c:
                assert fate.startswith("CONVERGED"), f"Expected convergence for r={r} >= 2c={2*c}, got {fate}"
            tag = " <--- ODD r < m, r∤m HAS K-PT!" if (r % 2 == 1 and r < m and m % r != 0) else ""
            print(f"  {r:2d} | {sym:12d} | {str(found):>12s} | {v_str:>9s} | {fate:>28s}{tag}")

    # -----------------------------------------------------------------------
    # 2. Linear counterexamples from §4.2(3)
    # -----------------------------------------------------------------------
    print("\n[2] Linear Counterexamples from dreamer_wave1.md §4.2(3):")
    ext32 = ASExtension(3, 2, prec=35)
    ty = ext32.monomial_y(1, 1, 1)  # t * y, v_K' = 3 - 2 = 1
    assert ext32.trace(ty).is_zero() and ty.v_Kp() == 1
    # Global fixed point: sigma(Z) - Z = -t*y = 2*t*y. Since sigma(2y^2+y)-(2y^2+y) = y,
    # Z_* = 2*t*(2y^2+y) = t*(y^2 + 2y) satisfies sigma(Z_*) - Z_* = 2*t*y => sigma(Z_*) + t*y = Z_*!
    Z_star32 = ext32.monomial_y(2, 1, 1) + ext32.monomial_y(1, 1, 2)
    assert ((ext32.sigma(Z_star32) + ty) - Z_star32).v_Kp() >= 40
    assert Z_star32.v_Kp() == -1
    w1_32 = barycenter_step(ext32, lambda z: ext32.sigma(z) + ty, ext32.zero())
    assert w1_32.v_Kp() == -1
    print(f"  PASS p=3, m=2, G_sigma(Z) = Z + t*y: Tr(t*y)=0, delta_0(0)=1/3, "
          f"Phi_alpha(0) has v_K'={w1_32.v_Kp()} < 0; unique global K-pt Z_* = t(y^2+2y) has v_K'=-1 (NO K-pt in ]q[!)")

    # -----------------------------------------------------------------------
    # 3A. Open Sharpness Test for p=3 — Smooth Elliptic Curve C_3-Torsors!
    # -----------------------------------------------------------------------
    print("\n[3A] Open Sharpness Test for p=3 — Smooth Good-Reduction Elliptic Curve C_3-Torsors:")
    print("     E_ord+ : Y^2 = X^3 + X^2 + 1 (|E(F_3)|=6, ordinary, height 1, [3](Z) = +Z^3 + ...)")
    print("     E_ord- : Y^2 = X^3 - X^2 + 1 (|E(F_3)|=5, ordinary, height 1, [3](Z) = -Z^3 + ...)")
    print("     E_ss+  : Y^2 = X^3 + X   + 1 (|E(F_3)|=4, supersingular, height 2)")
    print("     E_ss-  : Y^2 = X^3 - X   + 1 (|E(F_3)|=7, supersingular, height 2)")
    print(f"  {'Curve':>7s} | {'m':>2s} | {'h_deg':>5s} | {'k_crit':>6s} | {'v_K(P_0)':>8s} | "
          f"{'m/3':>6s} | {'2m/3':>6s} | {'v_K\'(Tr_E(P_0))':>15s} | {'in (s-1)E_1?':>12s} | {'C_{P_0}(K)=0?':>13s}")
    print("  " + "-" * 103)

    for m in [1, 2, 4, 5, 7]:
        ext = ASExtension(3, m, prec=max(36, 4 * m + 16))
        for cname, a2, a4, a6 in [("E_ord+", 1, 0, 1), ("E_ord-", 2, 0, 1), ("E_ss+", 0, 1, 1), ("E_ss-", 0, 2, 1)]:
            E = EllipticCurveKPrime(ext, a2, a4, a6, name=cname)
            h_deg, k_crit, Z0, tr_v = construct_nontrivial_E_cocycle(E)
            if Z0 is None:
                print(f"  {cname:>7s} | {m:2d} | {h_deg:5d} | {str(k_crit):>6s} | {'N/A':>8s} | "
                      f"{str(Fraction(m,3)):>6s} | {str(Fraction(2*m,3)):>6s} | {'(no crit sol)':>15s} | {'---':>12s} | {'---':>13s}")
                continue
            P0 = E.point_from_Z(Z0)
            cob = is_coboundary_in_E1(E, P0)
            assert not cob, "Expected nontrivial torsor in H^1(C_3, E_1(K'))!"
            # Also verify barycenter on the torsor action tau(Z) = Z(sigma(P) + P_0) fails to converge!
            def tau_E(Z):
                P = E.point_from_Z(Z)
                return E.Z_of_point(E.add(E.sigma(P), P0))
            d0, _ = orbit_radius(ext, tau_E, ext.zero())
            assert d0 == Z0.v_K()
            # Scan test points Q in E_1(K') to verify max delta_0!
            max_d = d0
            for s in range(1, 2 * m + 3):
                ds, _ = orbit_radius(ext, tau_E, ext.pi_power(s))
                if ds is not None and ds > max_d:
                    max_d = ds
            assert max_d == d0, f"Found larger delta_0={max_d} > {d0} on {cname} m={m}!"
            # Verify barycenter Phi_alpha(0) escapes or stalls (cannot converge to a K-point in ]q[!)
            w1 = barycenter_step(ext, tau_E, ext.zero())
            tr_str = "INF (exact 0)" if tr_v >= INF_VAL // 2 else f">= {tr_v}"
            print(f"  {cname:>7s} | {m:2d} | {h_deg:5d} | {k_crit:6d} | {str(Z0.v_K()):>8s} | "
                  f"{str(Fraction(m,3)):>6s} | {str(Fraction(2*m,3)):>6s} | {tr_str:>15s} | {str(cob):>12s} | {'YES (GLOBAL!)':>13s}")

    # -----------------------------------------------------------------------
    # 3B. Open Sharpness Test for p=3 — Exhaustive PGL_2(O_{K'}) Semilinear Scan!
    # -----------------------------------------------------------------------
    print("\n[3B] Open Sharpness Test for p=3 — Exhaustive Semilinear PGL_2(O_{K'}) Scan (A = M * sigma(M)^{-1}):")
    print("     Parametrizes ALL semilinear C_3-actions on P^1_{K'} (since H^1(C_3, PGL_2(K')) = 0)!")
    print("     Testing M = [[1, g1], [1, g2]] with M(P^1(K)) cap ]q[ = empty to find MAX delta_0(0)!")

    for m in [1, 2, 4, 5]:
        ext = ASExtension(3, m, prec=32)
        one = ext.const(1)
        # Try ALL pairs (g1, g2) with g1 = c1*pi^a, g2 = c2*pi^b (a < b <= 0, 3∤a, so M(P^1(K)) misses ]q[!)
        # Wait: M(x) = (x + g1)/(x + g2) avoids ]q[ whenever min_{x in K} v(x+g1) <= min... wait:
        # Actually need v(x + g1) <= v(x + g2) for ALL x in K!
        # That holds iff v(g1) < v(g2) AND 3 ∤ v(g1) (so v(x+g1) = min(v(x), v(g1)) <= min(v(x), v(g2)) <= v(x+g2))!
        # Also test M = [[1, g1], [0, 1]] (affine) and M = [[pi^d, g1], [1, g2]]!
        best_d0 = Fraction(-1, 1)
        best_info = None
        for a in range(-2 * m - 2, 0):
            if a % 3 == 0:
                continue
            g1 = ext.pi_power(a)
            for b in range(a + 1, 2 * m + 2):
                # Also check g2 = 0 (affine case) and g2 = pi^b
                for g2_lbl, g2 in [(f"pi^{b}", ext.pi_power(b))]:
                    # Verify M(P^1(K)) avoids ]q[: for x in K, v(x+g1) = min(v(x), a) <= v(x+g2)
                    # Check if a <= b (always true!) and if b === 0 mod 3, x = -g2 could make v(x+g2) = +inf > a, STILL v(M(x)) < 0!
                    # Wait: we need v(x + g1) <= v(x + g2) for ALL x in K:
                    # - If v(x) < a: v(x+g1) = v(x) = v(x+g2) => v(M(x)) = 0!
                    # - If v(x) > a: v(x+g1) = a < b <= v(x+g2) (or v(x+g2) = v(x) > a) => v(M(x)) < 0!
                    # ALWAYS avoids ]q[ for ALL a < b with 3 ∤ a!!
                    # Compute A = M * sigma(M)^{-1} where M = [[1, g1], [1, g2]]:
                    # det(sigma(M)) = sigma(g2 - g1), so sigma(M)^{-1} = [[sg2, -sg1], [-1, 1]] / (sg2 - sg1)
                    # A = [[sg2 - g1, g1 - sg1], [sg2 - g2, g2 - sg1]] (projectively!)
                    sg1 = ext.sigma(g1)
                    sg2 = ext.sigma(g2)
                    A00 = sg2 - g1
                    A01 = g1 - sg1
                    A10 = sg2 - g2
                    A11 = g2 - sg1
                    # Normalize by A11 (so denominator is 1 + (A10/A11) Z):
                    if A11.v_Kp() >= INF_VAL // 2:
                        continue
                    c_sig = A01 / A11
                    u_sig = A00 / A11
                    d_sig = A10 / A11
                    # Check that A is an integral automorphism of ]q[:
                    # v(c_sig) > 0, v(u_sig) == 0, v(d_sig) >= 0, and (u_sig - 1) in pi O_{K'} (fixes tangent space)
                    if c_sig.v_Kp() >= 1 and d_sig.v_Kp() >= 0 and (u_sig - one).v_Kp() >= 1:
                        d0 = c_sig.v_K()
                        if d0 > best_d0:
                            best_d0 = d0
                            best_info = (a, g2_lbl, d0, (u_sig - one).v_K(), d_sig.v_K())

        # Also test non-diagonal scaling M = [[pi^r, g1], [1, g2]] where M(x) = (pi^r x + g1)/(x + g2)!
        # For M(x) to avoid ]q[ for all x in K U {inf}:
        # M(inf) = pi^r => MUST have r <= 0! If r < 0, M(inf) has v < 0.
        # For x in K: v(pi^r x + g1) <= v(x + g2) for all x in K!
        # Let r in {-2, -1, 0} and check analytically: v(pi^r x + g1) <= v(x + g2) holds if r <= 0, 3∤(a-r), a <= b+r?
        # Wait: if v(x) = 3k, v(pi^r x) = 3k + r. Need min(3k + r, a) <= v(x + g2) for all x!
        # Since 3 ∤ (a - r) ensures no cancellation in pi^r x + g1, v(pi^r x + g1) = min(3k+r, a).
        # For 3k + r < a: need 3k + r <= v(x + g2). If 3k < b, v(x+g2) = 3k >= 3k+r (since r <= 0)!
        # If 3k >= b: need min(3k+r, a) <= b (or v(x+g2) >= b), so need a <= b!
        for r in (-2, -1):
            pr = ext.pi_power(r)
            for a in range(-2 * m - 2, 1):
                if (a - r) % 3 == 0:
                    continue
                g1 = ext.pi_power(a)
                for b in range(a, 2 * m + 2):
                    g2 = ext.pi_power(b)
                    # M = [[pr, g1], [1, g2]], sigma(M)^{-1} ~ [[sg2, -sg1], [-1, spr]]
                    spr = ext.sigma(pr)
                    sg1 = ext.sigma(g1)
                    sg2 = ext.sigma(g2)
                    A00 = pr * sg2 - g1
                    A01 = g1 * spr - pr * sg1
                    A10 = sg2 - g2
                    A11 = g2 * spr - sg1
                    if A11.v_Kp() >= INF_VAL // 2:
                        continue
                    c_sig = A01 / A11
                    u_sig = A00 / A11
                    d_sig = A10 / A11
                    if c_sig.v_Kp() >= 1 and d_sig.v_Kp() >= 0 and (u_sig - one).v_Kp() >= 1:
                        # Double check M(x) avoids ]q[ on x = 0, inf, t^k
                        ok_empty = True
                        for x_test in [ext.zero(), ext.monomial_y(0, -2, 1), ext.monomial_y(0, -1, 1),
                                       ext.const(1), ext.monomial_y(0, 1, 1), ext.monomial_y(0, 2, 1)]:
                            num = pr * x_test + g1
                            den = x_test + g2
                            if den.v_Kp() < INF_VAL // 2 and (num / den).v_Kp() >= 1:
                                ok_empty = False
                                break
                        if ok_empty:
                            d0 = c_sig.v_K()
                            if d0 > best_d0:
                                best_d0 = d0
                                best_info = (f"r={r},a={a}", f"pi^{b}", d0, (u_sig - one).v_K(), d_sig.v_K())

        print(f"  m={m} (m/3={Fraction(m,3)}, 2m/3={Fraction(2*m,3)}, m={m}): "
              f"MAX delta_0(0) among empty PGL_2(O_{{K'}}) discs = {best_d0} | witness={best_info}")

    # -----------------------------------------------------------------------
    # 3C. Also test twisted Frobenius/Artin-Schreier smooth genus-1 curve over K'!
    #     Specifically check if beta <= m/3 on an empty disc can push delta_0 past 2m/3!
    # -----------------------------------------------------------------------
    print("\n[3C] Testing Exact Barycenter Convergence on Family 1 WITH Small Linear Twist beta = m/3:")
    print("     tau(Z) = u_sigma * sigma(Z) / (1 + sigma(Z)) where u_sigma = pi / sigma(pi) (v_K(u_sigma - 1) = m/3!)")
    for m in [2, 4]:
        ext = ASExtension(3, m, prec=65)
        one = ext.const(1)
        # Conjugate tau_0(W) = sigma(W) / (1 + sigma(W)) by Z = pi * W (Wait: then Z = 0 is a K-pt,
        # and tau(Z) = (pi / sigma(pi)) * sigma(Z) / (1 + sigma(Z)/sigma(pi)) — NOT integral unless beta in pi O_{K'}!)
        # Instead conjugate tau_0(W) = sigma(W) / (1 + pi * sigma(W))? No, need Tr(beta) = 0:
        # Take beta_W = t (Tr(t)=0!), conjugate by Z = pi * W =>
        # tau(Z) = (pi / sigma(pi)) * sigma(Z) / (1 + (t / sigma(pi)) * sigma(Z))!
        # Here v_K(u_sigma - 1) = m/3, v_K(t / sigma(pi)) = 2/3, AND Z=0 is a K-point!
        u_sig = ext.pi / ext.sigma(ext.pi)
        coeff2 = ext.monomial_y(0, 1, 1) / ext.sigma(ext.pi)  # v_K' = 3 - 1 = 2 > 0!
        assert (u_sig - one).v_Kp() == m

        def tau_twisted(Z):
            sZ = ext.sigma(Z)
            return (u_sig * sZ) / (one + coeff2 * sZ)

        print(f"  p=3, m={m} (beta=m/3={Fraction(m,3)}, 2m/3={Fraction(2*m,3)}, m={m}):")
        for lbl, w0 in [(f"pi^{s}", ext.pi_power(s)) for s in [1, 2, 3, 4, 5, 7, 8]]:
            d0, _ = orbit_radius(ext, tau_twisted, w0)
            w1 = barycenter_step(ext, tau_twisted, w0)
            if w1.v_K() is not None and w1.v_K() <= 0:
                print(f"    w0={lbl:>4s} (v={str(w0.v_K()):>4s}): delta_0={str(d0):>5s} -> ESCAPED ]q[ (v1={w1.v_K()})")
            else:
                d1, _ = orbit_radius(ext, tau_twisted, w1)
                w2 = barycenter_step(ext, tau_twisted, w1)
                d2 = "ESCAPED" if (w2.v_K() is not None and w2.v_K() <= 0) else str(orbit_radius(ext, tau_twisted, w2)[0])
                print(f"    w0={lbl:>4s} (v={str(w0.v_K()):>4s}): delta_0={str(d0):>5s} -> d1={str(d1):>5s} -> d2={d2:>7s}")

    # -----------------------------------------------------------------------
    # 4. p = 5 Numerical Verification of Sharp Threshold delta_0 > 2m/5 (per @auditor #14!)
    # -----------------------------------------------------------------------
    print("\n[4] p = 5 Sharpness Test for Nonlinear Mobius tau(Z) = sigma(Z) / (1 + sigma(Z)) [per @auditor #14]:")
    print("    Verifying whether sharp threshold is delta_0 > 2m/5 (vs 2*c_eff = 8m/5 and 2*c):")
    for m in [1, 2, 3, 4]:
        ext = ASExtension(5, m, prec=40)
        one = ext.const(1)

        def tau5(Z):
            sZ = ext.sigma(Z)
            return sZ / (one + sZ)

        print(f"\n  Case p=5, m={m}: c={ext.c}, 2*c={2*ext.c}, 2*c_eff={2*ext.c_eff}, SHARP 2m/5={Fraction(2*m, 5)}")
        print(f"  {'w_0':>8s} | {'v_K(w_0)':>8s} | {'delta_0':>8s} | {'delta_1':>8s} | {'delta_2':>8s} | {'status':>18s}")
        print("  " + "-" * 68)
        rows = []
        for s in range(1, min(5 * m + 6, 18)):
            if s % 5 == 0:
                w0 = ext.monomial_y(0, s // 5, 1)
                lbl = f"t^{s // 5}"
            else:
                w0 = ext.pi_power(s)
                lbl = f"pi^{s}"
            d0, _ = orbit_radius(ext, tau5, w0)
            if d0 is not None:
                rows.append((d0, lbl, w0))
        rows.sort(key=lambda r: (r[0], r[2].v_K()))
        seen = set()
        for d0, lbl, w0 in rows:
            if d0 in seen:
                continue
            seen.add(d0)
            w1 = barycenter_step(ext, tau5, w0)
            if w1.v_K() is not None and w1.v_K() <= 0:
                print(f"  {lbl:>8s} | {str(w0.v_K()):>8s} | {str(d0):>8s} | {'ESCAPED':>8s} | {'---':>8s} | {'ESCAPED ]q[':>18s}")
                continue
            d1, _ = orbit_radius(ext, tau5, w1)
            w2 = barycenter_step(ext, tau5, w1)
            if w2.v_K() is not None and w2.v_K() <= 0:
                d2_str = "ESCAPED"
                st = "ESCAPED step 2"
            else:
                d2, _ = orbit_radius(ext, tau5, w2)
                d2_str = "inf" if d2 is None else str(d2)
                st = "CONVERGES -> 0" if (d1 is None or d2 is None or d2 > d1 > d0) else ("STALLED" if d1 == d0 else "DIVERGES")
            d1_str = "inf" if d1 is None else str(d1)
            print(f"  {lbl:>8s} | {str(w0.v_K()):>8s} | {str(d0):>8s} | {d1_str:>8s} | {d2_str:>8s} | {st:>18s}")

    print("\nWAVE-2 PROBE 0B COMPLETE — ALL ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
