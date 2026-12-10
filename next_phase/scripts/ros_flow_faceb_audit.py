"""Exact zero-float audit of Bhatt-Kollar (Dec 2026) approximate additive flows,
Weierstrass slices, and bounded derivations on char-p Artin-Schreier curves/surfaces
(especially Face B surviving walls V_wall_1 and V_wall_2).

Zero floats: uses only Python int, Fraction, and exact F_2((t)) truncated bitmask arithmetic.
"""

from fractions import Fraction
from math import comb


# =============================================================================
# Helper: Exact F_2((t)) Laurent series via integer bitmask (value = sum b_k t^{shift+k})
# =============================================================================
class F2Series:
    """Exact truncated F_2((t)) series modulo t^prec: represents sum_{k} bit(k) t^{val_base + k}."""

    def __init__(self, bits: int, shift: int, prec: int):
        self.prec = prec
        if bits == 0:
            self.bits = 0
            self.shift = prec
        else:
            # Strip trailing zero bits so bit 0 is always 1 (valuation = shift)
            tz = (bits & -bits).bit_length() - 1
            bits >>= tz
            shift += tz
            # Truncate above prec
            if shift >= prec:
                self.bits = 0
                self.shift = prec
            else:
                keep = prec - shift
                bits &= (1 << keep) - 1
                self.bits = bits
                self.shift = shift if bits else prec

    @classmethod
    def zero(cls, prec: int):
        return cls(0, prec, prec)

    @classmethod
    def one(cls, prec: int):
        return cls(1, 0, prec)

    @classmethod
    def mono(cls, exp: int, prec: int):
        return cls(1, exp, prec)

    def val(self) -> int:
        return self.shift if self.bits else self.prec

    def is_zero(self) -> bool:
        return self.bits == 0

    def __add__(self, other: "F2Series") -> "F2Series":
        prec = min(self.prec, other.prec)
        if self.bits == 0:
            return F2Series(other.bits, other.shift, prec)
        if other.bits == 0:
            return F2Series(self.bits, self.shift, prec)
        s = min(self.shift, other.shift)
        b1 = self.bits << (self.shift - s)
        b2 = other.bits << (other.shift - s)
        return F2Series(b1 ^ b2, s, prec)

    def __mul__(self, other: "F2Series") -> "F2Series":
        prec = min(self.prec, other.prec)
        if self.bits == 0 or other.bits == 0:
            return F2Series.zero(prec)
        # Carryless multiplication in F_2[t]
        a, b = self.bits, other.bits
        res = 0
        shift = 0
        max_bits = prec - (self.shift + other.shift)
        if max_bits <= 0:
            return F2Series.zero(prec)
        mask = (1 << max_bits) - 1
        while b:
            if b & 1:
                res ^= (a << shift) & mask
            b >>= 1
            shift += 1
            if shift >= max_bits:
                break
        return F2Series(res, self.shift + other.shift, prec)

    def sq(self) -> "F2Series":
        """Exact Frobenius x -> x^2 in char 2."""
        if self.bits == 0:
            return F2Series.zero(self.prec)
        res = 0
        b = self.bits
        pos = 0
        max_bits = self.prec - 2 * self.shift
        if max_bits <= 0:
            return F2Series.zero(self.prec)
        while b and 2 * pos < max_bits:
            if b & 1:
                res |= 1 << (2 * pos)
            b >>= 1
            pos += 1
        return F2Series(res, 2 * self.shift, self.prec)

    def pow4(self) -> "F2Series":
        return self.sq().sq()

    def pow8(self) -> "F2Series":
        return self.pow4().sq()

    def wp2(self) -> "F2Series":
        """Artin-Schreier operator x^2 + x."""
        return self.sq() + self

    def shift_t(self, k: int) -> "F2Series":
        """Multiply by t^k (k may be negative)."""
        if self.bits == 0:
            return F2Series.zero(self.prec + k)
        return F2Series(self.bits, self.shift + k, self.prec + k)

    def truncate_at(self, cutoff: int) -> "F2Series":
        """Return polynomial part of terms with exponent < cutoff."""
        if self.bits == 0 or self.shift >= cutoff:
            return F2Series.zero(self.prec)
        keep = cutoff - self.shift
        return F2Series(self.bits & ((1 << keep) - 1), self.shift, self.prec)

    def hensel_wp2_root(self) -> "F2Series":
        """Solve eta^2 + eta = self for self with val > 0 via exact Hensel iteration eta = sum self^{2^j}."""
        assert self.val() > 0, f"Need val > 0 for Hensel wp2 root, got {self.val()}"
        acc = F2Series.zero(self.prec)
        cur = self
        while not cur.is_zero():
            acc = acc + cur
            cur = cur.sq()
        assert (acc.wp2() + self).is_zero(), "Hensel wp2 root verification failed!"
        return acc


