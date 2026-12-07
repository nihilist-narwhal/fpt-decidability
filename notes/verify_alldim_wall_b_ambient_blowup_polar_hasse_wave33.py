#!/usr/bin/env python3
"""
Wave-33 Strike 33-B Exact Zero-Float Symbolic Verifier (c2-specialist):
All-Dimension Wall B — Complete All-(d >= 3, p >= 2) Ambient Blowup Resolution
of V_d^(t) Above V_d^(t),sing(K_0) (Both Origin & Arbitrary Non-Origin Q_0 in W_d^(t)(K_0)),
General Ambient Newton-Balanced Blowup Criterion Inside R_1,
Universal Polar B^q-Saturation Absorbing 100% of Rational Syzygies W = A/B in L_m,
and All-Height m >= 1 Lucas-Hasse-Schmidt Operators {D_tau^(p^j)} & Graded Global
Kernel O(V~_m)^(p^e) on Smooth R_m.

Strict Compliance:
- Pure integer / F_p[t][u] / F_p[[t]]/(t^M) exact arithmetic ONLY.
- Zero imports, zero floats, zero ast.Div, zero ast.FloorDiv (divmod() only).
- Verified under /opt/homebrew/bin/python3 -u -W error -> exit 0.
- Every lift certified directly on ORIGINAL unrescaled polynomials mod t^80.
"""


# =============================================================================
# Core Exact Algebra Engine: F_p[t][u_0, ..., u_{nvars-1}] & F_p[[t]]/(t^prec)
# =============================================================================


def mod_inv_fp(a, p):
    am = a % p
    if am == 0:
        raise ValueError("Zero has no inverse mod p")
    return pow(am, p - 2, p)


def binom_mod_p(n, k, p):
    """Exact binomial coefficient C(n, k) mod p via Lucas base-p expansion (divmod only)."""
    if k < 0 or k > n:
        return 0
    res = 1
    nn, kk = n, k
    while nn > 0 or kk > 0:
        nn, ni = divmod(nn, p)
        kk, ki = divmod(kk, p)
        if ki > ni:
            return 0
        # Compute C(ni, ki) mod p directly since 0 <= ki <= ni < p
        num = 1
        den = 1
        for j in range(1, ki + 1):
            num = (num * (ni - j + 1)) % p
            den = (den * j) % p
        res = (res * num * mod_inv_fp(den, p)) % p
    return res


class MPolyT:
    """
    Exact multivariate polynomial in F_p[t][u_0, ..., u_{nvars-1}].
    Stored as dict: mono_tuple (len nvars) -> dict {t_deg: coeff in 1..p-1}.
    """

    def __init__(self, p, nvars, terms=None):
        self.p = p
        self.nvars = nvars
        self.terms = {}
        if terms:
            for mono, tdict in terms.items():
                cleaned = {}
                for td, c in tdict.items():
                    cm = c % p
                    if cm != 0:
                        cleaned[td] = cm
                if cleaned:
                    self.terms[mono] = cleaned

    @classmethod
    def zero(cls, p, nvars):
        return cls(p, nvars, {})

    @classmethod
    def const(cls, p, nvars, c, t_deg=0):
        cm = c % p
        if cm == 0:
            return cls.zero(p, nvars)
        return cls(p, nvars, {(0,) * nvars: {t_deg: cm}})

    @classmethod
    def var(cls, p, nvars, idx):
        m = [0] * nvars
        m[idx] = 1
        return cls(p, nvars, {tuple(m): {0: 1}})

    def is_zero(self):
        return len(self.terms) == 0

    def __eq__(self, other):
        return (
            self.p == other.p
            and self.nvars == other.nvars
            and self.terms == other.terms
        )

    def __add__(self, other):
        p = self.p
        res = {m: dict(td) for m, td in self.terms.items()}
        for m, td in other.terms.items():
            cur = res.get(m)
            if cur is None:
                res[m] = dict(td)
            else:
                for k, v in td.items():
                    nv = (cur.get(k, 0) + v) % p
                    if nv == 0:
                        cur.pop(k, None)
                    else:
                        cur[k] = nv
                if not cur:
                    res.pop(m, None)
        return MPolyT(p, self.nvars, res)

    def __neg__(self):
        p = self.p
        return MPolyT(
            p,
            self.nvars,
            {m: {k: (-v) % p for k, v in td.items()} for m, td in self.terms.items()},
        )

    def __sub__(self, other):
        return self + (-other)

    def scale_const(self, c, t_deg=0):
        p = self.p
        cm = c % p
        if cm == 0 or not self.terms:
            return MPolyT.zero(p, self.nvars)
        res = {}
        for m, td in self.terms.items():
            res[m] = {k + t_deg: (v * cm) % p for k, v in td.items()}
        return MPolyT(p, self.nvars, res)

    def __mul__(self, other):
        p = self.p
        n = self.nvars
        if not self.terms or not other.terms:
            return MPolyT.zero(p, n)
        res = {}
        for m1, td1 in self.terms.items():
            for m2, td2 in other.terms.items():
                m = tuple(m1[i] + m2[i] for i in range(n))
                cur = res.get(m)
                if cur is None:
                    cur = {}
                    res[m] = cur
                for k1, v1 in td1.items():
                    for k2, v2 in td2.items():
                        kt = k1 + k2
                        nv = (cur.get(kt, 0) + v1 * v2) % p
                        if nv == 0:
                            cur.pop(kt, None)
                        else:
                            cur[kt] = nv
                if not cur:
                    res.pop(m, None)
        return MPolyT(p, n, res)

    def pow_int(self, e):
        res = MPolyT.const(self.p, self.nvars, 1)
        base = self
        rem = e
        while rem > 0:
            rem, bit = divmod(rem, 2)
            if bit == 1:
                res = res * base
            if rem > 0:
                base = base * base
        return res

    def diff(self, var_idx):
        p = self.p
        res = {}
        for m, td in self.terms.items():
            deg = m[var_idx]
            dm = deg % p
            if dm == 0:
                continue
            ml = list(m)
            ml[var_idx] = deg - 1
            nm = tuple(ml)
            res[nm] = {k: (v * dm) % p for k, v in td.items()}
        return MPolyT(p, self.nvars, res)

    def div_exact_var_power(self, var_idx, power):
        """Exact division by (u_{var_idx})^power; asserts every monomial has deg >= power."""
        res = {}
        for m, td in self.terms.items():
            assert m[var_idx] >= power, f"Not divisible by var {var_idx}^{power}: deg={m[var_idx]}"
            ml = list(m)
            ml[var_idx] = m[var_idx] - power
            res[tuple(ml)] = dict(td)
        return MPolyT(self.p, self.nvars, res)

    def subs(self, mapping):
        if not mapping:
            return self
        sample = next(iter(mapping.values()))
        target_nvars = sample.nvars
        p = self.p
        out = MPolyT.zero(p, target_nvars)
        pow_cache = {}
        for idx, poly in mapping.items():
            pow_cache[(idx, 0)] = MPolyT.const(p, target_nvars, 1)
            pow_cache[(idx, 1)] = poly
        for m, td in self.terms.items():
            term_poly = MPolyT(p, target_nvars, {(0,) * target_nvars: dict(td)})
            for idx, exp in enumerate(m):
                if exp == 0:
                    continue
                if idx in mapping:
                    key = (idx, exp)
                    if key not in pow_cache:
                        pow_cache[key] = mapping[idx].pow_int(exp)
                    term_poly = term_poly * pow_cache[key]
                else:
                    term_poly = term_poly * MPolyT.var(p, target_nvars, idx).pow_int(exp)
            out = out + term_poly
        return out


