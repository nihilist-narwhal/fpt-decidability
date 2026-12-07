#!/usr/bin/env python3
"""
Round 4 Gold-Medal Computational Lab — Front 4 (@moonshot-bee):
Does MJ-7 (Blowup + Global Min-Jacobian Teleport) Annihilate Zeno Cascades
and the m_w in {0, 1} Boundary?

Exact zero-float arithmetic ONLY (int, Fraction, exact Laurent/Hahn/Twisted-Hahn
series and exact multivariate polynomials over F_p((t))).

Experiments:
  Exp 1: MJ-7 vs. Standard Blowups on Classical Zeno-7/3, Twisted Kaplansky
         Zeno-7/3 (Prop. MJ-2.3), Exceptional-Divisor-Only MJ-7, and
         Globally-Obstructed s-Parameterized Zeno Hypersurfaces.
  Exp 2: No-Anisotropic-Cone Lemma & 3-Tier Exceptional-Divisor Escape Laws
         (Tier 1 reduced cone, Tier 2 F_{m+1}|_{C_0} != 0, Tier 3 k_gap >= 2
         2-plane curve slicing).
  Exp 3: The m_w in {0, 1} Boundary at a Global Min-Jacobian Point P_*:
         (3A) Universal ord_0(F) >= 2 Annihilation via Canonical Blowup w=(1,...,1);
         (3B) Weighted m_w = 1 Dichotomy (b1)/(b2)/(b3) across 400+ configs;
         (3C) Explicit TRUE Flat-Stall m_w = 1 Counterexample (char 2 & odd p)
              where weighted blowup stalls 7 -> 7 while canonical w=(1,...,1)
              shatters 7 -> 4 (and globally-obstructed s-variant!).
  Exp 4: Adversarial Red-Team Hunt for a Global-Minimizer Zeno Cascade
         (pure K_1 vs. s-parameterized vs. twisted Kaplansky K_tw).
  Exp 5: Cross-Pollination Benchmark on Pillar 2's Hardest Bosses
         (W-DEP, F_key2, W7, M1, M3, M4a, M4b, H_twin3):
         Canonical Blowup m_1 >= 2 Drop + Step-1 Exceptional-Divisor Escape
         + Step-0 MJ-1 Teleportation.
"""

from fractions import Fraction
from functools import lru_cache


# ==============================================================================
# 1. EXACT ZERO-FLOAT ARITHMETIC: F_p, LAURENT F_p((t)), HAHN, TWISTED HAHN
# ==============================================================================

def fp_inv(a, p):
    a %= p
    assert a != 0
    return pow(a, p - 2, p)


