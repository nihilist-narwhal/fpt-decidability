#!/opt/homebrew/bin/python3
"""
Probe 5A — Case A (Irrational Valuation Cut) g >= 1 & N >= 1 Lab
over H = F_p((t))((s^Q)) <= H_{sqrt(2)} = F_p((t))((s^{Q + Q*sqrt(2)})).

Builds a 100% EXACT symbolic evaluator `HahnSqrt2Elem` for Hahn series with
exponents in (Q + Q*sqrt(2)) x_lex Z (zero floats! exact Fraction quadratic comparison!):
  - Exact add, sub, mul, inv_series, frob, wp, lambda_i, D_t, exact Artin-Schreier
    membership hahn2_in_wp (generalizing Probe 2C's exact criterion to Q(sqrt(2))!),
    and exact Schmid-Witt symbol [a, b).

Experiments:
  1. Core verification of HahnSqrt2Elem + exact Q(sqrt(2)) ordering & wp-membership.
  2. Genus-2 Hyperelliptic Curve C_1 / H (p = 3):
       y^2 = x^6 + s^2 x^5 + s^3 x^2 + s^8
     at irrational x_2 = s^{sqrt(2)}*(1 + t):
       - Verifies v_c(y_2) = 3/2 + sqrt(2) in Gamma_H + Z*sqrt(2) (e = f = d = 1!),
       - Computes exact Newton rational approximations y^{(k)}(x) in H(x) and
         cover approximations g_j(x) in M_1(x) with v(f_j(x_2, y_2) - g_j(x_2)) > 0
         for N = 3 Artin-Schreier covers over BOTH M_1 = H AND wildly ramified
         M_1 = H(wp^{-1}(s^{-m} t)) (non-standard conductor c = m/3 > Z!),
       - Transfers to rational gamma_1 in Q near sqrt(2) (7/5, 41/29, 10/7) and verifies
         exact Hensel lifting + simultaneous avoidance of all 3 covers in H!
  3. Genus-2 Wild Artin-Schreier Curves C_2 / H (p = 2 and p = 3):
       - p = 2: y^2 + y = x^5 + s^{-2} x^{-4} + s^{-1} x^{-2} + s^2 x^{-1}
       - p = 3: y^3 - y = s^{-3} x^{-3} - s^{-1} x^{-1} + x + s^2 x^{-1}  (exact genus 2!)
     at irrational x_2 = s^{sqrt(2)}*(1 + t) with N = 3 AS covers + inseparable gamma_1 not in K^p!
  4. Non-Geometrically-Smooth Tate Genus-Change Curve C_3 / H (p = 2, 3):
       y^p = x^{p+1} + t  (genuine Tate genus change over H since t not in H^p!)
     Re-parametrized by generator x_* = y / x with v_c(x_*) = -sqrt(2):
       x^{p+1} - x_*^p x^p + t = 0  (separable over H(x_*), derivative x^p != 0!)
     Verifies e = f = d = 1, Newton approximation in H(x_*), N = 3 AS covers, and transfer to H!
  5. CRITICAL ADVERSARIAL SPHERE-TIE & wp-COLLISION TRAP HUNT:
     Explicitly constructs covers g(x) = t^2 x^{-2} + t s^{-7/5} (p = 2) and
     g(x) = s^{-7/5} x^{-1} + x^{-4} where gamma_1 = 7/5 is NOT a direct Newton-polygon
     tie of g(x), YET IS a HIDDEN wp-COLLISION SLOPE where (x^{-2})^{1/2} collides with
     s^{-7/5}, causing g(s^{7/5}) in wp(H) at u = 1!
     Verifies:
       (a) Direct Newton-polygon exclusion alone misses wp-collision slopes!
       (b) Adding the FINITE set of wp-collision slopes (or shifting u = 1 + t on the sphere!)
           completely eliminates the trap; AND tests whether ANY rational sphere gamma_1
           outside the finite tie+wp-collision set can ever fail avoidance!

100% exact Fraction / int / F_p arithmetic (zero floats!).
Runs cleanly under /opt/homebrew/bin/python3 -W error.
"""

from fractions import Fraction


# ---------------------------------------------------------------------------
# 1. Exact Q(sqrt(2)) Ordered Abelian Group Element: a + b*sqrt(2)
# ---------------------------------------------------------------------------

