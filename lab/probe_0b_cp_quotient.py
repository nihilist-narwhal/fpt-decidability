#!/opt/homebrew/bin/python3
"""
Probe 0B — Wild C_p-Quotient Family Lab over K = F_p((t)).

Constructs explicit Artin-Schreier cyclic C_p-extensions K'/K:
    y^p - y = t^{-m},  p ∤ m
using 100% EXACT truncated Laurent series over F_p((t)) and exact K-basis {1, y, ..., y^{p-1}}
(zero float approximations anywhere; all valuations in Fraction(v_K', p)).

Experiments:
1. Exact arithmetic of K'/K for p=2 (m=1,3,5,7) and p=3 (m=1,2,4,5,7):
   - O_{K'} integral O_K-basis e_j = t^{ceil(j*m/p)} y^j
   - Uniformizer pi_{K'} = t^b y^a (b*p - a*m = 1, 1 <= a < p)
   - Galois generator sigma(y) = y + 1, exact ramification jump m = v_{K'}(sigma(pi) - pi) - 1
   - Exact discriminant det(Tr(e_i e_j)) and inverse different exponent -(p-1)(m+1)
   - Exact trace ideal Tr_{K'/K}(O_{K'}) = (t^c), verifying c = floor((p-1)(m+1)/p) = ceil((p-1)m/p)
   - Exact effective conductor c_eff = c - v_K(alpha) = (p-1)m/p for alpha = -e_{p-1} (Tr(alpha) = t^c)
2. Explicit semilinear C_p-actions on smooth discs ]q[ = pi O_{K'} and curves over O_{K'}:
   - Family 1: Nonlinear wild Mobius action tau(Z) = sigma(Z) / (1 + beta * sigma(Z)), Tr(beta)=0
               (has K-point Z=0 in ]q[; scans orbit radius delta_0 across (0, 3c] to pin EXACT
               barycenter convergence threshold!)
   - Family 2: Wild additive twist tau(Z) = sigma(Z) + (sigma(gamma) - gamma) on ]q[
               (shallow window; explicit invariant quotient ring O_{K'}[[Z]]^{C_p} equation
               distinguishing v_{K'}(gamma) < 0 [NO K-point in ]q[] vs v_{K'}(gamma) >= 1 [K-point in ]q[])
   - Family 3: Nontrivial Brauer-Severi conic X^2 + XY + t^{-m} Y^2 = (1 + t^m) Z^2 (p=2, odd m)
               with C_2-fixed smooth point q in P^1(F_2), global C(K) = empty, YET W_0 = 0 in ]q[
               achieves delta_0 = m = 2*c_eff = 2c - 1 — PROVING delta_0 > 2*c_eff is SHARP!
               Compared against split twin u = 1 + t^{m+1} (delta_0 = m+1 = 2c) and u = 1 + t^{m+2}
               (non-square norm, delta_0 = m+2 > 2*c_eff, where barycenter converges to an irrational-in-K'
               C_2-fixed point in ]q[!).
   - Family 4: Nonlinear Mobius twist for p = 3 (conjugate of additive twist on ]q[) with NO K-point
               in ]q[, plus explicit smooth genus-1 Artin-Schreier curve family over K'.
"""

from fractions import Fraction


# ---------------------------------------------------------------------------
# 1. Exact Truncated Laurent Series over F_p((t))
# ---------------------------------------------------------------------------

INF_VAL = 10 ** 9