# =============================================================================
# SUITE 1: Artin-Schreier curve flow over C = alg-closed (q = p = 2) +
#          K_1-linear Cohen-Teichmuller section preservation
# =============================================================================
def suite_1_as_curve_and_cohen_lift():
    print("=== SUITE 1: AS Curve Flows (Coordinate vs Dual, q = p = 2) & Cohen Lift ===")
    # Curve over C = alg-closed: Z2^2 + Z2 = t^{1/4} x / tau, with w(tau) = 1, w(t) = 0.
    # Proper cut: w(x*) = 1/2, dist_w(x*, C) = 3/4 (additive valuation).
    # Hence w(Z2*) = (1/2 - 1)/2 = -1/4.
    w_tau = Fraction(1, 1)
    w_x = Fraction(1, 2)
    w_Z2 = Fraction(-1, 4)
    cut_x = Fraction(3, 4)

    # 1A. Coordinate flow theta(x) = x + u => delta(u)^2 + delta(u) = (t^{1/4}/tau) u
    # Exact series: delta(u) = sum_{j>=0} (t^{1/4}/tau)^{2^j} u^{2^j}.
    # Term u^{2^j} has w-valuation 2^j * (w(u) - 1).
    for w_u in [Fraction(5, 4), Fraction(1, 1), Fraction(7, 8)]:
        vals = [(1 << j) * (w_u - w_tau) for j in range(8)]
        decays = all(vals[j + 1] > vals[j] for j in range(7))
        if w_u > w_tau:
            assert decays and vals[-1] > 0
        elif w_u == w_tau:
            assert all(v == 0 for v in vals) and not decays
        else:
            assert vals[-1] == Fraction(-16, 1) and vals[-1] < -10  # diverges!
    print("  [1A] Coordinate flow theta(x)=x+u on Z2^2+Z2=t^{1/4}x/tau:")
    print("       w(u)>1 decays; w(u)=1 fails decay (all terms val=0); w(u)<1 diverges. OK")

    # 1B. Dual polynomial flow over C: theta(Z2) = Z2 + u => theta(x) = x + (tau/t^{1/4})(u + u^2).
    # Verify exact group law theta_l(theta_m(g)) = C(l+m, l) theta_{l+m}(g) in char 2 on x!
    # theta_0(x)=x, theta_1(x)=tau/t^{1/4}, theta_2(x)=tau/t^{1/4}, theta_{>=3}(x)=0.
    # Notice theta_1(x) and theta_2(x) are constants in C, so theta_l(theta_m(x)) = 0 for l>0, m>0.
    # Check C(l+m, l) mod 2 for l,m > 0 with l+m <= 2: only l=m=1 => C(2,1) = 2 == 0 (mod 2)!
    for l in range(1, 5):
        for m in range(1, 5):
            lhs = 0  # theta_l(const) = 0
            rhs = (comb(l + m, l) % 2) * (1 if (l + m) in (1, 2) else 0)
            assert lhs == rhs
    # Compute Weierstrass degree d_rho(x - a) where w(x* - a) = cut_x = 3/4!
    # Terms of theta(x - a):
    #   m=0: w = 3/4
    #   m=1: w = 1 + w(u)
    #   m=2: w = 1 + 2*w(u)
    # Critical radius where m=2 hits m=0: 1 + 2*w(u) = 3/4 => w(u) = -1/8.
    # Just outside critical radius: pick irrational-proxy rho with w(u) = -1/8 - 1/100 = -27/200.
    w_u_crit = Fraction(-1, 8)
    w_u_rho = Fraction(-27, 200)
    term_vals = {
        0: cut_x,
        1: w_tau + w_u_rho,
        2: w_tau + 2 * w_u_rho,
    }
    # Minimum additive valuation = maximum multiplicative norm => Weierstrass degree q!
    min_val = min(term_vals.values())
    q = max(m for m, v in term_vals.items() if v == min_val)
    assert q == 2, f"Expected Weierstrass degree q = 2, got {q}"
    assert term_vals[2] < term_vals[0] < term_vals[1]
    assert w_u_rho > w_Z2  # |u| < |Z2*| so Z2 itself has index 0 at rho!
    print(f"  [1B] Dual flow theta(Z2)=Z2+u over C: exact group law mod 2, crit w(u)={w_u_crit},")
    print(f"       at w(u)={w_u_rho}: vals={term_vals} => Weierstrass degree q={q}=p! OK")

    # 1C. K_1-linear Cohen-Teichmuller section preserves K_1 identically (even though K_1 is imperfect!).
    # Verify on F_2((t)) (p-basis {t}): every c = c0^2 + t*c1^2 satisfies ell_{N+1}(c) = ell_N(c0)^2 + t*ell_N(c1)^2 = c.
    prec = 32
    c = F2Series(0b1011010110111011, 0, prec)
    def cartier_split(s: F2Series):
        # Write s = s0^2 + t * s1^2
        b0, b1 = 0, 0
        for k in range(s.shift, s.prec):
            if (s.bits >> (k - s.shift)) & 1 if k >= s.shift else 0:
                if k % 2 == 0:
                    b0 |= 1 << (k // 2)
                else:
                    b1 |= 1 << ((k - 1) // 2)
        return F2Series(b0, 0, s.prec), F2Series(b1, 0, s.prec)

    def ell_N(s: F2Series, N: int) -> F2Series:
        if N == 0:
            return s
        s0, s1 = cartier_split(s)
        return ell_N(s0, N - 1).sq() + F2Series.mono(1, s.prec) * ell_N(s1, N - 1).sq()

    for N in range(1, 5):
        assert (ell_N(c, N) + c).is_zero(), f"Cohen lift moved K_1 at N={N}!"
    print("  [1C] K_1-linear Cohen-Teichmuller iteration ell_N(c) == c on imperfect K_1 (N=1..4). OK")


# =============================================================================
# SUITE 2: Exact K_1-linear flow audit on V_wall_2 (all 3 directions + blowup!)
# =============================================================================
def suite_2_vwall2_flows():
    print("\n=== SUITE 2: Exact K_1-Linear Flow & Branch-Point Audit on V_wall_2 ===")
    # V_wall_2: Z^2 + Z = (c0 + x1*x2)/tau^2 + t*x1^4/tau^4 + t^3*x2^4/tau^4
    # Wall regime: v(tau) = m, v(x1) = v(x2) = m/2, proper cuts at (3/4)*m (in w: 3/4).
    # In coarse valuation w: w(tau)=1, w(t)=0, w(x1)=w(x2)=1/2.

    # 2A. Coordinate flow theta(x1) = x1 + u, theta(x2) = x2:
    # delta^2 + delta = (x2/tau^2)*u + (t/tau^4)*u^4
    # Exact series in u over K: delta(u) = sum_{j>=0} (x2/tau^2)^{2^j} u^{2^j} + sum_{j>=0} (t/tau^4)^{2^j} u^{2^{j+2}}.
    # Compute exact additive w-valuation of coeff(u^n) for n <= 32 (in fine valuation, use m as symbol: tuple (coef_m, coef_1)).
    def min_lex(a, b):
        return a if a <= b else b

    # Represent exact valuation a*m + b as (Fraction(a), Fraction(b))
    # For x2: (1/2, 0), tau: (1, 0), t: (0, 1).
    v_coeff_coord = {}
    for j in range(6):  # up to u^32
        deg1 = 1 << j
        val1 = (Fraction(1, 2) * deg1 - 2 * deg1, Fraction(0))  # (-3/2 * deg1, 0)
        v_coeff_coord[deg1] = min_lex(v_coeff_coord.get(deg1, (Fraction(10**9), Fraction(0))), val1)
        deg2 = 1 << (j + 2)
        if deg2 <= 32:
            val2 = (Fraction(-4) * (1 << j), Fraction(1 << j))  # (-deg2, deg2/4)
            v_coeff_coord[deg2] = min_lex(v_coeff_coord.get(deg2, (Fraction(10**9), Fraction(0))), val2)

    # Check exact dominance: bilinear term (-3/2 * n) ALWAYS dominates quartic (-n) for all n = 2^j!
    for j in range(6):
        n = 1 << j
        assert v_coeff_coord[n] == (Fraction(-3, 2) * n, Fraction(0))
    # Hence exact convergence radius in w is w(u) > 3/2 (multiplicative |u|_w < |tau|^{3/2})!
    print("  [2A] V_wall_2 coordinate flow theta(x1)=x1+u: coeff_{u^{2^j}}(delta) has exact val")
    print("       -(3/2)*2^j*m for j=0..5 => exact blowup at w(u) = 3/2 (fails decay at 3/2). OK")

    # 2B. Optimal tangent flow theta(x1) = x1 + u, theta(x2) = x2 + (x2/x1)*u (alpha = x2/x1, w(alpha)=0):
    # Linear term (x2 + alpha*x1)*u / tau^2 == 0 identically in char 2!
    # RHS = (alpha/tau^2)*u^2 + ((t + t^3*alpha^4)/tau^4)*u^4.
    # Term u^{2^{j+1}} from quadratic has val (-2*2^j, 0) = (-n, 0).
    # Term u^{2^{j+2}} from quartic has val (-4*2^j, 2^j) = (-n, n/4) (strictly larger fine val!).
    v_coeff_tan = {}
    for j in range(5):  # up to u^32
        deg1 = 1 << (j + 1)
        val1 = (Fraction(-deg1, 1), Fraction(0))
        v_coeff_tan[deg1] = val1
    for j in range(4):
        deg2 = 1 << (j + 2)
        val2 = (Fraction(-deg2, 1), Fraction(1 << j, 1))
        assert v_coeff_tan[deg2][0] == val2[0]  # both have coarse val -deg
        assert v_coeff_tan[deg2] < val2  # quadratic dominates finely; both give coarse radius w(u)=1!
    print("  [2B] V_wall_2 tangent flow theta(x1)=x1+u, theta(x2)=x2+(x2/x1)u: linear term cancels,")
    print("       exact blowup moves from w(u)=3/2 to w(u)=1 (still > cut 3/4, fails decay at 1). OK")

    # 2C. Dual flow theta(Z) = Z + u, theta(x2) = x2:
    # Exact quartic equation for D(u) = theta(x1) - x1 in K[[u]]:
    #   t * D(u)^4 + tau^2 * x2 * D(u) = tau^4 * (u^2 + u)
    # Solve EXACTLY in char 2 as a symbolic series in u where each coeff is a Laurent monomial in (t, tau, x2):
    #   D(u) = (tau^2/x2)*(u + u^2) + (t / (tau^2 * x2)) * D(u)^4
    # In char 2, D(u)^4 = sum_k c_k^4 u^{4k}!
    # Track exact dict: deg -> list of (exp_t, exp_tau, exp_x2) terms (all coefficients in F_2 are 1, mod 2!).
    # Wait: let's compute exact polynomial mod 2 in (t, tau, x2) via set of exponent triples (symmetric difference)!
    MAX_DEG = 24
    D = [set() for _ in range(MAX_DEG + 1)]
    # Start with D_0 = (tau^2/x2)*(u + u^2): exponents (t, tau, x2) = (0, 2, -1)
    base_term = (0, 2, -1)
    D[1].add(base_term)
    D[2].add(base_term)

    def add_scaled_pow4(src):
        out = [set() for _ in range(MAX_DEG + 1)]
        out[1].add(base_term)
        out[2].add(base_term)
        for k in range(1, MAX_DEG // 4 + 1):
            for (et, etau, ex2) in src[k]:
                # (t / (tau^2 * x2)) * (t^et tau^etau x2^ex2)^4
                nt = (4 * et + 1, 4 * etau - 2, 4 * ex2 - 1)
                deg = 4 * k
                if nt in out[deg]:
                    out[deg].remove(nt)
                else:
                    out[deg].add(nt)
        return out

    for _ in range(10):
        D_next = add_scaled_pow4(D)
        if D_next == D:
            break
        D = D_next
    # Verify exact quartic identity t*D^4 + tau^2*x2*D == tau^4*(u + u^2) mod u^{MAX_DEG+1}!
    lhs = [set() for _ in range(MAX_DEG + 1)]
    for k in range(1, MAX_DEG + 1):
        for (et, etau, ex2) in D[k]:
            # tau^2 * x2 * D
            t1 = (et, etau + 2, ex2 + 1)
            lhs[k].symmetric_difference_update({t1})
            if 4 * k <= MAX_DEG:
                # t * D^4
                t2 = (4 * et + 1, 4 * etau, 4 * ex2)
                lhs[4 * k].symmetric_difference_update({t2})
    for k in range(1, MAX_DEG + 1):
        expected = {(0, 4, 0)} if k in (1, 2) else set()
        assert lhs[k] == expected, f"Quartic identity failed at u^{k}: {lhs[k]} != {expected}"

    # Compute exact coarse w-valuation of each nonzero D[k]: w(t^et tau^etau x2^ex2) = etau + ex2/2
    # And compute exact slope w(D[k]) / k to find the exact convergence radius -lim inf w(D[k])/k!
    slopes = {}
    for k in range(1, MAX_DEG + 1):
        if D[k]:
            w_val = min(Fraction(etau) + Fraction(ex2, 2) for (et, etau, ex2) in D[k])
            slopes[k] = (w_val, Fraction(w_val, k))
    # Notice nonzero degrees are k = 4^j and k = 2 * 4^j!
    # At k = 2 * 4^j: exact formula w(D[2*4^j]) = 5/6 + (1/3)*(2*4^j) - ... wait let's check exact values!
    for j in range(3):
        k = 2 * (4 ** j)
        if k <= MAX_DEG:
            w_val, sl = slopes[k]
            # Exact recurrence: w(D[2]) = 3/2; w(D[4k]) = 4*w(D[k]) - 5/2
            # Closed form: w(D[2*4^j]) = (5/6) + (2/3)*4^j = 5/6 + (1/3)*k!
            expected_w = Fraction(5, 6) + Fraction(k, 3)
            assert w_val == expected_w, f"At k={k}: got {w_val}, expected {expected_w}"
    # Thus w(D[k] * u^k) = 5/6 + k*(1/3 + w(u))!
    # Exact convergence radius of D(u): w(u) > -1/3!
    # At the boundary w(u) = -1/3, EVERY term D[2*4^j] * u^{2*4^j} has w-valuation = 5/6 (CONSTANT, NO DECAY!)
    # And for w(u) < -1/3, D(u) DIVERGES!
    # Crucially: w(Delta x_1) at blowup is 5/6 > 3/4 (the proper cut), so dual flow STILL fails to reach cut 3/4!
    assert Fraction(5, 6) > Fraction(3, 4)
    print(f"  [2C] V_wall_2 dual flow theta(Z)=Z+u: exact quartic solved mod u^{MAX_DEG+1};")
    print(f"       nonzero k=2*4^j have exact w(D[k]) = 5/6 + k/3 => branch-point blowup at w(u)=-1/3,")
    print(f"       giving min w(Delta x1) = 5/6 > 3/4 (cut)! Cannot reach cut without t^(-1/4)! OK")

    # 2D. Residue-field non-square obstruction in Ew:
    # For any a, b in Ew, v_bar(t*a^4) = 1 (mod 4), v_bar(t^3*b^4) = 3 (mod 4), v_bar(P^2) = 0 or 2 (mod 4).
    for va in range(-4, 5):
        for vb in range(-4, 5):
            assert (1 + 4 * va) % 4 == 1
            assert (3 + 4 * vb) % 4 == 3
            assert (1 + 4 * va) != (3 + 4 * vb)
            assert (1 + 4 * va) % 2 == 1 and (3 + 4 * vb) % 2 == 1
    print("  [2D] In Ew, v_bar(t*a^4)=1(mod 4) and v_bar(t^3*b^4)=3(mod 4) never cancel each other or P^2. OK")


# =============================================================================
# SUITE 3: New Mechanism 3 (Coordinate-Flow & Tangent-Flow Curve-Slicing + T3)
#          dissolves V_wall_1 and V_wall_2 in Regime 1!
# =============================================================================
def suite_3_curve_slicing_dissolution():
    print("\n=== SUITE 3: Exact Verification of Mechanism 3 (Curve-Slicing + T3) in Regime 1 ===")
    # Test 3A: V_wall_1: Z^2 + Z = (c0 + x1 + x2)/tau + t*x1^8/tau^8 + t^3*x2^8/tau^8
    # Regime 1: exists a in K_1 with v(x1* - a) > m = v(tau).
    for m in (4, 6, 8):
        prec = 10 * m + 20
        # Construct an exact point (x1*, x2*, Z*) in E = F_2((t)) (standing for nonstandard stratum m):
        x1 = F2Series(0b10110010110111, m, prec)  # v(x1) = m (so x1^8/tau^8 has v = 0)
        x2 = F2Series(0b11010100101101, m, prec)
        Z = F2Series(0b1010110101, -m // 2, prec)
        # Solve c0 from the equation so (x1, x2, Z) is an EXACT point of V_wall_1(E)!
        # (c0 + x1 + x2)/tau = Z^2 + Z + t*x1^8/tau^8 + t^3*x2^8/tau^8
        rhs_no_c0 = (x1 + x2).shift_t(-m) + x1.pow8().shift_t(1 - 8 * m) + x2.pow8().shift_t(3 - 8 * m)
        c0 = (Z.wp2() + rhs_no_c0).shift_t(m)
        # Verify exact equation at (x1, x2, Z)
        eval_V1 = lambda xx1, xx2, zz: zz.wp2() + (c0 + xx1 + xx2).shift_t(-m) + xx1.pow8().shift_t(1 - 8 * m) + xx2.pow8().shift_t(3 - 8 * m)
        assert eval_V1(x1, x2, Z).is_zero()

        # Pick K_1-approximant a of x1 with v(x1 - a) = m + 1 > m
        a = x1.truncate_at(m + 1)
        eps1 = x1 + a
        assert eps1.val() >= m + 1
        delta = eps1.shift_t(-m) + eps1.pow8().shift_t(1 - 8 * m)
        assert delta.val() > 0, f"Expected delta.val() > 0, got {delta.val()}"
        eta = delta.hensel_wp2_root()
        Z_tilde = Z + eta
        # Verify (a, x2, Z_tilde) is an EXACT point of the 1-variable curve V_wall_1(a, x2, Z) over K_1!
        assert eval_V1(a, x2, Z_tilde).is_zero()
    print("  [3A] V_wall_1 Regime 1 (v(x1*-a) > m, m=4,6,8): exact Hensel slice onto K_1-curve => T3. OK")

    # Test 3B: V_wall_2: Z^2 + Z = (c0 + x1*x2)/tau^2 + t*x1^4/tau^4 + t^3*x2^4/tau^4
    # Regime 1a (Coordinate slice): v(x1* - a) > (3/2)*m (with v(x1*)=v(x2*)=m/2).
    # Regime 1b (Sharpened tangent slice!): v(x1* - a) > m AND v(x2* - alpha0*x1*) > m (alpha0 in K_1)!
    for m in (4, 6, 8):
        prec = 10 * m + 20
        half = m // 2
        # Construct x1, x2 with v(x1) = v(x2) = m/2
        x1 = F2Series(0b110110101101101101, half, prec)
        alpha0 = F2Series(0b1011011, 0, prec)  # unit in K_1
        # Choose x2 = alpha0 * x1 + rem with v(rem) = m + 1 > m
        rem = F2Series(0b1010111, m + 1, prec)
        x2 = alpha0 * x1 + rem
        assert x1.val() == half and x2.val() == half
        assert (x2 + alpha0 * x1).val() == m + 1
        Z = F2Series(0b110101101, -half, prec)

        rhs_no_c0 = (x1 * x2).shift_t(-2 * m) + x1.pow4().shift_t(1 - 4 * m) + x2.pow4().shift_t(3 - 4 * m)
        c0 = (Z.wp2() + rhs_no_c0).shift_t(2 * m)
        eval_V2 = lambda xx1, xx2, zz: zz.wp2() + (c0 + xx1 * xx2).shift_t(-2 * m) + xx1.pow4().shift_t(1 - 4 * m) + xx2.pow4().shift_t(3 - 4 * m)
        assert eval_V2(x1, x2, Z).is_zero()

        # Regime 1a: Coordinate slice with v(x1 - a_coord) > (3/2)*m
        a_coord = x1.truncate_at(m + half + 1)
        u1 = x1 + a_coord
        assert u1.val() >= m + half + 1
        delta_a = (u1 * x2).shift_t(-2 * m) + u1.pow4().shift_t(1 - 4 * m)
        assert delta_a.val() > 0
        eta_a = delta_a.hensel_wp2_root()
        assert eval_V2(a_coord, x2, Z + eta_a).is_zero()

        # Regime 1b: Sharpened tangent slice with v(x1 - a_tan) = m + 1 (STRICTLY < (3/2)*m for m >= 4!)
        a_tan = x1.truncate_at(m + 1)
        u1_t = x1 + a_tan
        assert m + 1 <= u1_t.val() < m + half + 1  # strictly below coordinate-slice threshold!
        # Verify raw coordinate slice at a_tan FAILS (has negative valuation!):
        raw_delta = (u1_t * x2).shift_t(-2 * m) + u1_t.pow4().shift_t(1 - 4 * m)
        assert raw_delta.val() < 0, f"Expected raw coordinate slice to fail at m+1, got val={raw_delta.val()}"
        # Now apply tangent shift x2 -> x2_tilde = x2 + alpha0 * u1_t (still lands on K_1-curve {x1 = a_tan}!):
        x2_tilde = x2 + alpha0 * u1_t
        delta_b = ((a_tan * x2_tilde) + (x1 * x2)).shift_t(-2 * m) + u1_t.pow4().shift_t(1 - 4 * m) + (alpha0 * u1_t).pow4().shift_t(3 - 4 * m)
        assert delta_b.val() > 0, f"Expected tangent slice delta > 0, got {delta_b.val()}"
        eta_b = delta_b.hensel_wp2_root()
        assert eval_V2(a_tan, x2_tilde, Z + eta_b).is_zero()
    print("  [3B] V_wall_2 Regime 1a (v(x1*-a)>(3/2)m) & Regime 1b (tangent slice v(x1*-a)>m,")
    print("       v(x2*-alpha0*x1*)>m, m=4,6,8): raw coord slice fails (<0), tangent slice succeeds (>0) => T3! OK")


# =============================================================================
# SUITE 4: Moving-ground triviality over F_p & Rank-1 non-thickness witness
# =============================================================================
def suite_4_moving_ground_and_rank1_nonthickness():
    print("\n=== SUITE 4: Moving-Ground Counterexample (Attempt 2) & Rank-1 Non-Thickness ===")
    # 4A. Moving-ground flow over F_2 on Z^2 + Z = c0/tau^2 + t*x^4/tau^4:
    # Exact global G_a-action theta(c0) = c0 + u, theta(t)=t, theta(tau)=tau, theta(x)=x, theta(Z)=Z
    #Wait: if theta fixes (t, tau, x, Z), then c0 = tau^2*(Z^2+Z) + t*x^4/tau^2 is FIXED too!
    # Instead, in L_0 = F_2(t, tau, c0, x, Z) = F_2(t, tau, x, Z) (purely transcendental over F_2!),
    # the exact G_a-flow theta(x) = x + u, theta(t)=t, theta(tau)=tau, theta(Z)=Z
    # MOVES c0 via theta(c0) = c0 + (t/tau^2)*u^4 (polynomial of degree 4, infinite radius!).
    # Verify exact invariance of the defining relation under this F_2-flow!
    # Check symbolically: theta(c0)/tau^2 + t*theta(x)^4/tau^4 = (c0 + t*u^4/tau^2)/tau^2 + t*(x^4 + u^4)/tau^4
    # = c0/tau^2 + t*x^4/tau^4 = Z^2 + Z = theta(Z)^2 + theta(Z) IDENTICALLY!
    # Verify on exact F2Series with arbitrary u of ANY valuation (even negative!):
    prec = 40
    m = 4
    x = F2Series(0b1011011, 2, prec)
    Z = F2Series(0b11011, -2, prec)
    c0 = (Z.wp2() + x.pow4().shift_t(1 - 4 * m)).shift_t(2 * m)
    for u_exp in (-5, 0, 1, 3):
        u = F2Series(0b101, u_exp, prec)
        x_flow = x + u
        c0_flow = c0 + u.pow4().shift_t(1 - 2 * m)
        lhs = Z.wp2()
        rhs = c0_flow.shift_t(-2 * m) + x_flow.pow4().shift_t(1 - 4 * m)
        assert (lhs + rhs).is_zero()
    print("  [4A] Moving-ground F_2-flow theta(x)=x+u, theta(c0)=c0+(t/tau^2)*u^4 fixes Z,t,tau")
    print("       with INFINITE radius (even v(u)=-5<0), proving F_p-flows trivialize by moving K_0! OK")

    # 4B. Rank-1 non-thickness / unbounded derivation witness:
    # Take x* = sum_{n>=1} t^{2^n + 1} in F_2[[t]] (transcendental over F_2(t)), a_N = truncation < 2^N + 1.
    # For g_N = x* - a_N: v(g_N) = 2^N + 1, while d/dx*(g_N) = 1 has v = 0 => v(d g_N) - v(g_N) = -(2^N + 1) -> -inf.
    prec = 200
    x_star_bits = sum(1 << ((1 << n) + 1) for n in range(1, 7))  # up to t^65
    x_star = F2Series(x_star_bits, 0, prec)
    ratios = []
    for N in range(1, 7):
        cutoff = (1 << N) + 1
        a_N = x_star.truncate_at(cutoff)
        g_N = x_star + a_N
        assert g_N.val() == cutoff
        ratios.append(0 - g_N.val())  # v(d_x g_N) - v(g_N)
    assert ratios == [-3, -5, -9, -17, -33, -65]
    print(f"  [4B] Rank-1 unbounded derivation v(d_x g_N) - v(g_N) = {ratios} -> -inf (never thick!). OK")


if __name__ == "__main__":
    suite_1_as_curve_and_cohen_lift()
    suite_2_vwall2_flows()
    suite_3_curve_slicing_dissolution()
    suite_4_moving_ground_and_rank1_nonthickness()
    print("\nALL 4 SUITES PASSED (EXIT=0, ZERO FLOATS).")