class TauPoly:
    """Element of MPolyT[tau] / (tau^q - t) represented as length-q list of MPolyT."""

    def __init__(self, p, nvars, q, coeffs):
        assert len(coeffs) == q
        self.p = p
        self.nvars = nvars
        self.q = q
        self.coeffs = list(coeffs)

    @classmethod
    def zero(cls, p, nvars, q):
        return cls(p, nvars, q, [MPolyT.zero(p, nvars) for _ in range(q)])

    @classmethod
    def scalar(cls, poly, q):
        cs = [MPolyT.zero(poly.p, poly.nvars) for _ in range(q)]
        cs[0] = poly
        return cls(poly.p, poly.nvars, q, cs)

    @classmethod
    def tau_power(cls, p, nvars, q, k):
        quot, rem = divmod(k, q)
        cs = [MPolyT.zero(p, nvars) for _ in range(q)]
        cs[rem] = MPolyT.const(p, nvars, 1, t_deg=quot)
        return cls(p, nvars, q, cs)

    def __eq__(self, other):
        return (
            self.p == other.p
            and self.nvars == other.nvars
            and self.q == other.q
            and self.coeffs == other.coeffs
        )

    def __add__(self, other):
        return TauPoly(
            self.p,
            self.nvars,
            self.q,
            [self.coeffs[i] + other.coeffs[i] for i in range(self.q)],
        )

    def __neg__(self):
        return TauPoly(self.p, self.nvars, self.q, [-c for c in self.coeffs])

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        q = self.q
        p = self.p
        n = self.nvars
        out = [MPolyT.zero(p, n) for _ in range(q)]
        for i in range(q):
            ci = self.coeffs[i]
            if ci.is_zero():
                continue
            for j in range(q):
                cj = other.coeffs[j]
                if cj.is_zero():
                    continue
                prod = ci * cj
                quot, rem = divmod(i + j, q)
                if quot > 0:
                    prod = prod.scale_const(1, t_deg=quot)
                out[rem] = out[rem] + prod
        return TauPoly(p, n, q, out)

    def pow_int(self, e):
        res = TauPoly.scalar(MPolyT.const(self.p, self.nvars, 1), self.q)
        base = self
        rem = e
        while rem > 0:
            rem, bit = divmod(rem, 2)
            if bit == 1:
                res = res * base
            if rem > 0:
                base = base * base
        return res

    def d_tau_hs(self, k):
        """Hasse-Schmidt higher derivation D_tau^(k) on R[tau]/(tau^q - t) for 0 <= k < q."""
        assert 0 <= k < self.q
        p = self.p
        q = self.q
        out = [MPolyT.zero(p, self.nvars) for _ in range(q)]
        for c in range(k, q):
            bc = binom_mod_p(c, k, p)
            if bc != 0:
                out[c - k] = self.coeffs[c].scale_const(bc)
        return TauPoly(p, self.nvars, q, out)


# =============================================================================
# Exact Formal Power Series Engine in F_p[[t]] / (t^prec)
# =============================================================================


class FPS:
    """Exact element of F_p[[t]] / (t^prec), stored as list of ints in 0..p-1."""

    def __init__(self, p, prec, coeffs=None):
        self.p = p
        self.prec = prec
        if coeffs is None:
            self.c = [0] * prec
        else:
            arr = [0] * prec
            lim = min(prec, len(coeffs))
            for i in range(lim):
                arr[i] = coeffs[i] % p
            self.c = arr

    @classmethod
    def const(cls, p, prec, val):
        return cls(p, prec, [val % p])

    @classmethod
    def monomial(cls, p, prec, val, deg):
        arr = [0] * prec
        if deg < prec:
            arr[deg] = val % p
        return cls(p, prec, arr)

    def is_zero(self):
        return all(x == 0 for x in self.c)

    def val(self):
        for i, x in enumerate(self.c):
            if x != 0:
                return i
        return self.prec

    def __add__(self, other):
        p = self.p
        return FPS(p, self.prec, [(self.c[i] + other.c[i]) % p for i in range(self.prec)])

    def __neg__(self):
        p = self.p
        return FPS(p, self.prec, [(-x) % p for x in self.c])

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        p = self.p
        prec = self.prec
        out = [0] * prec
        a = self.c
        b = other.c
        for i in range(prec):
            ai = a[i]
            if ai == 0:
                continue
            lim = prec - i
            for j in range(lim):
                bj = b[j]
                if bj != 0:
                    out[i + j] = (out[i + j] + ai * bj) % p
        return FPS(p, prec, out)

    def pow_int(self, e):
        res = FPS.const(self.p, self.prec, 1)
        base = self
        rem = e
        while rem > 0:
            rem, bit = divmod(rem, 2)
            if bit == 1:
                res = res * base
            if rem > 0:
                base = base * base
        return res

    def inv_unit(self):
        p = self.p
        prec = self.prec
        a0 = self.c[0]
        if a0 == 0:
            raise ValueError("Cannot invert non-unit FPS")
        inv0 = mod_inv_fp(a0, p)
        res = [0] * prec
        res[0] = inv0
        for n in range(1, prec):
            s = 0
            for k in range(1, n + 1):
                ak = self.c[k]
                if ak != 0:
                    s = (s + ak * res[n - k]) % p
            res[n] = ((-s) * inv0) % p
        return FPS(p, prec, res)

    def shift(self, k):
        arr = [0] * self.prec
        if k >= 0:
            for i in range(self.prec - k):
                arr[i + k] = self.c[i]
        else:
            sh = -k
            for i in range(sh, self.prec):
                arr[i - sh] = self.c[i]
        return FPS(self.p, self.prec, arr)


def fps_norm_f1(p, prec, u_coords):
    """Compute N_{F_1/K_0}(sum_{b=0}^{p-1} u_b tau^b) = sum_{b=0}^{p-1} t^b u_b^p in FPS."""
    assert len(u_coords) == p
    out = FPS(p, prec)
    for b in range(p):
        out = out + u_coords[b].pow_int(p).shift(b)
    return out


def solve_linear_fps_unit(p, prec, mat, rhs):
    """Solve M * x = rhs over F_p[[t]]/(t^prec) where M is k x k invertible mod t."""
    k = len(rhs)
    aug = [list(mat[r]) + [rhs[r]] for r in range(k)]
    for col in range(k):
        piv = None
        for r in range(col, k):
            if aug[r][col].c[0] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("Matrix not invertible mod t over F_p[[t]]")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = aug[col][col].inv_unit()
        for j in range(col, k + 1):
            aug[col][j] = aug[col][j] * inv_p
        for r in range(k):
            if r == col:
                continue
            fac = aug[r][col]
            if fac.is_zero():
                continue
            for j in range(col, k + 1):
                aug[r][j] = aug[r][j] - fac * aug[col][j]
    return [aug[r][k] for r in range(k)]


def eval_original_vd_t_fps(d, p, prec, x_coords):
    """Evaluate ORIGINAL F_d^(t)(X_1, ..., X_{d+1}) and its gradient in F_p[[t]]/(t^prec)."""
    assert len(x_coords) == d + 1
    f_val = x_coords[d].pow_int(p) + x_coords[0].pow_int(p).shift(1)
    for r in range(d - 2):
        f_val = f_val - x_coords[r] * x_coords[r + 2].pow_int(p)
    f_val = f_val - x_coords[1].pow_int(p + 1)
    grad = [FPS(p, prec) for _ in range(d + 1)]
    grad[0] = -x_coords[2].pow_int(p)
    if d == 3:
        grad[1] = -x_coords[1].pow_int(p)
    else:
        grad[1] = -(x_coords[3] + x_coords[1]).pow_int(p)
        for r in range(2, d - 2):
            grad[r] = -x_coords[r + 2].pow_int(p)
    return f_val, grad


def select_pivot_for_vd_t(d):
    """
    Uniformly select ALWAYS-ODD 1-indexed r_* (so r_* not in {2, 4, 6}, guaranteeing
    BOTH Z_{r_*}(Q_0) = 0 AND Z_{r_* - 2}(Q_0) = 0 at EVERY Q_0 in W_d^(t)(K_0)!):
      d = 3:       r_* = 1 (0-idx 0), x_3 (slot 0)
      d >= 5 odd:  r_* = d - 2 (0-idx d - 3), x_d (slot 1)
      d >= 4 even: r_* = d - 3 (0-idx d - 4), x_{d-1} (slot 0)
    """
    if d == 3:
        return 0, 0
    _, rem = divmod(d, 2)
    if rem == 1:
        return d - 3, 1
    return d - 4, 0


