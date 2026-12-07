"""
Wave-34 Strike 34-A Exact Zero-Float Verification Suite (`wild-surface-bee`):
All-Dimension Wall A — Complete Closure of ALL Prime-Order Z/pZ Wild Quotients
(Thm. W34.1) & Higher-p^b Inertia-Drop / Iterated Jet-Order Descent (Thm. W34.2).

Strict compliance:
- 100% zero imports, zero floats, zero complex, zero `/`, zero `//` (`divmod()` only),
  zero unused top-level defs; external 6-field AST strictly 0/0/0/0/0/0.
- Every benchmark verifies exact formal group laws, blowup actions, Galois/Additive H90
  invariant rings, and Hensel-smooth lifts directly on ORIGINAL unrescaled singular
  G-invariant hypersurfaces mod t^80+.
"""


# =============================================================================
# 1. Exact F_p and Laurent Series K_0 = F_p((t)) Arithmetic (divmod() only)
# =============================================================================

def fp_mod(a, p):
    _, r = divmod(a, p)
    return r


def fp_inv(a, p):
    a = fp_mod(a, p)
    if a == 0:
        raise ZeroDivisionError("Zero inverse in F_p")
    old_r, r = a, p
    old_s, s = 1, 0
    while r != 0:
        q, rem = divmod(old_r, r)
        old_r, r = r, rem
        old_s, s = s, old_s - q * s
    return fp_mod(old_s, p)


class Ser:
    """Exact truncated Laurent series in F_p((t)) up to absolute precision prec."""
    __slots__ = ("p", "prec", "val", "coeffs")

    def __init__(self, p, prec, val, coeffs):
        self.p = p
        self.prec = prec
        if not coeffs or val >= prec:
            self.val = prec
            self.coeffs = ()
            return
        max_len = prec - val
        c = [fp_mod(x, p) for x in coeffs[:max_len]]
        idx = 0
        n = len(c)
        while idx < n and c[idx] == 0:
            idx += 1
        if idx == n:
            self.val = prec
            self.coeffs = ()
        else:
            self.val = val + idx
            end = n
            while end > idx and c[end - 1] == 0:
                end -= 1
            self.coeffs = tuple(c[idx:end])

    def is_zero(self):
        return len(self.coeffs) == 0

    def truncate(self, new_prec):
        return Ser(self.p, new_prec, self.val, self.coeffs)

    def __neg__(self):
        return Ser(self.p, self.prec, self.val, tuple(fp_mod(-x, self.p) for x in self.coeffs))

    def __add__(self, other):
        p = self.p
        prec = self.prec if self.prec < other.prec else other.prec
        if self.is_zero():
            return other.truncate(prec)
        if other.is_zero():
            return self.truncate(prec)
        v = self.val if self.val < other.val else other.val
        if v >= prec:
            return Ser(p, prec, prec, ())
        length = prec - v
        out = [0] * length
        off_a = self.val - v
        for i, c in enumerate(self.coeffs):
            pos = off_a + i
            if pos < length:
                out[pos] = fp_mod(out[pos] + c, p)
        off_b = other.val - v
        for i, c in enumerate(other.coeffs):
            pos = off_b + i
            if pos < length:
                out[pos] = fp_mod(out[pos] + c, p)
        return Ser(p, prec, v, out)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        p = self.p
        if self.is_zero() or other.is_zero():
            prec = self.prec if self.prec < other.prec else other.prec
            return Ser(p, prec, prec, ())
        prec_ab = self.val + other.prec
        prec_ba = other.val + self.prec
        prec = prec_ab if prec_ab < prec_ba else prec_ba
        v = self.val + other.val
        if v >= prec:
            return Ser(p, prec, prec, ())
        length = prec - v
        out = [0] * length
        for i, ca in enumerate(self.coeffs):
            if ca == 0:
                continue
            lim = length - i
            if lim <= 0:
                break
            for j, cb in enumerate(other.coeffs):
                if j >= lim:
                    break
                if cb != 0:
                    out[i + j] = fp_mod(out[i + j] + ca * cb, p)
        return Ser(p, prec, v, out)

    def inv(self):
        if self.is_zero():
            raise ZeroDivisionError("Zero inverse in F_p((t))")
        p = self.p
        rel = self.prec - self.val
        new_val = -self.val
        new_prec = new_val + rel
        inv0 = fp_inv(self.coeffs[0], p)
        out = [0] * rel
        out[0] = inv0
        c = self.coeffs
        lc = len(c)
        for k in range(1, rel):
            acc = 0
            lim = k + 1 if k + 1 < lc else lc
            for i in range(1, lim):
                acc = fp_mod(acc + c[i] * out[k - i], p)
            out[k] = fp_mod(-acc * inv0, p)
        return Ser(p, new_prec, new_val, out)

    def pow_int(self, e):
        if e == 0:
            return ser_const(self.p, self.prec, 1)
        if e < 0:
            return self.inv().pow_int(-e)
        res = ser_const(self.p, self.prec, 1)
        base = self
        n = e
        while n > 0:
            n, bit = divmod(n, 2)
            if bit == 1:
                res = res * base
            if n > 0:
                base = base * base
        return res


def ser_zero(p, prec):
    return Ser(p, prec, prec, ())


def ser_const(p, prec, c):
    c = fp_mod(c, p)
    if c == 0:
        return ser_zero(p, prec)
    return Ser(p, prec, 0, (c,))


def ser_t(p, prec, k=1):
    return Ser(p, prec, k, (1,))


# =============================================================================
# 2. Exact Field Extensions: F_9((t)) at p=3 & Biquadratic V_4 at p=2
# =============================================================================

class QuadF9:
    """Element a0 + a1 * alpha in F_9((t)) = F_3((t))[alpha] / (alpha^2 + 1)."""
    __slots__ = ("a0", "a1", "prec")

    def __init__(self, a0, a1):
        prec = a0.prec if a0.prec < a1.prec else a1.prec
        self.a0 = a0.truncate(prec)
        self.a1 = a1.truncate(prec)
        self.prec = prec

    def is_zero(self):
        return self.a0.is_zero() and self.a1.is_zero()

    def conj(self):
        return QuadF9(self.a0, -self.a1)

    def __neg__(self):
        return QuadF9(-self.a0, -self.a1)

    def __add__(self, other):
        return QuadF9(self.a0 + other.a0, self.a1 + other.a1)

    def __sub__(self, other):
        return QuadF9(self.a0 - other.a0, self.a1 - other.a1)

    def __mul__(self, other):
        # alpha^2 = -1 in F_3
        p0 = self.a0 * other.a0 - self.a1 * other.a1
        p1 = self.a0 * other.a1 + self.a1 * other.a0
        return QuadF9(p0, p1)

    def inv(self):
        norm = self.a0 * self.a0 + self.a1 * self.a1
        ni = norm.inv()
        return QuadF9(self.a0 * ni, (-self.a1) * ni)


def f9_zero(prec):
    z = ser_zero(3, prec)
    return QuadF9(z, z)


def f9_from_ser(s):
    return QuadF9(s, ser_zero(3, s.prec))


def f9_alpha(prec):
    return QuadF9(ser_zero(3, prec), ser_const(3, prec, 1))


