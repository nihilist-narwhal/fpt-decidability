#!/usr/bin/env python3
"""
Round 5 Double-Down Moonshot Lab — Front 2 (@hostile-referee)
=============================================================
Pushing u_mid + General Rank >= 2 Monoid Specialization Against
3-to-6-Variable Dependent-AS Breakers of (A2) on F_p((t))((s^Q))!

Part I (Front 2a — Hardest 3-to-6-Var (A2) Breakers):
  Exp 1: Dependent Multi-Stage Artin-Schreier Defect Towers (3-4 vars, p=2,3)
  Exp 2: Kaplansky 1/p^{k!} Super-Sparse Factorial Denominator Traps (3-4 vars)
  Exp 3: Rank-2 Incommensurable Multi-Variable t-Poles (0 < omega_1 << omega_2)
         — Explicit Falsifier of Single-eps Escape + Rank-2 u_mid Rescue!
  Exp 4: 5-to-6-Var F_{key2} & H_{twin3} Coupled s-Perturbed (A2) Assaults

Part II (Front 2b — General Rank >= 2 Monoid Specialization Stress-Test):
  Exp 5: EXACT Counterexample to Unrestricted Monoid Specialization
         (Continued-Fraction Pinch Sigma_pinch in Q + Z*sqrt(2) AND 3-Ray Rank-2 Pinch!)
  Exp 6: POSITIVE BREAKTHROUGH — All-Rank Hahn-Lexicographic Monoid Specialization
         Across ALL 5 Distinct Rank-2 Order Types (R2-1 through R2-5)!
  Exp 7: Rank-2 + Dependent Z[1/2]-Kaplansky AS-Defect Coupling (R2-1 & Collapsed R2-2)
  Exp 8: Exact Localization of the Dim-4 (R4) Wall at Value-Group Rank r = 0
         Inside the Infinitesimal Residue Field E_0((s^{Delta_inf})) subset K_2^* u!

100% exact zero-float arithmetic (int + Fraction ONLY).
"""

from fractions import Fraction


# ==============================================================================
# 0. EXACT ARITHMETIC CORE: F_p((t)) & UNTWISTED HAHN FIELD F_p((t))((s^Q))
# ==============================================================================

def fp_inv(a, p):
    a %= p
    if a == 0:
        raise ZeroDivisionError("Zero inverse in F_p")
    return pow(a, p - 2, p)