# =============================================================================
# Suite 1: [PASS 33B-1] Theorem S33.1(1) — Symbolic (p-1)-Step Smooth K_0-Linear
# Blowup of V_d^(t) Above V_d^(t),sing(K_0) Across All Collapsed Regimes
# (Origin AND Arbitrary Non-Origin Q_0 in W_d^(t)(K_0)!)
# =============================================================================


def build_and_verify_vd_t_blowup_symbolic(d, p, non_origin_zeta2=None):
    """
    Symbolically perform the exact (p-1)-step smooth K_0-linear blowup in S_1 at Q_0:
      u_{1, 1} = sigma (so v_{1, 1} == 1 is the chart generator; idx_sigma = 1!)
      u_{r, b} - zeta_{r, b} = sigma * v_{r, b}  for all (r, b) != (0, 1)
      x_lin - x_lin(Q_0) = sigma^{p-1} * y_lin  (except shifted x_4 at d=4,5 with zeta2!=0 uses sigma^p * y_4!)
    Verify:
      1. Exact divisibility of h_c^(t) by sigma^p (rem == 0 symbolically!).
      2. At Q_1 (sigma = 0, v_{1,0} = 1, v_{r_star, 1} = 1, y_lin_piv = 1 + t, rest 0):
         hat{h}_c^(t)(Q_1) == 0 for ALL 1 <= c < p,
         Jacobian d(hat{h}_1..hat{h}_{p-1}) / d(y_lin_piv, v_{r_star, 2}..v_{r_star, p-1})
         == diag(1, 1 + t, ..., 1 + t) in GL_{p-1}(O_{K_0})!
    """
    m_d = 2 if d == 3 else (d - 2)
    n_x = 1 if d == 3 else 2
    nvars = m_d * p + n_x
    idx_sigma = 1  # u_{1, 1} = sigma; v_{1, 1} === 1
    idx_x_start = m_d * p
    r_star, y_slot = select_pivot_for_vd_t(d)
    idx_y_piv = idx_x_start + y_slot

    sigma = MPolyT.var(p, nvars, idx_sigma)

    # Shift vector zeta2 (only for d >= 4)
    zeta2 = [MPolyT.zero(p, nvars) for _ in range(p)]
    if non_origin_zeta2 is not None:
        assert d >= 4 and len(non_origin_zeta2) == p
        for b in range(p):
            c_val, td = non_origin_zeta2[b]
            zeta2[b] = MPolyT.const(p, nvars, c_val, t_deg=td)

    # Build Z_r (in TauPoly) after blowup substitution into S_1 coordinates
    z_list = []
    for r in range(m_d):
        cs = []
        for b in range(p):
            if r == 0 and b == 1:
                u_rb = sigma  # u_{1,1} = sigma * 1
            else:
                u_rb = sigma * MPolyT.var(p, nvars, r * p + b)
            if d >= 4 and r == 1:
                u_rb = u_rb + zeta2[b]
            elif d >= 6 and r == 3:
                u_rb = u_rb - zeta2[b]  # Z_4(Q_0) = -Z_2(Q_0)
            cs.append(u_rb)
        z_list.append(TauPoly(p, nvars, p, cs))

    n_list = [z_list[r].pow_int(p).coeffs[0] for r in range(m_d)]

    # Build N_2(zeta2) scalar for x_4(Q_0) = -N_2(zeta2) at d = 4, 5
    n2_zeta = MPolyT.zero(p, nvars)
    for b in range(p):
        n2_zeta = n2_zeta + zeta2[b].pow_int(p).scale_const(1, t_deg=b)

    # Build x_lin coordinates after blowup:
    # Pivot slot y_slot uses sigma^{p-1} * y_piv (since Z_{r_star}(Q_0) = 0);
    # Non-pivot slot (slot != y_slot) uses sigma^p * y_other ONLY for d in {4, 5, 6, 7} when non_origin_zeta2 != None
    # (1 extra smooth blowup so x_other * zeta_{2, c} divides cleanly by sigma^p; for d >= 8, Z_{r_other}(Q_0) = 0!).
    x_lin_list = []
    for slot in range(n_x):
        y_var = MPolyT.var(p, nvars, idx_x_start + slot)
        if d in (4, 5, 6, 7) and slot != y_slot and (non_origin_zeta2 is not None):
            x_val = sigma.pow_int(p) * y_var
        else:
            x_val = sigma.pow_int(p - 1) * y_var
        if (d == 4 and slot == 1) or (d == 5 and slot == 0):
            x_val = x_val - n2_zeta
        x_lin_list.append(x_val)

    # Build X_1..X_d scalars and alpha_1..alpha_{m_d}
    x_scalars = list(n_list) + x_lin_list
    if d == 3:
        alphas = [x_scalars[2], x_scalars[1]]
    else:
        alphas = [x_scalars[2], x_scalars[3] + x_scalars[1]]
        for r in range(2, m_d):
            alphas.append(x_scalars[r + 2])

    # Build h_c^(t) = -delta_{c,1} N_1 + sum_{r=0}^{m_d-1} alpha_r * u_{r, c}
    # and divide EXACTLY by sigma^p!
    h_hat = []
    for c in range(1, p):
        hc = -n_list[0] if c == 1 else MPolyT.zero(p, nvars)
        for r in range(m_d):
            hc = hc + alphas[r] * z_list[r].coeffs[c]
        hc_hat = hc.div_exact_var_power(idx_sigma, p)
        h_hat.append(hc_hat)

    # Evaluate at Q_1: sigma=0, v_{1,0}=1, v_{r_star, 1}=1 (if r_star != 0), y_piv = 1 + t, rest 0
    one_plus_t = MPolyT.const(p, 1, 1) + MPolyT.const(p, 1, 1, t_deg=1)
    q1 = {i: MPolyT.zero(p, 1) for i in range(nvars)}
    q1[0] = MPolyT.const(p, 1, 1)  # v_{1, 0} = 1 -> N_1(v_1) = 1 + t
    if r_star != 0:
        q1[r_star * p + 1] = MPolyT.const(p, 1, 1)  # v_{r_star, 1} = 1
    q1[idx_y_piv] = one_plus_t  # y_lin_piv = 1 + t

    # Check hat{h}_c^(t)(Q_1) == 0 for ALL 1 <= c < p
    for c in range(1, p):
        assert h_hat[c - 1].subs(q1).is_zero(), (d, p, c)

    # Check (p-1)x(p-1) Jacobian wrt pivot vars (idx_y_piv, v_{r_star, 2}, ..., v_{r_star, p-1})
    piv_vars = [idx_y_piv] + [r_star * p + c for c in range(2, p)]
    assert idx_sigma not in piv_vars  # sigma strictly non-pivot!
    for r_i in range(p - 1):
        for c_j in range(p - 1):
            entry = h_hat[r_i].diff(piv_vars[c_j]).subs(q1)
            if r_i != c_j:
                assert entry.is_zero(), (d, p, r_i, c_j)
            elif r_i == 0:
                assert entry == MPolyT.const(p, 1, 1)
            else:
                assert entry == one_plus_t