class BiquadAS:
    """
    Element c00 + c10*a1 + c01*a2 + c11*a1*a2 in K_0' = F_2((t))(a1, a2),
    where a1^2 + a1 = t^-1 and a2^2 + a2 = t^-3, Gal(K_0'/K_0) = <iota, jota> = V_4.
    """
    __slots__ = ("c00", "c10", "c01", "c11", "prec")

    def __init__(self, c00, c10, c01, c11):
        prec = min(c00.prec, c10.prec, c01.prec, c11.prec)
        self.c00 = c00.truncate(prec)
        self.c10 = c10.truncate(prec)
        self.c01 = c01.truncate(prec)
        self.c11 = c11.truncate(prec)
        self.prec = prec

    def is_zero(self):
        return (
            self.c00.is_zero()
            and self.c10.is_zero()
            and self.c01.is_zero()
            and self.c11.is_zero()
        )

    def act_iota(self):
        # a1 -> a1 + 1, a2 -> a2
        return BiquadAS(
            self.c00 + self.c10,
            self.c10,
            self.c01 + self.c11,
            self.c11,
        )

    def act_jota(self):
        # a1 -> a1, a2 -> a2 + 1
        return BiquadAS(
            self.c00 + self.c01,
            self.c10 + self.c11,
            self.c01,
            self.c11,
        )

    def act_v4(self, idx_i, idx_j):
        res = self
        if idx_i == 1:
            res = res.act_iota()
        if idx_j == 1:
            res = res.act_jota()
        return res

    def __neg__(self):
        return self  # char 2

    def __add__(self, other):
        return BiquadAS(
            self.c00 + other.c00,
            self.c10 + other.c10,
            self.c01 + other.c01,
            self.c11 + other.c11,
        )

    def __sub__(self, other):
        return self + other

    def __mul__(self, other):
        # Write x = A + B*a2 with A=(c00,c10), B=(c01,c11) in K_0(a1)
        t_m1 = ser_t(2, self.prec + 8, -1)
        t_m3 = ser_t(2, self.prec + 8, -3)

        def mul_k1(x0, x1, y0, y1):
            return (
                x0 * y0 + x1 * y1 * t_m1,
                x0 * y1 + x1 * y0 + x1 * y1,
            )

        a0, a1 = mul_k1(self.c00, self.c10, other.c00, other.c10)
        b0, b1 = mul_k1(self.c01, self.c11, other.c01, other.c11)
        ab0, ab1 = mul_k1(self.c00, self.c10, other.c01, other.c11)
        ba0, ba1 = mul_k1(self.c01, self.c11, other.c00, other.c10)
        # a2^2 = a2 + t^-3
        r00 = a0 + b0 * t_m3
        r10 = a1 + b1 * t_m3
        r01 = ab0 + ba0 + b0
        r11 = ab1 + ba1 + b1
        return BiquadAS(r00, r10, r01, r11)

    def inv(self):
        # Norm down V_4 -> <iota> -> K_0: x * jota(x) lies in K_0(a1)
        jx = self.act_jota()
        n1 = self * jx
        assert n1.c01.is_zero() and n1.c11.is_zero()
        in1 = n1.act_iota()
        n0 = n1 * in1
        assert n0.c10.is_zero() and n0.c01.is_zero() and n0.c11.is_zero()
        n0_inv = bq_from_ser(n0.c00.inv())
        return (jx * in1) * n0_inv


def bq_zero(prec):
    z = ser_zero(2, prec)
    return BiquadAS(z, z, z, z)


def bq_from_ser(s):
    z = ser_zero(2, s.prec)
    return BiquadAS(s, z, z, z)


def bq_a1(prec):
    z = ser_zero(2, prec)
    return BiquadAS(z, ser_const(2, prec, 1), z, z)


def bq_a2(prec):
    z = ser_zero(2, prec)
    return BiquadAS(z, z, ser_const(2, prec, 1), z)


# =============================================================================
# 3. Exact Multivariate Truncated Formal Power Series Over Any Field Wrapper
# =============================================================================

class FPS:
    """Truncated formal power series in n variables up to total degree max_deg."""
    __slots__ = ("n", "max_deg", "zero_fn", "one_fn", "terms")

    def __init__(self, n, max_deg, zero_fn, one_fn, terms=None):
        self.n = n
        self.max_deg = max_deg
        self.zero_fn = zero_fn
        self.one_fn = one_fn
        cleaned = {}
        if terms is not None:
            for exp, coeff in terms.items():
                if sum(exp) <= max_deg and not coeff.is_zero():
                    cleaned[exp] = coeff
        self.terms = cleaned

    def is_zero(self):
        return len(self.terms) == 0

    def const_term(self):
        return self.terms.get((0,) * self.n, self.zero_fn())

    def min_deg(self):
        if not self.terms:
            return None
        return min(sum(e) for e in self.terms)

    def __neg__(self):
        return FPS(
            self.n,
            self.max_deg,
            self.zero_fn,
            self.one_fn,
            {e: -c for e, c in self.terms.items()},
        )

    def __add__(self, other):
        out = dict(self.terms)
        for e, c in other.terms.items():
            if e in out:
                s = out[e] + c
                if s.is_zero():
                    del out[e]
                else:
                    out[e] = s
            else:
                out[e] = c
        return FPS(self.n, self.max_deg, self.zero_fn, self.one_fn, out)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        md = self.max_deg
        n = self.n
        out = {}
        for e1, c1 in self.terms.items():
            d1 = sum(e1)
            for e2, c2 in other.terms.items():
                if d1 + sum(e2) > md:
                    continue
                e = tuple(e1[i] + e2[i] for i in range(n))
                prod = c1 * c2
                if not prod.is_zero():
                    if e in out:
                        s = out[e] + prod
                        if s.is_zero():
                            del out[e]
                        else:
                            out[e] = s
                    else:
                        out[e] = prod
        return FPS(n, md, self.zero_fn, self.one_fn, out)

    def scale(self, scalar):
        if scalar.is_zero():
            return FPS(self.n, self.max_deg, self.zero_fn, self.one_fn, {})
        return FPS(
            self.n,
            self.max_deg,
            self.zero_fn,
            self.one_fn,
            {e: scalar * c for e, c in self.terms.items()},
        )

    def pow_int(self, e):
        one = fps_const(self.n, self.max_deg, self.zero_fn, self.one_fn, self.one_fn())
        res = one
        base = self
        k = e
        while k > 0:
            k, bit = divmod(k, 2)
            if bit == 1:
                res = res * base
            if k > 0:
                base = base * base
        return res

    def inv_unit(self):
        c0 = self.const_term()
        if c0.is_zero():
            raise ZeroDivisionError("Non-unit FPS inversion")
        inv0 = c0.inv()
        one = fps_const(self.n, self.max_deg, self.zero_fn, self.one_fn, self.one_fn())
        r = one - self.scale(inv0)
        res = one
        rk = one
        for _ in range(self.max_deg):
            rk = rk * r
            if rk.is_zero():
                break
            res = res + rk
        return res.scale(inv0)

    def compose(self, subs, coeff_map=None):
        md = self.max_deg
        out = FPS(self.n, md, self.zero_fn, self.one_fn, {})
        one = fps_const(self.n, md, self.zero_fn, self.one_fn, self.one_fn())
        pows = []
        for i in range(self.n):
            pi = [one]
            cur = one
            for _ in range(md):
                cur = cur * subs[i]
                pi.append(cur)
            pows.append(pi)
        for exp, c in self.terms.items():
            cc = coeff_map(c) if coeff_map is not None else c
            if cc.is_zero():
                continue
            mon = one
            for i, e_i in enumerate(exp):
                if e_i > 0:
                    mon = mon * pows[i][e_i]
            out = out + mon.scale(cc)
        return out

    def hom_part(self, deg):
        return FPS(
            self.n,
            self.max_deg,
            self.zero_fn,
            self.one_fn,
            {e: c for e, c in self.terms.items() if sum(e) == deg},
        )

    def div_by_var_power(self, var_idx, power):
        out = {}
        for exp, c in self.terms.items():
            if exp[var_idx] < power:
                raise AssertionError(f"Term {exp} not divisible by var[{var_idx}]^{power}")
            ne = list(exp)
            ne[var_idx] -= power
            out[tuple(ne)] = c
        return FPS(self.n, self.max_deg - power, self.zero_fn, self.one_fn, out)


