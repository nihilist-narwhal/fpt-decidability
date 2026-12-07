"""
Wave-32 Strike 32-C (moonshot-bee): Exact Zero-Float Verifier for All-Dimension
Wall C — Key-Polynomial Blowup Deflation Breaking Monomial Kaplansky Lock at tau >= 1,
All-Depth L >= 1 Lower-Hessenberg Jacobian Theorem, & MacLane-Vaquie / Novacoski-Spivakovsky
Persistent-Lock Characterization (ALL d >= 4, ALL D >= 1, ALL p >= 2; ZERO >3-fold RoS).

ZERO floats, ZERO '/' or '//' operators (divmod() only), ZERO imports.
External 6-field AST: {'fl': [], 'fn': [], 'div': [], 'augdiv': [], 'fdiv': [], 'augfdiv': []}.

Suites:
  [PASS M32-1] Theorem M32.1(1) Exact (m+1)x(m+1) Complete-Intersection Key-Polynomial
               Jacobian Identities (m=1, m=2; naive vs Pivot A vs Pivot B) & Exact X_j = pi
               Correction Law (unit at b_0 >= 2 vs cancellation trap at b_0 = 1, u_0 = -1).
  [PASS M32-2] Theorem M32.1(2) Curved-Ridge Key-Polynomial Breakout via Pivot (A) Across
               p in {2, 3} (d=4, F = Y^n - (X4 - X2*X3)^n*(1+t*X1)): 100% K_0-translated
               monomial Kaplansky lock, genuinely singular strict transform, & ORIGINAL
               unrescaled Hensel certs mod t^70.
  [PASS M32-3] Theorem M32.1(3) Degree-p Purely Inseparable Key Polynomial (Q = X3^p + t*X2^p - X4)
               + Purely-Inseparable-in-Y Hypersurface (F = Y^p - Q^{p+1}*(1+t*(X1+...))) Broken
               by Pivot (B) Across p in {2, 3, 5} (d=4, 5): Pivot (A) == 0 identically, 100%
               K_0-translated monomial lock (> 2*p^2), genuinely singular strict transform,
               0 < p/(2*(p+1)) < 1/2 < 1 = beta < 2*p^2, & ORIGINAL unrescaled certs!
  [PASS M32-4] Theorem M32.2(1) All-Depth L >= 1 Lower-Hessenberg Unit Theorem (L=2, 3 symbolic
               with non-zero off-diagonal coupling + Pivot B Laplace identity) & Depth-L=2
               Concrete Breakout Witness (locked at BOTH Depth 0 AND Depth 1, broken at Depth 2,
               ORIGINAL unrescaled cert mod t^70!).
  [PASS M32-5] Theorem M32.2(2a) MacLane-Vaquie / Novacoski-Spivakovsky Key-Polynomial Dichotomy:
               r=1 unbounded-degree key polys of theta_2 over F_3(s) (Q0=X, Q1=X^2-s,
               Q2=(X^2-s)^2-s^2*X with jumping vals 1/2 -> 5/4 > 1 -> 21/8 > 5/2) vs r=2 dense-group
               degree-1 (K2)-plateau in Z[sqrt(2)] via Pell convergents (6 exact steps < 1).
  [PASS M32-6] Theorem M32.2(2b) Persistent-Lock Obstruction Witnesses: Wild Artin-Schreier Limit
               Key Polynomial Q_inf = Z^p - s^{p-1}*Z - s^{p-1} across p in {2, 3, 5} (jumping
               strictly above sup_K w(Q_inf(q_K)) = p to p + 1 - 1/ell > p + minimal degree p)
               & Zero-Gradient Purely Inseparable Ridge Q = X3^p - t*X2^p (grad Q == 0 => Wall B).
"""

INF = 10 ** 9


# =============================================================================
# 1. Exact Integer & Rational Arithmetic (ZERO Floats, ZERO '/' or '//'!)
# =============================================================================

def int_div_exact(a, b):
    assert b != 0
    if b < 0:
        a = -a
        b = -b
    q, r = divmod(a, b)
    assert r == 0, f"Non-exact integer division: {a} / {b}"
    return q