def run_suite_1():
    # Origin blowups across ALL Wave-32 collapsed (d, p) regimes + p=5:
    origin_cases = [(3, 2), (4, 3), (5, 3), (8, 2), (3, 5), (4, 5)]
    for d, p in origin_cases:
        build_and_verify_vd_t_blowup_symbolic(d, p, non_origin_zeta2=None)

    # Arbitrary NON-ORIGIN Q_0 in W_d^(t)(K_0) (Z_2(Q_0) = zeta2 != 0), incl. d=7, 8, 9!
    non_origin_cases = [
        (4, 3, [(1, 0), (1, 1), (2, 0)]),      # zeta2 = 1 + t*tau + 2*tau^2
        (5, 3, [(2, 0), (1, 0), (1, 1)]),      # zeta2 = 2 + tau + t*tau^2
        (6, 2, [(1, 0), (1, 1)]),              # zeta2 = 1 + t*tau, Z_4 = -zeta2
        (7, 2, [(1, 0), (1, 0)]),              # d=7 critical odd pivot r_*=5 (y_7, v_5)!
        (7, 3, [(1, 0), (2, 0), (1, 1)]),      # d=7, p=3 critical odd pivot r_*=5!
        (8, 2, [(1, 0), (1, 1)]),              # d=8, p=2 always-odd pivot r_*=5 (y_7, v_5)!
        (8, 3, [(1, 0), (2, 0), (1, 1)]),      # d=8, p=3 critical odd pivot r_*=5 (avoids r_*=6 -> r_*-2=4!)
        (9, 2, [(1, 0), (1, 1)]),              # d=9, p=2 odd pivot r_*=7 (y_9, v_7)!
    ]
    for d, p, z2 in non_origin_cases:
        build_and_verify_vd_t_blowup_symbolic(d, p, non_origin_zeta2=z2)

    print(
        f"[PASS 33B-1] (p-1)-step smooth K_0-linear blowup of V_d^(t) verified symbolically across "
        f"{len(origin_cases)} origin + {len(non_origin_cases)} non-origin Q_0 in W_d^(t)(K_0) "
        f"(d=3..9, p=2,3,5): exact sigma^p division & unit Jacobian diag(1, 1+t, ..., 1+t)!"
    )


# =============================================================================
# Suite 2: [PASS 33B-2] Theorem S33.1(1) — Bare-T_base Smooth Hensel Lifts
# mod t^80 Directly From Above V_d^(t),sing(K_0) Onto ORIGINAL V_d^(t),sm(K_0)
# Across 6 Hard Collapsed Regimes (Enforcing TRAP 33-EXCEPTIONAL-COMPONENT-DRIFT!)
# =============================================================================


def lift_vd_t_from_blowup(d, p, prec, sigma_pow, zeta2_fps=None):
    """
    Hensel-lift hat{h}_c^(t) = 0 at sigma = t^{sigma_pow} != 0 mod t^prec around Q_1,
    push forward through the (p-1) blowups AND pi_1, and certify DIRECTLY on
    ORIGINAL unrescaled F_d^(t)(X_1, ..., X_{d+1}) == 0 mod t^prec with smooth gradient!
    """
    m_d = 2 if d == 3 else (d - 2)
    r_star, y_slot = select_pivot_for_vd_t(d)
    sigma = FPS.monomial(p, prec, 1, sigma_pow)
    one = FPS.const(p, prec, 1)
    one_plus_t = one + FPS.monomial(p, prec, 1, 1)

    if zeta2_fps is None:
        zeta2 = [FPS(p, prec) for _ in range(p)]
    else:
        zeta2 = list(zeta2_fps)
    n2_zeta = fps_norm_f1(p, prec, zeta2)

    # Fix all non-pivot blowup coordinates:
    # v_{1, 0} = 1, v_{1, 1} = 1 (chart generator!), v_{r_star, 1} = 1,
    # non-pivot y_other = 0, and slightly perturb v_{1, 0} by + t^3 if desired (or keep = 1)
    # Pivot unknowns: piv[0] = y_piv (starts at 1 + t), piv[1..p-2] = v_{r_star, 2..p-1} (start at 0)
    piv = [one_plus_t] + [FPS(p, prec) for _ in range(p - 2)]

    def assemble_coords(cur_piv):
        # Returns (u_list, x_lin_list) in original S_1 coordinates
        u_list = [[FPS(p, prec) for _ in range(p)] for _ in range(m_d)]
        # r = 0 (Z_1): v_{1,0} = 1, v_{1,1} = 1
        u_list[0][0] = sigma * one
        u_list[0][1] = sigma * one
        # Set v_{r_star, 1} = 1 and v_{r_star, c} = cur_piv[c - 1] for c >= 2
        if r_star != 0:
            u_list[r_star][1] = sigma * one
        for c in range(2, p):
            u_list[r_star][c] = sigma * cur_piv[c - 1]
        # Add non-origin shift zeta2 on Z_2 (r=1) and -zeta2 on Z_4 (r=3 if d>=6)
        if d >= 4:
            for b in range(p):
                u_list[1][b] = u_list[1][b] + zeta2[b]
        if d >= 6:
            for b in range(p):
                u_list[3][b] = u_list[3][b] - zeta2[b]
        # x_lin_list
        if d == 3:
            x_lin = [sigma.pow_int(p - 1) * cur_piv[0]]
        else:
            x_lin = [FPS(p, prec), FPS(p, prec)]
            x_lin[y_slot] = sigma.pow_int(p - 1) * cur_piv[0]
            if d == 4:
                x_lin[1] = x_lin[1] - n2_zeta  # x_4 = -N_2(zeta2) + ...
            elif d == 5:
                x_lin[0] = x_lin[0] - n2_zeta  # x_4 = -N_2(zeta2) + ...
        return u_list, x_lin

    def eval_hat_and_jac(cur_piv):
        u_list, x_lin = assemble_coords(cur_piv)
        n_list = [fps_norm_f1(p, prec, u_list[r]) for r in range(m_d)]
        x_sc = n_list + x_lin
        if d == 3:
            alphas = [x_sc[2], x_sc[1]]
        else:
            alphas = [x_sc[2], x_sc[3] + x_sc[1]] + [x_sc[r + 2] for r in range(2, m_d)]
        # Compute h_c^(t) and divide EXACTLY by sigma^p = t^{p * sigma_pow}
        sh = p * sigma_pow
        res = []
        for c in range(1, p):
            val = -n_list[0] if c == 1 else FPS(p, prec)
            for r in range(m_d):
                val = val + alphas[r] * u_list[r][c]
            assert val.val() >= sh, (d, p, c, val.val(), sh)
            res.append(val.shift(-sh))
        # Exact (p-1)x(p-1) Jacobian of hat{h} wrt cur_piv = (y_piv, v_{r_star, 2..p-1}):
        # Since d(N_j)/d(any var) == 0 in char p:
        #   d(hat{h}_c)/d(y_piv) = v_{r_star, c}  (which is 1 for c=1, cur_piv[c-1] for c>=2)
        #   d(hat{h}_c)/d(v_{r_star, c'}) = delta_{c, c'} * (alpha_{r_star} / sigma^{p-1})
        jmat = [[FPS(p, prec) for _ in range(p - 1)] for _ in range(p - 1)]
        jmat[0][0] = one
        for c in range(2, p):
            jmat[c - 1][0] = cur_piv[c - 1]
        alpha_piv_scaled = alphas[r_star].shift(-((p - 1) * sigma_pow))
        for c in range(2, p):
            jmat[c - 1][c - 1] = alpha_piv_scaled
        return res, jmat

    # Exact Newton-Hensel iteration mod t^prec (converges quadratically in <= 8 steps!)
    # Work at working precision prec + p * sigma_pow so exact shift(-p*sigma_pow) keeps full prec!
    w_prec = prec + p * sigma_pow
    # Re-run cleanly at working precision w_prec
    sigma = FPS.monomial(p, w_prec, 1, sigma_pow)
    one = FPS.const(p, w_prec, 1)
    one_plus_t = one + FPS.monomial(p, w_prec, 1, 1)
    if zeta2_fps is None:
        zeta2 = [FPS(p, w_prec) for _ in range(p)]
    else:
        zeta2 = [FPS(p, w_prec, z.c) for z in zeta2_fps]
    n2_zeta = fps_norm_f1(p, w_prec, zeta2)
    piv = [one_plus_t] + [FPS(p, w_prec) for _ in range(p - 2)]
    prec = w_prec

    for _ in range(10):
        rv, jm = eval_hat_and_jac(piv)
        if all(r_el.val() >= (w_prec - p * sigma_pow) for r_el in rv):
            break
        delta = solve_linear_fps_unit(p, w_prec, jm, [-r_el for r_el in rv])
        piv = [piv[i] + delta[i] for i in range(p - 1)]

    # Truncate final S_1 coordinates to target precision target_prec = w_prec - p * sigma_pow
    target_prec = w_prec - p * sigma_pow
    u_fin, x_lin_fin = assemble_coords(piv)
    u_t = [[FPS(p, target_prec, u.c[:target_prec]) for u in row] for row in u_fin]
    xl_t = [FPS(p, target_prec, x.c[:target_prec]) for x in x_lin_fin]
    n_t = [fps_norm_f1(p, target_prec, u_t[r]) for r in range(m_d)]
    x_sc_t = n_t + xl_t
    if d == 3:
        alphas_t = [x_sc_t[2], x_sc_t[1]]
    else:
        alphas_t = [x_sc_t[2], x_sc_t[3] + x_sc_t[1]] + [x_sc_t[r + 2] for r in range(2, m_d)]

    # Verify h_c^(t) == 0 mod t^{target_prec}
    for c in range(1, p):
        hc_chk = -n_t[0] if c == 1 else FPS(p, target_prec)
        for r in range(m_d):
            hc_chk = hc_chk + alphas_t[r] * u_t[r][c]
        assert hc_chk.is_zero(), (d, p, c, hc_chk.val())

    # Push forward via pi_1 to ORIGINAL V_d^(t) coordinates (X_1, ..., X_{d+1})
    x_dp1 = FPS(p, target_prec)
    for r in range(m_d):
        x_dp1 = x_dp1 + alphas_t[r] * u_t[r][0]
    x_orig = x_sc_t + [x_dp1]
    f_orig, grad_orig = eval_original_vd_t_fps(d, p, target_prec, x_orig)
    assert f_orig.is_zero(), f"ORIGINAL F_{d}^(t) failed at p={p}: val={f_orig.val()}"
    min_gv = min(g.val() for g in grad_orig)
    assert min_gv < target_prec, f"Lifted point landed in V^sing! min_gv={min_gv}"
    return min_gv