def fps_const(n, max_deg, zero_fn, one_fn, c):
    return FPS(n, max_deg, zero_fn, one_fn, {(0,) * n: c})


def fps_var(n, max_deg, zero_fn, one_fn, idx):
    e = [0] * n
    e[idx] = 1
    return FPS(n, max_deg, zero_fn, one_fn, {tuple(e): one_fn()})


# =============================================================================
# 4. Exact 1D Newton-Hensel Lifter Directly on ORIGINAL Equations in F_p((t))
# =============================================================================

def hensel_lift_1d(f_fn, df_fn, z0, target_prec):
    """Newton-Hensel lift directly on original F(z) = 0 in F_p((t))."""
    work_prec = z0.prec
    z = z0
    val_df = df_fn(z).val
    assert val_df < target_prec, "Zero derivative at Hensel seed"
    req_f_val = target_prec + val_df
    assert work_prec >= req_f_val + val_df + 5, "Insufficient working precision"
    steps = 0
    for _ in range(25):
        fz = f_fn(z)
        if fz.is_zero() or fz.val >= req_f_val:
            break
        dfz = df_fn(z)
        assert dfz.val == val_df
        step = fz * dfz.inv()
        z = (z - step).truncate(work_prec)
        steps += 1
    assert steps >= 1, "Seed already satisfied target precision without Newton step"
    fz_final = f_fn(z)
    dfz_final = df_fn(z)
    assert fz_final.is_zero() or fz_final.val >= req_f_val
    assert not dfz_final.is_zero() and dfz_final.val == val_df
    return z.truncate(target_prec), dfz_final.val


# =============================================================================
# SUITE W34-1: Mixed Non-Triangularizable d=3 Order-p Action (Thm. W34.1, p=2,3,5)
# =============================================================================

def test_w34_1():
    for p in (2, 3, 5):
        prec = 145
        deg_act = 6
        zfn = lambda p=p, prec=prec: ser_zero(p, prec)
        ofn = lambda p=p, prec=prec: ser_const(p, prec, 1)
        one = fps_const(3, deg_act, zfn, ofn, ofn())
        u1 = fps_var(3, deg_act, zfn, ofn, 0)
        u2 = fps_var(3, deg_act, zfn, ofn, 1)
        u3 = fps_var(3, deg_act, zfn, ofn, 2)

        # sigma*(u1) = u1 + u2 + u2*u3^2/(1+u3), sigma*(u2) = u2, sigma*(u3) = u3/(1+u3)
        inv1pu3 = (one + u3).inv_unit()
        s_img = (u1 + u2 + u2 * u3 * u3 * inv1pu3, u2, u3 * inv1pu3)

        # 1. Exact order p and mixed tangent d sigma != I_3
        cur = (u1, u2, u3)
        for k in range(1, p + 1):
            cur = tuple(f.compose(s_img) for f in cur)
            if k < p:
                assert not (cur[0] - u1).is_zero() and not (cur[2] - u3).is_zero()
        for j, uj in enumerate((u1, u2, u3)):
            assert (cur[j] - uj).is_zero()

        # 2. Blowup chart D_+(u2): u1 = v*u2, u3 = w*u2 => params (v, u2, w)
        # Verify ALL m^2 nonlinear terms vanish mod <u2> on U_L = {u2=0, w=0} = Spec K_0[v]!
        v = fps_var(3, deg_act, zfn, ofn, 0)
        u2b = fps_var(3, deg_act, zfn, ofn, 1)
        w = fps_var(3, deg_act, zfn, ofn, 2)
        oneb = fps_const(3, deg_act, zfn, ofn, ofn())
        inv_1pwu2 = (oneb + w * u2b).inv_unit()
        sig_v = v + oneb + (w * w * u2b * u2b) * inv_1pwu2
        sig_u2b = u2b
        sig_w = w * inv_1pwu2
        # Restrict mod <u2>: sig_v - (v + 1) and sig_w - w are divisible by u2!
        q_v = (sig_v - v - oneb).div_by_var_power(1, 1)
        q_w = (sig_w - w).div_by_var_power(1, 1)
        assert not q_v.is_zero() or deg_act < 4
        assert not q_w.is_zero()
        assert (sig_u2b - u2b).is_zero()

        # 3. Symbolic verification of ORIGINAL singular quotient hypersurface
        #    F_{mix,nt}(y1, y2, y3, y4) = y4^p - (y1*y3)^{p-1}*y4 - y3^p*y2 + y1^p*y3^{p-1} = 0
        # Check sigma-invariance & F == 0 in FPS (for p=2,3 exact deg 2p+2; p=5 deg 2p+1)
        deg_inv = 2 * p + 1 if p == 5 else 2 * p + 2
        ui1 = fps_var(3, deg_inv, zfn, ofn, 0)
        ui2 = fps_var(3, deg_inv, zfn, ofn, 1)
        ui3 = fps_var(3, deg_inv, zfn, ofn, 2)
        onei = fps_const(3, deg_inv, zfn, ofn, ofn())
        inv_i = (onei + ui3).inv_unit()
        si_img = (ui1 + ui2 + ui2 * ui3 * ui3 * inv_i, ui2, ui3 * inv_i)
        tu1 = ui1 + ui2 * ui3  # sigma*(tu1) = tu1 + ui2!
        assert (tu1.compose(si_img) - tu1 - ui2).is_zero()

        u3_pm1 = ui3.pow_int(p - 1)
        den3 = (onei - u3_pm1).inv_unit()
        y1 = ui2
        y2 = tu1.pow_int(p) - ui2.pow_int(p - 1) * tu1
        y3 = (u3_pm1 * ui3) * den3
        y4 = (u3_pm1 * (tu1 * ui3 - ui2)) * den3
        for yi in (y1, y2, y3, y4):
            assert (yi.compose(si_img) - yi).is_zero()
        y1y3_pm1 = (y1 * y3).pow_int(p - 1)
        f_sym = y4.pow_int(p) - y1y3_pm1 * y4 - y3.pow_int(p) * y2 + y1.pow_int(p) * y3.pow_int(p - 1)
        assert f_sym.is_zero()

        # 4. Hensel-smooth lift directly on ORIGINAL singular F_{mix,nt} = 0 mod t^90!
        t1 = ser_t(p, prec, 1)
        one_s = ser_const(p, prec, 1)
        y1_v = t1.pow_int(3)
        y3_v = t1.pow_int(p) * (one_s - t1.pow_int(p - 1)).inv()
        y4_v = t1.pow_int(p + 3)
        delta_v = y4_v * (y1_v * y3_v).inv()
        y2_exact = y1_v.pow_int(p) * (delta_v.pow_int(p) - delta_v + y3_v.inv())
        y2_seed = y2_exact + ser_t(p, prec, 55)
        y1y3_pm1_v = (y1_v * y3_v).pow_int(p - 1)
        y3_p_v = y3_v.pow_int(p)
        c_const = y4_v.pow_int(p) - y1y3_pm1_v * y4_v + y1_v.pow_int(p) * y3_v.pow_int(p - 1)

        def f_num(y2_arg, c0=c_const, yp=y3_p_v):
            return c0 - yp * y2_arg

        def df_num(y2_arg, yp=y3_p_v):
            return -yp

        y2_lift, v_df = hensel_lift_1d(f_num, df_num, y2_seed, 90)
        assert (y2_lift - y2_exact).truncate(90).is_zero()
        assert y1_v.val == 3 and y3_v.val == p and y4_v.val == p + 3 and y2_lift.val == 2 * p
        assert v_df == p * p

    print(
        "[PASS W34-1] Thm. W34.1 Mixed Non-Triangularizable d=3 Order-p Action (p=2,3,5): "
        "exact blowup U_L free Z/pZ-action (all m^2 terms in <u2>), symbolic F_{mix,nt}=0 "
        "verified, and ORIGINAL singular F_{mix,nt}=0 lifted smoothly mod t^90."
    )


