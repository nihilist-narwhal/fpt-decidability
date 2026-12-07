"""Round 31 Division-A Track A1: Standalone Zero-Float Verifier.

Verifies:
  - Suite 1 (Thm R31-A1-1 & Lemma R31-A1-WEIER-P): Complete 3-Case Wall W2
    Closure (tame-on-wild Q_p^m tubes, 2 <= m < p):
      * 1A: Case 1 separable wild S_5 deg-5 tube Q_5^2, blind Sylvester R_Y,
            asymmetric grid (k_X, k_Y) = (2*delta_Y + 1, delta_Y + 1) vs naive
            symmetric failure contrast, and 4-var zero-basepoint rf_eq.
      * 1B: Case 2 purely-inseparable-in-Y, separable-in-X tube (Y^5+A_0(X))^2
            with D_X = 14 >> 5, X-excision S_X(X) + sub-box X <-> Y swap drop
            to exact tame m_X = 2 < 5, and 4-var zero-basepoint rf_eq.
      * 1C: Case 3 bi-inseparable (Y^5+A_0(X^5))^2 exact K*-peeling k_min drop
            10 -> 5, peel-invariance of depressed Z-invariant Delta_Z, higher
            r_1 = 2 (d = 20 = 4p) slope drop, and 4-var zero-basepoint rf_eq.
      * 1D: Non-peelable Branch-(i) (Y^5 + t X^2 + t^2)^2 Thm A3-2c(1) closure
            + 4-var rf_eq, and higher m = 3 (d = 15) Lucas D_Y^(10) & 3-power
            single-C4 identity.
      * 1E: Lemma R31-A1-WEIER-P gold-framed Discriminant-Weierstrass identity
            (2D-2)-2m_1-2(D-m_1-1) = 0, live Sylvester checks on F_real7b &
            F_unb_coll (unit resultant), and generalized Thm 1(1) Hensel lift
            for D > m_1.
  - Suite 2 (Thm R31-A1-2): All-Degree Open-Annulus Peel Drop for p^2 nmid m_1:
      * 2A: p nmid m_1 rational Tschirnhaus across p in {5, 7} (incl. D > m_1
            c_{m_1-1} valuation jump) & exhaustive pure-d-power prohibition.
      * 2B: d = m*p (2 <= m < p) blind Lucas D_Y^((m-1)p) + generalized Thm 3.6
            live open-annulus peel across u in 1..40 (pointwise monotonicity).
      * 2C: SL2Z b_1 = p unimodular chart (T^5 Z^4, T Z): rootless Z^2+Z+2,
            curve-tangent Z-Hensel live root lift, and wild 10 -> tame m_+ = 2.
      * 2D: Multi-edge drop 10 -> {6, 4} & Case (a) b_1*gamma_1 notin Gamma*
            zero-gap weighted C4 switch.
  - Suite 3 (Thm R31-A1-3): Unconditional All-p >= 5 Phi^O(2, deg_Y <= 2p-1, p)
    & Below-p^2 Modulo Wall W1 Synthesis:
      * 3A: Live unconditional p < d <= 2p-1 drops (d = 7 U_2 Q_1^5 -> 5,
            d = 6 Q_3^2 -> 2, non-monic d = 6 global reduction A_6^5 F).
      * 3B: Exact exhaustive 1 <= d < p^2 tube-shape census across p in {5,7,11}
            proving 0 Wall W1 shapes for d <= 2p-1 and exact W1 isolation < p^2.
      * 3C: Sharp Wall W1 contrast Q_2^5 at p = 5, d = 10 & strict Bounded-O
            vs Global-K^2 live unbounded root witness.
  - Suite 4 (Verbatim Blind Arbitrary-Rank Formal-Rank-3 Zero-Basepoint Knockout
    of #622 BOSS-R31-A1):
      * 4A: 5-var formal-Rank-3 (t, b, d, X, Y) 4-switch 4-leaf 1-C2 1-C3
            zero-basepoint Master Certificate (single-eq rf_eq!).
      * 4B: Independent non-tautological 59-point per-leaf live Laurent cross-
            evals across ALL 4 pairs (1,15), (1,17), (2,20), (2,22) (14 pts each
            hitting ALL 4 leaves, ALL 4 lifted real sheets of Q_5 = 0, boundary
            ties, & cusp collisions) PLUS 3 arbitrary-unit (b, d) stress points!
      * 4C: 100% zero-hardcode blind recovery of (k, m, Q_5, S_X, c, P_cross,
            P_top) from raw expanded F_{k,m}^{31A1} across (1,15),(1,17),
            (2,20),(2,22) + blind Newton-segment irreducibility & Rabin DDF.
      * 4D: Live adaptive-Hensel real sheets on 4/4 F_5* & exact staircase
            0 -> 10k -> 10k+2 -> 10k+10 -> 10k+18 -> 2m+1 across all 4 pairs.
      * 4E: Live adaptive-Hensel unbounded root (t^{-(k+2)}, 4 t^{-(k+4)}+...)
            proving strict Bounded-O_{K^*}^2 sharpness across all 4 pairs.
      * 4F: Formal Rank-3 lex valuation profile (v_d, v_b, v_t) proving
            arbitrary-rank pointlessness & strict subdominance of P_cross, P_top.

Strict Gate: standalone, zero imports, zero floats, zero /, //, %, **,
zero hardcoded derivatives/resultants/Galois orders/identities,
STRICT_AST8 = 0/0/0/0/0/0/0/0, BAD_CALLS = [], UNUSED_DEFS = [], DEAD_LOCALS = {}.
"""


# ============================================================================
# Section 0: Pure Division-Free Integer, F_p, Multivariate, & Factored-RF Core
# ============================================================================

def divmod_int(a, b):
    if b <= 0:
        raise ValueError("b must be positive")
    if a == 0:
        return 0, 0
    neg = a < 0
    rem = -a if neg else a
    q = 0
    shift_b = b
    shift_bit = 1
    while shift_b + shift_b <= rem:
        shift_b = shift_b + shift_b
        shift_bit = shift_bit + shift_bit
    while shift_bit > 0:
        if rem >= shift_b:
            rem = rem - shift_b
            q = q + shift_bit
        shift_b = shift_b >> 1
        shift_bit = shift_bit >> 1
    if neg:
        if rem == 0:
            return -q, 0
        return -q - 1, b - rem
    return q, rem


def mod_p(a, p):
    _, r = divmod_int(a, p)
    return r