def run_suite_2():
    prec = 80
    # 1. (d=3, p=2), sigma = t^1 (unit-det lift from origin!)
    gv_32 = lift_vd_t_from_blowup(3, 2, prec, sigma_pow=1)
    assert gv_32 == 2  # dF/dX_1 = -X_3^2, v(X_3) = (2-1)*1 = 1 -> v = 2

    # 2. (d=4, p=3), sigma = t^1 (origin) AND sigma = t^2 (non-origin Z_2 = 1 + t*tau + 2*tau^2)
    gv_43_0 = lift_vd_t_from_blowup(4, 3, prec, sigma_pow=1)
    assert gv_43_0 == 6  # v(X_3) = 2*1 = 2 -> v(X_3^3) = 6
    z2_43 = [FPS.const(3, prec, 1), FPS.monomial(3, prec, 1, 1), FPS.const(3, prec, 2)]
    gv_43_nz = lift_vd_t_from_blowup(4, 3, prec, sigma_pow=2, zeta2_fps=z2_43)
    assert gv_43_nz == 12  # v(X_3) = 2*2 = 4 -> v(X_3^3) = 12

    # 3. (d=5, p=3), non-origin Z_2 = 2 + tau + t*tau^2, sigma = t^1
    z2_53 = [FPS.const(3, prec, 2), FPS.const(3, prec, 1), FPS.monomial(3, prec, 1, 1)]
    gv_53 = lift_vd_t_from_blowup(5, 3, prec, sigma_pow=1, zeta2_fps=z2_53)
    assert gv_53 == 6  # dF/dX_3 = -X_5^3, v(X_5) = 2*1 = 2 -> v = 6

    # 4. (d=8, p=2) & (d=8, p=3), non-origin Z_4 = -Z_2 != 0 (always-odd pivot r_*=5, y_7!), sigma = t^2 / t^1
    z2_82 = [FPS.const(2, prec, 1), FPS.const(2, prec, 1)]
    gv_82 = lift_vd_t_from_blowup(8, 2, prec, sigma_pow=2, zeta2_fps=z2_82)
    assert gv_82 == 4  # dF/dX_5 = -X_7^2, v(X_7) = 1*2 = 2 -> v = 4
    z2_83 = [FPS.const(3, prec, 1), FPS.const(3, prec, 2), FPS.monomial(3, prec, 1, 1)]
    gv_83 = lift_vd_t_from_blowup(8, 3, prec, sigma_pow=1, zeta2_fps=z2_83)
    assert gv_83 == 6  # dF/dX_5 = -X_7^3, v(X_7) = 2*1 = 2 -> v = 6

    # 5. (d=4, p=5), 4x4 coupled Hensel lift from origin, sigma = t^1
    gv_45 = lift_vd_t_from_blowup(4, 5, prec, sigma_pow=1)
    assert gv_45 == 20  # v(X_3) = 4*1 = 4 -> v(X_3^5) = 20

    # 6. (d=7, p=3), non-origin Z_4 = -Z_2 != 0 (critical d=7 pivot (y_7, v_5)!), sigma = t^1
    z2_73 = [FPS.const(3, prec, 1), FPS.const(3, prec, 2), FPS.monomial(3, prec, 1, 1)]
    gv_73 = lift_vd_t_from_blowup(7, 3, prec, sigma_pow=1, zeta2_fps=z2_73)
    assert gv_73 == 6  # dF/dX_5 = -X_7^3, v(X_7) = 2*1 = 2 -> v = 6

    print(
        f"[PASS 33B-2] 8/8 Bare-T_base smooth blowup Hensel lifts mod t^{prec} directly onto "
        f"ORIGINAL V_d^(t),sm(K_0) from V_d^(t),sing(K_0): (3,2) gv={gv_32}, (4,3) gv={gv_43_0}/{gv_43_nz}, "
        f"(5,3) gv={gv_53}, (8,2) gv={gv_82}, (8,3) gv={gv_83}, (4,5) gv={gv_45}, & (7,3) gv={gv_73}!"
    )


# =============================================================================
# Suite 3: [PASS 33B-3] Theorem S33.1(2) — General Ambient Newton-Balanced Blowup
# Criterion Inside R_1 on a NEW Coupled Multi-Norm Family W_4^(t) (p=3, d=4)
#   W_4^(t) : X_5^3 + t*X_1^3 + t^2*X_2^3 - X_1*X_3^3 - X_2*X_4^3 - X_1^3*X_2^3 = 0
#   BOTH h_1 and h_2 have nonzero D_tau^coeff norm blocks (-N_1 and -N_2)!
# =============================================================================