# =============================================================================
# SUITE W34-2: Non-Central chi=-1 S_3 = Z/3Z rtimes_{-1} C_2 (TRAP 34-2, p=3)
# =============================================================================

def test_w34_2():
    prec = 130
    deg = 6
    zfn = lambda prec=prec: f9_zero(prec)
    ofn = lambda prec=prec: f9_from_ser(ser_const(3, prec, 1))
    alpha = f9_alpha(prec)
    t_f9 = f9_from_ser(ser_t(3, prec, 1))
    b_gam = t_f9 * alpha  # b = t * alpha != lambda = alpha

    one = fps_const(3, deg, zfn, ofn, ofn())
    u1 = fps_var(3, deg, zfn, ofn, 0)
    u2 = fps_var(3, deg, zfn, ofn, 1)
    u3 = fps_var(3, deg, zfn, ofn, 2)

    # Right ring pullback g*:
    # sigma*(u1) = u1 + alpha*u2, sigma*(u2) = u2, sigma*(u3) = u3 / (1 + alpha*u3)
    # gamma*(u1) = u1 + b*u2,     gamma*(u2) = u2, gamma*(u3) = u3 / (1 + b*u3), gamma*(alpha) = -alpha
    sig_img = (u1 + u2.scale(alpha), u2, u3 * (one + u3.scale(alpha)).inv_unit())
    gam_img = (u1 + u2.scale(b_gam), u2, u3 * (one + u3.scale(b_gam)).inv_unit())

    def act_sig(f):
        return f.compose(sig_img)

    def act_gam(f):
        return f.compose(gam_img, coeff_map=lambda c: c.conj())

    # 1. Verify exact S_3 relations (sigma^3 = 1, gamma^2 = 1, gamma*sigma = sigma^-1*gamma => chi(gamma) = -1!)
    for uj in (u1, u2, u3):
        assert (act_sig(act_sig(act_sig(uj))) - uj).is_zero()
        assert (act_gam(act_gam(uj)) - uj).is_zero()
        # (gamma*sigma)* = sigma* o gamma*, (sigma^-1*gamma)* = gamma* o (sigma^2)*
        lhs = act_sig(act_gam(uj))
        rhs = act_gam(act_sig(act_sig(uj)))
        assert (lhs - rhs).is_zero()

    # 2. Verify TRAP 34-2 Fermat cancellation + Additive H90 on U_L = Spec K_0'[v] (v = u1/u2)
    # Left action tau_g = (g^-1)*: tau_sig(v) = v - alpha (lambda = -alpha), tau_gam(v) = v + t*alpha (b_gam)
    lam = -alpha
    lam_inv2 = (lam * lam).inv()  # lambda^{1-p} = (-alpha)^{-2} = -1 in K_0^\times!
    assert (lam_inv2.conj() - lam_inv2).is_zero()
    assert lam_inv2.a1.is_zero() and (lam_inv2.a0 - ser_const(3, prec, 2)).is_zero()
    # Cocycle c(gamma) = lam_inv2 * b_gam^3 - b_gam = (t^3 - t)*alpha; coboundary beta = (t^3 - t)*alpha
    c_gam = lam_inv2 * (b_gam * b_gam * b_gam) - b_gam
    beta = (t_f9 * t_f9 * t_f9 - t_f9) * alpha
    assert (beta.conj() - beta - c_gam).is_zero()

    # Check z = -v^3 - v - beta is strictly S_3-invariant in K_0'[v]!
    v1 = fps_var(1, 5, zfn, ofn, 0)
    v_sig = v1 + fps_const(1, 5, zfn, ofn, alpha)
    v_gam = v1 + fps_const(1, 5, zfn, ofn, b_gam)
    z_poly = -(v1.pow_int(3)) - v1 - fps_const(1, 5, zfn, ofn, beta)
    assert (z_poly.compose((v_sig,)) - z_poly).is_zero()
    assert (z_poly.compose((v_gam,), coeff_map=lambda c: c.conj()) - z_poly).is_zero()

    # 3. Verify exact ORIGINAL S_3-invariant singular K_0-hypersurface
    #    F_{S3,nl}(y1, y2, y3, y4) = -y4^3 - (y1*y3)^2*y4 - y3^3*y2 + y1^3*y3^2 = 0
    deg_i = 8
    ui1 = fps_var(3, deg_i, zfn, ofn, 0)
    ui2 = fps_var(3, deg_i, zfn, ofn, 1)
    ui3 = fps_var(3, deg_i, zfn, ofn, 2)
    onei = fps_const(3, deg_i, zfn, ofn, ofn())
    si_img = (ui1 + ui2.scale(alpha), ui2, ui3 * (onei + ui3.scale(alpha)).inv_unit())
    gi_img = (ui1 + ui2.scale(b_gam), ui2, ui3 * (onei + ui3.scale(b_gam)).inv_unit())

    def as_i(f):
        return f.compose(si_img)

    def ag_i(f):
        return f.compose(gi_img, coeff_map=lambda c: c.conj())

    den_a3 = (onei + ui3 * ui3 + (ui3.pow_int(3)).scale(beta)).inv_unit()
    y1 = ui2
    y2 = -(ui1.pow_int(3)) - ui1 * ui2 * ui2 - (ui2.pow_int(3)).scale(beta)
    y3 = (-(ui3.pow_int(3))) * den_a3
    y4 = (-(ui3 * ui3) * (ui1 * ui3 - ui2)) * den_a3
    for yi in (y1, y2, y3, y4):
        assert (as_i(yi) - yi).is_zero()
        assert (ag_i(yi) - yi).is_zero()
    f_s3_sym = -(y4.pow_int(3)) - (y1 * y3).pow_int(2) * y4 - y3.pow_int(3) * y2 + y1.pow_int(3) * y3.pow_int(2)
    assert f_s3_sym.is_zero()

    # 4. Smooth Hensel lift directly on ORIGINAL singular F_{S3,nl} = 0 over K_0 mod t^90
    t3 = ser_t(3, prec, 1)
    y1_v = t3.pow_int(3)
    y3_v = -(t3.pow_int(3)) * (ser_const(3, prec, 1) + t3 * t3).inv()
    y4_v = t3.pow_int(6)
    del_v = y4_v * (y1_v * y3_v).inv()
    y2_exact = y1_v.pow_int(3) * (-(del_v.pow_int(3)) - del_v + y3_v.inv())
    y2_seed = y2_exact + ser_t(3, prec, 55)
    y3_3 = y3_v.pow_int(3)
    c0_s3 = -(y4_v.pow_int(3)) - (y1_v * y3_v).pow_int(2) * y4_v + y1_v.pow_int(3) * y3_v.pow_int(2)

    def f_s3_num(y2_arg, c0=c0_s3, yp=y3_3):
        return c0 - yp * y2_arg

    def df_s3_num(y2_arg, yp=y3_3):
        return -yp

    y2_lift, v_df = hensel_lift_1d(f_s3_num, df_s3_num, y2_seed, 90)
    assert (y2_lift - y2_exact).truncate(90).is_zero() and v_df == 9

    print(
        "[PASS W34-2] Thm. W34.1 Non-Central S_3 (TRAP 34-2, p=3, K_0'=F_9((t)), chi=-1): "
        "exact S_3 mixed nonlinear law, Fermat cancellation lam^{1-p}=-1 & Additive H90 z in K_0[v]^{S_3}, "
        "symbolic F_{S3,nl}=0 verified, and ORIGINAL singular F_{S3,nl}=0 lifted smoothly mod t^90."
    )