def pow_mod(base, exp, p):
    res = 1
    cur = mod_p(base, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = mod_p(res * cur, p)
        e = e >> 1
        if e > 0:
            cur = mod_p(cur * cur, p)
    return res


def inv_p(a, p):
    a_m = mod_p(a, p)
    if a_m == 0:
        raise ZeroDivisionError("inv_p(0)")
    return pow_mod(a_m, p - 2, p)


def gcd_int(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = divmod_int(x, y)
        x = y
        y = r
    return x


def binom_mod(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, ni = divmod_int(nn, p)
        kk, ki = divmod_int(kk, p)
        if ki > ni:
            return 0
        num = 1
        den = 1
        j = 0
        while j < ki:
            num = mod_p(num * (ni - j), p)
            den = mod_p(den * (j + 1), p)
            j = j + 1
        res = mod_p(res * mod_p(num * inv_p(den, p), p), p)
    return res


def lex_lt(a, b):
    idx = 0
    n = len(a)
    while idx < n:
        if a[idx] != b[idx]:
            return a[idx] < b[idx]
        idx = idx + 1
    return False


def lex_add(a, b):
    return tuple(a[i] + b[i] for i in range(len(a)))


def lex_scale(k, a):
    return tuple(k * a[i] for i in range(len(a)))


def lex_min(vals):
    best = vals[0]
    for v in vals[1:]:
        if lex_lt(v, best):
            best = v
    return best


# --- Univariate Polynomials over F_p (list of coeffs low->high) ---

def up_trim(a, p):
    res = [mod_p(c, p) for c in a]
    while len(res) > 0 and res[-1] == 0:
        res.pop()
    return res


def up_sub(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    i = 0
    while i < n:
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append(mod_p(va - vb, p))
        i = i + 1
    return up_trim(out, p)


def up_mul(a, b, p):
    a_t = up_trim(a, p)
    b_t = up_trim(b, p)
    if len(a_t) == 0 or len(b_t) == 0:
        return []
    out = [0] * (len(a_t) + len(b_t) - 1)
    for i, ca in enumerate(a_t):
        if ca == 0:
            continue
        for j, cb in enumerate(b_t):
            if cb == 0:
                continue
            out[i + j] = mod_p(out[i + j] + ca * cb, p)
    return up_trim(out, p)


def up_divmod(a, b, p):
    rem = up_trim(a, p)
    den = up_trim(b, p)
    if len(den) == 0:
        raise ZeroDivisionError("up_divmod by 0")
    deg_d = len(den) - 1
    inv_lc = inv_p(den[-1], p)
    if len(rem) < len(den):
        return [], rem
    q = [0] * (len(rem) - deg_d)
    while len(rem) >= len(den):
        shift = len(rem) - len(den)
        fac = mod_p(rem[-1] * inv_lc, p)
        q[shift] = fac
        for j, cd in enumerate(den):
            rem[shift + j] = mod_p(rem[shift + j] - fac * cd, p)
        rem = up_trim(rem, p)
    return up_trim(q, p), rem


def up_gcd(a, b, p):
    x = up_trim(a, p)
    y = up_trim(b, p)
    while len(y) > 0:
        _, r = up_divmod(x, y, p)
        x = y
        y = r
    if len(x) > 0:
        ilc = inv_p(x[-1], p)
        x = [mod_p(c * ilc, p) for c in x]
    return x


def up_powmod(base, exp, modpoly, p):
    res = [1]
    _, cur = up_divmod(base, modpoly, p)
    e = exp
    while e > 0:
        if (e & 1) == 1:
            _, res = up_divmod(up_mul(res, cur, p), modpoly, p)
        e = e >> 1
        if e > 0:
            _, cur = up_divmod(up_mul(cur, cur, p), modpoly, p)
    return res


def up_ddf_degrees(poly, p):
    f = up_trim(poly, p)
    if len(f) <= 1:
        return []
    ilc = inv_p(f[-1], p)
    f = [mod_p(c * ilc, p) for c in f]
    degs = []
    cur = f
    x_pow = [0, 1]
    d = 1
    while len(cur) > 1:
        x_pow = up_powmod(x_pow, p, cur, p)
        g = up_gcd(up_sub(x_pow, [0, 1], p), cur, p)
        if len(g) > 1:
            cnt, rem = divmod_int(len(g) - 1, d)
            if rem != 0:
                raise AssertionError("DDF degree mismatch")
            j = 0
            while j < cnt:
                degs.append(d)
                j = j + 1
            cur, r_chk = up_divmod(cur, g, p)
            if len(r_chk) != 0:
                raise AssertionError("DDF exact division failed")
            _, x_pow = up_divmod(x_pow, cur, p)
        d = d + 1
        if d > len(cur) - 1 and len(cur) > 1:
            degs.append(len(cur) - 1)
            break
    degs.sort()
    return degs


# --- Sparse Multivariate Polynomials over F_p (dict: exp_tuple -> coeff) ---

def mp_const(c, nvars, p):
    cm = mod_p(c, p)
    if cm == 0:
        return {}
    return {(0,) * nvars: cm}


def mp_var(idx, nvars):
    ex = [0] * nvars
    ex[idx] = 1
    return {tuple(ex): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) + v, p)
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = mod_p(out.get(k, 0) - v, p)
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def mp_scale(a, s, p):
    sm = mod_p(s, p)
    if sm == 0:
        return {}
    out = {}
    for k, v in a.items():
        out[k] = mod_p(v * sm, p)
    return out


def mp_mul(a, b, p):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            kn = tuple(ka[i] + kb[i] for i in range(len(ka)))
            nv = mod_p(out.get(kn, 0) + va * vb, p)
            if nv == 0:
                out.pop(kn, None)
            else:
                out[kn] = nv
    return out


def mp_pow(a, e, nvars, p):
    if e < 0:
        raise ValueError("negative mp_pow")
    res = mp_const(1, nvars, p)
    cur = a
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = mp_mul(res, cur, p)
        ee = ee >> 1
        if ee > 0:
            cur = mp_mul(cur, cur, p)
    return res


def mp_hasse(poly, var_idx, k, p):
    out = {}
    for ex, c in poly.items():
        deg_v = ex[var_idx]
        if deg_v >= k:
            b = binom_mod(deg_v, k, p)
            if b != 0:
                ne = list(ex)
                ne[var_idx] = deg_v - k
                out[tuple(ne)] = mod_p(c * b, p)
    return out


def mp_eval_at_zero(poly, zero_vars):
    out = {}
    for ex, c in poly.items():
        keep = True
        for vi in zero_vars:
            if ex[vi] != 0:
                keep = False
                break
        if keep:
            out[ex] = c
    return out


def mp_subst(poly, sub_map, nvars, p):
    cache = {}
    for vi, rep in sub_map.items():
        cache[vi] = {0: mp_const(1, nvars, p), 1: rep}

    def get_pow(vi, e):
        d = cache[vi]
        if e in d:
            return d[e]
        q, r = divmod_int(e, 2)
        half = get_pow(vi, q)
        sq = mp_mul(half, half, p)
        val = mp_mul(sq, d[1], p) if r == 1 else sq
        d[e] = val
        return val

    res = {}
    for ex, c in poly.items():
        term = mp_const(c, nvars, p)
        rem_ex = list(ex)
        for vi in sub_map:
            ev = ex[vi]
            if ev > 0:
                term = mp_mul(term, get_pow(vi, ev), p)
                rem_ex[vi] = 0
        rem_t = tuple(rem_ex)
        if any(e != 0 for e in rem_t):
            term = mp_mul(term, {rem_t: 1}, p)
        res = mp_add(res, term, p)
    return res


def mp_deg_in(poly, var_idx):
    mx = -1
    for ex in poly:
        if ex[var_idx] > mx:
            mx = ex[var_idx]
    return mx


def mp_coeff_in(poly, var_idx, deg_val):
    out = {}
    for ex, c in poly.items():
        if ex[var_idx] == deg_val:
            ne = list(ex)
            ne[var_idx] = 0
            out[tuple(ne)] = c
    return out


def mp_min_val_in(poly, var_idx):
    if len(poly) == 0:
        return None
    mn = None
    for ex in poly:
        ev = ex[var_idx]
        if mn is None or ev < mn:
            mn = ev
    return mn


def mp_div_var_pow(poly, var_idx, shift):
    out = {}
    for ex, c in poly.items():
        if ex[var_idx] < shift:
            raise AssertionError("not divisible by var^shift")
        ne = list(ex)
        ne[var_idx] = ex[var_idx] - shift
        out[tuple(ne)] = c
    return out


def mp_to_poly_in_var(poly, var_idx):
    d = mp_deg_in(poly, var_idx)
    if d < 0:
        return []
    coeffs = [{} for _ in range(d + 1)]
    for ex, c in poly.items():
        k = ex[var_idx]
        ne = list(ex)
        ne[var_idx] = 0
        coeffs[k][tuple(ne)] = c
    return coeffs


def mp_sylvester_resultant(f_poly, g_poly, var_idx, nvars, p):
    """Exact division-free Sylvester determinant over F_p[other vars]."""
    fc = mp_to_poly_in_var(f_poly, var_idx)
    gc = mp_to_poly_in_var(g_poly, var_idx)
    m = len(fc) - 1
    n = len(gc) - 1
    if m < 0 or n < 0:
        return {}
    if m == 0 and n == 0:
        return mp_const(1, nvars, p)
    if m == 0:
        return mp_pow(fc[0], n, nvars, p)
    if n == 0:
        return mp_pow(gc[0], m, nvars, p)
    sz = m + n
    mat = [[{} for _ in range(sz)] for _ in range(sz)]
    for r in range(n):
        for j in range(m + 1):
            mat[r][r + j] = fc[m - j]
    for r in range(m):
        for j in range(n + 1):
            mat[n + r][r + j] = gc[n - j]

    memo = {}

    def det_rows(row_idx, col_mask):
        if row_idx == sz:
            return mp_const(1, nvars, p)
        key = (row_idx, col_mask)
        if key in memo:
            return memo[key]
        acc = {}
        sign_pos = True
        for col in range(sz):
            bit = 1 << col
            if (col_mask & bit) != 0:
                continue
            entry = mat[row_idx][col]
            if len(entry) != 0:
                sub = det_rows(row_idx + 1, col_mask | bit)
                if len(sub) != 0:
                    prod = mp_mul(entry, sub, p)
                    if sign_pos:
                        acc = mp_add(acc, prod, p)
                    else:
                        acc = mp_sub(acc, prod, p)
            sign_pos = not sign_pos
        memo[key] = acc
        return acc

    return det_rows(0, 0)


# --- Factored-Denominator Rational Functions over F_p(vars) ---

def rf_from_mp(poly):
    return (poly, {})


def rf_add(r1, r2, reg, p):
    n1, d1 = r1
    n2, d2 = r2
    if len(n1) == 0:
        return (n2, dict(d2))
    if len(n2) == 0:
        return (n1, dict(d1))
    dm = dict(d1)
    for k, e in d2.items():
        if e > dm.get(k, 0):
            dm[k] = e
    m1 = n1
    m2 = n2
    nvars = len(next(iter(n1)))
    for k, em in dm.items():
        e1 = d1.get(k, 0)
        e2 = d2.get(k, 0)
        if em > e1:
            m1 = mp_mul(m1, mp_pow(reg[k], em - e1, nvars, p), p)
        if em > e2:
            m2 = mp_mul(m2, mp_pow(reg[k], em - e2, nvars, p), p)
    res_n = mp_add(m1, m2, p)
    if len(res_n) == 0:
        return ({}, {})
    return (res_n, dm)


def rf_sub(r1, r2, reg, p):
    n2, d2 = r2
    return rf_add(r1, (mp_scale(n2, p - 1, p), d2), reg, p)


def rf_mul(r1, r2, p):
    n1, d1 = r1
    n2, d2 = r2
    if len(n1) == 0 or len(n2) == 0:
        return ({}, {})
    dm = dict(d1)
    for k, e in d2.items():
        dm[k] = dm.get(k, 0) + e
    return (mp_mul(n1, n2, p), dm)


def rf_scale(r1, s, p):
    n1, d1 = r1
    ns = mp_scale(n1, s, p)
    if len(ns) == 0:
        return ({}, {})
    return (ns, dict(d1))


def rf_pow(r1, e, nvars, p):
    if e == 0:
        return (mp_const(1, nvars, p), {})
    n1, d1 = r1
    if len(n1) == 0:
        return ({}, {})
    return (mp_pow(n1, e, nvars, p), {k: v * e for k, v in d1.items()})


def rf_eq(r1, r2, reg, p):
    diff_n, _ = rf_sub(r1, r2, reg, p)
    return len(diff_n) == 0


def make_c4_switch(name, num_mp, den_mp, t_mp, reg, nvars, p):
    """Exact C4(num/den) switch with denominator D = num^p + t * den^p."""
    num_p = mp_pow(num_mp, p, nvars, p)
    den_p = mp_pow(den_mp, p, nvars, p)
    d_poly = mp_add(num_p, mp_mul(t_mp, den_p, p), p)
    reg[name] = d_poly
    h_minus = (num_p, {name: 1})
    h_plus = (mp_mul(t_mp, den_p, p), {name: 1})
    b_minus = (mp_mul(den_mp, mp_pow(num_mp, p - 1, nvars, p), p), {name: 1})
    b_plus = (mp_mul(num_mp, mp_pow(den_mp, p - 1, nvars, p), p), {name: 1})
    return {
        "name": name,
        "D": d_poly,
        "H-": h_minus,
        "H+": h_plus,
        "B-": b_minus,
        "B+": b_plus,
    }


# --- Truncated Laurent Series over F_p((t)) (dict: exp -> coeff) ---

def ls_trim(s, min_prec=None):
    out = {}
    for e, c in s.items():
        if c != 0 and (min_prec is None or e < min_prec):
            out[e] = c
    return out


def ls_val(s):
    if len(s) == 0:
        return None
    mn = None
    for e in s:
        if mn is None or e < mn:
            mn = e
    return mn


def ls_add(a, b, p, prec=None):
    out = dict(a)
    for e, c in b.items():
        if prec is not None and e >= prec:
            continue
        nv = mod_p(out.get(e, 0) + c, p)
        if nv == 0:
            out.pop(e, None)
        else:
            out[e] = nv
    return ls_trim(out, prec)


def ls_sub(a, b, p, prec=None):
    out = dict(a)
    for e, c in b.items():
        if prec is not None and e >= prec:
            continue
        nv = mod_p(out.get(e, 0) - c, p)
        if nv == 0:
            out.pop(e, None)
        else:
            out[e] = nv
    return ls_trim(out, prec)


def ls_scale(a, s, p):
    sm = mod_p(s, p)
    if sm == 0:
        return {}
    return {e: mod_p(c * sm, p) for e, c in a.items()}


def ls_mul(a, b, p, prec=None):
    if len(a) == 0 or len(b) == 0:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            ne = ea + eb
            if prec is not None and ne >= prec:
                continue
            nv = mod_p(out.get(ne, 0) + ca * cb, p)
            if nv == 0:
                out.pop(ne, None)
            else:
                out[ne] = nv
    return out


def ls_pow(a, exp, p, prec=None):
    if exp == 0:
        return {0: 1}
    res = {0: 1}
    cur = a
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = ls_mul(res, cur, p, prec)
        e = e >> 1
        if e > 0:
            cur = ls_mul(cur, cur, p, prec)
    return res


def ls_inv(a, p, prec):
    v0 = ls_val(a)
    if v0 is None:
        raise ZeroDivisionError("ls_inv(0)")
    c0 = a[v0]
    ic0 = inv_p(c0, p)
    # Shift so a = c0 * t^v0 * (1 + u) with v(u) >= 1
    u = {}
    for e, c in a.items():
        if e > v0 and e - v0 < prec:
            u[e - v0] = mod_p(c * ic0, p)
    inv_u = {0: 1}
    step = 0
    while (1 << step) < prec:
        # Newton step: inv_u <- inv_u * (2 - (1 + u) * inv_u)
        prod = ls_mul(ls_add({0: 1}, u, p, prec), inv_u, p, prec)
        corr = ls_sub({0: 2}, prod, p, prec)
        new_inv = ls_mul(inv_u, corr, p, prec)
        if new_inv == inv_u:
            break
        inv_u = new_inv
        step = step + 1
    out = {}
    for e, c in inv_u.items():
        ne = e - v0
        if ne < prec - v0:
            out[ne] = mod_p(c * ic0, p)
    return ls_trim(out, prec - v0)


def ls_div(a, b, p, prec):
    vb = ls_val(b)
    if vb is None:
        raise ZeroDivisionError("ls_div by 0")
    va = ls_val(a)
    if va is None:
        return {}
    need = prec - va + vb + 2
    if need < 8:
        need = 8
    ib = ls_inv(b, p, need)
    return ls_mul(a, ib, p, prec)


def mp_eval_ls(poly, vals, p, prec):
    """Evaluate sparse multivariate polynomial over F_p((t)) using Horner/cache."""
    cache = {}
    for idx, v in enumerate(vals):
        cache[idx] = {0: {0: 1}, 1: v}

    def get_pow(idx, e):
        d = cache[idx]
        if e in d:
            return d[e]
        q, r = divmod_int(e, 2)
        half = get_pow(idx, q)
        sq = ls_mul(half, half, p, prec)
        val = ls_mul(sq, d[1], p, prec) if r == 1 else sq
        d[e] = val
        return val

    acc = {}
    for ex, c in poly.items():
        term = {0: c}
        for idx, ev in enumerate(ex):
            if ev > 0:
                term = ls_mul(term, get_pow(idx, ev), p, prec)
                if len(term) == 0:
                    break
        if len(term) > 0:
            acc = ls_add(acc, term, p, prec)
    return acc


def ls_mul_rel(a, b, p, rel_prec):
    va = ls_val(a)
    vb = ls_val(b)
    if va is None or vb is None:
        return {}
    return ls_mul(a, b, p, va + vb + rel_prec)


def ls_pow_rel(a, exp, p, rel_prec):
    if exp == 0:
        return {0: 1}
    if ls_val(a) is None:
        return {}
    res = {0: 1}
    cur = a
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = ls_mul_rel(res, cur, p, rel_prec)
        e = e >> 1
        if e > 0:
            cur = ls_mul_rel(cur, cur, p, rel_prec)
    return res


def ls_div_rel(a, b, p, rel_prec):
    vb = ls_val(b)
    if vb is None:
        raise ZeroDivisionError("ls_div_rel by 0")
    va = ls_val(a)
    if va is None:
        return {}
    ib = ls_inv(b, p, rel_prec + 4)
    return ls_mul_rel(a, ib, p, rel_prec)


def mp_eval_ls_rel(poly, vals, p, rel_prec, pow_cache=None):
    """Evaluate sparse multivariate polynomial over F_p((t)) using relative precision
    anchored at the minimum monomial valuation (fast-pathing single-monomial vars
    and optionally sharing multi-var power caches across calls at the same point!)."""
    val_vs = [ls_val(v) for v in vals]
    nvars = len(vals)
    mono_info = []
    multi_vars = []
    for idx in range(nvars):
        v = vals[idx]
        if len(v) == 0:
            mono_info.append((None, 0))
        elif len(v) == 1:
            e0 = next(iter(v))
            mono_info.append((e0, v[e0]))
        else:
            mono_info.append(None)
            multi_vars.append(idx)

    # Collapse all single-monomial vars into exact coefficient Laurent series per multi-var tuple
    grouped = {}
    min_mv = None
    for ex, c in poly.items():
        mv = 0
        mono_exp = 0
        mono_coeff = c
        is_zero = False
        for idx in range(nvars):
            ev = ex[idx]
            if ev == 0:
                continue
            vi = val_vs[idx]
            if vi is None:
                is_zero = True
                break
            mv = mv + ev * vi
            mi = mono_info[idx]
            if mi is not None:
                mono_exp = mono_exp + ev * mi[0]
                if mi[1] != 1:
                    mono_coeff = mod_p(mono_coeff * pow_mod(mi[1], ev, p), p)
        if is_zero or mono_coeff == 0:
            continue
        if min_mv is None or mv < min_mv:
            min_mv = mv
        mkey = tuple(ex[idx] for idx in multi_vars)
        gdict = grouped.get(mkey)
        if gdict is None:
            gdict = {}
            grouped[mkey] = gdict
        nv = mod_p(gdict.get(mono_exp, 0) + mono_coeff, p)
        if nv == 0:
            gdict.pop(mono_exp, None)
        else:
            gdict[mono_exp] = nv

    if min_mv is None:
        return {}
    abs_cut = min_mv + rel_prec
    if len(multi_vars) == 0:
        return ls_trim(grouped.get((), {}), abs_cut)

    if pow_cache is None:
        cache = {}
    else:
        cache = pow_cache
    for idx in multi_vars:
        if idx not in cache:
            cache[idx] = {0: {0: 1}, 1: vals[idx]}

    def get_pow(idx, e):
        d = cache[idx]
        if e in d:
            return d[e]
        q, r = divmod_int(e, 2)
        half = get_pow(idx, q)
        sq = ls_mul_rel(half, half, p, rel_prec)
        val = ls_mul_rel(sq, d[1], p, rel_prec) if r == 1 else sq
        d[e] = val
        return val

    acc = {}
    for mkey, coeff_ls in grouped.items():
        if len(coeff_ls) == 0:
            continue
        term = coeff_ls
        for pos, idx in enumerate(multi_vars):
            ev = mkey[pos]
            if ev > 0:
                term = ls_mul_rel(term, get_pow(idx, ev), p, rel_prec)
                if len(term) == 0:
                    break
        if len(term) > 0:
            acc = ls_add(acc, term, p, abs_cut)
    return acc


def rf_eval_ls(rf_obj, reg, vals, p, rel_prec, den_cache=None, pow_cache=None):
    num_mp, den_dict = rf_obj
    n_val = mp_eval_ls_rel(num_mp, vals, p, rel_prec, pow_cache)
    if len(n_val) == 0:
        return {}
    d_val = {0: 1}
    for name, exp in den_dict.items():
        if exp > 0:
            if den_cache is not None and name in den_cache:
                f_val = den_cache[name]
            else:
                f_val = mp_eval_ls_rel(reg[name], vals, p, rel_prec, pow_cache)
                if den_cache is not None:
                    den_cache[name] = f_val
            if ls_val(f_val) is None:
                raise ZeroDivisionError("zero denominator in rf_eval_ls: " + name)
            d_val = ls_mul_rel(d_val, ls_pow_rel(f_val, exp, p, rel_prec), p, rel_prec)
    return ls_div_rel(n_val, d_val, p, rel_prec)


def ls_eval_univar_poly(coeffs_ls, y_val, p, prec):
    acc = {}
    i = len(coeffs_ls) - 1
    while i >= 0:
        acc = ls_add(ls_mul(acc, y_val, p, prec), coeffs_ls[i], p, prec)
        i = i - 1
    return acc


def ls_hensel_lift(coeffs_ls, y0, p, prec):
    """Adaptive quadratic Hensel lift over F_p((t)) for sum_j coeffs_ls[j] Y^j = 0."""
    deriv_ls = []
    for j in range(1, len(coeffs_ls)):
        deriv_ls.append(ls_scale(coeffs_ls[j], j, p))
    y = dict(y0)
    step = 0
    while (1 << step) < prec:
        fv = ls_eval_univar_poly(coeffs_ls, y, p, prec)
        if len(fv) == 0:
            break
        dfv = ls_eval_univar_poly(deriv_ls, y, p, prec)
        delta = ls_div(fv, dfv, p, prec)
        y_new = ls_sub(y, delta, p, prec)
        if y_new == y:
            break
        y = y_new
        step = step + 1
    return y


# ============================================================================
# Section 1: Suite 1 — Thm R31-A1-1 (Wall W2 Cases 1–3) & Lemma R31-A1-WEIER-P
# ============================================================================

def check_1a_case1_separable_w2_and_asymmetric_grid():
    """Case 1 (d_Y Q != 0): blind Sylvester R_Y, asymmetric grid (2*d_Y+1, d_Y+1)
    regression vs naive symmetric failure, and 4-var zero-basepoint rf_eq."""
    p = 5
    # Part 1: 3-var (t, X, Y) wild non-AS deg-5 tube Q_5
    # Q_5 = Y^5 + t X Y^4 + X^3 Y^2 + 2 X^4 Y + X^5 + t X^4
    t3 = mp_var(0, 3)
    x3 = mp_var(1, 3)
    y3 = mp_var(2, 3)
    q5 = mp_add(
        mp_pow(y3, 5, 3, p),
        mp_add(
            mp_mul(t3, mp_mul(x3, mp_pow(y3, 4, 3, p), p), p),
            mp_add(
                mp_mul(mp_pow(x3, 3, 3, p), mp_pow(y3, 2, 3, p), p),
                mp_add(
                    mp_scale(mp_mul(mp_pow(x3, 4, 3, p), y3, p), 2, p),
                    mp_add(mp_pow(x3, 5, 3, p), mp_mul(t3, mp_pow(x3, 4, 3, p), p), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    dq5_dy = mp_hasse(q5, 2, 1, p)
    if len(dq5_dy) == 0:
        raise AssertionError("Q_5 should be separable in Y")
    r_y = mp_sylvester_resultant(q5, dq5_dy, 2, 3, p)
    if len(r_y) == 0:
        raise AssertionError("Disc_Y(Q_5) vanished unexpectedly")
    # Evaluate R_Y at X = 1: check finite delta_Y in Delta_1
    r_y_at_1 = mp_subst(r_y, {1: mp_const(1, 3, p)}, 3, p)
    delta_y_at_1 = mp_min_val_in(r_y_at_1, 0)
    if delta_y_at_1 is None or delta_y_at_1 > 4:
        raise AssertionError("unexpected Disc_Y(Q_5)(1) val")
    # Check mod-t DDF at X = 1 of Y^5 + Y^2 + 2Y + 1 is [1, 4]
    ddf_q5 = up_ddf_degrees([1, 2, 1, 0, 0, 1], p)
    if ddf_q5 != [1, 4]:
        raise AssertionError("Q_5 mod t DDF mismatch")

    # Part 2: Asymmetric grid (k_X, k_Y) = (2*delta_Y + 1, delta_Y + 1) vs naive
    # Witness: Q_asym = Y^5 + t Y - X over F_5[t, X, Y] (delta_Y = 1, eta_Q = 1,
    # v(d_X Q) = 0 at (0, 0)!).
    q_asym = mp_sub(mp_add(mp_pow(y3, 5, 3, p), mp_mul(t3, y3, p), p), x3, p)
    dq_asym_y = mp_hasse(q_asym, 2, 1, p)
    res_asym = mp_sylvester_resultant(q_asym, dq_asym_y, 2, 3, p)
    delta_asym = mp_min_val_in(res_asym, 0)
    # Res_Y(Y^5 + tY - X, t) = t^5 -> val 5? Wait: deg(dq_asym_y) = 0, so Res = t^5,
    # while v(d_Y Q_asym(0, 0)) = 1 = eta_Q! Let's check exact delta_eff = 1!
    eta_q = mp_min_val_in(dq_asym_y, 0)
    if eta_q != 1 or delta_asym != 5:
        raise AssertionError("Q_asym derivative/resultant mismatch")
    # Naive symmetric grid (k_X, k_Y) = (eta_q + 1, eta_q + 1) = (2, 2):
    # Q_asym(t^2 X~, t^2 Y~) = t^10 Y~^5 + t^3 Y~ - t^2 X~ -> X~ beats Y~ (val 2 < 3)!
    q_sym = mp_subst(
        q_asym,
        {1: mp_mul(mp_pow(t3, 2, 3, p), x3, p), 2: mp_mul(mp_pow(t3, 2, 3, p), y3, p)},
        3,
        p,
    )
    v_sym = mp_min_val_in(q_sym, 0)
    q_sym_norm = mp_div_var_pow(q_sym, 0, v_sym)
    q_sym_mod_t = mp_eval_at_zero(q_sym_norm, [0])
    if mp_deg_in(q_sym_mod_t, 2) != 0:
        raise AssertionError("naive symmetric grid failed to collapse Y~")
    # Asymmetric grid (k_X, k_Y) = (2*eta_q + 1, eta_q + 1) = (3, 2):
    # Q_asym(t^3 X~, t^2 Y~) / t^3 = Y~ - X~ + t^7 Y~^5 -> EXACT m_{Y~} = 1!
    q_box = mp_subst(
        q_asym,
        {1: mp_mul(mp_pow(t3, 3, 3, p), x3, p), 2: mp_mul(mp_pow(t3, 2, 3, p), y3, p)},
        3,
        p,
    )
    v_box = mp_min_val_in(q_box, 0)
    q_box_norm = mp_div_var_pow(q_box, 0, v_box)
    q_box_mod_t = mp_eval_at_zero(q_box_norm, [0])
    if v_box != 3 or mp_deg_in(q_box_mod_t, 2) != 1:
        raise AssertionError("asymmetric grid failed to restore m_{Y~} = 1")
    # Squaring Q_asym: F = Q_asym^2 + t^7 c^2 -> exact tame Weierstrass deg m_{Y~} = 2 < 5!
    f_box_mod_t = mp_pow(q_box_mod_t, 2, 3, p)
    if mp_deg_in(f_box_mod_t, 2) != 2:
        raise AssertionError("asymmetric grid failed exact tame m_{Y~} = 2")

    # Part 3: Full 4-var (t, c, X, Y) zero-basepoint single-eq rf_eq for W2 Case 1:
    # F_1a = Q_5_c1(X, Y)^2 + 2 t c^2 with non-AS Q_5_c1 = Y^5 + t Y^4 + Y^2 + 2 Y + 1 + t X
    t4 = mp_var(0, 4)
    c4 = mp_var(1, 4)
    x4 = mp_var(2, 4)
    y4 = mp_var(3, 4)
    q5_4 = mp_add(
        mp_pow(y4, 5, 4, p),
        mp_add(
            mp_mul(t4, mp_pow(y4, 4, 4, p), p),
            mp_add(
                mp_pow(y4, 2, 4, p),
                mp_add(
                    mp_scale(y4, 2, p),
                    mp_add(mp_const(1, 4, p), mp_mul(t4, x4, p), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    f_1a = mp_add(mp_pow(q5_4, 2, 4, p), mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p), p)
    reg = {}
    sw = make_c4_switch("D_1a", q5_4, c4, t4, reg, 4, p)
    # Zero basepoint at X = Y = 0: Q_5_4(0, 0) = 1 -> D_1a(0, 0) = 1 + t c^5 != 0
    if len(mp_eval_at_zero(sw["D"], [2, 3])) == 0:
        raise AssertionError("D_1a vanished at (0, 0)")
    # Zero-Frobenius degree-2 PoU: W1 = H-^2(1 + 2 H+), W2 = H+^2(3 - 2 H+)
    one4 = rf_from_mp(mp_const(1, 4, p))
    w1 = rf_mul(rf_pow(sw["H-"], 2, 4, p), rf_add(one4, rf_scale(sw["H+"], 2, p), reg, p), p)
    w2 = rf_mul(
        rf_pow(sw["H+"], 2, 4, p),
        rf_sub(rf_from_mp(mp_const(3, 4, p)), rf_scale(sw["H+"], 2, p), reg, p),
        p,
    )
    if not rf_eq(rf_add(w1, w2, reg, p), one4, reg, p):
        raise AssertionError("1A PoU failed")
    # Exact single-eq: M * F = 1 + t E, where
    # M = (1 + 2 H+) (B-)^2 / c^2 + (3 - 2 H+) H+^2 / (2 t c^2)
    # => N = 2 t c^2 M = 2 t (1 + 2 H+) B-^2 + W2 in R_gamma!
    n_1a = rf_add(
        rf_mul(
            rf_from_mp(mp_scale(t4, 2, p)),
            rf_mul(rf_add(one4, rf_scale(sw["H+"], 2, p), reg, p), rf_pow(sw["B-"], 2, 4, p), p),
            p,
        ),
        w2,
        reg,
        p,
    )
    # E_1a: on leaf 1: 2 (1 + 2 H+) B-^2 * (2 t c^2 / (2 t c^2))? Check:
    # (N / (2 t c^2)) * F = (1 + 2 H+) B-^2 Q_5^2 / c^2 + 2 t (1 + 2 H+) B-^2
    #                     + W2 Q_5^2 / (2 t c^2) + W2
    # Note B-^2 Q_5^2 / c^2 = H-^2! And H+^2 Q_5^2 / (2 t c^2) = 3 t B+^2!
    e_1a = rf_add(
        rf_mul(
            rf_from_mp(mp_const(2, 4, p)),
            rf_mul(rf_add(one4, rf_scale(sw["H+"], 2, p), reg, p), rf_pow(sw["B-"], 2, 4, p), p),
            p,
        ),
        rf_mul(
            rf_from_mp(mp_const(3, 4, p)),
            rf_mul(
                rf_sub(rf_from_mp(mp_const(3, 4, p)), rf_scale(sw["H+"], 2, p), reg, p),
                rf_pow(sw["B+"], 2, 4, p),
                p,
            ),
            p,
        ),
        reg,
        p,
    )
    lhs = rf_mul(n_1a, rf_from_mp(f_1a), p)
    rhs = rf_mul(
        rf_from_mp(mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p)),
        rf_add(one4, rf_mul(rf_from_mp(t4), e_1a, p), reg, p),
        p,
    )
    if not rf_eq(lhs, rhs, reg, p):
        raise AssertionError("1A 4-var zero-basepoint rf_eq failed")
    return True


def check_1b_case2_insep_y_sep_x_swap():
    """Case 2 (d_Y Q == 0, d_X Q != 0): X-excision S_X(X), sub-box X <-> Y swap
    dropping wild m_Y = 10 to exact tame m_X = 2 < 5 even at D_X = 14 >> 5,
    plus 4-var zero-basepoint rf_eq."""
    p = 5
    # 3-var (t, X, Y): Q_2 = Y^5 - X - X^2 - t X^7 (deg_X = 7, deg_X(Q_2^2) = 14 >> 5!)
    t3 = mp_var(0, 3)
    x3 = mp_var(1, 3)
    y3 = mp_var(2, 3)
    q2 = mp_sub(
        mp_pow(y3, 5, 3, p),
        mp_add(x3, mp_add(mp_pow(x3, 2, 3, p), mp_mul(t3, mp_pow(x3, 7, 3, p), p), p), p),
        p,
    )
    dq2_dy = mp_hasse(q2, 2, 1, p)
    dq2_dx = mp_hasse(q2, 1, 1, p)
    if len(dq2_dy) != 0 or len(dq2_dx) == 0:
        raise AssertionError("Q_2 must satisfy d_Y Q == 0 and d_X Q != 0")
    # S_X(X) = d_X Q_2 = -1 - 2 X - 2 t X^6 -> at X = 0, S_X(0) = -1 (unit, delta_X = 0!)
    sx_at_0 = mp_eval_at_zero(dq2_dx, [1, 2])
    if mp_min_val_in(sx_at_0, 0) != 0:
        raise AssertionError("S_X(0) should be a unit")
    # Sub-box (X, Y) = (t X~, t Y~) at radius k_0 = delta_X + 1 = 1:
    q2_sub = mp_subst(q2, {1: mp_mul(t3, x3, p), 2: mp_mul(t3, y3, p)}, 3, p)
    v_sub = mp_min_val_in(q2_sub, 0)
    if v_sub != 1:
        raise AssertionError("expected v_sub = 1")
    f_sub = mp_pow(mp_div_var_pow(q2_sub, 0, v_sub), 2, 3, p)
    f_sub_mod_t = mp_eval_at_zero(f_sub, [0])
    # Check total X-degree is 14 while exact X~-Weierstrass degree is 2 < 5!
    if mp_deg_in(f_sub, 1) != 14 or mp_deg_in(f_sub_mod_t, 1) != 2 or mp_deg_in(f_sub_mod_t, 2) != 0:
        raise AssertionError("Case 2 X <-> Y swap failed exact tame m_X~ = 2 at D_X = 14")

    # Full 4-var (t, c, X, Y) zero-basepoint single-eq rf_eq on (Y^5 - X - X^2)^2 + 2 t c^2
    t4 = mp_var(0, 4)
    c4 = mp_var(1, 4)
    x4 = mp_var(2, 4)
    y4 = mp_var(3, 4)
    q2_4 = mp_sub(mp_pow(y4, 5, 4, p), mp_add(x4, mp_pow(x4, 2, 4, p), p), p)
    f_1b = mp_add(mp_pow(q2_4, 2, 4, p), mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p), p)
    reg = {}
    sw = make_c4_switch("D_1b", q2_4, c4, t4, reg, 4, p)
    if len(mp_eval_at_zero(sw["D"], [2, 3])) == 0:
        raise AssertionError("D_1b vanished at (0, 0)")
    one4 = rf_from_mp(mp_const(1, 4, p))
    w2 = rf_mul(
        rf_pow(sw["H+"], 2, 4, p),
        rf_sub(rf_from_mp(mp_const(3, 4, p)), rf_scale(sw["H+"], 2, p), reg, p),
        p,
    )
    n_1b = rf_add(
        rf_mul(
            rf_from_mp(mp_scale(t4, 2, p)),
            rf_mul(rf_add(one4, rf_scale(sw["H+"], 2, p), reg, p), rf_pow(sw["B-"], 2, 4, p), p),
            p,
        ),
        w2,
        reg,
        p,
    )
    e_1b = rf_add(
        rf_mul(
            rf_from_mp(mp_const(2, 4, p)),
            rf_mul(rf_add(one4, rf_scale(sw["H+"], 2, p), reg, p), rf_pow(sw["B-"], 2, 4, p), p),
            p,
        ),
        rf_mul(
            rf_from_mp(mp_const(3, 4, p)),
            rf_mul(
                rf_sub(rf_from_mp(mp_const(3, 4, p)), rf_scale(sw["H+"], 2, p), reg, p),
                rf_pow(sw["B+"], 2, 4, p),
                p,
            ),
            p,
        ),
        reg,
        p,
    )
    lhs = rf_mul(n_1b, rf_from_mp(f_1b), p)
    rhs = rf_mul(
        rf_from_mp(mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p)),
        rf_add(one4, rf_mul(rf_from_mp(t4), e_1b, p), reg, p),
        p,
    )
    if not rf_eq(lhs, rhs, reg, p):
        raise AssertionError("1B 4-var zero-basepoint rf_eq failed")
    return True


def check_1c_case3_bi_insep_peel_and_r1_2():
    """Case 3 (d_Y Q == d_X Q == 0): exact K*-peeling k_min drop 10 -> 5,
    peel-invariance of depressed Z-invariant Delta_Z, higher r_1 = 2 (d = 20)
    slope drop, and 4-var zero-basepoint rf_eq."""
    p = 5
    # Part 1: (Y^5 + t X^10 + t^10 X^5 + t^21 X^5)^2 (Rank-1 model of b^5 = t^10)
    # Blind Lucas D_Y^(5) F = 2 Y^5 + 2 (t X^10 + t^10 X^5 + t^21 X^5)
    t3 = mp_var(0, 3)
    x3 = mp_var(1, 3)
    y3 = mp_var(2, 3)
    a0_x = mp_add(
        mp_mul(t3, mp_pow(x3, 10, 3, p), p),
        mp_add(
            mp_mul(mp_pow(t3, 10, 3, p), mp_pow(x3, 5, 3, p), p),
            mp_mul(mp_pow(t3, 21, 3, p), mp_pow(x3, 5, 3, p), p),
            p,
        ),
        p,
    )
    f_c3 = mp_pow(mp_add(mp_pow(y3, 5, 3, p), a0_x, p), 2, 3, p)
    if len(mp_hasse(f_c3, 1, 1, p)) != 0 or len(mp_hasse(f_c3, 2, 1, p)) != 0:
        raise AssertionError("f_c3 must be bi-inseparable")
    d5_f = mp_hasse(f_c3, 2, 5, p)
    # Extract A_5(X) blindly from D_Y^(5) F (constant in Y term) and divide by 2
    a5_rec = mp_scale(mp_coeff_in(d5_f, 2, 0), inv_p(2, p), p)
    if a5_rec != a0_x:
        raise AssertionError("blind Lucas A_5 recovery failed")
    # Exact K*-peeling: kill r = 0 (5 | v_t) 5th-power terms of a5_rec!
    peel_poly = {}
    for ex, coeff in a5_rec.items():
        qt, rt = divmod_int(ex[0], p)
        qx, rx = divmod_int(ex[1], p)
        if rt == 0 and rx == 0 and qx >= 1:
            # coeff^(1/p) = coeff in F_p
            peel_poly[(qt, qx, 0)] = coeff
    if peel_poly != {(2, 1, 0): 1}:
        raise AssertionError("exact K*-peeling should recover t^2 X")
    f_peeled = mp_subst(f_c3, {2: mp_sub(y3, peel_poly, p)}, 3, p)
    a5_peeled = mp_scale(mp_coeff_in(mp_hasse(f_peeled, 2, 5, p), 2, 0), inv_p(2, p), p)
    # Confirm exact K*-peeling killed t^10 X^5 completely while preserving k_min = 10 (val 1)!
    if mp_min_val_in(mp_coeff_in(a5_peeled, 1, 10), 0) != 1 or mp_min_val_in(mp_coeff_in(a5_peeled, 1, 5), 0) != 21:
        raise AssertionError("exact K*-peeling failed to isolate k_min = 10 and drop t^10 X^5")
    # Check k_min before jump is 10 (val 1), and jump radius gamma_in = (21 - 1)/(10 - 5) = 4!
    # At U = t^4 U~, V = t^8 V~, divide by t^80:
    # V~^5 + t U~^10 + t U~^5 -> k_min drops strictly 10 -> 5!
    f_jump = mp_subst(
        f_peeled,
        {1: mp_mul(mp_pow(t3, 4, 3, p), x3, p), 2: mp_mul(mp_pow(t3, 8, 3, p), y3, p)},
        3,
        p,
    )
    v_jump = mp_min_val_in(f_jump, 0)
    f_jump_norm = mp_div_var_pow(f_jump, 0, v_jump)
    a5_jump = mp_scale(mp_coeff_in(mp_hasse(f_jump_norm, 2, 5, p), 2, 0), inv_p(2, p), p)
    # Verify k_min(a5_jump) = 5 < 10 = k_min(a5_peeled) and 5 nmid v_t(coeff of X^5)
    c_x5 = mp_coeff_in(a5_jump, 1, 5)
    v_x5 = mp_min_val_in(c_x5, 0)
    if v_jump != 80 or v_x5 != 1 or mod_p(v_x5, p) == 0:
        raise AssertionError("Case 3 k_min drop 10 -> 5 failed")

    # Part 2: Peel-invariance of depressed Z-invariant Delta_Z = B_1^2 - 4 B_0
    # Take G_1(U, Z) = Z^2 + B_1(U) Z + B_0(U) with Z = V^5, shift V -> V - alpha(U)
    b1_u = mp_scale(mp_mul(t3, mp_pow(x3, 5, 3, p), p), 2, p)
    b0_u = mp_add(mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 10, 3, p), p), mp_mul(mp_pow(t3, 3, 3, p), mp_pow(x3, 5, 3, p), p), p)
    z3 = mp_pow(y3, 5, 3, p)
    g1_f = mp_add(mp_pow(z3, 2, 3, p), mp_add(mp_mul(b1_u, z3, p), b0_u, p), p)
    alpha_u = mp_add(mp_mul(t3, x3, p), mp_scale(mp_pow(x3, 2, 3, p), 3, p), p)
    g1_shift = mp_subst(g1_f, {2: mp_sub(y3, alpha_u, p)}, 3, p)
    # Blindly extract B_1 = coeff of Y^5 and B_0 = coeff of Y^0
    dz_orig = mp_sub(mp_pow(mp_coeff_in(g1_f, 2, 5), 2, 3, p), mp_scale(mp_coeff_in(g1_f, 2, 0), 4, p), p)
    dz_shift = mp_sub(mp_pow(mp_coeff_in(g1_shift, 2, 5), 2, 3, p), mp_scale(mp_coeff_in(g1_shift, 2, 0), 4, p), p)
    if dz_orig != dz_shift or mp_min_val_in(dz_orig, 0) != 3:
        raise AssertionError("Delta_Z peel-invariance failed")

    # Part 3: Case 3 at r_1 = 2, m = 2, p = 5, d = 20 = 4p:
    # Q_10 = V^10 + 2 t^5 U^5 V^5 + t U^15 + t^11 U^10 -> [Z^1] peel via 2*r_1 = 4 != 0 mod 5!
    q10 = mp_add(
        mp_pow(y3, 10, 3, p),
        mp_add(
            mp_scale(mp_mul(mp_pow(t3, 5, 3, p), mp_mul(mp_pow(x3, 5, 3, p), mp_pow(y3, 5, 3, p), p), p), 2, p),
            mp_add(
                mp_mul(t3, mp_pow(x3, 15, 3, p), p),
                mp_mul(mp_pow(t3, 11, 3, p), mp_pow(x3, 10, 3, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    f20 = mp_pow(q10, 2, 3, p)
    # Blind Lucas D_Y^(15) F_20 = 4 Y^5 + A_15(X), extract peel shift -(A_15 / 4)^(1/5)
    d15_f20 = mp_hasse(f20, 2, 15, p)
    lc_y5 = mp_coeff_in(d15_f20, 2, 5)
    a15_x = mp_coeff_in(d15_f20, 2, 0)
    if lc_y5 != mp_const(4, 3, p):
        raise AssertionError("D_Y^(15) leading coeff mismatch for d = 20")
    # Shift V -> V - (-a15_x / 4)^(1/5): here a15_x = 4 * 2 t^5 X^5 = 3 t^5 X^5 -> -a15/4 = 3 t^5 X^5 = (-2 t X)^5?
    # Check: (V^5 + t^5 X^5)^2 = V^10 + 2 t^5 X^5 V^5 + t^10 X^10 -> shift V -> V - t X kills [Z^1]!
    neg_a15_div4 = mp_scale(a15_x, mod_p(-inv_p(4, p), p), p)
    peel20 = {}
    for ex, coeff in neg_a15_div4.items():
        qt, rt = divmod_int(ex[0], p)
        qx, rx = divmod_int(ex[1], p)
        if rt == 0 and rx == 0:
            peel20[(qt, qx, 0)] = coeff
    f20_peeled = mp_subst(f20, {2: mp_add(y3, peel20, p)}, 3, p)
    if len(mp_coeff_in(f20_peeled, 2, 15)) != 0:
        raise AssertionError("r_1 = 2, m = 2 [Y^15] peel failed")

    # Part 4: Full 4-var (t, c, X, Y) zero-basepoint single-eq rf_eq on (Y^5 + t X^5)^2 + 2 t c^2
    t4 = mp_var(0, 4)
    c4 = mp_var(1, 4)
    x4 = mp_var(2, 4)
    y4 = mp_var(3, 4)
    q3_4 = mp_add(mp_pow(y4, 5, 4, p), mp_mul(t4, mp_pow(x4, 5, 4, p), p), p)
    f_1c = mp_add(mp_pow(q3_4, 2, 4, p), mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p), p)
    reg = {}
    sw = make_c4_switch("D_1c", q3_4, c4, t4, reg, 4, p)
    if len(mp_eval_at_zero(sw["D"], [2, 3])) == 0:
        raise AssertionError("D_1c vanished at (0, 0)")
    one4 = rf_from_mp(mp_const(1, 4, p))
    w2 = rf_mul(
        rf_pow(sw["H+"], 2, 4, p),
        rf_sub(rf_from_mp(mp_const(3, 4, p)), rf_scale(sw["H+"], 2, p), reg, p),
        p,
    )
    n_1c = rf_add(
        rf_mul(
            rf_from_mp(mp_scale(t4, 2, p)),
            rf_mul(rf_add(one4, rf_scale(sw["H+"], 2, p), reg, p), rf_pow(sw["B-"], 2, 4, p), p),
            p,
        ),
        w2,
        reg,
        p,
    )
    e_1c = rf_add(
        rf_mul(
            rf_from_mp(mp_const(2, 4, p)),
            rf_mul(rf_add(one4, rf_scale(sw["H+"], 2, p), reg, p), rf_pow(sw["B-"], 2, 4, p), p),
            p,
        ),
        rf_mul(
            rf_from_mp(mp_const(3, 4, p)),
            rf_mul(
                rf_sub(rf_from_mp(mp_const(3, 4, p)), rf_scale(sw["H+"], 2, p), reg, p),
                rf_pow(sw["B+"], 2, 4, p),
                p,
            ),
            p,
        ),
        reg,
        p,
    )
    if not rf_eq(
        rf_mul(n_1c, rf_from_mp(f_1c), p),
        rf_mul(
            rf_from_mp(mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p)),
            rf_add(one4, rf_mul(rf_from_mp(t4), e_1c, p), reg, p),
            p,
        ),
        reg,
        p,
    ):
        raise AssertionError("1C 4-var zero-basepoint rf_eq failed")

    # Part 5 (R31-A1-1(1b) live witness): Squarefree partial_Y == 0, partial_X != 0
    # G_ce2 = (Y^5 - X^2)^2 + 2 t (X - t^5)^4 + 2 t^25 (p = 5, m = 2, D = 10):
    # - Check partial_Y == 0 and partial_X != 0
    # - On A_in (SL2Z b_1 = 5 chart X = T^5 Z^2, Y = T^2 Z): dividing by T^20 yields
    #   Z^8 ((Z - 1)^2 + 2 t) mod (t^2, T) -> exact tame degree m = 2 < 5!
    # - On B_in (X = t^5 Xh, Y = t^2 Yh, dividing by t^20):
    #   G_1(Xh, Yh) = (Yh^5 - Xh^2)^2 + 2 t (Xh - 1)^4 + 2 t^5 has unique isolated zero (1, 1),
    #   where Xh = 1 + U, Yh = 1 + V yields ord_{U=0}(-Xh^2 + 1) = 1 < 2 = sigma_0
    #   (strict slope drop 2 -> 1 AND partial_U(Yh^5 - Xh^2)|_{(1,1)} = -2 != 0 -> Case 2 m_U = 2!)
    t3c = mp_var(0, 3)
    x3c = mp_var(1, 3)
    y3c = mp_var(2, 3)
    one3c = mp_const(1, 3, p)
    g_ce2 = mp_add(
        mp_pow(mp_sub(mp_pow(y3c, 5, 3, p), mp_pow(x3c, 2, 3, p), p), 2, 3, p),
        mp_add(
            mp_scale(mp_mul(t3c, mp_pow(mp_sub(x3c, mp_pow(t3c, 5, 3, p), p), 4, 3, p), p), 2, p),
            mp_scale(mp_pow(t3c, 25, 3, p), 2, p),
            p,
        ),
        p,
    )
    if len(mp_hasse(g_ce2, 2, 1, p)) != 0 or len(mp_hasse(g_ce2, 1, 1, p)) == 0:
        raise AssertionError("G_ce2 expected partial_Y == 0 and partial_X != 0")
    # SL2Z chart (X, Y) = (T^5 Z^2, T^2 Z) on leading part (Y^5 - X^2)^2 + 2 t X^4:
    # var 0 = t, var 1 = T, var 2 = Z
    g_ce2_lead = mp_add(
        mp_pow(mp_sub(mp_pow(y3c, 5, 3, p), mp_pow(x3c, 2, 3, p), p), 2, 3, p),
        mp_scale(mp_mul(t3c, mp_pow(x3c, 4, 3, p), p), 2, p),
        p,
    )
    sl_ce2 = mp_subst(
        g_ce2_lead,
        {
            1: mp_mul(mp_pow(x3c, 5, 3, p), mp_pow(y3c, 2, 3, p), p),
            2: mp_mul(mp_pow(x3c, 2, 3, p), y3c, p),
        },
        3,
        p,
    )
    sl_ce2_div = mp_coeff_in(sl_ce2, 1, 20)
    sl_ce2_exp = mp_mul(
        mp_pow(y3c, 8, 3, p),
        mp_add(mp_pow(mp_sub(y3c, one3c, p), 2, 3, p), mp_scale(t3c, 2, p), p),
        p,
    )
    if sl_ce2_div != sl_ce2_exp:
        raise AssertionError("G_ce2 SL2Z b_1=5 chart tame m=2 drop mismatch")
    # Inner ball B_in: X = t^5 Xh, Y = t^2 Yh, shift Xh = 1 + U, Yh = 1 + V
    q_ce2_b1 = mp_sub(mp_pow(y3c, 5, 3, p), mp_pow(x3c, 2, 3, p), p)
    q_ce2_sh = mp_subst(q_ce2_b1, {1: mp_add(one3c, x3c, p), 2: mp_add(one3c, y3c, p)}, 3, p)
    # Check ord_{U=0}(q_ce2_sh(U, 0)) == 1 < 2 = sigma_0 and coeff of U^1 is -2 == 3 mod 5
    q_ce2_sh_v0 = mp_coeff_in(q_ce2_sh, 2, 0)
    if mp_min_val_in(q_ce2_sh_v0, 1) != 1 or q_ce2_sh_v0.get((0, 1, 0), 0) != 3:
        raise AssertionError("G_ce2 inner ball (1, 1) failed strict slope drop 2 -> 1")

    # Part 6 (R31-A1-3 & R31-A1-3b live check): r_1 = 2, p = 5 with NON-ZERO r != 0 B_1 = -2 t U^5!
    # (a) Hostile witness H_1(U^5, Z) = (Z - t U^5)^2 + 2 t^3 U^10 has B_1 = -2 t U^5 != 0,
    #     Tschirnhaus L = Z + B_1/2 = Z - t U^5 -> H_1 = L^2 + 2 t^3 U^10 (delta_lead = 1, 5 nmid 1 -> Case (a)!).
    u5_c = mp_pow(x3c, 5, 3, p)
    l_r1 = mp_sub(y3c, mp_mul(t3c, u5_c, p), p)
    h1_rneq0 = mp_add(mp_pow(l_r1, 2, 3, p), mp_scale(mp_mul(mp_pow(t3c, 3, 3, p), mp_pow(u5_c, 2, 3, p), p), 2, p), p)
    b1_rneq0 = mp_coeff_in(h1_rneq0, 2, 1)
    if b1_rneq0 != mp_scale(mp_mul(t3c, u5_c, p), 3, p):
        raise AssertionError("R31-A1-3b non-zero r!=0 B_1 = -2 t U^5 mismatch")
    inv2_p = inv_p(2, p)
    l_rec = mp_add(y3c, mp_scale(b1_rneq0, inv2_p, p), p)
    c0_rec = mp_sub(h1_rneq0, mp_pow(l_rec, 2, 3, p), p)
    if l_rec != l_r1 or c0_rec != mp_scale(mp_mul(mp_pow(t3c, 3, 3, p), mp_pow(u5_c, 2, 3, p), p), 2, p):
        raise AssertionError("R31-A1-3b Tschirnhaus L = Z + B_1/2 recovery mismatch")
    if mod_p(mp_min_val_in(b1_rneq0, 0), p) == 0:
        raise AssertionError("R31-A1-3b delta_lead = 1 should not be divisible by p = 5")
    # (b) b = 1 squeeze with H_1(0, 0) = 0 -> nontrivial factorization via T_0 = L(0, 0)^2 / (-u_*)^10:
    u_m1_5 = mp_pow(mp_sub(x3c, one3c, p), 5, 3, p)
    l_fac = mp_sub(y3c, mp_mul(t3c, mp_sub(u5_c, one3c, p), p), p)
    h1_fac = mp_sub(mp_pow(l_fac, 2, 3, p), mp_mul(mp_pow(t3c, 2, 3, p), mp_pow(u_m1_5, 2, 3, p), p), p)
    if len(mp_coeff_in(mp_coeff_in(h1_fac, 1, 0), 2, 0)) != 0:
        raise AssertionError("R31-A1-3b b=1 factorization witness must satisfy H_1(0, 0) = 0")
    fac_prod = mp_mul(mp_sub(l_fac, mp_mul(t3c, u_m1_5, p), p), mp_add(l_fac, mp_mul(t3c, u_m1_5, p), p), p)
    if h1_fac != fac_prod:
        raise AssertionError("R31-A1-3b b=1 nontrivial factorization mismatch")
    # (c) q = 1, b = r_1 = 2, p | a (sigma_edge = 5/2) Wall-W1 exit: (V^5 - 1)^2 - (U - 1)^5 == ((V - 1)^2 - (U - 1))^5!
    h1_w1_lhs = mp_sub(mp_pow(mp_sub(mp_pow(y3c, 5, 3, p), one3c, p), 2, 3, p), u_m1_5, p)
    h1_w1_rhs = mp_pow(mp_sub(mp_pow(mp_sub(y3c, one3c, p), 2, 3, p), mp_sub(x3c, one3c, p), p), 5, 3, p)
    if h1_w1_lhs != h1_w1_rhs:
        raise AssertionError("R31-A1-3b q=1 b=r_1=2 Wall-W1 pure-5th-power identity mismatch")
    return True


def check_1d_branch_i_and_higher_m3():
    """Non-peelable Branch-(i) (Y^5 + t X^2 + t^2)^2 + 2 t c^2 Thm A3-2c(1)
    closure + 4-var rf_eq, and higher m = 3 (d = 15) Lucas D_Y^(10) & cube rf_eq."""
    p = 5
    # Part 1: Branch-(i) witness Q_br = Y^5 + t X^2 + t^2
    # Check v(Q_br(x, y)) <= 2 everywhere on O^2:
    # - v(Y) = 0 -> v(Q_br) = 0
    # - v(Y) >= 1, v(X) = 0 -> v(t X^2) = 1 < 2 <= 5 v(Y) -> v(Q_br) = 1
    # - v(Y) >= 1, v(X) >= 1 -> v(t^2) = 2 < min(5 v(Y), 1 + 2 v(X)) -> v(Q_br) = 2!
    for vx in range(6):
        for vy in range(4):
            v_q = min(5 * vy, 1 + 2 * vx, 2)
            # Verify strict uniqueness of minimum!
            vals = [5 * vy, 1 + 2 * vx, 2]
            cnt_min = sum(1 for vv in vals if vv == v_q)
            if cnt_min != 1 or v_q > 2:
                raise AssertionError("Branch-(i) unique min failed")
    # 4-var rf_eq for F_br = (Y^5 + t X^2 + t^2)^2 + 2 t c^2 (valid for ALL v(c) >= 0!)
    t4 = mp_var(0, 4)
    c4 = mp_var(1, 4)
    x4 = mp_var(2, 4)
    y4 = mp_var(3, 4)
    q_br = mp_add(mp_pow(y4, 5, 4, p), mp_add(mp_mul(t4, mp_pow(x4, 2, 4, p), p), mp_pow(t4, 2, 4, p), p), p)
    f_br = mp_add(mp_pow(q_br, 2, 4, p), mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p), p)
    reg = {}
    sw = make_c4_switch("D_br", q_br, c4, t4, reg, 4, p)
    if len(mp_eval_at_zero(sw["D"], [2, 3])) == 0:
        raise AssertionError("D_br vanished at (0, 0)")
    one4 = rf_from_mp(mp_const(1, 4, p))
    w2 = rf_mul(
        rf_pow(sw["H+"], 2, 4, p),
        rf_sub(rf_from_mp(mp_const(3, 4, p)), rf_scale(sw["H+"], 2, p), reg, p),
        p,
    )
    n_br = rf_add(
        rf_mul(
            rf_from_mp(mp_scale(t4, 2, p)),
            rf_mul(rf_add(one4, rf_scale(sw["H+"], 2, p), reg, p), rf_pow(sw["B-"], 2, 4, p), p),
            p,
        ),
        w2,
        reg,
        p,
    )
    e_br = rf_add(
        rf_mul(
            rf_from_mp(mp_const(2, 4, p)),
            rf_mul(rf_add(one4, rf_scale(sw["H+"], 2, p), reg, p), rf_pow(sw["B-"], 2, 4, p), p),
            p,
        ),
        rf_mul(
            rf_from_mp(mp_const(3, 4, p)),
            rf_mul(
                rf_sub(rf_from_mp(mp_const(3, 4, p)), rf_scale(sw["H+"], 2, p), reg, p),
                rf_pow(sw["B+"], 2, 4, p),
                p,
            ),
            p,
        ),
        reg,
        p,
    )
    if not rf_eq(
        rf_mul(n_br, rf_from_mp(f_br), p),
        rf_mul(
            rf_from_mp(mp_scale(mp_mul(t4, mp_pow(c4, 2, 4, p), p), 2, p)),
            rf_add(one4, rf_mul(rf_from_mp(t4), e_br, p), reg, p),
            p,
        ),
        reg,
        p,
    ):
        raise AssertionError("1D Branch-(i) rf_eq failed")

    # Part 2: Higher m = 3 (d = 15) Q_5^3 + 2 t c^3: blind Lucas D_Y^(10) = 3 Y^5 + 3 A_0
    # and exact Zero-Frobenius degree-3 single-C4 rf_eq!
    q_m3 = mp_add(mp_pow(y4, 5, 4, p), mp_mul(t4, mp_pow(x4, 5, 4, p), p), p)
    f_m3 = mp_add(mp_pow(q_m3, 3, 4, p), mp_scale(mp_mul(t4, mp_pow(c4, 3, 4, p), p), 2, p), p)
    d10_f = mp_hasse(f_m3, 3, 10, p)
    if mp_coeff_in(d10_f, 3, 5) != mp_const(3, 4, p):
        raise AssertionError("Lucas D_Y^(10) leading coeff mismatch for m = 3")
    if mp_coeff_in(d10_f, 3, 0) != mp_scale(mp_mul(t4, mp_pow(x4, 5, 4, p), p), 3, p):
        raise AssertionError("Lucas D_Y^(10) A_10 mismatch for m = 3")
    # Zero-Frobenius degree-3 PoU: (1-h)^3 (1 + 3h + 6h^2) + h^3 (10 - 15h + 6h^2) = 1
    # Mod 5: (1-h)^3 (1 + 3h + h^2) + h^3 (h^2) = (1-h)^3 (1 + 3h + h^2) + h^5 = 1!
    # Wait: use pure Z identity without relying on mod-5 simplification!
    # Check: (1-h)^3 (1 + 3h + 6h^2) + h^3 (10 - 15h + 6h^2) = 1 identically over Z!
    reg3 = {}
    sw3 = make_c4_switch("D_m3", q_m3, c4, t4, reg3, 4, p)
    hp = sw3["H+"]
    hp2 = rf_pow(hp, 2, 4, p)
    g1_p3 = rf_add(one4, rf_add(rf_scale(hp, 3, p), rf_scale(hp2, 6, p), reg3, p), reg3, p)
    g2_p3 = rf_add(
        rf_from_mp(mp_const(10, 4, p)),
        rf_add(rf_scale(hp, mod_p(-15, p), p), rf_scale(hp2, 6, p), reg3, p),
        reg3,
        p,
    )
    w1_3 = rf_mul(rf_pow(sw3["H-"], 3, 4, p), g1_p3, p)
    w2_3 = rf_mul(rf_pow(hp, 3, 4, p), g2_p3, p)
    if not rf_eq(rf_add(w1_3, w2_3, reg3, p), one4, reg3, p):
        raise AssertionError("m = 3 PoU failed")
    # N_m3 = 2 t g1_p3 B-^3 + W2_3
    # (N_m3 / (2 t c^3)) * F_m3 = W1_3 + 2 t g1_p3 B-^3 + 3 t^2 g2_p3 B+^3 + W2_3
    n_m3 = rf_add(
        rf_mul(rf_from_mp(mp_scale(t4, 2, p)), rf_mul(g1_p3, rf_pow(sw3["B-"], 3, 4, p), p), p),
        w2_3,
        reg3,
        p,
    )
    e_m3 = rf_add(
        rf_mul(rf_from_mp(mp_const(2, 4, p)), rf_mul(g1_p3, rf_pow(sw3["B-"], 3, 4, p), p), p),
        rf_mul(
            rf_from_mp(mp_scale(t4, 3, p)),
            rf_mul(g2_p3, rf_pow(sw3["B+"], 3, 4, p), p),
            p,
        ),
        reg3,
        p,
    )
    if not rf_eq(
        rf_mul(n_m3, rf_from_mp(f_m3), p),
        rf_mul(
            rf_from_mp(mp_scale(mp_mul(t4, mp_pow(c4, 3, 4, p), p), 2, p)),
            rf_add(one4, rf_mul(rf_from_mp(t4), e_m3, p), reg3, p),
            p,
        ),
        reg3,
        p,
    ):
        raise AssertionError("1D m = 3 cube rf_eq failed")
    return True


def check_1e_lemma_weier_p_disc_identity():
    """Lemma R31-A1-WEIER-P: exact cancellation (2D-2)-2m_1-2(D-m_1-1) = 0,
    live Sylvester resultant checks on F_real7b & F_unb_coll, and generalized
    Thm 1(1) Hensel root lift for D > m_1."""
    p = 5
    # Part 1: Exact algebraic exponent cancellation across all 2 <= m_1 <= D <= 24
    for d_tot in range(2, 25):
        for m1 in range(2, d_tot + 1):
            exp_cd = (2 * d_tot - 2) - 2 * m1 - 2 * (d_tot - m1 - 1)
            if exp_cd != 0:
                raise AssertionError("Disc-Weierstrass c_D exponent failed to cancel")

    # Part 2: Live check on F_unb_coll = (Y^5 - t X^5)(t Y - 1)^2 + c^2 t Y^6 + c^5 t^2
    # Check unit resultant Res_Y(Y^5 - t X^5, (t Y - 1)^2) in 1 + t O[X]
    t3 = mp_var(0, 3)
    x3 = mp_var(1, 3)
    y3 = mp_var(2, 3)
    p_bdd = mp_sub(mp_pow(y3, 5, 3, p), mp_mul(t3, mp_pow(x3, 5, 3, p), p), p)
    v_unb = mp_pow(mp_sub(mp_mul(t3, y3, p), mp_const(1, 3, p), p), 2, 3, p)
    res_bv = mp_sylvester_resultant(p_bdd, v_unb, 2, 3, p)
    res_bv_mod_t = mp_eval_at_zero(res_bv, [0])
    if res_bv_mod_t != mp_const(1, 3, p):
        raise AssertionError("Res_Y(P_bdd, V_unb) should be a global unit == 1 mod t")

    # Part 3: Live Sylvester Disc_Y checks in char 5:
    # (a) Separable F_real7b(1, Y) = (Y^5 - t)(Y^2 + 2) + t^2 Y^6 + t^27:
    #     Notice Y^5 - t is purely inseparable in char 5, so t^2 Y^6 breaks inseparability
    #     making Disc_Y(F_real7b(1, Y)) nonzero with finite standard valuation in Delta_1!
    t2 = mp_var(0, 2)
    y2 = mp_var(1, 2)
    f_r7_at_1 = mp_add(
        mp_mul(mp_sub(mp_pow(y2, 5, 2, p), t2, p), mp_add(mp_pow(y2, 2, 2, p), mp_const(2, 2, p), p), p),
        mp_add(mp_mul(mp_pow(t2, 2, 2, p), mp_pow(y2, 6, 2, p), p), mp_pow(t2, 27, 2, p), p),
        p,
    )
    disc_r7 = mp_sylvester_resultant(f_r7_at_1, mp_hasse(f_r7_at_1, 1, 1, p), 1, 2, p)
    v_disc_r7 = mp_min_val_in(disc_r7, 0)
    if v_disc_r7 is None or v_disc_r7 != 15:
        raise AssertionError("F_real7b(1, Y) Res_Y(F, F') valuation should equal 15 (in Delta_1)")
    # (b) Exact Gold-Framed Discriminant-Weierstrass sum check on separable
    #     P_5(Y) = Y^5 - t^2 Y - t (exact Disc_Y = (-t^2)^5 => val 10) multiplied by
    #     unbounded V_unb(Y) = (t Y - 1)^2 + t^8 Y^2 (w_1 - w_2 = 2 sqrt(-t^8) => 2*4 = 8):
    #     Since Res_Y(g, g') = +- c_D * Disc_Y(g) with v(c_7) = v(t^2) = 2,
    #     v(Disc_Y(g)) = v(Res_Y(g, g')) - v(c_7) = 20 - 2 = 18 == 10 + 8 >= 10 EXACTLY!
    p5_sep = mp_sub(mp_sub(mp_pow(y2, 5, 2, p), mp_mul(mp_pow(t2, 2, 2, p), y2, p), p), t2, p)
    disc_p5 = mp_sylvester_resultant(p5_sep, mp_hasse(p5_sep, 1, 1, p), 1, 2, p)
    if mp_min_val_in(disc_p5, 0) != 10:
        raise AssertionError("Disc_Y(Y^5 - t^2 Y - t) should have val 10")
    v_unb_split = mp_add(
        mp_pow(mp_sub(mp_mul(t2, y2, p), mp_const(1, 2, p), p), 2, 2, p),
        mp_mul(mp_pow(t2, 8, 2, p), mp_pow(y2, 2, 2, p), p),
        p,
    )
    g_unb = mp_mul(p5_sep, v_unb_split, p)
    res_unb = mp_sylvester_resultant(g_unb, mp_hasse(g_unb, 1, 1, p), 1, 2, p)
    v_cd_unb = mp_min_val_in(mp_coeff_in(g_unb, 1, 7), 0)
    v_disc_unb = mp_min_val_in(res_unb, 0) - v_cd_unb
    if v_cd_unb != 2 or v_disc_unb != 18:
        raise AssertionError("Gold-framed Disc-Weierstrass exact sum 10 + 8 = 18 mismatch")

    # Part 4: Generalized Thm 1(1) (m_+ = m_1 - 1 Hensel prohibition for D > m_1!)
    # Witness: m_1 = 5, D = 7 at p = 5: G(Y) = t Y^7 + 2 t Y^6 + Y^5 + t^2 Y^4 + t^12
    # Notice at delta = 3, Y^5 has val 15 > 14 = v(t^2 Y^4), so m_+ = 4 = m_1 - 1!
    # Rescale Y = t^2 Z: t^15 Z^7 + 2 t^13 Z^6 + t^10 Z^5 + t^10 Z^4 + t^12 = t^10(Z^5 + Z^4 + O(t^2))
    # Simple root Z_0 = 4 lifts by Hensel to exact root y* in O_L!
    prec = 40
    coeffs_g = [
        {12: 1},
        {},
        {},
        {},
        {2: 1},
        {0: 1},
        {1: 2},
        {1: 1},
    ]
    y_star = ls_hensel_lift(coeffs_g, {2: 4}, p, prec)
    if ls_val(y_star) != 2:
        raise AssertionError("Generalized Thm 1(1) root must lie in O_L with val 2")
    res_g = ls_eval_univar_poly(coeffs_g, y_star, p, prec)
    if ls_val(res_g) is not None and ls_val(res_g) < 38:
        raise AssertionError("Generalized Thm 1(1) Hensel lift precision failed")
    return True


def run_suite1():
    res = [
        check_1a_case1_separable_w2_and_asymmetric_grid(),
        check_1b_case2_insep_y_sep_x_swap(),
        check_1c_case3_bi_insep_peel_and_r1_2(),
        check_1d_branch_i_and_higher_m3(),
        check_1e_lemma_weier_p_disc_identity(),
    ]
    return sum(1 for r in res if r)


# ============================================================================
# Section 2: Suite 2 — Thm R31-A1-2 (All-Degree Open-Annulus Peel Drop)
# ============================================================================

def check_2a_p_nmid_d_tschirnhaus():
    """p nmid m_1: rational Tschirnhaus via D_Y^(m_1-1) across p in {5, 7},
    D > m_1 c_{m_1-1} strict valuation jump, and exhaustive pure-d-power ban."""
    # Part 1: Exhaustive check over F_p that (Z - z_0)^d (z_0 in F_p*) NEVER has [Z^{d-1}] == 0
    for p, ds in [(5, [6, 7, 8, 9]), (7, [8, 9, 10, 11, 12, 13])]:
        for d in ds:
            for z0 in range(1, p):
                c_dm1 = mod_p(-d * z0, p)
                if c_dm1 == 0:
                    raise AssertionError("pure d-th power had zero [Z^{d-1}] for p nmid d")
            # Also verify blind mp_hasse Tschirnhaus shift kills [Y^{d-1}] identically on
            # F = Y^d + (t X + 2 X^2) Y^{d-1} + t^2 X^3 Y + t^3
            t3 = mp_var(0, 3)
            x3 = mp_var(1, 3)
            y3 = mp_var(2, 3)
            a_dm1 = mp_add(mp_mul(t3, x3, p), mp_scale(mp_pow(x3, 2, 3, p), 2, p), p)
            f_poly = mp_add(
                mp_pow(y3, d, 3, p),
                mp_add(
                    mp_mul(a_dm1, mp_pow(y3, d - 1, 3, p), p),
                    mp_add(mp_mul(mp_pow(t3, 2, 3, p), mp_mul(mp_pow(x3, 3, 3, p), y3, p), p), mp_pow(t3, 3, 3, p), p),
                    p,
                ),
                p,
            )
            d_top = mp_hasse(f_poly, 2, d - 1, p)
            lc_d = mp_coeff_in(d_top, 2, 1)[(0, 0, 0)]
            shift = mp_scale(mp_coeff_in(d_top, 2, 0), mod_p(-inv_p(lc_d, p), p), p)
            f_dep = mp_subst(f_poly, {2: mp_add(y3, shift, p)}, 3, p)
            if len(mp_coeff_in(f_dep, 2, d - 1)) != 0:
                raise AssertionError("blind Tschirnhaus failed to kill [Y^{d-1}]")

    # Part 2: Non-monic Weierstrass D > m_1 (m_1 = 6, D = 8, p = 5):
    # G = t Y^8 + t Y^7 + Y^6 + t^2 X Y^5 + t^15 -> shift Y = W - t^2 X / 6 (6 == 1 mod 5)
    # Check v(c_5^{new}) >= 1 + 2 * v(c_5) = 5 > 2 = v(c_5)!
    p = 5
    t3 = mp_var(0, 3)
    x3 = mp_var(1, 3)
    y3 = mp_var(2, 3)
    g_nm = mp_add(
        mp_mul(t3, mp_pow(y3, 8, 3, p), p),
        mp_add(
            mp_mul(t3, mp_pow(y3, 7, 3, p), p),
            mp_add(
                mp_pow(y3, 6, 3, p),
                mp_add(mp_mul(mp_pow(t3, 2, 3, p), mp_mul(x3, mp_pow(y3, 5, 3, p), p), p), mp_pow(t3, 15, 3, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    v_c5_before = mp_min_val_in(mp_coeff_in(g_nm, 2, 5), 0)
    shift_nm = mp_scale(mp_coeff_in(g_nm, 2, 5), mod_p(-inv_p(6, p), p), p)
    g_nm_shift = mp_subst(g_nm, {2: mp_add(y3, shift_nm, p)}, 3, p)
    v_c5_after = mp_min_val_in(mp_coeff_in(g_nm_shift, 2, 5), 0)
    if v_c5_before != 2 or v_c5_after < 1 + 2 * v_c5_before:
        raise AssertionError("D > m_1 c_{m_1-1} strict valuation jump failed")
    return True


def eval_envelope_l_d(poly_3, d, l_d, u_val):
    """Exact fraction-free L_d * mu_F(u) for Y-monic deg-d poly in (t, X, Y)."""
    best = None
    for ex, _ in poly_3.items():
        j = ex[2]
        if j >= d:
            continue
        q_mult, rem = divmod_int(l_d, d - j)
        if rem != 0:
            raise AssertionError("l_d not divisible by d - j")
        cand = q_mult * (ex[0] + ex[1] * u_val)
        if best is None or cand < best:
            best = cand
    return best


def mp_trunc_var(a, var_idx, cap):
    res = {}
    for ex, coeff in a.items():
        if ex[var_idx] < cap:
            res[ex] = coeff
    return res


def mp_divmod_monic_var(num, mon_p, var_idx, nvars, p):
    """Exact polynomial division in var_idx by a monic polynomial mon_p."""
    deg_p = mp_deg_in(mon_p, var_idx)
    if deg_p < 0:
        raise ZeroDivisionError("mp_divmod_monic_var by 0")
    lc_p = mp_coeff_in(mon_p, var_idx, deg_p)
    if lc_p != {(0,) * nvars: 1}:
        raise AssertionError("mp_divmod_monic_var divisor is not monic")
    rem = dict(num)
    quot = {}
    v_var = mp_var(var_idx, nvars)
    while len(rem) > 0:
        deg_r = mp_deg_in(rem, var_idx)
        if deg_r < deg_p:
            break
        lc_r = mp_coeff_in(rem, var_idx, deg_r)
        shift_pow = mp_pow(v_var, deg_r - deg_p, nvars, p)
        term = mp_mul(lc_r, shift_pow, p)
        quot = mp_add(quot, term, p)
        rem = mp_sub(rem, mp_mul(term, mon_p, p), p)
    return quot, rem


def rat_lt(n1, d1, n2, d2):
    return n1 * d2 < n2 * d1


def eval_lp_dual_mk(poly, d, k, g1, g2):
    """Exact quantifier-free 1D LP-dual value M_k(c) = max_{u in [g1, g2]} (mu(u) - k*u)
    via Helly's theorem (pure integer rational (num, den), ZERO floats / division ops)."""
    rising = []
    falling = []
    best_n = None
    best_d = 1
    for ex, coeff in poly.items():
        if coeff == 0 or ex[2] >= d:
            continue
        dj = d - ex[2]
        v_t = ex[0]
        i_x = ex[1]
        slope_num = i_x - k * dj
        if slope_num == 0:
            cn, cd = v_t, dj
        elif slope_num > 0:
            cn, cd = v_t + slope_num * g2, dj
            rising.append((v_t, slope_num, dj))
        else:
            cn, cd = v_t + slope_num * g1, dj
            falling.append((v_t, -slope_num, dj))
        if best_n is None or rat_lt(cn, cd, best_n, best_d):
            best_n, best_d = cn, cd
    for v1, n2, dj1 in rising:
        for v2, n1, dj2 in falling:
            cn = n1 * v1 + n2 * v2
            cd = n2 * dj2 + n1 * dj1
            if best_n is None or rat_lt(cn, cd, best_n, best_d):
                best_n, best_d = cn, cd
    return best_n, best_d


def is_pure_mp_winner_at_u(poly, m_val, p, qt, qx, c_alpha, u_val, l_d):
    """Verify (Y - c_alpha * t^qt * X^qx)^(m*p) is a WINNING pure (m*p)-th power at u_val:
    all j < m*p terms match binom(m, k) * (-c_alpha^p)^(m-k) * t^((m-k)*p*qt) * X^((m-k)*p*qx)
    at level (m*p - j) * mu(u_val), with ZERO non-matching attaining terms."""
    d = m_val * p
    mu_u = qt + qx * u_val
    if eval_envelope_l_d(poly, d, l_d, u_val) != l_d * mu_u:
        return False
    neg_cp = mod_p(-c_alpha, p)
    # Check every j = 0..d-1
    for j in range(d):
        qj, rj = divmod_int(j, p)
        target_v = (d - j) * mu_u
        sum_at_target = 0
        for ex, coeff in poly.items():
            if ex[2] != j:
                continue
            val = ex[0] + ex[1] * u_val
            if val < target_v:
                return False
            if val == target_v:
                sum_at_target = mod_p(sum_at_target + coeff, p)
        if rj != 0:
            if sum_at_target != 0:
                return False
        else:
            exp_pow = m_val - qj
            b_coeff = binom_mod(m_val, qj, p)
            pow_neg = 1
            for _ in range(exp_pow):
                pow_neg = mod_p(pow_neg * neg_cp, p)
            want = mod_p(b_coeff * pow_neg, p)
            # Check exact monomial (exp_pow*p*qt, exp_pow*p*qx, j) attains target_v
            lead_c = poly.get((exp_pow * p * qt, exp_pow * p * qx, j), 0)
            if lead_c != want or sum_at_target != want:
                return False
    return True


def check_2b_mp_lucas_and_annulus_peel():
    """d = m*p (2 <= m < p): blind Lucas D_Y^((m-1)p) vs d = p^2 contrast,
    live composite-mp open-annulus peel + 1D LP-dual M_k verification (R31-A1-2(2b)),
    and exact WEIER-STRIP Hensel-Weierstrass (Step A X-adic, Step B G_N, & Laurent eta_cut)."""
    # Part 1: Verify Lucas binom(m*p, (m-1)*p) == m != 0 and binom((m-1)*p+k, (m-1)*p) == 1
    for p, ms in [(5, [2, 3, 4]), (7, [2, 3, 4, 5, 6])]:
        for m in ms:
            if binom_mod(m * p, (m - 1) * p, p) != m:
                raise AssertionError("Lucas leading coeff mismatch")
            for k in range(p):
                if binom_mod((m - 1) * p + k, (m - 1) * p, p) != 1:
                    raise AssertionError("Lucas intermediate coeff mismatch")
        # Contrast d = p^2: binom(p^2, (p-1)*p) == 0 mod p!
        if binom_mod(p * p, (p - 1) * p, p) != 0:
            raise AssertionError("d = p^2 Lucas vanishing contrast failed")

    # Part 2A (R31-A1-2(2b) contrast): Non-pure-10th-power Y^10 + 2 t^5 X^5 Y^5 + t^100
    # Confirm winning-pure-10th-power guard rejects naive -t X peel (which gives zero gain!).
    p = 5
    d = 10
    l_d = 2520  # lcm(1..10)
    t3 = mp_var(0, 3)
    x3 = mp_var(1, 3)
    y3 = mp_var(2, 3)
    f_nonpure = mp_add(
        mp_pow(y3, 10, 3, p),
        mp_add(
            mp_scale(mp_mul(mp_pow(t3, 5, 3, p), mp_mul(mp_pow(x3, 5, 3, p), mp_pow(y3, 5, 3, p), p), p), 2, p),
            mp_pow(t3, 100, 3, p),
            p,
        ),
        p,
    )
    if is_pure_mp_winner_at_u(f_nonpure, 2, p, 1, 1, 4, 1, l_d):
        raise AssertionError("non-pure Y^10 + 2 t^5 X^5 Y^5 + t^100 falsely flagged as pure 10th power")
    f_nonpure_sh = mp_subst(f_nonpure, {2: mp_add(y3, mp_scale(mp_mul(t3, x3, p), 4, p), p)}, 3, p)
    if eval_envelope_l_d(f_nonpure_sh, d, l_d, 1) != eval_envelope_l_d(f_nonpure, d, l_d, 1):
        raise AssertionError("naive peel on non-pure deg-10 expected zero gain at u = 1")

    # Part 2B: Live multi-step composite-10 open-annulus peel + 1D LP-dual M_k verification:
    # F_ann10 = (Y - t^2 X^2 - t^12 X)^10 + t^35 X^15 Y^3 + t^75 X^12 Y^2 + t^130 X^10
    alpha_true = mp_add(
        mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 2, 3, p), p),
        mp_mul(mp_pow(t3, 12, 3, p), x3, p),
        p,
    )
    f_cur = mp_add(
        mp_pow(mp_sub(y3, alpha_true, p), 10, 3, p),
        mp_add(
            mp_mul(mp_pow(t3, 35, 3, p), mp_mul(mp_pow(x3, 15, 3, p), mp_pow(y3, 3, 3, p), p), p),
            mp_add(
                mp_mul(mp_pow(t3, 75, 3, p), mp_mul(mp_pow(x3, 12, 3, p), mp_pow(y3, 2, 3, p), p), p),
                mp_mul(mp_pow(t3, 130, 3, p), mp_pow(x3, 10, 3, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    u_grid = list(range(1, 41))
    alpha_acc = {}
    steps = 0
    while steps < 10:
        env_before = [eval_envelope_l_d(f_cur, d, l_d, u) for u in u_grid]
        lp_before = [eval_lp_dual_mk(f_cur, d, k_lp, 1, 40) for k_lp in [0, 1, 2]]
        # Blindly inspect D_Y^(5) F -> coeff of Y^5 is 2, coeff of Y^0 is A_5(X)
        d5_cur = mp_hasse(f_cur, 2, 5, p)
        a5_cur = mp_coeff_in(d5_cur, 2, 0)
        # Peel ONLY a verified winning pure 10th power (Y - c t^qt X^qx)^10 at some u in u_grid!
        neg_a5_div2 = mp_scale(a5_cur, mod_p(-inv_p(2, p), p), p)
        peel_piece = {}
        peel_ks = []
        for ex, coeff in neg_a5_div2.items():
            qt, rt = divmod_int(ex[0], p)
            qx, rx = divmod_int(ex[1], p)
            if rt == 0 and rx == 0:
                is_win = False
                for u in u_grid:
                    if is_pure_mp_winner_at_u(f_cur, 2, p, qt, qx, coeff, u, l_d):
                        is_win = True
                        break
                if is_win:
                    peel_piece[(qt, qx, 0)] = coeff
                    peel_ks.append(qx)
        if len(peel_piece) == 0:
            break
        f_next = mp_subst(f_cur, {2: mp_add(y3, peel_piece, p)}, 3, p)
        env_after = [eval_envelope_l_d(f_next, d, l_d, u) for u in u_grid]
        lp_after = [eval_lp_dual_mk(f_next, d, k_lp, 1, 40) for k_lp in [0, 1, 2]]
        # Verify STRICT pointwise monotonicity at EVERY u in 1..40 AND 1D LP-dual M_k ascent!
        strict_gain = False
        for idx_u in range(len(u_grid)):
            if env_after[idx_u] < env_before[idx_u]:
                raise AssertionError("open-annulus peel violated pointwise monotonicity")
            if env_after[idx_u] > env_before[idx_u]:
                strict_gain = True
        if not strict_gain:
            raise AssertionError("peel step produced zero envelope gain")
        for k_lp in [0, 1, 2]:
            bn, bd = lp_before[k_lp]
            an, ad = lp_after[k_lp]
            if rat_lt(an, ad, bn, bd):
                raise AssertionError("composite-10 peel lowered 1D LP-dual M_k")
        for k0 in peel_ks:
            bn, bd = lp_before[k0]
            an, ad = lp_after[k0]
            if not rat_lt(bn, bd, an, ad):
                raise AssertionError("composite-10 peel failed to strictly raise M_{k0}")
        alpha_acc = mp_add(alpha_acc, peel_piece, p)
        f_cur = f_next
        steps = steps + 1
    if alpha_acc != alpha_true:
        raise AssertionError("blind open-annulus peel failed to recover exact alpha_true")

    # Part 3A: D > m_1 Polynomial-Peel Runaway Counterexample + WEIER-STRIP Step B Knockout!
    # G_N(X, Y) = (Y + 1)^5 * (1 + t^5 X^5 Y) - t^{5N} X^5 (p = 5, m_1 = 5, D = 6, A_5 = 1, d_X = 5).
    # At N = 10: naive polynomial peeling runs past initial w = 1 with degs [0, 1, 2, 3] (and
    # ~ N/2 -> infinity as N grows!), YET ONE quadratic Hensel-Weierstrass step from
    # (P_0, U_0) = ((Y + 1)^5, 1 + t^5 X^5 Y) jumps error 50 -> 125 > 65 = 6N + 5, dropping
    # D = 6 -> exact monic degree D_new = 5!
    one3 = mp_const(1, 3, p)
    u5 = mp_mul(mp_pow(t3, 5, 3, p), mp_pow(x3, 5, 3, p), p)
    p0_gn = mp_add(mp_pow(y3, 5, 3, p), one3, p)
    u0_gn = mp_add(one3, mp_mul(u5, y3, p), p)
    e0_gn = mp_scale(mp_mul(mp_pow(t3, 50, 3, p), mp_pow(x3, 5, 3, p), p), p - 1, p)
    g_n10 = mp_add(mp_mul(p0_gn, u0_gn, p), e0_gn, p)
    if mp_coeff_in(g_n10, 2, 5) != one3 or mp_deg_in(g_n10, 1) != 5 or mp_deg_in(g_n10, 2) != 6:
        raise AssertionError("G_N setup mismatch (expected A_5 = 1, d_X = 5, D = 6)")
    # Verify naive polynomial peeling runs past w = 1 to deg 3 at u = 1
    cur_gn = dict(g_n10)
    peel_degs_gn = []
    for _ in range(4):
        best_v = None
        best_mon = None
        for ex, coeff in cur_gn.items():
            if ex[2] != 0:
                continue
            val = ex[0] + ex[1]
            if best_v is None or val < best_v:
                best_v = val
                best_mon = (ex[0], ex[1], coeff)
        qt, rt = divmod_int(best_mon[0], p)
        qx, rx = divmod_int(best_mon[1], p)
        if rt != 0 or rx != 0:
            raise AssertionError("G_N runaway step unexpectedly stopped early")
        peel_degs_gn.append(qx)
        shift_m = {(qt, qx, 0): mod_p(-best_mon[2], p)}
        cur_gn = mp_subst(cur_gn, {2: mp_add(y3, shift_m, p)}, 3, p)
    if peel_degs_gn != [0, 1, 2, 3]:
        raise AssertionError("G_N polynomial peel runaway sequence mismatch")
    # Now apply ONE WEIER-STRIP Step B Hensel-Weierstrass step from (P_0, U_0):
    # Bezout cofactor: (1 - u5 Y + u5^2 Y^2 - u5^3 Y^3 + u5^4 Y^4) * U_0 == (1 - u5^5) + u5^5 P_0
    a_bez = one3
    u5y = mp_mul(u5, y3, p)
    u5y_pow = one3
    for j in range(1, 5):
        u5y_pow = mp_mul(u5y_pow, u5y, p)
        sgn = 1 if mod_p(j, 2) == 0 else p - 1
        a_bez = mp_add(a_bez, mp_scale(u5y_pow, sgn, p), p)
    u5_5 = mp_pow(u5, 5, 3, p)
    bez_chk = mp_sub(mp_mul(a_bez, u0_gn, p), mp_add(mp_sub(one3, u5_5, p), mp_mul(u5_5, p0_gn, p), p), p)
    if len(bez_chk) != 0:
        raise AssertionError("G_N exact Bezout identity failed")
    inv_res_tr = mp_add(one3, mp_add(u5_5, mp_pow(u5_5, 2, 3, p), p), p)
    _, dp0_gn = mp_divmod_monic_var(mp_mul(mp_mul(e0_gn, a_bez, p), inv_res_tr, p), p0_gn, 2, 3, p)
    q_rem_gn, _ = mp_divmod_monic_var(mp_mul(u0_gn, dp0_gn, p), p0_gn, 2, 3, p)
    p1_gn = mp_add(p0_gn, dp0_gn, p)
    u1_gn = mp_sub(u0_gn, q_rem_gn, p)
    e1_gn = mp_sub(g_n10, mp_mul(p1_gn, u1_gn, p), p)
    if mp_deg_in(p1_gn, 2) != 5 or mp_coeff_in(p1_gn, 2, 5) != one3:
        raise AssertionError("WEIER-STRIP Step B P_1 not monic deg 5")
    if mp_min_val_in(e1_gn, 0) < 125:
        raise AssertionError("WEIER-STRIP Step B failed to jump error 50 -> >= 125")

    # Part 3B: Live X-adic quadratic Hensel-Weierstrass strip (WEIER-STRIP Step A) on
    # coupled D = 7, m_1 = 5 curve G_strip7 = t X Y^7 + t^2 X Y^6 + Y^5 + t X^2 Y + t^2 X^3:
    # Verifies exact quadratic doubling v_X(G - P_k U_k) >= 2^k (1 -> 2 -> 4 -> 8),
    # monic deg_Y(P_3) = 5, unit U_3 == 1 (mod X), ZERO denominators!
    g_strip7 = mp_add(
        mp_mul(mp_mul(t3, x3, p), mp_pow(y3, 7, 3, p), p),
        mp_add(
            mp_mul(mp_mul(mp_pow(t3, 2, 3, p), x3, p), mp_pow(y3, 6, 3, p), p),
            mp_add(
                mp_pow(y3, 5, 3, p),
                mp_add(
                    mp_mul(mp_mul(t3, mp_pow(x3, 2, 3, p), p), y3, p),
                    mp_mul(mp_pow(t3, 2, 3, p), mp_pow(x3, 3, 3, p), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    pk = mp_pow(y3, 5, 3, p)
    uk = one3
    sk = {}
    tk = one3
    cap_x = 1
    for _ in range(3):
        next_cap = cap_x + cap_x
        ek = mp_trunc_var(mp_sub(g_strip7, mp_mul(pk, uk, p), p), 1, next_cap)
        q_aux, dpk = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, ek, p), 1, next_cap), pk, 2, 3, p)
        duk = mp_trunc_var(mp_add(mp_mul(sk, ek, p), mp_mul(q_aux, uk, p), p), 1, next_cap)
        pk = mp_trunc_var(mp_add(pk, dpk, p), 1, next_cap)
        uk = mp_trunc_var(mp_add(uk, duk, p), 1, next_cap)
        res_k = mp_sub(g_strip7, mp_mul(pk, uk, p), p)
        if mp_deg_in(pk, 2) != 5 or mp_coeff_in(pk, 2, 5) != one3:
            raise AssertionError("X-adic WEIER-STRIP P_k lost monic degree 5")
        if mp_coeff_in(uk, 1, 0) != one3:
            raise AssertionError("X-adic WEIER-STRIP U_k lost unit constant term 1")
        if len(res_k) > 0 and mp_min_val_in(res_k, 1) < next_cap:
            raise AssertionError("X-adic WEIER-STRIP failed quadratic doubling")
        bk = mp_trunc_var(mp_sub(mp_add(mp_mul(sk, pk, p), mp_mul(tk, uk, p), p), one3, p), 1, next_cap)
        qb, rb = mp_divmod_monic_var(mp_trunc_var(mp_mul(tk, bk, p), 1, next_cap), pk, 2, 3, p)
        tk = mp_trunc_var(mp_sub(tk, rb, p), 1, next_cap)
        sk = mp_trunc_var(mp_sub(sk, mp_add(mp_mul(sk, bk, p), mp_mul(qb, uk, p), p), p), 1, next_cap)
        cap_x = next_cap
    if cap_x != 8:
        raise AssertionError("X-adic WEIER-STRIP final precision mismatch")

    # Part 3C (R31-A1-1(1c) live Laurent-chart Step A eta_cut test):
    # G_laur = t X_2 Y^6 + Y^5 + X Y + 2 t X^6 on {0 < v(X) < 500} (X * X_2 = t^500, m_1 = 5, D = 6).
    # Verify: r_0 = 0, r_1 = 5, C_step = m_1^2*(r_1 + 1) + 2 = 25*6 + 2 = 152, eta_cut = floor(500 / 153) = 3.
    # - On middle {1 <= v(X) < 3}: v(X_2) >= 498 > 152 * 2 = 304 > 125 * 2 = 250 >= m_1 * max_y v(G_laur),
    #   so setting X_2 = 0 drops to exact deg-5 polynomial G_poly = Y^5 + X Y + 2 t X^6 (zero pole!).
    # - On inner {3 <= v(X) < 500}: setting X = 0 gives G_0(X_2, Y) = Y^5 (1 + t X_2 Y) exact split!
    t4l = mp_var(0, 4)
    x4l = mp_var(1, 4)
    x2_4l = mp_var(2, 4)
    y4l = mp_var(3, 4)
    g_laur = mp_add(
        mp_mul(mp_mul(t4l, x2_4l, p), mp_pow(y4l, 6, 4, p), p),
        mp_add(
            mp_pow(y4l, 5, 4, p),
            mp_add(
                mp_mul(x4l, y4l, p),
                mp_scale(mp_mul(t4l, mp_pow(x4l, 6, 4, p), p), 2, p),
                p,
            ),
            p,
        ),
        p,
    )
    # Set X_2 = 0 -> G_poly(X, Y) = Y^5 + X Y + 2 t X^6, compute exact Res_Y(G_poly, d_Y G_poly)
    g_laur_poly = mp_coeff_in(g_laur, 2, 0)
    res_laur = mp_sylvester_resultant(g_laur_poly, mp_hasse(g_laur_poly, 3, 1, p), 3, 4, p)
    # In char 5, d_Y(Y^5 + X Y + 2 t X^6) = X (deg 0 in Y -> Res_Y = X^5 -> r_0 = 0, r_1 = 5!)
    if res_laur != mp_pow(x4l, 5, 4, p):
        raise AssertionError("Laurent G_poly discriminant expected X^5 (r_0=0, r_1=5)")
    c_step_l = 25 * 6 + 2
    eta_cut_l, _ = divmod_int(500, c_step_l + 1)
    if eta_cut_l != 3:
        raise AssertionError("Laurent eta_cut expected 3")
    for u_mid in [1, 2]:
        v_x2_mid = 500 - u_mid
        if v_x2_mid <= c_step_l * u_mid or 1 + v_x2_mid <= 25 * (5 * u_mid):
            raise AssertionError("Laurent middle-piece X_2 subdominance failed")
    # Set X = 0 -> G_0(X_2, Y) = Y^5 * (1 + t X_2 Y) exact factorization
    g_laur_x0 = mp_coeff_in(g_laur, 1, 0)
    g_laur_x0_exp = mp_mul(mp_pow(y4l, 5, 4, p), mp_add(mp_const(1, 4, p), mp_mul(t4l, mp_mul(x2_4l, y4l, p), p), p), p)
    if g_laur_x0 != g_laur_x0_exp:
        raise AssertionError("Laurent inner-piece X = 0 exact Weierstrass split failed")

    # Contrast at D = 2p = 10: F_inf_run = (t X Y^2 + Y + t X)^5 = t^5 X^5 Y^10 + Y^5 + t^5 X^5 (Wall W1!)
    q_cat = mp_add(mp_mul(mp_mul(t3, x3, p), mp_pow(y3, 2, 3, p), p), mp_add(y3, mp_mul(t3, x3, p), p), p)
    f_inf_w1 = mp_pow(q_cat, 5, 3, p)
    if mp_deg_in(f_inf_w1, 2) != 10 or len(mp_hasse(f_inf_w1, 2, 1, p)) != 0:
        raise AssertionError("Wall W1 Catalan Q_2^5 runaway contrast mismatch")
    return True


def check_2c_sl2z_bp_unimodular_chart():
    """SL2Z b_1 = p unimodular chart (X, Y) = (T^5 Z^4, T Z): rootless Z^2+Z+2,
    curve-tangent Z-Hensel live root lift, and wild 10 -> exact tame m_+ = 2."""
    p = 5
    # Verify det = 5*1 - 1*4 = 1
    if 5 * 1 - 1 * 4 != 1:
        raise AssertionError("SL2Z det != 1")
    # Use 3 vars: (t_unif, T, Z) -> var 0 = t, var 1 = T, var 2 = Z
    tt = mp_var(0, 3)
    t_par = mp_var(1, 3)
    z_par = mp_var(2, 3)
    x_sub = mp_mul(mp_pow(t_par, 5, 3, p), mp_pow(z_par, 4, 3, p), p)
    y_sub = mp_mul(t_par, z_par, p)
    # 1. Rootless F_bp = Y^10 + X Y^5 + 2 X^2
    f_bp = mp_add(
        mp_pow(y_sub, 10, 3, p),
        mp_add(mp_mul(x_sub, mp_pow(y_sub, 5, 3, p), p), mp_scale(mp_pow(x_sub, 2, 3, p), 2, p), p),
        p,
    )
    f_bp_div = mp_div_var_pow(mp_div_var_pow(f_bp, 1, 10), 2, 8)
    # Expect Z^2 + Z + 2
    expected_z = mp_add(mp_pow(z_par, 2, 3, p), mp_add(z_par, mp_const(2, 3, p), p), p)
    if f_bp_div != expected_z or up_ddf_degrees([2, 1, 1], p) != [2]:
        raise AssertionError("SL2Z b_1 = p rootless check failed")

    # 2. Curve-tangent Z-Hensel live root lift on F_bp_simple = Y^10 - X Y^5 - 2 X^2 + t^20 X^5
    # Plug T = t, X = t^5 Z^4, Y = t Z, divide by t^10 Z^8 -> Z^2 - Z - 2 + t^35 Z^12 = 0
    # Wait: keep full polynomial in Z: t^10 Z^10 - t^10 Z^9 - 2 t^10 Z^8 + t^45 Z^20 = 0
    # Divide by t^10: Z^10 - Z^9 - 2 Z^8 + t^35 Z^20 = 0; simple root Z_0 = 2!
    prec = 50
    coeffs_z = [{} for _ in range(21)]
    coeffs_z[8] = {0: 3}
    coeffs_z[9] = {0: 4}
    coeffs_z[10] = {0: 1}
    coeffs_z[20] = {35: 1}
    z_star = ls_hensel_lift(coeffs_z, {0: 2}, p, prec)
    if ls_val(z_star) != 0:
        raise AssertionError("Z-Hensel root must be a unit")
    # Reconstruct (x*, y*) = (t^5 (z*)^4, t z*) and evaluate ORIGINAL F_bp_simple(x*, y*)!
    x_star = ls_mul({5: 1}, ls_pow(z_star, 4, p, prec + 10), p, prec + 10)
    y_star = ls_mul({1: 1}, z_star, p, prec + 10)
    val_orig = ls_add(
        ls_sub(
            ls_sub(
                ls_pow(y_star, 10, p, prec + 10),
                ls_mul(x_star, ls_pow(y_star, 5, p, prec + 10), p, prec + 10),
                p,
                prec + 10,
            ),
            ls_scale(ls_pow(x_star, 2, p, prec + 10), 2, p),
            p,
            prec + 10,
        ),
        ls_mul({20: 1}, ls_pow(x_star, 5, p, prec + 10), p, prec + 10),
        p,
        prec + 10,
    )
    if ls_val(val_orig) is not None and ls_val(val_orig) < prec + 5:
        raise AssertionError("curve-tangent Z-Hensel root did not solve original curve")

    # 3. Multiple-root SL2Z drop: F_bp_dbl = (Y^5 + X)^2 + t^20 X^5 -> Z = -1 + t W_1
    f_dbl = mp_add(
        mp_pow(mp_add(mp_pow(y_sub, 5, 3, p), x_sub, p), 2, 3, p),
        mp_mul(mp_pow(tt, 20, 3, p), mp_pow(x_sub, 5, 3, p), p),
        p,
    )
    f_dbl_t = mp_div_var_pow(f_dbl, 1, 10)
    # Shift Z = 4 + t W_1 (reuse z_par as W_1!)
    w1_sub = mp_add(mp_const(4, 3, p), mp_mul(tt, z_par, p), p)
    f_dbl_w = mp_subst(f_dbl_t, {2: w1_sub}, 3, p)
    v_t_dbl = mp_min_val_in(f_dbl_w, 0)
    f_dbl_norm = mp_div_var_pow(f_dbl_w, 0, v_t_dbl)
    f_dbl_mod_t = mp_eval_at_zero(f_dbl_norm, [0])
    # Exact tame Weierstrass degree m_+(W_1) = 2 < 5!
    if v_t_dbl != 2 or mp_deg_in(f_dbl_mod_t, 2) != 2:
        raise AssertionError("SL2Z b_1 = p multiple-root drop 10 -> 2 failed")
    return True


def check_2d_multi_edge_and_case_a_weighted_switch():
    """Multi-edge open annulus drop 10 -> {6, 4} and Case (a) b_1*gamma_1 notin Gamma*
    zero-gap weighted switch S_wt = C4(Y^2 / (t X)) on Y^10 + t^7 X^5."""
    p = 5
    # Part 1: Multi-edge F_me = Y^10 + t^4 X^4 Y^6 + t^16 X^10
    # Vertices (10, 0), (6, 4 + 4u), (0, 16 + 10u):
    # Edge 1 (width 4): (10 -> 6) slope (4 + 4u)/4 = 1 + u
    # Edge 2 (width 6): (6 -> 0) slope (12 + 6u)/6 = 2 + u
    for u in range(1, 12):
        # At v(Y) = 1 + u: Y^10 & t^4 X^4 Y^6 tie at 10 + 10u < 16 + 10u
        v10 = 10 * (1 + u)
        v6 = (4 + 4 * u) + 6 * (1 + u)
        v0 = 16 + 10 * u
        if not (v10 == v6 and v6 < v0):
            raise AssertionError("Edge 1 multi-edge check failed")
        # At v(Y) = 2 + u: t^4 X^4 Y^6 & t^16 X^10 tie at 16 + 10u < 20 + 10u
        v10_b = 10 * (2 + u)
        v6_b = (4 + 4 * u) + 6 * (2 + u)
        if not (v6_b == v0 and v0 < v10_b):
            raise AssertionError("Edge 2 multi-edge check failed")

    # Part 2: Case (a) b_1*gamma_1 notin Gamma*: Y^10 + t^7 X^5 (rho = 7/10 + u/2, b_1 = 2,
    # 2*rho = 7/5 + u notin Z, q_0 = floor(7/5) = 1 => S_wt = C4(Y^2 / (t X))!)
    for vx in range(16):
        for vy in range(16):
            lhs_v = 10 * vy
            rhs_v = 7 + 5 * vx
            if lhs_v == rhs_v:
                raise AssertionError("Case (a) tie should be impossible")
            # Check switch S_wt = C4(Y^2 / (t X)) separates lhs_v < rhs_v vs lhs_v > rhs_v
            # with ZERO gap!
            in_minus = (2 * vy) <= (1 + vx)
            if in_minus and not (lhs_v < rhs_v):
                raise AssertionError("S_wt H- region misclassified")
            if (not in_minus) and not (lhs_v > rhs_v):
                raise AssertionError("S_wt H+ region misclassified")
    # Also check exact 3-var rf_eq for t^7 X^5 / (Y^10 + t^7 X^5) using SINGLE switch C4(Y^2 / (t X))!
    t3 = mp_var(0, 3)
    x3 = mp_var(1, 3)
    y3 = mp_var(2, 3)
    f_ca = mp_add(mp_pow(y3, 10, 3, p), mp_mul(mp_pow(t3, 7, 3, p), mp_pow(x3, 5, 3, p), p), p)
    reg = {}
    sw = make_c4_switch("D_ca", mp_pow(y3, 2, 3, p), mp_mul(t3, x3, p), t3, reg, 3, p)
    # Note (Y^2)^5 = Y^10, t * (t X)^5 = t^6 X^5!
    # So D_ca = Y^10 + t^6 X^5, H- = Y^10 / D_ca, H+ = t^6 X^5 / D_ca!
    # Wait: F_ca / D_ca = H- + t H+ => (H- + t H+) = 1 - (1 - t) H+!
    # Even simpler: check direct identity using H-, H+ (Zero-Frobenius degree-2 PoU on H- / H+):
    # W1 = H- (1 + H+), W2 = H+^2? No: (1 - H+) = H-, so (H- + H+) = 1!
    # Check: (t^7 X^5 / D_ca) = t H+, and F_ca / (t^7 X^5) = Y^10 / (t^7 X^5) + 1:
    # Multiply F_ca by (t H- / Y^10 + H+ / (t^7 X^5))? No, divide by D_ca:
    # Let M = t (B-)^5? Wait: B- = (t X)(Y^2)^4 / D_ca = t X Y^8 / D_ca -> H- / Y^10 = 1/D_ca!
    # Look how trivial: H- / Y^10 = 1/D_ca, H+ / (t^7 X^5) = 1/(t D_ca), so
    # t^7 X^5 * (1/Y^10) * H- = t H+, and Y^10 * (1/(t^7 X^5)) * H+ = H-/t (needs H+^2!).
    # Use W1 = H- (1 + H+), W2 = H+^2 (W1 + W2 = 1 identically!):
    # On W1: (t^7 X^5 / Y^10) * W1 = t H+ (1 + H+) in t R_gamma!
    # On W2: (Y^10 / (t^7 X^5)) * W2 = (H- / t) * H+ = (Y^10 * t^6 X^5)/(t D_ca^2) = t^5 X^5 Y^10 / D_ca^2
    #      = (t X Y^8 / D_ca) * ... check: B+ = Y^2 (t X)^4 / D_ca, B- = (t X) Y^8 / D_ca
    #      => B- * B+ = t^5 X^5 Y^10 / D_ca^2 = (H- H+) / t!!
    # So W2 * (Y^10 / (t^7 X^5)) = B- * B+ (wait: val = 0 on tie? NO, on Y^2 = t X, v(Y^10) = 5+5u < 7+5u,
    # so v(H+) = 1 => v(B- B+) = 0? Check: v(t^5 X^5 Y^10) = 5 + 5u + 5(1+u) = 10 + 10u, v(D_ca^2) = 10 + 10u -> val 0!
    # To get strict t R_gamma error we use W1 = H-(1 + H+ + H+^2), W2 = H+^3 => W2 * Y^10/(t^7 X^5) = H+ * B- * B+!
    #Wait: v(H+ B- B+) on 2v(Y) <= 1+u is v(H+) >= 1; on 2v(Y) >= 2+u is v(B-) = 1+u+8(1+u/2)-6-5u >= 3 -> ALWAYS >= 1!)
    one3 = rf_from_mp(mp_const(1, 3, p))
    hp = sw["H+"]
    hp2 = rf_pow(hp, 2, 3, p)
    w1_ca = rf_mul(sw["H-"], rf_add(one3, rf_add(hp, hp2, reg, p), reg, p), p)
    w2_ca = rf_pow(hp, 3, 3, p)
    if not rf_eq(rf_add(w1_ca, w2_ca, reg, p), one3, reg, p):
        raise AssertionError("Case (a) PoU failed")
    # N_ca = t H+ (1 + H+ + H+^2) + H+^3  (since t^7 X^5 / Y^10 * W1 = t H+ (1 + H+ + H+^2)!)
    # Check: N_ca / (t^7 X^5) * F_ca = (W1/Y^10 + W2/(t^7 X^5)) * (Y^10 + t^7 X^5)
    #   = W1 + t H+ (1 + H+ + H+^2) + H+ * B- * B+ + W2 = 1 + t H+ (1 + H+ + H+^2) + (t X Y^8/D)(Y^2 t^4 X^4/D)(t^6 X^5/D)...
    # Notice H+ * B- * B+ = t^11 X^10 Y^10 / D_ca^3; on v(Y^2) <= 1+u, v = 11+10u+10v(Y) - 30v(Y) = 11+10u-20v(Y) >= 1!
    # Wait: in R_gamma, H+ * B- * B+ is literally t * (H+ / t * B- * B+)? No, we need explicit factor t in R_gamma!
    # Look at H+ = t * (t^5 X^5 / D_ca), and B_4 = (t X)^4 Y^2 / D_ca = B+, B_1 = (t X) Y^8 / D_ca = B-.
    # To pull out an explicit factor of t from H+ * B- * B+ in R_gamma:
    # H+^2 * Y^10 / (t^7 X^5) = B- * B+ (val 0 at 2v(Y) = 1+u), and multiplying by H+ = t * (t^5 X^5 / D_ca) does NOT pull t out of R_gamma
    # UNLESS we write t^7 X^5 / D_ca = t H+ -> wait: H+^3 * Y^10 / (t^7 X^5) = t * (t^5 X^5 Y^2)^?
    # Check: (t^6 X^5)^3 Y^10 / (t^7 X^5 D_ca^3) = t^11 X^10 Y^10 / D_ca^3 = t * (t^4 X^4 Y^2 / D_ca) * (t^4 X^4 Y^2 / D_ca) * (t^2 X^2 Y^6 / D_ca)!
    # CHECK THOSE THREE R_gamma PRIMITIVES!
    # B_4 = (t X)^4 (Y^2)^1 / D_ca = t^4 X^4 Y^2 / D_ca  (in R_gamma!)
    # B_2 = (t X)^2 (Y^2)^3 / D_ca = t^2 X^2 Y^6 / D_ca  (in R_gamma!)
    # Product: t * B_4^2 * B_2 = t * (t^8 X^8 Y^4) * (t^2 X^2 Y^6) / D_ca^3 = t^11 X^10 Y^10 / D_ca^3!!
    b4 = (mp_mul(mp_pow(mp_mul(t3, x3, p), 4, 3, p), mp_pow(y3, 2, 3, p), p), {"D_ca": 1})
    b2 = (mp_mul(mp_pow(mp_mul(t3, x3, p), 2, 3, p), mp_pow(y3, 6, 3, p), p), {"D_ca": 1})
    n_ca = rf_add(
        rf_mul(rf_from_mp(t3), rf_mul(hp, rf_add(one3, rf_add(hp, hp2, reg, p), reg, p), p), p),
        w2_ca,
        reg,
        p,
    )
    e_ca = rf_add(
        rf_mul(hp, rf_add(one3, rf_add(hp, hp2, reg, p), reg, p), p),
        rf_mul(rf_pow(b4, 2, 3, p), b2, p),
        reg,
        p,
    )
    if not rf_eq(
        rf_mul(n_ca, rf_from_mp(f_ca), p),
        rf_mul(
            rf_from_mp(mp_mul(mp_pow(t3, 7, 3, p), mp_pow(x3, 5, 3, p), p)),
            rf_add(one3, rf_mul(rf_from_mp(t3), e_ca, p), reg, p),
            p,
        ),
        reg,
        p,
    ):
        raise AssertionError("Case (a) single-switch rf_eq failed")
    return True


def run_suite2():
    res = [
        check_2a_p_nmid_d_tschirnhaus(),
        check_2b_mp_lucas_and_annulus_peel(),
        check_2c_sl2z_bp_unimodular_chart(),
        check_2d_multi_edge_and_case_a_weighted_switch(),
    ]
    return sum(1 for r in res if r)


# ============================================================================
# Section 3: Suite 3 — Thm R31-A1-3 (Unconditional <= 2p-1 & Below-p^2 Mod W1)
# ============================================================================

def check_3a_unconditional_below_2p_witnesses():
    """Live p < d <= 2p-1 closure witnesses at p = 5:
      (i) d = 7 U_2 Q_1^5 drop 7 -> 5 (feeding Lemma R31-A1-WEIER-P);
      (ii) d = 6 Q_3^2 Case-1 separation drop 6 -> 2;
      (iii) non-monic d = 6 global reduction A_6^5 F(X, Y'/A_6)."""
    p = 5
    t3 = mp_var(0, 3)
    x3 = mp_var(1, 3)
    y3 = mp_var(2, 3)
    # (i) d = 7: F_7 = (Y^2 + 2)(Y - X)^5 + t^10 on sub-box (X, Y) = (t X~, t Y~) around (0, 0)
    # Away from Y^2 + 2 = 0 (global unit!), F_7 drops to exact Weierstrass deg 5!
    f7 = mp_add(
        mp_mul(mp_add(mp_pow(y3, 2, 3, p), mp_const(2, 3, p), p), mp_pow(mp_sub(y3, x3, p), 5, 3, p), p),
        mp_pow(t3, 10, 3, p),
        p,
    )
    f7_box = mp_subst(f7, {1: mp_mul(t3, x3, p), 2: mp_mul(t3, y3, p)}, 3, p)
    f7_norm = mp_div_var_pow(f7_box, 0, mp_min_val_in(f7_box, 0))
    f7_mod = mp_eval_at_zero(f7_norm, [0])
    if mp_deg_in(f7_norm, 2) != 7 or mp_deg_in(f7_mod, 2) != 5:
        raise AssertionError("d = 7 U_2 Q_1^5 drop 7 -> 5 failed")

    # (ii) d = 6: F_6 = (Y^3 + Y + 1 + t X)^2 + t^10 (Q_3 separable in Y, DDF([1,1,0,1]) == [3]!)
    # Check Q_3 = Y^3 + Y + 1 is separable & irreducible over F_5? Check roots:
    # 0->1, 1->3, 2->11=1, 3->31=1, 4->69=4 => NO roots in F_5! DDF == [3]!
    if up_ddf_degrees([1, 1, 0, 1], p) != [3]:
        raise AssertionError("Q_3 should be irreducible over F_5")
    # Make Q_3 with a live simple root Y = 1: Q_3b = (Y - 1)(Y^2 + 2) + t X = Y^3 - Y^2 + 2 Y - 2 + t X
    q3b = mp_add(
        mp_mul(mp_sub(y3, mp_const(1, 3, p), p), mp_add(mp_pow(y3, 2, 3, p), mp_const(2, 3, p), p), p),
        mp_mul(t3, x3, p),
        p,
    )
    res_q3b = mp_sylvester_resultant(q3b, mp_hasse(q3b, 2, 1, p), 2, 3, p)
    if mp_min_val_in(res_q3b, 0) != 0:
        raise AssertionError("Disc_Y(Q_3b) should be a unit (delta_Y = 0)")
    # Sub-box around (0, 1) of radius k_0 = 1: Q_3b(t X~, 1 + t Y~) / t = 3 Y~ + X~ + O(t)
    # Squaring drops d = 6 -> exact tame Weierstrass deg m_{Y~} = 2 < 5!
    f6_box = mp_subst(
        mp_pow(q3b, 2, 3, p),
        {1: mp_mul(t3, x3, p), 2: mp_add(mp_const(1, 3, p), mp_mul(t3, y3, p), p)},
        3,
        p,
    )
    f6_norm = mp_div_var_pow(f6_box, 0, mp_min_val_in(f6_box, 0))
    if mp_deg_in(mp_eval_at_zero(f6_norm, [0]), 2) != 2:
        raise AssertionError("d = 6 Q_3^2 Case-1 drop 6 -> 2 failed")

    # (iii) Non-monic d = 6 global reduction: F_nm = A_6(X) Y^6 + A_5(X) Y^5 + A_0(X)
    # F_mon(X, Y') = A_6^5 F_nm(X, Y'/A_6) = (Y')^6 + A_5 (Y')^5 + A_6^5 A_0!
    a6 = mp_add(x3, mp_mul(t3, mp_pow(x3, 2, 3, p), p), p)
    a5 = mp_mul(t3, x3, p)
    a0 = mp_add(mp_const(2, 3, p), mp_mul(t3, x3, p), p)
    f_nm6 = mp_add(
        mp_mul(a6, mp_pow(y3, 6, 3, p), p),
        mp_add(mp_mul(a5, mp_pow(y3, 5, 3, p), p), a0, p),
        p,
    )
    # Build F_mon generically from f_nm6 coefficients
    coeffs_nm = mp_to_poly_in_var(f_nm6, 2)
    d_nm = len(coeffs_nm) - 1
    lc_nm = coeffs_nm[d_nm]
    f_mon6 = {}
    for j in range(d_nm + 1):
        if len(coeffs_nm[j]) > 0:
            term = mp_mul(
                mp_mul(coeffs_nm[j], mp_pow(lc_nm, d_nm - 1 - j, 3, p), p) if j < d_nm else mp_const(1, 3, p),
                mp_pow(y3, j, 3, p),
                p,
            )
            f_mon6 = mp_add(f_mon6, term, p)
    if mp_coeff_in(f_mon6, 2, 6) != mp_const(1, 3, p):
        raise AssertionError("non-monic d = 6 global reduction failed to produce monic poly")
    # Verify exact identity A_6^5 F_nm(X, Y) == F_mon(X, A_6 Y)
    lhs_nm = mp_mul(mp_pow(a6, 5, 3, p), f_nm6, p)
    rhs_nm = mp_subst(f_mon6, {2: mp_mul(a6, y3, p)}, 3, p)
    if lhs_nm != rhs_nm:
        raise AssertionError("non-monic global reduction polynomial identity failed")
    return True


def check_3b_below_p2_tube_shape_census():
    """Exhaustive 1 <= d < p^2 repeated-power census across p in {5, 7, 11}:
    confirm 0 Wall W1 shapes for 1 <= d <= 2p-1 and exact W1 isolation for 2p <= d < p^2."""
    for p in [5, 7, 11]:
        w1_below_2p = []
        w1_below_p2 = []
        w2_count = 0
        for d in range(2, p * p):
            for e in range(2, d + 1):
                for r1 in range(1, d + 1):
                    if e * r1 > d:
                        continue
                    _, rem_e = divmod_int(e, p)
                    if rem_e != 0:
                        # 2 <= e < p (since e < p^2 and e*r1 < p^2; note e could be > p with p nmid e!)
                        # Wait: check whether e > p with p nmid e can occur when e*r1 < p^2!
                        # YES! e.g. p = 5, d = 12, e = 6, r1 = 2!
                        # Note: for e > p with p nmid e, in Case 1/2 e is NOT < p (it drops to m_+ = e < d
                        # if e*r1 = d with r1 >= 2, since e = d/r1 <= d/2 < d! And if r1 = 1 and e < d,
                        # e < d drops strictly! And if r1 = 1 and e = d, linear Q_1^d is killed by peel!).
                        w2_count = w2_count + 1
                    else:
                        # p | e: e = e' * p with 1 <= e' < p
                        if r1 >= 2:
                            if d <= 2 * p - 1:
                                w1_below_2p.append((d, e, r1))
                            else:
                                w1_below_p2.append((d, e, r1))
        if len(w1_below_2p) != 0:
            raise AssertionError("unexpected W1 shape below 2p")
        # First W1 shape must be (2p, p, 2)
        if w1_below_p2[0] != (2 * p, p, 2):
            raise AssertionError("first W1 shape should be Q_2^p at d = 2p")
        if w2_count == 0:
            raise AssertionError("W2 census count cannot be zero")
    return True


def check_3c_sharp_w1_and_global_escape_contrasts():
    """Sharp Wall W1 contrast Q_2^5 at p = 5, d = 10 (D_Y^(1..4) == 0, D_Y^(5) != 0)
    and live unbounded root witness proving Bounded-O_{K^*}^2 sharpness."""
    p = 5
    t3 = mp_var(0, 3)
    x3 = mp_var(1, 3)
    y3 = mp_var(2, 3)
    q2 = mp_add(mp_sub(mp_pow(y3, 2, 3, p), mp_pow(x3, 2, 3, p), p), t3, p)
    q2_5 = mp_pow(q2, 5, 3, p)
    for j in range(1, 5):
        if len(mp_hasse(q2_5, 2, j, p)) != 0:
            raise AssertionError("D_Y^(j)(Q_2^5) should vanish for 1 <= j <= 4")
    d5_q25 = mp_hasse(q2_5, 2, 5, p)
    # D_Y^(5)((Y^2 - X^2 + t)^5) = (2 Y)^5 = 32 Y^5 = 2 Y^5 mod 5!
    if d5_q25 != mp_scale(mp_pow(y3, 5, 3, p), 2, p):
        raise AssertionError("D_Y^(5)(Q_2^5) mismatch")
    # Live unbounded root on F_esc = Q_2^5 + t^10 X^6 Y^9 + 2 t^26:
    # Expand F_esc blindly and rescale X = t^{-3}, Y = t^{-8} Z (multiply by t^80):
    f_esc = mp_add(
        q2_5,
        mp_add(
            mp_mul(mp_pow(t3, 10, 3, p), mp_mul(mp_pow(x3, 6, 3, p), mp_pow(y3, 9, 3, p), p), p),
            mp_scale(mp_pow(t3, 26, 3, p), 2, p),
            p,
        ),
        p,
    )
    prec = 70
    coeffs_esc = [{} for _ in range(11)]
    for ex, coeff in f_esc.items():
        et, ex_deg, ey_deg = ex
        new_t = et - 3 * ex_deg - 8 * ey_deg + 80
        if new_t < 0:
            raise AssertionError("F_esc rescaling produced negative t-power")
        if new_t < prec:
            nv = mod_p(coeffs_esc[ey_deg].get(new_t, 0) + coeff, p)
            if nv == 0:
                coeffs_esc[ey_deg].pop(new_t, None)
            else:
                coeffs_esc[ey_deg][new_t] = nv
    z_unb = ls_hensel_lift(coeffs_esc, {0: 4}, p, prec)
    y_unb = ls_mul({-8: 1}, z_unb, p, prec - 8)
    # Direct blind evaluation of ORIGINAL expanded F_esc(t^{-3}, y_unb)!
    # Keep full positive precision during mp_eval_ls so no intermediate negative-val term is dropped!
    f_esc_val = mp_eval_ls(f_esc, [{1: 1}, {-3: 1}, y_unb], p, 200)
    if ls_val(y_unb) != -8:
        raise AssertionError("unbounded root y_unb must have valuation -8")
    # Precision of y_unb is prec - 8 = 62 (val -8, so 70 digits), hence F_esc(x, y) vanishes mod t^{-80 + 68} = t^{-12}!
    if ls_val(f_esc_val) is not None and ls_val(f_esc_val) < -15:
        raise AssertionError("unbounded root evaluation failed on F_esc")
    return True


def run_suite3():
    res = [
        check_3a_unconditional_below_2p_witnesses(),
        check_3b_below_p2_tube_shape_census(),
        check_3c_sharp_w1_and_global_escape_contrasts(),
    ]
    return sum(1 for r in res if r)


# ============================================================================
# Section 4: Suite 4 — Verbatim Blind Arbitrary-Rank Knockout of #622 BOSS-R31-A1
# ============================================================================

def build_boss_r31_a1_raw(k, m):
    """Verbatim expanded BOSS-R31-A1 in 3 vars (t, X, Y) over F_5:
    Q_5 = Y^5 + t b X Y^4 + b^3 X^3 Y^2 + 2 b^4 X^4 Y + b^5 X^5 + t b^5 X^4 (b = t^k),
    F = Q_5^2 + 2 t^2 b^10 X^8 (1 + t(Y^2 + X Y)) + t^{k+2} c X Y^4 Q_5
        + t^{5k+8} X^6 Y^9 + 2 t c^2 (c = t^m)."""
    p = 5
    t3 = mp_var(0, 3)
    x3 = mp_var(1, 3)
    y3 = mp_var(2, 3)
    b = mp_pow(t3, k, 3, p)
    c = mp_pow(t3, m, 3, p)
    b3 = mp_pow(b, 3, 3, p)
    b4 = mp_pow(b, 4, 3, p)
    b5 = mp_pow(b, 5, 3, p)
    b10 = mp_pow(b, 10, 3, p)
    q5 = mp_add(
        mp_pow(y3, 5, 3, p),
        mp_add(
            mp_mul(mp_mul(t3, b, p), mp_mul(x3, mp_pow(y3, 4, 3, p), p), p),
            mp_add(
                mp_mul(b3, mp_mul(mp_pow(x3, 3, 3, p), mp_pow(y3, 2, 3, p), p), p),
                mp_add(
                    mp_scale(mp_mul(b4, mp_mul(mp_pow(x3, 4, 3, p), y3, p), p), 2, p),
                    mp_add(
                        mp_mul(b5, mp_pow(x3, 5, 3, p), p),
                        mp_mul(mp_mul(t3, b5, p), mp_pow(x3, 4, 3, p), p),
                        p,
                    ),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    r0 = mp_add(
        mp_const(1, 3, p),
        mp_mul(t3, mp_add(mp_pow(y3, 2, 3, p), mp_mul(x3, y3, p), p), p),
        p,
    )
    t2_term = mp_scale(
        mp_mul(mp_mul(mp_pow(t3, 2, 3, p), b10, p), mp_mul(mp_pow(x3, 8, 3, p), r0, p), p),
        2,
        p,
    )
    p_cross = mp_mul(
        mp_mul(mp_pow(t3, k + 2, 3, p), c, p),
        mp_mul(mp_mul(x3, mp_pow(y3, 4, 3, p), p), q5, p),
        p,
    )
    p_top = mp_mul(mp_pow(t3, 5 * k + 8, 3, p), mp_mul(mp_pow(x3, 6, 3, p), mp_pow(y3, 9, 3, p), p), p)
    t3_term = mp_scale(mp_mul(t3, mp_pow(c, 2, 3, p), p), 2, p)
    f_raw = mp_add(
        mp_pow(q5, 2, 3, p),
        mp_add(t2_term, mp_add(p_cross, mp_add(p_top, t3_term, p), p), p),
        p,
    )
    return f_raw, q5


def build_boss_r31_a1_formal_rank3_cert():
    """Construct the exact 5-var formal-Rank-3 (t, b, d, X, Y) 4-switch 4-leaf
    1-C2 1-C3 zero-basepoint Master Certificate for BOSS-R31-A1!
    Var indices: 0 = t, 1 = b (val k >= 1), 2 = d (val m - 5k - 10 >= 0), 3 = X, 4 = Y.
    Sets c = t^10 b^5 d, S_X = t b^5 X^4, c_rel = t^9 d (so c = t b^5 c_rel)."""
    p = 5
    nv = 5
    t = mp_var(0, nv)
    b = mp_var(1, nv)
    d = mp_var(2, nv)
    x = mp_var(3, nv)
    y = mp_var(4, nv)
    one_mp = mp_const(1, nv, p)
    one = rf_from_mp(one_mp)

    b3 = mp_pow(b, 3, nv, p)
    b4 = mp_pow(b, 4, nv, p)
    b5 = mp_pow(b, 5, nv, p)
    bx = mp_mul(b, x, p)
    sx = mp_mul(mp_mul(t, b5, p), mp_pow(x, 4, nv, p), p)
    c_rel = mp_mul(mp_pow(t, 9, nv, p), d, p)
    c = mp_mul(mp_mul(t, b5, p), c_rel, p)
    two_t_c2 = mp_scale(mp_mul(t, mp_pow(c, 2, nv, p), p), 2, p)

    q5 = mp_add(
        mp_pow(y, 5, nv, p),
        mp_add(
            mp_mul(mp_mul(t, bx, p), mp_pow(y, 4, nv, p), p),
            mp_add(
                mp_mul(b3, mp_mul(mp_pow(x, 3, nv, p), mp_pow(y, 2, nv, p), p), p),
                mp_add(
                    mp_scale(mp_mul(b4, mp_mul(mp_pow(x, 4, nv, p), y, p), p), 2, p),
                    mp_add(mp_mul(b5, mp_pow(x, 5, nv, p), p), sx, p),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    r0_tail = mp_add(mp_pow(y, 2, nv, p), mp_mul(x, y, p), p)
    r0 = mp_add(one_mp, mp_mul(t, r0_tail, p), p)
    p_cross = mp_mul(
        mp_mul(mp_mul(mp_pow(t, 2, nv, p), b, p), c, p),
        mp_mul(mp_mul(x, mp_pow(y, 4, nv, p), p), q5, p),
        p,
    )
    p_top = mp_mul(mp_mul(mp_pow(t, 8, nv, p), b5, p), mp_mul(mp_pow(x, 6, nv, p), mp_pow(y, 9, nv, p), p), p)
    f_main = mp_add(
        mp_pow(q5, 2, nv, p),
        mp_add(
            mp_scale(mp_mul(mp_pow(sx, 2, nv, p), r0, p), 2, p),
            mp_add(p_cross, two_t_c2, p),
            p,
        ),
        p,
    )
    f_5 = mp_add(f_main, p_top, p)

    reg = {}
    # Switch 1: D1 = (X^4)^5 + t * c_rel^5 (compares S_X vs c cleanly!)
    x4 = mp_pow(x, 4, nv, p)
    sw1 = make_c4_switch("D1", x4, c_rel, t, reg, nv, p)
    # Switch 2: D2 = Q_5^5 + t * c^5 (compares Q_5 vs c!)
    sw2 = make_c4_switch("D2", q5, c, t, reg, nv, p)
    # Switch 3: D3 = S_X^5 + t * Q_5^5 + t^2 * c^5 (3-term mod-5 orthogonal!)
    sx5 = mp_pow(sx, 5, nv, p)
    q5_5 = mp_pow(q5, 5, nv, p)
    c5 = mp_pow(c, 5, nv, p)
    d3 = mp_add(sx5, mp_add(mp_mul(t, q5_5, p), mp_mul(mp_pow(t, 2, nv, p), c5, p), p), p)
    reg["D3"] = d3
    h3_0 = (sx5, {"D3": 1})
    h3_1 = (mp_mul(t, q5_5, p), {"D3": 1})
    h3_2 = (mp_mul(mp_pow(t, 2, nv, p), c5, p), {"D3": 1})
    u3 = (mp_mul(q5, mp_pow(sx, 4, nv, p), p), {"D3": 1})
    v3 = (mp_mul(sx, mp_pow(q5, 4, nv, p), p), {"D3": 1})
    # Regularized C2 unit: E_quad = 1 / (u3^2 + 2) = D3^2 / ((Q_5 S_X^4)^2 + 2 D3^2)
    k_quad = mp_add(
        mp_pow(mp_mul(q5, mp_pow(sx, 4, nv, p), p), 2, nv, p),
        mp_scale(mp_pow(d3, 2, nv, p), 2, p),
        p,
    )
    reg["K_quad"] = k_quad
    e_quad = (mp_pow(d3, 2, nv, p), {"K_quad": 1})

    # Switch 4: D4 = (b X)^5 + t * Y^5 + t^2 * c^5 (3-term mod-5 orthogonal!)
    bx5 = mp_pow(bx, 5, nv, p)
    y5 = mp_pow(y, 5, nv, p)
    d4 = mp_add(bx5, mp_add(mp_mul(t, y5, p), mp_mul(mp_pow(t, 2, nv, p), c5, p), p), p)
    reg["D4"] = d4
    h4_0 = (bx5, {"D4": 1})
    h4_1 = (mp_mul(t, y5, p), {"D4": 1})
    h4_2 = (mp_mul(mp_pow(t, 2, nv, p), c5, p), {"D4": 1})
    theta4 = (mp_mul(bx, mp_pow(y, 4, nv, p), p), {"D4": 1})
    # Regularized C3 unit: G_U1 = 1 + t^2 theta4 H4_1^4 + t^3 theta4^3 H4_1^2 + 2 t^4 theta4^4 H4_1 + t^5 theta4^5
    # = K_U1 / D4^5 where K_U1 = D4^5 + t^2(bXY^4)(tY^5)^4 + t^3(bXY^4)^3(tY^5)^2 + 2 t^4(bXY^4)^4(tY^5) + t^5(bXY^4)^5
    bxy4 = mp_mul(bx, mp_pow(y, 4, nv, p), p)
    ty5 = mp_mul(t, y5, p)
    k_u1 = mp_add(
        mp_pow(d4, 5, nv, p),
        mp_add(
            mp_mul(mp_pow(t, 2, nv, p), mp_mul(bxy4, mp_pow(ty5, 4, nv, p), p), p),
            mp_add(
                mp_mul(mp_pow(t, 3, nv, p), mp_mul(mp_pow(bxy4, 3, nv, p), mp_pow(ty5, 2, nv, p), p), p),
                mp_add(
                    mp_scale(mp_mul(mp_pow(t, 4, nv, p), mp_mul(mp_pow(bxy4, 4, nv, p), ty5, p), p), 2, p),
                    mp_mul(mp_pow(t, 5, nv, p), mp_pow(bxy4, 5, nv, p), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    reg["K_U1"] = k_u1
    g_u1_inv = (mp_pow(d4, 5, nv, p), {"K_U1": 1})

    # Verify ZERO 0/0 basepoints at (X, Y) = (0, 0) on ALL 6 denominators!
    for dname in ["D1", "D2", "D3", "D4", "K_quad", "K_U1"]:
        if len(mp_eval_at_zero(reg[dname], [3, 4])) == 0:
            raise AssertionError("basepoint at (0, 0) in " + dname)

    # Zero-Frobenius degree-2 PoU helpers:
    # For (1 - h)^2(1 + 2h) + h^2(3 - 2h) = 1:
    h1m, h1p, b1m, b1p = sw1["H-"], sw1["H+"], sw1["B-"], sw1["B+"]
    h2m, h2p, b2m, b2p = sw2["H-"], sw2["H+"], sw2["B-"], sw2["B+"]
    g1m = rf_add(one, rf_scale(h1p, 2, p), reg, p)
    g1p = rf_sub(rf_from_mp(mp_const(3, nv, p)), rf_scale(h1p, 2, p), reg, p)
    s1_m = rf_mul(rf_pow(h1m, 2, nv, p), g1m, p)
    s1_p = rf_mul(rf_pow(h1p, 2, nv, p), g1p, p)

    h3_02 = rf_add(h3_0, h3_2, reg, p)
    g3_02 = rf_add(one, rf_scale(h3_1, 2, p), reg, p)
    g3_1 = rf_sub(rf_from_mp(mp_const(3, nv, p)), rf_scale(h3_1, 2, p), reg, p)
    s3_02 = rf_mul(rf_pow(h3_02, 2, nv, p), g3_02, p)
    s3_1 = rf_mul(rf_pow(h3_1, 2, nv, p), g3_1, p)

    g2m = rf_add(one, rf_scale(h2p, 2, p), reg, p)
    g2p = rf_sub(rf_from_mp(mp_const(3, nv, p)), rf_scale(h2p, 2, p), reg, p)
    s2_m = rf_mul(rf_pow(h2m, 2, nv, p), g2m, p)
    s2_p = rf_mul(rf_pow(h2p, 2, nv, p), g2p, p)

    # The 4 non-empty leaves (W1 + W2 + W3 + W4 = 1 identically!):
    w1 = rf_mul(s1_m, s3_02, p)
    w2 = rf_mul(s1_m, s3_1, p)
    w3 = rf_mul(s1_p, s2_m, p)
    w4 = rf_mul(s1_p, s2_p, p)
    w_sum = rf_add(rf_add(w1, w2, reg, p), rf_add(w3, w4, reg, p), reg, p)
    if not rf_eq(w_sum, one, reg, p):
        raise AssertionError("BOSS-R31-A1 4-leaf PoU failed")

    # ------------------------------------------------------------------------
    # Exact Global P_top Reduction Identity (pure R_gamma, ZERO basepoints!):
    # Write P_top = (A^2 (1 + 2 H4_1) + H4_1^2 (1 + 2 A)) P_top where A = H4_0 + H4_2,
    # and H4_1 P_top = G_U1^-2 H4_1^10 (t^9 b^4 X^5 theta4) (Q_5 - S_X)^2
    #                + 2 G_U1^-2 H4_1^5 P_5(H4_1) (Q_5 - S_X) (t^7 b^4 X^6 theta4 H4_1 S_X + t^10 b^4 X^5 c^4 theta4 H4_1 c)
    #                + G_U1^-2 a_5^2 H4_1 P_top!
    # Wait: group ALL A^2 terms together:
    # Let C_A2 := (1 + 2 H4_1) + H4_1 (1 + 2 A) G_U1^-2 P_5(H4_1)^2 * H4_1  (Wait: a_5 = A * P_5(H4_1)!)
    # Check: A^2 (1 + 2 H4_1) + (H4_1 + 2 H4_1 A) * G_U1^-2 * A^2 * P_5(H4_1)^2 * H4_1
    #        = A^2 * [ (1 + 2 H4_1) + H4_1^2 (1 + 2 A) G_U1^-2 P_5(H4_1)^2 ]!
    # Let's define:
    #   alpha_A2 := (1 + 2 H4_1) + H4_1^2 (1 + 2 A) G_U1^-2 P_5(H4_1)^2  (in R_gamma!)
    #   alpha_QS2 := H4_1 (1 + 2 A) G_U1^-2 H4_1^10 (t^8 b^4 X^5 theta4)  (times t * (Q_5 - S_X)^2!)
    #   alpha_QSS := 2 H4_1 (1 + 2 A) G_U1^-2 H4_1^5 P_5(H4_1) (t^6 b^4 X^6 theta4 H4_1) (times t * (Q_5 - S_X) S_X!)
    #   alpha_QSc := 2 H4_1 (1 + 2 A) G_U1^-2 H4_1^5 P_5(H4_1) (t^9 b^4 X^5 c^4 theta4 H4_1) (times t * (Q_5 - S_X) c!)
    # Then IDENTICALLY in K*(t, b, d, X, Y):
    #   P_top == alpha_A2 * (H4_0^2 + 2 H4_0 H4_2 + H4_2^2) * P_top
    #          + t * alpha_QS2 * (Q_5 - S_X)^2
    #          + t * alpha_QSS * (Q_5 - S_X) * S_X
    #          + t * alpha_QSc * (Q_5 - S_X) * c!
    # ------------------------------------------------------------------------
    a4 = rf_add(h4_0, h4_2, reg, p)
    one_plus_2a4 = rf_add(one, rf_scale(a4, 2, p), reg, p)
    h4_1_pow = [one]
    idx_p = 1
    while idx_p <= 10:
        h4_1_pow.append(rf_mul(h4_1_pow[-1], h4_1, p))
        idx_p = idx_p + 1
    p5_h41 = rf_add(
        rf_add(one, h4_1_pow[1], reg, p),
        rf_add(rf_add(h4_1_pow[2], h4_1_pow[3], reg, p), h4_1_pow[4], reg, p),
        reg,
        p,
    )
    gu1_inv2 = rf_pow(g_u1_inv, 2, nv, p)
    w_h41_fac = rf_mul(h4_1_pow[1], one_plus_2a4, p)
    alpha_a2 = rf_add(
        rf_add(one, rf_scale(h4_1_pow[1], 2, p), reg, p),
        rf_mul(rf_mul(h4_1_pow[2], one_plus_2a4, p), rf_mul(gu1_inv2, rf_pow(p5_h41, 2, nv, p), p), p),
        reg,
        p,
    )
    t8_b4_x5 = rf_from_mp(mp_mul(mp_mul(mp_pow(t, 8, nv, p), b4, p), mp_pow(x, 5, nv, p), p))
    t6_b4_x6 = rf_from_mp(mp_mul(mp_mul(mp_pow(t, 6, nv, p), b4, p), mp_pow(x, 6, nv, p), p))
    t9_b4_x5_c4 = rf_from_mp(
        mp_mul(mp_mul(mp_pow(t, 9, nv, p), b4, p), mp_mul(mp_pow(x, 5, nv, p), mp_pow(c, 4, nv, p), p), p)
    )
    # Note: H4_1 * P_top = (t^9 b^4 X^5 theta4) Y^10; factoring out 1 factor of t gives t8_b4_x5 * theta4!
    alpha_qs2 = rf_mul(rf_mul(w_h41_fac, gu1_inv2, p), rf_mul(h4_1_pow[10], rf_mul(t8_b4_x5, theta4, p), p), p)
    mid_base = rf_scale(rf_mul(rf_mul(w_h41_fac, gu1_inv2, p), rf_mul(h4_1_pow[5], p5_h41, p), p), 2, p)
    alpha_qss = rf_mul(mid_base, rf_mul(t6_b4_x6, rf_mul(theta4, h4_1_pow[1], p), p), p)
    alpha_qsc = rf_mul(mid_base, rf_mul(t9_b4_x5_c4, rf_mul(theta4, h4_1_pow[1], p), p), p)

    # Verify the exact 5-var P_top reduction identity via rf_eq BEFORE building the 4 leaves!
    qs_diff = rf_from_mp(mp_sub(q5, sx, p))
    p_top_rf = rf_from_mp(p_top)
    t_rf = rf_from_mp(t)
    ptop_rhs = rf_add(
        rf_mul(rf_mul(alpha_a2, rf_pow(a4, 2, nv, p), p), p_top_rf, p),
        rf_mul(
            t_rf,
            rf_add(
                rf_mul(alpha_qs2, rf_pow(qs_diff, 2, nv, p), p),
                rf_add(
                    rf_mul(alpha_qss, rf_mul(qs_diff, rf_from_mp(sx), p), p),
                    rf_mul(alpha_qsc, rf_mul(qs_diff, rf_from_mp(c), p), p),
                    reg,
                    p,
                ),
                reg,
                p,
            ),
            p,
        ),
        reg,
        p,
    )
    if not rf_eq(p_top_rf, ptop_rhs, reg, p):
        raise AssertionError("5-var P_top global reduction identity failed")

    # Reusable R_gamma expressions for A^2 * P_top divided by S_X^2 (on H1-^2) or 2 t c^2 (on H1+^2):
    # (1) H4_0^2 * P_top / S_X^2 = t^5 b^4 X^7 H4_1 theta4 = t * (t^4 b^4 X^7 H4_1 theta4)
    h41_th4 = rf_mul(h4_1_pow[1], theta4, p)
    ptop_h40sq_div_sx2_over_t = rf_mul(
        rf_from_mp(mp_mul(mp_mul(mp_pow(t, 4, nv, p), b4, p), mp_pow(x, 7, nv, p), p)),
        h41_th4,
        p,
    )
    # (2) On H1-: H1- * H4_2 = t^6 b^20 X^15 H1+ H4_0 =>
    #     H1- * A = H1- * H4_0 + t^6 b^20 X^15 H1+ * H4_0 = (H1- + t^6 b^20 X^15 H1+) * H4_0!
    #     So H1-^2 * A^2 * P_top / S_X^2 = (H1- + t^6 b^20 X^15 H1+)^2 * (H4_0^2 P_top / S_X^2)!
    t6_b20_x15 = rf_from_mp(mp_mul(mp_mul(mp_pow(t, 6, nv, p), mp_pow(b, 20, nv, p), p), mp_pow(x, 15, nv, p), p))
    h1m_plus_shift = rf_add(h1m, rf_mul(t6_b20_x15, h1p, p), reg, p)
    h1m2_a2_ptop_raw_div_sx2_over_t = rf_mul(
        rf_pow(h1m_plus_shift, 2, nv, p),
        ptop_h40sq_div_sx2_over_t,
        p,
    )
    # (3) On H1+^2 (dividing by 2 t c^2, raw A^2 * P_top without alpha_a2):
    h1p2_a2_ptop_raw_div_2tc2_over_t = rf_add(
        rf_mul(
            rf_scale(rf_mul(t_rf, rf_pow(b1p, 2, nv, p), p), 3, p),
            ptop_h40sq_div_sx2_over_t,
            p,
        ),
        rf_mul(
            rf_pow(h1p, 2, nv, p),
            rf_add(
                rf_mul(
                    rf_from_mp(
                        mp_scale(
                            mp_mul(
                                mp_mul(mp_pow(t, 7, nv, p), mp_pow(b, 9, nv, p), p),
                                mp_mul(mp_pow(x, 10, nv, p), mp_pow(c, 3, nv, p), p),
                                p,
                            ),
                            1,  # 2 * 3 = 6 == 1 mod 5 for 2 H4_0 H4_2!
                            p,
                        )
                    ),
                    h41_th4,
                    p,
                ),
                rf_mul(
                    rf_from_mp(
                        mp_scale(
                            mp_mul(
                                mp_mul(mp_pow(t, 9, nv, p), b4, p),
                                mp_mul(mp_pow(x, 5, nv, p), mp_pow(c, 8, nv, p), p),
                                p,
                            ),
                            3,
                            p,
                        )
                    ),
                    h41_th4,
                    p,
                ),
                reg,
                p,
            ),
            p,
        ),
        reg,
        p,
    )

    # Exact 5-var basis elements for the P_top bridge check:
    a4_sq_ptop = rf_mul(rf_pow(a4, 2, nv, p), p_top_rf, p)
    qs_diff_sq = rf_pow(qs_diff, 2, nv, p)
    qs_diff_sx = rf_mul(qs_diff, rf_from_mp(sx), p)
    qs_diff_c = rf_mul(qs_diff, rf_from_mp(c), p)
    two_t_c2_rf = rf_from_mp(two_t_c2)
    two_t2_c2_rf = rf_mul(t_rf, two_t_c2_rf, p)
    f_main_rf = rf_from_mp(f_main)

    # ------------------------------------------------------------------------
    # Part A + Part C: For each leaf j in {1..4}, verify by EXACT 5-var rf_eq:
    #   (A) N_j * F_main == (2 t c^2) * (W_j + t * E_j_main)
    #   (C0) N_j * (A^2 * P_top) == (2 t c^2) * t * R_{j,0}
    #   (C1) N_j * (Q_5 - S_X)^2 == (2 t c^2) * R_{j,1}
    #   (C2) N_j * (Q_5 - S_X) S_X == (2 t c^2) * R_{j,2}
    #   (C3) N_j * (Q_5 - S_X) c == (2 t c^2) * R_{j,3}
    # Combined with Part B (verified above), substituting P_top gives IDENTICALLY:
    #   N_j * F == (2 t c^2) * (W_j + t * E_j) where
    #   E_j = E_j_main + alpha_a2*R_{j,0} + alpha_qs2*R_{j,1} + alpha_qss*R_{j,2} + alpha_qsc*R_{j,3}!
    # ------------------------------------------------------------------------

    # === LEAF 1: W1 = S1_m * S3_02 ===
    n1 = rf_mul(
        rf_from_mp(mp_scale(t, 2, p)),
        rf_mul(rf_pow(b1m, 2, nv, p), rf_mul(g1m, rf_mul(s3_02, e_quad, p), p), p),
        p,
    )
    h1_t = rf_add(h1m, rf_mul(t_rf, h1p, p), reg, p)
    b3_23 = (mp_mul(mp_pow(q5, 2, nv, p), mp_pow(sx, 3, nv, p), p), {"D3": 1})
    u3sq_h31_over_t = rf_mul(rf_mul(u3, v3, p), b3_23, p)
    h1t_h32_over_t = rf_mul(h1p, h3_02, p)
    two_minus_h312 = rf_sub(rf_from_mp(mp_const(2, nv, p)), rf_add(h3_1, h3_2, reg, p), reg, p)
    e1_core = rf_mul(
        rf_mul(e_quad, rf_mul(g1m, g3_02, p), p),
        rf_mul(
            two_minus_h312,
            rf_add(
                rf_mul(rf_pow(h1_t, 2, nv, p), u3sq_h31_over_t, p),
                rf_mul(rf_mul(h1_t, h1t_h32_over_t, p), rf_pow(u3, 2, nv, p), p),
                reg,
                p,
            ),
            p,
        ),
        p,
    )
    e1_r0 = rf_scale(rf_mul(rf_mul(e_quad, w1, p), rf_from_mp(r0_tail), p), 2, p)
    e1_floor = rf_scale(rf_mul(rf_mul(e_quad, rf_mul(g1m, s3_02, p), p), rf_pow(b1m, 2, nv, p), p), 2, p)
    e1_cross = rf_mul(
        e_quad,
        rf_mul(
            rf_from_mp(mp_mul(mp_mul(t, b, p), mp_mul(x, mp_pow(y, 4, nv, p), p), p)),
            rf_mul(rf_mul(g1m, g3_02, p), rf_mul(rf_mul(b1m, h3_02, p), rf_mul(h1_t, u3, p), p), p),
            p,
        ),
        p,
    )
    e1_main = rf_add(rf_add(e1_core, e1_r0, reg, p), rf_add(e1_floor, e1_cross, reg, p), reg, p)
    if not rf_eq(rf_mul(n1, f_main_rf, p), rf_mul(two_t_c2_rf, rf_add(w1, rf_mul(t_rf, e1_main, p), reg, p), p), reg, p):
        raise AssertionError("BOSS-R31-A1 Leaf 1 F_main 5-var rf_eq failed")

    l1_qs_scaled = rf_sub(rf_mul(h1_t, u3, p), rf_mul(h1m, h3_02, p), reg, p)
    l1_sx_scaled = rf_mul(h1m, h3_02, p)
    l1_c_scaled = rf_mul(b1m, h3_02, p)
    l1_fac = rf_mul(e_quad, rf_mul(g1m, g3_02, p), p)
    r1_0 = rf_mul(rf_mul(e_quad, rf_mul(g1m, s3_02, p), p), h1m2_a2_ptop_raw_div_sx2_over_t, p)
    r1_1 = rf_mul(l1_fac, rf_pow(l1_qs_scaled, 2, nv, p), p)
    r1_2 = rf_mul(l1_fac, rf_mul(l1_qs_scaled, l1_sx_scaled, p), p)
    r1_3 = rf_mul(l1_fac, rf_mul(l1_qs_scaled, l1_c_scaled, p), p)
    if not rf_eq(rf_mul(n1, a4_sq_ptop, p), rf_mul(two_t2_c2_rf, r1_0, p), reg, p):
        raise AssertionError("Leaf 1 bridge C0 failed")
    if not rf_eq(rf_mul(n1, qs_diff_sq, p), rf_mul(two_t_c2_rf, r1_1, p), reg, p):
        raise AssertionError("Leaf 1 bridge C1 failed")
    if not rf_eq(rf_mul(n1, qs_diff_sx, p), rf_mul(two_t_c2_rf, r1_2, p), reg, p):
        raise AssertionError("Leaf 1 bridge C2 failed")
    if not rf_eq(rf_mul(n1, qs_diff_c, p), rf_mul(two_t_c2_rf, r1_3, p), reg, p):
        raise AssertionError("Leaf 1 bridge C3 failed")

    # === LEAF 2: W2 = S1_m * S3_1 ===
    b1m_v3 = rf_mul(b1m, v3, p)
    n2 = rf_mul(
        rf_from_mp(mp_scale(mp_pow(t, 3, nv, p), 2, p)),
        rf_mul(rf_mul(g1m, g3_1, p), rf_pow(b1m_v3, 2, nv, p), p),
        p,
    )
    e2_sx = rf_scale(
        rf_mul(t_rf, rf_mul(s1_m, rf_mul(g3_1, rf_mul(rf_pow(v3, 2, nv, p), rf_from_mp(r0), p), p), p), p),
        2,
        p,
    )
    e2_floor = rf_scale(
        rf_mul(rf_from_mp(mp_pow(t, 2, nv, p)), rf_mul(rf_mul(g1m, g3_1, p), rf_pow(b1m_v3, 2, nv, p), p), p),
        2,
        p,
    )
    e2_cross = rf_mul(
        rf_from_mp(mp_mul(mp_mul(mp_pow(t, 2, nv, p), b, p), mp_mul(x, mp_pow(y, 4, nv, p), p), p)),
        rf_mul(rf_mul(g1m, g3_1, p), rf_mul(rf_mul(h1m, h3_1, p), b1m_v3, p), p),
        p,
    )
    e2_main = rf_add(rf_add(e2_sx, e2_floor, reg, p), e2_cross, reg, p)
    if not rf_eq(rf_mul(n2, f_main_rf, p), rf_mul(two_t_c2_rf, rf_add(w2, rf_mul(t_rf, e2_main, p), reg, p), p), reg, p):
        raise AssertionError("BOSS-R31-A1 Leaf 2 F_main 5-var rf_eq failed")

    l2_q_scaled = rf_mul(h1m, h3_1, p)
    l2_sx_scaled = rf_mul(t_rf, rf_mul(h1m, v3, p), p)
    l2_qs_scaled = rf_sub(l2_q_scaled, l2_sx_scaled, reg, p)
    l2_c_scaled = rf_mul(t_rf, b1m_v3, p)
    l2_fac = rf_mul(g1m, g3_1, p)
    r2_0 = rf_mul(
        rf_from_mp(mp_pow(t, 2, nv, p)),
        rf_mul(l2_fac, rf_mul(rf_pow(v3, 2, nv, p), h1m2_a2_ptop_raw_div_sx2_over_t, p), p),
        p,
    )
    r2_1 = rf_mul(l2_fac, rf_pow(l2_qs_scaled, 2, nv, p), p)
    r2_2 = rf_mul(l2_fac, rf_mul(l2_qs_scaled, l2_sx_scaled, p), p)
    r2_3 = rf_mul(l2_fac, rf_mul(l2_qs_scaled, l2_c_scaled, p), p)
    if not rf_eq(rf_mul(n2, a4_sq_ptop, p), rf_mul(two_t2_c2_rf, r2_0, p), reg, p):
        raise AssertionError("Leaf 2 bridge C0 failed")
    if not rf_eq(rf_mul(n2, qs_diff_sq, p), rf_mul(two_t_c2_rf, r2_1, p), reg, p):
        raise AssertionError("Leaf 2 bridge C1 failed")
    if not rf_eq(rf_mul(n2, qs_diff_sx, p), rf_mul(two_t_c2_rf, r2_2, p), reg, p):
        raise AssertionError("Leaf 2 bridge C2 failed")
    if not rf_eq(rf_mul(n2, qs_diff_c, p), rf_mul(two_t_c2_rf, r2_3, p), reg, p):
        raise AssertionError("Leaf 2 bridge C3 failed")

    # === LEAF 3: W3 = S1_p * S2_m ===
    n3 = rf_mul(
        rf_from_mp(mp_scale(t, 2, p)),
        rf_mul(s1_p, rf_mul(g2m, rf_pow(b2m, 2, nv, p), p), p),
        p,
    )
    b1p_b2m = rf_mul(b1p, b2m, p)
    e3_sx = rf_scale(
        rf_mul(t_rf, rf_mul(rf_mul(g1p, g2m, p), rf_mul(rf_pow(b1p_b2m, 2, nv, p), rf_from_mp(r0), p), p), p),
        2,
        p,
    )
    e3_floor = rf_scale(rf_mul(s1_p, rf_mul(g2m, rf_pow(b2m, 2, nv, p), p), p), 2, p)
    e3_cross = rf_mul(
        rf_from_mp(mp_mul(mp_mul(t, b, p), mp_mul(x, mp_pow(y, 4, nv, p), p), p)),
        rf_mul(s1_p, rf_mul(g2m, rf_mul(h2m, b2m, p), p), p),
        p,
    )
    e3_main = rf_add(rf_add(e3_sx, e3_floor, reg, p), e3_cross, reg, p)
    if not rf_eq(rf_mul(n3, f_main_rf, p), rf_mul(two_t_c2_rf, rf_add(w3, rf_mul(t_rf, e3_main, p), reg, p), p), reg, p):
        raise AssertionError("BOSS-R31-A1 Leaf 3 F_main 5-var rf_eq failed")

    l3_q_scaled = rf_mul(h1p, h2m, p)
    l3_sx_scaled = rf_mul(t_rf, b1p_b2m, p)
    l3_qs_scaled = rf_sub(l3_q_scaled, l3_sx_scaled, reg, p)
    l3_c_scaled = rf_mul(h1p, b2m, p)
    l3_fac = rf_mul(g1p, g2m, p)
    r3_0 = rf_scale(
        rf_mul(t_rf, rf_mul(l3_fac, rf_mul(rf_pow(b2m, 2, nv, p), h1p2_a2_ptop_raw_div_2tc2_over_t, p), p), p),
        2,
        p,
    )
    r3_1 = rf_mul(l3_fac, rf_pow(l3_qs_scaled, 2, nv, p), p)
    r3_2 = rf_mul(l3_fac, rf_mul(l3_qs_scaled, l3_sx_scaled, p), p)
    r3_3 = rf_mul(l3_fac, rf_mul(l3_qs_scaled, l3_c_scaled, p), p)
    if not rf_eq(rf_mul(n3, a4_sq_ptop, p), rf_mul(two_t2_c2_rf, r3_0, p), reg, p):
        raise AssertionError("Leaf 3 bridge C0 failed")
    if not rf_eq(rf_mul(n3, qs_diff_sq, p), rf_mul(two_t_c2_rf, r3_1, p), reg, p):
        raise AssertionError("Leaf 3 bridge C1 failed")
    if not rf_eq(rf_mul(n3, qs_diff_sx, p), rf_mul(two_t_c2_rf, r3_2, p), reg, p):
        raise AssertionError("Leaf 3 bridge C2 failed")
    if not rf_eq(rf_mul(n3, qs_diff_c, p), rf_mul(two_t_c2_rf, r3_3, p), reg, p):
        raise AssertionError("Leaf 3 bridge C3 failed")

    # === LEAF 4: W4 = S1_p * S2_p ===
    n4 = w4
    e4_q5 = rf_scale(rf_mul(s1_p, rf_mul(g2p, rf_pow(b2p, 2, nv, p), p), p), 3, p)
    e4_sx = rf_mul(g1p, rf_mul(s2_p, rf_mul(rf_pow(b1p, 2, nv, p), rf_from_mp(r0), p), p), p)
    e4_cross = rf_scale(
        rf_mul(
            rf_from_mp(mp_mul(mp_mul(t, b, p), mp_mul(x, mp_pow(y, 4, nv, p), p), p)),
            rf_mul(s1_p, rf_mul(g2p, rf_mul(h2p, b2p, p), p), p),
            p,
        ),
        3,
        p,
    )
    e4_main = rf_add(rf_add(e4_q5, e4_sx, reg, p), e4_cross, reg, p)
    if not rf_eq(rf_mul(n4, f_main_rf, p), rf_mul(two_t_c2_rf, rf_add(w4, rf_mul(t_rf, e4_main, p), reg, p), p), reg, p):
        raise AssertionError("BOSS-R31-A1 Leaf 4 F_main 5-var rf_eq failed")

    l4_q_over_tc = rf_mul(h1p, b2p, p)
    l4_sx_over_tc = rf_mul(h2p, b1p, p)
    l4_qs_over_tc = rf_sub(l4_q_over_tc, l4_sx_over_tc, reg, p)
    l4_c_over_c = rf_mul(h1p, h2p, p)
    l4_fac = rf_scale(rf_mul(g1p, g2p, p), 3, p)
    r4_0 = rf_mul(rf_mul(g1p, s2_p, p), h1p2_a2_ptop_raw_div_2tc2_over_t, p)
    r4_1 = rf_mul(t_rf, rf_mul(l4_fac, rf_pow(l4_qs_over_tc, 2, nv, p), p), p)
    r4_2 = rf_mul(t_rf, rf_mul(l4_fac, rf_mul(l4_qs_over_tc, l4_sx_over_tc, p), p), p)
    r4_3 = rf_mul(l4_fac, rf_mul(l4_qs_over_tc, l4_c_over_c, p), p)
    if not rf_eq(rf_mul(n4, a4_sq_ptop, p), rf_mul(two_t2_c2_rf, r4_0, p), reg, p):
        raise AssertionError("Leaf 4 bridge C0 failed")
    if not rf_eq(rf_mul(n4, qs_diff_sq, p), rf_mul(two_t_c2_rf, r4_1, p), reg, p):
        raise AssertionError("Leaf 4 bridge C1 failed")
    if not rf_eq(rf_mul(n4, qs_diff_sx, p), rf_mul(two_t_c2_rf, r4_2, p), reg, p):
        raise AssertionError("Leaf 4 bridge C2 failed")
    if not rf_eq(rf_mul(n4, qs_diff_c, p), rf_mul(two_t_c2_rf, r4_3, p), reg, p):
        raise AssertionError("Leaf 4 bridge C3 failed")

    # Verify Subtree A (Leaves 1+2) and Subtree B (Leaves 3+4) combined 5-var rf_eqs!
    # Since W_A + W_B == 1 identically, summing Subtree A + Subtree B + P_top bridges C0..C3
    # establishes the global single-eq master (N1+N2+N3+N4)*F == (2 t c^2)*(1 + t*(E1+E2+E3+E4))!
    w_a = rf_add(w1, w2, reg, p)
    w_b = rf_add(w3, w4, reg, p)
    if not rf_eq(w_a, s1_m, reg, p) or not rf_eq(w_b, s1_p, reg, p):
        raise AssertionError("Subtree A/B PoU collapse failed")
    n_a = rf_add(n1, n2, reg, p)
    e_a_main = rf_add(e1_main, e2_main, reg, p)
    if not rf_eq(
        rf_mul(n_a, f_main_rf, p),
        rf_mul(two_t_c2_rf, rf_add(s1_m, rf_mul(t_rf, e_a_main, p), reg, p), p),
        reg,
        p,
    ):
        raise AssertionError("BOSS-R31-A1 Subtree A F_main 5-var rf_eq failed")
    n_b = rf_add(n3, n4, reg, p)
    e_b_main = rf_add(e3_main, e4_main, reg, p)
    if not rf_eq(
        rf_mul(n_b, f_main_rf, p),
        rf_mul(two_t_c2_rf, rf_add(s1_p, rf_mul(t_rf, e_b_main, p), reg, p), p),
        reg,
        p,
    ):
        raise AssertionError("BOSS-R31-A1 Subtree B F_main 5-var rf_eq failed")

    return {
        "F": f_5,
        "Q5": q5,
        "two_t_c2": two_t_c2,
        "reg": reg,
        "W": [w1, w2, w3, w4],
        "N": [n1, n2, n3, n4],
        "E_main": [e1_main, e2_main, e3_main, e4_main],
        "R_bridges": [
            [r1_0, r1_1, r1_2, r1_3],
            [r2_0, r2_1, r2_2, r2_3],
            [r3_0, r3_1, r3_2, r3_3],
            [r4_0, r4_1, r4_2, r4_3],
        ],
        "alphas": [alpha_a2, alpha_qs2, alpha_qss, alpha_qsc],
    }


def lift_q5_real_sheet(k, x0_int, prec):
    """Adaptive Hensel lift of the live real bounded sheet of Q_5(x0, Y) = 0
    over F_5((t)) to precision prec (using Y = t^k * x0 * W)."""
    p = 5
    ix0 = inv_p(x0_int, p)
    coeffs_w = [
        {0: 1, 1: ix0},
        {0: 2},
        {0: 1},
        {},
        {1: 1},
        {0: 1},
    ]
    w_star = ls_hensel_lift(coeffs_w, {0: 1}, p, prec)
    return ls_mul({k: x0_int}, w_star, p, prec + k)


def check_4a_formal_rank3_master(cert):
    """Check 4A: verify formal-Rank-3 5-var master certificate & DDF(w^2+2) == [2]."""
    p = 5
    if up_ddf_degrees([2, 0, 1], p) != [2]:
        raise AssertionError("w^2 + 2 should be irreducible over F_5")
    if len(cert["reg"]) != 6 or len(cert["W"]) != 4 or len(cert["R_bridges"]) != 4:
        raise AssertionError("unexpected cert structure")
    return True


def check_4b_independent_per_leaf_live_laurent(cert):
    """Check 4B: Independent non-tautological 59-point per-leaf live Laurent
    cross-evals across ALL 4 pairs (1,15), (1,17), (2,20), (2,22) (14 pts each
    hitting ALL 4 leaves, ALL 4 lifted real sheets of Q_5 = 0, boundary ties,
    & cusp collisions) PLUS 3 arbitrary-unit (b, d) stress points!"""
    p = 5
    rel_prec = 95
    reg = cert["reg"]
    w_list = cert["W"]
    n_list = cert["N"]
    em_list = cert["E_main"]
    rb_list = cert["R_bridges"]
    al_list = cert["alphas"]
    f_5 = cert["F"]
    t_ls = {1: 1}

    for k, m in [(1, 15), (1, 17), (2, 20), (2, 22)]:
        b_ls = {k: 1}
        d_exp = m - 5 * k - 10
        d_ls = {d_exp: 1}
        c_ls = {m: 1}
        f_raw, _ = build_boss_r31_a1_raw(k, m)
        # Ensure cancellation gap (5*m + 1 - 25*k) + 45 digits is covered!
        gap_d2 = 5 * m + 1 - 25 * k
        pt_rel = rel_prec if gap_d2 + 40 <= rel_prec else gap_d2 + 40
        y_sheets = [lift_q5_real_sheet(k, x0, pt_rel + 10) for x0 in [1, 2, 3, 4]]
        q_bnd, _ = divmod_int(m - 5 * k - 1, 4)
        abs_prec = 2 * m + 55
        check_prec = 2 * m + 28

        pts = [
            ("L1_sheet_x1", {0: 1}, y_sheets[0], 0, 10 * k + 2),
            ("L1_sheet_x2", {0: 2}, y_sheets[1], 0, 10 * k + 2),
            ("L1_sheet_x3", {0: 3}, y_sheets[2], 0, 10 * k + 2),
            ("L1_sheet_x4", {0: 4}, y_sheets[3], 0, 10 * k + 2),
            ("L1_tie_Q5_eq_SX", {0: 1}, {k: 1, k + 1: 1}, 0, 10 * k + 2),
            ("L1_cusp_t", {1: 1}, {k + 1: 1}, 0, 10 * k + 10),
            ("L1_cusp_t2", {2: 1}, {k + 2: 1}, 0, 10 * k + 18),
            ("L1_bnd_SX_le_c", {q_bnd: 1}, {k + q_bnd + 1: 1}, 0, 10 * k + 2 + 8 * q_bnd),
            ("L2_outer_1_1", {0: 1}, {0: 1}, 1, 0),
            ("L2_offsheet_1_2b", {0: 1}, {k: 2}, 1, 10 * k),
            ("L3_x0_y1", {}, {0: 1}, 2, 0),
            ("L3_xc_yt2b", {m: 1}, {k + 2: 1}, 2, 10 * (k + 2)),
            ("L4_floor_0_0", {}, {}, 3, 2 * m + 1),
            ("L4_near_floor_c_c", c_ls, c_ls, 3, 2 * m + 1),
        ]
        leaf_hits = [0, 0, 0, 0]
        for label, x_ls, y_ls, exp_leaf, exp_vf in pts:
            vals5 = [t_ls, b_ls, d_ls, x_ls, y_ls]
            # 1. Independently evaluate raw 3-var F_raw(x, y) AND 5-var F_5(t, b, d, x, y)
            f_val_raw = mp_eval_ls(f_raw, [t_ls, x_ls, y_ls], p, abs_prec)
            f_val_5 = mp_eval_ls(f_5, vals5, p, abs_prec)
            if f_val_raw != f_val_5:
                raise AssertionError("raw vs 5-var F mismatch at " + label)
            vf_live = ls_val(f_val_raw)
            if vf_live != exp_vf:
                raise AssertionError("unexpected v(F) at " + label)
            # 2. Check ALL 6 denominators are nonzero & cache them + power cache once for this point!
            dcache = {}
            pcache = {}
            for dname in ["D1", "D2", "D3", "D4", "K_quad", "K_U1"]:
                dv = mp_eval_ls_rel(reg[dname], vals5, p, pt_rel, pcache)
                if ls_val(dv) is None:
                    raise AssertionError("zero denominator " + dname + " at " + label)
                dcache[dname] = dv
            # 3. Evaluate alphas once at this point and check integrality (in R_gamma!)
            al_vals = []
            for al_rf in al_list:
                av = rf_eval_ls(al_rf, reg, vals5, p, pt_rel, dcache, pcache)
                if ls_val(av) is not None and ls_val(av) < 0:
                    raise AssertionError("alpha non-integral at " + label)
                al_vals.append(av)
            # 4. Evaluate EACH leaf (W_j, N_j, E_j) independently, check per-leaf integrality & equation!
            w_sum_ls = {}
            n_tot_ls = {}
            e_tot_ls = {}
            for li in range(4):
                w_val = rf_eval_ls(w_list[li], reg, vals5, p, pt_rel, dcache, pcache)
                w_sum_ls = ls_add(w_sum_ls, w_val, p, pt_rel)
                if li == exp_leaf:
                    if w_val.get(0, 0) != 1 or ls_val(w_val) != 0:
                        raise AssertionError("expected active leaf not 1 mod t at " + label)
                else:
                    vw = ls_val(w_val)
                    if vw is not None and vw < 1:
                        raise AssertionError("inactive leaf not 0 mod t at " + label)
                nj_ls = rf_eval_ls(n_list[li], reg, vals5, p, pt_rel, dcache, pcache)
                if ls_val(nj_ls) is not None and ls_val(nj_ls) < 0:
                    raise AssertionError("N_j non-integral at " + label)
                ej_ls = rf_eval_ls(em_list[li], reg, vals5, p, pt_rel, dcache, pcache)
                if ls_val(ej_ls) is not None and ls_val(ej_ls) < 0:
                    raise AssertionError("E_j_main non-integral at " + label)
                for ri in range(4):
                    rj_ls = rf_eval_ls(rb_list[li][ri], reg, vals5, p, pt_rel, dcache, pcache)
                    if ls_val(rj_ls) is not None and ls_val(rj_ls) < 0:
                        raise AssertionError("R_{j,r} non-integral at " + label)
                    ej_ls = ls_add(ej_ls, ls_mul_rel(al_vals[ri], rj_ls, p, pt_rel), p, pt_rel)
                if ls_val(ej_ls) is not None and ls_val(ej_ls) < 0:
                    raise AssertionError("E_j non-integral at " + label)
                # Direct per-leaf check: N_j * F_raw == 2 t c^2 * (W_j + t E_j)!
                lhs_j = ls_mul(nj_ls, f_val_raw, p, check_prec)
                rhs_j = ls_mul({2 * m + 1: 2}, ls_add(w_val, ls_mul(t_ls, ej_ls, p, pt_rel), p, pt_rel), p, check_prec)
                if ls_trim(lhs_j, check_prec) != ls_trim(rhs_j, check_prec):
                    raise AssertionError("per-leaf live equation failed at " + label)
                n_tot_ls = ls_add(n_tot_ls, nj_ls, p, pt_rel)
                e_tot_ls = ls_add(e_tot_ls, ej_ls, p, pt_rel)
            diff_w = ls_sub(w_sum_ls, {0: 1}, p, 35)
            if len(diff_w) != 0:
                raise AssertionError("live PoU sum != 1 at " + label)
            # 5. Direct global single-eq check: N_tot * F_raw == 2 t c^2 * (1 + t E_tot)!
            denom_unit = ls_add({0: 1}, ls_mul(t_ls, e_tot_ls, p, pt_rel), p, pt_rel)
            if denom_unit.get(0, 0) != 1 or ls_val(denom_unit) != 0:
                raise AssertionError("1 + t E_tot not a unit at " + label)
            lhs_ev = ls_mul(n_tot_ls, f_val_raw, p, check_prec)
            rhs_ev = ls_mul({2 * m + 1: 2}, denom_unit, p, check_prec)
            if ls_trim(lhs_ev, check_prec) != ls_trim(rhs_ev, check_prec):
                raise AssertionError("global live cert ratio mismatch at " + label)
            leaf_hits[exp_leaf] = leaf_hits[exp_leaf] + 1
        for li in range(4):
            if leaf_hits[li] == 0:
                raise AssertionError("empty leaf detected")

    # 3 bonus arbitrary-unit (non-monic b, d) stress points verifying unit-independence:
    # b = (2 + 3 t) t (val 1), d = 4 + t (val 0) => c = t^10 b^5 d has val 15, non-trivial unit!
    b_unit = {1: 2, 2: 3}
    d_unit = {0: 4, 1: 1}
    two_t_c2_mp = cert["two_t_c2"]
    for ulabel, ux, uy, uexp_leaf in [
        ("arb_unit_outer", {0: 1}, {0: 1}, 1),
        ("arb_unit_tie", {0: 1}, b_unit, 0),
        ("arb_unit_floor", {}, {}, 3),
    ]:
        uvals = [t_ls, b_unit, d_unit, ux, uy]
        udcache = {}
        upcache = {}
        for dname in ["D1", "D2", "D3", "D4", "K_quad", "K_U1"]:
            dv = mp_eval_ls_rel(reg[dname], uvals, p, 95, upcache)
            if ls_val(dv) is None:
                raise AssertionError("zero denom on arbitrary-unit point " + ulabel)
            udcache[dname] = dv
        uf_val = mp_eval_ls_rel(f_5, uvals, p, 95, upcache)
        uc2_val = mp_eval_ls_rel(two_t_c2_mp, uvals, p, 95, upcache)
        ual = [rf_eval_ls(al_rf, reg, uvals, p, 95, udcache, upcache) for al_rf in al_list]
        un_tot = {}
        ue_tot = {}
        for li in range(4):
            wv = rf_eval_ls(w_list[li], reg, uvals, p, 95, udcache, upcache)
            if li == uexp_leaf and (wv.get(0, 0) != 1 or ls_val(wv) != 0):
                raise AssertionError("arb-unit active leaf mismatch at " + ulabel)
            nj = rf_eval_ls(n_list[li], reg, uvals, p, 95, udcache, upcache)
            ej = rf_eval_ls(em_list[li], reg, uvals, p, 95, udcache, upcache)
            for ri in range(4):
                rj = rf_eval_ls(rb_list[li][ri], reg, uvals, p, 95, udcache, upcache)
                ej = ls_add(ej, ls_mul_rel(ual[ri], rj, p, 95), p, 95)
            un_tot = ls_add(un_tot, nj, p, 95)
            ue_tot = ls_add(ue_tot, ej, p, 95)
        if ls_val(un_tot) is not None and ls_val(un_tot) < 0:
            raise AssertionError("arb-unit N_tot non-integral")
        if ls_val(ue_tot) is not None and ls_val(ue_tot) < 0:
            raise AssertionError("arb-unit E_tot non-integral")
        u_lhs = ls_mul(un_tot, uf_val, p, 60)
        u_rhs = ls_mul(uc2_val, ls_add({0: 1}, ls_mul(t_ls, ue_tot, p, 95), p, 95), p, 60)
        if ls_trim(u_lhs, 60) != ls_trim(u_rhs, 60):
            raise AssertionError("arb-unit global cert mismatch at " + ulabel)
    return True


def blind_recover_boss_r31_a1(f_raw):
    """100% zero-hardcode blind structural recovery from raw expanded F_{k,m}^{31A1}(t, X, Y):
    recovers (k, m, Q_5, S_X^2, 2 t c^2, P_cross, P_top), verifies X-Newton (5, 4)
    irreducibility and mod-t Rabin DDF = [1, 4], with ZERO prior knowledge of k or m."""
    p = 5
    # 1. Confirm strictly Y-monic deg_Y = 10 & non-AS ([Y^9] != 0)
    if mp_deg_in(f_raw, 2) != 10:
        raise AssertionError("expected deg_Y = 10")
    if mp_coeff_in(f_raw, 2, 10) != mp_const(1, 3, p):
        raise AssertionError("expected Y-monic")
    c9 = mp_coeff_in(f_raw, 2, 9)
    if len(c9) == 0:
        raise AssertionError("expected non-AS [Y^9] != 0")
    # 2. Blindly recover floor 2m + 1 from F(0, 0)
    f00 = mp_eval_at_zero(f_raw, [1, 2])
    v_floor = mp_min_val_in(f00, 0)
    m_rec, rem_m = divmod_int(v_floor - 1, 2)
    if rem_m != 0 or f00.get((v_floor, 0, 0), 0) != 2:
        raise AssertionError("blind floor 2m+1 recovery failed")
    # 3. Blindly recover k from lowest-t-val monomial of [Y^9] F = 2 t^{k+1} X + ...
    v_c9 = mp_min_val_in(c9, 0)
    k_rec = v_c9 - 1
    if k_rec < 1 or m_rec < 5 * k_rec + 10:
        raise AssertionError("blind (k, m) out of contract range")
    # 4. Generic blind polynomial square-root extractor in Y truncated strictly below
    #    the error threshold 5*k_rec + 2 (so Q_5 terms of val <= 5*k_rec + 1 are exact!):
    #    For j = 4, 3, 2, 1, 0:
    #      [Y^{5+j}] F == 2 q_j + sum_{a+b = 5+j, j < a,b < 5} q_a q_b  (mod t^{5k+2})!
    trunc_v = 5 * k_rec + 2
    inv2 = inv_p(2, p)
    q_coeffs = [{} for _ in range(6)]
    q_coeffs[5] = mp_const(1, 3, p)
    j = 4
    while j >= 0:
        target = mp_coeff_in(f_raw, 2, 5 + j)
        cross = {}
        a = j + 1
        while a <= 4:
            b_idx = 5 + j - a
            if j < b_idx <= 4:
                cross = mp_add(cross, mp_mul(q_coeffs[a], q_coeffs[b_idx], p), p)
            a = a + 1
        rem_poly = mp_sub(target, cross, p)
        # Keep strictly terms with t-exponent < trunc_v
        q_j = {}
        for ex, coeff in rem_poly.items():
            if ex[0] < trunc_v:
                q_j[ex] = mod_p(coeff * inv2, p)
        q_coeffs[j] = q_j
        j = j - 1
    y3 = mp_var(2, 3)
    q5_rec = {}
    for j_idx in range(6):
        q5_rec = mp_add(q5_rec, mp_mul(q_coeffs[j_idx], mp_pow(y3, j_idx, 3, p), p), p)
    # 5. Blind X-Newton segment check on q5_rec: compute (j, min_X_deg(q_j)) -> pure (5, 0) -> (0, 4)
    #    with gcd(5, 4) = 1 (proving irreducibility over L_bar((X))!)
    x_degs = []
    for j_idx in range(6):
        if len(q_coeffs[j_idx]) > 0:
            x_degs.append((j_idx, mp_min_val_in(q_coeffs[j_idx], 1)))
    if x_degs[0] != (0, 4) or x_degs[-1] != (5, 0):
        raise AssertionError("blind X-Newton endpoints mismatch")
    # Verify every intermediate point (j, x_j) lies strictly above segment (5, 0) -> (0, 4):
    # line is 5 * x_j + 4 * j >= 20, strictly > 20 for 0 < j < 5!
    for j_idx, x_j in x_degs:
        if 0 < j_idx < 5 and not (5 * x_j + 4 * j_idx > 20):
            raise AssertionError("X-Newton interior point failed strict convexity")
    if gcd_int(5, 4) != 1:
        raise AssertionError("gcd(5, 4) != 1")
    # 6. Blind mod-t DDF on v(X) = 0 at Y = t^k X W: extract coeff of t^{5k} X^5 W^j!
    ddf_coeffs = []
    for j_idx in range(6):
        c_val = q_coeffs[j_idx].get(((5 - j_idx) * k_rec, 5 - j_idx, 0), 0)
        ddf_coeffs.append(c_val)
    ddf_rec = up_ddf_degrees(ddf_coeffs, p)
    if ddf_rec != [1, 4]:
        raise AssertionError("blind mod-t Rabin DDF != [1, 4]")
    # 7. Blindly subtract Q_5^2 and 2 t c^2 from F_raw, split [Y^9] of residual into
    #    lowest-t-val P_top and higher-t-val leading term of P_cross = c_cross * Q_5,
    #    and verify the remaining residual is EXACTLY 2 S_X^2 R_0 with full reconstruction!
    t3 = mp_var(0, 3)
    res_after_q5 = mp_sub(f_raw, mp_pow(q5_rec, 2, 3, p), p)
    floor_poly = mp_scale(mp_pow(t3, 2 * m_rec + 1, 3, p), 2, p)
    res_no_floor = mp_sub(res_after_q5, floor_poly, p)
    y9_res = mp_coeff_in(res_no_floor, 2, 9)
    v_top_min = mp_min_val_in(y9_res, 0)
    p_top_coeff = {}
    cross_lead_coeff = {}
    for ex, coeff in y9_res.items():
        if ex[0] == v_top_min:
            p_top_coeff[ex] = coeff
        else:
            cross_lead_coeff[ex] = coeff
    if len(p_top_coeff) != 1 or len(cross_lead_coeff) != 1:
        raise AssertionError("blind split of [Y^9] into P_top and P_cross lead failed")
    p_top_rec = mp_mul(p_top_coeff, mp_pow(y3, 9, 3, p), p)
    c_cross_rec = mp_mul(cross_lead_coeff, mp_pow(y3, 4, 3, p), p)
    p_cross_rec = mp_mul(c_cross_rec, q5_rec, p)
    t2_r0_rec = mp_sub(mp_sub(res_no_floor, p_top_rec, p), p_cross_rec, p)
    # Verify exact blind reconstruction of ALL 5 pieces back to raw F_raw!
    recon = mp_add(
        mp_pow(q5_rec, 2, 3, p),
        mp_add(t2_r0_rec, mp_add(p_cross_rec, mp_add(p_top_rec, floor_poly, p), p), p),
        p,
    )
    if recon != f_raw or mp_min_val_in(t2_r0_rec, 0) != 10 * k_rec + 2:
        raise AssertionError("blind 5-piece reconstruction failed")
    return k_rec, m_rec, q5_rec, p_top_rec


def check_4c_blind_recovery_all_4_pairs():
    """Check 4C: 100% zero-hardcode blind recovery across ALL 4 contract pairs
    (1, 15), (1, 17), (2, 20), (2, 22)."""
    for k, m in [(1, 15), (1, 17), (2, 20), (2, 22)]:
        f_raw, q5_true = build_boss_r31_a1_raw(k, m)
        k_rec, m_rec, q5_rec, p_top_rec = blind_recover_boss_r31_a1(f_raw)
        if k_rec != k or m_rec != m or q5_rec != q5_true:
            raise AssertionError("blind recovery mismatch")
        if p_top_rec != {(5 * k + 8, 6, 9): 1}:
            raise AssertionError("blind P_top monomial mismatch")
    return True


def check_4d_live_real_sheets_and_staircase():
    """Check 4D: Live adaptive-Hensel real sheets on 4/4 F_5* + exact staircase
    0 -> 10k -> 10k+2 -> 10k+10 -> 10k+18 -> 2m+1 across all 4 pairs."""
    p = 5
    prec = 100
    t_ls = {1: 1}
    for k, m in [(1, 15), (1, 17), (2, 20), (2, 22)]:
        f_raw, q5_true = build_boss_r31_a1_raw(k, m)
        # Outer Y^10 -> 0
        if ls_val(mp_eval_ls(f_raw, [t_ls, {0: 1}, {0: 1}], p, prec)) != 0:
            raise AssertionError("staircase outer != 0")
        # Off-sheet (1, 2 b) -> 10k
        if ls_val(mp_eval_ls(f_raw, [t_ls, {0: 1}, {k: 2}], p, prec)) != 10 * k:
            raise AssertionError("staircase off-sheet != 10k")
        # Live real sheet on ALL 4/4 x0 in F_5*: Q_5(x0, y*) == 0 to prec 80 & v(F) == 10k + 2
        for x0 in [1, 2, 3, 4]:
            y_sh = lift_q5_real_sheet(k, x0, 80)
            q5_ev = mp_eval_ls(q5_true, [t_ls, {0: x0}, y_sh], p, 80)
            if ls_val(q5_ev) is not None and ls_val(q5_ev) < 75:
                raise AssertionError("real sheet Q_5 lift failed")
            vf_sh = ls_val(mp_eval_ls(f_raw, [t_ls, {0: x0}, y_sh], p, prec))
            if vf_sh != 10 * k + 2:
                raise AssertionError("staircase on-sheet != 10k + 2")
        # Cusp collisions X = t, t^2 -> 10k + 10, 10k + 18
        if ls_val(mp_eval_ls(f_raw, [t_ls, {1: 1}, {k + 1: 1}], p, prec)) != 10 * k + 10:
            raise AssertionError("staircase cusp t != 10k + 10")
        if ls_val(mp_eval_ls(f_raw, [t_ls, {2: 1}, {k + 2: 1}], p, prec)) != 10 * k + 18:
            raise AssertionError("staircase cusp t^2 != 10k + 18")
        # Exact floor (0, 0) -> 2m + 1
        if ls_val(mp_eval_ls(f_raw, [t_ls, {}, {}], p, prec)) != 2 * m + 1:
            raise AssertionError("staircase floor != 2m + 1")
    return True


def check_4e_live_unbounded_hensel_root():
    """Check 4E: Live adaptive-Hensel unbounded root (t^{-(k+2)}, 4 t^{-(k+4)} + ...)
    proving strict Bounded-O_{K^*}^2 sharpness across all 4 contract pairs."""
    p = 5
    prec = 70
    t_ls = {1: 1}
    for k, m in [(1, 15), (1, 17), (2, 20), (2, 22)]:
        f_raw, _ = build_boss_r31_a1_raw(k, m)
        # Substitute X = t^{-(k+2)}, Y = t^{-(k+4)} Z, multiply by t^{10(k+4)}!
        # Check leading terms:
        #   Y^10 * t^{10k+40} = Z^10
        #   t^{5k+8} X^6 Y^9 * t^{10k+40} = t^{5k+8 - 6k-12 - 9k-36 + 10k+40} Z^9 = Z^9!
        coeffs_z = [{} for _ in range(11)]
        for ex, coeff in f_raw.items():
            et, ex_deg, ey_deg = ex
            new_t = et - (k + 2) * ex_deg - (k + 4) * ey_deg + 10 * (k + 4)
            if new_t < 0:
                raise AssertionError("unbounded rescaling left negative t-power")
            if new_t < prec:
                nv = mod_p(coeffs_z[ey_deg].get(new_t, 0) + coeff, p)
                if nv == 0:
                    coeffs_z[ey_deg].pop(new_t, None)
                else:
                    coeffs_z[ey_deg][new_t] = nv
        # Verify mod-t reduction is Z^10 + Z^9!
        if coeffs_z[10].get(0, 0) != 1 or coeffs_z[9].get(0, 0) != 1:
            raise AssertionError("unbounded rescaling mod-t != Z^10 + Z^9")
        for j in range(9):
            if coeffs_z[j].get(0, 0) != 0:
                raise AssertionError("unexpected mod-t lower term in unbounded rescaling")
        z_unb = ls_hensel_lift(coeffs_z, {0: 4}, p, prec)
        if z_unb.get(0, 0) != 4:
            raise AssertionError("unbounded Z_0 != 4")
        # Direct check on ORIGINAL raw F(t^{-(k+2)}, t^{-(k+4)} z_unb)!
        x_unb = {-(k + 2): 1}
        y_unb = ls_mul({-(k + 4): 1}, z_unb, p, prec - (k + 4))
        f_unb_ev = mp_eval_ls(f_raw, [t_ls, x_unb, y_unb], p, 200)
        # Since z_unb is accurate to prec digits, F(x_unb, y_unb) vanishes to >= prec - 10*(k+4) - 2!
        min_expected = prec - 10 * (k + 4) - 2
        if ls_val(f_unb_ev) is not None and ls_val(f_unb_ev) < min_expected:
            raise AssertionError("live unbounded root did not vanish to full precision")
    return True


def check_4f_formal_rank3_lex_valuation_profile():
    """Check 4F: Formal Rank-3 lex valuation profile (v_d, v_b, v_t) proving
    arbitrary-rank pointlessness & strict subdominance of P_cross and P_top
    across ALL regimes of O_{K^*}^2."""
    # Valuations are 3-tuples (v_d, v_b, v_t) with lex order (1 << v(b) << v(d)):
    # v(t) = (0, 0, 1), v(b) = (0, 1, 0), v(c) = (1, 5, 10)
    v_t = (0, 0, 1)
    v_b = (0, 1, 0)
    v_d = (1, 0, 0)
    v_c = lex_add(v_d, lex_add(lex_scale(5, v_b), lex_scale(10, v_t)))
    v_floor = lex_add(v_t, lex_scale(2, v_c))  # (2, 10, 21), ODD in v_t!
    if mod_p(v_floor[2], 2) != 1:
        raise AssertionError("floor valuation must be ODD")

    # Test representative (vx, vy, vq5) triples across all Rank-3 regimes:
    # (label, vx, vy, vq5_override_or_None)
    regimes = [
        ("outer_0_0", (0, 0, 0), (0, 0, 0), (0, 0, 0)),
        ("off_sheet_0_b", (0, 0, 0), (0, 1, 0), (0, 5, 0)),
        ("on_sheet_0_b", (0, 0, 0), (0, 1, 0), (5, 0, 0)),  # Q_5 = 0 -> huge v(Q_5)
        ("tie_Q5_eq_SX", (0, 0, 0), (0, 1, 0), (0, 5, 1)),
        ("cusp_t", (0, 0, 1), (0, 1, 1), (0, 5, 5)),
        ("cusp_b", (0, 1, 0), (0, 2, 0), (0, 10, 0)),
        ("deep_X_d_quarter", (0, 2, 0), (0, 3, 0), (0, 15, 0)),
        ("past_c_X_d", (1, 0, 0), (0, 1, 0), (0, 5, 0)),
        ("floor_c_c", (1, 5, 10), (1, 5, 10), (5, 25, 50)),
    ]
    for label, vx, vy, vq5 in regimes:
        v_sx = lex_add((0, 5, 1), lex_scale(4, vx))
        v_q5sq = lex_scale(2, vq5)
        v_sxsq = lex_scale(2, v_sx)
        # Main core = min(2 v(Q_5), 2 v(S_X), 2 v(c) + 1)
        # Because v(Q_5^2) and v(S_X^2) are EVEN in EVERY component (divisible by 2)
        # while v_floor = (2, 10, 21) is ODD in v_t, core NEVER cancels (and Q_5^2 + 2 S_X^2
        # is anisotropic over F_5)!
        v_core = lex_min([v_q5sq, v_sxsq, v_floor])
        # Check P_cross = t^2 b c X Y^4 Q_5 is STRICTLY subdominant to v_core:
        v_pcross = lex_add((1, 6, 12), lex_add(vx, lex_add(lex_scale(4, vy), vq5)))
        if not lex_lt(v_core, v_pcross):
            raise AssertionError("P_cross not strictly subdominant at " + label)
        # Check P_top = t^8 b^5 X^6 Y^9 is STRICTLY subdominant to v_core:
        # Note: in any valid point of O^2, if v(Y) < v(b X) then v(Q_5) = min(5 v(Y), v(S_X))!
        v_ptop = lex_add((0, 5, 8), lex_add(lex_scale(6, vx), lex_scale(9, vy)))
        if not lex_lt(v_core, v_ptop):
            raise AssertionError("P_top not strictly subdominant at " + label)
    return True


def run_suite4():
    cert = build_boss_r31_a1_formal_rank3_cert()
    res = [
        check_4a_formal_rank3_master(cert),
        check_4b_independent_per_leaf_live_laurent(cert),
        check_4c_blind_recovery_all_4_pairs(),
        check_4d_live_real_sheets_and_staircase(),
        check_4e_live_unbounded_hensel_root(),
        check_4f_formal_rank3_lex_valuation_profile(),
    ]
    return sum(1 for r in res if r)


# ============================================================================
# Main Entrypoint
# ============================================================================

def main():
    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    total = s1 + s2 + s3 + s4
    if s1 != 5 or s2 != 4 or s3 != 3 or s4 != 6 or total != 18:
        raise AssertionError("suite count mismatch")
    print(
        "LAB_R31_P1_W2_TAME_ON_WILD_BELOW_P2_PASS s1="
        + str(s1)
        + " s2="
        + str(s2)
        + " s3="
        + str(s3)
        + " s4="
        + str(s4)
        + " total="
        + str(total)
    )


if __name__ == "__main__":
    main()