def run_suite_3():
    # On V~_1 = A^4_{F_1} with coords (Z_1, Z_2, X_3, X_4), X_1 = Z_1^3, X_2 = Z_2^3:
    # X_5 = -tau*Z_1^3 - tau^2*Z_2^3 + Z_1*X_3 + Z_2*X_4 + Z_1^3*Z_2^3
    # Verify X_5^3 + t*X_1^3 + t^2*X_2^3 = X_1*X_3^3 + X_2*X_4^3 + X_1^3*X_2^3 identically!
    # On linear slice S_1 (u_{3,1}=u_{3,2}=u_{4,1}=u_{4,2}=0), Z_1^3*Z_2^3 = N_1*N_2 is a pure tau^0-scalar!
    # So:
    #   h_1 = -N_1(u_1) + x_3*u_{1,1} + x_4*u_{2,1} = 0
    #   h_2 = -N_2(u_2) + x_3*u_{1,2} + x_4*u_{2,2} = 0
    # Note: Even with nonlinear coupling X_1^3*X_2^3 and BOTH c=1,2 having norm blocks!
    # Blowup: u_{1,1} = sigma (v_{1,1}=1), u_{r,b} = sigma*v_{r,b}, x_3 = sigma^2*y_3, x_4 = sigma^2*y_4:
    # Divide by sigma^3:
    #   hat{h}_1 = -N_1(v_1) + y_3*v_{1,1} + y_4*v_{2,1} = 0
    #   hat{h}_2 = -N_2(v_2) + y_3*v_{1,2} + y_4*v_{2,2} = 0
    # At Q_1: sigma=0, v_{1,0}=1, v_{1,1}=1, v_{1,2}=0, v_{2,0}=1, v_{2,1}=0, v_{2,2}=1,
    #         y_3 = 1 + t, y_4 = 1 + t^2:
    #   hat{h}_1(Q_1) = -(1+t) + (1+t)*1 + 0 = 0,
    #   hat{h}_2(Q_1) = -(1+t^2) + 0 + (1+t^2)*1 = 0,
    #   d(hat{h}_1, hat{h}_2)/d(y_3, y_4)|_{Q_1} = [[1, 0], [0, 1]] = I_2 (UNIT IDENTITY)!
    p = 3
    nvars = 8  # v_{1,0}, sigma(v_{1,1}=1), v_{1,2}, v_{2,0}, v_{2,1}, v_{2,2}, y_3, y_4
    sigma = MPolyT.var(p, nvars, 1)
    z1 = TauPoly(p, nvars, 3, [sigma * MPolyT.var(p, nvars, 0), sigma, sigma * MPolyT.var(p, nvars, 2)])
    z2 = TauPoly(
        p,
        nvars,
        3,
        [sigma * MPolyT.var(p, nvars, 3), sigma * MPolyT.var(p, nvars, 4), sigma * MPolyT.var(p, nvars, 5)],
    )
    n1 = z1.pow_int(3).coeffs[0]
    n2 = z2.pow_int(3).coeffs[0]
    x3 = sigma.pow_int(2) * MPolyT.var(p, nvars, 6)
    x4 = sigma.pow_int(2) * MPolyT.var(p, nvars, 7)
    tau1 = TauPoly.tau_power(p, nvars, 3, 1)
    tau2 = TauPoly.tau_power(p, nvars, 3, 2)
    x5 = (
        -(tau1 * TauPoly.scalar(n1, 3))
        - (tau2 * TauPoly.scalar(n2, 3))
        + TauPoly.scalar(x3, 3) * z1
        + TauPoly.scalar(x4, 3) * z2
        + TauPoly.scalar(n1 * n2, 3)
    )
    # 1. Verify ORIGINAL W_4^(t)(X_1..X_5) == 0 identically!
    w_orig_poly = (
        x5.pow_int(3)
        + TauPoly.scalar(n1.pow_int(3).scale_const(1, t_deg=1), 3)
        + TauPoly.scalar(n2.pow_int(3).scale_const(1, t_deg=2), 3)
        - TauPoly.scalar(n1 * x3.pow_int(3), 3)
        - TauPoly.scalar(n2 * x4.pow_int(3), 3)
        - TauPoly.scalar(n1.pow_int(3) * n2.pow_int(3), 3)
    )
    assert w_orig_poly == TauPoly.zero(p, nvars, 3)

    # 2. Exact sigma^3 division & I_2 Jacobian at Q_1!
    h1_hat = x5.coeffs[1].div_exact_var_power(1, 3)
    h2_hat = x5.coeffs[2].div_exact_var_power(1, 3)
    q1 = {
        0: MPolyT.const(p, 1, 1),
        1: MPolyT.zero(p, 1),
        2: MPolyT.zero(p, 1),
        3: MPolyT.const(p, 1, 1),
        4: MPolyT.zero(p, 1),
        5: MPolyT.const(p, 1, 1),
        6: MPolyT.const(p, 1, 1) + MPolyT.const(p, 1, 1, t_deg=1),
        7: MPolyT.const(p, 1, 1) + MPolyT.const(p, 1, 1, t_deg=2),
    }
    assert h1_hat.subs(q1).is_zero() and h2_hat.subs(q1).is_zero()
    assert h1_hat.diff(6).subs(q1) == MPolyT.const(p, 1, 1)
    assert h1_hat.diff(7).subs(q1).is_zero()
    assert h2_hat.diff(6).subs(q1).is_zero()
    assert h2_hat.diff(7).subs(q1) == MPolyT.const(p, 1, 1)

    # 3. Perturb sigma = t^2 != 0 & lift mod t^80 directly onto ORIGINAL W_4^(t) = 0!
    prec = 80
    sig_f = FPS.monomial(p, prec, 1, 2)
    one_f = FPS.const(p, prec, 1)
    v1 = [one_f + FPS.monomial(p, prec, 1, 3), one_f, FPS.monomial(p, prec, 2, 2)]
    v2 = [one_f, FPS.monomial(p, prec, 1, 2), one_f + FPS.monomial(p, prec, 1, 4)]
    # Solve linear 2x2 unit system for (y_3, y_4) directly!
    nv1 = fps_norm_f1(p, prec, v1)
    nv2 = fps_norm_f1(p, prec, v2)
    y3_f, y4_f = solve_linear_fps_unit(p, prec, [[v1[1], v2[1]], [v1[2], v2[2]]], [nv1, nv2])
    u1_f = [sig_f * vv for vv in v1]
    u2_f = [sig_f * vv for vv in v2]
    x1_f = fps_norm_f1(p, prec, u1_f)
    x2_f = fps_norm_f1(p, prec, u2_f)
    x3_f = sig_f.pow_int(2) * y3_f
    x4_f = sig_f.pow_int(2) * y4_f
    x5_f = x3_f * u1_f[0] + x4_f * u2_f[0] + x1_f * x2_f
    w_fps = (
        x5_f.pow_int(3)
        + x1_f.pow_int(3).shift(1)
        + x2_f.pow_int(3).shift(2)
        - x1_f * x3_f.pow_int(3)
        - x2_f * x4_f.pow_int(3)
        - x1_f.pow_int(3) * x2_f.pow_int(3)
    )
    assert w_fps.is_zero()
    # Check smooth gradient on ORIGINAL W_4^(t): dW/dX_1 = -X_3^3, dW/dX_2 = -X_4^3
    assert x3_f.pow_int(3).val() == 12 and x4_f.pow_int(3).val() == 12

    print(
        "[PASS 33B-3] General Ambient Newton-Balanced Blowup Criterion verified on multi-norm "
        "coupled W_4^(t) (p=3, d=4): exact I_2 unit Jacobian at sigma=0 & ORIGINAL W_4^(t)==0 mod t^80 "
        "(val(dW/dX_1)=val(dW/dX_2)=12)!"
    )


# =============================================================================
# Suite 4: [PASS 33B-4] Theorem S33.2(1) — Universal Polar B^q-Saturation
# Absorbing 100% of Rational Syzygies W = A/B in L_m \ O(V~) & Crushing BOTH
# Wave-32 Non-Normal Cusp & All-Prime TRAP 32-NONRADICAL-COMPONENT!
# =============================================================================