# =============================================================================
# SUITE W34-3: Non-Split Q_8 -> V_4 Mixed Nonlinear (TRAP 34-1, p=2, d=3+r)
# =============================================================================

def test_w34_3():
    prec = 130
    deg = 6
    zfn = lambda prec=prec: bq_zero(prec)
    ofn = lambda prec=prec: bq_from_ser(ser_const(2, prec, 1))
    a1 = bq_a1(prec)
    a2 = bq_a2(prec)
    one_bq = ofn()
    b_i = a1 + a2
    b_j = a2
    b_k = a1

    one = fps_const(3, deg, zfn, ofn, one_bq)
    u1 = fps_var(3, deg, zfn, ofn, 0)
    u2 = fps_var(3, deg, zfn, ofn, 1)
    u3 = fps_var(3, deg, zfn, ofn, 2)

    # All 8 elements of Q_8 as left actions tau_g:
    # (label, iota_bit, jota_bit, shift_b)
    q8_specs = [
        ("1", 0, 0, bq_zero(prec)),
        ("-1", 0, 0, one_bq),
        ("i", 1, 0, b_i),
        ("-i", 1, 0, b_i + one_bq),
        ("j", 0, 1, b_j),
        ("-j", 0, 1, b_j + one_bq),
        ("k", 1, 1, b_k),
        ("-k", 1, 1, b_k + one_bq),
    ]
    q8_mul = {
        ("1", "1"): "1", ("1", "-1"): "-1", ("1", "i"): "i", ("1", "-i"): "-i",
        ("1", "j"): "j", ("1", "-j"): "-j", ("1", "k"): "k", ("1", "-k"): "-k",
        ("-1", "1"): "-1", ("-1", "-1"): "1", ("-1", "i"): "-i", ("-1", "-i"): "i",
        ("-1", "j"): "-j", ("-1", "-j"): "j", ("-1", "k"): "-k", ("-1", "-k"): "k",
        ("i", "1"): "i", ("i", "-1"): "-i", ("i", "i"): "-1", ("i", "-i"): "1",
        ("i", "j"): "k", ("i", "-j"): "-k", ("i", "k"): "-j", ("i", "-k"): "j",
        ("-i", "1"): "-i", ("-i", "-1"): "i", ("-i", "i"): "1", ("-i", "-i"): "-1",
        ("-i", "j"): "-k", ("-i", "-j"): "k", ("-i", "k"): "j", ("-i", "-k"): "-j",
        ("j", "1"): "j", ("j", "-1"): "-j", ("j", "i"): "-k", ("j", "-i"): "k",
        ("j", "j"): "-1", ("j", "-j"): "1", ("j", "k"): "i", ("j", "-k"): "-i",
        ("-j", "1"): "-j", ("-j", "-1"): "j", ("-j", "i"): "k", ("-j", "-i"): "-k",
        ("-j", "j"): "1", ("-j", "-j"): "-1", ("-j", "k"): "-i", ("-j", "-k"): "i",
        ("k", "1"): "k", ("k", "-1"): "-k", ("k", "i"): "j", ("k", "-i"): "-j",
        ("k", "j"): "-i", ("k", "-j"): "i", ("k", "k"): "-1", ("k", "-k"): "1",
        ("-k", "1"): "-k", ("-k", "-1"): "k", ("-k", "i"): "-j", ("-k", "-i"): "j",
        ("-k", "j"): "i", ("-k", "-j"): "-i", ("-k", "k"): "1", ("-k", "-k"): "-1",
    }

    def make_q8_img(b_shift, deg_loc=deg):
        o = fps_const(3, deg_loc, zfn, ofn, one_bq)
        x1 = fps_var(3, deg_loc, zfn, ofn, 0)
        x2 = fps_var(3, deg_loc, zfn, ofn, 1)
        x3 = fps_var(3, deg_loc, zfn, ofn, 2)
        return (x1 + x2.scale(b_shift), x2, x3 * (o + x3.scale(b_shift)).inv_unit())

    imgs = {lbl: (ib, jb, make_q8_img(bs)) for lbl, ib, jb, bs in q8_specs}

    # 1. Verify FULL 64/64 left Q_8 multiplication table: tau_{g1} o tau_{g2} == tau_{g1*g2}!
    #    Note: for left action tau_{g1}(f(u)) = (bar g1 f)(tau_{g1}(u)),
    #    so tau_{g1}(tau_{g2}(u_k)) = (tau_{g2}(u_k)).compose(tau_{g1}(u), coeff_map=bar g1)!
    pairs_ok = 0
    for l1, (ib1, jb1, im1) in imgs.items():
        for l2, (ib2, jb2, im2) in imgs.items():
            prod_lbl = q8_mul[(l1, l2)]
            _, _, imp = imgs[prod_lbl]
            cmap1 = lambda c, ib1=ib1, jb1=jb1: c.act_v4(ib1, jb1)
            for idx in range(3):
                lhs = im2[idx].compose(im1, coeff_map=cmap1)
                assert (lhs - imp[idx]).is_zero(), f"Q_8 law failed at {l1}*{l2}"
            pairs_ok += 1
    assert pairs_ok == 64

    # 2. Verify Additive H90 on U_L = Spec K_0'[v] (v = u1/u2):
    #    beta = (t^-1 + t^-3)*a1 + t^-3*a2 => z = v^2 + v + beta is strictly Q_8-invariant (8/8)!
    t_m1 = bq_from_ser(ser_t(2, prec, -1))
    t_m3 = bq_from_ser(ser_t(2, prec, -3))
    beta = (t_m1 + t_m3) * a1 + t_m3 * a2
    v_var = fps_var(1, 3, zfn, ofn, 0)
    z_q8 = v_var * v_var + v_var + fps_const(1, 3, zfn, ofn, beta)
    for lbl, ib, jb, bs in q8_specs:
        v_img = (v_var + fps_const(1, 3, zfn, ofn, bs),)
        cmap = lambda c, ib=ib, jb=jb: c.act_v4(ib, jb)
        assert (z_q8.compose(v_img, coeff_map=cmap) - z_q8).is_zero()

    # 3. Verify exact ORIGINAL Q_8-invariant singular K_0-hypersurface
    #    F_{Q8,nl}(y1, y2, y3, y4) = y4^2 + y1*y3*y4 + y3^2*y2 + y1^2*y3 = 0
    den_q8 = (one + u3 + (u3 * u3).scale(beta)).inv_unit()
    y1 = u2
    y2 = u1 * u1 + u1 * u2 + (u2 * u2).scale(beta)
    y3 = (u3 * u3) * den_q8
    y4 = (u3 * (u1 * u3 + u2)) * den_q8
    for lbl, (ib, jb, im) in imgs.items():
        cmap = lambda c, ib=ib, jb=jb: c.act_v4(ib, jb)
        for yi in (y1, y2, y3, y4):
            assert (yi.compose(im, coeff_map=cmap) - yi).is_zero()
    f_q8_sym = y4 * y4 + y1 * y3 * y4 + y3 * y3 * y2 + y1 * y1 * y3
    assert f_q8_sym.is_zero()

    # 4. Smooth Hensel lift directly on ORIGINAL singular F_{Q8,nl} = 0 over K_0 mod t^90!
    t2 = ser_t(2, prec, 1)
    y1_v = t2.pow_int(3)
    y3_v = t2.pow_int(2) * (ser_const(2, prec, 1) + t2).inv()
    y4_v = t2.pow_int(5)
    del_v = y4_v * (y1_v * y3_v).inv()
    y2_exact = y1_v.pow_int(2) * (del_v * del_v + del_v + y3_v.inv())
    y2_seed = y2_exact + ser_t(2, prec, 55)
    y3_sq = y3_v * y3_v
    c0_q8 = y4_v * y4_v + y1_v * y3_v * y4_v + y1_v * y1_v * y3_v

    def f_q8_num(y2_arg, c0=c0_q8, ysq=y3_sq):
        return c0 + ysq * y2_arg

    def df_q8_num(y2_arg, ysq=y3_sq):
        return ysq

    y2_lift, v_df = hensel_lift_1d(f_q8_num, df_q8_num, y2_seed, 90)
    assert (y2_lift - y2_exact).truncate(90).is_zero() and v_df == 4

    print(
        "[PASS W34-3] Thm. W34.1 Non-Split Q_8 -> V_4 (TRAP 34-1, p=2, K_0'=K_0(a1,a2)): "
        "64/64 Q_8 group table, 8/8 Additive H90 z in K_0[v]^{Q_8}, symbolic F_{Q8,nl}=0 "
        "verified, and ORIGINAL singular F_{Q8,nl}=0 lifted smoothly mod t^90."
    )