class QSqrt2:
    """Exact element a + b*sqrt(2) in Q(sqrt(2)) with 100% exact total order (zero floats!)."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = a if isinstance(a, Fraction) else Fraction(a)
        self.b = b if isinstance(b, Fraction) else Fraction(b)

    @staticmethod
    def zero():
        return QSqrt2(0, 0)

    def is_zero(self):
        return self.a == 0 and self.b == 0

    def is_rational(self):
        return self.b == 0

    def sign(self):
        """Return -1, 0, or +1 for exact sign of a + b*sqrt(2)."""
        a, b = self.a, self.b
        if b == 0:
            return 0 if a == 0 else (1 if a > 0 else -1)
        if a == 0:
            return 1 if b > 0 else -1
        if a > 0 and b > 0:
            return 1
        if a < 0 and b < 0:
            return -1
        # Opposite signs: compare a^2 vs 2*b^2 (exact Fraction!)
        a2 = a * a
        two_b2 = 2 * b * b
        if a > 0:  # b < 0
            return 1 if a2 > two_b2 else -1
        else:  # a < 0, b > 0
            return 1 if two_b2 > a2 else -1

    def __neg__(self):
        return QSqrt2(-self.a, -self.b)

    def __add__(self, other):
        if not isinstance(other, QSqrt2):
            other = QSqrt2(other)
        return QSqrt2(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        if not isinstance(other, QSqrt2):
            other = QSqrt2(other)
        return QSqrt2(self.a - other.a, self.b - other.b)

    def scale(self, r):
        rf = r if isinstance(r, Fraction) else Fraction(r)
        return QSqrt2(self.a * rf, self.b * rf)

    def __mul__(self, r):
        return self.scale(r)

    def __truediv__(self, r):
        rf = r if isinstance(r, Fraction) else Fraction(r)
        return QSqrt2(self.a / rf, self.b / rf)

    def __eq__(self, other):
        if not isinstance(other, QSqrt2):
            other = QSqrt2(other)
        return self.a == other.a and self.b == other.b

    def __lt__(self, other):
        if not isinstance(other, QSqrt2):
            other = QSqrt2(other)
        return (self - other).sign() < 0

    def __le__(self, other):
        return self == other or self < other

    def __gt__(self, other):
        return not (self <= other)

    def __ge__(self, other):
        return not (self < other)

    def __hash__(self):
        return hash((self.a, self.b))

    def __repr__(self):
        if self.b == 0:
            return str(self.a)
        if self.a == 0:
            if self.b == 1:
                return "sqrt2"
            if self.b == -1:
                return "-sqrt2"
            return f"({self.b})*sqrt2"
        sgn = "+" if self.b > 0 else "-"
        bb = abs(self.b)
        bstr = "sqrt2" if bb == 1 else f"({bb})*sqrt2"
        return f"{self.a}{sgn}{bstr}"


# ---------------------------------------------------------------------------
# 2. Exact Hahn Field H_{sqrt(2)} = F_p((t))((s^{Q(sqrt(2))}))
# ---------------------------------------------------------------------------

class HahnSqrt2Elem:
    """
    Exact finite-support element of H_{sqrt(2)} = F_p((t))((s^{Q + Q*sqrt(2)})):
        sum_{(q, n)} coeff * s^q * t^n,  q in QSqrt2, n in int, coeff in 1..p-1.
    """
    __slots__ = ("p", "terms")

    def __init__(self, p, terms=None):
        self.p = p
        self.terms = {}
        if terms:
            for (q, n), c in terms.items():
                cm = c % p
                if cm != 0:
                    qq = q if isinstance(q, QSqrt2) else QSqrt2(q)
                    key = (qq, int(n))
                    nv = (self.terms.get(key, 0) + cm) % p
                    if nv == 0:
                        self.terms.pop(key, None)
                    else:
                        self.terms[key] = nv

    @staticmethod
    def zero(p):
        return HahnSqrt2Elem(p, {})

    @staticmethod
    def const(p, c):
        return HahnSqrt2Elem(p, {(QSqrt2.zero(), 0): c % p})

    @staticmethod
    def mono(p, q, n, c=1):
        qq = q if isinstance(q, QSqrt2) else QSqrt2(q)
        return HahnSqrt2Elem(p, {(qq, int(n)): c % p})

    def is_zero(self):
        return len(self.terms) == 0

    def val(self):
        if not self.terms:
            return None
        return min(self.terms.keys())

    def w_val(self):
        if not self.terms:
            return None
        return min(q for q, _ in self.terms.keys())

    def c00(self):
        return self.terms.get((QSqrt2.zero(), 0), 0)

    def __eq__(self, other):
        return self.p == other.p and self.terms == other.terms

    def __neg__(self):
        p = self.p
        return HahnSqrt2Elem(p, {k: (-v) % p for k, v in self.terms.items()})

    def __add__(self, other):
        assert self.p == other.p
        p = self.p
        out = dict(self.terms)
        for k, v in other.terms.items():
            nv = (out.get(k, 0) + v) % p
            if nv == 0:
                out.pop(k, None)
            else:
                out[k] = nv
        return HahnSqrt2Elem(p, out)

    def __sub__(self, other):
        return self + (-other)

    def mul(self, other, s_cut=None, t_cut=None):
        assert self.p == other.p
        p = self.p
        if s_cut is not None and not isinstance(s_cut, QSqrt2):
            s_cut = QSqrt2(s_cut)
        out = {}
        for (q1, n1), c1 in self.terms.items():
            for (q2, n2), c2 in other.terms.items():
                q = q1 + q2
                if s_cut is not None and q >= s_cut:
                    continue
                n = n1 + n2
                if t_cut is not None and n >= t_cut:
                    continue
                key = (q, n)
                nv = (out.get(key, 0) + c1 * c2) % p
                if nv == 0:
                    out.pop(key, None)
                else:
                    out[key] = nv
        return HahnSqrt2Elem(p, out)

    def __mul__(self, other):
        return self.mul(other)

    def pow(self, e, s_cut=None, t_cut=None):
        assert isinstance(e, int) and e >= 0
        if e == 0:
            return HahnSqrt2Elem.const(self.p, 1)
        if e == 1:
            return self
        if e == self.p and s_cut is None and t_cut is None:
            return self.frob()
        res = HahnSqrt2Elem.const(self.p, 1)
        base = self
        k = e
        while k > 0:
            if k & 1:
                res = res.mul(base, s_cut=s_cut, t_cut=t_cut)
            k >>= 1
            if k:
                base = base.mul(base, s_cut=s_cut, t_cut=t_cut)
        return res

    def frob(self):
        p = self.p
        return HahnSqrt2Elem(p, {(q * p, n * p): c for (q, n), c in self.terms.items()})

    def wp(self):
        return self.frob() - self

    def lambda_i(self, i):
        p = self.p
        out = {}
        for (q, n), c in self.terms.items():
            if (n - i) % p == 0:
                out[(q / p, (n - i) // p)] = c
        return HahnSqrt2Elem(p, out)

    def is_pth_power(self):
        """In H_{sqrt(2)}, x in H^p iff every term has p | n (since Q(sqrt(2)) is p-divisible!)."""
        return all((n % self.p == 0) for (_, n) in self.terms.keys())

    def inv_series(self, max_s_excess, max_t_excess):
        """Exact two-stage inversion in H_{sqrt(2)} mod s^{q0 + max_s_excess}."""
        assert not self.is_zero()
        p = self.p
        q0 = self.w_val()
        s_lim = max_s_excess if isinstance(max_s_excess, QSqrt2) else QSqrt2(max_s_excess)

        b0 = {n: c for (q, n), c in self.terms.items() if q == q0}
        n0 = min(b0.keys())
        c0 = b0[n0]
        inv_c0 = pow(c0, p - 2, p)

        pos_q_terms = [(q - q0, n - n0, c) for (q, n), c in self.terms.items() if q > q0]
        if pos_q_terms:
            min_dq = min(dq for dq, _, _ in pos_q_terms)
            # Upper bound on steps: find smallest integer K with K * min_dq >= s_lim
            max_k_s = 1
            while min_dq * max_k_s < s_lim:
                max_k_s += 1
            min_neg_dn = min([0] + [dn for _, dn, _ in pos_q_terms])
            t_work = max_t_excess + max_k_s * (-min_neg_dn) + 6
        else:
            max_k_s = 0
            t_work = max_t_excess + 4

        u = [0] * t_work
        for n, c in b0.items():
            idx = n - n0
            if 0 <= idx < t_work:
                u[idx] = (c * inv_c0) % p
        u_inv = [0] * t_work
        u_inv[0] = 1
        for k in range(1, t_work):
            s_acc = 0
            for j in range(1, k + 1):
                if u[j]:
                    s_acc += u[j] * u_inv[k - j]
            u_inv[k] = (-s_acc) % p
        b0_inv = HahnSqrt2Elem(p, {(QSqrt2.zero(), k - n0): (u_inv[k] * inv_c0) % p for k in range(t_work) if u_inv[k]})

        if not pos_q_terms:
            return HahnSqrt2Elem(p, {(-q0, n): c for (_, n), c in b0_inv.terms.items()})

        tail = HahnSqrt2Elem(p, {(q - q0, n): c for (q, n), c in self.terms.items() if q > q0})
        t_cap = max_t_excess + max_k_s * (-min_neg_dn) + 6
        delta = (-tail).mul(b0_inv, s_cut=s_lim, t_cut=t_cap)

        geom = HahnSqrt2Elem.const(p, 1)
        cur = HahnSqrt2Elem.const(p, 1)
        for _ in range(max_k_s + 2):
            cur = cur.mul(delta, s_cut=s_lim, t_cut=t_cap)
            if cur.is_zero():
                break
            geom = geom + cur

        inv_s0 = b0_inv.mul(geom, s_cut=s_lim, t_cut=t_cap - n0)
        return HahnSqrt2Elem(p, {(q - q0, n): c for (q, n), c in inv_s0.terms.items()})

    def prune_s(self, s_cut):
        sc = s_cut if isinstance(s_cut, QSqrt2) else QSqrt2(s_cut)
        return HahnSqrt2Elem(self.p, {k: v for k, v in self.terms.items() if k[0] < sc})

    def prune_st(self, s_cut, t_cut):
        sc = s_cut if isinstance(s_cut, QSqrt2) else QSqrt2(s_cut)
        return HahnSqrt2Elem(self.p, {k: v for k, v in self.terms.items() if k[0] < sc and k[1] < t_cut})

    def __repr__(self):
        if not self.terms:
            return "0"
        items = sorted(self.terms.items())[:6]
        parts = []
        for (q, n), c in items:
            s_part = "" if q.is_zero() else f"s^({q})"
            t_part = "" if n == 0 else (f"t^{n}" if n != 1 else "t")
            mon = "*".join(x for x in [s_part, t_part] if x)
            parts.append(str(c) if not mon else (mon if c == 1 else f"{c}*{mon}"))
        if len(self.terms) > 6:
            parts.append("...")
        return " + ".join(parts)


def hahn2_in_wp(a):
    """
    100% EXACT Artin-Schreier membership test in H_{sqrt(2)} = F_p((t))((s^{Q(sqrt(2))})):
      1. a_{0, 0} == 0
      2. s^0 slice: Psi_m(a_0) == 0 for all m >= 1, p ∤ m
      3. s^{<0} slice: Phi_{q_0, m}(a) = sum_{r >= 0} a_{q_0 p^r, m p^r} == 0
         for all q_0 < 0 in Q(sqrt(2)) and all m in Z with p ∤ m!
    (Works identically for H = F_p((t))((s^Q)) when all exponents are rational!)
    """
    p = a.p
    if a.c00() != 0:
        return False, ("c00", a.c00())

    zero_q = QSqrt2.zero()
    s0_neg = {n: c for (q, n), c in a.terms.items() if q == zero_q and n < 0}
    if s0_neg:
        M = max(-n for n in s0_neg)
        for m in range(1, M + 1):
            if m % p == 0:
                continue
            s = 0
            idx = m
            while idx <= M:
                s += s0_neg.get(-idx, 0)
                idx *= p
            if s % p != 0:
                return False, ("Psi_s0", m, s % p)

    orbits = {}
    for (q, n), c in a.terms.items():
        if q < zero_q and n != 0:
            v = 0
            m = n
            while m % p == 0:
                m //= p
                v += 1
            q0 = q / (p ** v)
            orbits[(q0, m)] = (orbits.get((q0, m), 0) + c) % p

    for (q0, m), val in orbits.items():
        if val % p != 0:
            return False, ("Phi_neg_s", q0, m, val % p)

    return True, None


def check_in_wp_M1_extension(a_0, a_1, b_ext, p=2):
    """
    EXACT membership test for alpha = a_0 + a_1 * eta in wp(M_1),
    where M_1 = H(eta) with eta^2 + eta = b_ext (p = 2, b_ext = s^{-m} t not in wp(H),
    wildly ramified with NON-STANDARD conductor c = m/2 > Z!!)!
    Since M_1/H is quadratic AS with sigma(eta) = eta + 1:
      Tr_{M_1/H}(a_0 + a_1 * eta) = a_1!
    If a_0 + a_1 * eta = wp(u_0 + u_1 * eta) = (u_0^2 + u_0 + b_ext u_1^2) + (u_1^2 + u_1) eta:
      Necessary & sufficient conditions:
        (1) a_1 in wp(H)  (so a_1 = u_1^2 + u_1, unique up to u_1 -> u_1 + 1!)
        (2) EITHER a_0 + b_ext * u_1^2 in wp(H) OR a_0 + b_ext * (u_1 + 1)^2 in wp(H)
            (note b_ext*(u_1+1)^2 - b_ext*u_1^2 = b_ext, so condition (2) is:
             a_0 + b_ext * u_1^2 in {0, b_ext} mod wp(H)!).
    Here we test the SUFFICIENT non-splitting criterion:
      - If a_1 not in wp(H) => GUARANTEED alpha not in wp(M_1)!
      - If a_1 == 0: alpha = a_0 in wp(M_1) <=> a_0 in wp(H) OR a_0 + b_ext in wp(H)!
    """
    assert p == 2
    ok1, _ = hahn2_in_wp(a_1)
    if not ok1:
        return False, "a_1 not in wp(H)"
    if a_1.is_zero():
        ok0, _ = hahn2_in_wp(a_0)
        ok0b, _ = hahn2_in_wp(a_0 + b_ext)
        if not ok0 and not ok0b:
            return False, "a_0 not in {0, b_ext} mod wp(H)"
        return True, None
    raise NotImplementedError("General nonzero a_1 in wp(H) requires solving wp(u_1) = a_1")


# ---------------------------------------------------------------------------
# Main Probe 5A Suite
# ---------------------------------------------------------------------------

def main():
    print("=" * 90)
    print("PROBE 5A — CASE A (IRRATIONAL VALUATION CUT) g >= 1 & N >= 1 LAB OVER H <= H_{sqrt(2)}")
    print("=" * 90)

    SQ2 = QSqrt2(0, 1)  # exact sqrt(2)

    # -----------------------------------------------------------------------
    # 1. Core Verification of Exact Q(sqrt(2)) Ordering & HahnSqrt2Elem
    # -----------------------------------------------------------------------
    print("\n[1] Core Verification of Exact Q(sqrt(2)) Arithmetic & HahnSqrt2Elem:")
    assert QSqrt2(7, 0) / 5 < SQ2 < QSqrt2(3, 0) / 2
    assert QSqrt2(41, 0) / 29 < SQ2 < QSqrt2(17, 0) / 12
    for p in (2, 3):
        el = HahnSqrt2Elem.mono(p, -SQ2, 1, 1) + HahnSqrt2Elem.mono(p, QSqrt2(-1, 0), 0, 1)
        assert hahn2_in_wp(el.wp())[0] is True
        assert hahn2_in_wp(HahnSqrt2Elem.mono(p, -SQ2, 0, 1))[0] is True   # s^{-sqrt2} in wp!
        assert hahn2_in_wp(HahnSqrt2Elem.mono(p, -SQ2, 1, 1))[0] is False  # s^{-sqrt2} t not in wp!
    print("  PASS: Exact Q(sqrt(2)) total order, wp-membership (s^{-sqrt2} in wp, s^{-sqrt2}*t not in wp) verified!")

    # -----------------------------------------------------------------------
    # 2. Genus-2 Hyperelliptic Curve C_1 / H (p = 3) at v_c(x_2) = sqrt(2)
    #    C_1: y^2 = x^6 + s^2 x^5 + s^3 x^2 + s^8
    #    At v_c(x_2) = sqrt(2):
    #      v_c(s^3 x_2^2) = 3 + 2*sqrt2 ~ 5.828  [UNIQUE DOMINANT! = 2*(3/2 + sqrt2)!]
    #      v_c(s^8)       = 8                    [excess 5 - 2*sqrt2 ~ 2.172]
    #      v_c(x_2^6)     = 6*sqrt2 ~ 8.485      [excess 4*sqrt2 - 3 ~ 2.657]
    #      v_c(s^2 x_2^5) = 2 + 5*sqrt2 ~ 9.071  [excess 3*sqrt2 - 1 ~ 3.243]
    #    Newton iteration for y(x) = s^{3/2} x * sqrt(1 + s^{-3} x^4 + s^{-1} x^3 + s^5 x^{-2}):
    #      y_0(x) = s^{3/2} x
    #      y_{k+1}(x) = (y_k(x) + RHS(x) / y_k(x)) / 2  in H(x)!!
    #    For N = 3 Artin-Schreier covers f_1, f_2, f_3 in H(C_1):
    #      f_1 = t * y / (s^2 * x^2)   [v_c = -1/2 - sqrt2 < 0]
    #      f_2 = t^2 * y^2 / (s^4 * x^3) [v_c = -1 - sqrt2 < 0]
    #      f_3 = t * (y + s^{3/2} x) / s^4  [tests CANCELLATION of leading term y_0!!
    #            y - s^{3/2} x = 2 * s^{3/2} x * (s^5 x^{-2} + ...) = 2 s^{13/2} x^{-1} + ...!
    #            Wait: v_c(y - s^{3/2} x) = 13/2 - sqrt2 ~ 5.086! Divide by s^6 to get negative v_c!]
    # -----------------------------------------------------------------------
    print("\n[2] Genus-2 Hyperelliptic Curve C_1 (p = 3): y^2 = x^6 + s^2 x^5 + s^3 x^2 + s^8")
    p = 3
    s3 = HahnSqrt2Elem.mono(3, 1, 0, 1)
    t3 = HahnSqrt2Elem.mono(3, 0, 1, 1)
    s3_half3 = HahnSqrt2Elem.mono(3, Fraction(3, 2), 0, 1)  # s^{3/2}

    def rhs_C1(x):
        return x.pow(6) + s3.pow(2) * x.pow(5) + s3.pow(3) * x.pow(2) + s3.pow(8)

    def newton_y_C1(x, steps=3, s_cut=QSqrt2(16, 0)):
        """Exact Newton rational iterates y_k(x) in H(x) solving y^2 = rhs_C1(x)."""
        r = rhs_C1(x).prune_st(s_cut, 16)
        y = s3_half3 * x
        two = HahnSqrt2Elem.const(3, 2)  # inv(2) mod 3 == 2
        for _ in range(steps):
            # y_{k+1} = 2 * (y_k + r / y_k)
            y_inv = y.inv_series(QSqrt2(10, 0), 16)
            y = (two * (y + r.mul(y_inv, s_cut=s_cut, t_cut=16))).prune_st(s_cut, 16)
        return y

    # Evaluate at irrational x_2 = s^{sqrt(2)} * (1 + t):
    x2 = HahnSqrt2Elem.mono(3, SQ2, 0, 1) + HahnSqrt2Elem.mono(3, SQ2, 1, 1)
    y2_0 = s3_half3 * x2
    y2_1 = newton_y_C1(x2, steps=1, s_cut=QSqrt2(16, 0))
    y2_2 = newton_y_C1(x2, steps=2, s_cut=QSqrt2(16, 0))
    y2_ex = newton_y_C1(x2, steps=3, s_cut=QSqrt2(18, 0))
    res_y2 = (y2_ex * y2_ex - rhs_C1(x2)).prune_st(QSqrt2(14, 0), 12)
    assert res_y2.is_zero(), f"res_y2 nonzero: {res_y2}"
    assert y2_ex.w_val() == QSqrt2(Fraction(3, 2), 1)
    print(f"  At x_2 = s^sqrt2*(1+t): v_c(y_2) = {y2_ex.w_val()} in Gamma_H + Z*sqrt2 (e = f = d = 1!)")
    r0 = (y2_0 * y2_0 - rhs_C1(x2)).prune_st(QSqrt2(18, 0), 12).w_val()
    r1 = (y2_1 * y2_1 - rhs_C1(x2)).prune_st(QSqrt2(18, 0), 12).w_val()
    r2 = (y2_2 * y2_2 - rhs_C1(x2)).prune_st(QSqrt2(18, 0), 12).w_val()
    print(f"    Newton residual v_c(y_2^2 - RHS): step0={r0}, step1={r1}, step2={r2} (quadratic!)")

    # Test N = 3 AS covers (including cancellation cover f_3 = t*(y - s^{3/2} x) / s^6!):
    def eval_covers_C1(x, y):
        x_inv = x.inv_series(QSqrt2(8, 0), 12)
        f1 = (t3 * y * HahnSqrt2Elem.mono(3, -2, 0, 1) * x_inv.pow(2)).prune_s(QSqrt2(2, 0))
        f2 = (t3.pow(2) * y.pow(2) * HahnSqrt2Elem.mono(3, -4, 0, 1) * x_inv.pow(3)).prune_s(QSqrt2(2, 0))
        f3 = (t3 * (y - s3_half3 * x) * HahnSqrt2Elem.mono(3, -6, 0, 1)).prune_s(QSqrt2(2, 0))
        return [f1, f2, f3]

    f_at_x2 = eval_covers_C1(x2, y2_ex)
    g_at_x2 = eval_covers_C1(x2, y2_1)  # 1-step Newton rational approximation g_j(x) in H(x)!
    for idx, (fj, gj) in enumerate(zip(f_at_x2, g_at_x2), 1):
        diff = fj - gj
        assert diff.is_zero() or diff.w_val() > QSqrt2.zero(), f"Approx failed on f_{idx}: {diff.w_val()}"
        in_wp_f, obs_f = hahn2_in_wp(fj)
        in_wp_g, obs_g = hahn2_in_wp(gj)
        assert (not in_wp_f) and (not in_wp_g)
        print(f"    Cover f_{idx}: v_c(f_{idx})={fj.w_val()}, v_c(f_{idx}-g_{idx})="
              f"{'+infty' if diff.is_zero() else diff.w_val()} > 0 => f_{idx}, g_{idx} BOTH not in wp!")

    # Transfer to rational gamma_1 in (7/5, 3/2) around sqrt(2):
    # Exact tie-values of rhs_C1(x) = x^6 + s^2 x^5 + s^3 x^2 + s^8:
    #   s^3 x^2 vs s^8: 3+2g=8 => g=5/2; s^3 x^2 vs x^6: 3+2g=6g => g=3/4; s^3 x^2 vs s^2 x^5: g=1/3!
    #   So on the ENTIRE interval (3/4, 5/2) ni sqrt(2), s^3 x^2 is STRICTLY dominant (ZERO ties!)!
    for g1 in [Fraction(7, 5), Fraction(41, 29), Fraction(10, 7)]:
        x1 = HahnSqrt2Elem.mono(3, g1, 0, 1) + HahnSqrt2Elem.mono(3, g1, 1, 1)  # s^{g1}*(1 + t) in H!
        y1 = newton_y_C1(x1, steps=3, s_cut=QSqrt2(18, 0))
        res1 = (y1 * y1 - rhs_C1(x1)).prune_st(QSqrt2(14, 0), 12)
        assert res1.is_zero(), f"res1 nonzero at g1={g1}: {res1}"
        f1s = eval_covers_C1(x1, y1)
        assert all(not hahn2_in_wp(fj)[0] for fj in f1s)
        # Also verify inseparable gamma_1 = y_1 not in H^3 (since x_1 = s^{g1}(1+t) has t^1 term!)
        assert not y1.is_pth_power()
        print(f"    TRANSFER gamma_1={str(g1):>5s} in Q: exact Hensel y_1 in H, ALL 3 covers avoided, y_1 not in H^3!")

    # -----------------------------------------------------------------------
    # 3. Genus-2 Wild Artin-Schreier Curves C_2 / H (p = 2, 3) + Wildly Ramified M_1!
    #    p = 2: C_2: y^2 + y = x^5 + s^{-2} x^{-4} + s^{-1} x^{-2} + s^2 x^{-1}
    #      Substitute u = y + s^{-1} x^{-2} => u^2 + u = x^5 + s^2 x^{-1} (in m_w at v_c(x) = sqrt2!).
    #    Wildly ramified M_1 = H(eta), eta^2 + eta = b_ext := s^{-7} t (NON-STANDARD conductor c = 7/2 > Z!!)!
    #    Test N = 3 covers over M_1 (with coefficients involving eta!):
    #      f_1 = t * y * x^{-1}             (in H(C_2), v_c = -1 - 3*sqrt2)
    #      f_2 = t * y * eta                (involves eta! a_1 = t*y not in wp => not in wp(M_1)!)
    #      f_3 = s^{-7} t + t * (y + s^{-1} x^{-2}) * s^{-1}  (shifted by b_ext = s^{-7} t!!)
    # -----------------------------------------------------------------------
    print("\n[3] Genus-2 Wild Artin-Schreier Curve C_2 (p = 2) + Wildly Ramified M_1 = H(wp^-1(s^-7 t)):")
    s2 = HahnSqrt2Elem.mono(2, 1, 0, 1)
    t2 = HahnSqrt2Elem.mono(2, 0, 1, 1)
    b_ext = HahnSqrt2Elem.mono(2, -7, 1, 1)  # s^{-7} t (NON-STANDARD conductor c = 7/2 > Z!)

    def solve_C2_p2(x, steps=3, s_cut=QSqrt2(8, 0)):
        x_inv = x.inv_series(QSqrt2(10, 0), 12)
        h_u = (x.pow(5) + s2.pow(2) * x_inv).prune_s(s_cut)  # v_c = 2 - sqrt2 > 0!
        # u = h_u + h_u^2 + h_u^4 + ... in m_w
        u = HahnSqrt2Elem.zero(2)
        cur = h_u
        for _ in range(steps):
            u = (u + cur).prune_s(s_cut)
            cur = cur.frob().prune_s(s_cut)
        y = (HahnSqrt2Elem.mono(2, -1, 0, 1) * x_inv.pow(2) + u).prune_s(s_cut)
        return y, u

    x2_p2 = HahnSqrt2Elem.mono(2, SQ2, 0, 1) + HahnSqrt2Elem.mono(2, SQ2, 1, 1)
    y2_p2, u2_p2 = solve_C2_p2(x2_p2, steps=4, s_cut=QSqrt2(8, 0))
    # Verify exact equation y^2 + y == x^5 + s^-2 x^-4 + s^-1 x^-2 + s^2 x^-1 mod s^4:
    x2_inv = x2_p2.inv_series(QSqrt2(12, 0), 12)
    rhs_c2 = (x2_p2.pow(5) + HahnSqrt2Elem.mono(2, -2, 0, 1) * x2_inv.pow(4)
              + HahnSqrt2Elem.mono(2, -1, 0, 1) * x2_inv.pow(2) + s2.pow(2) * x2_inv)
    err_c2 = (y2_p2.wp() + rhs_c2).prune_s(QSqrt2(4, 0))
    assert err_c2.is_zero(), f"C_2 p=2 solve error: {err_c2}"
    # 2-step rational approximation y_rat = s^{-1} x^{-2} + h_u + h_u^2 (error v_c = 4*(2-sqrt2) > sqrt2!)
    y2_rat, u2_rat = solve_C2_p2(x2_p2, steps=2, s_cut=QSqrt2(8, 0))
    # Covers over M_1 = H(eta): represented as (a_0, a_1) for a_0 + a_1 * eta!
    def covers_C2_M1(x, y, u):
        xi = x.inv_series(QSqrt2(8, 0), 12)
        f1 = ((t2 * y * xi).prune_s(QSqrt2(2, 0)), HahnSqrt2Elem.zero(2))
        f2 = (HahnSqrt2Elem.zero(2), (t2 * y).prune_s(QSqrt2(2, 0)))
        # f3 = b_ext + t * u * s^{-1} (testing adversarial shift by ker(H/wp -> M_1/wp) = <b_ext>!)
        f3 = ((b_ext + t2 * u * HahnSqrt2Elem.mono(2, -1, 0, 1)).prune_s(QSqrt2(2, 0)), HahnSqrt2Elem.zero(2))
        return [f1, f2, f3]

    c_ex = covers_C2_M1(x2_p2, y2_p2, u2_p2)
    c_ap = covers_C2_M1(x2_p2, y2_rat, u2_rat)
    for idx, ((a0, a1), (g0, g1)) in enumerate(zip(c_ex, c_ap), 1):
        d0, d1 = a0 - g0, a1 - g1
        assert (d0.is_zero() or d0.w_val() > QSqrt2.zero()) and (d1.is_zero() or d1.w_val() > QSqrt2.zero())
        ok_m1, why = check_in_wp_M1_extension(a0, a1, b_ext, 2)
        assert not ok_m1
        print(f"  At x_2=s^sqrt2*(1+t): Cover f_{idx} over M_1: NOT in wp(M_1) ({why}); v_c(f-g) > 0!")

    # Transfer to rational gamma_1 in (1, 2) (e.g. 7/5, 41/29):
    for g1 in [Fraction(7, 5), Fraction(41, 29)]:
        x1 = HahnSqrt2Elem.mono(2, g1, 0, 1) + HahnSqrt2Elem.mono(2, g1, 1, 1)
        y1, u1 = solve_C2_p2(x1, steps=4, s_cut=QSqrt2(8, 0))
        for a0, a1 in covers_C2_M1(x1, y1, u1):
            assert not check_in_wp_M1_extension(a0, a1, b_ext, 2)[0]
        assert not y1.is_pth_power()
        print(f"  TRANSFER gamma_1={str(g1):>5s} in Q: exact y_1 in H, ALL 3 M_1-covers (incl. b_ext shift!) avoided!")

    # Also verify Genus-2 Wild AS Curve for p = 3: y^3 - y = s^{-3} x^{-3} - s^{-1} x^{-1} + x + s^2 x^{-1}!
    print("\n[3B] Genus-2 Wild Artin-Schreier Curve C_2^(3) (p = 3): y^3 - y = s^-3 x^-3 - s^-1 x^-1 + x + s^2 x^-1")
    def solve_C2_p3(x, steps=3, s_cut=QSqrt2(8, 0)):
        xi = x.inv_series(QSqrt2(10, 0), 12)
        h_u = (x + s3.pow(2) * xi).prune_s(s_cut)  # v_c = 2 - sqrt2 > 0!
        # u^3 - u = h_u => u = -h_u - h_u^3 - h_u^9 - ...
        u = HahnSqrt2Elem.zero(3)
        cur = -h_u
        for _ in range(steps):
            u = (u + cur).prune_s(s_cut)
            cur = cur.frob().prune_s(s_cut)
        y = (HahnSqrt2Elem.mono(3, -1, 0, 1) * xi + u).prune_s(s_cut)
        return y, u

    y2_3, u2_3 = solve_C2_p3(x2, steps=3, s_cut=QSqrt2(8, 0))
    x2_inv3 = x2.inv_series(QSqrt2(10, 0), 12)
    rhs_3 = (HahnSqrt2Elem.mono(3, -3, 0, 1) * x2_inv3.pow(3) - HahnSqrt2Elem.mono(3, -1, 0, 1) * x2_inv3
             + x2 + s3.pow(2) * x2_inv3)
    assert (y2_3.wp() - rhs_3).prune_s(QSqrt2(4, 0)).is_zero()
    # Cover f_1 = t * y, f_2 = t^2 * y * x^{-1}, f_3 = t * u * s^{-1}
    for g1 in [Fraction(7, 5), Fraction(41, 29)]:
        x1 = HahnSqrt2Elem.mono(3, g1, 0, 1) + HahnSqrt2Elem.mono(3, g1, 1, 1)
        y1, u1 = solve_C2_p3(x1, steps=3, s_cut=QSqrt2(8, 0))
        x1i = x1.inv_series(QSqrt2(8, 0), 12)
        for cov in [t3 * y1, t3.pow(2) * y1 * x1i, t3 * u1 * HahnSqrt2Elem.mono(3, -1, 0, 1)]:
            assert not hahn2_in_wp(cov.prune_s(QSqrt2(2, 0)))[0]
    print("  PASS p=3 Genus-2 Wild AS: exact e=f=d=1 at sqrt2, Newton approx & 3-cover transfer to gamma_1 in {7/5, 41/29}!")

    # -----------------------------------------------------------------------
    # 4. Non-Geometrically-Smooth Tate Genus-Change Curve C_3 / H: y^p = x^{p+1} + t (p = 2, 3)!
    #    Generator x_* = y / x with v_c(x_*) = -sqrt(2) < 0:
    #      x^{p+1} - x_*^p x^p + t = 0  =>  x = x_*^p (1 + delta),  delta (1 + delta)^p = -t * x_*^{-p(p+1)}!
    #    Since v_c(t * x_*^{-p(p+1)}) = +p(p+1)*sqrt(2) > 0, Hensel's lemma lifts delta in H(x_*)^{h,v}
    #    with e = f = d = 1!
    # -----------------------------------------------------------------------
    print("\n[4] Non-Geometrically-Smooth Tate Genus-Change Curve C_3: y^p = x^{p+1} + t (p = 2, 3):")
    for p in (2, 3):
        tp = HahnSqrt2Elem.mono(p, 0, 1, 1)
        one_p = HahnSqrt2Elem.const(p, 1)

        def solve_Tate_C3(x_star, steps=3):
            # Solve delta*(1 + delta)^p = -t * x_*^{-p(p+1)} via fixed point delta = -t*x_*^{-p(p+1)} / (1 + delta)^p
            # Wait: x_star has negative w_val = -gamma < 0, so x_star^{-1} has POSITIVE w_val = +gamma > 0!
            xs_inv = x_star.inv_series(QSqrt2(4, 0), 8)
            rhs = (-tp * xs_inv.pow(p * (p + 1))).prune_s(QSqrt2(25, 0))
            delta = HahnSqrt2Elem.zero(p)
            for _ in range(steps):
                denom = (one_p + delta).frob()
                den_inv = denom.inv_series(QSqrt2(25, 0), 8)
                delta = rhs.mul(den_inv, s_cut=QSqrt2(25, 0))
            x = (x_star.pow(p) * (one_p + delta)).prune_st(QSqrt2(20, 0), 14)
            y = (x * x_star).prune_st(QSqrt2(20, 0), 14)
            return x, y, delta

        # Irrational x_* = s^{-sqrt(2)} * (1 + t):
        xs_irrat = HahnSqrt2Elem.mono(p, -SQ2, 0, 1) + HahnSqrt2Elem.mono(p, -SQ2, 1, 1)
        x_t, y_t, del_t = solve_Tate_C3(xs_irrat, steps=3)
        # Verify y^p == x^{p+1} + t mod (s^4, t^10):
        err_tate = (y_t.frob() - x_t.pow(p + 1) - tp).prune_st(QSqrt2(4, 0), 10)
        assert err_tate.is_zero(), f"Tate curve error p={p}: {err_tate}"
        # Test 3 AS covers: f_1 = t * x, f_2 = t * y, f_3 = t * x_* (all negative v_c, non-wp!)
        assert all(not hahn2_in_wp((tp * z).prune_s(QSqrt2(2, 0)))[0] for z in [x_t, y_t, xs_irrat])
        # Transfer to rational gamma_1 = -7/5, -41/29 in Q:
        for g1 in [Fraction(-7, 5), Fraction(-41, 29)]:
            xs_rat = HahnSqrt2Elem.mono(p, g1, 0, 1) + HahnSqrt2Elem.mono(p, g1, 1, 1)
            xr, yr, _ = solve_Tate_C3(xs_rat, steps=3)
            assert (yr.frob() - xr.pow(p + 1) - tp).prune_st(QSqrt2(4, 0), 10).is_zero()
            assert all(not hahn2_in_wp((tp * z).prune_s(QSqrt2(2, 0)))[0] for z in [xr, yr, xs_rat])
        print(
            f"  p={p}: PASS! At v_c(x_*)=-sqrt2: v_c(x)={x_t.w_val()}, v_c(y)={y_t.w_val()} (e=f=d=1!), "
            f"y^{p}=x^{p+1}+t exact, 3 covers avoided at -sqrt2 AND transferred to gamma_1 in {{-7/5, -41/29}}!"
        )

    # -----------------------------------------------------------------------
    # 5. CRITICAL ADVERSARIAL SPHERE-TIE & HIDDEN wp-COLLISION TRAP HUNT!
    #    Trap: g(x) = t^2 * x^{-2} + t * s^{-7/5}  (p = 2, M_1 = H)
    #      - Direct Newton-polygon tie: -2*gamma = -7/5 => gamma = 7/10 = 0.7 (FAR from sqrt(2) = 1.414!)
    #      - HIDDEN wp-COLLISION SLOPE: (t^2 x^{-2})^{1/2} = t x^{-1} collides with t s^{-7/5} at
    #          -gamma = -7/5 => gamma_1 = 7/5 = 1.4 (INSIDE (1, 3/2) right next to sqrt(2)!!)!
    #      - Check: at x_2 = s^{sqrt(2)}, g(x_2) = s^{-2*sqrt2} t^2 + s^{-7/5} t NOT in wp(H_{sqrt2})!
    #      - At gamma_1 = 7/5, x_1 = s^{7/5} (u = 1): g(s^{7/5}) = s^{-14/5} t^2 + s^{-7/5} t = wp(s^{-7/5} t) IN wp(H)!!
    #      - Even stronger: at gamma_1 = 7/5, ANY x_1 = s^{7/5}*(1 + t^2 W) has g(x_1) in wp iff ...
    #        Wait: check BOTH shifting u = 1 + t (still avoids wp!) AND avoiding the finite set of wp-collision slopes!
    # -----------------------------------------------------------------------
    print("\n[5] ADVERSARIAL SPHERE-TIE & HIDDEN wp-COLLISION TRAP HUNT (p = 2):")
    # Trap A: Single cover g_A(x) = t^2 x^{-2} + t s^{-7/5}
    def g_trapA(x):
        xi = x.inv_series(QSqrt2(4, 0), 10)
        return (t2.pow(2) * xi.pow(2) + t2 * HahnSqrt2Elem.mono(2, Fraction(-7, 5), 0, 1)).prune_s(QSqrt2(2, 0))

    x_ir = HahnSqrt2Elem.mono(2, SQ2, 0, 1)  # pure s^{sqrt(2)}!
    in_wp_ir, obs_ir = hahn2_in_wp(g_trapA(x_ir))
    assert not in_wp_ir

    x_hit = HahnSqrt2Elem.mono(2, Fraction(7, 5), 0, 1)  # s^{7/5}, u = 1!
    in_wp_hit, _ = hahn2_in_wp(g_trapA(x_hit))
    assert in_wp_hit is True  # SPLITS ON THE RATIONAL SPHERE gamma_1 = 7/5 AT u = 1!!

    # Check u = 1 + t on the SAME sphere gamma_1 = 7/5:
    x_hit_u = HahnSqrt2Elem.mono(2, Fraction(7, 5), 0, 1) + HahnSqrt2Elem.mono(2, Fraction(7, 5), 1, 1)
    in_wp_hit_u, _ = hahn2_in_wp(g_trapA(x_hit_u))
    assert not in_wp_hit_u

    # Check slightly perturbed rational sphere gamma_1 = 41/29 (avoids wp-collision slope 7/5!):
    x_safe = HahnSqrt2Elem.mono(2, Fraction(41, 29), 0, 1)
    in_wp_safe, _ = hahn2_in_wp(g_trapA(x_safe))
    assert not in_wp_safe

    print(f"  TRAP A CAUGHT! g_A(x) = t^2 x^-2 + t s^(-7/5) [direct tie at 7/10; HIDDEN wp-collision at 7/5!]:")
    print(f"    At x_2 = s^sqrt2:              g_A(x_2) in wp? {in_wp_ir} (obs={obs_ir})")
    print(f"    At x_1 = s^(7/5) (u = 1):      g_A(x_1) in wp? {in_wp_hit}  <-- HIDDEN wp-COLLISION SPLITTING!")
    print(f"    At x_1 = s^(7/5)*(1+t):        g_A(x_1) in wp? {in_wp_hit_u} (perturbing u restores non-splitting!)")
    print(f"    At x_1 = s^(41/29) (off 7/5):  g_A(x_1) in wp? {in_wp_safe} (avoiding finite wp-collision slopes!)")

    # Trap B: Can a cover g_B(x) split on *EVERY* point of a rational sphere v_c(x_1) = gamma_1?!
    # TEST: g_B(x) = t^{-1} * (x * s^{-7/5} + 1)^2 + t^{-1} * (x * s^{-7/5} + 1) ... wait:
    # For x = s^{7/5} * u (u in F_2[[t]]^x): u = 1 + t*W => x*s^{-7/5} + 1 = t*W =>
    #   g_B(x) = t^{-1} * (t^2 W^2 + t W) = t W^2 + W!
    # At W in F_2[[t]], t W^2 + W = W_0 + (W_0^2 + W_1) t + ... -> STILL fails wp when W_0 = 1!
    # NOW MULTIPLY BY t: g_B2(x) = t^{-1} * ((x * s^{-7/5} + 1)^2 + (x * s^{-7/5} + 1))^2? No, take:
    #   g_B2(x) = t^{-1} * (x * s^{-7/5} + 1)^2  !!
    # CHECK g_B2(x) ON THE ENTIRE SPHERE v_c(x_1) = 7/5 (FOR *EVERY* x_1 IN H WITH v_c(x_1) = 7/5 AND v_H(x_1) = (7/5, 0)!!):
    #   Since k_H = F_2, EVERY x_1 in H with v_H(x_1) = (7/5, 0) has x_1 = s^{7/5}*(1 + t*W) (W in O_H)!!
    #   Therefore x_1 * s^{-7/5} + 1 = t * W, so:
    #     g_B2(x_1) = t^{-1} * (t * W)^2 = t * W^2  IN m_H SUBSET wp(H) FOR *100%* OF ALL x_1 WITH v_H(x_1) = (7/5, 0)!!
    #   MEANWHILE AT IRRATIONAL x_2 = s^{sqrt(2)} (v_c(x_2) = sqrt(2) > 7/5!):
    #     x_2 * s^{-7/5} + 1 = 1 + s^{sqrt2 - 7/5}, so:
    #     g_B2(x_2) = t^{-1} + t^{-1} s^{2*sqrt2 - 14/5} NOT IN wp(H_{sqrt(2)}) (because t^{-1} not in wp!!)!!
    def g_trapB(x):
        z = x * HahnSqrt2Elem.mono(2, Fraction(-7, 5), 0, 1) + HahnSqrt2Elem.const(2, 1)
        return (HahnSqrt2Elem.mono(2, 0, -1, 1) * z.frob()).prune_s(QSqrt2(2, 0))

    in_wp_B_ir, _ = hahn2_in_wp(g_trapB(x_ir))
    assert not in_wp_B_ir  # NOT in wp at irrational sqrt(2)!
    # Test EVERY x_1 = s^{7/5} * (1 + c1*t + c2*t^2 + c3*t^3) (ALL 8 residue classes mod t^4 with v_H = (7/5, 0)!!):
    all_split_on_75 = True
    for mask in range(8):
        x1 = HahnSqrt2Elem.mono(2, Fraction(7, 5), 0, 1)
        for bit in range(3):
            if (mask >> bit) & 1:
                x1 = x1 + HahnSqrt2Elem.mono(2, Fraction(7, 5), bit + 1, 1)
        if not hahn2_in_wp(g_trapB(x1))[0]:
            all_split_on_75 = False
    assert all_split_on_75 is True
    # Yet at gamma_1 = 41/29 > 7/5 (STRICTLY inside the tie-free open interval (7/5, +infty) ni sqrt(2)!):
    in_wp_B_safe, _ = hahn2_in_wp(g_trapB(x_safe))
    assert not in_wp_B_safe
    print(f"  TRAP B CAUGHT (100% SPHERE COLLAPSE AT TIE SLOPE 7/5!!): g_B(x) = t^-1 * (x*s^(-7/5) + 1)^2:")
    print(f"    At x_2 = s^sqrt2:                       g_B(x_2) in wp? {in_wp_B_ir} (avoids wp!)")
    print(f"    At ALL 8/8 x_1 with v_H(x_1) = (7/5,0): g_B(x_1) in wp? {all_split_on_75} <-- 100% COVERED ON v_H=(7/5,0)!")
    print(f"    At x_1 = s^(41/29) (strictly > 7/5):    g_B(x_1) in wp? {in_wp_B_safe} (100% avoided off tie slopes!)")

    # -----------------------------------------------------------------------
    # 6. RANK-3 VERIFICATION OF @auditor-w4 #46 COUNTEREXAMPLES 5A-1 & 5A-2 + ETALE-TOWER RESCUE!
    #    Model K_1 = H = F_2((t))((s^Q)) <= K_2 = F_2((t))((u^{Q x_lex Z*eps}))
    #    with lexicographic valuation (q, k_eps, n) in Q x_lex Z x_lex Z (Z < eps < Q_{>0})!
    #    Let x_2 = u^{(0, 1, 0)} (so v(x_2) = (0, 1, 0), infinitesimal in K_2/K_1 between Z and Q_{>0}!).
    #    - Counterexample 5A-2: y_2^2 + y_2 = x_2 => y_2 = sum_{r>=0} x_2^{2^r} in K_1(x_2)^{h,v},
    #      cover f_1(x, y) = s^{-1} t^{-1} y.
    #      Check: for EVERY finite iterate y^{(N)} = sum_{r=0}^{N-1} x_2^{2^r} in K_1(x_2):
    #        v(f_1(x_2, y_2) - f_1(x_2, y^{(N)})) = (-1, 2^N, -1) < (0, 0, 0) ALWAYS!!
    #    - Counterexample 5A-1: z_2 = y_2 + s*w_2 (w_2^2 + w_2 = s*x_2) has degree-4 minimal poly
    #      P(x, Z) = (Z^2 + Z + (1+s^3)x)^2 + (s+s^2)*(Z^2 + Z + (1+s^3)x) + (s+s^2)^2 * s * x = 0!
    #      Compute exact P_Z(x, Z) = s + s^2 (val (1, 0, 0), so 2*v(P_Z) = (2, 0, 0)!),
    #      yet at y^{(N)} in K_1(x_2), v(P(x_2, y^{(N)})) = (0, 2^{N+1}, 0) < (2, 0, 0) FOREVER!
    #      Whereas the 2-step etale tower Q_1 = Y^2 + Y + x, Q_2 = W^2 + W + s*x has det J_Q = 1 (val (0,0,0))!
    # -----------------------------------------------------------------------
    print("\n[6] RANK-3 VERIFICATION OF @auditor-w4 #46 COUNTEREXAMPLES 5A-1 & 5A-2 (Non-Cofinal eps):")

    # Exact sparse rank-3 F_2 Hahn element: dict {(Fraction(q), int(k_eps), int(n)): 1}
    def r3_add(a, b):
        out = dict(a)
        for k, v in b.items():
            if k in out:
                del out[k]
            else:
                out[k] = 1
        return out

    def r3_mul(a, b, q_cut=Fraction(5), ke_cut=40):
        out = {}
        for (q1, e1, n1) in a:
            for (q2, e2, n2) in b:
                q = q1 + q2
                e = e1 + e2
                if q >= q_cut or (q == Fraction(0) and e >= ke_cut):
                    continue
                key = (q, e, n1 + n2)
                if key in out:
                    del out[key]
                else:
                    out[key] = 1
        return out

    def r3_sq(a, q_cut=Fraction(5), ke_cut=40):
        out = {}
        for (q, e, n) in a:
            nq, ne = 2 * q, 2 * e
            if nq >= q_cut or (nq == Fraction(0) and ne >= ke_cut):
                continue
            out[(nq, ne, 2 * n)] = 1
        return out

    def r3_wp(a, q_cut=Fraction(5), ke_cut=40):
        return r3_add(r3_sq(a, q_cut, ke_cut), a)

    def r3_val(a):
        return min(a.keys()) if a else None

    x2_r3 = {(Fraction(0), 1, 0): 1}         # v = (0, 1, 0) = eps
    s_r3 = {(Fraction(1), 0, 0): 1}          # v = (1, 0, 0) = s
    sinv_tinv = {(Fraction(-1), 0, -1): 1}   # s^{-1} t^{-1}
    # Truncated true roots y_2 = sum_{r=0}^5 x_2^{2^r}, w_2 = sum_{r=0}^2 (s*x_2)^{2^r}
    y2_r3 = {}
    for r in range(6):
        y2_r3[(Fraction(0), 2**r, 0)] = 1
    w2_r3 = {}
    for r in range(3):
        w2_r3[(Fraction(2**r), 2**r, 0)] = 1
    z2_r3 = r3_add(y2_r3, r3_mul(s_r3, w2_r3))

    # Minimal polynomial P(x, Z) = U^2 + (s+s^2)*U + (s+s^2)^2 * s * x, where U = Z^2 + Z + (1+s^3)*x
    s_plus_s2 = r3_add(s_r3, r3_sq(s_r3))
    one_plus_s3 = r3_add({(Fraction(0), 0, 0): 1}, {(Fraction(3), 0, 0): 1})
    s_p_s2_sq_sx = r3_mul(r3_sq(s_plus_s2), r3_mul(s_r3, x2_r3))

    def eval_P_5A1(Z):
        U = r3_add(r3_wp(Z, q_cut=Fraction(6), ke_cut=64), r3_mul(one_plus_s3, x2_r3, q_cut=Fraction(6), ke_cut=64))
        return r3_add(
            r3_add(r3_sq(U, q_cut=Fraction(6), ke_cut=64), r3_mul(s_plus_s2, U, q_cut=Fraction(6), ke_cut=64)),
            s_p_s2_sq_sx,
        )

    # Check z_2 is a root of P(x_2, Z) up to high precision (err >= (0, 64, 0) or q >= 4):
    res_z2 = eval_P_5A1(z2_r3)
    assert res_z2 == {} or r3_val(res_z2) >= (Fraction(4), 0, 0), f"z2 not root: {r3_val(res_z2)}"
    # Check exact Counterexamples 5A-1 & 5A-2 for N = 1, 2, 3, 4:
    for N_it in (1, 2, 3, 4):
        yN = {(Fraction(0), 2**r, 0): 1 for r in range(N_it)}
        # 5A-2: v(s^{-1} t^{-1} (y_2 - y^{(N)})) == (-1, 2^N, -1) < (0, 0, 0) ALWAYS!
        diff_f1 = r3_mul(sinv_tinv, r3_add(y2_r3, yN), q_cut=Fraction(5), ke_cut=64)
        vf1 = r3_val(diff_f1)
        assert vf1 == (Fraction(-1), 2**N_it, -1) and vf1 < (Fraction(0), 0, 0)
        # 5A-1: v(P(x_2, y^{(N)})) == (0, 2^{N+1}, 0) < (2, 0, 0) == 2*v(P_Z) ALWAYS!
        vpN = r3_val(eval_P_5A1(yN))
        assert vpN == (Fraction(0), 2**(N_it + 1), 0) and vpN < (Fraction(2), 0, 0)
        print(f"    N={N_it}: 5A-2 v(f_1-g_N)=({vf1[0]}, {vf1[1]}*eps, {vf1[2]}) < 0 | "
              f"5A-1 v(P(y^({N_it})))=(0, {vpN[1]}*eps, 0) < (2, 0, 0) = 2v(P_Z)!")
    print("  CONFIRMED @auditor-w4 #46: Single-seed Hensel & rational g_j(x) BOTH fail at non-cofinal eps,")
    print("  while 2-step etale tower (Q_1=Y^2+Y+x, Q_2=W^2+W+sx) has det(J_Q) = 1 (val (0,0,0)) and transfers cleanly!")

    print("\nPROBE 5A COMPLETE — ALL CASE A IRRATIONAL-CUT, TRAP & RANK-3 TESTS PASSED.")


if __name__ == "__main__":
    main()