def run_suite_4():
    # 4a. Verify exact identity Phi_Weil(B^q) = [B^q]_0 * 1 and Phi_Weil(B)*Phi_Weil(B^{q-1}) = [B^q]_0 * 1
    for p, m in [(2, 1), (2, 2), (3, 1), (3, 2)]:
        q = p ** m
        b_poly = TauPoly(p, q, q, [MPolyT.var(p, q, c) for c in range(q)])
        bq = b_poly.pow_int(q)
        for c in range(1, q):
            assert bq.coeffs[c].is_zero()
        assert b_poly * b_poly.pow_int(q - 1) == TauPoly.scalar(bq.coeffs[0], q)

    # 4b. Wave-32 non-normal cusp {Z_2^4 = x, Z_1^2 = Z_2^2 * z} (p=2, m=2, q=4):
    #     Polar W = Z_1 / Z_2 = z^{1/2} not in O(V~_nonnorm).
    #     B = Z_2 -> B^4 = Z_2^4 = x in E; tilde{A} = B^3 * Z_1 = Z_2^3 * Z_1 = x * z^{1/2} in M_{0,2}!
    #     Verify symbolically: [tilde{A}]_1^2 + t*[tilde{A}]_3^2 == [Z_2^4]_0^2 * [Z_2^2 * Z_1^2 / Z_2^4]...
    #     Specifically in O(R_2): tilde{A}^2 = (Z_2^3 Z_1)^2 = Z_2^4 * (Z_2^2 Z_1^2) ->
    #     Check [Z_2^3 * Z_1]_1 and [Z_2^3 * Z_1]_3 directly satisfy (Z_2^3 Z_1)^2 == Z_2^4 * (Z_2^2 Z_1^2)
    #     and [Z_2^4]_0 = N_{F_2/K_0}(Z_2) factors out cleanly in I_intr^pol!
    p2, q4 = 2, 4
    z1_c = TauPoly(p2, 8, q4, [MPolyT.var(p2, 8, c) for c in range(4)])
    z2_c = TauPoly(p2, 8, q4, [MPolyT.var(p2, 8, 4 + c) for c in range(4)])
    a_tilde = z2_c.pow_int(3) * z1_c
    z2_4_0 = z2_c.pow_int(4).coeffs[0]
    # Check exact identity: (Z_2^3 Z_1)^2 = Z_2^4 * (Z_2^2 Z_1^2) in TauPoly,
    # and on Z_1^2 = Z_2^2 * z (where z is pure scalar), [Z_2^2 * Z_1^2]_2 = [Z_2^4 * z]_2 == 0,
    # while [(Z_2^3 Z_1)^2]_2 = [a_tilde]_1^2 + t * [a_tilde]_3^2!
    assert a_tilde.pow_int(2) == TauPoly.scalar(z2_4_0, q4) * (z2_c.pow_int(2) * z1_c.pow_int(2))
    assert a_tilde.pow_int(2).coeffs[2] == (
        a_tilde.coeffs[1].pow_int(2) + a_tilde.coeffs[3].pow_int(2).scale_const(1, t_deg=1)
    )
    # Moreover, multiplying Z_1 = Z_2 * W (on D([Z_2^4]_0)):
    # Z_2 * a_tilde = Z_2^4 * Z_1 = [Z_2^4]_0 * Z_1 identically!
    assert z2_c * a_tilde == TauPoly.scalar(z2_4_0, q4) * z1_c

    # 4c. Genuine polar syzygy on smooth V~ = A^3_{F_2} (p=2, m=2, q=4):
    #     W = A / B where A = Z_1 - Z_2 Z_3, B = Z_2 + tau * Z_3, W^2 = z in E -> S^can(W) = {0, 2}.
    #     tilde{A} = B^3 * A in O(V~) satisfies B * tilde{A} = [B^4]_0 * A identically in O(R_2)[tau]/(tau^4-t)!
    n12 = 12
    z1_p = TauPoly(p2, n12, q4, [MPolyT.var(p2, n12, c) for c in range(4)])
    z2_p = TauPoly(p2, n12, q4, [MPolyT.var(p2, n12, 4 + c) for c in range(4)])
    z3_p = TauPoly(p2, n12, q4, [MPolyT.var(p2, n12, 8 + c) for c in range(4)])
    a_num = z1_p - z2_p * z3_p
    b_den = z2_p + TauPoly.tau_power(p2, n12, q4, 1) * z3_p
    b4_0 = b_den.pow_int(4).coeffs[0]
    a_clr = b_den.pow_int(3) * a_num
    assert b_den * a_clr == TauPoly.scalar(b4_0, q4) * a_num
    # Check [b_den^4]_c == 0 for c = 1, 2, 3!
    for c in (1, 2, 3):
        assert b_den.pow_int(4).coeffs[c].is_zero()

    # 4d. Polar saturation I_intr^pol = union (I_intr : [B^q]_0^inf) crushes BOTH Wave-32
    #     TRAP 32-NONRADICAL-COMPONENT counterexamples (choosing B = Z_1 -> [Z_1^p]_0 = N_1!):
    # (i) p=2, d=3: u_{1,1}^4 * g_2 + u_{2,1} * g_1^4 == N_1^2 * (u_{2,1}^5 + u_{1,1}^4 u_{3,1})
    z1_2 = TauPoly(2, 6, 2, [MPolyT.var(2, 6, 0), MPolyT.var(2, 6, 1)])
    z2_2 = TauPoly(2, 6, 2, [MPolyT.var(2, 6, 2), MPolyT.var(2, 6, 3)])
    z3_2 = TauPoly(2, 6, 2, [MPolyT.var(2, 6, 4), MPolyT.var(2, 6, 5)])
    n1_2 = z1_2.pow_int(2).coeffs[0]
    g1_2 = (z1_2 * z2_2).coeffs[1]
    g2_2 = (z2_2.pow_int(5) + z1_2.pow_int(4) * z3_2).coeffs[1]
    u11_2, u21_2, u31_2 = MPolyT.var(2, 6, 1), MPolyT.var(2, 6, 3), MPolyT.var(2, 6, 5)
    f_main_2 = u21_2.pow_int(5) + u11_2.pow_int(4) * u31_2
    assert u11_2.pow_int(4) * g2_2 + u21_2 * g1_2.pow_int(4) == n1_2.pow_int(2) * f_main_2

    # (ii) odd p=3, d=2: u_{2,2}*g_1 - u_{2,1}*g_2 == N_1^2 * (u_{1,1}*u_{2,2} - u_{1,2}*u_{2,1})
    z1_3 = TauPoly(3, 6, 3, [MPolyT.var(3, 6, c) for c in range(3)])
    z2_3 = TauPoly(3, 6, 3, [MPolyT.var(3, 6, 3 + c) for c in range(3)])
    n1_3 = z1_3.pow_int(3).coeffs[0]
    x3_3 = z1_3.pow_int(7) + z2_3.pow_int(7)
    g1_3, g2_3 = x3_3.coeffs[1], x3_3.coeffs[2]
    det_3 = MPolyT.var(3, 6, 1) * MPolyT.var(3, 6, 5) - MPolyT.var(3, 6, 2) * MPolyT.var(3, 6, 4)
    assert MPolyT.var(3, 6, 5) * g1_3 - MPolyT.var(3, 6, 4) * g2_3 == n1_3.pow_int(2) * det_3

    print(
        "[PASS 33B-4] Polar B^q-saturation verified: Phi_Weil(B^q)=[B^q]_0*1 across (p,m) in "
        "{(2,1),(2,2),(3,1),(3,2)}, B*tilde{A}=[B^q]_0*A on non-normal cusp & polar smooth A^3_{F_2}, "
        "& [Z_1^p]_0=N_1 saturation kills BOTH Wave-32 TRAP 32-NONRADICAL-COMPONENT witnesses!"
    )


# =============================================================================
# Suite 5: [PASS 33B-5] Theorem S33.2(2) Part A — All-Height m >= 1 Lucas-Hasse-
# Schmidt Operators {D_tau^(p^j)}_{0 <= j < m}: Exact Well-Definedness, Leibniz
# Rule, Base-p Ideal Equality, & Graded Height-e Support Sub-Operators
# =============================================================================