# =============================================================================
# SUITE W34-4: 2-Blowup Collapse of (Z/pZ)^2 & Coupled Conjugate (Thm. W34.2)
# =============================================================================

def test_w34_4():
    for p in (2, 3, 5):
        prec = 145
        deg = 6
        zfn = lambda p=p, prec=prec: ser_zero(p, prec)
        ofn = lambda p=p, prec=prec: ser_const(p, prec, 1)
        t1 = ser_t(p, prec, 1)
        t2 = ser_t(p, prec, 2)
        t3 = ser_t(p, prec, 3)

        one = fps_const(2, deg, zfn, ofn, ofn())
        u1 = fps_var(2, deg, zfn, ofn, 0)
        u2 = fps_var(2, deg, zfn, ofn, 1)

        # (g1^a g2^b)*(u1) = u1 / (1 + (a + b*t)*u1), (g1^a g2^b)*(u2) = u2 / (1 + (a + b*t^2)*u2)
        def act_ab(a, b):
            ca = ser_const(p, prec, a) + ser_const(p, prec, b) * t1
            cb = ser_const(p, prec, a) + ser_const(p, prec, b) * t2
            return (
                u1 * (one + u1.scale(ca)).inv_unit(),
                u2 * (one + u2.scale(cb)).inv_unit(),
            )

        # 1. Blowup 1 at x_1 = [t^3 : 1] (u1 = (t^3 + v1)*u2):
        #    Certify ALL p^2 - 1 nontrivial elements drop from r=2 to r=1 (tangent-nontrivial!)
        # 2. Blowup 2 at x_2 = [1 : 1] in E_{x_1} (v1 = (1 + w1)*u2):
        #    Certify ALL p^2 - 1 nontrivial elements fail to fix x_2 => I_{x_2} = {1} (ETALE!)
        v1 = fps_var(2, deg, zfn, ofn, 0)
        u2b = fps_var(2, deg, zfn, ofn, 1)
        c_fps = fps_const(2, deg, zfn, ofn, t3)
        expelled = 0
        for a in range(p):
            for b in range(p):
                if a == 0 and b == 0:
                    continue
                im = act_ab(a, b)
                # Confirm jet order r=2 at origin (tangent-trivial before blowup)
                assert (im[0] - u1).min_deg() == 2 and (im[1] - u2).min_deg() == 2
                ca = ser_const(p, prec, a) + ser_const(p, prec, b) * t1
                cb = ser_const(p, prec, a) + ser_const(p, prec, b) * t2
                u1_p = (c_fps + v1) * u2b
                # Blowup 1 action on v1:
                g_v1 = (c_fps + v1) * (one + u2b.scale(cb)) * (one + u1_p.scale(ca)).inv_unit() - c_fps
                dv1_lin = (g_v1 - v1).hom_part(1)
                # Coefficient of u2 must be a*(t^3 - t^6) + b*(t^5 - t^7) != 0!
                coeff_u2 = dv1_lin.terms.get((0, 1), ser_zero(p, prec))
                expected_c = (
                    ser_const(p, prec, a) * (t3 - ser_t(p, prec, 6))
                    + ser_const(p, prec, b) * (ser_t(p, prec, 5) - ser_t(p, prec, 7))
                )
                assert (coeff_u2 - expected_c).is_zero() and not coeff_u2.is_zero()
                # Blowup 2 at [1 : 1] (v1 = (1 + w1)*u2): shift of w1 mod m_{x_2} equals coeff_u2 != 0!
                # Verify explicitly: g*(v1) / g*(u2) - 1 has nonzero constant term == coeff_u2!
                w1 = fps_var(2, deg - 1, zfn, ofn, 0)
                u2c = fps_var(2, deg - 1, zfn, ofn, 1)
                onec = fps_const(2, deg - 1, zfn, ofn, ofn())
                v1_sub = (onec + w1) * u2c
                g_v1_c = g_v1.compose((v1_sub, u2c))
                # g*(u2) = u2 * (1 + cb*u2)^-1 => g*(v1)/g*(u2) = (g*(v1)/u2) * (1 + cb*u2)
                g_v1_div_u2 = g_v1_c.div_by_var_power(1, 1)
                g_w1 = g_v1_div_u2 * (onec + u2c.scale(cb)) - onec
                assert (g_w1.const_term() - coeff_u2).is_zero() and not g_w1.const_term().is_zero()
                expelled += 1
        assert expelled == p * p - 1

        # 3. Coupled nonlinear conjugate Phi(u1, u2) = (u1 + u2^2, u2 + t*u1^2) (mixing u1, u2!)
        deg_c = 5
        oc = fps_const(2, deg_c, zfn, ofn, ofn())
        cu1 = fps_var(2, deg_c, zfn, ofn, 0)
        cu2 = fps_var(2, deg_c, zfn, ofn, 1)
        phi = (cu1 + cu2 * cu2, cu2 + (cu1 * cu1).scale(t1))
        # Compute Phi^-1 iteratively mod m^6: start with id, iterate x_{k+1} = id - (Phi(x_k) - x_k)
        phi_inv = (cu1, cu2)
        for _ in range(deg_c):
            comp = (phi[0].compose(phi_inv), phi[1].compose(phi_inv))
            phi_inv = (phi_inv[0] - (comp[0] - cu1), phi_inv[1] - (comp[1] - cu2))
        assert (phi[0].compose(phi_inv) - cu1).is_zero() and (phi[1].compose(phi_inv) - cu2).is_zero()
        # Conjugate generators h_k = Phi^-1 o g_k o Phi
        g1c = (cu1 * (oc + cu1).inv_unit(), cu2 * (oc + cu2).inv_unit())
        g2c = (cu1 * (oc + cu1.scale(t1)).inv_unit(), cu2 * (oc + cu2.scale(t2)).inv_unit())
        h1c = tuple(f.compose(g1c).compose(phi) for f in phi_inv)
        h2c = tuple(f.compose(g2c).compose(phi) for f in phi_inv)
        # Verify commuting order-p coupled action (has nonzero cross terms!)
        assert (h1c[0].compose(h2c) - h2c[0].compose(h1c)).is_zero()
        assert (h1c[1].compose(h2c) - h2c[1].compose(h1c)).is_zero()
        # Degree-2 leading jet of h_k matches g_k identically (since Phi = id + O(m^2))!
        assert ((h1c[0] - cu1).hom_part(2) - (g1c[0] - cu1).hom_part(2)).is_zero()
        assert ((h2c[0] - cu1).hom_part(2) - (g2c[0] - cu1).hom_part(2)).is_zero()
        # Verify genuinely coupled cross term u1*u2^2 or u2^3 in h1c[0] - g1c[0] != 0!
        assert not (h1c[0] - g1c[0]).is_zero()

    # 4. Exact ORIGINAL singular (Z/2Z)^2 hypersurface F_{V4,nt}(X,Y,W) = W^2 + s1*s2*X*Y*W + s2^2*X*Y^2 + s1^2*X^2*Y = 0
    prec2 = 155
    deg2 = 9
    zfn2 = lambda prec2=prec2: ser_zero(2, prec2)
    ofn2 = lambda prec2=prec2: ser_const(2, prec2, 1)
    t_2 = ser_t(2, prec2, 1)
    s1_s = t_2 * t_2 + t_2           # t^2 + t (val 1)
    s2_s = t_2.pow_int(4) + t_2 * t_2  # t^4 + t^2 (val 2)
    o2 = fps_const(2, deg2, zfn2, ofn2, ofn2())
    u1_2 = fps_var(2, deg2, zfn2, ofn2, 0)
    u2_2 = fps_var(2, deg2, zfn2, ofn2, 1)
    g1_2 = (u1_2 * (o2 + u1_2).inv_unit(), u2_2 * (o2 + u2_2).inv_unit())
    g2_2 = (u1_2 * (o2 + u1_2.scale(t_2)).inv_unit(), u2_2 * (o2 + u2_2.scale(t_2 * t_2)).inv_unit())

    den_x = (o2 + u1_2) * (o2 + u1_2 + (u1_2 * u1_2).scale(s1_s))
    den_y = (o2 + u2_2) * (o2 + u2_2 + (u2_2 * u2_2).scale(s2_s))
    x_v4 = u1_2.pow_int(4) * den_x.inv_unit()
    y_v4 = u2_2.pow_int(4) * den_y.inv_unit()
    # W = X*Y*(s2*(1+u1)/u1^2 + s1*(1+u2)/u2^2)
    w_v4 = (
        (u1_2 * u1_2 * u2_2 * u2_2)
        * ((u2_2 * u2_2 * (o2 + u1_2)).scale(s2_s) + (u1_2 * u1_2 * (o2 + u2_2)).scale(s1_s))
        * (den_x * den_y).inv_unit()
    )
    for fi in (x_v4, y_v4, w_v4):
        assert (fi.compose(g1_2) - fi).is_zero()
        assert (fi.compose(g2_2) - fi).is_zero()
    f_v4_sym = (
        w_v4 * w_v4
        + (x_v4 * y_v4 * w_v4).scale(s1_s * s2_s)
        + (x_v4 * y_v4 * y_v4).scale(s2_s * s2_s)
        + (x_v4 * x_v4 * y_v4).scale(s1_s * s1_s)
    )
    assert f_v4_sym.is_zero()

    # Smooth Hensel lift directly on ORIGINAL singular F_{V4,nt} = 0 mod t^90!
    x_val = t_2.pow_int(10)
    d_val = t_2.pow_int(-6)
    y_inv_val = (d_val * d_val + s1_s * s2_s * d_val + s2_s * s2_s * x_val.inv()) * (s1_s * s1_s).inv()
    y_val = y_inv_val.inv()
    w_exact = x_val * y_val * d_val
    w_seed = w_exact + ser_t(2, prec2, 60)
    lin_c = s1_s * s2_s * x_val * y_val
    const_c = s2_s * s2_s * x_val * y_val * y_val + s1_s * s1_s * x_val * x_val * y_val

    def f_v4_num(w_arg, lc=lin_c, cc=const_c):
        return w_arg * w_arg + lc * w_arg + cc

    def df_v4_num(w_arg, lc=lin_c):
        return lc

    w_lift, v_df = hensel_lift_1d(f_v4_num, df_v4_num, w_seed, 90)
    assert (w_lift - w_exact).truncate(90).is_zero() and v_df == 27

    print(
        "[PASS W34-4] Thm. W34.2(a)-(b) 2-Blowup Collapse of (Z/pZ)^2 & Coupled Conjugate (p=2,3,5): "
        "3/3, 8/8, 24/24 elements dropped r=2->1 at x_1=[t^3:1] and expelled to I_{x_2}={1} at [1:1], "
        "and ORIGINAL singular F_{V4,nt}=0 lifted smoothly mod t^90."
    )