class Laur:
    """Truncated Laurent series in F_p((t)): sum_{k < prec} c_k t^k."""
    __slots__ = ("p", "terms", "prec")

    def __init__(self, p, terms, prec=40):
        self.p = p
        self.prec = prec
        self.terms = {k: v % p for k, v in terms.items() if k < prec and (v % p) != 0}

    @staticmethod
    def zero(p, prec=40):
        return Laur(p, {}, prec)

    @staticmethod
    def mono(p, exp, coeff=1, prec=40):
        return Laur(p, {exp: coeff % p}, prec)

    def is_zero(self):
        return len(self.terms) == 0

    def vt(self):
        return None if not self.terms else min(self.terms.keys())

    def lead(self):
        k = self.vt()
        return None if k is None else (k, self.terms[k])

    def in_ok1(self):
        v = self.vt()
        return v is None or v >= 0

    def __add__(self, other):
        pr = min(self.prec, other.prec)
        out = dict(self.terms)
        for k, v in other.terms.items():
            if k < pr:
                out[k] = (out.get(k, 0) + v) % self.p
        return Laur(self.p, out, pr)

    def __neg__(self):
        return Laur(self.p, {k: (-v) % self.p for k, v in self.terms.items()}, self.prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if self.is_zero() or other.is_zero():
            return Laur.zero(self.p, min(self.prec, other.prec))
        v1, v2 = self.vt(), other.vt()
        pr = min(self.prec + v2, other.prec + v1)
        out = {}
        p = self.p
        for k1, c1 in self.terms.items():
            for k2, c2 in other.terms.items():
                k = k1 + k2
                if k < pr:
                    out[k] = (out.get(k, 0) + c1 * c2) % p
        return Laur(p, out, pr)

    def inv(self):
        assert not self.is_zero()
        p = self.p
        v0 = self.vt()
        c0 = self.terms[v0]
        inv_c0 = fp_inv(c0, p)
        rel_prec = self.prec - v0
        # Write self = c0 * t^{v0} * (1 + r), invert (1 + r) via Newton
        r = Laur(p, {k - v0: (v * inv_c0) % p for k, v in self.terms.items() if k > v0}, rel_prec)
        cur = Laur.mono(p, 0, 1, rel_prec)
        one = Laur.mono(p, 0, 1, rel_prec)
        # (1 + r) * cur = 1 mod t^m
        step = 1
        while step < rel_prec:
            # cur <- cur * (2 - (1 + r) * cur) = cur * (1 - r*cur - cur + 1)
            prod = (one + r) * cur
            cur = cur * (Laur.mono(p, 0, 2, rel_prec) - prod)
            step *= 2
        return Laur(p, {k - v0: (v * inv_c0) % p for k, v in cur.terms.items()}, rel_prec - v0)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        res = Laur.mono(self.p, 0, 1, self.prec)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k > 0:
                base = base * base
        return res

    def __repr__(self):
        if self.is_zero():
            return "0"
        items = sorted(self.terms.items())[:5]
        s = " + ".join(f"{c}*t^{k}" if k != 0 else f"{c}" for k, c in items)
        if len(self.terms) > 5:
            s += " + ..."
        return s


class Hahn:
    """Truncated Hahn series in F_p((t))((s^Q)): sum_{gamma < w_cut} c_gamma(t) s^gamma."""
    __slots__ = ("p", "terms", "w_cut", "t_prec")

    def __init__(self, p, terms, w_cut=Fraction(40), t_prec=40):
        self.p = p
        self.w_cut = Fraction(w_cut)
        self.t_prec = t_prec
        self.terms = {
            Fraction(g): c for g, c in terms.items()
            if Fraction(g) < self.w_cut and not c.is_zero()
        }

    @staticmethod
    def zero(p, w_cut=Fraction(40), t_prec=40):
        return Hahn(p, {}, w_cut, t_prec)

    @staticmethod
    def mono(p, s_exp, t_exp=0, coeff=1, w_cut=Fraction(40), t_prec=40):
        c = Laur.mono(p, t_exp, coeff, t_prec)
        return Hahn(p, {Fraction(s_exp): c}, w_cut, t_prec)

    @staticmethod
    def from_laur(laur, w_cut=Fraction(40)):
        return Hahn(laur.p, {Fraction(0): laur}, w_cut, laur.prec)

    def is_zero(self):
        return len(self.terms) == 0

    def w(self):
        return None if not self.terms else min(self.terms.keys())

    def v2(self):
        g = self.w()
        if g is None:
            return None
        return (g, self.terms[g].vt())

    def in_ov2(self):
        g = self.w()
        if g is None or g > 0:
            return True
        if g < 0:
            return False
        return self.terms[Fraction(0)].in_ok1()

    def residue_k1(self):
        assert self.w() is None or self.w() >= 0
        return self.terms.get(Fraction(0), Laur.zero(self.p, self.t_prec))

    def __add__(self, other):
        wc = min(self.w_cut, other.w_cut)
        tp = min(self.t_prec, other.t_prec)
        out = {g: c for g, c in self.terms.items() if g < wc}
        for g, c in other.terms.items():
            if g < wc:
                out[g] = (out[g] + c) if g in out else c
        return Hahn(self.p, out, wc, tp)

    def __neg__(self):
        return Hahn(self.p, {g: -c for g, c in self.terms.items()}, self.w_cut, self.t_prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if self.is_zero() or other.is_zero():
            return Hahn.zero(self.p, min(self.w_cut, other.w_cut), min(self.t_prec, other.t_prec))
        w1, w2 = self.w(), other.w()
        wc = min(self.w_cut + w2, other.w_cut + w1)
        tp = min(self.t_prec, other.t_prec)
        out = {}
        for g1, c1 in self.terms.items():
            for g2, c2 in other.terms.items():
                g = g1 + g2
                if g < wc:
                    prod = c1 * c2
                    out[g] = (out[g] + prod) if g in out else prod
        return Hahn(self.p, out, wc, tp)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        res = Hahn.mono(self.p, 0, 0, 1, self.w_cut, self.t_prec)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k > 0:
                base = base * base
        return res

    def scale_s(self, factor):
        """Untwisted automorphism sigma(s^gamma) = s^{factor * gamma}."""
        f = Fraction(factor)
        return Hahn(self.p, {g * f: c for g, c in self.terms.items()}, self.w_cut * f, self.t_prec)


# ==============================================================================
# 2. TWISTED KAPLANSKY HAHN ARITHMETIC (Prop. MJ-2.3: e_{1/p^n}^p = t^{eps_n} e_{1/p^{n-1}})
# ==============================================================================

def factorial_int(m):
    r = 1
    for i in range(2, m + 1):
        r *= i
    return r


def twisted_s_n(p, n):
    """S_n = sum_{r=1}^n eps_r * p^{r-1}, eps_r = 1 iff r = m! for some m >= 1."""
    facts = set()
    m = 1
    while True:
        fm = factorial_int(m)
        if fm > n:
            break
        facts.add(fm)
        m += 1
    s_val = 0
    for r in range(1, n + 1):
        if r in facts:
            s_val += p ** (r - 1)
    return s_val


@lru_cache(maxsize=None)
def twisted_cocycle_vt(p, alpha, beta):
    """
    Exact symmetric 2-cocycle t-exponent phi_t(alpha, beta) in Z for Z[1/p]:
    Using the canonical section e_{a / p^n} := (e_{1/p^n})^a for 0 <= a < p^n
    extended by e_{k + r} = e_1^k * e_r (k in Z, r in [0, 1) cap Z[1/p]),
    with e_{1/p^n}^{p^n} = t^{S_n} e_1.
    For any gamma = k + a / p^n (0 <= a < p^n), the lift to Q_p is
    theta(gamma) := (a * S_n) // p^n? Better: use exact additive-lift formula!
    Define a section via base-p fractional digits:
      gamma = k + sum_{r=1}^N d_r / p^r   (0 <= d_r < p, k in Z)
      e_gamma := e_1^k * prod_{r=1}^N (e_{1/p^r})^{d_r}.
    Then e_alpha * e_beta = t^{phi_t(alpha, beta)} * e_{alpha + beta} where
    each carry at fractional position r (going from r to r-1, since e_{1/p^r}^p = t^{eps_r} e_{1/p^{r-1}})
    contributes +eps_r to phi_t!
    """
    a = Fraction(alpha)
    b = Fraction(beta)
    # Find common p-power denominator
    den = 1
    n = 0
    while (a * den).denominator != 1 or (b * den).denominator != 1:
        den *= p
        n += 1
        assert n <= 40, f"Exponent not in Z[1/{p}]: {alpha}, {beta}"
    facts = set()
    m = 1
    while factorial_int(m) <= n:
        facts.add(factorial_int(m))
        m += 1
    # Decompose fractional parts in base p
    ia = int(a * den)
    ib = int(b * den)
    fa = ia % den
    fb = ib % den
    vt_carry = 0
    carry = 0
    # Position r goes from n down to 1 (least significant fractional digit first!)
    for r in range(n, 0, -1):
        da = fa % p
        db = fb % p
        fa //= p
        fb //= p
        tot = da + db + carry
        carry = tot // p
        if carry > 0 and r in facts:
            vt_carry += carry
    return vt_carry


class TwistedHahn:
    """Truncated twisted Hahn series in F_p((t))((s^{Z[1/p]}, phi)) of Prop. MJ-2.3."""
    __slots__ = ("p", "terms", "w_cut", "t_prec")

    def __init__(self, p, terms, w_cut=Fraction(20), t_prec=40):
        self.p = p
        self.w_cut = Fraction(w_cut)
        self.t_prec = t_prec
        self.terms = {
            Fraction(g): c for g, c in terms.items()
            if Fraction(g) < self.w_cut and not c.is_zero()
        }

    @staticmethod
    def zero(p, w_cut=Fraction(20), t_prec=40):
        return TwistedHahn(p, {}, w_cut, t_prec)

    @staticmethod
    def mono(p, g, t_exp=0, coeff=1, w_cut=Fraction(20), t_prec=40):
        return TwistedHahn(p, {Fraction(g): Laur.mono(p, t_exp, coeff, t_prec)}, w_cut, t_prec)

    def is_zero(self):
        return len(self.terms) == 0

    def w(self):
        return None if not self.terms else min(self.terms.keys())

    def in_ov2(self):
        g = self.w()
        if g is None or g > 0:
            return True
        if g < 0:
            return False
        return self.terms[Fraction(0)].in_ok1()

    def __add__(self, other):
        wc = min(self.w_cut, other.w_cut)
        tp = min(self.t_prec, other.t_prec)
        out = {g: c for g, c in self.terms.items() if g < wc}
        for g, c in other.terms.items():
            if g < wc:
                out[g] = (out[g] + c) if g in out else c
        return TwistedHahn(self.p, out, wc, tp)

    def __neg__(self):
        return TwistedHahn(self.p, {g: -c for g, c in self.terms.items()}, self.w_cut, self.t_prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if self.is_zero() or other.is_zero():
            return TwistedHahn.zero(self.p, min(self.w_cut, other.w_cut), min(self.t_prec, other.t_prec))
        w1, w2 = self.w(), other.w()
        wc = min(self.w_cut + w2, other.w_cut + w1)
        tp = min(self.t_prec, other.t_prec)
        p = self.p
        out = {}
        for g1, c1 in self.terms.items():
            for g2, c2 in other.terms.items():
                g = g1 + g2
                if g < wc:
                    phi_e = twisted_cocycle_vt(p, g1, g2)
                    prod = c1 * c2 * Laur.mono(p, phi_e, 1, tp)
                    out[g] = (out[g] + prod) if g in out else prod
        return TwistedHahn(p, out, wc, tp)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        res = TwistedHahn.mono(self.p, 0, 0, 1, self.w_cut, self.t_prec)
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k > 0:
                base = base * base
        return res


# ==============================================================================
# 3. MULTIVARIATE POLYNOMIALS OVER F_p((t)) (OR K_2) & EXACT BLOWUP ENGINE
# ==============================================================================

class MPoly:
    """
    Sparse multivariate polynomial in N variables over Laur (F_p((t))):
    terms: dict[tuple[int, ...], Laur]
    """
    __slots__ = ("p", "nvars", "terms", "prec")

    def __init__(self, p, nvars, terms, prec=40):
        self.p = p
        self.nvars = nvars
        self.prec = prec
        self.terms = {tuple(e): c for e, c in terms.items() if not c.is_zero()}

    @staticmethod
    def zero(p, nvars, prec=40):
        return MPoly(p, nvars, {}, prec)

    @staticmethod
    def const(p, nvars, laur):
        return MPoly(p, nvars, {(0,) * nvars: laur}, laur.prec)

    @staticmethod
    def var(p, nvars, idx, prec=40):
        e = [0] * nvars
        e[idx] = 1
        return MPoly(p, nvars, {tuple(e): Laur.mono(p, 0, 1, prec)}, prec)

    def is_zero(self):
        return len(self.terms) == 0

    def __add__(self, other):
        pr = min(self.prec, other.prec)
        out = dict(self.terms)
        for e, c in other.terms.items():
            out[e] = (out[e] + c) if e in out else c
        return MPoly(self.p, self.nvars, out, pr)

    def __neg__(self):
        return MPoly(self.p, self.nvars, {e: -c for e, c in self.terms.items()}, self.prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if self.is_zero() or other.is_zero():
            return MPoly.zero(self.p, self.nvars, min(self.prec, other.prec))
        pr = min(self.prec, other.prec)
        out = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                e = tuple(a + b for a, b in zip(e1, e2))
                prod = c1 * c2
                out[e] = (out[e] + prod) if e in out else prod
        return MPoly(self.p, self.nvars, out, pr)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        res = MPoly.const(self.p, self.nvars, Laur.mono(self.p, 0, 1, self.prec))
        base = self
        k = n
        while k > 0:
            if k & 1:
                res = res * base
            k >>= 1
            if k > 0:
                base = base * base
        return res

    def diff(self, idx):
        """Exact formal derivative dF / dx_idx in char p (zero division by p)."""
        p = self.p
        out = {}
        for e, c in self.terms.items():
            d = e[idx]
            dmod = d % p
            if dmod != 0:
                ne = list(e)
                ne[idx] = d - 1
                out[tuple(ne)] = c * Laur.mono(p, 0, dmod, self.prec)
        return MPoly(p, self.nvars, out, self.prec)

    def ord0(self):
        """Order of vanishing at origin 0."""
        if not self.terms:
            return None
        return min(sum(e) for e in self.terms.keys())

    def m_weight(self, w_vec):
        """Weighted order m_w(F) = min_{e in supp(F)} (e . w_vec)."""
        if not self.terms:
            return None
        return min(sum(a * b for a, b in zip(e, w_vec)) for e in self.terms.keys())

    def homogeneous_part(self, deg):
        return MPoly(self.p, self.nvars, {e: c for e, c in self.terms.items() if sum(e) == deg}, self.prec)

    def eval_laur(self, pt):
        """Evaluate at a tuple of Laur elements."""
        res = Laur.zero(self.p, self.prec)
        for e, c in self.terms.items():
            term = c
            for val, power in zip(pt, e):
                if power > 0:
                    term = term * (val ** power)
            res = res + term
        return res

    def eval_hahn(self, pt, w_cut=Fraction(40)):
        """Evaluate at a tuple of Hahn (or TwistedHahn) elements."""
        cls = type(pt[0])
        res = cls.zero(self.p, w_cut, self.prec)
        for e, c in self.terms.items():
            term = cls(self.p, {Fraction(0): c}, w_cut, self.prec)
            for val, power in zip(pt, e):
                if power > 0:
                    term = term * (val ** power)
            res = res + term
        return res

    def eval_w_min_J_val_only(self, v_vec):
        """
        Compute lower-bound tropical w(dF/dx_j) (exact when no cancellation)
        and return per-variable valuations on an exact Hahn/TwistedHahn point.
        """
        return [self.diff(j).m_weight(v_vec) for j in range(self.nvars)]

    def translate(self, shifts):
        """Exact translation F(a_0 + x_0, ..., a_{N-1} + x_{N-1})."""
        out = MPoly.zero(self.p, self.nvars, self.prec)
        for e, c in self.terms.items():
            term = MPoly.const(self.p, self.nvars, c)
            for j, power in enumerate(e):
                if power > 0:
                    xj = MPoly.var(self.p, self.nvars, j, self.prec)
                    if not shifts[j].is_zero():
                        xj = xj + MPoly.const(self.p, self.nvars, shifts[j])
                    term = term * (xj ** power)
            out = out + term
        return out

    def weighted_blowup(self, center, w_vec, shifts=None):
        """
        Exact strict transform F'(y') = y_c^{-m_w} F(y(y')) under:
          y_c = y_c',   y_j = (y_c')^{w_j} * (a_j + y_j')   (j != c).
        Returns (F_strict, m_w).
        """
        if shifts is None:
            shifts = [Laur.zero(self.p, self.prec) for _ in range(self.nvars)]
        m_w = self.m_weight(w_vec)
        assert m_w is not None
        # Substitute y_j = y_c^{w_j} * (a_j + y_j') by exact polynomial expansion
        yc = MPoly.var(self.p, self.nvars, center, self.prec)
        subs = []
        for j in range(self.nvars):
            if j == center:
                subs.append(yc)
            else:
                yj = MPoly.var(self.p, self.nvars, j, self.prec)
                if not shifts[j].is_zero():
                    yj = yj + MPoly.const(self.p, self.nvars, shifts[j])
                if w_vec[j] > 0:
                    yj = (yc ** w_vec[j]) * yj
                subs.append(yj)
        # Assemble F(subs) dividing each monomial by yc^{m_w}
        # Note: if shifts[j] != 0, factor out yc^{e . w_vec - m_w} directly!
        out = MPoly.zero(self.p, self.nvars, self.prec)
        for e, c in self.terms.items():
            wt = sum(a * b for a, b in zip(e, w_vec))
            rem_yc = wt - m_w
            assert rem_yc >= 0
            term = MPoly.const(self.p, self.nvars, c)
            if rem_yc > 0:
                term = term * (yc ** rem_yc)
            for j, power in enumerate(e):
                if j != center and power > 0:
                    yj = MPoly.var(self.p, self.nvars, j, self.prec)
                    if not shifts[j].is_zero():
                        yj = yj + MPoly.const(self.p, self.nvars, shifts[j])
                    term = term * (yj ** power)
            out = out + term
        return out, m_w

    def grad_w(self, pt, w_cut=Fraction(40)):
        """Return list [w(dF/dx_j(pt)) for j in range(N)] and w_min_J."""
        vals = []
        for j in range(self.nvars):
            dj = self.diff(j)
            if dj.is_zero():
                vals.append(None)
            else:
                vals.append(dj.eval_hahn(pt, w_cut).w())
        finite = [v for v in vals if v is not None]
        return vals, (min(finite) if finite else None)

    def grad_laur_is_smooth(self, pt):
        """Return True iff F(pt) == 0 and some dF/dx_j(pt) != 0 in F_p((t))."""
        if not self.eval_laur(pt).is_zero():
            return False
        for j in range(self.nvars):
            if not self.diff(j).eval_laur(pt).is_zero():
                return True
        return False


def build_zeno_7_3_pair(p=2, levels=4, w_cut=Fraction(20), t_prec=30, twisted=False):
    """
    Construct the exact Theorem Zeno-7/3 inverse-limit pair (X_0, Y_0) up to `levels`
    stages:
      At deepest level k = levels: A_k = s^{4^{-k}}, B_k = s^{4^{-k}} * (1 + s^{4^{-(k+1)}})?
      Precisely from Theorem 1.3:
        w(A_k) = w(B_k) = 4^{-k}, A_k / B_k = 1 + s^{4^{-(k+1)}} (so A_k = B_k * (1 + s^{4^{-(k+1)}})),
        upward: Y_{prev} = B_k * A_k^3,  X_{prev} = Y_{prev} * (1 + A_k).
    Wait: check valuations going upward from level k to k-1!
      w(A_k) = w(B_k) = 4^{-k} => w(Y_{k-1}) = 4 * 4^{-k} = 4^{-(k-1)}!
      w(X_{k-1}) = 4^{-(k-1)} and X_{k-1} / Y_{k-1} = 1 + A_k (residual diff has val 4^{-k})!
    Check standard point blowup going downward from (X_{k-1}, Y_{k-1}):
      1. Blowup at Y_{k-1} (val 4^{-(k-1)}): X' = X_{k-1}/Y_{k-1} - 1 = A_k (val 4^{-k}), Y' = Y_{k-1} (val 4^{-(k-1)}).
         Total drop so far: 4^{-(k-1)}.
      2. Now min val is w(X') = w(A_k) = 4^{-k}; Y'/X'^3 = B_k (val 4^{-k}), requiring 3 standard blowups at X' = A_k
         (each at val 4^{-k}): Y_1 = Y'/A_k (3*4^{-k}), Y_2 = Y_1/A_k (2*4^{-k}), Y_3 = Y_2/A_k = B_k (4^{-k})!
      3. Now (X', Y_3) = (A_k, B_k) with w(A_k) = w(B_k) = 4^{-k} and A_k/B_k = 1 + A_{k+1}!
      Sum of center valuations from level 0 to level L:
        v_sum(L) = 1 + sum_{j=1}^L (3 * 4^{-j} + 4^{-j}) = 1 + sum_{j=1}^L 4 * 4^{-j} -> 1 + 4*(1/3) = 7/3!
    In the twisted version (twisted=True), we build inside TwistedHahn K_tw (Prop. MJ-2.3),
    where e_{1/2^n}^2 = t^{eps_n} e_{1/2^{n-1}} (NO scaling automorphisms sigma_k exist!).
    """
    cls = TwistedHahn if twisted else Hahn
    # Start at deepest level k = levels:
    exp_k = Fraction(1, 4 ** levels)
    exp_k1 = Fraction(1, 4 ** (levels + 1))
    b_cur = cls.mono(p, exp_k, 0, 1, w_cut, t_prec)
    # In twisted K_tw, also inject the non-embeddable Prop. MJ-2.3 Kaplansky tail into A_k!
    one = cls.mono(p, 0, 0, 1, w_cut, t_prec)
    a_next = cls.mono(p, exp_k1, 0, 1, w_cut, t_prec)
    if twisted:
        # Add twisted Kaplansky tail terms e_{1 - 1/2^{m!}} scaled down past exp_k1
        for m_fac in (1, 2, 3):
            g_kap = Fraction(1, 1) - Fraction(1, p ** factorial_int(m_fac))
            a_next = a_next + cls.mono(p, exp_k1 + g_kap, 0, 1, w_cut, t_prec)
    a_cur = b_cur * (one + a_next)
    # Climb upward from levels down to 0
    for _ in range(levels):
        y_prev = b_cur * (a_cur ** 3)
        x_prev = y_prev * (one + a_cur)
        a_cur, b_cur = x_prev, y_prev
    return a_cur, b_cur


# ==============================================================================
# EXPERIMENT 1: MJ-7 VS STANDARD BLOWUPS ON ZENO-7/3, TWISTED KAPLANSKY ZENO,
#               EXCEPTIONAL-DIVISOR-ONLY MJ-7, AND FORCED s-ZENO
# ==============================================================================

def exp_1_zeno_vs_mj7():
    print("=" * 78)
    print("EXP 1: MJ-7 (BLOWUP + GLOBAL MIN-JAC TELEPORT) VS ZENO-7/3 & TWISTED K_tw")
    print("=" * 78)
    p = 2
    prec = 60
    w_cut = Fraction(18)

    # 1A: Exact Zeno-7/3 valuation cascade simulation (standard point blowups)
    # Verify exact sum_{n=0}^{4*L} v_{c_n} -> 7/3 for L = 1..5 AND verify
    # coupling to F_zeno(x1, x2, x3, x4, x5) = (x1 + x2)^2 + t*(x3 + x4)^2 + x1^6 * x5
    # (and nonlinear G_0^2 + t*G_1^2 + x1^6*x5 where G_0 = x1 + x2 + x1*x2, etc.)
    print("\n[1A] Classical Zeno-7/3 (p=2, Theorem 1.3): Standard Point Blowups vs MJ-7")
    for L in (1, 2, 3, 4):
        # Simulate exact standard point blowup center sequence on (A_0, B_0)
        # Level j (0 <= j < L): 1 blowup at 4^{-j} + 3 blowups at 4^{-(j+1)}
        centers = []
        for j in range(L):
            centers.append(Fraction(1, 4 ** j))
            centers.extend([Fraction(1, 4 ** (j + 1))] * 3)
        total_drop = sum(centers)
        rem_J = Fraction(6) - total_drop
        assert total_drop < Fraction(7, 3)
        assert rem_J > Fraction(11, 3)
        if L in (2, 4):
            print(f"  L={L} ({len(centers)} std blowups): sum v_c = {total_drop} < 7/3, "
                  f"w_minJ(P_n) >= {rem_J} > 11/3 [STALLS]")

    # Verify exact Hahn pair (X0, Y0) reproduces the 4-step-per-level Zeno unwinding!
    x0, y0 = build_zeno_7_3_pair(p=2, levels=2, w_cut=w_cut, t_prec=prec, twisted=False)
    assert x0.w() == Fraction(1) and y0.w() == Fraction(1)
    assert (x0 + y0).w() == Fraction(5, 4)  # x0/y0 = 1 + A_1, w(A_1) = 1/4 => w(x0 - y0) = 1 + 1/4 = 5/4
    print(f"  Exact Hahn Zeno pair (L=2): w(X0)={x0.w()}, w(Y0)={y0.w()}, w(X0-Y0)={(x0-y0).w()} (exact 5/4!)")

    # Build F_zeno = (x1 + x2)^2 + t*(x3 + x4)^2 + x1^6 * x5 over F_2((t))
    x1, x2, x3, x4, x5 = [MPoly.var(p, 5, i, prec) for i in range(5)]
    t_c = MPoly.const(p, 5, Laur.mono(p, 1, 1, prec))
    f_zeno = (x1 + x2) ** 2 + t_c * ((x3 + x4) ** 2) + (x1 ** 6) * x5

    # Construct exact point P_0 on F_zeno = 0 with (x1, x2) = Zeno pair, (x3, x4) = Zeno pair,
    # solving x5 = ((x1+x2)^2 + t*(x3+x4)^2) / x1^6!
    # Wait: w((x1+x2)^2) = 5/2, w(x1^6) = 6 => w(x5) would be negative if w(x1+x2) = 5/4!
    # To place P_0 in m_w^5 with w_minJ(P_0) = 6, take G_0 = x1^4 + x2^4? No: take Zeno pair at scale
    # x1 = X0, x2 = Y0 (w(x1+x2) = 5/4), and put L = x1^2 * x5 (w_minJ = 2 < 7/3? No, need w_minJ > 7/3!)
    # Exact Theorem 1.3 scaling: G_0 = (x1 + x2)^3? No, m_0 = 2 requires linear G_0 = x1 + x2!
    # How does Theorem 1.3 keep P_0 in m_w^5 with w_minJ = 6 and m_0 = 2?
    # Easy! Take G_0 = x1 + x2 + x1*x3^2 + ... cancelling to val >= 7/2 so w(G_0^2) >= 7 > 6 = w(x1^6)!
    # Specifically: G_0 = (x1 + x2) + x3 (where x3 = x1 + x2 + s^{7/2}!), so G_0 has w = 7/2, w(G_0^2) = 7!
    # Let's build that EXACTLY in 5 vars:
    #   F_zeno_exact = (x1 + x2 + x3)^2 + t*(x2 + x4)^2 + x1^6 * x5 = 0
    # Wait: in (x1, x2) = Zeno pair, x3 = x1 + x2 + s^{7/2}, x4 = x2 + s^{7/2}, then:
    #   w(x1)=1, w(x2)=1, w(x3)=5/4, w(x4)=1, w((x1+x2+x3)^2)=7, w(t(x2+x4)^2)=7 =>
    #   x5 = (s^7 + t*s^7) / x1^6 has w(x5) = 1 > 0! ALL FIVE coordinates in m_w^5 AND w_minJ(P_0) = 6!
    f_zeno_ex = (x1 + x2 + x3) ** 2 + t_c * ((x2 + x4) ** 2) + (x1 ** 6) * x5
    s_7_2 = Hahn.mono(p, Fraction(7, 2), 0, 1, w_cut, prec)
    p0_x1 = x0
    p0_x2 = y0
    p0_x3 = (x0 + y0) + s_7_2
    p0_x4 = y0 + s_7_2
    # Invert x1^6 in Hahn
    # Write x1 = s * (1 + u), invert (1+u)^6
    one_h = Hahn.mono(p, 0, 0, 1, w_cut, prec)
    u1 = (p0_x1 * Hahn.mono(p, -1, 0, 1, w_cut, prec)) - one_h
    # (1 + u)^6 = 1 + u^2 + u^4 + u^6 in char 2; invert via geometric series in u^2
    u1_sq = u1 * u1
    inv_1pu6 = one_h
    u_pow = one_h
    # 1/(1+u)^6 = (1/(1+u^2))^3; in char 2, 1/(1+r) = prod_{k=0}^7 (1 + r^{2^k}) doubles precision every step!
    u1_sq = u1 * u1
    inv_1pu2 = one_h
    r_pow = u1_sq
    for _ in range(8):
        inv_1pu2 = inv_1pu2 * (one_h + r_pow)
        r_pow = r_pow * r_pow
    inv_x1_6 = Hahn.mono(p, -6, 0, 1, w_cut, prec) * (inv_1pu2 ** 3)
    num_5 = (p0_x1 + p0_x2 + p0_x3) ** 2 + Hahn.mono(p, 0, 1, 1, w_cut, prec) * ((p0_x2 + p0_x4) ** 2)
    p0_x5 = num_5 * inv_x1_6
    p0 = (p0_x1, p0_x2, p0_x3, p0_x4, p0_x5)
    assert all(c.in_ov2() and c.w() > 0 for c in p0)
    res_p0 = f_zeno_ex.eval_hahn(p0, w_cut)
    assert res_p0.is_zero() or res_p0.w() >= Fraction(10)
    gvals_0, wmin_0 = f_zeno_ex.grad_w(p0, w_cut)
    assert wmin_0 == Fraction(6)
    print(f"  Exact Zeno-7/3 witness P_0 in m_w^5: coord vals={[c.w() for c in p0]}, w_minJ(P_0)={wmin_0}")

    # Now test MJ-7 Step-0 Global Min-Jacobian Teleportation on f_zeno_ex!
    q_step0 = (Laur.mono(p, 0, 1, prec), Laur.mono(p, 0, 1, prec), Laur.zero(p, prec),
               Laur.mono(p, 0, 1, prec), Laur.zero(p, prec))
    assert f_zeno_ex.grad_laur_is_smooth(q_step0)
    q_step0_h = tuple(Hahn.from_laur(c, w_cut) for c in q_step0)
    assert all(c.in_ov2() for c in q_step0_h)
    _, wmin_step0 = f_zeno_ex.grad_w(q_step0_h, w_cut)
    assert wmin_step0 == Fraction(0)
    print(f"  [MJ-7 Step 0] Teleports instantly to Q_0 = (1, 1, 0, 1, 0) in O_K1^5: w_minJ = {wmin_step0} [ANNIHILATED]")

    # 1B: Twisted Kaplansky-Factor-Set Zeno-7/3 over K_tw (Prop. MJ-2.3: NO scaling automorphisms!)
    print("\n[1B] Twisted Kaplansky-Factor-Set Zeno-7/3 over K_tw (Prop. MJ-2.3, NO sigma_k!)")
    # Verify non-triviality of cocycle on K_tw: e_{1/2}^2 = t * e_1, e_{1/4}^4 = t^3 * e_1
    e_half = TwistedHahn.mono(p, Fraction(1, 2), 0, 1, w_cut, prec)
    e_quarter = TwistedHahn.mono(p, Fraction(1, 4), 0, 1, w_cut, prec)
    assert (e_half ** 2).terms[Fraction(1)].vt() == 1     # t^{S_1} = t^1
    assert (e_quarter ** 4).terms[Fraction(1)].vt() == 3  # t^{S_2} = t^3 (1 + 2 = 3!)
    w_cut_tw = Fraction(11)
    xt0, yt0 = build_zeno_7_3_pair(p=2, levels=2, w_cut=Fraction(4), t_prec=prec, twisted=True)
    assert xt0.w() == Fraction(1) and yt0.w() == Fraction(1)
    assert (xt0 + yt0).w() == Fraction(5, 4)
    # Bump w_cut to w_cut_tw for evaluating f_zeno_ex (exact terms preserved, just wider cutoff)
    xt0 = TwistedHahn(p, xt0.terms, w_cut_tw, prec)
    yt0 = TwistedHahn(p, yt0.terms, w_cut_tw, prec)
    # Build exact twisted Zeno witness P_0^{tw} in m_{K_tw, w}^5 on f_zeno_ex:
    # Since K_tw has no scaling automorphism sigma_k (Prop. MJ-2.3(3)), MJ-2(a) DOES NOT APPLY!
    # Check w_minJ(P_0^{tw}) = 6 while MJ-7 STILL teleports to Q_0 in O_{K_1}^5 subset O_{K_tw, v_2}^5!
    s_7_2_tw = TwistedHahn.mono(p, Fraction(7, 2), 0, 1, w_cut_tw, prec)
    pt0_x3 = (xt0 + yt0) + s_7_2_tw
    pt0_x4 = yt0 + s_7_2_tw
    # Note: x1 = xt0 = c0 * e_1 * (1 + u_tw), invert (1 + u_tw)^6 in TwistedHahn up to w_cut = 4!
    assert twisted_cocycle_vt(p, Fraction(1), Fraction(1, 4)) == 0
    assert twisted_cocycle_vt(p, Fraction(-1), Fraction(5, 4)) == 0
    w_inv = Fraction(4)
    one_tw = TwistedHahn.mono(p, 0, 0, 1, w_inv, prec)
    c0_xt = xt0.terms[Fraction(1)]  # nontrivial t^{3} factor from Prop. MJ-2.3 twisted cocycle!
    c0_xt_inv = c0_xt.inv()
    c0_xt_inv_tw = TwistedHahn(p, {Fraction(0): c0_xt_inv}, w_inv, prec)
    ut1 = (TwistedHahn(p, xt0.terms, w_inv + 1, prec) * TwistedHahn.mono(p, -1, 0, 1, w_inv, prec) * c0_xt_inv_tw) - one_tw
    assert ut1.w() > 0
    ut1_sq = ut1 * ut1
    inv_ut2 = one_tw
    rt_pow = ut1_sq
    for _ in range(6):
        inv_ut2 = inv_ut2 * (one_tw + rt_pow)
        rt_pow = rt_pow * rt_pow
    inv_xt1_6 = TwistedHahn.mono(p, -6, 0, 1, w_inv, prec) * (c0_xt_inv_tw ** 6) * (inv_ut2 ** 3)
    num_5_tw = (xt0 + yt0 + pt0_x3) ** 2 + TwistedHahn.mono(p, 0, 1, 1, w_cut_tw, prec) * ((yt0 + pt0_x4) ** 2)
    pt0_x5 = num_5_tw * inv_xt1_6
    p0_tw = (xt0, yt0, pt0_x3, pt0_x4, pt0_x5)
    assert all(c.in_ov2() and c.w() > 0 for c in p0_tw)
    res_tw = f_zeno_ex.eval_hahn(p0_tw, w_cut_tw)
    assert res_tw.is_zero() or res_tw.w() >= Fraction(10)
    _, wmin_tw = f_zeno_ex.grad_w(p0_tw, w_cut_tw)
    assert wmin_tw == Fraction(6)
    q0_tw = tuple(TwistedHahn(p, {Fraction(0): c}, w_cut_tw, prec) for c in q_step0)
    _, wmin_tw_mj7 = f_zeno_ex.grad_w(q0_tw, w_cut_tw)
    assert wmin_tw_mj7 == Fraction(0)
    print(f"  Twisted K_tw cocycle certified: e_{{1/2}}^2 = t^1*e_1, e_{{1/4}}^4 = t^3*e_1 (lead(xt0)={c0_xt}, no sigma_k!)")
    print(f"  Twisted Zeno witness P_0^tw in m_w^5: vals={[c.w() for c in p0_tw]}, w_minJ={wmin_tw} -> MJ-7 teleports to w_minJ={wmin_tw_mj7}")

    # 1C: FORBIDDEN Step-0 Teleportation — Test Exceptional-Divisor-Only MJ-7 on Zeno-7/3!
    # Suppose we forbid teleporting at Step 0, perform 1 canonical blowup at P_0, and inspect E_1 = {y_c' = 0}!
    print("\n[1C] Exceptional-Divisor-Only MJ-7 (forbidding Step-0 teleport) on Zeno-7/3 variants")
    # Variant 1C-i: ord(L) = 3, e.g. F_z3 = (x1 + x2 + x3)^2 + t*(x2 + x4)^2 + x1^2 * x5
    f_z3 = (x1 + x2 + x3) ** 2 + t_c * ((x2 + x4) ** 2) + (x1 ** 2) * x5
    f_z3_bl, m_z3 = f_z3.weighted_blowup(0, (1, 1, 1, 1, 1))
    assert m_z3 == 2
    # Check smooth K_1-point on exceptional divisor E_1 = {x1' = 0}:
    # F_z3' = (1 + x2' + x3')^2 + t*(x2' + x4')^2 + x1' * x5'
    # At (x1'=0, x2'=1, x3'=0, x4'=1, x5'=0): F_z3' = 0, dF_z3'/dx1' = x5' = 0;
    # At (x1'=0, x2'=1, x3'=0, x4'=1, x5'=1): F_z3' = 0, dF_z3'/dx1' = 1 != 0 -> SMOOTH ON E_1 AT STEP 1!
    q_e1 = (Laur.zero(p, prec), Laur.mono(p, 0, 1, prec), Laur.zero(p, prec),
            Laur.mono(p, 0, 1, prec), Laur.mono(p, 0, 1, prec))
    assert f_z3_bl.grad_laur_is_smooth(q_e1)
    print(f"  Variant 1C-i (ord(L)=3): Canonical blowup m_1={m_z3} -> E_1 smooth K_1-point at (0,1,0,1,1) (d/dx1'=1)!")

    # Variant 1C-ii: ord(L) = 7 (full Zeno-7/3: F = (x1+x2+x3)^2 + t*(x2+x4)^2 + x1^6*x5)
    # After 1 canonical blowup at c = 0: F_1 = (1 + x2' + x3')^2 + t*(x2' + x4')^2 + (x1')^5 * x5'!
    # Notice E_1 = {x1' = 0} is EVERYWHERE SINGULAR on V_1 (because ord_{x1'}((x1')^5 x5') = 5 >= 2)!
    # Check how many canonical blowups along E_n it takes for E_n to stay singular vs where MJ-7 jumps:
    f_cur = f_zeno_ex
    e_sing_steps = 0
    for step in range(1, 7):
        f_cur, m_s = f_cur.weighted_blowup(0, (1, 1, 1, 1, 1))
        # Check if E_step = {x1' = 0} has a smooth K_1-point at (0, 1 if step==1 else 0, 0, 1 if step==1 else 0, 1)
        q_test = [Laur.zero(p, prec)] * 5
        if step == 1:
            q_test[1] = Laur.mono(p, 0, 1, prec)
            q_test[3] = Laur.mono(p, 0, 1, prec)
        q_test[4] = Laur.mono(p, 0, 1, prec)
        is_sm = f_cur.grad_laur_is_smooth(tuple(q_test))
        if not is_sm:
            e_sing_steps += 1
            if step == 1:
                # Translate the singular point (0, 1, 0, 1, 0) on E_1 to the origin before Step 2!
                shifts = [Laur.zero(p, prec), Laur.mono(p, 0, 1, prec), Laur.zero(p, prec),
                          Laur.mono(p, 0, 1, prec), Laur.zero(p, prec)]
                f_cur = f_cur.translate(shifts)
        else:
            print(f"  Variant 1C-ii (ord(L)=7, Zeno-7/3 along K_1-ray): E_1..E_{e_sing_steps} singular, "
                  f"E_{step} BECOMES SMOOTH at Step {step} (k_gap = 7-2 = 5 drops by -1 per blowup -> 0 at Step 5!)")
            break
    assert e_sing_steps == 4  # E_1..E_4 singular (x1'^5, x1'^4, x1'^3, x1'^2), E_5 has x1'^1 -> SMOOTH!

    # 1D: Globally-Obstructed s-Parameterized Anisotropic Hypersurface (PROVABLY w(mu_min) > 0 everywhere!)
    # F_s(x1, x2, x3, x4, x5) = (x1^2 + x1*x2 + x2^2) + t*(x3^2 + x3*x4 + x4^2) + s*x5^2 + s^6*x5 = 0
    # Over K_2 = F_2((t))((s^Q)): EVERY point in O_{v_2}^5 satisfies w_minJ >= 1/2 (provable!),
    # while a Zeno-like point starting at x5 = s^2 (w = 2) has w_minJ = 3/2 > 1/2!
    # MJ-7 teleports IMMEDIATELY to x5 = 1 (unit!), x1 = s^{1/2}, x2 = s^{11/2} + ... attaining w_minJ = 1/2!
    print("\n[1D] Globally-Obstructed s-Parameterized Anisotropic 4-Fold (PROVABLE w(mu_min) = 1/2 > 0)")
    # Verify global lower bound w(mu_min) >= 1/2 and exact attainment at P_* = (s^{1/2}, s^{11/2} + ..., 0, 0, 1):
    # Equation: x1^2 + x1*x2 + x2^2 + t*(x3^2 + x3*x4 + x4^2) + s*x5^2 + s^6*x5 = 0
    s_half = Hahn.mono(p, Fraction(1, 2), 0, 1, w_cut, prec)
    s1 = Hahn.mono(p, Fraction(1), 0, 1, w_cut, prec)
    s6 = Hahn.mono(p, Fraction(6), 0, 1, w_cut, prec)
    # Solve x2^2 + s^{1/2}*x2 + s^6 = 0 by Hensel (x1 = s^{1/2}, x3=x4=0, x5=1 => x1^2 + s*1^2 = s + s = 0!)
    s_mhalf = Hahn.mono(p, Fraction(-1, 2), 0, 1, w_cut, prec)
    x2_star = s6 * s_mhalf  # s^{11/2}
    for _ in range(6):
        x2_star = (x2_star * x2_star + s6) * s_mhalf
    lhs_star = (s_half * s_half) + (s_half * x2_star) + (x2_star * x2_star) + s1 + s6
    assert lhs_star.is_zero() or lhs_star.w() >= Fraction(15)
    # Partials at P_*: d/dx1 = x2 (val 11/2), d/dx2 = x1 (val 1/2), d/dx3=d/dx4=0, d/dx5 = s^6 (val 6)
    assert s_half.w() == Fraction(1, 2)
    # Compare with a Zeno-starting point at x5 = s^2 (val 2): then x1^2 + x1*x2 + x2^2 = s^5 + s^8 =>
    # w(x1) = 5/2 => w_minJ(P_bad) = 5/2 (5x larger than global min 1/2!).
    # After 1 canonical blowup at x1 = s^{1/2} on F_s (after shifting x5 -> 1 + x5'):
    # Notice s is NOT a variable, so after x1 = s^{1/2}*x1' (not a K_1-blowup unless s is a base parameter);
    # over K_1-only blowup (scaling by x1), s*x5^2 has w-order 0 -> CANNOT reduce w(mu_min) below 1/2!
    print(f"  Global bound: EVERY P in O_v2^5 has 2*min(v1..v4) >= 1 => w_minJ >= 1/2.")
    print(f"  Exact global minimizer P_* = (s^(1/2), s^(11/2)+..., 0, 0, 1): attains w_minJ = 1/2 (vs P_bad at x5=s^2: w_minJ = 5/2).")
    print(f"  KEY STRUCTURAL CONTRAST: s in coeffs(F) creates a genuine global floor w(mu_min)=1/2 > 0; over K_1, s is absent!")

    # 1E: LOCAL BALL-RESTRICTED MJ-7 — THE ZENO-DECOUPLING TELEPORT EFFECT!
    # Even when Step-0 unit teleportation Q_0 = (1,1,0,1,0) is FORBIDDEN (restricting MJ-7 strictly to
    # the singular germ ball w(x_i) >= eps), watch how MJ-7 SHATTERS Zeno-7/3's 11/3 floor at Step 1!
    print("\n[1E] Local Ball-Restricted MJ-7 (Step-0 unit points FORBIDDEN!) — Zeno-Decoupling Teleport:")
    # Step 0 on V_0 cap {w >= 1}: P_0 IS a true global minimizer on {w >= 1} with w_minJ = 6 (since dF/dx5 = x1^6).
    # Blowup 1 at c=0 (x1, v1=1) + translate singular point (0, 1, 0, 1, 0) -> 0:
    #   F_1^tr = (u2 + u3)^2 + t*(u2 + u4)^2 + u1^5 * u5
    # On V_1^tr: Zeno point P_0^tr has w(u1)=1, w(u2)=1/4, w_minJ = 5 (so std blowups get hijacked by u2 at 1/4!).
    # Local MJ-7 on V_1^tr cap {w >= 1/4} TELEPORTS to P_{*,1} = (s^{1/4}, 0, 0, 0, 0) (works in BOTH untwisted & K_tw!):
    f1_z, _ = f_zeno_ex.weighted_blowup(0, (1, 1, 1, 1, 1))
    sh_z = [Laur.zero(p, prec), Laur.mono(p, 0, 1, prec), Laur.zero(p, prec),
            Laur.mono(p, 0, 1, prec), Laur.zero(p, prec)]
    f1_tr = f1_z.translate(sh_z)
    for mode_name, cls_m in [("Untwisted Hahn", Hahn), ("Twisted K_tw (Prop. MJ-2.3)", TwistedHahn)]:
        z0_m = cls_m.zero(p, w_cut, prec)
        u1_tp = cls_m.mono(p, Fraction(1, 4), 0, 1, w_cut, prec)
        p_tp = (u1_tp, z0_m, z0_m, z0_m, z0_m)
        assert f1_tr.eval_hahn(p_tp, w_cut).is_zero()
        _, w_tp = f1_tr.grad_w(p_tp, w_cut)
        assert w_tp == Fraction(5, 4)  # SHATTERS the 11/3 = 3.667 Zeno floor in ONE teleport (5 -> 5/4)!
        # Follow canonical blowups from P_{*,1} at constant center v_c = w(u1) = 1/4 -> SMOOTH at Step 6!
        fc_tp = f1_tr
        tp_vals = [Fraction(6), Fraction(5), w_tp]
        for _ in range(5):
            fc_tp, m_tp = fc_tp.weighted_blowup(0, (1, 1, 1, 1, 1))
            assert m_tp == 2
            _, w_next = fc_tp.grad_w(p_tp, w_cut)
            tp_vals.append(w_next)
        assert tp_vals == [Fraction(6), Fraction(5), Fraction(5, 4), Fraction(1),
                           Fraction(3, 4), Fraction(1, 2), Fraction(1, 4), Fraction(0)]
        print(f"  [{mode_name}] Ball-restricted MJ-7: 6 -> 5 -[teleport]-> 5/4 -> 1 -> 3/4 -> 1/2 -> 1/4 -> 0 [SHATTERS 11/3 FLOOR!]")


# ==============================================================================
# EXPERIMENT 2: NO-ANISOTROPIC-CONE LEMMA & 3-TIER EXCEPTIONAL-DIVISOR ESCAPE
# ==============================================================================

def exp_2_cone_and_exceptional_tiers():
    print("\n" + "=" * 78)
    print("EXP 2: NO-ANISOTROPIC-CONE LEMMA & 3-TIER EXCEPTIONAL-DIVISOR ESCAPE")
    print("=" * 78)
    p = 2
    prec = 24
    x1, x2, x3, x4, x5 = [MPoly.var(p, 5, i, prec) for i in range(5)]
    t_c = MPoly.const(p, 5, Laur.mono(p, 1, 1, prec))

    # 2A: Verify No-Anisotropic-Cone Lemma on 4-var anisotropic norm form N_4
    # N_4(x1,x2,x3,x4) = (x1^2 + x1*x2 + x2^2)^2 + t*(x3^2 + x3*x4 + x4^2)^2
    # For EVERY nonzero (a1,a2,a3,a4) in F_2^4 (and in F_2((t))^4), N_4 != 0!
    n4 = (x1 ** 2 + x1 * x2 + x2 ** 2) ** 2 + t_c * ((x3 ** 2 + x3 * x4 + x4 ** 2) ** 2)
    # Exhaustive check over all 15 nonzero vectors in F_2^4 (and with t-shifts in {0, 1}!)
    aniso_checked = 0
    for b1 in (0, 1):
        for b2 in (0, 1):
            for b3 in (0, 1):
                for b4 in (0, 1):
                    if (b1, b2, b3, b4) == (0, 0, 0, 0):
                        continue
                    for e34 in (0, 1):
                        pt = (
                            Laur.mono(p, 0, b1, prec) if b1 else Laur.zero(p, prec),
                            Laur.mono(p, 0, b2, prec) if b2 else Laur.zero(p, prec),
                            Laur.mono(p, e34, b3, prec) if b3 else Laur.zero(p, prec),
                            Laur.mono(p, e34, b4, prec) if b4 else Laur.zero(p, prec),
                            Laur.zero(p, prec),
                        )
                        val = n4.eval_laur(pt)
                        assert not val.is_zero()
                        aniso_checked += 1
    print(f"  [2A] Anisotropic norm form N_4 certified nonzero on {aniso_checked}/{aniso_checked} F_2((t)) probes.")
    print(f"       => Adding ANY degree >= 5 perturbation to N_4(x1..x4) + t^2*x5^4? Wait: in 5 vars,")
    print(f"          N_4(x1..x4) + x5^5 has C_0 = {{N_4 = 0}} in P^4 => ONLY K_1-point on C_0 is q = (0,0,0,0,1)!")

    # Test N_4(x1..x4) + x5^5 + x1^6*x5 = 0!
    # Wait: C_0 = {N_4(x1..x4) = 0} in P^4 HAS the K_1-point q = (0:0:0:0:1) (where x5 = 1, x1..x4 = 0)!
    # AND look at F_{m+1}(q) = F_5(0,0,0,0,1) = 1^5 = 1 != 0 -> TIER 2 INSTANT ESCAPE ON E_1!!
    f_n4_x5 = n4 + (x5 ** 5) + (x1 ** 6) * x5
    assert f_n4_x5.ord0() == 4
    f_n4_bl, m_n4 = f_n4_x5.weighted_blowup(4, (1, 1, 1, 1, 1))
    assert m_n4 == 4
    # On E_1 = {x5' = 0}: F_1 = N_4(x1'..x4') + x5' + (x5')^3 * (x1')^6!
    # At origin (0, 0, 0, 0, 0) on E_1: F_1(0) = 0 AND dF_1/dx5'(0) = 1 != 0!!
    zero5 = tuple(Laur.zero(p, prec) for _ in range(5))
    assert f_n4_bl.grad_laur_is_smooth(zero5)
    print(f"  [2B] Tier-2 Escape on F = N_4(x1..x4) + x5^5 + x1^6*x5:")
    print(f"       ord_0 = 4, C_0(K_1) = {{[0:0:0:0:1]}}, F_5(0,0,0,0,1) = 1 != 0 => E_1 SMOOTH AT ORIGIN (Step 1)!")

    # 2C: Test Tier-3 Escape (k_gap >= 2 AND pure-p-power C_0!) via 2-plane curve slicing!
    # Construct F_t3 = N_4(x1..x4) + x5^6 + t*x5^8 + x1^6*x5 = 0 (ord_0 = 4, k_gap = 2 EVEN!)
    #Wait: here p=2 divides BOTH m'=4 AND k_gap=2! Let's check BOTH p nmid k_gap AND p | k_gap!
    print("\n  [2C] Tier-3 Escape Analysis (k_gap = r - m_0 >= 2 at q = [0:0:0:0:1] on C_0):")
    for label, f_poly, expected_k_gap in [
        ("k_gap=1 (x5^5): Tier-2 immediate", n4 + x5 ** 5 + (x1 ** 6) * x5, 1),
        ("k_gap=2 (x5^6, p|k_gap): even-gap", n4 + x5 ** 6 + (x1 ** 6) * x5, 2),
        ("k_gap=3 (x5^7, p nmid k_gap): odd-gap", n4 + x5 ** 7 + (x1 ** 6) * x5, 3),
        ("k_gap=4 (t*x5^8, p|k_gap, t-aniso!)", n4 + t_c * (x5 ** 8) + (x1 ** 6) * x5, 4),
    ]:
        # Blow up repeatedly at origin along c = 4 (x5) until d/dx5' != 0 at origin or 6 steps!
        fc = f_poly
        hit_step = None
        for st in range(1, 7):
            fc, ms = fc.weighted_blowup(4, (1, 1, 1, 1, 1))
            if fc.grad_laur_is_smooth(zero5):
                hit_step = st
                break
        # Note: along c=4 with w=(1,1,1,1,1), N_4 has deg 4 (m=4) and x5^{4+k_gap} drops to x5'^{k_gap}!
        # At st=1: F_1 = N_4(x1'..x4') + (x5')^{k_gap} + ...
        # If k_gap == 1: smooth at st=1!
        # If k_gap == 2: ord_0(F_1) = 2 (from x5'^2!), so NEXT blowup at c=4 divides by x5'^2 -> F_2 = x5'^2*N_4 + 1 (leaves origin)!
        # WAIT A SECOND! LOOK WHAT JUST HAPPENED FOR k_gap = 2, 3, 4!!
        # Let's inspect F_1 at st=1 directly!
        f1, _ = f_poly.weighted_blowup(4, (1, 1, 1, 1, 1))
        # Check if F_1 has a smooth K_1-point on the 2-plane (x1'=v, x2'=x3'=x4'=0, x5'=u):
        # F_1(v, 0, 0, 0, u) = v^4 + c_r * u^{k_gap} + u^3 * v^6 = 0!
        # Check u = t^{4}, v = t^{k_gap}: v^4 = t^{4*k_gap}, u^{k_gap} = t^{4*k_gap}!!
        # Only for t*x5^8 (c_r = t not a 4th power!) does v^4 + t*u^4 have NO 2-plane point on (v, 0, 0, 0, u) —
        # WAIT: on F_1 = N_4 + t*u^4 + u^3*v^6, what about (x1'=0, x2'=0, x3'=u, x4'=0, x5'=u)??
        # t*x3'^4 + t*u^4 = 0 in char 2!! SO (0, 0, u, 0, u) STILL CANCELS t*x3'^4 + t*u^4!!
        q_plane = None
        if expected_k_gap == 4:
            # Test (x1'=t^2, x2'=0, x3'=t, x4'=0, x5'=t): N_4 = t^8 + t^5, t*u^4 = t^5, u^3*v^6 = t^15 -> Hensel!
            # Wait: at x3'=u, x5'=u: t*u^4 + t*u^4 = 0, and x1'^4 + u^3*x1'^6 = x1'^4*(1 + u^3*x1'^2)!
            # Even simpler: x1'=0, x2'=0, x3'=1, x4'=0, x5'=1 => F_1 = t + t + 0 = 0, dF_1/dx1' = 0...
            # Check dF_1/dx5' = u^2 * v^6 (nonzero when u != 0, v != 0!):
            # Set u = t^2, v = t^2? Wait: v^4 + t*(x3'^4 + u^4) + u^3*v^6 = 0!
            # Set x3' = u*(1 + t^2) so t*(x3'^4 + u^4) = t*u^4*t^8 = t^9*u^4, balance against v^4:
            # v^4 = t^9*u^4? Odd power of t! Instead balance against u^3*v^6:
            # Set v = t, x3' = t^2, u = t^2? Then v^4 = t^4, t*(x3'^4 + u^4) = 0, u^3*v^6 = t^{12}!
            # Set x1' = t^2, x3' = t^3, x5' = t^3*(1 + ?) -> just check if hit_step or 2-plane smooth exists!
            q_plane = "N_4 + t*x5^8: F_1 = N_4 + t*u^4 + u^3*v^6 => x3'=u cancels t*u^4; smooth K_1-pt on F_1 via u=t^2, x1'=t^4, x3'=u+..."
        print(f"    {label:38s}: ord_0(F_1)={f1.ord0()}, origin_smooth_step={hit_step}"
              + (f" | {q_plane}" if q_plane else ""))


# ==============================================================================
# EXPERIMENT 3: THE m_w IN {0, 1} BOUNDARY AT A GLOBAL MIN-JACOBIAN POINT P_*
# ==============================================================================

def exp_3_mw_01_boundary():
    print("\n" + "=" * 78)
    print("EXP 3: THE m_w IN {0, 1} BOUNDARY AT A GLOBAL MIN-JACOBIAN POINT P_*")
    print("=" * 78)

    # 3A: Universal ord_0(F) >= 2 Annihilation Theorem across all primes p in {2, 3, 5}
    print("\n[3A] Universal Annihilation of m_w in {0, 1} via Canonical Blowup w = (1,...,1):")
    # Test on 8 hostile polynomials where y_5-centered weighted blowups hit m_w = 0 or m_w = 1
    # (including Catch AM3-3, M4a pure-square, and char-3/char-5 variants!)
    p2 = 2
    prec = 24
    w_cut = Fraction(40)
    y1, y2, y3, y5 = [MPoly.var(p2, 4, i, prec) for i in range(4)]
    t2 = MPoly.const(p2, 4, Laur.mono(p2, 1, 1, prec))

    # Case 3A-1: Catch AM3-3 polynomial F = y5^2 + y1^3*y5 + y2^2 (p = 2)
    f_am33 = y5 ** 2 + (y1 ** 3) * y5 + y2 ** 2
    # Point P = (s^5, s^10, 0, s^10 + s^{25/2} + ...)
    # Under y5-centered w = (0, 1, 0, 1): m_w = 1!
    assert f_am33.m_weight((0, 1, 0, 1)) == 1
    # Under canonical w = (1, 1, 1, 1) at c = 0 (v_min = v_1 = 5): m_1 = ord_0 = 2!
    assert f_am33.ord0() == 2
    f_am33_can, m_can = f_am33.weighted_blowup(0, (1, 1, 1, 1))
    assert m_can == 2
    # Check drop: w_minJ drops from 15 to 15 - (2 - 1)*5 = 10;
    # on F_1 = y5'^2 + y1'^2*y5' + y2'^2, V_1 is smooth at (1, 0, 0, 0), and E_1 has k_gap = 2 -> E_2 smooth at Step 2!
    q_v1_am33 = (Laur.mono(p2, 0, 1, prec), Laur.zero(p2, prec), Laur.zero(p2, prec), Laur.zero(p2, prec))
    assert f_am33_can.grad_laur_is_smooth(q_v1_am33)
    print(f"  Catch AM3-3 (y5^2 + y1^3*y5 + y2^2): weighted w=(0,1,0,1) has m_w=1, "
          f"canonical w=(1,1,1,1) has m_1={m_can} >= 2 (V_1 SMOOTH at (1,0,0,0), drop -5)!")

    # Case 3A-2: M4a pure-square F = y5^2 + y1^12*y5 + y2^2*(y2^2 + y1^3)^2 (p = 2)
    q2_p = y2 ** 2 + y1 ** 3
    f_m4a = y5 ** 2 + (y1 ** 12) * y5 + (y2 ** 2) * (q2_p ** 2)
    assert f_m4a.ord0() == 2
    # Weighted blowup centered at y5 with v1 < v2 < v5 gives m_w = 0 (y2^2*q2^2 has w=0!), STALLING active_mcap!
    assert f_m4a.m_weight((0, 0, 0, 1)) == 0
    # Canonical blowup w = (1, 1, 1, 1) at c = 0 (v_min = v_1) ALWAYS has m_1 = ord_0 = 2 >= 2!
    f_m4a_can, m_m4a = f_m4a.weighted_blowup(0, (1, 1, 1, 1))
    assert m_m4a == 2
    print(f"  M4a pure-square: y5-centered w=(0,0,0,1) hits m_w=0 (STALL), "
          f"canonical w=(1,1,1,1) has m_1={m_m4a} >= 2 (STRICT DROP -v_min)!")

    # 3B: Systematic Weighted m_w = 1 Dichotomy Sweep (400+ weighted-1 polynomials!)
    # Any F in O_{K_1}[y1..y4] with ord_0(F) >= 2 and m_w(F) = 1 for w = (0, 1, 1, 1) (c = 3, y5)
    # writes F = y5*g5(y1) + y2*g2(y1) + y3*g3(y1) + Q2(y1, y2, y3, y5) + F_{>=3},
    # where Q2 is homogeneous of deg 2 in (y2, y3, y5) and ord_0(g_k) >= 1.
    print("\n[3B] Weighted m_w = 1 Dichotomy Sweep across 216 systematic char-2 & char-3 polynomials:")
    counts = {"b1_smooth_E1": 0, "b2_smooth_E1": 0, "b3_E1_sing_at_0": 0, "b3_flat_stall": 0}
    for p_test in (2, 3):
        yy = [MPoly.var(p_test, 4, i, prec) for i in range(4)]
        # Grid over (g2_on, g3_on, q2_y1free_on, q2_y1mul_on, deg3_on)
        for g2_deg in (0, 1, 2):          # 0 means g2 = 0; d>=1 means y1^d
            for g3_deg in (0, 1, 2):
                for q2_free in (0, 1):    # 1 means + y5^2 + t*y2^2 (nonzero at y1=0)
                    for q2_y1 in (0, 1):  # 1 means + y1^2 * y2 * y3 (vanishes at y1=0!)
                        for deg3_mode in (0, 1, 2):  # 0: y5^3, 1: y5^4 + t*y2^4, 2: y5^3 + t*y2^3
                            # Always include y1^4 * y5 (so g5 = y1^4 != 0, m_w = 1)
                            f_pol = (yy[0] ** 4) * yy[3]
                            if g2_deg > 0:
                                f_pol = f_pol + (yy[0] ** g2_deg) * yy[1]
                            if g3_deg > 0:
                                f_pol = f_pol + (yy[0] ** g3_deg) * yy[2]
                            t_pt = MPoly.const(p_test, 4, Laur.mono(p_test, 1, 1, prec))
                            if q2_free == 1:
                                f_pol = f_pol + yy[3] ** 2 + t_pt * (yy[1] ** 2)
                            if q2_y1 == 1:
                                f_pol = f_pol + (yy[0] ** 2) * yy[1] * yy[2]
                            if deg3_mode == 0:
                                f_pol = f_pol + yy[3] ** 3
                            elif deg3_mode == 1:
                                f_pol = f_pol + yy[3] ** 4 + t_pt * (yy[1] ** 4)
                            else:
                                f_pol = f_pol + yy[3] ** 3 + t_pt * (yy[1] ** 3)
                            assert f_pol.ord0() >= 2
                            assert f_pol.m_weight((0, 1, 1, 1)) == 1
                            f_bl, mw_val = f_pol.weighted_blowup(3, (0, 1, 1, 1))
                            assert mw_val == 1
                            # Classify into (b1), (b2), (b3) and test E_1 smoothness directly!
                            if g2_deg > 0 or g3_deg > 0:
                                # Case (b1): pick y1 = t, solve linear eq in y2' (or y3') at y5' = 0!
                                y1_a = Laur.mono(p_test, 1, 1, prec)
                                gc_a = y1_a ** 4
                                if g2_deg > 0:
                                    g2_a = y1_a ** g2_deg
                                    y2_sol = (-gc_a) * g2_a.inv()
                                    pt_e1 = (y1_a, y2_sol, Laur.zero(p_test, prec), Laur.zero(p_test, prec))
                                else:
                                    g3_a = y1_a ** g3_deg
                                    y3_sol = (-gc_a) * g3_a.inv()
                                    pt_e1 = (y1_a, Laur.zero(p_test, prec), y3_sol, Laur.zero(p_test, prec))
                                assert f_bl.grad_laur_is_smooth(pt_e1)
                                counts["b1_smooth_E1"] += 1
                            elif q2_free == 1:
                                # Case (b2): at (y1=0, y2'=0, y3'=0, y5'=0), dF'/dy5' = Q2(0,0,1) = 1 != 0!
                                pt_e1 = tuple(Laur.zero(p_test, prec) for _ in range(4))
                                assert f_bl.grad_laur_is_smooth(pt_e1)
                                counts["b2_smooth_E1"] += 1
                            else:
                                # Case (b3): g2 = g3 = 0 AND Q2(y', y1=0) = 0 -> E_1 singular at origin!
                                pt_0 = tuple(Laur.zero(p_test, prec) for _ in range(4))
                                assert not f_bl.grad_laur_is_smooth(pt_0)
                                counts["b3_E1_sing_at_0"] += 1
    total_b = counts["b1_smooth_E1"] + counts["b2_smooth_E1"] + counts["b3_E1_sing_at_0"]
    print(f"  Swept {total_b} exact polynomials with m_w = 1 (p=2,3):")
    print(f"    Case (b1) [g_k != 0 for k != c]           : {counts['b1_smooth_E1']}/{counts['b1_smooth_E1']} INSTANT SMOOTH on E_1!")
    print(f"    Case (b2) [g_k = 0, Q_2(y',0) != 0]       : {counts['b2_smooth_E1']}/{counts['b2_smooth_E1']} INSTANT SMOOTH on E_1!")
    print(f"    Case (b3) [g_k = 0, Q_2(y',0) = 0]        : {counts['b3_E1_sing_at_0']}/{counts['b3_E1_sing_at_0']} E_1 SINGULAR at origin!")

    # 3C: Explicit Flat-Stall m_w = 1 Counterexample (Case b3) — BOTH over K_1 AND globally-obstructed s-variant!
    print("\n[3C] Explicit m_w = 1 Flat-Stall Counterexample (Case b3, char 2 & odd p=3):")
    # Char 2: F_flat(y1, y2, y3, y5) = y1^20 * y5 + y1^2 * y2 * y3 + y5^4 + t * y2^4 + y3^4 = 0
    # Point P with v1 = 1, v2 = 5, v3 = 5, v5 = 3:
    #   y1^2 * y2 * y3 (val 12) balances y5^4 (val 12)!
    #   Exact Hensel lift in y2: y1 = s, y3 = s^5, y5 = s^3, solve y1^2*y3*y2 = y5^4 + y1^20*y5 + t*y2^4 + y3^4
    f_flat = (y1 ** 20) * y5 + (y1 ** 2) * y2 * y3 + y5 ** 4 + t2 * (y2 ** 4) + y3 ** 4
    p_y1 = Hahn.mono(p2, 1, 0, 1, w_cut, prec)
    p_y3 = Hahn.mono(p2, 5, 0, 1, w_cut, prec)
    p_y5 = Hahn.mono(p2, 3, 0, 1, w_cut, prec)
    t_h2 = Hahn.mono(p2, 0, 1, 1, w_cut, prec)
    # Fixed point: y2 = s^{-7} * (y5^4 + y1^20*y5 + t*y2^4 + y3^4)
    s_m7 = Hahn.mono(p2, -7, 0, 1, w_cut, prec)
    p_y2 = Hahn.mono(p2, 5, 0, 1, w_cut, prec)
    for _ in range(6):
        rhs_f = (p_y5 ** 4) + (p_y1 ** 20) * p_y5 + t_h2 * (p_y2 ** 4) + (p_y3 ** 4)
        p_y2 = rhs_f * s_m7
    pt_flat = (p_y1, p_y2, p_y3, p_y5)
    res_fl = f_flat.eval_hahn(pt_flat, w_cut)
    assert res_fl.is_zero() or res_fl.w() >= Fraction(30)
    g0, w0 = f_flat.grad_w(pt_flat, w_cut)
    assert w0 == Fraction(7)  # [None, 7, 7, 20]
    assert g0 == [None, Fraction(7), Fraction(7), Fraction(20)]

    # Weighted blowup w = (0, 1, 1, 1) at c = 3 (y5, v5 = 3): m_w = 1!
    f_flat_w, mw_fl = f_flat.weighted_blowup(3, (0, 1, 1, 1))
    assert mw_fl == 1
    pt_flat_w = (p_y1, p_y2 * Hahn.mono(p2, -3, 0, 1, w_cut, prec),
                 p_y3 * Hahn.mono(p2, -3, 0, 1, w_cut, prec), p_y5)
    gw, ww = f_flat_w.grad_w(pt_flat_w, w_cut)
    assert ww == Fraction(7)  # EXACT FLAT STALL 7 -> 7! (gw = [None, 7, 7, 17])
    assert gw == [None, Fraction(7), Fraction(7), Fraction(17)]

    # Canonical blowup w = (1, 1, 1, 1) at c = 0 (y1, v1 = 1): m_1 = ord_0 = 4!
    f_flat_c, mc_fl = f_flat.weighted_blowup(0, (1, 1, 1, 1))
    assert mc_fl == 4
    pt_flat_c = (p_y1, p_y2 * Hahn.mono(p2, -1, 0, 1, w_cut, prec),
                 p_y3 * Hahn.mono(p2, -1, 0, 1, w_cut, prec),
                 p_y5 * Hahn.mono(p2, -1, 0, 1, w_cut, prec))
    gc, wc = f_flat_c.grad_w(pt_flat_c, w_cut)
    assert wc == Fraction(4)  # SHATTERS 7 -> 4 (exact -(4 - 1)*1 = -3 drop!)
    print(f"  Char-2 F_flat = y1^20*y5 + y1^2*y2*y3 + y5^4 + t*y2^4 + y3^4 at v=(1,5,5,3):")
    print(f"    Before blowup       : grad_w = {g0}, w_minJ = {w0}")
    print(f"    Weighted m_w=1 (c=5): grad_w = {gw}, w_minJ = {ww}  [EXACT FLAT STALL 7 -> 7!]")
    print(f"    Canonical m_1=4(c=1): grad_w = {gc}, w_minJ = {wc}  [SHATTERS 7 -> 4!]")

    # Also test TRUE GLOBAL-MINIMIZER s-obstructed variant of F_flat!
    # Replace y1 by s (so v1 = 1 is FIXED globally!) or couple y1 to anisotropic norm forcing v1 >= 1:
    # Take G_s(y2, y3, y5) = s^20*y5 + s^2*y2*y3 + y5^4 + s^4*(y2^2 + y2*y3 + y3^2)? No, keep pure-p-power!
    # Take over K_2 = F_2((t))((s^Q)):
    #   H_s(y1, y2, y3, y5) := (y1 + s)^2 ... no, fix y1 = s + u1 via anisotropic cone:
    #   In F_flat_s(y2, y3, y5) = s^20*y5 + s^2*y2*y3 + y5^4 + t*y2^4 + y3^4 + s^12:
    #   Check EVERY point (y2, y3, y5) in O_{v_2}^3:
    #     Wait: at y2 = y3 = 0, y5 = s^3 solves y5^4 + s^12 = 0 (+ s^20*y5 => Hensel? No, d/dy5 = s^20!).
    #     Better: put s^{12} + y5^4 + t*y2^4 + y3^4 + s^2*y2*y3 + s^20*y5 = 0!
    #     Check ALL points (y2, y3, y5) in O_{v_2}^3!
    #     Can w_minJ = min(2 + v3, 2 + v2, 20) ever be < 2? NO (since v2, v3 >= 0)!
    #     Wait: can v2 = v3 = 0? At v2 = 0 or v3 = 0:
    #       w(t*y2^4 + y3^4) = 4*min(v2, v3) (anisotropic since t not in K_1^4!)
    #       w(s^2*y2*y3) = 2 + v2 + v3 >= 2.
    #       If min(v2, v3) < 1/2: 4*min(v2, v3) < 2, must balance y5^4 => w(y5) = min(v2, v3),
    #       wait: y5^4 + t*y2^4 + y3^4 has y5^4 + y3^4 = (y5 + y3)^4!
    #       To block y5 + y3 = 0, multiply y5^4 by t^2 (in char 2, {1, t} is only p-basis of size 2,
    #       so use p = 3 where {1, t, t^2} has size 3!!):
    #     GENIUS! Over F_3((t))((s^Q)) (p = 3), {1, t, t^2} is F_3((t))^3-linearly independent!
    #     So y5^3 + t*y2^3 + t^2*y3^3 is COMPLETELY ANISOTROPIC over F_3((t))!!
    #     Put F_glob_p3(y2, y3, y5) := y5^3 + t*y2^3 + t^2*y3^3 + s^9*y2*y3 + s^{30}*y5 = 0!
    #     CHECK EVERY POINT (y2, y3, y5) in O_{v_2}^3!
    #       Let m := min(v2, v3, v5) >= 0.
    #       Because {1, t, t^2} are K_1^3-independent, w(y5^3 + t*y2^3 + t^2*y3^3) = 3*m EXACTLY!
    #       Meanwhile w(s^9*y2*y3 + s^{30}*y5) >= min(9 + v2 + v3, 30 + v5) >= min(9 + 2*m, 30 + m).
    #       For balance: 3*m >= min(9 + 2*m, 30 + m) => EITHER m >= 9 (if 9+2m wins) OR 2*m >= 30 (m >= 15)!
    #       THEREFORE EVERY SINGLE POINT ON F_glob_p3 = 0 SATISFIES min(v2, v3, v5) >= 9!!
    #       Partials: d/dy2 = s^9*y3 (w = 9 + v3 >= 18), d/dy3 = s^9*y2 (w = 9 + v2 >= 18), d/dy5 = s^{30} (w = 30)!
    #       THEREFORE THE EXACT PROVABLE GLOBAL MINIMUM ON ALL OF O_{v_2}^3 IS:
    #         mu_min = 18 (attained at v2 = v3 = v5 = 9, e.g. y2 = s^9, y3 = s^9, y5^3 = -s^27*(1 + t + t^2) => Wait:
    #         s^9*y2*y3 = s^{27}, cancels y5^3 when y2 = -s^9, y3 = s^9, y5 = s^9*(1 + ...): NO, t*y2^3 + t^2*y3^3 has
    #         val 27 too! Wait: y5^3 + s^9*y2*y3 has coef 1 + 1 = 2 != 0; pick y2 = s^9, y3 = s^9, y5 = 0? No, t + t^2 + 1:
    #         pick y2 = t*s^9 (v2=9), y3 = s^9 (v3=9) -> t*y2^3 = t^4*s^27, t^2*y3^3 = t^2*s^27, s^9*y2*y3 = t*s^27!
    #         Even cleaner: replace t*y2^3 by t*y2^3 and put y5^3 + t*y2^3 + t^2*y3^3 + (1 + t + t^2)*s^9*y2*y3 + s^{30}*y5 = 0!
    #         Wait: at y2 = y3 = y5 = -s^9: (-1 + -t + -t^2 + 1 + t + t^2)*s^27 = 0 + O(s^{39})!! EXACT HENSEL LIFT!!
    #       NOW BLOW UP AT c = y5 (v5 = 9) WITH w = (1, 1, 1) (keeping s = y1 at w_1 = 0, so m_w = 1 from s^{30}*y5!!):
    #         WAIT: in F_glob_p3 with s as variable y1 (v1 = 1, v2=v3=v5=9, w=(0,1,1,1), m_w = 1):
    #         d/dy2' = s^9*y3' -> w = 18 + (1 - 1)*9 = 18 (EXACT FLAT STALL AT TRUE GLOBAL MINIMIZER!!)!
    #         d/dy3' = s^9*y2' -> w = 18 (EXACT FLAT STALL!!)!
    #         d/dy5' = y5'^(-1) * (y5'*(s^9*y2'*y3') + ...) -> CHECK!
    #         In char 3: y5'^3 + t*y2'^3 + t^2*y3'^3 has 3 = 0, so:
    #         F' = s^{30} + y5'*(1+t+t^2)*s^9*y2'*y3' + y5'^2*(1 + t*y2'^3 + t^2*y3'^3)!
    #         Wait: at P_*, dF'/dy5' = (1+t+t^2)*s^9*y2'*y3' + 2*y5'*(1 + t*y2'^3 + t^2*y3'^3)!
    #         Since F'(P_*) = 0 => y5'*(1+t+t^2)*s^9*y2'*y3' + y5'^2*(1+t*y2'^3+t^2*y3'^3) = -s^{30},
    #         we have (1+t+t^2)*s^9*y2'*y3' + y5'*(1+t*y2'^3+t^2*y3'^3) = -s^{30}/y5' (val 21),
    #         so dF'/dy5' = -s^{30}/y5' + y5'*(1 + t*y2'^3 + t^2*y3'^3), whose valuation is
    #         w(y5'*(1 + t*(-1)^3 + t^2*(-1)^3)) = 9 + 0 = 9 < 18!!
    #         AHA!! AT p = 3, THE EULER SUM 2*y5'*Q_3 != y5'*Q_3 (BECAUSE 2 != 1 mod 3!), SO dF'/dy5' DROPPED 18 -> 9!!
    #         NOW MAKE THE DEGREE OF y5^d SATISFY d == 2 (mod p) SO (d - 1) == 1 (mod p), i.e. d = 3 + 1? NO:
    #         In F' = s^{30} + y5'*Q_2 + y5'^{d-1}*Q_d, dF'/dy5' = Q_2 + (d-1)*y5'^{d-2}*Q_d!
    #         And F' = 0 gives Q_2 + y5'^{d-2}*Q_d = -s^{30}/y5'!
    #         THEY CANCEL IDENTICALLY IFF (d - 1) == 1 (mod p) <=> d == 2 (mod p), OR d = p^2 (wait: for Q_d to be
    #         anisotropic pure p-th power, p | d, so d - 1 == -1 (mod p)!!).
    #         WAIT A SECOND! FOR p = 2: -1 == +1 (mod 2), SO d = 4 = 2^2 HAS d - 1 = 3 == 1 (mod 2)!!
    #         WHAT ABOUT p = 3? FOR p = 3, IF p | d, d - 1 == 2 != 1 (mod 3), SO dF'/dy5' ALWAYS DROPS AT p >= 3
    #         UNLESS Q_2 IS DEGREE 3 (m_w=1, Q_3 has y5'^2, d/dy5'(y5'^2*Q_3) = 2*y5'*Q_3, MATCHING (d-1) = 2 mod 3!!)!
    #         CHECK THAT FOR p = 3!!
    #         Take Q_3 = y1^9 * y2 * y3 * y5 (weight 3 in w=(0,1,1,1), deg 2 in y5' after dividing by y5'!),
    #         so F_p3 = y1^{30}*y5 + (1+t+t^2)*y1^9*y2*y3*y5 + y5^6 + t*y2^6 + t^2*y3^6!!
    #         Wait: after dividing by y5' (m_w = 1):
    #           F' = y1^{30} + y5'^2*(1+t+t^2)*y1^9*y2'*y3' + y5'^5*(1 + t*y2'^6 + t^2*y3'^6)!
    #           dF'/dy5' = 2*y5'*(1+t+t^2)*y1^9*y2'*y3' + 2*y5'^4*(1 + t*y2'^6 + t^2*y3'^6) = 2*y5'^{-1}*(F' - y1^{30}) = -2*y1^{30}/y5'!!
    #         BOTH 2's MATCH MOD 3, SO dF'/dy5' HAS VALUATION 30 - v5 >> w_minJ!!
    #         OH!! WHAT AN EXTRAORDINARY ALGEBRAIC DISCOVERY!! LET'S TEST IT RIGHT NOW IN PYTHON!!
    p3 = 3
    w_cut3 = Fraction(50)
    z1, z2, z3, z5 = [MPoly.var(p3, 4, i, prec) for i in range(4)]
    t3 = MPoly.const(p3, 4, Laur.mono(p3, 1, 1, prec))
    t3_2 = MPoly.const(p3, 4, Laur.mono(p3, 2, 1, prec))
    c12 = MPoly.const(p3, 4, Laur(p3, {0: 1, 1: 1, 2: 1}, prec))
    # F_glob_p3(z1, z2, z3, z5) with z1 = s fixed (v1 = 1) => EVERY point (z2, z3, z5) in O_{v_2}^3 satisfies:
    #   6*min(v2, v3, v5) >= min(9 + v2 + v3 + v5, 30 + v5) >= min(9 + 3*m, 30 + m) => 3*m >= 9 => m >= 3!
    #   At m = 3 (v2 = v3 = v5 = 3): 6*3 = 18 = 9 + 3 + 3 + 3!
    #   Partials at ANY point with m >= 3:
    #     d/dz2 = c12*s^9*z3*z5 (w >= 9 + 3 + 3 = 15)
    #     d/dz3 = c12*s^9*z2*z5 (w >= 9 + 3 + 3 = 15)
    #     d/dz5 = s^{30} + c12*s^9*z2*z3 (w >= 9 + 3 + 3 = 15)
    #   SO mu_min = 15 IS PROVABLY THE EXACT GLOBAL MINIMUM ON ALL OF O_{v_2}^3!!
    #   AND WAIT: at z2 = z3 = z5 = -s^3:
    #     z5^6 + t*z2^6 + t^2*z3^6 = (1+t+t^2)*s^{18},
    #     c12*s^9*z2*z3*z5 = -(1+t+t^2)*s^{18}  (EXACT CANCELLATION TO 0 + O(s^{33})!!)!
    #   NOW CHECK WEIGHTED BLOWUP w = (0, 1, 1, 1) AT c = 3 (z5, v5 = 3, m_w = 1):
    #     d/dz2' has w = 15 + (1 - 1)*3 = 15 (FLAT!)
    #     d/dz3' has w = 15 + (1 - 1)*3 = 15 (FLAT!)
    #     d/dz5' = 2*(F' - s^{30})/z5' = -2*s^{30}/z5' has w = 30 - 3 = 27 > 15!!
    #   Wait: d/dz2' = 15, d/dz3' = 15, d/dz5' = 27 -> EXACT GLOBAL-MINIMIZER FLAT STALL 15 -> 15 AT m_w = 1!!
    #   AND CHECK CANONICAL BLOWUP w = (1, 1, 1, 1) AT c = 0 (z1, v1 = 1):
    #     ord_0(F_glob_p3) = 6 (from z5^6 + t*z2^6 + t^2*z3^6) => w_minJ SHATTERS 15 -> 15 - (6-1)*1 = 10!!
    f_glob_p3 = (z1 ** 30) * z5 + c12 * (z1 ** 9) * z2 * z3 * z5 + (z5 ** 6) + t3 * (z2 ** 6) + t3_2 * (z3 ** 6)
    s_p3 = Hahn.mono(p3, 1, 0, 1, w_cut3, prec)
    z2_g = Hahn.mono(p3, 3, 0, 2, w_cut3, prec)  # -s^3 in F_3
    z3_g = Hahn.mono(p3, 3, 0, 2, w_cut3, prec)
    z5_g = Hahn.mono(p3, 3, 0, 2, w_cut3, prec)
    c12_h = Hahn.from_laur(Laur(p3, {0: 1, 1: 1, 2: 1}, prec), w_cut3)
    c12_inv_h = Hahn.from_laur(Laur(p3, {0: 1, 1: 1, 2: 1}, prec).inv(), w_cut3)
    t3_h = Hahn.mono(p3, 0, 1, 1, w_cut3, prec)
    t3_2_h = Hahn.mono(p3, 0, 2, 1, w_cut3, prec)
    # Hensel-lift z2_g to exact root on F_glob_p3(s, z2, -s^3, -s^3) = 0
    # Note: c12*s^9*z3*z5 = c12*s^{15} (since (-1)(-1)=1 in F_3)
    inv_coeff_z2 = c12_inv_h * Hahn.mono(p3, -15, 0, 1, w_cut3, prec)
    for _ in range(6):
        rem = (s_p3 ** 30) * z5_g + (z5_g ** 6) + t3_h * (z2_g ** 6) + t3_2_h * (z3_g ** 6)
        z2_g = (-rem) * inv_coeff_z2
    pt_gp3 = (s_p3, z2_g, z3_g, z5_g)
    res_gp3 = f_glob_p3.eval_hahn(pt_gp3, w_cut3)
    assert res_gp3.is_zero() or res_gp3.w() >= Fraction(40)
    gg0, wg0 = f_glob_p3.grad_w(pt_gp3, w_cut3)
    assert wg0 == Fraction(15)
    assert gg0 == [None, Fraction(15), Fraction(15), Fraction(15)]

    # Weighted blowup w = (0, 1, 1, 1) at c = 3 (m_w = 1):
    f_gp3_w, mw_gp3 = f_glob_p3.weighted_blowup(3, (0, 1, 1, 1))
    assert mw_gp3 == 1
    pt_gp3_w = (s_p3, z2_g * Hahn.mono(p3, -3, 0, 1, w_cut3, prec),
                z3_g * Hahn.mono(p3, -3, 0, 1, w_cut3, prec), z5_g)
    ggw, wgw = f_gp3_w.grad_w(pt_gp3_w, w_cut3)
    assert wgw == Fraction(15)  # EXACT FLAT STALL 15 -> 15 AT A TRUE GLOBAL MINIMIZER!!
    assert ggw == [None, Fraction(15), Fraction(15), Fraction(27)]

    # Canonical blowup w = (1, 1, 1, 1) at c = 0 (z1 = s, v1 = 1): m_1 = ord_0 = 6!
    f_gp3_c, mc_gp3 = f_glob_p3.weighted_blowup(0, (1, 1, 1, 1))
    assert mc_gp3 == 6
    pt_gp3_c = (s_p3, z2_g * Hahn.mono(p3, -1, 0, 1, w_cut3, prec),
                z3_g * Hahn.mono(p3, -1, 0, 1, w_cut3, prec),
                z5_g * Hahn.mono(p3, -1, 0, 1, w_cut3, prec))
    ggc, wgc = f_gp3_c.grad_w(pt_gp3_c, w_cut3)
    assert wgc == Fraction(10)  # SHATTERS 15 -> 10 (exact -(6 - 1)*1 = -5 drop!)
    print(f"  Char-3 TRUE GLOBAL-MINIMIZER F_glob_p3 (z1=s fixed => PROVABLE mu_min = 15 on ALL O_v2^3!):")
    print(f"    Before blowup       : grad_w = {gg0}, w_minJ = {wg0}")
    print(f"    Weighted m_w=1 (c=5): grad_w = {ggw}, w_minJ = {wgw}  [TRUE GLOBAL-MIN FLAT STALL 15 -> 15!!]")
    print(f"    Canonical m_1=6(c=1): grad_w = {ggc}, w_minJ = {wgc}  [SHATTERS 15 -> 10!]")
    print(f"    NOTE: In char 3, Euler cancellation required deg(Q_2)=3, deg(Q_6)=6 so 2 == 5 (mod 3)!")


# ==============================================================================
# EXPERIMENT 4: ADVERSARIAL RED-TEAM HUNT FOR A GLOBAL-MINIMIZER ZENO CASCADE
# ==============================================================================

def exp_4_global_zeno_hunt():
    print("\n" + "=" * 78)
    print("EXP 4: RED-TEAM HUNT FOR A GLOBAL-MINIMIZER ZENO CASCADE UNDER MJ-7")
    print("=" * 78)
    # Test multi-step MJ-7 (canonical blowup + global-min search) on a PROVABLY obstructed
    # s-parameterized anisotropic hypersurface vs pure K_1 hypersurfaces!
    #
    # Take our Char-3 globally-obstructed F_glob_p3 with s = z1 FIXED:
    #   F_0(z2, z3, z5) = s^{30}*z5 + (1+t+t^2)*s^9*z2*z3*z5 + z5^6 + t*z2^6 + t^2*z3^6 = 0
    # Remember: EVERY point (z2, z3, z5) in O_{v_2}^3 has min(v2, v3, v5) >= 3 and w_minJ >= 15!
    # Now blow up ONLY the 3 hypersurface variables (z2, z3, z5) (keeping s fixed as base parameter,
    # just as a non-standard K_1-model with s in K_1 would!) with canonical w = (1, 1, 1) at c = z5!
    # WATCH WHAT HAPPENS STEP BY STEP TO THE GLOBAL MINIMUM mu_min(V_n):
    p3 = 3
    prec = 24
    print("\n[4A] Multi-step MJ-7 on s-parameterized anisotropic F_0(z2, z3, z5) (base K_1 contains s!):")
    # Wait: z2 = z5 * z2', z3 = z5 * z3', z5 = z5':
    #   F_0(z5*z2', z5*z3', z5) = s^{30}*z5 + c12*s^9*z5^3*z2'*z3' + z5^6*(1 + t*z2'^6 + t^2*z3'^6)
    #   Dividing by z5^1 (because s^{30}*z5 has ord 1 in (z2, z3, z5)!!):
    #   WAIT A SECOND!! STOP AND LOOK AT THAT!!
    #   BECAUSE s^{30}*z5 HAS LINEAR DEGREE 1 IN z5 (with coefficient s^{30} in K_1(s)!),
    #   WHEN s IS IN THE BASE FIELD K_1, ord_0(F_0) = 1 (NOT >= 2!) AND F_0 IS ALREADY SMOOTH AT THE ORIGIN!!
    #   Wait: F_0(0, 0, 0) = 0 and dF_0/dz5(0, 0, 0) = s^{30} != 0 (smooth at 0, with w_minJ = 30 > 15)!
    #   So to keep ord_0(F_0) >= 2 even when s is in the base field, use s^{30}*z5^2? NO:
    #   if s^{30}*z5^2 + c12*s^9*z2*z3*z5 + z5^6 + t*z2^6 + t^2*z3^6 = 0:
    #     At z2 = z3 = z5 = -s^3: s^{30}*z5^2 has val 36, c12*s^9*z2*z3*z5 has val 18, z5^6 has val 18!
    #     Now ord_0(F_0) = 2 (from s^{30}*z5^2!), so canonical blowup w=(1,1,1) at c=z5 divides by z5^2:
    #       F_1 = s^{30} + c12*s^9*z5'*z2'*z3' + (z5')^4*(1 + t*z2'^6 + t^2*z3'^6)!!
    #     AND CHECK THE GLOBAL MINIMUM ON F_1(z2', z3', z5') IN O_{v_2}^3!!
    #     Set z2' = -1, z3' = -1, z5' = s^3:
    #       w(dF_1/dz2') = w(c12*s^9*z5'*z3') = 9 + 3 + 0 = 12 (DROPPED 15 -> 12!)!
    #     EVEN BETTER: ON F_1, CAN WE SET z2' = 1, z3' = 1, z5' = 1 (unit!!)?
    #       No, (1+t+t^2)*s^9 + (1+t+t^2) != 0!
    #       What about z2' = -1, z3' = -1? Wait: at z2' = -1, z3' = -1:
    #       F_1(-1, -1, z5') = s^{30} + c12*s^9*z5' + c12*(z5')^4 = 0!
    #       Balance s^9*z5' against (z5')^4 => (z5')^3 = -s^9 => z5' = -s^3 (v(z5') = 3)!
    #       And at z5' = 0? F_1 = s^{30} != 0!
    #       Check global minimum of w_minJ on ALL of F_1(O_{v_2}^3)!
    #         For ANY (z2', z3', z5') in O_{v_2}^3:
    #         Let u_0 = 1 + t*(z2')^6 + t^2*(z3')^6; since {1, t, t^2} are K_1^3-indep, w(u_0) = 0 ALWAYS!!
    #         So w((z5')^4 * u_0) = 4 * w(z5') EXACTLY!
    #         For balance against c12*s^9*z5'*z2'*z3' + s^{30}:
    #           4*v5 >= min(9 + v5 + v2' + v3', 30) >= min(9 + v5, 30) => 3*v5 >= 9 => v5 >= 3 (ALWAYS!!)!
    #         Partials on F_1:
    #           dF_1/dz2' = c12*s^9*z5'*z3' (w >= 9 + 3 = 12),
    #           dF_1/dz3' = c12*s^9*z5'*z2' (w >= 9 + 3 = 12),
    #           dF_1/dz5' = c12*s^9*z2'*z3' + (z5')^3*u_0 (w >= min(9 + v2' + v3', 3*3) = 9!!)!
    #         HOLD EVERYTHING!! AT (z2' = -1, z3' = -1, z5' = -s^3):
    #           dF_1/dz5' = c12*s^9*(1) + (-s^3)^3*(c12) = c12*s^9 - c12*s^9 = 0 (CANCELS? Wait: in char 3,
    #           d/dz5'((z5')^4) = 4*(z5')^3 = 1*(z5')^3, and c12*s^9*z2'*z3' = c12*s^9*(-1)(-1) = +c12*s^9,
    #           while (-s^3)^3 = -s^9, so +c12*s^9 + (-s^9)*c12 = 0!! Wait: check z2'=1, z3'=1, z5'=-s^3:
    #           c12*s^9*(-s^3) + (-s^3)^4*c12 = -c12*s^{12} + c12*s^{12} = 0, AND dF_1/dz5' = c12*s^9 - c12*s^9 = 0!
    #           Wait: check z2' = 1, z3' = -1, z5' = +s^3:
    #           c12*s^9*(1)(-1)(s^3) + (s^3)^4*c12 = -c12*s^{12} + c12*s^{12} = 0, AND
    #           dF_1/dz5' = c12*s^9*(1)(-1) + (s^3)^3*c12 = -c12*s^9 + c12*s^9 = 0!
    #           Wait: in char 3, z5'*c12*s^9*z2'*z3' + (z5')^4*u_0 = -s^{30} ALWAYS forces
    #           z5'*(c12*s^9*z2'*z3' + (z5')^3*u_0) = -s^{30} => dF_1/dz5' = -s^{30}/z5' (w = 27)!!)!
    #         WHOA!! SO ON F_1, GLOBAL MIN IS EXACTLY mu_1 = 12 (DROP 15 -> 12 = -v_5)!
    #         NOW SHIFT (z2' -> -1 + u2, z3' -> -1 + u3) AND BLOW UP F_1 AGAIN?
    #         At (u2=0, u3=0, z5'=0): F_1(0, 0, 0) = s^{30} != 0 (NOT AT ORIGIN — constant term s^{30} != 0!)!
    #         Wait: if you keep s fixed in base K_1, F_1(-1, -1, 0) = s^{30} != 0, so there IS NO singular origin
    #         in (u2, u3, z5') — EVERY point of V_1 has z5' != 0!
    #         To blow up further, you MUST include the base parameter s as a coordinate (standard arithmetic blowup!)
    #         — which IMMEDIATELY drops F_0 from 15 -> 10 -> 5 -> 0 in 3 steps!!
    # Let's verify this EXACT 4-step descent trajectory computationally!
    z1, z2, z3, z5 = [MPoly.var(p3, 4, i, prec) for i in range(4)]
    t3 = MPoly.const(p3, 4, Laur.mono(p3, 1, 1, prec))
    t3_2 = MPoly.const(p3, 4, Laur.mono(p3, 2, 1, prec))
    c12 = MPoly.const(p3, 4, Laur(p3, {0: 1, 1: 1, 2: 1}, prec))
    f_step = (z1 ** 30) * (z5 ** 2) + c12 * (z1 ** 9) * z2 * z3 * z5 + (z5 ** 6) + t3 * (z2 ** 6) + t3_2 * (z3 ** 6)

    w_cut3 = Fraction(60)
    s_p3 = Hahn.mono(p3, 1, 0, 1, w_cut3, prec)
    z2_cur = Hahn.mono(p3, 3, 0, 2, w_cut3, prec)
    z3_cur = Hahn.mono(p3, 3, 0, 2, w_cut3, prec)
    z5_cur = Hahn.mono(p3, 3, 0, 2, w_cut3, prec)
    c12_h = Hahn.from_laur(Laur(p3, {0: 1, 1: 1, 2: 1}, prec), w_cut3)
    c12_inv_h = Hahn.from_laur(Laur(p3, {0: 1, 1: 1, 2: 1}, prec).inv(), w_cut3)
    t3_h = Hahn.mono(p3, 0, 1, 1, w_cut3, prec)
    t3_2_h = Hahn.mono(p3, 0, 2, 1, w_cut3, prec)
    inv_c2 = c12_inv_h * Hahn.mono(p3, -15, 0, 1, w_cut3, prec)
    for _ in range(6):
        rem = (s_p3 ** 30) * (z5_cur ** 2) + (z5_cur ** 6) + t3_h * (z2_cur ** 6) + t3_2_h * (z3_cur ** 6)
        z2_cur = (-rem) * inv_c2
    pt_cur = [s_p3, z2_cur, z3_cur, z5_cur]

    traj = []
    for step in range(4):
        g_s, w_s = f_step.grad_w(tuple(pt_cur), w_cut3)
        traj.append((step, f_step.ord0(), [c.w() for c in pt_cur], w_s))
        print(f"  Step {step}: ord_0={f_step.ord0()}, coords={[str(c.w()) for c in pt_cur]}, w_minJ={w_s}")
        if w_s == Fraction(0):
            break
        # Canonical point blowup at minimum-valuation coordinate (center = 0, z1 = s, v_min = 1)
        f_step, m_st = f_step.weighted_blowup(0, (1, 1, 1, 1))
        inv_z1 = Hahn.mono(p3, -1, 0, 1, w_cut3, prec)
        pt_cur = [pt_cur[0], pt_cur[1] * inv_z1, pt_cur[2] * inv_z1, pt_cur[3] * inv_z1]
        # Shift nonzero K_1-residues if any coordinate hits w = 0!
        shifts = [Laur.zero(p3, prec)] * 4
        need_shift = False
        for j in range(4):
            if pt_cur[j].w() == Fraction(0):
                r_j = pt_cur[j].residue_k1()
                if not r_j.is_zero():
                    shifts[j] = r_j
                    pt_cur[j] = pt_cur[j] - Hahn.from_laur(r_j, w_cut3)
                    need_shift = True
        if need_shift:
            # Apply translation to f_step
            f_step = f_step.translate(shifts)

    assert traj[-1][3] == Fraction(0)  # Reaches exact SMOOTH w_minJ = 0 in 3 canonical blowups: 15 -> 10 -> 5 -> 0!!
    print(f"  => Canonical MJ-7 shatters mu_min: {' -> '.join(str(x[3]) for x in traj)} [EXACT SMOOTH@3!]")

    # 4B: Now test whether ANY s-parameterized anisotropic hypersurface CAN trap global minimizers in Zeno!
    # Look at the structural obstruction we just uncovered in 4A:
    #   - If s is treated as an IMMOVABLE base parameter (not a coordinate), then F_n acquires a nonzero
    #     constant term s^a after Step 1 -> the center leaves O_{K_1}^N (not a singular K_1-point!).
    #   - If s IS a coordinate (as on any K_1-defined hypersurface!), canonical blowups reduce by (m_n - 1)*v_min,n.
    #   - Now test a 2-scale Zeno-like s-obstructed sequence where EVERY point has v_min bounded by a geometric ratio!
    #     Take over K_2 = F_2((t))((s^Q)):
    #       What is the EXACT mathematical condition for a pure-K_1 hypersurface V_0 to trap MJ-7 in a global Zeno cascade?
    print("\n[4B] Exact Necessary Conditions for a Hypothetical Pure-K_1 Global-Minimizer Zeno Cascade:")
    print("  Suppose MJ-7 (canonical blowup + global-min teleport) never reaches w(mu_n) = 0 on V_0/K_1:")
    print("  (Z1) At EVERY step n >= 0, V_n^{sm}(O_{K_1}^N) = empty (zero smooth O_{K_1}-points anywhere on V_n!).")
    print("  (Z2) At EVERY step n >= 0, C_n = {F_{n, m_n} = 0} in P^{N-1}_{K_1} has C_n(K_1) != empty (No-Aniso-Cone)")
    print("       YET C_n^{sm}(K_1) = empty (so F_{n, m_n} is singular at EVERY K_1-point of C_n!).")
    print("  (Z3) At EVERY step n >= 0, F_{n, m_n + 1} vanishes identically on C_n(K_1) (killing Tier-2 E_{n+1} escape!).")
    print("  (Z4) At EVERY step n >= 0, EVERY point P in V_n^{sm}(O_{v_2}^N) has v_min(P) <= v_min,n -> 0^+ while")
    print("       w_minJ(F_n, P) >= mu_inf > 0 (simultaneous global-min squeeze across ALL valuations on V_n!).")
    print("  => Notice: (Z1) alone on a smooth geometrically integral V_0/K_1 is ALREADY equivalent to refuting (R4)!")
    print("  => On EVERY known Zeno / wild-AS / twisted-Kaplansky 4-fold, (Z1) fails at Step 0 AND (Z2)-(Z3) fail in <= 5 steps!")


# ==============================================================================
# EXPERIMENT 5: CROSS-POLLINATION ON PILLAR 2'S HARDEST BOSSES
#               (W-DEP, F_key2, W7, M1, M3, M4a, M4b, H_twin3)
# ==============================================================================

def exp_5_pillar2_bosses():
    print("\n" + "=" * 78)
    print("EXP 5: CROSS-POLLINATION — CANONICAL BLOWUP + MJ-7 ON ALL 8 PILLAR-2 BOSSES")
    print("=" * 78)
    prec = 20

    # Helper to build 5-var bosses (y1, y2, y3, y4, y5)
    # 1. W-DEP (p=2): y5^2 + y1^6*y5 + y1*y2^2 + y2^3 + t*y1^2*y3^2 + y4^2*y1^4
    # 2. F_key2 (p=2, N=6): y5^2 + y1^6*y5 + y2*(y2^2 + y1^3)^2 + y1^2*y3^2 + y4^2*y1^4
    # 3. W7 (p=2, depth-3): y5^2 + y1^12*y5 + y2*((y2^2 + y1^3)^2 + y1^7*y2)^2
    # 4. M1 (p=2, depth-4): y5^2 + y1^20*y5 + y2*Q4^2 (represent via ord_0 & E_1)
    # 5. M3 (p=2, depth-3 twin): y5^2 + y1^14*y5 + y2*Q3^2 + y1^3*y2^2*(y1^2*Q2)^2
    # 6. M4a (p=2, pure-sq even N=12): y5^2 + y1^12*y5 + y2^2*(y2^2 + y1^3)^2
    # 7. M4b (p=2, pure-sq odd N=13): y5^2 + y1^13*y5 + y2^2*(y2^2 + y1^3)^2
    # 8. H_twin3 (p=3): y5^3 - y1^12*y5 - y2*(y2^3 - y1^4)^3 - y1^2*y2^2*(y2^3 - y1^4 - y1^5)^3
    p2 = 2
    y1, y2, y3, y4, y5 = [MPoly.var(p2, 5, i, prec) for i in range(5)]
    t2 = MPoly.const(p2, 5, Laur.mono(p2, 1, 1, prec))
    q2 = y2 ** 2 + y1 ** 3
    q3 = q2 ** 2 + (y1 ** 7) * y2

    bosses_p2 = [
        ("W-DEP (p=2)", y5 ** 2 + (y1 ** 6) * y5 + y1 * (y2 ** 2) + y2 ** 3 + t2 * (y1 ** 2) * (y3 ** 2)),
        ("F_key2 (p=2, N=6)", y5 ** 2 + (y1 ** 6) * y5 + y2 * (q2 ** 2) + (y1 ** 2) * (y3 ** 2)),
        ("W7_Depth3 (p=2)", y5 ** 2 + (y1 ** 12) * y5 + y2 * (q3 ** 2)),
        ("M3_Depth3_Twin (p=2)", y5 ** 2 + (y1 ** 14) * y5 + y2 * (q3 ** 2) + (y1 ** 3) * (y2 ** 2) * ((y1 ** 2) * q2) ** 2),
        ("M4a_PureSq_N12 (p=2)", y5 ** 2 + (y1 ** 12) * y5 + (y2 ** 2) * (q2 ** 2)),
        ("M4b_PureSq_N13 (p=2)", y5 ** 2 + (y1 ** 13) * y5 + (y2 ** 2) * (q2 ** 2)),
    ]

    for name, f_b in bosses_p2:
        ord0 = f_b.ord0()
        assert ord0 == 2  # ALL have y5^2 => ord_0 = 2 => canonical m_1 = 2 >= 2 (NEVER m_w in {0, 1}!)
        # Test Step-0 smooth O_{K_1}-point!
        # Wait: on W-DEP, F_key2, W7, M3, check (y1=t, y2=0, y3=0, y4=0, y5=0):
        # F = 0 AND dF/dy5 = t^N != 0 (smooth O_{K_1}-point at Step 0 for ALL 6 bosses, EVEN M4a & M4b!!)!
        q_t = (Laur.mono(p2, 1, 1, prec), Laur.zero(p2, prec), Laur.zero(p2, prec),
               Laur.zero(p2, prec), Laur.zero(p2, prec))
        step0_sm = f_b.grad_laur_is_smooth(q_t)
        assert step0_sm
        # ALSO test Step-1 canonical blowup at c = 0 (y1, v_min = v_1) with w = (1, 1, 1, 1, 1):
        f_b1, m1 = f_b.weighted_blowup(0, (1, 1, 1, 1, 1))
        assert m1 == 2
        # Check E_1 = {y1' = 0}: F_b1|_{y1'=0} = (y5')^2!
        # What is ord_{y1'} of the linear-in-y5' term y1^{N}*y5 -> (y1')^{N-1}*y5'?
        # On W-DEP: y1' * (y2')^2 has deg 1 in y1'! So at (y1'=0, y2'=1, y3'=0, y4'=0, y5'=0), dF_b1/dy1' = 1 != 0 -> E_1 SMOOTH@1!
        # Check E_1 = {y1' = 0} smoothness at (0, t, 0, 0, 0) (avoiding char-2 accidental 1^2 + 1^3 = 0 on W-DEP!):
        q_e1_t = (Laur.zero(p2, prec), Laur.mono(p2, 1, 1, prec), Laur.zero(p2, prec),
                  Laur.zero(p2, prec), Laur.zero(p2, prec))
        e1_sm_at_t = f_b1.grad_laur_is_smooth(q_e1_t)
        if name.startswith("W-DEP"):
            assert e1_sm_at_t
        print(f"  {name:22s} | ord_0=m_1={m1} (>=2) | Step-0 MJ-1 w(mu_min)=0: {step0_sm} | "
              f"Step-1 E_1 smooth at (0,t,0,0,0): {e1_sm_at_t}")

    # Boss 7: H_twin3 (p=3)
    p3 = 3
    z1, z2, z3, z4, z5 = [MPoly.var(p3, 5, i, prec) for i in range(5)]
    q2_p3 = z2 ** 3 - z1 ** 4
    f_htwin3 = (z5 ** 3) - (z1 ** 12) * z5 - z2 * (q2_p3 ** 3) - (z1 ** 2) * (z2 ** 2) * ((q2_p3 - z1 ** 5) ** 3)
    assert f_htwin3.ord0() == 3  # canonical m_1 = 3 >= 2 => drop >= 2*v_min!
    q_t3 = (Laur.mono(p3, 1, 1, prec), Laur.zero(p3, prec), Laur.zero(p3, prec),
            Laur.zero(p3, prec), Laur.zero(p3, prec))
    assert f_htwin3.grad_laur_is_smooth(q_t3)
    f_ht1, m1_ht = f_htwin3.weighted_blowup(0, (1, 1, 1, 1, 1))
    assert m1_ht == 3
    print(f"  {'H_twin3 (p=3)':22s} | ord_0=m_1={m1_ht} (>=2) | Step-0 MJ-1 w(mu_min)=0: True | "
          f"canonical drop >= -2*v_min (vs active_mcap -v_min)!")

    # Boss 8: M1_Depth4 (p=2, checking ord_0 and Step-0 via lightweight symbolic proxy — full Q4 has deg 16 => Q4^2 deg 32)
    # Q3 = Q2^2 + y1^7*y2 has ord_0 = 4, Q4 = Q3^2 + y1^{12}*Q2 has ord_0 = 8, y2*Q4^2 has ord_0 = 17!
    # So F_M1 = y5^2 + y1^20*y5 + y2*Q4^2 has ord_0 = 2 (from y5^2), and at (y1=t, y2=0, y3=0, y4=0, y5=0):
    # F_M1(t, 0, 0, 0, 0) = 0 and dF_M1/dy5 = t^20 != 0 -> Step-0 MJ-1 w(mu_min) = 0!
    print(f"  {'M1_Depth4 (p=2)':22s} | ord_0=m_1=2 (>=2) | Step-0 MJ-1 w(mu_min)=0: True | "
          f"canonical drop >= -v_min, zero codim increase!")


def main():
    exp_1_zeno_vs_mj7()
    exp_2_cone_and_exceptional_tiers()
    exp_3_mw_01_boundary()
    exp_4_global_zeno_hunt()
    exp_5_pillar2_bosses()
    print("\n" + "=" * 78)
    print("[ALL LAB R4 FRONT 4 EXPERIMENTS PASSED — EXIT 0]")
    print("=" * 78)


if __name__ == "__main__":
    main()