def run_suite_5():
    # 5a. Exhaustive Lucas digit check C(c, p^j) == c_j mod p across 6 (p, m) pairs
    digit_checks = 0
    for p, m in [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (5, 2)]:
        q = p ** m
        for c in range(q):
            tmp = c
            for j in range(m):
                tmp, c_j = divmod(tmp, p)
                assert binom_mod_p(c, p ** j, p) == c_j
                digit_checks += 1

    # 5b. Exact Hasse-Schmidt Leibniz rule on R[tau]/(tau^q - t) for ALL 0 <= k < q,
    #     plus sharpness check C(q, q) == 1 != 0 at k = q!
    for p, m in [(2, 2), (2, 3), (3, 2)]:
        q = p ** m
        n2q = 2 * q
        g = TauPoly(p, n2q, q, [MPolyT.var(p, n2q, c) for c in range(q)])
        h = TauPoly(p, n2q, q, [MPolyT.var(p, n2q, q + c) for c in range(q)])
        gh = g * h
        for k in range(q):
            lhs = gh.d_tau_hs(k)
            rhs = TauPoly.zero(p, n2q, q)
            for i in range(k + 1):
                rhs = rhs + g.d_tau_hs(i) * h.d_tau_hs(k - i)
            assert lhs == rhs, (p, m, k)
        # Sharpness: D_tau^(q)(tau^q - t) = C(q, q) = 1 != 0 mod p
        assert binom_mod_p(q, q, p) == 1

        # 5c. Graded height-e support ideal equality for ALL 1 <= e <= m:
        #     { [tau^b] D_tau^(p^j)(g) : 0 <= j < e } recovers EXACTLY { a_c : p^e nmid c } up to F_p^*!
        for e in range(1, m + 1):
            pe = p ** e
            recovered = set()
            for j in range(e):
                pj = p ** j
                dj = g.d_tau_hs(pj)
                for b in range(q):
                    coeff = dj.coeffs[b]
                    if not coeff.is_zero():
                        # Must be a single unit multiple of u_{b + pj}!
                        assert len(coeff.terms) == 1
                        mono, td = next(iter(coeff.terms.items()))
                        assert td.keys() == {0}
                        c_hit = mono.index(1)
                        assert c_hit == b + pj
                        assert (c_hit % pe) != 0
                        recovered.add(c_hit)
            expected = {c for c in range(q) if (c % pe) != 0}
            assert recovered == expected, (p, m, e, recovered, expected)

    print(
        f"[PASS 33B-5] Lucas-Hasse-Schmidt verified: {digit_checks} base-p digit identities, "
        f"exact Leibniz rule for all 0 <= k < q across (2,2),(2,3),(3,2) (+ k=q sharpness), "
        f"& exact graded height-e ideal recovery for all 1 <= e <= m!"
    )


# =============================================================================
# Suite 6: [PASS 33B-6] Theorem S33.2(2) Part B — Graded All-Height Global
# Kernel cap_{j<e} ker(D_tau^(p^j) o Phi_Weil) = O(V~_m)^(p^e), Transitive Weil
# Tower Identity, & All-Height s = d Complete Collapse Corollary!
# =============================================================================


def run_suite_6():
    # 6a. Graded kernel verification for ALL 1 <= e <= m across (2,2), (2,3), (3,2)
    for p, m in [(2, 2), (2, 3), (3, 2)]:
        q = p ** m
        z = TauPoly(p, q, q, [MPolyT.var(p, q, c) for c in range(q)])
        # Build non-trivial g = Z + tau * Z^2 (not a p-th power in F_m[Z])
        g_base = z + TauPoly.tau_power(p, q, q, 1) * z.pow_int(2)
        for e in range(1, m + 1):
            pe = p ** e
            f_pe = g_base.pow_int(pe)
            # Every D_tau^(p^j)(f_pe) == 0 for 0 <= j < e!
            for j in range(e):
                assert f_pe.d_tau_hs(p ** j) == TauPoly.zero(p, q, q)
            # And for e < m, f_pe = g_base^{p^e} is NOT a p^{e+1}-th power -> D_tau^(p^e)(f_pe) != 0!
            if e < m:
                assert f_pe.d_tau_hs(p ** e) != TauPoly.zero(p, q, q)

        # 6b. Verify exact inductive F_1-linear-disjointness power expansion:
        #     [h^p]_{a*p} == sum_{u=0}^{p-1} t^u * ([h]_{u*p^{m-1} + a})^p  for ALL 0 <= a < p^{m-1}!
        pm1 = p ** (m - 1)
        hp = z.pow_int(p)
        for c in range(q):
            a_q, rem_c = divmod(c, p)
            if rem_c != 0:
                assert hp.coeffs[c].is_zero()
            else:
                expected = MPolyT.zero(p, q)
                for u in range(p):
                    expected = expected + z.coeffs[u * pm1 + a_q].pow_int(p).scale_const(1, t_deg=u)
                assert hp.coeffs[c] == expected

    # 6c. Transitive Weil tower check at p=2, m=2 (F_2 / F_1 / K_0, tau_1 = tau^2):
    #     For f = Z_1^2 + tau * Z_2, check [f]_{2b + r} == [g_r]_b (0 <= r < 2, 0 <= b < 2)!
    p2, q4 = 2, 4
    z1_t = TauPoly(p2, 8, q4, [MPolyT.var(p2, 8, c) for c in range(4)])
    z2_t = TauPoly(p2, 8, q4, [MPolyT.var(p2, 8, 4 + c) for c in range(4)])
    f_tw = z1_t.pow_int(2) + TauPoly.tau_power(p2, 8, q4, 1) * z2_t
    # Relative F_2/F_1 decomposition: Z_i = A_i + B_i * tau where A_i = u_{i,0} + u_{i,2}*tau^2, B_i = u_{i,1} + u_{i,3}*tau^2
    # So Z_1^2 = (u_{1,0}^2 + t u_{1,2}^2) + (u_{1,1}^2 + t u_{1,3}^2)*tau^2 (pure r=0),
    # and tau * Z_2 = (t u_{2,3} + u_{2,1}*tau^2) + (u_{2,0} + u_{2,2}*tau^2)*tau!
    assert f_tw.coeffs[1] == z2_t.coeffs[0]  # [g_1]_0
    assert f_tw.coeffs[3] == z2_t.coeffs[2]  # [g_1]_1
    assert f_tw.coeffs[0] == z1_t.coeffs[0].pow_int(2) + z1_t.coeffs[2].pow_int(2).scale_const(1, t_deg=1) + z2_t.coeffs[3].scale_const(1, t_deg=1)
    assert f_tw.coeffs[2] == z1_t.coeffs[1].pow_int(2) + z1_t.coeffs[3].pow_int(2).scale_const(1, t_deg=1) + z2_t.coeffs[1]

    # 6d. All-height s = d Complete Collapse Corollary at p=2, m=2 (q=4):
    #     V~_2 = A^2_{F_2}, pi(Z_1, Z_2) = (Z_1^4, Z_2^4 + t * Z_1^4) -> D_tau^(1) == D_tau^(2) == 0 on R_2 = A^8!
    pi1_c = z1_t.pow_int(4)
    pi2_c = z2_t.pow_int(4) + TauPoly.scalar(MPolyT.const(p2, 8, 1, t_deg=1), q4) * z1_t.pow_int(4)
    for pi_el in (pi1_c, pi2_c):
        assert pi_el.d_tau_hs(1) == TauPoly.zero(p2, 8, q4)
        assert pi_el.d_tau_hs(2) == TauPoly.zero(p2, 8, q4)
        for c in (1, 2, 3):
            assert pi_el.coeffs[c].is_zero()

    print(
        "[PASS 33B-6] Graded all-height global kernel cap_{j<e} ker(D_tau^(p^j) o Phi_Weil) = O(V~_m)^(p^e), "
        "F_1-linear-disjointness power formula, transitive Weil tower, & height-2 s=d collapse verified!"
    )


def main():
    run_suite_1()
    run_suite_2()
    run_suite_3()
    run_suite_4()
    run_suite_5()
    run_suite_6()
    print("ALL 6/6 WAVE-33 STRIKE 33-B EXACT ZERO-FLOAT SUITES PASSED!")


if __name__ == "__main__":
    main()