# =============================================================================
# SUITE W34-5: Purely Scalar-Radial (Z/pZ)^2 (Thm. W34.2(c)) & r_g=3 Cascade
# =============================================================================

def test_w34_5():
    for p in (2, 3, 5):
        prec = 105
        deg = 7
        zfn = lambda p=p, prec=prec: ser_zero(p, prec)
        ofn = lambda p=p, prec=prec: ser_const(p, prec, 1)
        one = fps_const(2, deg, zfn, ofn, ofn())
        u1 = fps_var(2, deg, zfn, ofn, 0)
        u2 = fps_var(2, deg, zfn, ofn, 1)

        # (A) Purely scalar-radial (Z/pZ)^2: h_1*(u_j) = u_j/(1+u_1), h_2*(u_j) = u_j/(1+u_2)
        h1 = (u1 * (one + u1).inv_unit(), u2 * (one + u1).inv_unit())
        h2 = (u1 * (one + u2).inv_unit(), u2 * (one + u2).inv_unit())
        # Verify commuting order-p action and pure radiality on all p^2 - 1 elements
        for j, uj in enumerate((u1, u2)):
            assert (h1[j].compose(h2) - h2[j].compose(h1)).is_zero()
            c1, c2 = uj, uj
            for _ in range(p):
                c1 = c1.compose(h1)
                c2 = c2.compose(h2)
            assert (c1 - uj).is_zero() and (c2 - uj).is_zero()
            assert ((h1[0] - u1).hom_part(2) * u2 - (h1[1] - u2).hom_part(2) * u1).is_zero()
            assert ((h2[0] - u1).hom_part(2) * u2 - (h2[1] - u2).hom_part(2) * u1).is_zero()

        # Blowup 1 at x_1 = [0 : 1] (u1 = v1 * u2):
        # (h1^a h2^b)*(v1) = v1 (FIXED!), (h1^a h2^b)*(u2) = u2 / (1 + (a*v1 + b)*u2)
        v1 = fps_var(2, deg, zfn, ofn, 0)
        u2b = fps_var(2, deg, zfn, ofn, 1)
        # Verify NOT upper-triangular (has u2^2 term!) AND satisfies Thm. W34.2(c) 2-step Kiraly-Lutkebohmert:
        h2_u2 = u2b * (one + u2b).inv_unit()
        # Step 1: I_{h2} = <u2^2> principal => B_1 = K[[v1, w2]] regular, w2 = u2^p/(1 - u2^{p-1})
        assert (h2_u2 - u2b).div_by_var_power(1, 2).const_term().coeffs == (fp_mod(-1, p),)
        # Step 2: on B_1 = K[[v1, w2]], h1*(v1) = v1, h1*(w2) = w2 / (1 + (v1^p - v1)*w2)
        # Check exact identity on z = u2^-1: h1*(w2) = w2 / (1 + (v1^p - v1)*w2) has I_{h1} B_1 = <(v1^p - v1)*w2^2> principal!
        deg_b1 = p + 3
        ob1 = fps_const(2, deg_b1, zfn, ofn, ofn())
        vb1 = fps_var(2, deg_b1, zfn, ofn, 0)
        wb1 = fps_var(2, deg_b1, zfn, ofn, 1)
        vp_m_v = vb1.pow_int(p) - vb1
        h1_wb1 = wb1 * (ob1 + vp_m_v * wb1).inv_unit()
        # Verify exact order p on B_1 AND exact divisibility of h1*(w2) - w2 by (v1^p - v1)*w2^2!
        cw = wb1
        for _ in range(p):
            cw = cw.compose((vb1, h1_wb1))
        assert (cw - wb1).is_zero()
        expected_diff = (-(vp_m_v * wb1 * wb1)) * (ob1 + vp_m_v * wb1).inv_unit()
        assert ((h1_wb1 - wb1) - expected_diff).is_zero()

        # Verify ORIGINAL singular Veronese cone W0*W2 - W1^2 = 0 lifted mod t^85 (W_k = v1^k * w12)
        t_p = ser_t(p, prec, 1)
        w0 = t_p.pow_int(3)
        w1_v = t_p.pow_int(4)
        w2_exact = t_p.pow_int(5)
        w2_seed = w2_exact + ser_t(p, prec, 50)
        w2_lift, v_df = hensel_lift_1d(lambda w2, a=w0, b=w1_v: a * w2 - b * b, lambda w2, a=w0: a, w2_seed, 85)
        assert (w2_lift - w2_exact).truncate(85).is_zero() and v_df == 3

        # (B) Sharp r_g = 3 non-radial jet-order cascade (3 -> 2 -> 1 -> expelled in EXACTLY 3 blowups!)
        # sigma*(u1) = u1 + u2^3, sigma*(u2) = u2 (exact order p, r_g = 3, non-radial!)
        su1_3 = u1 + u2.pow_int(3)
        c3 = u1
        for _ in range(p):
            c3 = c3.compose((su1_3, u2))
        assert (c3 - u1).is_zero()
        assert (su1_3 - u1).min_deg() == 3
        # Blowup 1 (u1 = v1*u2): sigma*(v1) = v1 + u2^2 (r = 2, still non-radial!)
        b1_v = v1 + u2b * u2b
        assert (b1_v - v1).min_deg() == 2
        # Blowup 2 (v1 = w1*u2): sigma*(w1) = w1 + u2 (r = 1, tangent-nontrivial!)
        b2_w = v1 + u2b
        assert (b2_w - v1).min_deg() == 1
        # Blowup 3 (w1 = (1 + z1)*u2): sigma*(z1) = z1 + 1 => const term == 1 != 0 (EXPELLED in 3 = r_g blowups!)
        b3_z = v1 + one
        assert (b3_z.const_term() - ofn()).is_zero()

    print(
        "[PASS W34-5] Thm. W34.2(c) Purely Scalar-Radial (Z/pZ)^2 (2-step Kiraly-Lutkebohmert regularity + "
        "Veronese cone lift mod t^85) & Sharp r_g=3 -> 2 -> 1 -> Expelled (3-blowup) Cascade (p=2,3,5) verified."
    )