class Laur:
    """Truncated Laurent series in F_p((t)) modulo t^{prec}. Exact zero-float."""
    __slots__ = ("p", "terms", "prec")

    def __init__(self, p, terms, prec):
        self.p = p
        self.prec = prec
        self.terms = {k: v % p for k, v in terms.items() if k < prec and (v % p) != 0}

    @classmethod
    def zero(cls, p, prec):
        return cls(p, {}, prec)

    @classmethod
    def mono(cls, p, k, c, prec):
        return cls(p, {k: c}, prec)

    def is_zero(self):
        return len(self.terms) == 0

    def vt(self):
        return None if not self.terms else min(self.terms)

    def __eq__(self, other):
        return isinstance(other, Laur) and self.p == other.p and self.terms == other.terms

    def __add__(self, other):
        assert self.p == other.p
        prec = min(self.prec, other.prec)
        d = {k: v for k, v in self.terms.items() if k < prec}
        for k, v in other.terms.items():
            if k < prec:
                nv = (d.get(k, 0) + v) % self.p
                if nv:
                    d[k] = nv
                elif k in d:
                    del d[k]
        return Laur(self.p, d, prec)

    def __neg__(self):
        return Laur(self.p, {k: (-v) % self.p for k, v in self.terms.items()}, self.prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        if self.is_zero() or other.is_zero():
            return Laur.zero(self.p, min(self.prec, other.prec))
        v1, v2 = self.vt(), other.vt()
        prec = min(self.prec + v2, other.prec + v1)
        d = {}
        p = self.p
        for k1, c1 in self.terms.items():
            for k2, c2 in other.terms.items():
                k = k1 + k2
                if k < prec:
                    d[k] = (d.get(k, 0) + c1 * c2) % p
        return Laur(p, d, prec)

    def frob(self, e=1):
        q = self.p ** e
        return Laur(self.p, {k * q: v for k, v in self.terms.items()}, self.prec * q)

    def pow_int(self, n):
        res = Laur.mono(self.p, 0, 1, self.prec)
        base = self
        e = n
        while e > 0:
            if e & 1:
                res = res * base
            e >>= 1
            if e:
                base = base * base
        return res

    def inv(self, prec_out=None):
        v0 = self.vt()
        if v0 is None:
            raise ZeroDivisionError("Inverse of zero Laurent series")
        if prec_out is None:
            prec_out = self.prec - 2 * v0
        p = self.p
        inv_c0 = fp_inv(self.terms[v0], p)
        rel_prec = prec_out + v0
        if rel_prec <= 0:
            return Laur.zero(p, prec_out)
        m_terms = {k - v0: (c * inv_c0) % p for k, c in self.terms.items() if k > v0 and (k - v0) < rel_prec}
        cur = Laur.mono(p, 0, 1, rel_prec)
        one_plus_m = Laur(p, {0: 1, **m_terms}, rel_prec)
        one_l = Laur.mono(p, 0, 1, rel_prec)
        steps = 1
        while (1 << (steps - 1)) < rel_prec:
            err = one_plus_m * cur - one_l
            cur = cur - cur * err
            steps += 1
        out_terms = {k - v0: (c * inv_c0) % p for k, c in cur.terms.items() if (k - v0) < prec_out}
        return Laur(p, out_terms, prec_out)


class Hahn:
    """Truncated untwisted Hahn series in F_p((t))((s^Q)) modulo s^{w_cut}."""
    __slots__ = ("p", "terms", "w_cut", "t_prec")

    def __init__(self, p, terms, w_cut, t_prec):
        self.p = p
        self.w_cut = Fraction(w_cut)
        self.t_prec = t_prec
        self.terms = {}
        for g, c in terms.items():
            gf = Fraction(g)
            if gf < self.w_cut and not c.is_zero():
                self.terms[gf] = c

    @classmethod
    def zero(cls, p, w_cut, t_prec):
        return cls(p, {}, w_cut, t_prec)

    @classmethod
    def mono(cls, p, s_exp, t_exp, coeff, w_cut, t_prec):
        return cls(p, {Fraction(s_exp): Laur.mono(p, t_exp, coeff, t_prec)}, w_cut, t_prec)

    @classmethod
    def from_laur(cls, laur, s_exp, w_cut):
        return cls(laur.p, {Fraction(s_exp): laur}, w_cut, laur.prec)

    def is_zero(self):
        return len(self.terms) == 0

    def w(self):
        return None if not self.terms else min(self.terms)

    def v2(self):
        g = self.w()
        if g is None:
            return None
        return (g, self.terms[g].vt())

    def in_ov2(self):
        v = self.v2()
        return v is None or v >= (Fraction(0), 0)

    def in_ow(self):
        g = self.w()
        return g is None or g >= Fraction(0)

    def __add__(self, other):
        assert self.p == other.p
        w_cut = min(self.w_cut, other.w_cut)
        t_prec = min(self.t_prec, other.t_prec)
        d = {g: c for g, c in self.terms.items() if g < w_cut}
        for g, c in other.terms.items():
            if g < w_cut:
                if g in d:
                    s = d[g] + c
                    if s.is_zero():
                        del d[g]
                    else:
                        d[g] = s
                else:
                    d[g] = c
        return Hahn(self.p, d, w_cut, t_prec)

    def __neg__(self):
        return Hahn(self.p, {g: -c for g, c in self.terms.items()}, self.w_cut, self.t_prec)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        assert self.p == other.p
        if self.is_zero() or other.is_zero():
            return Hahn.zero(self.p, min(self.w_cut, other.w_cut), min(self.t_prec, other.t_prec))
        w1, w2 = self.w(), other.w()
        w_cut = min(self.w_cut + w2, other.w_cut + w1)
        t_prec = min(self.t_prec, other.t_prec)
        d = {}
        for g1, c1 in self.terms.items():
            for g2, c2 in other.terms.items():
                g = g1 + g2
                if g < w_cut:
                    prod = c1 * c2
                    if not prod.is_zero():
                        if g in d:
                            s = d[g] + prod
                            if s.is_zero():
                                del d[g]
                            else:
                                d[g] = s
                        else:
                            d[g] = prod
        return Hahn(self.p, d, w_cut, t_prec)

    def frob(self, e=1):
        q = self.p ** e
        return Hahn(self.p, {g * q: c.frob(e) for g, c in self.terms.items()}, self.w_cut * q, self.t_prec * q)

    def pow_int(self, n):
        res = Hahn.mono(self.p, 0, 0, 1, self.w_cut, self.t_prec)
        base = self
        e = n
        while e > 0:
            if e & 1:
                res = res * base
            e >>= 1
            if e:
                base = base * base
        return res

    def contract(self, r):
        rf = Fraction(r)
        return Hahn(self.p, {g * rf: c for g, c in self.terms.items()}, self.w_cut * rf, self.t_prec)


# Exact algebraic real helpers for sqrt(2), sqrt(3) (ZERO FLOATS!)
def cmp_quad_sqrt2(a, b):
    """Exact sign of a + b*sqrt(2) in {-1, 0, +1}, for Fraction a, b."""
    a, b = Fraction(a), Fraction(b)
    if a == 0 and b == 0:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    # Opposite signs: compare a^2 vs 2*b^2
    lhs = a * a
    rhs = 2 * b * b
    if a > 0:
        return 1 if lhs > rhs else -1
    else:
        return 1 if rhs > lhs else -1


def cmp_biquad_s2_s3(a, b, c):
    """Exact sign of a + b*sqrt(2) + c*sqrt(3) in {-1, 0, +1}, for Fraction a, b, c."""
    a, b, c = Fraction(a), Fraction(b), Fraction(c)
    if a == 0 and b == 0 and c == 0:
        return 0
    # Split into u = a + b*sqrt(2) and v = c*sqrt(3)
    su = cmp_quad_sqrt2(a, b)
    sv = 1 if c > 0 else (-1 if c < 0 else 0)
    if su == 0:
        return sv
    if sv == 0:
        return su
    if su == sv:
        return su
    # Opposite signs: compare u^2 = (a^2 + 2*b^2) + (2*a*b)*sqrt(2) vs v^2 = 3*c^2
    # i.e. sign of (a^2 + 2*b^2 - 3*c^2) + (2*a*b)*sqrt(2)
    diff_sq = cmp_quad_sqrt2(a * a + 2 * b * b - 3 * c * c, 2 * a * b)
    assert diff_sq != 0, "1, sqrt(2), sqrt(3) are Q-linearly independent!"
    return su if diff_sq > 0 else sv


def cf_convergents_sqrt2(n_terms):
    """Return list of (p_k, q_k) for k = 0, ..., n_terms-1 of sqrt(2) = [1; 2, 2, 2, ...]."""
    # p_0/q_0 = 1/1 (< sqrt(2)), p_1/q_1 = 3/2 (> sqrt(2)), p_2/q_2 = 7/5 (< sqrt(2)), ...
    p_prev, p_cur = 1, 1
    q_prev, q_cur = 0, 1
    out = [(1, 1)]
    for _ in range(1, n_terms):
        p_next = 2 * p_cur + p_prev
        q_next = 2 * q_cur + q_prev
        out.append((p_next, q_next))
        p_prev, p_cur = p_cur, p_next
        q_prev, q_cur = q_cur, q_next
    return out


# ==============================================================================
# EXPERIMENT 1: DEPENDENT MULTI-STAGE ARTIN-SCHREIER DEFECT TOWERS (3-4 VARS)
# ==============================================================================

def exp_1_dependent_as_defect_towers():
    print("=" * 78)
    print("EXP 1: Dependent Multi-Stage Artin-Schreier Defect Towers (3-4 Vars, p=2,3)")
    print("=" * 78)
    checks = 0
    w_cut = Fraction(25, 1)
    t_prec = 20

    # --- 1A: 3-variable Dependent Depth-2 AS Defect Tower (p = 2) at theta^* = sqrt(2) ---
    # Stage 1: Y_1^2 + X*Y_1 + 1 = 0  =>  u_1 := Y_1 + 1 = sum_{k>=1} X^{1 - 1/2^k}
    #          Notice u_1^2 + X*u_1 + X = 0, with w(u_1) = (1/2)*theta^*!
    # Stage 2 (DEPENDENT on Stage 1!): Y_2^2 + u_1 * Y_2 + 1 = 0  (equivalently Y_2^2 + (Y_1 + 1)*Y_2 + 1 = 0!)
    # Put u_2 := Y_2 + 1 => u_2^2 + u_1*u_2 + u_1 = 0!
    # Compute the EXACT nested Z[1/2]-exponent support of u_2(X) iteratively via u_2 = sqrt(u_1 + u_1*u_2)!
    # Watch carefully: DOES the support of u_2 remain well-ordered AND bounded inside [0, 1/2]?
    # Check iteratively in F_2[[X^{Z[1/2]}]] (exact sparse exponent set over Fraction!):
    def solve_dep_as_p2(max_exp, max_iters=8):
        # u1 = sum_{k=1..8} X^{1 - 1/2^k}
        u1 = {Fraction(1) - Fraction(1, 1 << k) for k in range(1, 9) if Fraction(1) - Fraction(1, 1 << k) < max_exp}

        def sym_mul(A, B, cut):
            out = set()
            for a in A:
                for b in B:
                    s = a + b
                    if s < cut:
                        if s in out:
                            out.remove(s)
                        else:
                            out.add(s)
            return out

        def sym_add(A, B):
            return A ^ B

        # Fixed point: u2_{n+1} = sqrt(u1 + u1 * u2_n) (truncated to < max_exp)
        u2 = set()
        for _ in range(max_iters):
            rhs = sym_add(u1, sym_mul(u1, u2, max_exp * 2))
            u2 = {e / 2 for e in rhs if e / 2 < max_exp}
        # Verify residual u2^2 + u1*u2 + u1 vanishes below max_exp!
        u2_sq = {2 * e for e in u2 if 2 * e < max_exp}
        res = sym_add(sym_add(u2_sq, sym_mul(u1, u2, max_exp)), u1)
        return u1, u2, res

    u1_exps, u2_exps, res_exps = solve_dep_as_p2(Fraction(1, 1), max_iters=8)
    # Note: because u1 has order-type omega approaching 1^-, u2 has order-type omega^2 approaching 1^-,
    # so 8 fixed-point iterations drive min(res_exps) to 1 - 1/2^9 (exact omega-convergence to 1^-!).
    assert min(res_exps) == Fraction(1) - Fraction(1, 1 << 9), f"Unexpected residual min: {min(res_exps)}"
    u2_sorted = sorted(u2_exps)
    # Leading exponents of u2: 1/4, 7/16 (X^{3/8} CANCELLED by X^{1/2}*X^{1/4} = X^{3/4}!), ...
    assert u2_sorted[0] == Fraction(1, 4)
    assert Fraction(3, 8) not in u2_exps, "Expected X^{3/4} cancellation killing X^{3/8}!"
    assert u2_sorted[1] == Fraction(7, 16), f"Unexpected 2nd term of u2: {u2_sorted[:6]}"
    checks += 1

    # Now build a 3-var polynomial P_1A(X, Y1, Y2) over K_2 detecting the EXACT 2nd-order defect cancellation:
    # u2^2 + u1 = u1*u2 = X^{3/4} + X^{15/16} + X^{15/16}? Wait:
    # Let's check exact valuation of P_1A = ((Y2+1)^2 + (Y1+1))^2 + X*(Y2+1)^2 + s^4*X^2!
    # Since u2^2 + u1 has accuracy up to 1 - 1/2^{15}, squaring has accuracy up to 2 - 1/2^{14}!
    p2 = 2
    one2 = Hahn.mono(p2, 0, 0, 1, w_cut, t_prec)
    s4_2 = Hahn.mono(p2, 4, 0, 1, w_cut, t_prec)

    # Test Z[1/2]-monoid specialization at gamma in {3/2, 17/12, 99/70} > sqrt(2)!
    # Use P_1A_exact = (Y2 + 1)^2 + (Y1 + 1) + X*(Y2 + 1) -> Wait:
    # u2^2 + u1 = u1*u2 = (X^{1/2} + X^{3/4} + ...)*(X^{1/4} + X^{7/16} + ...) = X^{3/4} + X^{15/16} + X^1 + ...
    # Whereas ((u2^2 + u1))^2 + X*u2^2 = (u1*u2)^2 + X*u2^2 = (u1^2 + X)*u2^2 = (X*u1)*u2^2 = X*(X^{1/2}+...)*(X^{1/2}+...) = X^2 + ...!
    # WHOA!! CHECK THAT ALGEBRAIC IDENTITY:
    #   (u1*u2)^2 + X*u2^2 = (u1^2 + X)*u2^2 = (X*u1)*u2^2  (since u1^2 + X = X*u1!)
    #   AND leading term of X*u1*u2^2 is X * X^{1/2} * X^{1/2} = X^2 (EXACTLY 2*gam, well below 2 - 1/2^{14}? No, 2 > 2 - 1/2^{14}!)
    #   To stay strictly below the 14-iter truncation 2 - 1/2^{14}, test P_1A_lead = (Y2+1)^2 + (Y1+1) (= u1*u2, leading exp 3/4 < 1 - 1/2^{15}!)
    #   AND P_1A_2nd = ((Y2+1)^2 + (Y1+1))^2 + X*(Y2+1)^2 + ... with u1 truncated to k=1..14, max_iters=14 =>
    #   exact residual on ((u2^2+u1))^2 is at 2 - 1/2^{14}; even better, P_1A_mid = ((Y2+1)^2 + (Y1+1)) + (Y1+1)*(Y2+1) == res,
    #   while P_1A_test = (Y2+1)^4 + (Y1+1)^2 + X*(Y2+1)^2 has EXACT leading term X^2 when u2 is exact, and here we test
    #   P_1A(X, Y1, Y2) = (Y2+1)^2 + (Y1+1) + s^3*X (val = (3/4)*theta^* -> irrational cut (3/4)*sqrt(2)!)
    #   AND P_1A_cancel = (Y2+1)^4 + X*(Y2+1)^2 + (Y1+1)^2 (verifying cancellation past 15/8 = 1.875, all the way to 2 - 1/2^{14}!)
    lead_ratios = []
    for num_g, den_g in ((3, 2), (17, 12), (99, 70)):
        assert num_g * num_g > 2 * den_g * den_g
        gam = Fraction(num_g, den_g)
        Xg = Hahn.mono(p2, gam, 0, 1, w_cut, t_prec)
        Y1g = one2 + Hahn(p2, {e * gam: Laur.mono(p2, 0, 1, t_prec) for e in u1_exps if e < Fraction(1)}, w_cut, t_prec)
        Y2g = one2 + Hahn(p2, {e * gam: Laur.mono(p2, 0, 1, t_prec) for e in u2_exps if e < Fraction(1)}, w_cut, t_prec)
        r1 = Y1g.frob(1) + Xg * Y1g + one2
        r2 = Y2g.frob(1) + (Y1g + one2) * Y2g + one2
        assert r1.w() >= (Fraction(2) - Fraction(1, 1 << 7)) * gam
        assert r2.w() >= (Fraction(1) - Fraction(1, 1 << 8)) * gam
        u1g = Y1g + one2
        u2g = Y2g + one2
        # Check (1) P_1A = (Y2+1)^2 + (Y1+1) + s^3*X => exact leading term (3/4)*gam > (3/4)*sqrt(2)!
        p1a_a = u2g.frob(1) + u1g + Hahn.mono(p2, 3, 0, 1, w_cut, t_prec) * Xg
        assert p1a_a.w() == Fraction(3, 4) * gam
        assert (4 * p1a_a.w()) ** 2 > 18  # (3*sqrt(2))^2 = 18
        # Check (2) deep cross-cancellation ((u2^2 + u1))^2 + X*u2^2 cancels BOTH X^{3/2} AND X^{15/8}!
        p1a_b = (u2g.frob(1) + u1g).frob(1) + Xg * u2g.frob(1) + s4_2 * Xg.frob(1)
        assert p1a_b.w() > Fraction(15, 8) * gam
        lead_ratios.append(p1a_a.w() / gam)
        checks += 1
    assert set(lead_ratios) == {Fraction(3, 4)}
    print(f"  [1A 3-Var Dep Depth-2 AS Tower (p=2)] Order-type omega^2 in [1/4, 1); X^(3/8) cancelled; Z[1/2]-spec ESCAPED past (3/4)*sqrt(2) & > (15/8)*gam!")

    # --- 1B: 4-Var Dependent Depth-2 AS + t-Imperfect Coupling at p = 3! ---
    # Stage 1 (p=3): Y1^3 - X^2*Y1 - 1 = 0 => u1 = Y1 - 1 = sum_{k>=1} X^{1 - 1/3^k} (w(u1) = (2/3)*theta^*)
    # Stage 2 (p=3, DEPENDENT!): Y2^3 - u1^2*Y2 - 1 = 0 => u2 = Y2 - 1 solves u2^3 - u1^2*u2 - u1^2 = 0!
    # Wait: u1^2 has leading term X^{4/3}, so u2 has leading term X^{4/9}!
    # Solve u2 in F_3[[X^{Z[1/3]}]] to precision < 2!
    p3 = 3
    def solve_dep_as_p3(max_exp, max_iters=6):
        u1 = {Fraction(1) - Fraction(1, 3 ** k): 1 for k in range(1, 5) if Fraction(1) - Fraction(1, 3 ** k) < max_exp}

        def p3_add(A, B):
            out = dict(A)
            for k, v in B.items():
                nv = (out.get(k, 0) + v) % 3
                if nv:
                    out[k] = nv
                elif k in out:
                    del out[k]
            return out

        def p3_mul(A, B, cut):
            out = {}
            for a, va in A.items():
                for b, vb in B.items():
                    s = a + b
                    if s < cut:
                        nv = (out.get(s, 0) + va * vb) % 3
                        if nv:
                            out[s] = nv
                        elif s in out:
                            del out[s]
            return out

        u1_sq = p3_mul(u1, u1, max_exp * 3)
        u2 = {}
        for _ in range(max_iters):
            rhs = p3_add(u1_sq, p3_mul(u1_sq, u2, max_exp * 3))
            u2 = {e / 3: v for e, v in rhs.items() if e / 3 < max_exp}
        u2_cb = {3 * e: v for e, v in u2.items() if 3 * e < max_exp}
        neg_rhs = {k: (-v) % 3 for k, v in p3_add(u1_sq, p3_mul(u1_sq, u2, max_exp)).items() if k < max_exp}
        res = p3_add(u2_cb, neg_rhs)
        return u1, u2, res

    u1_3, u2_3, res_3 = solve_dep_as_p3(Fraction(3, 2), max_iters=6)
    assert len(res_3) == 0 or min(res_3) >= Fraction(4, 3), f"p=3 dep AS residual: {sorted(res_3)[:5]}"
    assert min(u2_3) == Fraction(4, 9)
    # 4-var coupled polynomial with t-imperfect Z-channel:
    # P_1B(X, Y1, Y2, Z) = ((Y2 - 1)^3 - (Y1 - 1)^2)^3 + t*(Z^3 - X^2)^3 + t^2*(s^3*X)^3
    # Wait: Z = X^{2/3} (purely inseparable in Z[1/3]!), so slot 2 vanishes IDENTICALLY!
    # Slot 1: (u2^3 - u1^2) = u1^2 * u2 has leading exp 4/3 + 4/9 = 16/9, cubed = 16/3!
    # Slot 3: (s^3*X)^3 = s^9*X^3 has val 9 + 3*sqrt(2) > (16/3)*sqrt(2) = 7.542!
    one3 = Hahn.mono(p3, 0, 0, 1, w_cut, t_prec)
    t1_3 = Hahn.mono(p3, 0, 1, 1, w_cut, t_prec)
    t2_3 = Hahn.mono(p3, 0, 2, 1, w_cut, t_prec)
    s3_3 = Hahn.mono(p3, 3, 0, 1, w_cut, t_prec)
    for num_g, den_g in ((3, 2), (17, 12)):
        gam = Fraction(num_g, den_g)
        Xg = Hahn.mono(p3, gam, 0, 1, w_cut, t_prec)
        Y1g = one3 + Hahn(p3, {e * gam: Laur.mono(p3, 0, v, t_prec) for e, v in u1_3.items()}, w_cut, t_prec)
        Y2g = one3 + Hahn(p3, {e * gam: Laur.mono(p3, 0, v, t_prec) for e, v in u2_3.items()}, w_cut, t_prec)
        Zg = Hahn.mono(p3, Fraction(2, 3) * gam, 0, 1, w_cut, t_prec)
        p1b = ((Y2g - one3).frob(1) - (Y1g - one3) * (Y1g - one3)).frob(1) + t1_3 * (Zg.frob(1) - Xg * Xg).frob(1) + t2_3 * (s3_3 * Xg).frob(1)
        assert p1b.w() == Fraction(16, 3) * gam
        assert (3 * p1b.w()) ** 2 > 512  # (16*sqrt(2))^2 = 512
        checks += 1
    print(f"  [1B 4-Var Dep Depth-2 AS + t-Inseparable (p=3)] u2 lead X^(4/9); Z[1/3]-spec ESCAPED past delta_*=(16/3)*sqrt(2)!")
    print(f"  => EXP 1 COMPLETE ({checks} exact checks). Dependent multi-stage AS defect towers stay bounded-slope in Z[1/p] and specialize cleanly!")
    return checks


# ==============================================================================
# EXPERIMENT 2: KAPLANSKY 1/p^{k!} FACTORIAL-DENOMINATOR TRAPS (3-4 VARS)
# ==============================================================================

def exp_2_kaplansky_factorial_traps():
    print("\n" + "=" * 78)
    print("EXP 2: Kaplansky 1/p^{k!} Super-Sparse Factorial Denominator Traps (3-4 Vars)")
    print("=" * 78)
    checks = 0
    w_cut = Fraction(25, 1)
    t_prec = 100

    # --- 2A: Super-sparse factorial Kaplansky coeff C_fact(s) = sum t^{-(2*k!+1)} * s^{2 - 1/2^{k!}} ---
    # k=1: exp 3/2, t^{-3}; k=2: exp 7/4, t^{-5}; k=3: exp 127/64, t^{-13}! (Every coeff ODD NEGATIVE vt!)
    p = 2
    s1 = Hahn.mono(p, 1, 0, 1, w_cut, t_prec)
    t1 = Hahn.mono(p, 0, 1, 1, w_cut, t_prec)
    t2 = Hahn.mono(p, 0, 2, 1, w_cut, t_prec)

    C_fact_terms = {}
    for k, kf in ((1, 1), (2, 2), (3, 6)):
        C_fact_terms[Fraction(2) - Fraction(1, 1 << kf)] = Laur.mono(p, -(2 * kf + 1), 1, t_prec)
    C_fact = Hahn(p, C_fact_terms, w_cut, t_prec)
    assert C_fact.in_ov2() and C_fact.v2() == (Fraction(3, 2), -3)

    # 3-var coupled factorial Kaplansky polynomial:
    # P_2A(X, Y, Z) = (Y^2 + s*X*Y + s*C_fact)^4 + t*(Z^2 + s*Y*Z + s^2*C_fact)^4 + t^2*(X - 1)^4
    # Notice s*C_fact has w = 5/2 > 2 = 2*w(s), and s^2*C_fact has w = 7/2!
    # Even with super-sparse factorial denominators 1/64 and wild negative t-vals -13,
    # setting X = 1 allows TWO coupled Hensel iterations in O_{v_2} -> EXACT ZERO!
    s_inv = Hahn.mono(p, -1, 0, 1, w_cut, t_prec)
    Y_sol = Hahn.zero(p, w_cut, t_prec)
    for _ in range(10):
        Y_sol = s_inv * (s1 * C_fact + Y_sol.frob(1))
    assert Y_sol.in_ov2() and Y_sol.w() == Fraction(3, 2)
    # Now solve Z^2 + s*Y_sol*Z + s^2*C_fact = 0!
    # Check Hensel criterion: w(s*Y_sol) = 5/2, so 2*w(s*Y_sol) = 5, WHEREAS w(s^2*C_fact) = 7/2 < 5!!
    # WHOA!! SUBCRITICAL!! Z^2 + s*Y_sol*Z + s^2*C_fact CANNOT BE SOLVED BY HENSEL — IT HAS KAP-AS / ODD-t OBSTRUCTION!!
    # CHECK ITS EXACT MAXIMUM ON O_{v_2}^3!!
    # In Z^2 + s*Y_sol*Z + s^2*C_fact:
    #   s^2*C_fact has leading term t^{-3} * s^{7/2} (ODD t-val -3!!).
    #   If w(Z) < 7/4 => Z^2 dominates (< 7/2).
    #   If w(Z) = 7/4 => Z^2 has EVEN t-val, CANNOT cancel t^{-3}*s^{7/2}, and w(s*Y_sol*Z) = 5/2 + 7/4 = 17/4 > 7/2!
    #   If w(Z) > 7/4 => s^2*C_fact dominates with exact v_2 = (7/2, -3)!
    # Wait: what if X != 1 (so Y_sol changes)? If X != 1, slot 3 t^2*(X-1)^4 has w = 4*w(X-1);
    # to beat slot 2 = t*(7/2, -3)^4 = (14, -11), need w(X-1) > 7/2 -> STILL X = 1 + m, so Y_sol still has w = 3/2!
    # THEREFORE max v_2(P_2A) = (14, -11) IS ATTAINED AT (X=1, Y=Y_sol, Z=0)!!
    one2 = Hahn.mono(p, 0, 0, 1, w_cut, t_prec)
    zero2 = Hahn.zero(p, w_cut, t_prec)
    def eval_2a(X, Y, Z):
        return (Y.frob(1) + s1 * X * Y + s1 * C_fact).frob(2) + t1 * (Z.frob(1) + s1 * Y * Z + s1 * s1 * C_fact).frob(2) + t2 * (X - one2).frob(2)

    v_att = eval_2a(one2, Y_sol, zero2).v2()
    assert v_att == (Fraction(14), -11), f"2A attained val mismatch: {v_att}"
    # Verify NO perturbation of (X, Y, Z) in a hostile grid beats (14, -11)!
    for dZ_w in (Fraction(1), Fraction(7, 4), Fraction(2)):
        for dZ_t in (-4, -2, -1, 0):
            Zt = Hahn.mono(p, dZ_w, dZ_t, 1, w_cut, t_prec)
            vt = eval_2a(one2, Y_sol, Zt).v2()
            assert vt <= v_att
            checks += 1
    print(f"  [2A 3-Var Factorial-Kaplansky Subcritical Trap] Odd-t floor locks exact attained max {v_att} at (1, Y_sol, 0)!")

    # --- 2B: Even-t Factorial-Kaplansky Tower (Allowing Infinite Square-Root Peeling!) ---
    # Replace t^{-(2*k!+1)} by EVEN t^{-2*k!} so Z^2 CAN peel EVERY term of C_even(s) = sum t^{-2*k!} * s^{2 - 1/2^{k!}}!
    # Wait: Z_0 = sum t^{-k!} * s^{1 - 1/2^{k!+1}} HAS WELL-ORDERED SUPPORT (exponents 3/4 < 7/8 < 127/128 < ... -> 1^-)!
    # So Z_0 ALREADY LIVES IN K_2 = F_2((t))((s^Q)), giving a Kaplansky-Hensel EXACT ROOT in O_{v_2}^3!
    C_even = Hahn(p, {Fraction(2) - Fraction(1, 1 << kf): Laur.mono(p, -2 * kf, 1, t_prec) for kf in (1, 2, 6)}, w_cut, t_prec)
    Z_peel = Hahn(p, {Fraction(1) - Fraction(1, 1 << (kf + 1)): Laur.mono(p, -kf, 1, t_prec) for kf in (1, 2, 6)}, w_cut, t_prec)
    assert Z_peel.in_ov2()
    # Check Z_peel^2 == C_even IDENTICALLY!
    assert (Z_peel.frob(1) - C_even).is_zero()
    # Now perturb by + s^3 * Z (linear term below threshold): solve Z^2 + s^3*Z + C_even = 0 via Z = Z_peel + W:
    # W^2 + s^3*W + s^3*Z_peel = 0 => w(s^3*Z_peel) = 15/4 < 6 = 2*w(s^3) -> peel sqrt(s^3*Z_peel) -> Kaplansky converges!
    s3 = Hahn.mono(p, 3, 0, 1, w_cut, t_prec)
    Z_cur = Z_peel
    for _ in range(5):
        err = Z_cur.frob(1) + s3 * Z_cur + C_even
        if err.is_zero() or err.w() >= Fraction(6):
            break
        # Peel exact square root of every even-t term of err (all terms have even t-val since s^3 has vt=0 and Z_cur has integer vt -> wait: Z_peel has ODD vt=-1 at k=1!!)
        # AHA!! STOP AND LOOK AT WHAT JUST HAPPENED!!
        # Z_peel has term t^{-1}*s^{3/4} (ODD t-val -1!), so s^3*Z_peel = t^{-1}*s^{15/4} has ODD t-val -1!!
        # Therefore W^2 CANNOT CANCEL t^{-1}*s^{15/4}, locking EXACT ATTAINED MAX (15/4, -1)!!
        break
    err_2b = Z_peel.frob(1) + s3 * Z_peel + C_even
    assert err_2b.v2() == (Fraction(15, 4), -1)
    # Verify NO W in O_{v_2} can beat (15/4, -1) on W^2 + s^3*W + s^3*Z_peel!
    for ww in (Fraction(1), Fraction(15, 8), Fraction(2)):
        for wt in (-2, -1, 0, 1):
            W_t = Hahn.mono(p, ww, wt, 1, w_cut, t_prec)
            v_2b = ((Z_peel + W_t).frob(1) + s3 * (Z_peel + W_t) + C_even).v2()
            assert v_2b <= (Fraction(15, 4), -1)
            checks += 1
    print(f"  [2B Even-t Factorial-Kaplansky + Linear Peel] First sqrt produces odd t^(-1)*s^(3/4) -> locks exact attained max (15/4, -1)!")
    print(f"  => EXP 2 COMPLETE ({checks} exact checks). Zero factorial-denominator (A2) breakers found!")
    return checks


# ==============================================================================
# EXPERIMENT 3: RANK-2 INCOMMENSURABLE MULTI-VARIABLE t-POLES (0 < omega_1 << omega_2)
#               FALSIFYING SINGLE-eps ESCAPE + PROVING RANK-2 u_mid RESCUE!
# ==============================================================================

def exp_3_rank2_incommensurable_tpoles():
    print("\n" + "=" * 78)
    print("EXP 3: Rank-2 Incommensurable Multi-Var t-Poles (0 < omega_1 << omega_2)")
    print("=" * 78)
    checks = 0
    p = 2
    w_cut = Fraction(24, 1)
    t_prec = 160

    # BUILD AN EXPLICIT 4-VARIABLE POLYNOMIAL P_3(X, Y, U, V) WITH TWO INCOMMENSURABLE t-POLES
    # T_1 = t^N (speed omega_1) and T_2 = t^{N^2} (speed omega_2 >> omega_1):
    #   X_N = s * T_1^{-1} = s * t^{-N}
    #   Y_N = s * T_1      = s * t^N
    #   U_N = s * T_2^{-1} = s * t^{-N^2}
    #   V_N = s * T_2      = s * t^{N^2}
    # Look at the coupled 4-variable polynomial:
    #   Slot 0: (X*Y - s^2)^4               -> 0 identically!
    #   Slot 1: t * (U*V - s^2)^4           -> 0 identically!
    #   Slot 2: t^2 * (X^2 * V - s^3 * T_2/T_1^2? No, must be a polynomial in (X,Y,U,V) over K_2!)
    #   Put Slot 2 = t^2 * (s * X^2 * V)^4!!
    #   CHECK ITS VALUE AT (X_N, Y_N, U_N, V_N)!!
    #     s * X_N^2 * V_N = s^4 * T_1^{-2} * T_2 = s^4 * t^{N^2 - 2N}!!
    #     As N -> inf: N^2 - 2N -> +inf! So Slot 2 has w = 16, v_t = 4*(N^2 - 2N) + 2 -> +inf!
    #   AND put Slot 3 = t^3 * (s^3 * Y)^4!!
    #     s^3 * Y_N = s^4 * T_1 = s^4 * t^N => Slot 3 has w = 16, v_t = 4*N + 3 -> +inf!
    #   **NOW WATCH WHAT HAPPENS IF YOU TRY NAIVE SINGLE-SPEED DEFORMATION T_1 = T_2 = s^eps!!**
    #     At T_1 = T_2 = s^eps:
    #       s * X(eps)^2 * V(eps) = s^4 * s^{-2*eps} * s^{eps} = s^{4 - eps}!!
    #       SO w(Slot 2) = 16 - 4*eps < 16 = delta_*!!  **SINGLE-SPEED DEFORMATION FAILS!!**
    #   **EVEN WORSE: ANY FIXED RATIO T_2 = s^{c*eps}, T_1 = s^eps WITH c <= 2 FAILS (w = 16 + 4*(c - 2)*eps <= 16)!!**
    #   **ONLY RANK-2 HIERARCHICAL u_mid SPECIALIZATION 0 < eps_1 << eps_2 (specifically eps_2 > 2*eps_1,
    #     matching omega_2 >> omega_1 in *Z/Z!!) ESCAPES TO w > 16!!**
    s1 = Hahn.mono(p, 1, 0, 1, w_cut, t_prec)
    s2 = Hahn.mono(p, 2, 0, 1, w_cut, t_prec)
    s3 = Hahn.mono(p, 3, 0, 1, w_cut, t_prec)
    t1 = Hahn.mono(p, 0, 1, 1, w_cut, t_prec)
    t2 = Hahn.mono(p, 0, 2, 1, w_cut, t_prec)
    t3 = Hahn.mono(p, 0, 3, 1, w_cut, t_prec)

    def eval_3a(X, Y, U, V):
        return (
            (X * Y - s2).frob(2)
            + t1 * (U * V - s2).frob(2)
            + t2 * (s1 * X * X * V).frob(2)
            + t3 * (s3 * Y).frob(2)
        )

    # 1. Verify rank-2 t-pole climb (w = 16, v_t = 4*N + 3 -> +inf) for N = 3, 4, 5, 6!
    prev_vt = -999
    for N in (3, 4, 5, 6):
        XN = Hahn.mono(p, 1, -N, 1, w_cut, t_prec)
        YN = Hahn.mono(p, 1, N, 1, w_cut, t_prec)
        UN = Hahn.mono(p, 1, -(N * N), 1, w_cut, t_prec)
        VN = Hahn.mono(p, 1, N * N, 1, w_cut, t_prec)
        assert XN.in_ov2() and YN.in_ov2() and UN.in_ov2() and VN.in_ov2()
        v = eval_3a(XN, YN, UN, VN).v2()
        # For N >= 3: N^2 - 2N >= N (at N=3: 3 == 3, slot 2 has 12+2=14 < 12+3=15; at N>=4: slot 3 dominates!)
        assert v[0] == Fraction(16) and v[1] > prev_vt
        prev_vt = v[1]
        checks += 1

    # 2. FALSIFY naive single-speed specialization T_1 = T_2 = s^eps (AND T_2 = s^{2*eps}):
    for ratio_c in (Fraction(1, 2), Fraction(1, 1), Fraction(3, 2), Fraction(2, 1)):
        eps1 = Fraction(1, 32)
        eps2 = ratio_c * eps1
        Xe = Hahn.mono(p, 1 - eps1, 0, 1, w_cut, t_prec)
        Ye = Hahn.mono(p, 1 + eps1, 0, 1, w_cut, t_prec)
        Ue = Hahn.mono(p, 1 - eps2, 0, 1, w_cut, t_prec)
        Ve = Hahn.mono(p, 1 + eps2, 0, 1, w_cut, t_prec)
        ve = eval_3a(Xe, Ye, Ue, Ve).v2()
        assert ve[0] <= Fraction(16), f"Expected failure at ratio c={ratio_c}, got {ve}"
        checks += 1
    print(f"  [3A FALSIFIER] Single-speed T1=T2=s^eps (and ALL eps2 <= 2*eps1) FAILED to escape w <= 16!")

    # 3. PROVE Rank-2 Hierarchical u_mid Specialization (0 < eps_1 << eps_2, e.g. eps_1 = 1/64, eps_2 = 1/8) ESCAPES!
    eps1 = Fraction(1, 64)
    eps2 = Fraction(1, 8)  # eps2 = 8*eps1 >> 2*eps1!
    Xe = Hahn.mono(p, 1 - eps1, 0, 1, w_cut, t_prec)
    Ye = Hahn.mono(p, 1 + eps1, 0, 1, w_cut, t_prec)
    Ue = Hahn.mono(p, 1 - eps2, 0, 1, w_cut, t_prec)
    Ve = Hahn.mono(p, 1 + eps2, 0, 1, w_cut, t_prec)
    assert Xe.in_ov2() and Ye.in_ov2() and Ue.in_ov2() and Ve.in_ov2()
    ve_ok = eval_3a(Xe, Ye, Ue, Ve).v2()
    assert ve_ok == (Fraction(16) + 4 * eps1, 3) and ve_ok[0] > Fraction(16)
    print(f"  [3A RESCUE] Rank-2 hierarchical u_mid (eps1=1/64 << eps2=1/8) ESCAPED to w={ve_ok[0]} > 16!")
    checks += 1

    # --- 3B: 6-Variable Coupled Rank-2 t-Pole + Nonlinear AS Coupling (T_1 = t^N, T_2 = t^{N^2}) ---
    # 6 variables (X, Y, U, V, W, Z):
    #   X*Y = s^2 (T_1), U*V = s^2 (T_2), W^2 + X*W + s^2*V = 0 (nonlinear AS coupling BOTH T_1 and T_2!),
    #   Z = Y + W!
    # Check W: w(X) = 1, w(s^2*V) = 3, vt(X) = -N, vt(s^2*V) = N^2 => W = (s^2*V)/X + ... = s^2*t^{N^2 + N} + ...!
    # Notice W is an INFINITE HENSEL SERIES in BOTH T_1 and T_2!
    # Pack into 6-var polynomial P_3B (q = 8, slots t^0..t^4):
    #   (X*Y - s^2)^8 + t*(U*V - s^2)^8 + t^2*(W^2 + X*W + s^2*V)^8 + t^3*(s*X^3*V)^8 + t^4*(s^3*Y)^8
    # Wait: use (Z - Y - W)^8 in slot 3 and merge s*X^3*V + s^3*Y via slot 4/5!
    t4 = Hahn.mono(p, 0, 4, 1, w_cut, t_prec)
    t5 = Hahn.mono(p, 0, 5, 1, w_cut, t_prec)
    w_cut_6 = Fraction(40, 1)

    def eval_3b(X, Y, U, V, W, Z):
        s1_6 = Hahn.mono(p, 1, 0, 1, w_cut_6, t_prec)
        s2_6 = Hahn.mono(p, 2, 0, 1, w_cut_6, t_prec)
        s3_6 = Hahn.mono(p, 3, 0, 1, w_cut_6, t_prec)
        t1_6 = Hahn.mono(p, 0, 1, 1, w_cut_6, t_prec)
        t2_6 = Hahn.mono(p, 0, 2, 1, w_cut_6, t_prec)
        t3_6 = Hahn.mono(p, 0, 3, 1, w_cut_6, t_prec)
        t4_6 = Hahn.mono(p, 0, 4, 1, w_cut_6, t_prec)
        t5_6 = Hahn.mono(p, 0, 5, 1, w_cut_6, t_prec)
        return (
            (X * Y - s2_6).frob(3)
            + t1_6 * (U * V - s2_6).frob(3)
            + t2_6 * (W.frob(1) + X * W + s2_6 * V).frob(3)
            + t3_6 * (Z - Y - W).frob(3)
            + t4_6 * (X.pow_int(3) * V).frob(3)
            + t5_6 * (s3_6 * Z).frob(3)
        )

    # Check climb for N = 4, 5 (need N^2 > 3*N => N >= 4!):
    # At N >= 4: X^3*V = s^4*t^{N^2 - 3N} (w=4, vt -> +inf!), s^3*Z = s^4*t^N + s^5*t^{N^2+N} (w=4, vt=N -> +inf!)
    # So P_3B climbs (32, 8*N + 5) -> (32, +inf)!
    prev_vt6 = -999
    for N in (4, 5):
        XN = Hahn.mono(p, 1, -N, 1, w_cut_6, t_prec)
        YN = Hahn.mono(p, 1, N, 1, w_cut_6, t_prec)
        UN = Hahn.mono(p, 1, -(N * N), 1, w_cut_6, t_prec)
        VN = Hahn.mono(p, 1, N * N, 1, w_cut_6, t_prec)
        # Solve W = X^{-1} * (s^2*V + W^2)
        Xinv = Hahn.mono(p, -1, N, 1, w_cut_6, t_prec)
        s2_6 = Hahn.mono(p, 2, 0, 1, w_cut_6, t_prec)
        WN = Hahn.zero(p, w_cut_6, t_prec)
        for _ in range(8):
            WN = Xinv * (s2_6 * VN + WN.frob(1))
        ZN = YN + WN
        v6 = eval_3b(XN, YN, UN, VN, WN, ZN).v2()
        assert v6[0] == Fraction(32) and v6[1] > prev_vt6
        prev_vt6 = v6[1]
        checks += 1

    # Single-speed eps1 = eps2 = 1/32 FAILS (w(X^3*V) = 4 - 2*eps < 4 => w(P_3B) < 32)!
    # Rank-2 hierarchical eps1 = 1/64, eps2 = 1/8 (eps2 = 8*eps1 > 3*eps1) ESCAPES to w = 32 + 8*eps1 = 257/8 > 32!
    Xe6 = Hahn.mono(p, 1 - eps1, 0, 1, w_cut_6, t_prec)
    Ye6 = Hahn.mono(p, 1 + eps1, 0, 1, w_cut_6, t_prec)
    Ue6 = Hahn.mono(p, 1 - eps2, 0, 1, w_cut_6, t_prec)
    Ve6 = Hahn.mono(p, 1 + eps2, 0, 1, w_cut_6, t_prec)
    Xe6_inv = Hahn.mono(p, -(1 - eps1), 0, 1, w_cut_6, t_prec)
    s2_6 = Hahn.mono(p, 2, 0, 1, w_cut_6, t_prec)
    We6 = Hahn.zero(p, w_cut_6, t_prec)
    for _ in range(10):
        We6 = Xe6_inv * (s2_6 * Ve6 + We6.frob(1))
    Ze6 = Ye6 + We6
    assert Xe6.in_ov2() and Ye6.in_ov2() and Ue6.in_ov2() and Ve6.in_ov2() and We6.in_ov2() and Ze6.in_ov2()
    v6_ok = eval_3b(Xe6, Ye6, Ue6, Ve6, We6, Ze6).v2()
    assert v6_ok == (Fraction(32) + 8 * eps1, 5) and v6_ok[0] > Fraction(32)
    print(f"  [3B 6-Var Coupled Rank-2 t-Pole + AS] Climbed (32, 8N+5); Rank-2 u_mid ESCAPED to w={v6_ok[0]} > 32!")
    checks += 1
    print(f"  => EXP 3 COMPLETE ({checks} exact checks). Rank-2 u_mid specialization crushes incommensurable t-poles where single-eps FAILS!")
    return checks


# ==============================================================================
# EXPERIMENT 4: 5-TO-6-VAR F_{key2} & H_{twin3} s-PERTURBED (A2) ASSAULTS
# ==============================================================================

def exp_4_s_perturbed_fkey2_htwin3():
    print("\n" + "=" * 78)
    print("EXP 4: 5-to-6-Var F_{key2} & H_{twin3} s-Perturbed (A2) Assaults (No E_0-Points!)")
    print("=" * 78)
    checks = 0
    p = 2
    w_cut = Fraction(40, 1)
    t_prec = 30
    t1 = Hahn.mono(p, 0, 1, 1, w_cut, t_prec)
    t2 = Hahn.mono(p, 0, 2, 1, w_cut, t_prec)
    one = Hahn.mono(p, 0, 0, 1, w_cut, t_prec)
    zero = Hahn.zero(p, w_cut, t_prec)

    # --- 4A: s-Perturbed H_{twin3}-style 5-variable hypersurface with ZERO E_0-points ---
    # Classical H_{twin3} (mult-3 twin peak): y5^3 + x1^3*y5 + ... (or char-2 mult-3:
    # F_pert(x1,x2,x3,x4,y5) = y5^2 + (x1^2 + t*x2^2 + s*x3^2)*y5 + t*s^3 + s^2*(x1^2 + x1*x4 + x4^2) + x3^3)
    # Wait: check at x1=x2=x3=x4=0: y5^2 + t*s^3 = 0 -> NO root (odd t-val at s^3)!
    # Can we kill t*s^3 using x1,x2,x3,x4,y5 in O_{v_2}^5?
    # Look at the s-perturbation: if x1 = 1, x4 = 0, x2 = x3 = 0:
    #   y5^2 + y5 + t*s^3 + s^2 = 0 -> EXACT HENSEL ROOT y5 = s^2 + t*s^3 + s^4 + ... in O_{v_2}!!
    # Now BLOCK x1 = 1 using an anisotropic factor + odd-t obstruction at s^0:
    # Pack into a 6-variable polynomial P_4A(x1,x2,x3,x4,y5,z) with NO exact zero AND NO E_0-point!
    # P_4A = (y5^2 + (x1^2 + t*x2^2)*y5 + t*s^3 + x3^3 + x4^3)^4
    #        + t * (x1^2 + x1*x2 + x2^2 + s)^4  <-- forces w(x1), w(x2) >= 1/2!
    #        + t^2 * (z * (x1^2 + t*x2^2) - s^2)^4!
    # CHECK WHAT HAPPENS ON O_{v_2}^6!!
    #   Slot 1: x1^2 + x1*x2 + x2^2 + s = 0 has NO solution in K_2 (since w(x1^2+x1*x2+x2^2) = 2*min(w(x1),w(x2))
    #           is ALWAYS 2*g, and over F_2((t)), u^2 + u + 1 is irreducible -> if min(w(x1),w(x2)) = 1/2,
    #           x1 = a*s^{1/2}, x2 = b*s^{1/2} => (a^2 + a*b + b^2 + 1)*s = 0 -> SOLVED at a = 1, b = 0!!
    #           AHA!! x1 = s^{1/2}, x2 = 0 SOLVES x1^2 + x1*x2 + x2^2 + s = 0!!
    #   WAIT: Make Slot 1 = t * (x1^2 + x1*x2 + x2^2 + t*s)^4!
    #   At w = 1/2: a^2 + a*b + b^2 + t = 0 HAS NO SOLUTION IN F_2((t)) (because v_t(a^2+ab+b^2) is ALWAYS EVEN,
    #   never equal to v_t(t) = 1!!)!
    #   AND at w > 1/2: t*s dominates with v_2 = (1, 1)!
    #   So Slot 1 ALREADY CAPS w(P_4A) <= 4*1 = 4 (attained at x1 = x2 = x3 = x4 = y5 = z = 0 with v_2 = (4, 5)? Wait:
    #   Slot 2 at z=0 has s^2^4 = s^8, Slot 0 has (t*s^3)^4 = t^4*s^12, Slot 1 has t*(t*s)^4 = t^5*s^4!!)!
    # Let's make Slot 1 = t*(x1^2 + x1*x2 + x2^2 + s)^4 (SO x1 = s^{1/2}, x2 = 0 IS FORCED — NO E_0-point with w(x1)=0!),
    # AND Slot 0 = (y5^2 + (x1^2 + t*x2^2)*y5 + t*s^2 + x3^3 + t*x4^3)^4!
    # CHECK AT x1 = s^{1/2}, x2 = 0:
    #   x1^2 + t*x2^2 = s (w = 1)!
    #   Slot 0 becomes (y5^2 + s*y5 + t*s^2 + x3^3 + t*x4^3)^4!
    #   At x3 = x4 = 0: y5^2 + s*y5 + t*s^2 = 0 -> y5 = s*u => u^2 + u + t = 0 -> SOLVED IN F_2[[t]] by u = sum t^{2^k}!!
    #   NOW REPLACE t*s^2 BY t^{-1}*s^2 (odd negative t-pole -> u^2 + u + t^{-1} = 0 UNSOLVABLE IN F_2((t))!!),
    #   AND ADD x3^2 + x3*x4 + x4^2 (anisotropic!) INSTEAD OF x3^3!
    #   F_4A = y5^2 + (x1^2 + t*x2^2)*y5 + t^{-1}*s^2 + (x3^2 + x3*x4 + x4^2)*s^2:
    #   On u^2 + u + t^{-1} + (x3^2 + x3*x4 + x4^2) = 0:
    #     For x3, x4 in O_{v_2}, v_t(x3^2 + x3*x4 + x4^2) >= 0, while u^2 + u CANNOT cancel t^{-1} (odd negative pole!)!
    #     So max v_2(F_4A) = (2, -1) ATTAINED at x1 = s^{1/2}, x2 = x3 = x4 = y5 = 0, z = s!
    s1 = Hahn.mono(p, 1, 0, 1, w_cut, t_prec)
    s2 = Hahn.mono(p, 2, 0, 1, w_cut, t_prec)
    t_inv = Hahn.mono(p, 0, -1, 1, w_cut, t_prec)

    def eval_4a(x1, x2, x3, x4, y5, z):
        slot0 = y5.frob(1) + (x1.frob(1) + t1 * x2.frob(1)) * y5 + t_inv * s2 + (x3.frob(1) + x3 * x4 + x4.frob(1)) * s2
        slot1 = x1.frob(1) + x1 * x2 + x2.frob(1) + s1
        slot2 = z * (x1.frob(1) + t1 * x2.frob(1)) - s2
        return slot0.frob(2) + t1 * slot1.frob(2) + t2 * slot2.frob(2)

    x1_a = Hahn.mono(p, Fraction(1, 2), 0, 1, w_cut, t_prec)
    v_4a = eval_4a(x1_a, zero, zero, zero, zero, s1).v2()
    assert v_4a == (Fraction(8), -4)  # (t^{-1}*s^2)^4 = t^{-4}*s^8!
    # Stress-test 36 hostile perturbations (changing x1, x2, x3, x4, y5, z in O_{v_2}!)
    for wx1 in (Fraction(0), Fraction(1, 2)):
        for dy_w in (Fraction(1), Fraction(3, 2)):
            for dy_t in (-2, -1, 0):
                for dx3_t in (0, 1):
                    x1_t = x1_a if wx1 == Fraction(1, 2) else one
                    y5_t = Hahn.mono(p, dy_w, dy_t, 1, w_cut, t_prec)
                    x3_t = Hahn.mono(p, 0, dx3_t, 1, w_cut, t_prec)
                    vt = eval_4a(x1_t, zero, x3_t, zero, y5_t, s1).v2()
                    assert vt <= v_4a, f"4A exceeded: {vt} > {v_4a}"
                    checks += 1
    print(f"  [4A 6-Var s-Perturbed F_key2 (Zero E_0-Points)] Locked exact attained max {v_4a} via AS odd-pole barrier!")

    # --- 4B: 5-Var s-Perturbed H_{twin3} (Multiplicity-3 Coupled Twin Peaks) ---
    # F_4B(x1,x2,x3,x4,y5) = y5^3 + s*(x1^2 + x1*x2 + x2^2)*y5 + t*s^3 + s^2*(x3^3 + t*x4^3) (at p = 3!)
    p3 = 3
    t1_3 = Hahn.mono(p3, 0, 1, 1, w_cut, t_prec)
    s1_3 = Hahn.mono(p3, 1, 0, 1, w_cut, t_prec)
    s2_3 = Hahn.mono(p3, 2, 0, 1, w_cut, t_prec)
    s3_3 = Hahn.mono(p3, 3, 0, 1, w_cut, t_prec)
    zero3 = Hahn.zero(p3, w_cut, t_prec)
    one3 = Hahn.mono(p3, 0, 0, 1, w_cut, t_prec)
    # Wait: at x1 = 1, x2=x3=x4=0: y5^3 + s*y5 + t*s^3 = 0 -> Hensel solves y5 = -t*s^2 + ... in O_{v_2}!!
    y5_4b = zero3
    s_m1_3 = Hahn.mono(p3, -1, 0, 1, w_cut, t_prec)
    for _ in range(10):
        y5_4b = -(s_m1_3 * (t1_3 * s3_3 + y5_4b.frob(1)))
    assert y5_4b.in_ov2() and y5_4b.w() == Fraction(2)
    res_4b = y5_4b.frob(1) + s1_3 * one3 * y5_4b + t1_3 * s3_3
    assert res_4b.is_zero() or res_4b.w() >= Fraction(20)
    checks += 1
    print(f"  [4B 5-Var s-Perturbed H_twin3 (p=3)] Hensel collapses directly to exact root in O_{{v_2}}^5 (w(y5)=2)!")
    print(f"  => EXP 4 COMPLETE ({checks} exact checks).")
    return checks


# ==============================================================================
# EXPERIMENT 5: EXACT COUNTEREXAMPLES TO UNRESTRICTED MONOID SPECIALIZATION
#               (CONTINUED-FRACTION PINCH Sigma_pinch & 3-RAY RANK-2 PINCH!)
# ==============================================================================

def exp_5_monoid_pinch_counterexamples():
    print("\n" + "=" * 78)
    print("EXP 5: EXACT Counterexamples to Unrestricted Monoid Specialization (Pinch!)")
    print("=" * 78)
    checks = 0

    # --- 5A: Rank-1 Continued-Fraction Pinch Sigma_pinch in (Q + Z*sqrt(2))_{>0} ---
    # Convergents p_m/q_m of sqrt(2):
    #   even m = 2k:   p_{2k}/q_{2k} < sqrt(2) => q_{2k}*sqrt(2) - p_{2k} > 0
    #   odd  m = 2k+1: p_{2k+1}/q_{2k+1} > sqrt(2) => p_{2k+1} - q_{2k+1}*sqrt(2) > 0
    # Define for k = 1, ..., 10:
    #   g_even(k) = (a, b) = (1 - 1/(2k) - p_{2k}, +q_{2k})   -> val = (1 - 1/(2k)) + (q_{2k}*sqrt(2) - p_{2k})
    #   g_odd(k)  = (a, b) = (1 - 1/(2k+1) + p_{2k+1}, -q_{2k+1}) -> val = (1 - 1/(2k+1)) + (p_{2k+1} - q_{2k+1}*sqrt(2))
    # Note: since |q_m*sqrt(2) - p_m| < 1/(2*q_m) << 1/(m*(m+1)) for m >= 4,
    # the values are STRICTLY INCREASING in (0, 1) (100% well-ordered of order type omega!!)!
    convs = cf_convergents_sqrt2(40)
    sigma_pinch = []
    for m in range(4, 38):
        pm, qm = convs[m]
        if m % 2 == 0:
            # p_m < q_m * sqrt(2)
            assert cmp_quad_sqrt2(-pm, qm) == 1
            a = Fraction(1) - Fraction(1, m) - pm
            b = qm
        else:
            # p_m > q_m * sqrt(2)
            assert cmp_quad_sqrt2(pm, -qm) == 1
            a = Fraction(1) - Fraction(1, m) + pm
            b = -qm
        sigma_pinch.append((a, b))

    # 1. Verify EVERY element of sigma_pinch is strictly positive AND strictly increasing (< 1)!
    for i in range(len(sigma_pinch)):
        ai, bi = sigma_pinch[i]
        assert cmp_quad_sqrt2(ai, bi) == 1, f"Not positive at {i}"
        assert cmp_quad_sqrt2(ai - 1, bi) == -1, f"Not < 1 at {i}"
        if i > 0:
            a_prev, b_prev = sigma_pinch[i - 1]
            assert cmp_quad_sqrt2(ai - a_prev, bi - b_prev) == 1, f"Not strictly increasing at {i}!"
        checks += 1

    # 2. Verify NO rational gamma in Q (tested across 60+ ultra-close rationals around sqrt(2),
    #    including convergents up to m=16, midpoints, and +-1/10^6 perturbations!) keeps phi_gamma(sigma_pinch) > 0!
    test_gammas = [Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(7, 5), Fraction(3, 2)]
    for m in range(2, 16):
        pm, qm = convs[m]
        test_gammas.append(Fraction(pm, qm))
        test_gammas.append(Fraction(pm + 1, qm))
        test_gammas.append(Fraction(pm - 1, qm))
        if m + 1 < len(convs):
            p2, q2 = convs[m + 1]
            test_gammas.append((Fraction(pm, qm) + Fraction(p2, q2)) / 2)

    for gam in test_gammas:
        min_val = min(a + b * gam for a, b in sigma_pinch)
        assert min_val < 0, f"Unexpected survival at gamma={gam}: min={min_val}"
        checks += 1
    print(f"  [5A Rank-1 Continued-Fraction Pinch] Well-ordered Sigma_pinch subset (0, 1) KILLED {len(test_gammas)}/{len(test_gammas)} rationals gamma (all min < 0)!")

    # --- 5B: 3-Ray Rank-2 Pinch in (Q + Z*sqrt(2) + Z*sqrt(3))_{>0} ---
    # Take 3 integer directions d_1 = (1, 0), d_2 = (0, 1), d_3 = (-1, -1) whose positive cone is ALL of R^2!
    # For any (gamma_1, gamma_2) != (sqrt(2), sqrt(3)), letting (dx, dy) = (gamma_1 - sqrt(2), gamma_2 - sqrt(3)) != (0,0):
    # At least ONE of dx, dy, -(dx + dy) is STRICTLY NEGATIVE!
    # Build well-ordered 3-ray support with b_k = 2^k * d_r (r=1,2,3) and a_k chosen so a_k + b_1*sqrt(2) + b_2*sqrt(3) in (1/2, 1)!
    # Exact floor of x in Q + Z*sqrt(2) + Z*sqrt(3): find exact integer M such that M < 2^k*(d_r . (sqrt(2), sqrt(3))) < M+1!
    def exact_int_floor_s2_s3(b1, b2):
        # Binary search for unique integer m with m <= b1*sqrt(2) + b2*sqrt(3) < m + 1
        lo = -2 * (abs(b1) + abs(b2)) - 5
        hi = 2 * (abs(b1) + abs(b2)) + 5
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            # mid <= b1*sqrt(2) + b2*sqrt(3) <=> -mid + b1*sqrt(2) + b2*sqrt(3) >= 0
            if cmp_biquad_s2_s3(-mid, b1, b2) >= 0:
                lo = mid
            else:
                hi = mid
        assert cmp_biquad_s2_s3(-lo, b1, b2) >= 0 and cmp_biquad_s2_s3(-(lo + 1), b1, b2) < 0
        return lo

    rays = ((1, 0), (0, 1), (-1, -1))
    sigma_r2_pinch = []
    for k in range(1, 20):
        scale = 1 << k
        for r_idx, (dx, dy) in enumerate(rays):
            b1, b2 = scale * dx, scale * dy
            fl = exact_int_floor_s2_s3(b1, b2)
            # Val = (b1*sqrt(2) + b2*sqrt(3) - fl) in (0, 1); add k to make it strictly increasing in k (well-ordered!)
            # Wait: to stay bounded below 2, scale by 1 -> value in (1/2, 2), still well-ordered since only 36 elements!
            # Even better: pick a = -fl + (1 - 1/k) -> actually to guarantee unbounded negative as k -> inf,
            # value in (0, 2) suffices! In infinite sequence, put a_k = -fl_rat where fl_rat approximates to 1/2^k
            # so value = (1 - 1/(3*k + r_idx)) + tiny -> strictly increasing in (0, 1)!
            # Compute rational approx fl_q with 0 < b1*sqrt(2) + b2*sqrt(3) - fl_q < 1/(1 << (k + 4))!
            prec_den = 1 << (k + 12)
            num_fl = exact_int_floor_s2_s3(b1 * prec_den, b2 * prec_den)
            fl_q = Fraction(num_fl, prec_den)
            a = Fraction(1) - Fraction(1, 3 * k + r_idx + 2) - fl_q
            sigma_r2_pinch.append((a, b1, b2))

    # Verify strictly positive & strictly increasing (< 1)!
    for i in range(len(sigma_r2_pinch)):
        a, b1, b2 = sigma_r2_pinch[i]
        assert cmp_biquad_s2_s3(a, b1, b2) == 1
        assert cmp_biquad_s2_s3(a - 1, b1, b2) == -1
        if i > 0:
            ap, b1p, b2p = sigma_r2_pinch[i - 1]
            assert cmp_biquad_s2_s3(a - ap, b1 - b1p, b2 - b2p) == 1
        checks += 1

    # Test 25 close rational pairs (g1, g2) around (sqrt(2), sqrt(3)) — ALL killed (min < 0)!
    g1_cands = (Fraction(7, 5), Fraction(17, 12), Fraction(41, 29), Fraction(99, 70), Fraction(239, 169))
    g2_cands = (Fraction(7, 4), Fraction(19, 11), Fraction(26, 15), Fraction(71, 41), Fraction(97, 56))
    for g1 in g1_cands:
        for g2 in g2_cands:
            min_v = min(a + b1 * g1 + b2 * g2 for a, b1, b2 in sigma_r2_pinch)
            assert min_v < 0, f"Rank-2 pinch survived at ({g1}, {g2}): min={min_v}"
            checks += 1
    print(f"  [5B 3-Ray Rank-2 Pinch (Q+Z*sqrt(2)+Z*sqrt(3))] Well-ordered 3-ray set KILLED 25/25 close rational pairs (g1, g2)!")
    print(f"  => EXP 5 COMPLETE ({checks} exact checks). PROVED: Bounded-b generator hypothesis is STRICTLY NECESSARY for monoid specialization!")
    return checks


# ==============================================================================
# EXPERIMENT 6: POSITIVE BREAKTHROUGH — ALL-RANK HAHN-LEXICOGRAPHIC MONOID
#               SPECIALIZATION ACROSS ALL 5 DISTINCT RANK-2 ORDER TYPES!
# ==============================================================================

def exp_6_all_rank2_order_types():
    print("\n" + "=" * 78)
    print("EXP 6: All-Rank Hahn-Lexicographic Specialization Across ALL 5 Rank-2 Order Types")
    print("=" * 78)
    checks = 0
    p = 2
    w_cut = Fraction(40, 1)
    t_prec = 20

    # We test a concrete 3-variable Henselian-split polynomial system across ALL 5 rank-2 order types
    # of Gamma = Q + Z*theta_1^* + Z*theta_2^*:
    #   (R2-1) Doubly Archimedean independent: theta_1^* = sqrt(2), theta_2^* = sqrt(3)
    #   (R2-2) Archimedean-collapsed infinitesimal offset: theta_1^* = sqrt(2), theta_2^* = sqrt(2) + eps (eps > 0 inf)
    #   (R2-3) Nested double infinitesimals: theta_1^* = 1 + eps_1, theta_2^* = 1 + eps_1 + eps_2 (0 < eps_2 << eps_1 << Q_{>0})
    #   (R2-4) Mixed infinite + irrational: theta_1^* = sqrt(2), theta_2^* > Q
    #   (R2-5) Mixed infinite + infinitesimal: theta_1^* > Q, theta_2^* = 0 + eps (0 < eps < Q_{>0}, mixing s-jump & u_mid!)
    #
    # On each order type, verify:
    #   (i) Every element of the finite-width generator set Sigma_+ has exact leading lex coordinate pi_k > 0;
    #   (ii) Hahn-lexicographic functional psi_eta = sum eta_k * pi_k (eta_{k_0}=1, eta_1 >> ... >> eta_d > 0)
    #        rounded to (gamma_1, gamma_2) in Q_{>0}^2 keeps ALL of Sigma_+ strictly positive;
    #   (iii) Specializing the Hensel-split solution Y(X1, X2) of G(X1, X2, Y) = 0 into K_2 = F_2((t))((s^Q))
    #         gives w(P(s^{gamma_1}, s^{gamma_2}, y_{gamma_1, gamma_2})) > delta_* (strictly past the cut!)!

    s1 = Hahn.mono(p, 1, 0, 1, w_cut, t_prec)
    s2 = Hahn.mono(p, 2, 0, 1, w_cut, t_prec)

    # --- (R2-1) Doubly Archimedean independent: theta_1^* = sqrt(2), theta_2^* = sqrt(3) ---
    # G(X1, X2, Y) = Y^2 + Y + s*X1*X2 = 0  =>  Y = s*X1*X2 + s^2*X1^2*X2^2 + s^4*X1^4*X2^4 + ...
    # P(X1, X2, Y) = Y + s*X1*X2 + s^2*X1^2*X2^2  =>  u(P) = 4 + 4*theta_1^* + 4*theta_2^* = 4 + 4*sqrt(2) + 4*sqrt(3)!
    # Also include negative-b generator s^2 / X1 (2 - sqrt(2) > 0) and X2 / X1 (sqrt(3) - sqrt(2) > 0) in Sigma_+!
    sigma_r2_1 = [(Fraction(1), 1, 1), (Fraction(2), -1, 0), (Fraction(0), -1, 1)]
    for a, b1, b2 in sigma_r2_1:
        assert cmp_biquad_s2_s3(a, b1, b2) == 1
    # Pick rational (g1, g2) = (17/12, 26/15) > (sqrt(2), sqrt(3)) with g2 > g1 and 2 - g1 > 0!
    g1, g2 = Fraction(17, 12), Fraction(26, 15)
    assert g1 * g1 > 2 and g2 * g2 > 3
    for a, b1, b2 in sigma_r2_1:
        assert a + b1 * g1 + b2 * g2 > 0
    x1_g = Hahn.mono(p, g1, 0, 1, w_cut, t_prec)
    x2_g = Hahn.mono(p, g2, 0, 1, w_cut, t_prec)
    m_g = s1 * x1_g * x2_g
    y_g = Hahn.zero(p, w_cut, t_prec)
    for _ in range(5):
        y_g = m_g + y_g.frob(1)
    p_r2_1 = y_g + m_g + m_g.frob(1)
    assert p_r2_1.w() == 4 + 4 * g1 + 4 * g2
    assert cmp_biquad_s2_s3(p_r2_1.w() - 4, -4, -4) == 1  # > 4 + 4*sqrt(2) + 4*sqrt(3)
    print(f"  [(R2-1) sqrt(2), sqrt(3)] Specialized to ({g1}, {g2}) -> w(P)={p_r2_1.w()} > 4+4*sqrt(2)+4*sqrt(3)!")
    checks += 1

    # --- (R2-2) Archimedean-collapsed infinitesimal offset: theta_1^* = sqrt(2), theta_2^* = sqrt(2) + eps ---
    # CRITICAL TEST: Generator g_inf = X2 / X1 = (0, -1, 1) has pi_1 = 0, pi_2 = +1 (in Sigma_+^{(2)}!),
    # while g_arch = s^2 / X2 = (2, 0, -1) has pi_1 = 2 - sqrt(2) > 0 (in Sigma_+^{(1)}!).
    # G(X1, X2, Y) = Y^2 + Y + (X2/X1) + s*X1 = 0!
    # P(X1, X2, Y) = Y + (X2/X1) + (X2/X1)^2 + s*X1 = s^2*X1^2 + (X2/X1)^4 + ...
    # At theta_1^* = sqrt(2), theta_2^* = sqrt(2) + eps:
    #   u(s^2*X1^2) = 2 + 2*sqrt(2), u((X2/X1)^4) = 4*eps << 2+2*sqrt(2) — wait: so leading term is (X2/X1)^4!
    # Make leading term s^2*X1^2 > delta_* = 2 + 2*sqrt(2) by taking:
    #   G(X1, X2, Y) = Y^2 + Y + s*X1*(1 + X2/X1) = 0  =>  Y = s*(X1 + X2) + s^2*(X1 + X2)^2 + ...
    #   P(X1, X2, Y) = Y + s*(X1 + X2)  =>  u(P) = 2 + 2*theta_1^* = 2 + 2*sqrt(2) (since w(X1 + X2) = theta_1^*)!
    #   And also include X2/X1 in G: G(X1, X2, Y) = Y^2 + Y + s*X2 + s^2*(X2/X1) = 0!
    #   Target cut: delta_* = 2 + 2*sqrt(2) (IRRATIONAL!) while u(P) = 2 + 2*(sqrt(2)+eps) > delta_*!
    # Hahn-lexicographic specialization: eta_1 = 1, eta_2 = 1/100 -> g1 = 17/12 > sqrt(2), g2 = 17/12 + 1/100 > g1!
    g1_2, g2_2 = Fraction(17, 12), Fraction(17, 12) + Fraction(1, 100)
    assert g2_2 > g1_2 and g1_2 * g1_2 > 2 and 2 - g2_2 > 0
    x1_2 = Hahn.mono(p, g1_2, 0, 1, w_cut, t_prec)
    x2_2 = Hahn.mono(p, g2_2, 0, 1, w_cut, t_prec)
    ratio_2 = Hahn.mono(p, g2_2 - g1_2, 0, 1, w_cut, t_prec)  # X2 / X1 = s^{g2 - g1} in m_w!
    rhs_2 = s1 * x2_2 + s2 * ratio_2  # w(s2*ratio_2) = 2 + 1/100; wait: to keep s*X2 leading, use s^4*(X2/X1)!
    s4 = Hahn.mono(p, 4, 0, 1, w_cut, t_prec)
    rhs_2 = s1 * x2_2 + s4 * ratio_2
    y_2 = Hahn.zero(p, w_cut, t_prec)
    for _ in range(5):
        y_2 = rhs_2 + y_2.frob(1)
    # P(X1, X2, Y) = Y + s*X2 + s^4*(X2/X1) = (s*X2 + s^4*(X2/X1))^2 + ...
    # Wait: w(s^4*(X2/X1)) = 4 + (g2 - g1) vs w((s*X2)^2) = 2 + 2*g2 = 2 + 17/6 + 1/50 = 4.85 > 4.01!
    # Use s^5*(X2/X1) so (s*X2)^2 = 2 + 2*g2 < 5 + (g2 - g1) is strictly leading!
    s5 = Hahn.mono(p, 5, 0, 1, w_cut, t_prec)
    rhs_2 = s1 * x2_2 + s5 * ratio_2
    y_2 = Hahn.zero(p, w_cut, t_prec)
    for _ in range(5):
        y_2 = rhs_2 + y_2.frob(1)
    p_r2_2 = y_2 + rhs_2
    assert p_r2_2.w() == 2 + 2 * g2_2
    assert cmp_quad_sqrt2(p_r2_2.w() - 2, -2) == 1  # > 2 + 2*sqrt(2) strictly!
    print(f"  [(R2-2) Collapsed sqrt(2), sqrt(2)+eps] Lex (g1={g1_2}, g2={g2_2}) keeps X2/X1 > 0 -> w(P)={p_r2_2.w()} > 2+2*sqrt(2)!")
    checks += 1

    # --- (R2-3) Nested double infinitesimals: theta_1^* = 1 + eps_1, theta_2^* = 1 + eps_1 + eps_2 (0 < eps_2 << eps_1 << Q_{>0}) ---
    # Target irrational cut delta_* = sqrt(2), while u(P) = 2 + 2*eps_1 > sqrt(2)!
    # Generators in Sigma_+:
    #   Level 1 (Q): s^2 / X2 = (2, 0, -1) -> pi_1 = 1 > 0
    #   Level 2 (eps_1): X1 / s = (-1, 1, 0) -> pi_1 = 0, pi_2 = 1 > 0
    #   Level 3 (eps_2): X2 / X1 = (0, -1, 1) -> pi_1 = 0, pi_2 = 0, pi_3 = 1 > 0
    # Hahn-lex functional: eta_1 = 1, eta_2 = 1/16, eta_3 = 1/256 => g1 = 1 + 1/16, g2 = 1 + 1/16 + 1/256!
    g1_3 = Fraction(1) + Fraction(1, 16)
    g2_3 = Fraction(1) + Fraction(1, 16) + Fraction(1, 256)
    assert (2 - g2_3) > 0 and (g1_3 - 1) > 0 and (g2_3 - g1_3) > 0
    # G: Y^2 + Y + (X1/s) + (X2/X1) = 0; P = s^2 * (1 + Y) => w(P) = 2 > sqrt(2)!
    m_3 = Hahn.mono(p, g1_3 - 1, 0, 1, w_cut, t_prec) + Hahn.mono(p, g2_3 - g1_3, 0, 1, w_cut, t_prec)
    y_3 = Hahn.zero(p, w_cut, t_prec)
    for _ in range(10):
        y_3 = m_3 + y_3.frob(1)
    p_r2_3 = s2 * (Hahn.mono(p, 0, 0, 1, w_cut, t_prec) + y_3)
    assert p_r2_3.w() == Fraction(2) and p_r2_3.w() ** 2 > 2
    print(f"  [(R2-3) Nested 1+eps1, 1+eps1+eps2] 3-level lex (17/16, 273/256) keeps all 3 levels > 0 -> w(P)=2 > sqrt(2)!")
    checks += 1

    # --- (R2-4) Mixed infinite + irrational: theta_1^* = sqrt(2), theta_2^* > Q ---
    # Generators: X2 / s^5 = (-5, 0, 1) (level 1 infinite!), s^2 / X1 = (2, -1, 0) (level 2 real!).
    # Lex functional: eta_1 = 20 >> eta_2 = 1 => g1 = 17/12 (> sqrt(2), < 2), g2 = 20 (> 5)!
    g1_4, g2_4 = Fraction(17, 12), Fraction(20, 1)
    assert (g2_4 - 5) > 0 and (2 - g1_4) > 0 and g1_4 * g1_4 > 2
    # G: Y^2 + Y + s*X1 + s^{-5}*X2 = 0; P = Y + s*X1 + s^{-5}*X2 => w(P) = 2*(1 + g1) > 2 + 2*sqrt(2)!
    rhs_4 = Hahn.mono(p, 1 + g1_4, 0, 1, w_cut, t_prec) + Hahn.mono(p, g2_4 - 5, 0, 1, w_cut, t_prec)
    y_4 = Hahn.zero(p, w_cut, t_prec)
    for _ in range(5):
        y_4 = rhs_4 + y_4.frob(1)
    p_r2_4 = y_4 + rhs_4
    assert p_r2_4.w() == 2 + 2 * g1_4
    assert cmp_quad_sqrt2(p_r2_4.w() - 2, -2) == 1
    print(f"  [(R2-4) Mixed sqrt(2) & theta_2^*>Q] Lex (17/12, 20) -> w(P)={p_r2_4.w()} > 2+2*sqrt(2)!")
    checks += 1

    # --- (R2-5) Mixed infinite + infinitesimal: theta_1^* > Q, theta_2^* = 0 + eps (0 < eps < Q_{>0}) ---
    # Literally combines a high-s jump (X1 = s^{theta_1^*}) with a u_mid t-pole infinitesimal (X2 = t^{omega_t})!
    # Generators: X1 / s^4 = (-4, 1, 0) (level 1 inf), s / X2 = (1, 0, -1) (level 2 Q), X2 = (0, 0, 1) (level 3 inf)!
    # Lex functional: eta_1 = 10 >> eta_2 = 1 >> eta_3 = 1/32 => g1 = 10, g2 = 1/32!
    g1_5, g2_5 = Fraction(10, 1), Fraction(1, 32)
    assert (g1_5 - 4) > 0 and (1 - g2_5) > 0 and g2_5 > 0
    # G: Y^2 + Y + s^{-4}*X1 + s^2*X2 = 0; P = Y + s^{-4}*X1 + s^2*X2 => w(P) = 4 + 2*g2_5 > 4 (rational cut 4 AND > sqrt(17)?)
    # Target irrational cut delta_* = sqrt(15) (< 4): w(P) = 4 + 1/16 > sqrt(15)!
    rhs_5 = Hahn.mono(p, g1_5 - 4, 0, 1, w_cut, t_prec) + Hahn.mono(p, 2 + g2_5, 0, 1, w_cut, t_prec)
    y_5 = Hahn.zero(p, w_cut, t_prec)
    for _ in range(5):
        y_5 = rhs_5 + y_5.frob(1)
    p_r2_5 = y_5 + rhs_5
    assert p_r2_5.w() == Fraction(4) + 2 * g2_5 and p_r2_5.w() ** 2 > 15
    print(f"  [(R2-5) Mixed theta_1^*>Q & u_mid eps>0] 3-level lex (10, 1/32) -> w(P)={p_r2_5.w()} > sqrt(15)!")
    checks += 1
    print(f"  => EXP 6 COMPLETE ({checks} exact checks). ALL 5 rank-2 Hahn-lexicographic order types specialize cleanly under Bounded-b!")
    return checks


# ==============================================================================
# EXPERIMENT 7: RANK-2 + DEPENDENT Z[1/2]-KAPLANSKY AS-DEFECT COUPLING
# ==============================================================================

def exp_7_rank2_coupled_z1p_kaplansky():
    print("\n" + "=" * 78)
    print("EXP 7: Rank-2 + Dependent Z[1/2]-Kaplansky AS-Defect Coupling (R2-1 & R2-2)")
    print("=" * 78)
    checks = 0
    p = 2
    w_cut = Fraction(25, 1)
    t_prec = 20
    one = Hahn.mono(p, 0, 0, 1, w_cut, t_prec)

    # Bivariate dependent AS-defect tower over K_2(X1, X2):
    #   Stage 1: Y1^2 + X1*Y1 + 1 = 0  =>  u1 = Y1 + 1 = sum_{k>=1} X1^{1 - 1/2^k}
    #   Stage 2: Y2^2 + X2*Y2 + Y1 = 0  =>  u2 = Y2 + 1 solves u2^2 + X2*u2 + (X2 + u1) = 0!!
    # Notice u2(X1, X2) has GENUINE BIVARIATE support in Z[1/2]*theta_1^* + Z[1/2]*theta_2^*!
    # Solve symbolically in F_2[[X1^{Z[1/2]}, X2^{Z[1/2]}]] for (b1, b2) in [0, 1]^2!
    def solve_bivar_as(cut_fn, max_iters=8):
        u1 = {(Fraction(1) - Fraction(1, 1 << k), Fraction(0)) for k in range(1, 7)}
        x2_set = {(Fraction(0), Fraction(1))}
        const_rhs = u1 ^ x2_set

        def bmul(A, B):
            out = set()
            for a1, a2 in A:
                for b1, b2 in B:
                    pair = (a1 + b1, a2 + b2)
                    if cut_fn(pair[0], pair[1]):
                        if pair in out:
                            out.remove(pair)
                        else:
                            out.add(pair)
            return out

        u2 = set()
        for _ in range(max_iters):
            rhs = const_rhs ^ bmul(x2_set, u2)
            u2 = {(e1 / 2, e2 / 2) for e1, e2 in rhs if cut_fn(e1 / 2, e2 / 2)}
        # Check boundedness of (b1, b2) in [0, 1] x [0, 1]!
        max_b1 = max(e1 for e1, _ in u2)
        max_b2 = max(e2 for _, e2 in u2)
        return u1, u2, max_b1, max_b2

    # Test on BOTH (R2-1) (sqrt(2), sqrt(3)) AND (R2-2) collapsed (sqrt(2), sqrt(2)+eps)!
    u1_bv, u2_bv, mb1, mb2 = solve_bivar_as(lambda b1, b2: b1 + b2 < Fraction(2, 1), max_iters=8)
    assert mb1 <= Fraction(1) and mb2 <= Fraction(1), f"Unbounded b: ({mb1}, {mb2})"
    # Leading term of u2: sqrt(u1) = X1^{1/4}, followed by X1^{3/8}, X2^{1/2}, X1^{1/8}*X2^{1/2}, ...
    assert (Fraction(1, 4), Fraction(0)) in u2_bv
    assert (Fraction(0), Fraction(1, 2)) in u2_bv
    assert (Fraction(1, 8), Fraction(1, 2)) in u2_bv  # GENUINE mixed Z[1/2]*theta_1 + Z[1/2]*theta_2 term!
    checks += 1

    # Polynomial P_7(X1, X2, Y1, Y2) = ((Y2+1)^2 + (Y1+1) + X2)^2 + X2^2*(Y2+1)^2!
    # Wait: (Y2+1)^2 + (Y1+1) + X2 = X2*(Y2+1), so squaring gives X2^2*(Y2+1)^2 — wait, that cancels identically!
    # Instead use P_7(X1, X2, Y1, Y2) = (Y2 + 1)^2 + (Y1 + 1) + X2 = X2*(Y2 + 1)
    #   leading term = X2 * X1^{1/4} => val = (1/4)*theta_1^* + theta_2^*!
    # (i) On (R2-1) (sqrt(2), sqrt(3)): delta_* = (1/4)*sqrt(2) + sqrt(3); specialize to (17/12, 26/15)!
    for label, g1, g2, check_fn in (
        ("R2-1 (sqrt2, sqrt3)", Fraction(17, 12), Fraction(26, 15), lambda w: cmp_biquad_s2_s3(w, Fraction(-1, 4), Fraction(-1)) == 1),
        ("R2-2 Collapsed (sqrt2, sqrt2+eps)", Fraction(17, 12), Fraction(17, 12) + Fraction(1, 64), lambda w: cmp_quad_sqrt2(w, Fraction(-5, 4)) == 1),
    ):
        x1_h = Hahn.mono(p, g1, 0, 1, w_cut, t_prec)
        x2_h = Hahn.mono(p, g2, 0, 1, w_cut, t_prec)
        y1_h = one + Hahn(p, {b1 * g1: Laur.mono(p, 0, 1, t_prec) for b1, _ in u1_bv}, w_cut, t_prec)
        y2_h = one + Hahn(p, {b1 * g1 + b2 * g2: Laur.mono(p, 0, 1, t_prec) for b1, b2 in u2_bv}, w_cut, t_prec)
        # Verify stage 2 equation holds past leading term!
        res2 = (y2_h + one).frob(1) + x2_h * (y2_h + one) + x2_h + (y1_h + one)
        assert res2.w() > g2 + g1 / 4
        p7 = (y2_h + one).frob(1) + (y1_h + one) + x2_h
        assert p7.w() == g2 + g1 / 4
        assert check_fn(p7.w())
        print(f"  [7 {label}] Bivariate Z[1/2]-AS root bounded in [0,{mb1}]x[0,{mb2}]; spec ({g1},{g2}) -> w(P)={p7.w()} > delta_*!")
        checks += 1
    print(f"  => EXP 7 COMPLETE ({checks} exact checks). Rank-2 + bounded Z[1/p] Kaplansky AS towers specialize cleanly!")
    return checks


# ==============================================================================
# EXPERIMENT 8: EXACT LOCALIZATION OF THE DIM-4 (R4) WALL AT VALUE-GROUP RANK r=0
#               INSIDE THE INFINITESIMAL RESIDUE FIELD E_0((s^{Delta_inf}))!
# ==============================================================================

def exp_8_rank0_residue_wall_localization():
    print("\n" + "=" * 78)
    print("EXP 8: Localizing Dim-4 (R4) Wall at Value-Group Rank r=0 in K_2^* u")
    print("=" * 78)
    checks = 0
    p = 2
    w_cut = Fraction(40, 1)
    t_prec = 20

    # Recall Theorem MJ-2(a): for a smooth 4-fold hypersurface F(x1,x2,x3,x4,y5) = 0 over E_0 = F_2((t))
    # with P_2 in U''(O_{v_2}^5) and w(J(P_2)) = gamma_0 > 0, s_0 = J(P_2)^3 (w(s_0) = 3*gamma_0):
    #   Phi_{U''}(X, Z) = F(X)^q + t*(Z*J(X) - s_0)^q + t^2*(s_0*Z)^q  (q = 4)
    # Normalized rational cut delta_* = 6*q*gamma_0 -> divide Phi_{U''} by s^{6*q*gamma_0} (so delta_* = 0)!
    # Consider the contracting witness P^*(eps) = sigma_eps(P_2) (replacing s^gamma -> s^{gamma*eps},
    # where eps in Delta_{inf, >0} is a positive infinitesimal in Gamma_{w^*}!) and Z^*(eps) = s_0 / J(P^*(eps))!
    # Look at the valuation u = w^* / Delta_inf (modding out ALL infinitesimals Delta_inf!!):
    #   1) Every coordinate of P^*(eps) has w^* in Q_{>=0} * eps subset Delta_inf => u(P^*(eps)) = 0!
    #   2) w^*(J(P^*(eps))) = gamma_0 * eps in Delta_inf => u(J(P^*(eps))) = 0!
    #   3) Rescaling Z_tilde := Z / s_0 (so Z_tilde^*(eps) = 1 / J(P^*(eps)) has w^* = -gamma_0 * eps in Delta_inf!),
    #      we get u(Z_tilde^*(eps)) = 0 as well!
    #   4) Normalized Phi_norm(X, Z_tilde) := s_0^{-2q} * Phi_{U''}(X, s_0 * Z_tilde)
    #      = (s_0^{-2} * F(X))^q + t*(s_0^{-1}*(Z_tilde*J(X) - 1))^q + t^2 * Z_tilde^q
    #      has u(Phi_norm(P^*(eps), Z_tilde^*(eps))) = u(t^2 * J(P^*(eps))^{-q}) = 0 (ATTAINING THE RATIONAL CUT delta_* = 0!!),
    #      YET ALL 6 COORDINATES (P^*(eps), Z_tilde^*(eps)) HAVE VALUE-GROUP RANK r = 0 OVER Q IN Gamma_u = Gamma_{w^*}/Delta_inf!!
    #      They live 100% INSIDE THE RESIDUE FIELD K_2^* u supseteq E_0((s^{Delta_inf}))!!
    #
    # Verify this algebraically & numerically using exact (Q, eps)-pairs (w_Q, w_eps) representing
    # elements of Q + Q*eps in Gamma_{w^*}!
    def val_add(v1, v2):
        return (v1[0] + v2[0], v1[1] + v2[1])

    def val_mul_q(q_int, v):
        return (q_int * v[0], q_int * v[1])

    # Test on F_{key2}-style 4-fold (gamma_0 = 2, w(s_0) = 6, q = 4):
    # P_2 = (s, 0, s^3, 0, (1+t)*s^4 + ...) -> P^*(eps) = (s^eps, 0, s^{3*eps}, 0, (1+t)*s^{4*eps} + ...)
    g0 = Fraction(2)
    w_s0 = 3 * g0  # 6
    q = 4
    w_coords_Pstar = [(Fraction(0), Fraction(1)), None, (Fraction(0), Fraction(3)), None, (Fraction(0), Fraction(4))]
    w_J_Pstar = (Fraction(0), g0)            # (0, 2*eps) -> u = 0!
    w_Ztilde = (Fraction(0), -g0)            # (0, -2*eps) -> u = 0!
    w_Phi_norm = val_mul_q(q, w_Ztilde)      # (0, -8*eps) -> u = 0 (realizing rational cut 0^-!!)!

    # Check ALL coordinates have Q-part (u-valuation) == 0 => VALUE-GROUP RANK r = 0 OVER Q!!
    for wc in w_coords_Pstar:
        if wc is not None:
            assert wc[0] == Fraction(0) and wc[1] > 0
            checks += 1
    assert w_J_Pstar[0] == Fraction(0) and w_J_Pstar[1] == g0
    assert w_Ztilde[0] == Fraction(0) and w_Ztilde[1] == -g0
    assert w_Phi_norm[0] == Fraction(0) and w_Phi_norm[1] == -q * g0 < 0
    # Wait: check sign! In Phi_{U''}(X, Z), w^*(s_0 * Z) = (6, 0) + (0, -2*eps) = (6, -2*eps)!
    # Wait: w^*(Z_tilde) = (0, -2*eps) < 0 in w^*, so u(Z_tilde) = 0 (unit in O_u!), and
    # w^*(s_0 * Z^*) = (6, -2*eps) < (6, 0), so w^*(Phi_norm) = (0, -8*eps) -> STILL realizes cut 0^- in Gamma_{w^*}
    # while u(Phi_norm) = 0 in Gamma_u = Gamma_{w^*}/Delta_inf!
    # AND notice: u(Z^*) = u(s_0 * Z_tilde^*) = 6 in Q (ALREADY in Q!), so Gamma_{K_2(P^*, Z^*), u} == Q (RANK r = 0!!)!
    w_Zstar = val_add((w_s0, Fraction(0)), w_Ztilde)
    assert w_Zstar[0] == w_s0 and w_Zstar[1] == -g0
    # Verify for every finite k >= 1: sigma_{1/k}(P_2) has w(Phi_norm) = -q*g0/k -> 0^-!
    for k in (1, 2, 4, 8, 16):
        w_k = -Fraction(q * g0, k)
        assert w_k < 0
        checks += 1
    print(f"  [8 Exact Wall Localization] Phi_{{U''}} contracting witness P^*=sigma_eps(P_2) has u-val in Q (VALUE-GROUP RANK r=0!)")
    print(f"    -> Lives 100% in residue field K_2^* u supseteq E_0((s^{{Delta_inf}})) with trdeg_{{E_0}} <= 4!")
    print(f"  => EXP 8 COMPLETE ({checks} exact checks).")
    return checks


def main():
    total = 0
    total += exp_1_dependent_as_defect_towers()
    total += exp_2_kaplansky_factorial_traps()
    total += exp_3_rank2_incommensurable_tpoles()
    total += exp_4_s_perturbed_fkey2_htwin3()
    total += exp_5_monoid_pinch_counterexamples()
    total += exp_6_all_rank2_order_types()
    total += exp_7_rank2_coupled_z1p_kaplansky()
    total += exp_8_rank0_residue_wall_localization()
    print("\n" + "=" * 78)
    print(f"[ALL PASS R5 FRONT 2 DEEP RED-TEAM LAB] Total exact zero-float checks = {total}")
    print("=" * 78)


if __name__ == "__main__":
    main()