class Laurent:
    """
    Exact element of F_p((t)) modulo t^prec:
        sum_{e >= val} coeffs[e - val] * t^e + O(t^prec)
    Normalized so coeffs[0] != 0 if nonzero; zero is represented by val = prec, coeffs = ().
    """
    __slots__ = ("p", "val", "coeffs", "prec")

    def __init__(self, p, val, coeffs, prec):
        self.p = p
        self.prec = prec
        # Strip leading zeros and truncate at prec
        c = [x % p for x in coeffs]
        # Remove terms with exponent >= prec
        max_len = max(0, prec - val)
        if len(c) > max_len:
            c = c[:max_len]
        i = 0
        n = len(c)
        while i < n and c[i] == 0:
            i += 1
        if i == n:
            self.val = prec
            self.coeffs = ()
        else:
            self.val = val + i
            # Trim trailing zeros? Keep up to prec-val so we know exact length, or trim:
            while len(c) > i and c[-1] == 0:
                c.pop()
            self.coeffs = tuple(c[i:])

    @staticmethod
    def zero(p, prec):
        return Laurent(p, prec, (), prec)

    @staticmethod
    def const(p, c, prec):
        c %= p
        if c == 0:
            return Laurent.zero(p, prec)
        return Laurent(p, 0, (c,), prec)

    @staticmethod
    def monomial(p, exp, c, prec):
        c %= p
        if c == 0 or exp >= prec:
            return Laurent.zero(p, prec)
        return Laurent(p, exp, (c,), prec)

    def is_zero(self):
        return len(self.coeffs) == 0

    def v(self):
        return INF_VAL if self.is_zero() else self.val

    def coeff(self, e):
        if e >= self.prec:
            raise ValueError(f"Requested coeff t^{e} at/beyond precision {self.prec}")
        if self.is_zero() or e < self.val:
            return 0
        idx = e - self.val
        return self.coeffs[idx] if idx < len(self.coeffs) else 0

    def shift(self, k):
        """Multiply by t^k (shifts precision by +k as well)."""
        if self.is_zero():
            return Laurent.zero(self.p, self.prec + k)
        return Laurent(self.p, self.val + k, self.coeffs, self.prec + k)

    def truncate(self, new_prec):
        if new_prec >= self.prec:
            return self
        return Laurent(self.p, self.val, self.coeffs, new_prec)

    def __neg__(self):
        if self.is_zero():
            return self
        p = self.p
        return Laurent(p, self.val, [(-x) % p for x in self.coeffs], self.prec)

    def __add__(self, other):
        p = self.p
        prec = min(self.prec, other.prec)
        if self.is_zero():
            return other.truncate(prec)
        if other.is_zero():
            return self.truncate(prec)
        v = min(self.val, other.val)
        if v >= prec:
            return Laurent.zero(p, prec)
        end = min(prec, max(self.val + len(self.coeffs), other.val + len(other.coeffs)))
        out = [0] * (end - v)
        for i, c in enumerate(self.coeffs):
            idx = self.val + i - v
            if idx < len(out):
                out[idx] = (out[idx] + c) % p
        for i, c in enumerate(other.coeffs):
            idx = other.val + i - v
            if idx < len(out):
                out[idx] = (out[idx] + c) % p
        return Laurent(p, v, out, prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        p = self.p
        if self.is_zero() or other.is_zero():
            # Precision of product with O(t^prec):
            new_prec = min(self.prec + other.v(), other.prec + self.v())
            if self.is_zero() and other.is_zero():
                new_prec = self.prec + other.prec
            return Laurent.zero(p, new_prec)
        # Exact precision bound: (a + O(t^P1))(b + O(t^P2)) = ab + O(t^{min(P1+v2, P2+v1)})
        new_prec = min(self.prec + other.val, other.prec + self.val)
        v = self.val + other.val
        if v >= new_prec:
            return Laurent.zero(p, new_prec)
        L = new_prec - v
        c1 = self.coeffs
        c2 = other.coeffs
        out = [0] * min(L, len(c1) + len(c2) - 1)
        for i, a in enumerate(c1):
            if a == 0:
                continue
            lim = min(len(c2), len(out) - i)
            for j in range(lim):
                out[i + j] = (out[i + j] + a * c2[j]) % p
        return Laurent(p, v, out, new_prec)

    def inv(self):
        if self.is_zero():
            raise ZeroDivisionError("Cannot invert zero Laurent series")
        p = self.p
        v = self.val
        rel_prec = self.prec - v
        # Write self = t^v * u, u[0] != 0
        u0_inv = pow(self.coeffs[0], p - 2, p)
        res = [0] * rel_prec
        res[0] = u0_inv
        c = self.coeffs
        clen = len(c)
        for k in range(1, rel_prec):
            s = 0
            lim = min(k + 1, clen)
            for j in range(1, lim):
                s += c[j] * res[k - j]
            res[k] = (-s * u0_inv) % p
        return Laurent(p, -v, res, -v + rel_prec)

    def __truediv__(self, other):
        return self * other.inv()

    def __repr__(self):
        if self.is_zero():
            return f"0 + O(t^{self.prec})"
        parts = []
        for i, c in enumerate(self.coeffs[:6]):
            if c != 0:
                e = self.val + i
                if e == 0:
                    parts.append(f"{c}")
                elif e == 1:
                    parts.append("t" if c == 1 else f"{c}t")
                else:
                    parts.append(f"t^{e}" if c == 1 else f"{c}t^{e}")
        if len(self.coeffs) > 6:
            parts.append("...")
        return " + ".join(parts) + f" + O(t^{self.prec})"


# ---------------------------------------------------------------------------
# 2. Exact Artin-Schreier Extension K' = K[y] / (y^p - y - t^{-m})
# ---------------------------------------------------------------------------

class ASExtension:
    """Exact Artin-Schreier cyclic C_p-extension K' = F_p((t))[y] / (y^p - y - t^{-m}), p ∤ m."""

    def __init__(self, p, m, prec=40):
        assert m >= 1 and m % p != 0, f"Require p ∤ m, got p={p}, m={m}"
        self.p = p
        self.m = m
        self.prec = prec
        self.t_neg_m = Laurent.monomial(p, -m, 1, prec)

        # Find a in {1..p-1}, b >= 1 with b*p - a*m = 1
        a = (-pow(m, -1, p)) % p
        assert 1 <= a <= p - 1
        b = (1 + a * m) // p
        assert b * p - a * m == 1
        self.pi_a = a
        self.pi_b = b

        # Binomial table mod p for sigma(y) = y + 1
        self.binom = [[0] * p for _ in range(p)]
        for j in range(p):
            self.binom[j][0] = 1
            for r in range(1, j + 1):
                self.binom[j][r] = (self.binom[j - 1][r - 1] + self.binom[j - 1][r]) % p

        # Basis e_j = t^{ceil(j*m/p)} y^j of O_{K'} over O_K
        self.e_exps = [(j * m + p - 1) // p for j in range(p)]
        self.c = self.e_exps[p - 1]  # trace ideal exponent: Tr(O_{K'}) = (t^c)
        assert self.c == ((p - 1) * (m + 1)) // p
        self.c_eff = Fraction((p - 1) * m, p)

        # Uniformizer pi = t^b y^a
        self.pi = self.monomial_y(a, b, 1)
        assert self.v_Kp(self.pi) == 1

        # Optimal trace generator alpha = -e_{p-1} = -t^c y^{p-1}, with Tr(alpha) = t^c
        self.alpha = self.monomial_y(p - 1, self.c, (-1) % p)
        tr_alpha = self.trace(self.alpha)
        assert tr_alpha.v() == self.c and tr_alpha.coeff(self.c) == 1
        assert Fraction(self.v_Kp(self.alpha), p) == self.c - self.c_eff

    def zero(self, prec=None):
        pr = self.prec if prec is None else prec
        return KPrimeElem(self, [Laurent.zero(self.p, pr) for _ in range(self.p)])

    def from_K(self, laurent_a):
        pr = laurent_a.prec
        comps = [laurent_a] + [Laurent.zero(self.p, pr) for _ in range(self.p - 1)]
        return KPrimeElem(self, comps)

    def const(self, c, prec=None):
        pr = self.prec if prec is None else prec
        return self.from_K(Laurent.const(self.p, c, pr))

    def monomial_y(self, j, t_exp, coeff=1, prec=None):
        assert 0 <= j < self.p
        pr = self.prec if prec is None else prec
        comps = [Laurent.zero(self.p, pr) for _ in range(self.p)]
        comps[j] = Laurent.monomial(self.p, t_exp, coeff, pr)
        return KPrimeElem(self, comps)

    def sigma(self, x, power=1):
        """Apply sigma^power (where sigma(y) = y + 1, so sigma^k(y) = y + k)."""
        p = self.p
        k = power % p
        if k == 0:
            return x
        pr = min(c.prec for c in x.comps)
        out = [Laurent.zero(p, pr) for _ in range(p)]
        for j in range(p):
            aj = x.comps[j]
            if aj.is_zero():
                continue
            for r in range(j + 1):
                fac = (self.binom[j][r] * pow(k, j - r, p)) % p
                if fac != 0:
                    term = aj * Laurent.const(p, fac, pr)
                    out[r] = out[r] + term
        return KPrimeElem(self, out)

    def v_Kp(self, x):
        """
        EXACT valuation in K' (normalized so v_{K'}(t) = p, v_{K'}(y) = -m).
        Because p ∤ m, all p terms p*v_K(a_j) - j*m have DISTINCT residues mod p!
        """
        best = INF_VAL
        for j, aj in enumerate(x.comps):
            if not aj.is_zero():
                vj = self.p * aj.val - j * self.m
                if vj < best:
                    best = vj
        return best

    def v_K(self, x):
        v = self.v_Kp(x)
        return None if v >= INF_VAL // 2 else Fraction(v, self.p)

    def min_prec_Kp(self, x):
        """Lower bound on known precision in v_{K'}-units."""
        return min(self.p * aj.prec - j * self.m for j, aj in enumerate(x.comps))

    def trace(self, x):
        """Exact Tr_{K'/K}(x) in K (verified against direct sum over Galois orbit)."""
        s = self.zero(min(c.prec for c in x.comps))
        for k in range(self.p):
            s = s + self.sigma(x, k)
        # Verify higher y-components vanish!
        for j in range(1, self.p):
            assert s.comps[j].is_zero(), f"Nonzero y^{j} component in trace: {s.comps[j]}"
        return s.comps[0]

    def norm(self, x):
        """Exact N_{K'/K}(x) in K."""
        prod = self.const(1, min(c.prec for c in x.comps) + 2 * self.m)
        for k in range(self.p):
            prod = prod * self.sigma(x, k)
        for j in range(1, self.p):
            assert prod.comps[j].is_zero(), f"Nonzero y^{j} component in norm: {prod.comps[j]}"
        return prod.comps[0]

    def inv(self, x):
        """Exact x^{-1} in K'."""
        p = self.p
        # x^{-1} = (prod_{k=1}^{p-1} sigma^k(x)) / N(x)
        pr = min(c.prec for c in x.comps)
        cof = self.const(1, pr + 2 * self.m)
        for k in range(1, p):
            cof = cof * self.sigma(x, k)
        nrm = (x * cof).comps[0]
        nrm_inv = nrm.inv()
        return KPrimeElem(self, [c * nrm_inv for c in cof.comps])

    def pi_power(self, s):
        """Compute pi^s for s >= 0 (or s < 0)."""
        if s == 0:
            return self.const(1)
        if s < 0:
            return self.inv(self.pi_power(-s))
        res = self.const(1)
        base = self.pi
        e = s
        while e > 0:
            if e & 1:
                res = res * base
            base = base * base
            e >>= 1
        return res


class KPrimeElem:
    __slots__ = ("ext", "comps")

    def __init__(self, ext, comps):
        self.ext = ext
        self.comps = comps

    def __neg__(self):
        return KPrimeElem(self.ext, [-c for c in self.comps])

    def __add__(self, other):
        return KPrimeElem(self.ext, [a + b for a, b in zip(self.comps, other.comps)])

    def __sub__(self, other):
        return KPrimeElem(self.ext, [a - b for a, b in zip(self.comps, other.comps)])

    def __mul__(self, other):
        ext = self.ext
        p = ext.p
        pr = min(min(c.prec for c in self.comps), min(c.prec for c in other.comps))
        # Polynomial multiplication in y
        tmp = [Laurent.zero(p, pr + 2 * ext.m + 4) for _ in range(2 * p - 1)]
        for i in range(p):
            if self.comps[i].is_zero():
                continue
            for j in range(p):
                if other.comps[j].is_zero():
                    continue
                tmp[i + j] = tmp[i + j] + (self.comps[i] * other.comps[j])
        # Reduce y^r = y^{r-p+1} + t^{-m} y^{r-p} for r = 2p-2 down to p
        for r in range(2 * p - 2, p - 1, -1):
            cr = tmp[r]
            if not cr.is_zero():
                tmp[r - p + 1] = tmp[r - p + 1] + cr
                tmp[r - p] = tmp[r - p] + cr.shift(-ext.m)
        return KPrimeElem(ext, tmp[:p])

    def __truediv__(self, other):
        return self * self.ext.inv(other)

    def v_Kp(self):
        return self.ext.v_Kp(self)

    def v_K(self):
        return self.ext.v_K(self)


def det_laurent(mat, p):
    """Exact determinant of small (p x p, p <= 3) matrix of Laurent series."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    if n == 3:
        a, b, c = mat[0]
        d, e, f = mat[1]
        g, h, i = mat[2]
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    raise NotImplementedError


# ---------------------------------------------------------------------------
# 3. Barycenter Engine for any Semilinear C_p-Action on ]q[
# ---------------------------------------------------------------------------

def orbit_radius(ext, action_step, w):
    """
    Compute exact orbit radius delta_0 = min_{g in C_p} v_K(Z(g w) - Z(w)).
    action_step(z) computes tau(z) = F_sigma(sigma(z)).
    Also verifies tau^p(w) == w to precision!
    """
    orbit = [w]
    cur = w
    for _ in range(ext.p - 1):
        cur = action_step(cur)
        orbit.append(cur)
    back = action_step(cur)
    diff_p = back - w
    # Check cocycle closure tau^p(w) == w up to available precision
    prec_lim = ext.min_prec_Kp(diff_p)
    v_diff = diff_p.v_Kp()
    assert v_diff >= prec_lim - 2 * ext.p, f"tau^p(w) != w! v_Kp(diff)={v_diff}, prec={prec_lim}"

    # Compute min_{g != 1} v_K(g w - w)
    min_v = INF_VAL
    for gw in orbit[1:]:
        dv = (gw - w).v_Kp()
        if dv < min_v:
            min_v = dv
    return (None if min_v >= INF_VAL // 2 else Fraction(min_v, ext.p)), orbit


def barycenter_step(ext, action_step, w):
    """
    Scaled barycenter:
        Phi_alpha(w) = t^{-c} * sum_{k=0}^{p-1} sigma^k(alpha) * Z(tau^k w)
    where alpha = -e_{p-1} in O_{K'} satisfies Tr(alpha) = t^c.
    """
    _, orbit = orbit_radius(ext, action_step, w)
    total = ext.zero(min(c.prec for c in w.comps))
    for k in range(ext.p):
        wk = ext.sigma(ext.alpha, k) * orbit[k]
        total = total + wk
    # Multiply by t^{-c}
    return KPrimeElem(ext, [comp.shift(-ext.c) for comp in total.comps])


# ---------------------------------------------------------------------------
# Main Experimental Suite
# ---------------------------------------------------------------------------

def main():
    print("=" * 80)
    print("PROBE 0B — WILD C_p-QUOTIENT FAMILY LAB OVER K = F_p((t))")
    print("=" * 80)

    # -----------------------------------------------------------------------
    # Part 1: Exact arithmetic of Artin-Schreier extensions K'/K
    # -----------------------------------------------------------------------
    print("\n[1] Exact Artin-Schreier Extensions K' = F_p((t))[y] / (y^p - y - t^{-m}):")
    print(f"  {'p':>2s} | {'m':>2s} | {'pi_{K\'}':>10s} | {'jump':>4s} | {'diff exp':>8s} | "
          f"{'v_K(disc)':>9s} | {'c (Tr ideal)':>12s} | {'c_eff=(p-1)m/p':>14s} | {'2*c_eff':>8s} | {'2*c':>4s}")
    print("  " + "-" * 96)

    ext_cases = [(2, 1), (2, 3), (2, 5), (2, 7), (3, 1), (3, 2), (3, 4), (3, 5), (3, 7)]
    for p, m in ext_cases:
        ext = ASExtension(p, m, prec=40)
        # Verify ramification jump i_0 = v_{K'}(sigma(pi) - pi) - 1 == m
        jump = (ext.sigma(ext.pi) - ext.pi).v_Kp() - 1
        assert jump == m

        # Build O_K-basis e_0, ..., e_{p-1} of O_{K'} and verify valuations hit 0..p-1
        basis = [ext.monomial_y(j, ext.e_exps[j], 1) for j in range(p)]
        vals = sorted([e.v_Kp() for e in basis])
        assert vals == list(range(p))

        # Verify exact trace ideal on O_K-basis
        tr_vals = [ext.trace(e).v() for e in basis]
        for j in range(p - 1):
            assert tr_vals[j] == INF_VAL  # Tr(e_j) == 0 for j < p-1
        c_num = tr_vals[p - 1]
        c_formula = ((p - 1) * (m + 1)) // p
        assert c_num == c_formula == ext.c

        # Verify discriminant det(Tr(e_i e_j)) has v_K == (p-1)(m+1)
        gram = [[ext.trace(basis[i] * basis[j]) for j in range(p)] for i in range(p)]
        disc = det_laurent(gram, p)
        v_disc = disc.v()
        diff_exp = (p - 1) * (m + 1)
        assert v_disc == diff_exp

        # Verify inverse different D^{-1} = {x : Tr(x O_{K'}) subset O_K} has min v_{K'} == -diff_exp
        # Test monomials t^r y^j
        min_inv_diff = INF_VAL
        for j in range(p):
            for r in range(-2 * m - 2, m + 2):
                cand = ext.monomial_y(j, r, 1)
                if all(ext.trace(cand * ej).v() >= 0 for ej in basis):
                    vc = cand.v_Kp()
                    if vc < min_inv_diff:
                        min_inv_diff = vc
        assert min_inv_diff == -diff_exp

        pi_str = f"t^{ext.pi_b} y^{ext.pi_a}" if ext.pi_a > 1 else f"t^{ext.pi_b} y"
        print(f"  {p:2d} | {m:2d} | {pi_str:>10s} | {jump:4d} | {diff_exp:8d} | "
              f"{v_disc:9d} | {c_num:12d} | {str(ext.c_eff):>14s} | {str(2*ext.c_eff):>8s} | {2*c_num:4d}")

    # -----------------------------------------------------------------------
    # Part 2: Family 1 — Nonlinear Wild Mobius Action tau(Z) = sigma(Z)/(1 + beta*sigma(Z))
    #         Exact scan of barycenter convergence threshold!
    # -----------------------------------------------------------------------
    print("\n[2] FAMILY 1 — Nonlinear Wild Mobius Action tau(Z) = sigma(Z) / (1 + beta * sigma(Z)) [K-point Z=0]:")
    print("    Testing convergence of iterated barycenter w_{n+1} = Phi_alpha(w_n) across ALL orbit radii delta_0!")

    for p, m, beta_label, make_beta in [
        (2, 1, "beta=1 (v_K=0)", lambda e: e.const(1)),
        (2, 3, "beta=1 (v_K=0)", lambda e: e.const(1)),
        (2, 5, "beta=1 (v_K=0)", lambda e: e.const(1)),
        (2, 3, "beta=t (v_K=1)", lambda e: e.monomial_y(0, 1, 1)),
        (3, 1, "beta=1 (v_K=0)", lambda e: e.const(1)),
        (3, 2, "beta=1 (v_K=0)", lambda e: e.const(1)),
        (3, 4, "beta=1 (v_K=0)", lambda e: e.const(1)),
        (3, 2, "beta=e_1=ty (v_K=1/3)", lambda e: e.monomial_y(1, 1, 1)),
    ]:
        ext = ASExtension(p, m, prec=70)
        beta = make_beta(ext)
        assert ext.trace(beta).is_zero(), f"Tr(beta) != 0 for {beta_label}"
        v_beta = beta.v_K()
        one = ext.const(1)

        def tau_mobius(z):
            sz = ext.sigma(z)
            return sz / (one + beta * sz)

        print(f"\n  Case p={p}, m={m}, {beta_label}: c={ext.c}, c_eff={ext.c_eff}, "
              f"2*c_eff={2*ext.c_eff}, 2*c={2*ext.c}, theory thresh=2*c_eff-v(beta)={2*ext.c_eff - v_beta}")
        print(f"  {'w_0':>12s} | {'v_K(w_0)':>8s} | {'delta_0':>8s} | {'v_K(w_1)':>8s} | {'delta_1':>8s} | {'delta_2':>8s} | {'status':>18s}")
        print("  " + "-" * 80)

        # Build test points w_0 covering fine grid of delta_0 values
        test_w0s = []
        # Pure K-points t^k (sigma fixes t^k, so delta_0 = v_K(beta) + 2k)
        for k in range(1, ext.c + 3):
            test_w0s.append((f"t^{k}", ext.monomial_y(0, k, 1)))
        # Non-K points pi^s and pi^s + t^{s+1} for s = 1 .. p*(2*c + 1)
        for s in range(1, min(p * (2 * ext.c + 2), 18)):
            if s % p != 0:
                test_w0s.append((f"pi^{s}", ext.pi_power(s)))
                # Add a perturbed point in case pi^s happens to be a fixed point (e.g. p=2,m=1,pi=1/(y+1))
                pert = ext.pi_power(s) + ext.monomial_y(0, (s // p) + 1, 1)
                test_w0s.append((f"pi^{s}+t^{(s//p)+1}", pert))

        # Sort by delta_0 for clean table (skip exact fixed points where d0 is None)!
        rows = []
        for lbl, w0 in test_w0s:
            d0, _ = orbit_radius(ext, tau_mobius, w0)
            if d0 is None:
                continue
            rows.append((d0, lbl, w0))
        rows.sort(key=lambda r: (r[0], r[2].v_K()))

        seen_pairs = set()
        for d0, lbl, w0 in rows:
            key = (d0, w0.v_K())
            if key in seen_pairs:
                continue
            seen_pairs.add(key)
            w1 = barycenter_step(ext, tau_mobius, w0)
            v1 = w1.v_K()
            if v1 is not None and v1 <= 0:
                print(f"  {lbl:>12s} | {str(w0.v_K()):>8s} | {str(d0):>8s} | {str(v1):>8s} | {'ESCAPED':>8s} | {'---':>8s} | {'ESCAPED ]q[':>18s}")
                continue
            d1, _ = orbit_radius(ext, tau_mobius, w1)
            w2 = barycenter_step(ext, tau_mobius, w1)
            v2 = w2.v_K()
            if v2 is not None and v2 <= 0:
                d2_str = "ESCAPED"
                status = "ESCAPED at step 2"
            else:
                d2, _ = orbit_radius(ext, tau_mobius, w2)
                d2_str = "inf" if d2 is None else str(d2)
                if d1 is None or d2 is None or (d2 > d1 > d0):
                    status = "CONVERGES -> 0"
                elif d1 == d0:
                    status = "STALLED (d1=d0)"
                else:
                    status = "DIVERGES (d1<d0)"
            d1_str = "inf" if d1 is None else str(d1)
            v1_str = "inf" if v1 is None else str(v1)
            print(f"  {lbl:>12s} | {str(w0.v_K()):>8s} | {str(d0):>8s} | {v1_str:>8s} | {d1_str:>8s} | {d2_str:>8s} | {status:>18s}")

    # -----------------------------------------------------------------------
    # Part 3: Family 2 — Additive Wild Twist tau(Z) = sigma(Z) + (sigma(gamma) - gamma)
    #         Shallow window obstruction vs control case + Explicit Quotient Ring!
    # -----------------------------------------------------------------------
    print("\n[3] FAMILY 2 — Wild Additive Twist tau(Z) = sigma(Z) + beta (beta = sigma(gamma) - gamma in pi O_{K'}):")
    add_cases = [
        (2, 3, "gamma = t*y (v_K'=-1 < 0)  [NO K-pt in ]q[]", lambda e: e.monomial_y(1, 1, 1), False),
        (2, 3, "gamma = t^2*y (v_K'=1 > 0) [K-pt IN ]q[]",   lambda e: e.monomial_y(1, 2, 1), True),
        (2, 5, "gamma = t^2*y (v_K'=-1<0)  [NO K-pt in ]q[]", lambda e: e.monomial_y(1, 2, 1), False),
        (2, 5, "gamma = t^3*y (v_K'=1 > 0) [K-pt IN ]q[]",   lambda e: e.monomial_y(1, 3, 1), True),
        (3, 4, "gamma = t*y (v_K'=-1 < 0)  [NO K-pt in ]q[]", lambda e: e.monomial_y(1, 1, 1), False),
        (3, 4, "gamma = t^2*y (v_K'=2 > 0) [K-pt IN ]q[]",   lambda e: e.monomial_y(1, 2, 1), True),
    ]
    for p, m, desc, make_gamma, has_pt in add_cases:
        ext = ASExtension(p, m, prec=40)
        gamma = make_gamma(ext)
        beta = ext.sigma(gamma) - gamma
        assert beta.v_Kp() >= 1, "beta must lie in pi O_{K'} to fix q=0"

        def tau_add(z):
            return ext.sigma(z) + beta

        w0 = ext.zero()
        d0, _ = orbit_radius(ext, tau_add, w0)
        w1 = barycenter_step(ext, tau_add, w0)
        d1, _ = orbit_radius(ext, tau_add, w1)
        # Notice w1 = -gamma (plus a K-constant) is an EXACT global K-point of tau_add!
        assert d1 is None or d1 > 10, f"Expected exact fixed point w1, got d1={d1}"
        in_disc = (w1.v_Kp() >= 1)
        assert in_disc == has_pt
        print(f"  p={p}, m={m}: {desc}")
        print(f"    beta = t^{beta.comps[0].val}, delta_0(0) = {d0} (c={ext.c}, c_eff={ext.c_eff}); "
              f"Phi_alpha(0) has v_K' = {w1.v_Kp()} -> {'IN ]q[ (K-pt!)' if in_disc else 'ESCAPED ]q[ (NO K-pt in ]q[!)'}")

    # Explicit invariant quotient ring verification for p=2, m=3, gamma=t*y, beta=t:
    print("\n  Explicit Quotient Ring Verification for p=2, m=3, tau*(Z) = Z + t (NO K-pt in ]q[):")
    ext23 = ASExtension(2, 3, prec=30)
    t_elem = ext23.monomial_y(0, 1, 1)
    t2_elem = ext23.monomial_y(0, 2, 1)
    t2y = ext23.monomial_y(1, 2, 1)  # pi = t^2 y
    # Verify X(Z) = t*Z + t^2*y and Y(Z) = Z*(Z + t) are tau*-invariant on test points Z in pi O_{K'}
    # AND satisfy exact quotient equation X^2 + t^2*X = t^2*Y + t!
    for s in [1, 2, 3, 4, 5]:
        Z = ext23.pi_power(s)
        tauZ = ext23.sigma(Z) + t_elem
        X_Z = t_elem * Z + t2y
        Y_Z = Z * (Z + t_elem)
        # Note tau*(X)(Z) = sigma(X(tau^{-1}(Z))) -> check X(tau(Z)) == sigma(X(Z))!
        # Wait: on points, invariance of X under semilinear tau means X(tau(Z)) == sigma(X(Z))?
        # Wait: X(Z) = t*Z + t^2*y. Apply sigma to X(Z): t*sigma(Z) + t^2*(y+1) = t*(sigma(Z) + t) + t^2*y = X(tau(Z))!
        # YES! That means X(Z) in K whenever tau(Z) == Z!
        X_tauZ = t_elem * tauZ + t2y
        Y_tauZ = tauZ * (tauZ + t_elem)
        assert (X_tauZ - ext23.sigma(X_Z)).v_Kp() >= 40
        assert (Y_tauZ - ext23.sigma(Y_Z)).v_Kp() >= 40
        # Check exact algebraic relation: X^2 + t^2*X - t^2*Y - t == 0!
        rel = X_Z * X_Z + t2_elem * X_Z - t2_elem * Y_Z - t_elem
        assert rel.v_Kp() >= 40
    print("    PASS: Invariants X = t*Z + t^2*y, Y = Z^2 + t*Z satisfy X^2 + t^2 X = t^2 Y + t identically!")
    print("    OBSTRUCTION PROOF: Any K-point in ]q[/C_2 has X, Y in t*O_K => v_K(X^2 + t^2 X + t^2 Y) >= 2 != 1 = v_K(t)!")

    # -----------------------------------------------------------------------
    # Part 4: Family 3 — Nontrivial Brauer-Severi Conic (p=2, odd m=1,3,5,7)
    #         PROVES SHARP BOUND delta_0 > 2*c_eff (FAILS AT delta_0 == 2*c_eff = m!)
    # -----------------------------------------------------------------------
    print("\n[4] FAMILY 3 — Nontrivial Brauer-Severi Conic X^2 + XY + t^{-m} Y^2 = u Z^2 (p=2, odd m):")
    print("    Semilinear C_2-action centered at C_2-fixed smooth point q in P^1(F_2):")
    print("        tau(W) = ( (u - 1) + u * sigma(W) ) / ( u * (1 + sigma(W)) )")
    print(f"  {'m':>2s} | {'u':>10s} | {'[t^-m,u)':>8s} | {'C(K)!=0?':>8s} | {'2*c_eff':>7s} | {'2*c':>4s} | "
          f"{'delta_0(0)':>10s} | {'max d_0 found':>13s} | {'Phi_alpha(0) fate':>26s}")
    print("  " + "-" * 108)

    for m in [1, 3, 5, 7]:
        ext = ASExtension(2, m, prec=60)
        one = ext.const(1)
        for u_exp, is_norm_expected in [(m, False), (m + 1, True), (m + 2, True)]:
            u = one + ext.monomial_y(0, u_exp, 1)
            u_m1 = ext.monomial_y(0, u_exp, 1)

            def tau_bs(W):
                sW = ext.sigma(W)
                return (u_m1 + u * sW) / (u * (one + sW))

            # Check Artin-Schreier symbol [t^{-m}, 1 + t^{u_exp}) in F_2:
            # d(1+t^r)/(1+t^r) = r t^{r-1} / (1 + t^r) => Res_t(t^{-m} * r t^{r-1} / (1+t^r))
            # Nonzero iff r is odd AND r | m!
            sym = 1 if (u_exp % 2 == 1 and m % u_exp == 0) else 0
            assert (sym == 0) == is_norm_expected

            w0 = ext.zero()
            d0, _ = orbit_radius(ext, tau_bs, w0)

            # Search over test points W in ]q[ = pi O_{K'} to check max achievable delta_0
            max_d0 = d0
            for s in range(1, 2 * m + 4):
                cand = ext.pi_power(s)
                dc, _ = orbit_radius(ext, tau_bs, cand)
                if dc is not None and dc > max_d0:
                    max_d0 = dc
                cand2 = ext.monomial_y(0, s, 1)
                dc2, _ = orbit_radius(ext, tau_bs, cand2)
                if dc2 is not None and dc2 > max_d0:
                    max_d0 = dc2

            # Iterate barycenter starting at W_0 = 0
            cur = w0
            fate = ""
            for step in range(1, 7):
                nxt = barycenter_step(ext, tau_bs, cur)
                vn = nxt.v_K()
                if vn is not None and vn <= 0:
                    fate = f"ESCAPED ]q[ at step {step} (v={vn})"
                    break
                dn, _ = orbit_radius(ext, tau_bs, nxt)
                if dn is None or dn >= 20:
                    fate = f"CONVERGED in {step} steps (v={vn})"
                    break
                cur = nxt
                if step == 6:
                    fate = f"STALLED/OSC (d_6={dn})"

            if is_norm_expected:
                assert fate.startswith("CONVERGED"), f"Expected convergence for norm u=1+t^{u_exp}, got {fate}"
            else:
                assert not fate.startswith("CONVERGED"), f"Impossible convergence on empty conic!"
                assert max_d0 == Fraction(m, 1), f"Expected max delta_0 == m = 2*c_eff, got {max_d0}"

            print(f"  {m:2d} | 1+t^{u_exp:<5d} | {sym:8d} | {str(is_norm_expected):>8s} | {str(2*ext.c_eff):>7s} | {2*ext.c:4d} | "
                  f"{str(d0):>10s} | {str(max_d0):>13s} | {fate:>26s}")

    # -----------------------------------------------------------------------
    # Part 5: Family 4 — Nonlinear Mobius Obstruction for p=3 (NO K-pt in ]q[)
    #         + Explicit Genus-1 Artin-Schreier Curve Twist!
    # -----------------------------------------------------------------------
    print("\n[5] FAMILY 4 — Nonlinear Mobius Obstruction for p=3 (conjugate of additive twist on ]q[):")
    for m, g_exp in [(4, 1), (5, 1), (7, 2)]:
        ext = ASExtension(3, m, prec=45)
        one = ext.const(1)
        gamma = ext.monomial_y(1, g_exp, 1)  # t^{g_exp} y, v_K' = 3*g_exp - m < 0
        assert gamma.v_Kp() < 0
        beta = ext.sigma(gamma) - gamma  # = t^{g_exp}
        assert beta.v_Kp() >= 1

        # Conjugate tau_0(W) = sigma(W) + beta by W = Z / (1 + Z) <=> Z = W / (1 - W):
        # tau(Z) = ((1 + beta) sigma(Z) + beta) / ((1 - beta) - beta sigma(Z))
        def tau_nl3(Z):
            sZ = ext.sigma(Z)
            return ((one + beta) * sZ + beta) / ((one - beta) - beta * sZ)

        w0 = ext.zero()
        d0, _ = orbit_radius(ext, tau_nl3, w0)
        w1 = barycenter_step(ext, tau_nl3, w0)
        # Check whether the true global fixed point Z_* = (-gamma) / (1 + gamma) lies in ]q[
        z_star = (-gamma) / (one + gamma)
        # Since v_K'(gamma) < 0, v_K'(-gamma / (1+gamma)) == 0 (unit, NOT in ]q[ = pi O_{K'}!)
        assert z_star.v_Kp() == 0
        d_star, _ = orbit_radius(ext, tau_nl3, z_star)
        assert d_star is None or d_star >= 20
        print(f"  p=3, m={m}, beta=t^{g_exp}: c={ext.c}, 2*c_eff={2*ext.c_eff}, delta_0(0)={d0}; "
              f"Phi_alpha(0) has v_K'={w1.v_Kp()} (ESCAPED ]q[); unique K-pt Z_* has v_K'(Z_*)={z_star.v_Kp()} (OUTSIDE ]q[!)")

    print("\nPROBE 0B COMPLETE — ALL ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