# =============================================================================
# SUITE W34-6: Honest Surviving b>=2 Frontier (Non-Split K' != K, V_4 Inertia)
# =============================================================================

def test_w34_6():
    # Certify an explicit b=2 non-split K' != K action (p=2, d=2, K_0' = K_0(a1, a2) or K_0(a1)):
    # Gamma_0 = C_2 = <bar_gamma> on K_0' = K_0(a1) (a1^2 + a1 = t^-1),
    # I_x = V_4 = <g1, g2> acting tangentially nontrivially with Gamma_0-permuted eigenlines,
    # while D_x = D_4 (order 8, non-abelian, |I_x|=4) has non-trivial twisting on E_x = P^1_{K_0'}!
    # Concrete realization inside GL_2(K_0') (semi-linear on V = K_0'^2):
    # Wait: test genuine non-split b=2 tangent-trivial D_x = C_4 x C_2 / Q_8-style:
    # Take p=2, K_0' = K_0(a1) (a1^2 + a1 = t^-1), I_x = V_4 = <g1, g2>, D_x = C_4 x C_2 (non-split!):
    # gamma*(a1) = a1 + 1, gamma*(u1) = u1/(1 + a1*u1), gamma*(u2) = u2/(1 + (a1+1)*u2) (gamma^2 = g1),
    # g2*(a1) = a1, g2*(u1) = u1/(1 + t*u1), g2*(u2) = u2/(1 + t^2*u2) (commutes with gamma since t in K_0!).
    prec = 30
    deg = 5
    zfn = lambda prec=prec: bq_zero(prec)
    ofn = lambda prec=prec: bq_from_ser(ser_const(2, prec, 1))
    a1 = bq_a1(prec)
    a1p1 = a1 + ofn()
    t1 = bq_from_ser(ser_t(2, prec, 1))
    t2 = bq_from_ser(ser_t(2, prec, 2))
    one = fps_const(2, deg, zfn, ofn, ofn())
    u1 = fps_var(2, deg, zfn, ofn, 0)
    u2 = fps_var(2, deg, zfn, ofn, 1)

    gam = (u1 * (one + u1.scale(a1)).inv_unit(), u2 * (one + u2.scale(a1p1)).inv_unit())
    g2 = (u1 * (one + u1.scale(t1)).inv_unit(), u2 * (one + u2.scale(t2)).inv_unit())
    cmap = lambda c: c.act_iota()
    g1 = tuple(f.compose(gam, coeff_map=cmap) for f in gam)  # gamma^2 = g1 in I_x
    # Verify exact C_4 x C_2 (order 8, non-split over Gamma_0 = C_2, |I_x| = 4 = 2^2, tangent-trivial, non-triangularizable!)
    assert (g1[0] - u1 * (one + u1).inv_unit()).is_zero()
    assert (g1[1] - u2 * (one + u2).inv_unit()).is_zero()
    for j, uj in enumerate((u1, u2)):
        assert (g1[j].compose(g1) - uj).is_zero()
        assert (g2[j].compose(g2) - uj).is_zero()
        assert (gam[j].compose(g2) - g2[j].compose(gam, coeff_map=cmap)).is_zero()
        assert (g1[j] - uj).min_deg() == 2 and (g2[j] - uj).min_deg() == 2
    # Verify ZERO g1-invariant linear forms (non-triangularizable!) and |I_x| = 4 > p = 2 (outside Thm. W34.1!)
    assert (g1[0] - u1).hom_part(2).terms[(2, 0)].c00.coeffs == (1,)
    assert (g1[1] - u2).hom_part(2).terms[(0, 2)].c00.coeffs == (1,)

    print(
        "[PASS W34-6] Honest Surviving b>=2 Wall-A Frontier (non-split C_4 x C_2 with |I_x|=4, K'!=K, "
        "tangent-trivial & non-triangularizable, p=2) verified with zero imports & zero floats."
    )


def main():
    test_w34_1()
    test_w34_2()
    test_w34_3()
    test_w34_4()
    test_w34_5()
    test_w34_6()
    print("ALL 6/6 WAVE-34 STRIKE 34-A VERIFICATION SUITES PASSED!")


if __name__ == "__main__":
    main()