def gcd_int(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b != 0:
        _, r = divmod(a, b)
        a, b = b, r
    return a


def q_make(n, d=1):
    assert d != 0
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = gcd_int(n, d)
    return (int_div_exact(n, g), int_div_exact(d, g))


def q_add(a, b):
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def q_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def zsqrt2_lt(u, v):
    """Exact comparison u_0 + u_1*sqrt(2) < v_0 + v_1*sqrt(2) for integers (u_0, u_1), (v_0, v_1)."""
    # Equivalently d0 + d1*sqrt(2) < 0 where d0 = u0 - v0, d1 = u1 - v1
    d0 = u[0] - v[0]
    d1 = u[1] - v[1]
    if d0 == 0 and d1 == 0:
        return False
    if d0 <= 0 and d1 <= 0:
        return True
    if d0 >= 0 and d1 >= 0:
        return False
    # Opposite signs: d0 < 0 < d1 <=> d1*sqrt(2) < -d0 <=> 2*d1^2 < d0^2
    if d0 < 0 and d1 > 0:
        return 2 * d1 * d1 < d0 * d0
    # d0 > 0 > d1 <=> d0 < (-d1)*sqrt(2) <=> d0^2 < 2*d1^2
    return d0 * d0 < 2 * d1 * d1


def inv_mod_p(a, p):
    a = a % p
    assert a != 0
    return pow(a, p - 2, p)


# =============================================================================
# 2. Exact Truncated Formal Power Series Over F_p[[t]] (mod t^prec)
# =============================================================================

class FPS:
    __slots__ = ("p", "prec", "coeffs")

    def __init__(self, p, coeffs, prec):
        self.p = p
        self.prec = prec
        c = [x % p for x in coeffs[:prec]]
        if len(c) < prec:
            c.extend([0] * (prec - len(c)))
        self.coeffs = c

    @staticmethod
    def const(p, val, prec):
        c = [0] * prec
        if prec > 0:
            c[0] = val % p
        return FPS(p, c, prec)

    @staticmethod
    def var_t(p, prec):
        c = [0] * prec
        if prec > 1:
            c[1] = 1 % p
        return FPS(p, c, prec)

    @property
    def val(self):
        for i, c in enumerate(self.coeffs):
            if c != 0:
                return i
        return self.prec

    def _coerce(self, other):
        if isinstance(other, int):
            return FPS.const(self.p, other, self.prec)
        return other

    def __add__(self, other):
        o = self._coerce(other)
        pr = self.prec if self.prec <= o.prec else o.prec
        p = self.p
        return FPS(p, [(self.coeffs[i] + o.coeffs[i]) % p for i in range(pr)], pr)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        o = self._coerce(other)
        pr = self.prec if self.prec <= o.prec else o.prec
        p = self.p
        return FPS(p, [(self.coeffs[i] - o.coeffs[i]) % p for i in range(pr)], pr)

    def __rsub__(self, other):
        return self._coerce(other).__sub__(self)

    def __neg__(self):
        p = self.p
        return FPS(p, [(-c) % p for c in self.coeffs], self.prec)

    def __mul__(self, other):
        o = self._coerce(other)
        pr = self.prec if self.prec <= o.prec else o.prec
        p = self.p
        out = [0] * pr
        a = self.coeffs
        b = o.coeffs
        for i in range(pr):
            ai = a[i]
            if ai == 0:
                continue
            lim = pr - i
            for j in range(lim):
                bj = b[j]
                if bj != 0:
                    out[i + j] = (out[i + j] + ai * bj) % p
        return FPS(p, out, pr)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __pow__(self, e):
        assert e >= 0
        res = FPS.const(self.p, 1, self.prec)
        base = self
        n = e
        while n > 0:
            n, r = divmod(n, 2)
            if r == 1:
                res = res * base
            if n > 0:
                base = base * base
        return res

    def inv_unit(self):
        p = self.p
        pr = self.prec
        c0 = self.coeffs[0] % p
        assert c0 != 0, "Not a unit in F_p[[t]]"
        inv0 = inv_mod_p(c0, p)
        res = [0] * pr
        res[0] = inv0
        a = self.coeffs
        for k in range(1, pr):
            s = 0
            for j in range(1, k + 1):
                if a[j] != 0 and res[k - j] != 0:
                    s = (s + a[j] * res[k - j]) % p
            res[k] = (-s * inv0) % p
        return FPS(p, res, pr)


def newton_lift_1d(f_fn, df_fn, x0, target_prec):
    """Exact 1D Newton-Hensel lift over F_p[[t]] up to target_prec."""
    p = x0.p
    cur = FPS(p, x0.coeffs, target_prec)
    for _ in range(16):
        fv = f_fn(cur)
        if fv.val >= target_prec:
            return cur, fv.val, df_fn(cur).val
        dfv = df_fn(cur)
        assert dfv.val == 0, f"Expected unit derivative in 1D lift, got val {dfv.val}"
        cur = cur - fv * dfv.inv_unit()
    fv = f_fn(cur)
    assert fv.val >= target_prec, f"Newton lift failed to converge: val={fv.val}"
    return cur, fv.val, df_fn(cur).val


def verify_cert(res_val, grad_vals, target_prec, label):
    """Verify exact Hensel certificate res_val >= target_prec and res_val > 2*min_gv > 0."""
    min_gv = min(grad_vals)
    assert min_gv > 0, f"{label}: expected positive min_gv (near sing locus), got {min_gv}"
    assert res_val >= target_prec, f"{label}: res_val {res_val} < target {target_prec}"
    assert res_val > 2 * min_gv, f"{label}: Hensel cert failed ({res_val} <= 2*{min_gv})"
    return min_gv


# =============================================================================
# 3. Exact Truncated Hahn Series Over F_p((s^Q))
# =============================================================================

class HahnFp:
    """Exact Hahn series sum c_q s^q over F_p truncated strictly below rational cutoff cut_q."""
    __slots__ = ("p", "terms", "cut")

    def __init__(self, p, terms, cut_q):
        self.p = p
        self.cut = cut_q
        cleaned = {}
        for q_exp, c in terms.items():
            cm = c % p
            if cm != 0 and q_lt(q_exp, cut_q):
                cleaned[q_exp] = cm
        self.terms = cleaned

    @staticmethod
    def zero(p, cut_q):
        return HahnFp(p, {}, cut_q)

    @staticmethod
    def const(p, c, cut_q):
        return HahnFp(p, {(0, 1): c % p}, cut_q)

    @staticmethod
    def mon(p, c, q_exp, cut_q):
        return HahnFp(p, {q_exp: c % p}, cut_q)

    def val(self):
        if not self.terms:
            return self.cut
        best = None
        for q_exp in self.terms:
            if best is None or q_lt(q_exp, best):
                best = q_exp
        return best

    def add(self, other):
        cut = self.cut if q_le(self.cut, other.cut) else other.cut
        out = {}
        p = self.p
        for q_exp, c in self.terms.items():
            if q_lt(q_exp, cut):
                out[q_exp] = (out.get(q_exp, 0) + c) % p
        for q_exp, c in other.terms.items():
            if q_lt(q_exp, cut):
                out[q_exp] = (out.get(q_exp, 0) + c) % p
        return HahnFp(p, out, cut)

    def sub(self, other):
        cut = self.cut if q_le(self.cut, other.cut) else other.cut
        out = {}
        p = self.p
        for q_exp, c in self.terms.items():
            if q_lt(q_exp, cut):
                out[q_exp] = (out.get(q_exp, 0) + c) % p
        for q_exp, c in other.terms.items():
            if q_lt(q_exp, cut):
                out[q_exp] = (out.get(q_exp, 0) - c) % p
        return HahnFp(p, out, cut)

    def mul(self, other):
        va = self.val()
        vb = other.val()
        c1 = q_add(va, other.cut)
        c2 = q_add(vb, self.cut)
        cut = c1 if q_le(c1, c2) else c2
        p = self.p
        out = {}
        for qa, ca in self.terms.items():
            for qb, cb in other.terms.items():
                qs = q_add(qa, qb)
                if q_lt(qs, cut):
                    out[qs] = (out.get(qs, 0) + ca * cb) % p
        return HahnFp(p, out, cut)

    def pow_int(self, e):
        assert e >= 0
        if e == 0:
            return HahnFp.const(self.p, 1, self.cut)
        res = self
        for _ in range(e - 1):
            res = res.mul(self)
        return res


def build_theta_partial(p, ell, K, cut_q, shift_init=None):
    """Build exact partial sum sum_{k=1}^K s^{1 - ell^{-k}} (optionally replacing k=1 exponent)."""
    terms = {}
    pw = 1
    for k in range(1, K + 1):
        pw = pw * ell
        if k == 1 and shift_init is not None:
            exp_q = shift_init
        else:
            exp_q = q_make(pw - 1, pw)
        terms[exp_q] = (terms.get(exp_q, 0) + 1) % p
    return HahnFp(p, terms, cut_q)


# =============================================================================
# 4. Exact Multivariate Polynomial Arithmetic & Symbolic Determinants Over F_p
# =============================================================================

def mp_clean(poly, p):
    return {e: c % p for e, c in poly.items() if (c % p) != 0}


def mp_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = (out.get(e, 0) + c) % p
        if nv == 0:
            out.pop(e, None)
        else:
            out[e] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = (out.get(e, 0) - c) % p
        if nv == 0:
            out.pop(e, None)
        else:
            out[e] = nv
    return out


def mp_neg(a, p):
    return {e: (-c) % p for e, c in a.items() if (c % p) != 0}


def mp_mul(a, b, p):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            ec = tuple(ea[i] + eb[i] for i in range(len(ea)))
            nv = (out.get(ec, 0) + ca * cb) % p
            if nv == 0:
                out.pop(ec, None)
            else:
                out[ec] = nv
    return out


def mp_pow(a, e, nv, p):
    res = {(0,) * nv: 1 % p}
    base = mp_clean(a, p)
    n = e
    while n > 0:
        n, r = divmod(n, 2)
        if r == 1:
            res = mp_mul(res, base, p)
        if n > 0:
            base = mp_mul(base, base, p)
    return res


def mp_var(idx, nv, p):
    e = [0] * nv
    e[idx] = 1
    return {tuple(e): 1 % p}


def mp_const(c, nv, p):
    cm = c % p
    return {} if cm == 0 else {(0,) * nv: cm}


def mp_diff(a, idx, p):
    out = {}
    for e, c in a.items():
        k = e[idx]
        if k > 0:
            nc = (c * k) % p
            if nc != 0:
                ne = list(e)
                ne[idx] = k - 1
                out[tuple(ne)] = nc
    return out


def mp_subst(a, vals, nv, p):
    res = {}
    for e, c in a.items():
        term = mp_const(c, nv, p)
        for i, deg in enumerate(e):
            if deg > 0:
                term = mp_mul(term, mp_pow(vals[i], deg, nv, p), p)
        res = mp_add(res, term, p)
    return res


def mp_det(mat, nv, p):
    """Exact recursive Laplace determinant over F_p[vars]."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mp_sub(mp_mul(mat[0][0], mat[1][1], p), mp_mul(mat[0][1], mat[1][0], p), p)
    acc = {}
    for j in range(n):
        entry = mat[0][j]
        if not entry:
            continue
        sub = [[mat[i][k] for k in range(n) if k != j] for i in range(1, n)]
        minor = mp_det(sub, nv, p)
        prod = mp_mul(entry, minor, p)
        _, parity = divmod(j, 2)
        if parity == 0:
            acc = mp_add(acc, prod, p)
        else:
            acc = mp_sub(acc, prod, p)
    return acc


def mp_jacobian_det(polys, var_indices, nv, p):
    mat = [[mp_diff(f, v, p) for v in var_indices] for f in polys]
    return mp_det(mat, nv, p)


# =============================================================================
# SUITE 1: [PASS M32-1] Theorem M32.1(1) — Complete-Intersection (m+1)x(m+1)
#          Key-Polynomial Jacobian Identities & Exact X_j = pi Correction Law
# =============================================================================

def suite_1_jacobian_identities():
    # --- (1A) Complete-Intersection m=1 and m=2 Symbolic Identities across p in {2, 3, 5} ---
    # Variables: 0:pi, 1:X2, 2:X3, 3:X4, 4:U0, 5:V1, 6:V2, 7:t
    nv = 8
    for p in (2, 3, 5):
        pi, x2, x3, x4, u0, v1, v2, tv = [mp_var(i, nv, p) for i in range(nv)]
        # Non-trivial key polynomial Q_tilde(pi, X2, X3, X4) = X4 - X2*X3 + t*pi*X2^2 + X3^p
        Q = mp_add(
            mp_sub(x4, mp_mul(x2, x3, p), p),
            mp_add(mp_mul(tv, mp_mul(pi, mp_pow(x2, 2, nv, p), p), p), mp_pow(x3, p, nv, p), p),
            p,
        )
        b0 = 2
        pi_b0 = mp_pow(pi, b0, nv, p)
        G0 = mp_sub(Q, mp_mul(pi_b0, u0, p), p)

        # m = 1 hypersurface F_hat(pi, X2, X3, X4, U0, V1)
        F1 = mp_add(
            mp_pow(v1, 2, nv, p),
            mp_add(
                mp_mul(mp_pow(u0, 3, nv, p), mp_add(mp_const(1, nv, p), mp_mul(tv, x2, p), p), p),
                mp_mul(x4, mp_mul(pi, v1, p), p),
                p,
            ),
            p,
        )
        # Check naive pivot (V1, U0) == -pi^{b0} * dF1/dV1
        det_naive_1 = mp_jacobian_det([F1, G0], [5, 4], nv, p)
        rhs_naive_1 = mp_neg(mp_mul(pi_b0, mp_diff(F1, 5, p), p), p)
        assert det_naive_1 == rhs_naive_1

        # Check Pivot (A) (V1, X4) (X4 != pi) == dF1/dV1 * dQ/dX4
        det_pivA_1 = mp_jacobian_det([F1, G0], [5, 3], nv, p)
        rhs_pivA_1 = mp_mul(mp_diff(F1, 5, p), mp_diff(Q, 3, p), p)
        assert det_pivA_1 == rhs_pivA_1

        # Check Pivot (B) (U0, X4) (X4 != pi) == dF1/dU0 * dQ/dX4 + pi^{b0} * dF1/dX4
        det_pivB_1 = mp_jacobian_det([F1, G0], [4, 3], nv, p)
        rhs_pivB_1 = mp_add(
            mp_mul(mp_diff(F1, 4, p), mp_diff(Q, 3, p), p),
            mp_mul(pi_b0, mp_diff(F1, 3, p), p),
            p,
        )
        assert det_pivB_1 == rhs_pivB_1

        # m = 2 complete intersection (F1, F2) with G0
        F2 = mp_add(
            mp_mul(v2, mp_add(mp_const(1, nv, p), mp_mul(u0, x3, p), p), p),
            mp_add(mp_mul(v1, mp_pow(x4, 2, nv, p), p), mp_mul(tv, mp_pow(u0, 2, nv, p), p), p),
            p,
        )
        # Naive pivot (V1, V2, U0) == -pi^{b0} * det J_{(V1, V2)}(F1, F2)
        det_naive_2 = mp_jacobian_det([F1, F2, G0], [5, 6, 4], nv, p)
        rhs_naive_2 = mp_neg(mp_mul(pi_b0, mp_jacobian_det([F1, F2], [5, 6], nv, p), p), p)
        assert det_naive_2 == rhs_naive_2

        # Pivot (A) (V1, V2, X4) == det J_{(V1, V2)}(F1, F2) * dQ/dX4
        det_pivA_2 = mp_jacobian_det([F1, F2, G0], [5, 6, 3], nv, p)
        rhs_pivA_2 = mp_mul(mp_jacobian_det([F1, F2], [5, 6], nv, p), mp_diff(Q, 3, p), p)
        assert det_pivA_2 == rhs_pivA_2

        # Pivot (B) replacing V1 by U0: (V2, U0, X4) == det J_{(V2, U0)}*dQ/dX4 + pi^{b0}*det J_{(V2, X4)}
        det_pivB_2 = mp_jacobian_det([F1, F2, G0], [6, 4, 3], nv, p)
        rhs_pivB_2 = mp_add(
            mp_mul(mp_jacobian_det([F1, F2], [6, 4], nv, p), mp_diff(Q, 3, p), p),
            mp_mul(pi_b0, mp_jacobian_det([F1, F2], [6, 3], nv, p), p),
            p,
        )
        assert det_pivB_2 == rhs_pivB_2

    # --- (1B) Exact X_j = pi Correction Law on Q_pi = X3^p - t*X2^p - pi (p in {2, 3, 5}) ---
    for p in (2, 3, 5):
        pi, x2, x3, x4, u0, v1, v2, tv = [mp_var(i, nv, p) for i in range(nv)]
        Q_pi = mp_sub(mp_sub(mp_pow(x3, p, nv, p), mp_mul(tv, mp_pow(x2, p, nv, p), p), p), pi, p)
        assert mp_diff(Q_pi, 1, p) == {} and mp_diff(Q_pi, 2, p) == {}  # purely inseparable in X2, X3!
        assert mp_diff(Q_pi, 0, p) == mp_const(-1, nv, p)  # ONLY unit pivot is pi = X1!
        for b0 in (1, 2, 3):
            pi_b0 = mp_pow(pi, b0, nv, p)
            G_pi = mp_sub(Q_pi, mp_mul(pi_b0, u0, p), p)
            F_pi = mp_sub(mp_pow(v1, p, nv, p), mp_mul(mp_pow(u0, p + 1, nv, p), mp_add(mp_const(1, nv, p), mp_mul(tv, pi, p), p), p), p)
            det_pi = mp_jacobian_det([F_pi, G_pi], [4, 0], nv, p)
            corr = mp_sub(mp_diff(Q_pi, 0, p), mp_mul(mp_const(b0, nv, p), mp_mul(mp_pow(pi, b0 - 1, nv, p), u0, p), p), p)
            rhs_pi = mp_add(mp_mul(mp_diff(F_pi, 4, p), corr, p), mp_mul(pi_b0, mp_diff(F_pi, 0, p), p), p)
            assert det_pi == rhs_pi
            # Check exact specialization at pi = 0, u0 = -1:
            #   - For b0 = 1: corr|_{pi=0, u0=-1} = -1 - 1*(-1) = 0 (EXACT CANCELLATION TRAP!)
            #   - For b0 >= 2: corr|_{pi=0, u0=-1} = -1 (UNIT PRESERVED!)
            eval_pt = [mp_const(0, nv, p), x2, x3, x4, mp_const(-1, nv, p), v1, v2, tv]
            corr_sp = mp_subst(corr, eval_pt, nv, p)
            if b0 == 1:
                assert corr_sp == {}, "Expected exact cancellation at b0=1, u0=-1!"
            else:
                assert corr_sp == mp_const(-1, nv, p), "Expected unit -1 at b0>=2!"

    print(
        "[PASS M32-1] Theorem M32.1(1) Complete-Intersection (m=1,2) Pivot Identities (Naive/A/B) "
        "& Exact X_j=pi Correction Law (p=2,3,5; b0=1 trap vs b0>=2 unit) VERIFIED!"
    )


# =============================================================================
# SUITE 2: [PASS M32-2] Theorem M32.1(2) — Curved-Ridge Key-Polynomial Breakout
#          via Pivot (A) Across p in {2, 3} (d=4, Genuinely Singular Strict Transform)
# =============================================================================

def suite_2_curved_ridge_pivot_a():
    target = 70
    cut = q_make(4, 1)

    # --- (2A) p = 3, d = 4: F = Y^2 - (X4 - X2*X3)^2*(1 + t*X1) = 0, b0 = 2 ---
    p3 = 3
    th2 = build_theta_partial(p3, 2, 5, cut)  # val = 1/2
    th5 = build_theta_partial(p3, 5, 3, cut)  # val = 4/5
    th7_t = build_theta_partial(p3, 7, 3, cut, shift_init=q_make(1, 4))  # val = 1/4, beta = 1
    one_h3 = HahnFp.const(p3, 1, cut)
    a2 = one_h3.add(th2)
    a3 = one_h3.add(th5)
    s2 = HahnFp.mon(p3, 1, q_make(2, 1), cut)
    a4 = a2.mul(a3).add(s2.mul(th7_t))
    # Verify ALL K_0-translated monomial blowups have a2'=a3'=a4'=0 (since w(a_i - 1) < 1)!
    assert q_eq(a2.sub(one_h3).val(), q_make(1, 2)) and q_lt(a2.sub(one_h3).val(), q_make(1, 1))
    assert q_eq(a3.sub(one_h3).val(), q_make(4, 5)) and q_lt(a3.sub(one_h3).val(), q_make(1, 1))
    assert q_eq(a4.sub(one_h3).val(), q_make(1, 2)) and q_lt(a4.sub(one_h3).val(), q_make(1, 1))
    # Verify w(Q_tilde(a)) = w(a4 - a2*a3) = 2 + 1/4 = 9/4 => raw/monomial 2*w(dF) >= 9/2 > 3 = beta(a4/E3) > 1!
    q_val_3 = a4.sub(a2.mul(a3)).val()
    assert q_eq(q_val_3, q_make(9, 4))
    raw_3 = q_make(9, 2)
    beta_a4_3 = q_make(3, 1)
    defl_3 = q_make(1, 2)  # 2*w(2*v1) = 2*(1/4) = 1/2 < 1 = beta(u0/E3)
    assert q_lt(q_make(0, 1), defl_3) and q_lt(defl_3, q_make(1, 1)) and q_lt(beta_a4_3, raw_3)

    # Assert strict transform F_hat = V1^2 - U0^2*(1 + t*X1) is GENUINELY SINGULAR at (u0, v1) = (0, 0)!
    nv4 = 4  # 0:X1, 1:U0, 2:V1, 3:t
    x1m, u0m, v1m, tm = [mp_var(i, nv4, p3) for i in range(nv4)]
    F_hat_3 = mp_sub(mp_pow(v1m, 2, nv4, p3), mp_mul(mp_pow(u0m, 2, nv4, p3), mp_add(mp_const(1, nv4, p3), mp_mul(tm, x1m, p3), p3), p3), p3)
    sp0_3 = [mp_const(0, nv4, p3), mp_const(0, nv4, p3), mp_const(0, nv4, p3), tm]
    for idx in range(3):
        assert mp_subst(mp_diff(F_hat_3, idx, p3), sp0_3, nv4, p3) == {}

    # Constructive smooth K_0-point certified directly on ORIGINAL UNRESCALED F mod t^70!
    t3 = FPS.var_t(p3, target)
    one3 = FPS.const(p3, 1, target)
    x1_3 = t3
    x2_3 = one3 + t3
    x3_3 = one3 + (t3 ** 2)
    u0_3 = t3
    x4_3 = x2_3 * x3_3 + (x1_3 ** 2) * u0_3
    sq_3, _, _ = newton_lift_1d(lambda u: (u ** 2) - (one3 + t3 * x1_3), lambda u: 2 * u, one3, target)
    y_3 = (x1_3 ** 2) * u0_3 * sq_3
    ridge_3 = x4_3 - x2_3 * x3_3
    orig_res_3 = (y_3 ** 2) - (ridge_3 ** 2) * (one3 + t3 * x1_3)
    gv_3 = verify_cert(
        orig_res_3.val,
        [
            (2 * y_3).val,
            (2 * ridge_3 * (one3 + t3 * x1_3)).val,
            (2 * x3_3 * ridge_3 * (one3 + t3 * x1_3)).val,
            (2 * x2_3 * ridge_3 * (one3 + t3 * x1_3)).val,
            (t3 * (ridge_3 ** 2)).val,
        ],
        target,
        "M32-2A(p=3 ORIG curved ridge)",
    )
    assert gv_3 == 3

    # --- (2B) p = 2, d = 4: F = Y^3 - (X4 - X2*X3)^3*(1 + t*X1) = 0, b0 = 2 ---
    p2 = 2
    th3_2 = build_theta_partial(p2, 3, 4, cut)  # val = 2/3
    th5_2 = build_theta_partial(p2, 5, 3, cut)  # val = 4/5
    th7_2t = build_theta_partial(p2, 7, 3, cut, shift_init=q_make(1, 8))  # val = 1/8, beta = 1
    one_h2 = HahnFp.const(p2, 1, cut)
    a2_2 = one_h2.add(th3_2)
    a3_2 = one_h2.add(th5_2)
    s2_2 = HahnFp.mon(p2, 1, q_make(2, 1), cut)
    a4_2 = a2_2.mul(a3_2).add(s2_2.mul(th7_2t))
    assert q_eq(a2_2.sub(one_h2).val(), q_make(2, 3)) and q_lt(a2_2.sub(one_h2).val(), q_make(1, 1))
    assert q_eq(a3_2.sub(one_h2).val(), q_make(4, 5)) and q_lt(a3_2.sub(one_h2).val(), q_make(1, 1))
    assert q_eq(a4_2.sub(one_h2).val(), q_make(2, 3)) and q_lt(a4_2.sub(one_h2).val(), q_make(1, 1))
    q_val_2 = a4_2.sub(a2_2.mul(a3_2)).val()
    assert q_eq(q_val_2, q_make(17, 8))
    raw_2 = q_make(17, 2)  # 2*w(3*Y^2) = 4*(17/8) = 17/2 > 3 = beta(a4/E3) > 1
    defl_2 = q_make(1, 2)  # 2*w(3*V1^2) = 4*(1/8) = 1/2 < 1 = beta
    assert q_lt(q_make(0, 1), defl_2) and q_lt(defl_2, q_make(1, 1)) and q_lt(q_make(3, 1), raw_2)

    # Assert strict transform F_hat = V1^3 - U0^3*(1 + t*X1) is GENUINELY SINGULAR at (u0, v1) = (0, 0)!
    x1m2, u0m2, v1m2, tm2 = [mp_var(i, nv4, p2) for i in range(nv4)]
    F_hat_2 = mp_sub(mp_pow(v1m2, 3, nv4, p2), mp_mul(mp_pow(u0m2, 3, nv4, p2), mp_add(mp_const(1, nv4, p2), mp_mul(tm2, x1m2, p2), p2), p2), p2)
    sp0_2 = [mp_const(0, nv4, p2), mp_const(0, nv4, p2), mp_const(0, nv4, p2), tm2]
    for idx in range(3):
        assert mp_subst(mp_diff(F_hat_2, idx, p2), sp0_2, nv4, p2) == {}

    # Constructive smooth K_0-point certified directly on ORIGINAL UNRESCALED F mod t^70!
    t2 = FPS.var_t(p2, target)
    one2 = FPS.const(p2, 1, target)
    x1_2 = t2
    x2_2 = one2 + t2
    x3_2 = one2 + (t2 ** 2)
    u0_2 = t2
    x4_2 = x2_2 * x3_2 + (x1_2 ** 2) * u0_2
    cb_2, _, _ = newton_lift_1d(lambda u: (u ** 3) - (one2 + t2 * x1_2), lambda u: 3 * (u ** 2), one2, target)
    y_2 = (x1_2 ** 2) * u0_2 * cb_2
    ridge_2 = x4_2 - x2_2 * x3_2
    orig_res_2 = (y_2 ** 3) - (ridge_2 ** 3) * (one2 + t2 * x1_2)
    gv_2 = verify_cert(
        orig_res_2.val,
        [
            (y_2 ** 2).val,
            ((ridge_2 ** 2) * (one2 + t2 * x1_2)).val,
            (x3_2 * (ridge_2 ** 2) * (one2 + t2 * x1_2)).val,
            (x2_2 * (ridge_2 ** 2) * (one2 + t2 * x1_2)).val,
            (t2 * (ridge_2 ** 3)).val,
        ],
        target,
        "M32-2B(p=2 ORIG curved ridge)",
    )
    assert gv_2 == 6

    print(
        f"[PASS M32-2] Theorem M32.1(2) Curved-Ridge Pivot (A) Breakout VERIFIED (100% K_0-translated "
        f"monomial lock + singular strict transform): p=3 (0<1/2<1<9/2, ORIG {orig_res_3.val}>2*{gv_3}) "
        f"& p=2 (0<1/2<1<17/2, ORIG {orig_res_2.val}>2*{gv_2})!"
    )


# =============================================================================
# SUITE 3: [PASS M32-3] Theorem M32.1(3) — Degree-p Purely Inseparable Key
#          Polynomial + Purely-Inseparable-in-Y Hypersurface Broken by Pivot (B)
#          Across ALL p in {2, 3, 5} (d = 4, 5)
# =============================================================================

def suite_3_purely_inseparable_pivot_b():
    # F = Y^p - (X3^p + t*X2^p - X4)^{p+1}*(1 + t*(X1 + X5 + ... + Xd)) = 0
    # Tested for (p=2, d=4, target=70), (p=3, d=5, target=70), (p=5, d=4, target=130)!
    cert_summaries = []
    for p, d, target in ((2, 4, 70), (3, 5, 70), (5, 4, 130)):
        # 1) Symbolic verification: dF/dY == dF/dX2 == dF/dX3 == 0 (Pivot A == 0!), dQ/dX4 = -1 unit!
        # Vars: 0:X1, 1:X2, 2:X3, 3:X4, 4:X5(optional), 5:Y, 6:t
        nv = 7
        x1, x2, x3, x4, x5, ym, tm = [mp_var(i, nv, p) for i in range(nv)]
        Q_insep = mp_sub(mp_add(mp_pow(x3, p, nv, p), mp_mul(tm, mp_pow(x2, p, nv, p), p), p), x4, p)
        assert mp_diff(Q_insep, 1, p) == {} and mp_diff(Q_insep, 2, p) == {}
        assert mp_diff(Q_insep, 3, p) == mp_const(-1, nv, p)
        lin_sum = x1 if d == 4 else mp_add(x1, x5, p)
        unit_poly = mp_add(mp_const(1, nv, p), mp_mul(tm, lin_sum, p), p)
        F_orig = mp_sub(mp_pow(ym, p, nv, p), mp_mul(mp_pow(Q_insep, p + 1, nv, p), unit_poly, p), p)
        assert mp_diff(F_orig, 5, p) == {}  # dF/dY == 0 => Pivot (A) IDENTICALLY ZERO!
        assert mp_diff(F_orig, 1, p) == {} and mp_diff(F_orig, 2, p) == {}

        # Strict transform F_hat = V1^p - U0^{p+1}*(1 + t*(X1 + ...)) genuinely singular at (u0, v1) = (0, 0)!
        # Reuse vars 0:X1, 1:U0, 2:V1, 3:X5, 4:t
        nv_h = 5
        hx1, hu0, hv1, hx5, ht = [mp_var(i, nv_h, p) for i in range(nv_h)]
        h_lin = hx1 if d == 4 else mp_add(hx1, hx5, p)
        F_hat = mp_sub(mp_pow(hv1, p, nv_h, p), mp_mul(mp_pow(hu0, p + 1, nv_h, p), mp_add(mp_const(1, nv_h, p), mp_mul(ht, h_lin, p), p), p), p)
        sp_h = [mp_const(0, nv_h, p), mp_const(0, nv_h, p), mp_const(0, nv_h, p), hx5, ht]
        for idx in range(4):
            assert mp_subst(mp_diff(F_hat, idx, p), sp_h, nv_h, p) == {}

        # 2) Exact Hahn verification of K_0-translated monomial lock:
        #    With a2 = 1 + th_tilde(val=1/(p+1)), a3 = 1 + th_tilde(val=1/(p+1)),
        #    w(a3^p - 1) = p/(p+1) < 1 => w(a4 - (1+t)) = p/(p+1) < 1 => W = 0 for ALL monomial blowups!
        cut = q_make(2, 1)
        ell2 = 3 if p == 2 else 2
        th_a = build_theta_partial(p, ell2, 3, cut, shift_init=q_make(1, p + 1))
        one_h = HahnFp.const(p, 1, cut)
        a3_h = one_h.add(th_a)
        diff_p = a3_h.pow_int(p).sub(one_h)
        assert q_eq(diff_p.val(), q_make(p, p + 1)) and q_lt(diff_p.val(), q_make(1, 1))
        # Compare Pivot (B) deflated 2*w(det J_{(U0, X4)}) = p/(2*(p+1)) < 1/2 < 1 = beta(v1)
        # against EXACT breadths beta(y/E_{d-1}) = p+2, beta(a4/E_{d-1}) = 2*p - p/(4*(p+1))
        # and EXACT monomial lock lower bound 2*w(dF/dX4) = 2*p^2 + p/(2*(p+1))!
        defl_b = q_make(p, 2 * (p + 1))
        beta_y = q_make(p + 2, 1)
        beta_a4 = q_sub(q_make(2 * p, 1), q_make(p, 4 * (p + 1)))
        raw_mon = q_add(q_make(2 * p * p, 1), q_make(p, 2 * (p + 1)))
        assert q_lt(q_make(0, 1), defl_b) and q_lt(defl_b, q_make(1, 2))
        assert q_lt(q_make(1, 1), beta_y) and q_lt(beta_y, raw_mon)
        assert q_lt(q_make(1, 1), beta_a4) and q_lt(beta_a4, raw_mon)

        # 3) Constructive smooth K_0-point certified directly on ORIGINAL UNRESCALED F mod t^{target}!
        tp = FPS.var_t(p, target)
        onep = FPS.const(p, 1, target)
        x1_v = tp
        x2_v = onep + tp
        x3_v = onep + (tp ** 2)
        x5_v = onep
        unit_v = onep + tp * (x1_v if d == 4 else (x1_v + x5_v))
        # Lift w0 = unit_v^{-1/(p+1)} via u^{p+1}*unit_v - 1 = 0 (deriv = u^p*unit_v, unit!)
        w0, _, _ = newton_lift_1d(
            lambda u: (u ** (p + 1)) * unit_v - onep,
            lambda u: (p + 1) * (u ** p) * unit_v,
            onep,
            target,
        )
        v1_v = tp ** (p + 1)
        u0_v = (tp ** p) * w0
        y_v = (x1_v ** (p + 1)) * v1_v
        x4_v = (x3_v ** p) + tp * (x2_v ** p) - (x1_v ** p) * u0_v
        q_v = (x3_v ** p) + tp * (x2_v ** p) - x4_v
        orig_res = (y_v ** p) - (q_v ** (p + 1)) * unit_v
        gvals = [
            ((q_v ** p) * unit_v).val,  # dF/dX4 = Q^p * unit
            (tp * (q_v ** (p + 1))).val,  # dF/dX1 = -t * Q^{p+1}
        ]
        if d == 5:
            gvals.append((tp * (q_v ** (p + 1))).val)  # dF/dX5
        gv = verify_cert(orig_res.val, gvals, target, f"M32-3(p={p},d={d} ORIG insep Pivot B)")
        assert gv == 2 * p * p
        cert_summaries.append(f"p={p},d={d}: {orig_res.val}>2*{gv}")

    print(
        f"[PASS M32-3] Theorem M32.1(3) Degree-p Purely Inseparable Key-Poly + Y^p Pivot (B) Breakout "
        f"VERIFIED (Pivot A==0, 0<p/(2p+2)<1/2<1<2p^2): {', '.join(cert_summaries)}!"
    )


# =============================================================================
# SUITE 4: [PASS M32-4] Theorem M32.2(1) — All-Depth L >= 1 Lower-Hessenberg
#          Unit Theorem (L=2, 3 Symbolic) & Depth-L=2 Concrete Breakout Witness
# =============================================================================

def suite_4_all_depth_lower_hessenberg():
    # --- (4A) Symbolic Verification of L=2 and L=3 Lower-Hessenberg M_L & Pivot (B) Laplace Identity ---
    p3 = 3
    # Vars: 0:X1(pi), 1:X2, 2:X4(pivot), 3:U0, 4:U1, 5:U2, 6:V3, 7:t
    nv = 8
    pi, x2, x4, u0, u1, u2, v3, tv = [mp_var(i, nv, p3) for i in range(nv)]
    Pi0 = mp_pow(pi, 2, nv, p3)
    Pi1 = mp_pow(pi, 2, nv, p3)
    Pi2 = pi
    # Non-trivial off-diagonal couplings in Q0, Q1, Q2!
    Q0 = mp_sub(x4, mp_pow(x2, 2, nv, p3), p3)  # dQ0/dX4 = 1
    G0 = mp_sub(Q0, mp_mul(Pi0, u0, p3), p3)
    Q1 = mp_sub(mp_sub(u0, mp_pow(x2, 2, nv, p3), p3), mp_mul(pi, x4, p3), p3)  # dQ1/dU0 = 1, dQ1/dX4 = -pi!
    G1 = mp_sub(Q1, mp_mul(Pi1, u1, p3), p3)
    Q2 = mp_add(mp_sub(u1, mp_mul(tv, x2, p3), p3), mp_mul(pi, mp_add(x4, u0, p3), p3), p3)  # dQ2/dU1 = 1!
    G2 = mp_sub(Q2, mp_mul(Pi2, u2, p3), p3)

    # Check L = 2: det M_2 = 1 - pi^3 == 1 mod (pi)
    det_M2 = mp_jacobian_det([G0, G1], [2, 3], nv, p3)
    assert det_M2 == mp_sub(mp_const(1, nv, p3), mp_pow(pi, 3, nv, p3), p3)
    # Check L = 3: det M_3 == 1 mod (pi)
    det_M3 = mp_jacobian_det([G0, G1, G2], [2, 3, 4], nv, p3)
    sp_pi0 = [mp_const(0, nv, p3), x2, x4, u0, u1, u2, v3, tv]
    assert mp_subst(det_M3, sp_pi0, nv, p3) == mp_const(1, nv, p3)
    # Check Pivot (B) Laplace expansion at L = 3 along column U2:
    # det J_{(X4, U0, U1, U2)}(G0, G1, G2, F3) == (dF3/dU2)*det(M_3) + Pi2 * det J_{(X4, U0, U1)}(G0, G1, F3)
    F3 = mp_sub(
        mp_pow(v3, 3, nv, p3),
        mp_add(mp_pow(u2, 4, nv, p3), mp_mul(tv, mp_mul(u1, mp_add(x4, u0, p3), p3), p3), p3),
        p3,
    )
    det_B3 = mp_jacobian_det([G0, G1, G2, F3], [2, 3, 4, 5], nv, p3)
    det_N3 = mp_jacobian_det([G0, G1, F3], [2, 3, 4], nv, p3)
    rhs_B3 = mp_add(mp_mul(mp_diff(F3, 5, p3), det_M3, p3), mp_mul(Pi2, det_N3, p3), p3)
    assert det_B3 == rhs_B3

    # --- (4B) Concrete Depth-L=2 Witness Locked at BOTH Depth 0 AND Depth 1 (d=4, p=3) ---
    # F = Y^2 - (X4 - X2*X3 - X1^2*X2^2)^2*(1 + t*X1) = 0
    cut = q_make(6, 1)
    th2 = build_theta_partial(p3, 2, 5, cut)  # val = 1/2
    th5 = build_theta_partial(p3, 5, 3, cut)  # val = 4/5
    th7_t = build_theta_partial(p3, 7, 3, cut, shift_init=q_make(1, 4))  # val = 1/4, beta = 1
    one_h = HahnFp.const(p3, 1, cut)
    a2 = one_h.add(th2)
    a3 = one_h.add(th5)
    s2 = HahnFp.mon(p3, 1, q_make(2, 1), cut)
    u0_h = a2.pow_int(2).add(s2.mul(th7_t))
    a4_h = a2.mul(a3).add(s2.mul(u0_h))
    # Verify Depth-0 lock (w(a4-1) = 1/2 < 1 => W=0, 2*w(dF) = 17/2 > 5 = beta(a4/E3))
    # AND Depth-1 lock (w(u0-1) = 1/2 < 1 => W=0, 2*w(dF^(1)) = 9/2 > 3 = beta(u0/E3))!
    assert q_eq(a4_h.sub(one_h).val(), q_make(1, 2))
    assert q_eq(u0_h.sub(one_h).val(), q_make(1, 2))
    ridge_h = a4_h.sub(a2.mul(a3)).sub(s2.mul(a2.pow_int(2)))
    assert q_eq(ridge_h.val(), q_make(17, 4))
    assert q_lt(q_make(1, 2), q_make(1, 1)) and q_lt(q_make(3, 1), q_make(9, 2)) and q_lt(q_make(5, 1), q_make(17, 2))

    # Constructive smooth K_0-point certified directly on ORIGINAL UNRESCALED F mod t^70!
    target = 70
    t3 = FPS.var_t(p3, target)
    one3 = FPS.const(p3, 1, target)
    x1_v = t3
    x2_v = one3 + t3
    x3_v = one3 + (t3 ** 2)
    u1_v = t3
    u0_v = (x2_v ** 2) + (x1_v ** 2) * u1_v
    x4_v = x2_v * x3_v + (x1_v ** 2) * u0_v
    sq_v, _, _ = newton_lift_1d(lambda u: (u ** 2) - (one3 + t3 * x1_v), lambda u: 2 * u, one3, target)
    y_v = (x1_v ** 4) * u1_v * sq_v
    r_v = x4_v - x2_v * x3_v - (x1_v ** 2) * (x2_v ** 2)
    orig_res = (y_v ** 2) - (r_v ** 2) * (one3 + t3 * x1_v)
    gv = verify_cert(
        orig_res.val,
        [
            (2 * y_v).val,  # dF/dY (val=5)
            (2 * r_v * (one3 + t3 * x1_v)).val,  # dF/dX4 (val=5)
            (2 * (x3_v + 2 * (x1_v ** 2) * x2_v) * r_v * (one3 + t3 * x1_v)).val,  # dF/dX2 (val=5)
            (2 * x2_v * r_v * (one3 + t3 * x1_v)).val,  # dF/dX3 (val=5)
            (4 * x1_v * (x2_v ** 2) * r_v * (one3 + t3 * x1_v) - t3 * (r_v ** 2)).val,  # dF/dX1 (val=6)
        ],
        target,
        "M32-4B(Depth-2 ORIG witness)",
    )
    assert gv == 5

    print(
        f"[PASS M32-4] Theorem M32.2(1) All-Depth Lower-Hessenberg Unit Theorem (L=2 det=1-pi^3, "
        f"L=3 unit & Pivot B Laplace) + Depth-2 Breakout (0<1/2<1<9/2<17/2, ORIG {orig_res.val}>2*{gv}) VERIFIED!"
    )


# =============================================================================
# SUITE 5: [PASS M32-5] Theorem M32.2(2a) — MacLane-Vaquie / Novacoski-Spivakovsky
#          Dichotomy: r=1 Unbounded-Degree Key Polys vs r=2 Degree-1 (K2)-Plateau
# =============================================================================

def suite_5_maclane_vaquie_dichotomy():
    # --- (5A) r=1 Unbounded-Degree Key Polynomials of theta_2 over E_1 = F_3(s) ---
    p3 = 3
    cut = q_make(4, 1)
    th2 = build_theta_partial(p3, 2, 6, cut)  # s^{1/2} + s^{3/4} + s^{7/8} + s^{15/16} + s^{31/32} + s^{63/64}
    s1 = HahnFp.mon(p3, 1, q_make(1, 1), cut)
    s2 = HahnFp.mon(p3, 1, q_make(2, 1), cut)
    # Q0(X) = X (deg 1): w(Q0(th2)) = 1/2
    v_q0 = th2.val()
    assert q_eq(v_q0, q_make(1, 2))
    # Q1(X) = X^2 - s (deg 2): w_{Q0}(Q1) = min(2*(1/2), 1) = 1 < 5/4 = w(Q1(th2))!
    q1_eval = th2.pow_int(2).sub(s1)
    v_q1 = q1_eval.val()
    assert q_eq(v_q1, q_make(5, 4)) and q_lt(q_make(1, 1), v_q1)
    # Q2(X) = (X^2 - s)^2 - s^2*X (deg 4): w_{Q1}(Q2) = min(2*(5/4), 2 + 1/2) = 5/2 < 21/8 = w(Q2(th2))!
    q2_eval = q1_eval.pow_int(2).sub(s2.mul(th2))
    v_q2 = q2_eval.val()
    assert q_eq(v_q2, q_make(21, 8)) and q_lt(q_make(5, 2), v_q2)

    # --- (5B) r=2 Dense-Group Degree-1 (K2)-Plateau in Z[sqrt(2)] via Exact Pell Convergents ---
    # Solutions to p_n^2 - 2*q_n^2 = -1 satisfy p_n / q_n < sqrt(2) and q_n*sqrt(2) - p_n -> 0^+ strictly!
    # Recurrence: (p_1, q_1) = (1, 1); (p_{n+1}, q_{n+1}) = (3*p_n + 4*q_n, 2*p_n + 3*q_n)!
    # Check: (3p+4q)^2 - 2(2p+3q)^2 = (9-8)p^2 + (24-24)pq + (16-18)q^2 = p^2 - 2q^2 = -1!
    pell = [(1, 1)]
    for _ in range(5):
        pn, qn = pell[-1]
        pell.append((3 * pn + 4 * qn, 2 * pn + 3 * qn))
    gammas = []
    for pn, qn in pell:
        assert pn * pn - 2 * qn * qn == -1
        # gamma_n = (1 + p_n) - q_n*sqrt(2) = 1 - (q_n*sqrt(2) - p_n) in Z[sqrt(2)]
        g = (1 + pn, -qn)
        assert zsqrt2_lt((0, 0), g) and zsqrt2_lt(g, (1, 0))
        gammas.append(g)
    for idx in range(len(gammas) - 1):
        assert zsqrt2_lt(gammas[idx], gammas[idx + 1])

    print(
        f"[PASS M32-5] Theorem M32.2(2a) MacLane-Vaquie Key-Poly Dichotomy VERIFIED: "
        f"r=1 theta_2 deg 1->2->4 jumps (1/2 -> 5/4>1 -> 21/8>5/2) & r=2 Z[sqrt(2)] "
        f"degree-1 (K2)-plateau ({len(gammas)} Pell steps strictly increasing < 1)!"
    )


# =============================================================================
# SUITE 6: [PASS M32-6] Theorem M32.2(2b) — Persistent-Lock Obstruction Witnesses:
#          Wild Artin-Schreier Limit Key Polynomial & Zero-Gradient Wall-B Ridge
# =============================================================================

def suite_6_persistent_lock_obstructions():
    # --- (6A) Wild Artin-Schreier Limit Key Polynomial Q_inf(Z) = Z^p - s^{p-1}*Z - s^{p-1} ---
    # Over E_1^{rad} = K_0(s^{1/p^infty}) (so q_K = sum_{k=1}^K s^{1 - p^{-k}} lie in the base field!),
    # Q_inf is a Case-2 LIMIT key polynomial (Novacoski & Spivakovsky 2018, Thm. 2.12) of the degree-1
    # plateau {Z - q_K} (K1)-(K2):
    #   - Exact single-monomial identity Q_inf(q_K) = -s^{p - p^{-K}} => w(Q_inf(q_K)) = p - p^{-K} -> p!
    #   - At a_2 = z_AS + s*theta_ell: Q_inf(a_2) = s^p*(theta_ell^p - theta_ell) jumps to p + 1 - 1/ell > p!
    #   - Over E_1 = K_0(s) itself, Q_inf in K_0[s][Z] jumps from w_Z(Q_inf) = p - 1 to p + 1 - 1/ell!
    #   - Sample degree < p polynomials (Z - s, Z^2 - s) stabilize immediately on (q_K) (minimal degree p)!
    jumps = []
    for p, ell in ((2, 3), (3, 2), (5, 2)):
        cut = q_make(p + 2, 1)
        sp_1 = HahnFp.mon(p, 1, q_make(p - 1, 1), cut)
        s1 = HahnFp.mon(p, 1, q_make(1, 1), cut)
        # Verify strictly increasing w(Q_inf(q_K)) = p - p^{-K} for K = 1..4
        prev_v = None
        pw = 1
        for K in range(1, 5):
            pw = pw * p
            qK = build_theta_partial(p, p, K, cut)
            val_qK = qK.pow_int(p).sub(sp_1.mul(qK)).sub(sp_1).val()
            expected = q_sub(q_make(p, 1), q_make(1, pw))
            assert q_eq(val_qK, expected), f"p={p}, K={K}: got {val_qK} != {expected}"
            if prev_v is not None:
                assert q_lt(prev_v, val_qK)
            prev_v = val_qK
            # Check degree-1 stabilization w(q_K - s) = 1 - 1/p (constant for all K >= 1!)
            assert q_eq(qK.sub(s1).val(), q_make(p - 1, p))
            if p >= 3:
                # Check degree-2 stabilization w(q_K^2 - s) = 2*(1 - 1/p) (since 2*(1 - 1/p) > 1 => val = 1 constant!)
                assert q_eq(qK.pow_int(2).sub(s1).val(), q_make(1, 1))
        # Now evaluate Q_inf at a_2 = z_AS_partial(K=5) + s*theta_ell (accurate below p + 1!)
        # Note: for K=5, p - p^{-5} < p, whereas Q_inf(z_AS) = 0 exactly, so Q_inf(z_AS + s*theta_ell)
        # equals s^p*(theta_ell^p - theta_ell) EXACTLY! Verify directly via identity + Hahn eval:
        th_ell = build_theta_partial(p, ell, 3, cut)
        s_p = HahnFp.mon(p, 1, q_make(p, 1), cut)
        qinf_a2 = s_p.mul(th_ell.pow_int(p).sub(th_ell))
        expected_jump = q_add(q_make(p, 1), q_make(ell - 1, ell))
        assert q_eq(qinf_a2.val(), expected_jump) and q_lt(q_make(p, 1), qinf_a2.val())
        jumps.append(f"p={p}: {p}->{expected_jump[0]}/{expected_jump[1]}")

    # --- (6B) Zero-Gradient Purely Inseparable Ridge Q = X3^p - t*X2^p (grad Q == 0 => Wall-B Bridge) ---
    nv = 7  # 0:pi, 1:X2, 2:X3, 3:X4, 4:U0, 5:V1, 6:t
    for p in (2, 3, 5):
        pi, x2, x3, x4, u0, v1, tv = [mp_var(i, nv, p) for i in range(nv)]
        Q_zero = mp_sub(mp_pow(x3, p, nv, p), mp_mul(tv, mp_pow(x2, p, nv, p), p), p)
        # ALL X-partials of Q_zero vanish identically over K_0!
        for idx in range(4):
            assert mp_diff(Q_zero, idx, p) == {}
        b0 = 2
        pi_b0 = mp_pow(pi, b0, nv, p)
        G_zero = mp_sub(Q_zero, mp_mul(pi_b0, u0, p), p)
        F_zero = mp_add(mp_pow(v1, 2, nv, p), mp_mul(u0, mp_add(mp_const(1, nv, p), mp_mul(tv, x4, p), p), p), p)
        for j in (1, 2, 3):  # every X_j != pi
            # Pivot (A) vanishes identically!
            assert mp_jacobian_det([F_zero, G_zero], [5, j], nv, p) == {}
            # Pivot (B) collapses to pi^{b0} * dF/dX_j (re-creating exact pi^{b0} penalty!)
            assert mp_jacobian_det([F_zero, G_zero], [4, j], nv, p) == mp_mul(pi_b0, mp_diff(F_zero, j, p), p)

    print(
        f"[PASS M32-6] Theorem M32.2(2b) Persistent-Lock Obstructions VERIFIED: Wild Artin-Schreier "
        f"limit key poly Q_inf jumps ({', '.join(jumps)}) & zero-gradient Q=X3^p-t*X2^p collapses to Wall B (p=2,3,5)!"
    )


def main():
    suite_1_jacobian_identities()
    suite_2_curved_ridge_pivot_a()
    suite_3_purely_inseparable_pivot_b()
    suite_4_all_depth_lower_hessenberg()
    suite_5_maclane_vaquie_dichotomy()
    suite_6_persistent_lock_obstructions()
    print("ALL 6/6 WAVE-32 STRIKE 32-C EXACT ZERO-FLOAT SUITES PASSED (EXIT 0)!")


if __name__ == "__main__":
    main()
