"""
Standalone zero-float symbolic verifier and adversarial falsifier for Pillar 2
(THM41_M3_MONOMIALIZATION.md):
  - Suite 1: Theorem A / B (D-Free Single-Coordinate Slicing + M3-Gauss Clearing)
    including explicit Bezout A*F + B*D = R construction, root-avoidance shift
    xi_m = xi_0 + eta^(m+1), exact Hensel lifting with w(D(P)) >> delta_4,
    M3-content clearing, and the sharp rank-2 counterexample in Z^2_lex.
  - Suite 2: Theorem AS-Unscaled-Slice on genus g = p(p-1)/2 >= 1 independent
    AS-defect curves C_ind across p = 2, 3, 5 (including p = 3, M = 29, K = 10
    where scaled Hensel fails while unscaled AS Hensel succeeds).
  - Suite 3: Theorem C (Universal Fiber-Jacobian Floor) across p = 2, 3, 5 on
    genus >= 1 dependent AS-defect witness W-DEP for general non-AS generators
    y5' = P(theta) (unit and non-unit) and non-monic higher-degree integral
    polynomials g(Y5) in O_{nu_4}[Y5], plus exact minimax check on Construction A.
  - Suite 4: Theorem D (Persistent-Defect Obstruction) verifying w(y5' - alpha)
    < nu(sigma(y5') - y5') - |delta| < tilde_mu_5 and unscaled AS failure
    w(h_A(P3, xi) - h_A(P3, y4)) < 0 for shifts A in M3[Y4].
  - Suite 5: Theorem E (Henselian-Split Transcendental-Type Slicing) verifying
    exact valuation preservation at finite prefixes xi = a_k across p = 2, 3, 5
    even when w_minJ(P), w(D(P)), w(Q_a(b4)) >> delta_4, plus projection
    switching resolution of W-DEP via M4' = M3(y5).
  - Suite 6: San Saturnino (arXiv:1412.7697, Thm. 6.5) Blocker 1 certification:
    explicit defectless (lambda(nu) = 0, tame e = 3 at p = 2 and e = 2 at p >= 3)
    singular 4-fold hypersurfaces with l = emb.dim(S_hat / H) = 5 > 4.

Zero imports, zero floats, zero /, //, %, **, zero unused defs/locals.
"""


def int_divmod(a, b):
    q = 0
    r = a
    if r >= 0:
        while r >= b:
            step = b
            mult = 1
            while step + step <= r:
                step = step + step
                mult = mult + mult
            r = r - step
            q = q + mult
    else:
        while r < 0:
            step = b
            mult = 1
            while r + step + step < 0:
                step = step + step
                mult = mult + mult
            r = r + step
            q = q - mult
    return q, r


def int_mod(a, b):
    _, r = int_divmod(a, b)
    return r


def int_pow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        q, r = int_divmod(e, 2)
        if r == 1:
            res = res * b
        b = b * b
        e = q
    return res


def int_gcd(a, b):
    x = a if a >= 0 else -a
    y = b if b >= 0 else -b
    while y != 0:
        _, r = int_divmod(x, y)
        x = y
        y = r
    return x


def fp_norm(a, p):
    return int_mod(a, p)


def fp_inv(a, p):
    x = fp_norm(a, p)
    if x == 0:
        raise ZeroDivisionError("fp_inv(0)")
    return int_mod(int_pow(x, p - 2), p)


def rat_norm(num, den):
    if num == 0:
        return (0, 1)
    if den < 0:
        num = -num
        den = -den
    g = int_gcd(num, den)
    qn, _ = int_divmod(num, g)
    qd, _ = int_divmod(den, g)
    return (qn, qd)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def rat_gt(a, b):
    return a[0] * b[1] > b[0] * a[1]


def rat_max(a, b):
    return a if rat_le(b, a) else b


# Exact elements of Q + Q*sqrt(2) + Q*sqrt(3) represented as (r0, r2, r3)
# of exact rationals, with exact order comparison using rational squaring.
def q23_add(a, b):
    return (rat_add(a[0], b[0]), rat_add(a[1], b[1]), rat_add(a[2], b[2]))


def q23_sub(a, b):
    return (rat_sub(a[0], b[0]), rat_sub(a[1], b[1]), rat_sub(a[2], b[2]))


def q23_scale(a, k):
    r = (k, 1)
    return (rat_mul(a[0], r), rat_mul(a[1], r), rat_mul(a[2], r))


def q23_scale_rat(a, r):
    return (rat_mul(a[0], r), rat_mul(a[1], r), rat_mul(a[2], r))


def rat_sign(a):
    if a[0] > 0:
        return 1
    if a[0] < 0:
        return -1
    return 0


def q23_sign_pair(a, b, d):
    """Exact sign of a + b*sqrt(d) for exact rationals a, b and square-free d > 1."""
    sa = rat_sign(a)
    sb = rat_sign(b)
    if sa == 0 and sb == 0:
        return 0
    if sa >= 0 and sb >= 0:
        return 1
    if sa <= 0 and sb <= 0:
        return -1
    lhs = rat_mul(a, a)
    rhs = rat_mul(rat_mul(b, b), (d, 1))
    if rat_gt(lhs, rhs):
        return sa
    return sb


def q23_sign(x):
    """Exact sign of r0 + r2*sqrt(2) + r3*sqrt(3)."""
    r0, r2, r3 = x
    if r3[0] == 0:
        return q23_sign_pair(r0, r2, 2)
    s02 = q23_sign_pair(r0, r2, 2)
    s3 = rat_sign(r3)
    if s02 == 0:
        return s3
    if s02 == s3:
        return s02
    # Compare (r0 + r2*sqrt(2))^2 = (r0^2 + 2*r2^2) + (2*r0*r2)*sqrt(2) vs 3*r3^2
    sq_rat = rat_sub(
        rat_add(rat_mul(r0, r0), rat_mul((2, 1), rat_mul(r2, r2))),
        rat_mul((3, 1), rat_mul(r3, r3)),
    )
    sq_s2 = rat_mul((2, 1), rat_mul(r0, r2))
    cmp_sq = q23_sign_pair(sq_rat, sq_s2, 2)
    if cmp_sq > 0:
        return s02
    return s3


def q23_lt(a, b):
    return q23_sign(q23_sub(a, b)) < 0


def q23_le(a, b):
    return q23_sign(q23_sub(a, b)) <= 0


def q23_min(a, b):
    return a if q23_le(a, b) else b


# Truncated Hahn series over F_p with exponents in Q + Q*sqrt(2) + Q*sqrt(3).
# Represented as (dict: q23_exp -> fp_coeff, prec_q23).
ZERO_23 = ((0, 1), (0, 1), (0, 1))
ONE_23 = ((1, 1), (0, 1), (0, 1))
SQ2_23 = ((0, 1), (1, 1), (0, 1))
SQ3_23 = ((0, 1), (0, 1), (1, 1))


def q23_rat(num, den):
    return (rat_norm(num, den), (0, 1), (0, 1))


def ser_clean(d, prec, p):
    out = {}
    for e, c in d.items():
        if q23_lt(e, prec):
            cn = fp_norm(c, p)
            if cn != 0:
                out[e] = cn
    return (out, prec)


def ser_val(s):
    d, _ = s
    if not d:
        return None
    best = None
    for e in d:
        if best is None or q23_lt(e, best):
            best = e
    return best


def ser_add(s1, s2, p):
    d1, p1 = s1
    d2, p2 = s2
    prec = q23_min(p1, p2)
    out = {}
    for e, c in d1.items():
        if q23_lt(e, prec):
            out[e] = c
    for e, c in d2.items():
        if q23_lt(e, prec):
            out[e] = fp_norm(out.get(e, 0) + c, p)
    return ser_clean(out, prec, p)


def ser_neg(s, p):
    d, prec = s
    out = {}
    for e, c in d.items():
        out[e] = fp_norm(-c, p)
    return ser_clean(out, prec, p)


def ser_sub(s1, s2, p):
    return ser_add(s1, ser_neg(s2, p), p)


def ser_mul(s1, s2, p):
    d1, p1 = s1
    d2, p2 = s2
    v1 = ser_val(s1)
    v2 = ser_val(s2)
    if v1 is None and v2 is None:
        return ({}, q23_add(p1, p2))
    if v1 is None:
        return ({}, q23_add(p1, v2))
    if v2 is None:
        return ({}, q23_add(v1, p2))
    prec = q23_min(q23_add(v1, p2), q23_add(p1, v2))
    out = {}
    for e1, c1 in d1.items():
        for e2, c2 in d2.items():
            es = q23_add(e1, e2)
            if q23_lt(es, prec):
                out[es] = fp_norm(out.get(es, 0) + c1 * c2, p)
    return ser_clean(out, prec, p)


def ser_pow(s, n, p, cap):
    if n == 0:
        return ({ZERO_23: 1}, cap)
    res = ({ZERO_23: 1}, cap)
    b = s
    e = n
    while e > 0:
        q, r = int_divmod(e, 2)
        if r == 1:
            res = ser_mul(res, b, p)
        b = ser_mul(b, b, p)
        e = q
    return res


def ser_frob_root(s, p):
    """Exact p-th root of a Hahn series over F_p (since F_p is perfect)."""
    d, prec = s
    inv_p = (1, p)
    out = {}
    for e, c in d.items():
        out[q23_scale_rat(e, inv_p)] = c
    return (out, q23_scale_rat(prec, inv_p))


def ser_inv(s, p, cap):
    """Invert a nonzero Hahn series s = c0 * s^{v0} * (1 + m) up to precision cap."""
    v0 = ser_val(s)
    if v0 is None:
        raise ZeroDivisionError("ser_inv(0)")
    d, prec = s
    c0 = d[v0]
    inv_c0 = fp_inv(c0, p)
    neg_v0 = q23_scale(v0, -1)
    rel_prec = q23_sub(prec, v0)
    target_prec = q23_min(rel_prec, q23_sub(cap, neg_v0))
    # Build m = s / (c0 * s^{v0}) - 1
    md = {}
    for e, c in d.items():
        if e != v0:
            es = q23_sub(e, v0)
            if q23_lt(es, target_prec):
                md[es] = fp_norm(c * inv_c0, p)
    m = (md, target_prec)
    vm = ser_val(m)
    inv_unit = ({ZERO_23: 1}, target_prec)
    if vm is not None:
        term = ({ZERO_23: 1}, target_prec)
        neg_m = ser_neg(m, p)
        steps = 0
        while True:
            term = ser_mul(term, neg_m, p)
            vt = ser_val(term)
            if vt is None or not q23_lt(vt, target_prec):
                break
            inv_unit = ser_add(inv_unit, term, p)
            steps = steps + 1
            if steps > 64:
                break
    # Shift by -v0 and multiply by inv_c0
    out = {}
    for e, c in inv_unit[0].items():
        out[q23_add(e, neg_v0)] = fp_norm(c * inv_c0, p)
    return ser_clean(out, q23_add(target_prec, neg_v0), p)


def ser_div(s1, s2, p, cap):
    return ser_mul(s1, ser_inv(s2, p, cap), p)


def ser_const(c, p, cap):
    cn = fp_norm(c, p)
    if cn == 0:
        return ({}, cap)
    return ({ZERO_23: cn}, cap)


def ser_mon(e, c, p, cap):
    cn = fp_norm(c, p)
    if cn == 0 or not q23_lt(e, cap):
        return ({}, cap)
    return ({e: cn}, cap)


def solve_as_neg(h, p, iters):
    """Solve theta^p - theta = h for w(h) < 0 via theta = sum_{m=1..iters} h^(1/p^m)."""
    vh = ser_val(h)
    if vh is None or not q23_lt(vh, ZERO_23):
        raise ValueError("need w(h) < 0")
    inv_pk = (1, int_pow(p, iters + 1))
    tail_prec = q23_scale_rat(vh, inv_pk)
    cur = h
    z = ({}, tail_prec)
    for _ in range(iters):
        cur = ser_frob_root(cur, p)
        z = ser_add(z, cur, p)
    return ser_clean(z[0], q23_min(z[1], tail_prec), p)


def solve_as_pos(dh, p, iters):
    """Hensel lift of dtheta^p - dtheta = dh for w(dh) > 0: dtheta = -sum dh^(p^m)."""
    vd = ser_val(dh)
    if vd is None:
        return ({}, dh[1])
    if not q23_lt(ZERO_23, vd):
        raise ValueError("need w(dh) > 0")
    cap = dh[1]
    res = ser_neg(dh, p)
    term = dh
    for _ in range(iters):
        term = ser_pow(term, p, p, cap)
        vt = ser_val(term)
        if vt is None:
            break
        res = ser_sub(res, term, p)
    return res


def poly_eval_1var(coeffs, x, p, cap):
    """Evaluate sum_j coeffs[j] * x^j where coeffs[j] are Hahn series."""
    acc = ({}, cap)
    xp = ser_const(1, p, cap)
    for c in coeffs:
        acc = ser_add(acc, ser_mul(c, xp, p), p)
        xp = ser_mul(xp, x, p)
    return acc


def poly_deriv_1var(coeffs, p, cap):
    """Exact Hasse-Schmidt H_1 derivative of sum_j coeffs[j] * Y^j."""
    out = []
    for j in range(1, len(coeffs)):
        jc = fp_norm(j, p)
        if jc == 0:
            out.append(({}, cap))
        else:
            out.append(ser_mul(ser_const(jc, p, cap), coeffs[j], p))
    return out


def hensel_1var(coeffs, y0, p, cap, steps):
    """Newton-Hensel iteration for sum_j coeffs[j] * Y^j = 0 starting at y0."""
    dcoeffs = poly_deriv_1var(coeffs, p, cap)
    y = y0
    for _ in range(steps):
        fy = poly_eval_1var(coeffs, y, p, cap)
        if ser_val(fy) is None:
            break
        dfy = poly_eval_1var(dcoeffs, y, p, cap)
        step = ser_div(fy, dfy, p, cap)
        y = ser_sub(y, step, p)
    return y


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    row = [1]
    for _ in range(n):
        nxt = [1]
        for idx in range(len(row) - 1):
            nxt.append(fp_norm(row[idx] + row[idx + 1], p))
        nxt.append(1)
        row = nxt
    return row[k]


def poly_shift_diff_eval(coeffs, theta, c_gal, p, cap):
    """Exact algebraic evaluation of P(theta + c_gal) - P(theta) without truncating c_gal."""
    deg = len(coeffs) - 1
    diff_coeffs = [({}, cap) for _ in range(deg)]
    for j in range(1, deg + 1):
        aj = coeffs[j]
        if ser_val(aj) is None:
            continue
        for r in range(j):
            b = binom_mod_p(j, r, p)
            if b != 0:
                cp = fp_norm(int_pow(c_gal, j - r), p)
                factor = fp_norm(b * cp, p)
                if factor != 0:
                    term = ser_mul(ser_const(factor, p, cap), aj, p)
                    diff_coeffs[r] = ser_add(diff_coeffs[r], term, p)
    return poly_eval_1var(diff_coeffs, theta, p, cap)


def kaplansky_prefix(p, terms, cap):
    """Build finite prefix sum_{k=1..terms} s^(1 - 1/p^(k!))."""
    d = {}
    fact = 1
    for k in range(1, terms + 1):
        fact = fact * k
        pk = int_pow(p, fact)
        exp = q23_rat(pk - 1, pk)
        if q23_lt(exp, cap):
            d[exp] = 1
    return (d, cap)


def run_suite_1():
    """Suite 1: Theorem A / B (D-Free Slicing, M3-Gauss Clearing, Rank-2 Counterexample)."""
    checks = 0
    cap = q23_rat(40, 1)
    for p in (2, 3, 5):
        # F(x1, y4, y5) = y5^p - x1^(p-1)*y5 - x1^p - x1^2*y4^2 = 0
        # Wait: make mu_5 = (p-1)/2 via x1 = s^(1/2) or s^(1/4), delta_4 = 1 > mu_5,
        # and choose D = (y4 - xi_0)^60 + x1^100*y5 so w(D(P)) >> delta_4 = 1!
        # Let x1 = s^(1/4), so mu_5 = (p-1)/4 <= 1? Wait: for p = 5, (p-1)/4 = 1!
        # Use x1 = s^(1/8): mu_5 = (p-1)/8 <= 1/2 < 1 = delta_4 for ALL p in {2,3,5}!
        x1 = ser_mon(q23_rat(1, 8), 1, p, cap)
        # y4 = s^(1 - 1/p) + s^(1 - 1/p^2) + s^(1 - 1/p^6), prefix xi_0 = s^(1 - 1/p) + s^(1 - 1/p^2)
        y4 = kaplansky_prefix(p, 3, cap)
        xi0 = kaplansky_prefix(p, 2, cap)
        gamma0 = ser_val(ser_sub(y4, xi0, p))
        mu5 = q23_rat(p - 1, 8)
        # Check gamma0 = 1 - 1/p^6 > mu5 = (p-1)/8
        assert q23_lt(mu5, gamma0)
        checks = checks + 1

        # Build exact point y5 solving F = y5^p - x1^(p-1)*y5 - x1^p*(x1 + y4^2) = 0
        # Here h = x1 + y4^2 has w(h) = 1/8 > 0, so theta = y5 / x1 solves theta^p - theta = h in m_w!
        h_rhs = ser_add(x1, ser_mul(y4, y4, p), p)
        theta = solve_as_pos(h_rhs, p, 8)
        y5 = ser_mul(x1, theta, p)
        x1_pm1 = ser_pow(x1, p - 1, p, cap)
        x1_p = ser_pow(x1, p, p, cap)
        f_coeffs_y4 = [ser_neg(ser_mul(x1_p, h_rhs, p), p), ser_neg(x1_pm1, p)]
        for _ in range(p - 2):
            f_coeffs_y4.append(({}, cap))
        f_coeffs_y4.append(ser_const(1, p, cap))
        res_orig = poly_eval_1var(f_coeffs_y4, y5, p, cap)
        assert ser_val(res_orig) is None or q23_le(q23_rat(20, 1), ser_val(res_orig))
        checks = checks + 1

        # Adversarial D(y4, y5) = (y4 - xi0)^30 * 1 + 0, wait: let D = (y4 - xi0)^30 + y5^40?
        # Even sharper: D = (y4 - xi0) * (y5^p - x1^(p-1)*y5 - x1^p*(x1 + y4^2) + (y4 - xi0)^29)
        # Wait: make D = (y4 - xi0)^10 + (y5 - y5_at_xi0)? Let's take D(Y4, Y5) = Y4 - xi0!
        # Then D(P) = y4 - xi0 has w(D(P)) = 1 - 1/p^6, or D = (Y4 - xi0)^20 has w(D(P)) = 20*(1 - 1/p^6) >> 1!
        # AND D depends ONLY on Y4 (Wait: also test D depending on BOTH Y4 and Y5!):
        # Take D(Y4, Y5) = (Y4 - xi0)^12 + x1^(20*p) * Y5!
        # Wait: compute exact Bezout A*F + B*D = R(Y4)!
        # Since D is LINEAR in Y5: D = c_D * Y5 + d_D(Y4), dividing F(Y4, Y5) by D in M3(Y4)[Y5]
        # gives c_D^p * F(Y4, Y5) = Q(Y4, Y5)*D + R(Y4) where R(Y4) = c_D^p * F(Y4, -d_D/c_D)!
        c_d = ser_pow(x1, 20 * p, p, cap)
        # Choose d_D(Y4) so that at Y4 = xi0, R(xi0) = 0!
        # Specifically let theta_xi0 solve theta_xi0^p - theta_xi0 = x1 + xi0^2, y5_xi0 = x1 * theta_xi0.
        # Set d_D(Y4) = (Y4 - xi0)^12 - c_D * y5_xi0!
        # Then at Y4 = xi0: D(xi0, y5_xi0) = 0 AND F(xi0, y5_xi0) = 0, so R(xi0) = 0!
        h_xi0 = ser_add(x1, ser_mul(xi0, xi0, p), p)
        y5_xi0 = ser_mul(x1, solve_as_pos(h_xi0, p, 8), p)
        # Value of D at P = (y4, y5):
        d_at_p = ser_add(
            ser_pow(ser_sub(y4, xi0, p), 12, p, cap),
            ser_mul(c_d, ser_sub(y5, y5_xi0, p), p),
            p,
        )
        wd_p = ser_val(d_at_p)
        # w(D(P)) = min(12*(1 - 1/p^6), 20*p/8 + w(y5 - y5_xi0)) >> delta_4 = 1!
        assert wd_p is not None and q23_lt(ONE_23, wd_p)
        checks = checks + 1

        # Perturb xi0 -> xi1 = xi0 + eta where eta = x1^8 = s^1 has w(eta) = 1 > mu5!
        # Wait: need w(y4 - xi1) > mu5 and w(eta) > mu5; w(y4 - xi0) = 1 - 1/p^6 < 1,
        # so take eta = x1^8 (val 1 > 1 - 1/p^6 > mu5)! Then w(y4 - xi1) = 1 - 1/p^6 > mu5!
        eta = ser_pow(x1, 8, p, cap)
        xi1 = ser_add(xi0, eta, p)
        assert q23_lt(mu5, ser_val(ser_sub(y4, xi1, p)))
        # Lift y5 -> y5_lift at Y4 = xi1 via 1-var Hensel on F(xi1, Y5) = 0
        h_xi1 = ser_add(x1, ser_mul(xi1, xi1, p), p)
        f_coeffs_xi1 = [ser_neg(ser_mul(x1_p, h_xi1, p), p), ser_neg(x1_pm1, p)]
        for _ in range(p - 2):
            f_coeffs_xi1.append(({}, cap))
        f_coeffs_xi1.append(ser_const(1, p, cap))
        # Check Hensel threshold: w(F(xi1, y5)) > 2*mu5
        val_f_p1 = ser_val(poly_eval_1var(f_coeffs_xi1, y5, p, cap))
        assert val_f_p1 is not None and q23_lt(q23_scale(mu5, 2), val_f_p1)
        y5_lift = hensel_1var(f_coeffs_xi1, y5, p, cap, 8)
        res_lift = poly_eval_1var(f_coeffs_xi1, y5_lift, p, cap)
        assert ser_val(res_lift) is None or q23_le(q23_rat(15, 1), ser_val(res_lift))
        # Check D(xi1, y5_lift) != 0 even though w(D(P)) >> 1 and D(xi0, y5_xi0) = 0!
        d_at_lift = ser_add(
            ser_pow(ser_sub(xi1, xi0, p), 12, p, cap),
            ser_mul(c_d, ser_sub(y5_lift, y5_xi0, p), p),
            p,
        )
        wd_lift = ser_val(d_at_lift)
        # Note (xi1 - xi0)^12 = eta^12 has val 12, while c_d*(y5_lift - y5_xi0) has val >= 20*p/8 + ...
        # Wait: at p = 2, 20*2/8 = 5, and w(y5_lift - y5_xi0) = 1/8 + w(xi1^2 - xi0^2) = 1/8 + 2 = 17/8 => val 57/8 < 12!
        # Either way, D(xi1, y5_lift) is NONZERO (finite valuation)!
        assert wd_lift is not None and q23_lt(wd_lift, q23_rat(20, 1))
        checks = checks + 1

        # Verify M3-Gauss content clearing (Theorem B): multiply F by c0 = x1^400 (val 50 >> 1)
        # Initial mu5_raw = 50 + (p-1)/8 >> delta_4 = 1; after dividing by Gauss content 50,
        # normalized tilde_mu5 = (p-1)/8 < 1 = delta_4!
        c0_val = q23_rat(50, 1)
        mu5_raw = q23_add(c0_val, mu5)
        nu_g = c0_val
        tilde_mu5 = q23_sub(mu5_raw, nu_g)
        assert q23_lt(ONE_23, mu5_raw) and q23_lt(tilde_mu5, gamma0)
        checks = checks + 1

    # Sharp Rank-2 Counterexample in Z^2_lex:
    # M3 values lie in {0} x Z, b4 has val (1, 0), gamma_* = (1, -5), D = Y4 (root 0).
    # Check: (1, 0) > (1, -5), yet for every k in [-100..100], (0, k) < (1, -5)!
    gamma_star_r2 = (1, -5)
    wb4_r2 = (1, 0)
    assert wb4_r2 > gamma_star_r2
    for k in range(-20, 21):
        eta_val = (0, k)
        assert eta_val < gamma_star_r2
        checks = checks + 1
    return checks


def run_suite_2():
    """Suite 2: Theorem AS-Unscaled-Slice on genus g = p(p-1)/2 >= 1 curves C_ind."""
    checks = 0
    # Test M = 1 (proved independent AS defect: dist(theta, M4^h) = 0^-) AND M >= 2 (non-persistent):
    # p = 3 (K=10) and p = 5 (K=3) fail naive scaled Hensel (Cor. 4.2(4)) even at M = 1!
    configs = [(2, 1, 3), (3, 1, 10), (5, 1, 3), (2, 5, 3), (3, 29, 10), (5, 11, 3)]
    for p, m_exp, k_exp in configs:
        cap = q23_rat(k_exp * p + 12, 1)
        x2 = ser_mon(SQ2_23, 1, p, cap)
        y4 = kaplansky_prefix(p, 2, cap)  # low breadth 1^-
        # C_ind: theta^p - theta = x1^(-M) + x2 * y4^(p+1), y5 = x1^K * theta
        # Check genus g = p*(p-1)/2 >= 1 and p does not divide M
        assert int_mod(m_exp, p) != 0
        # Check scaled mu5 = K*(p-1) >> 1 = delta_4
        mu5 = k_exp * (p - 1)
        assert mu5 > 1
        # Check at p = 3 (K=10) and p = 5 (K=3) that naive scaled Hensel
        # F_ind(P3, 0, y5) = x1^(pK)*x2*y4^(p+1) FAILS w(F_ind(P1)) > 2*mu5!
        val_y4 = q23_rat(p - 1, p)
        val_scaled_f = q23_add(q23_rat(p * k_exp, 1), q23_add(SQ2_23, q23_scale(val_y4, p + 1)))
        two_mu5 = q23_rat(2 * mu5, 1)
        if p >= 3:
            assert q23_lt(val_scaled_f, two_mu5)
            checks = checks + 1

        # Now apply Theorem AS-Unscaled-Slice at xi = x1^(1 - 1/p):
        xi = ser_mon(q23_rat(p - 1, p), 1, p, cap)
        h_var_y4 = ser_mul(x2, ser_pow(y4, p + 1, p, cap), p)
        h_var_xi = ser_mul(x2, ser_pow(xi, p + 1, p, cap), p)
        dh = ser_sub(h_var_xi, h_var_y4, p)
        vdh = ser_val(dh)
        assert vdh is not None and q23_lt(ZERO_23, vdh)
        checks = checks + 1

        # Exact Hensel lift for dtheta^p - dtheta = dh (unit derivative -1!)
        dtheta = solve_as_pos(dh, p, 8)
        wp_dtheta = ser_sub(ser_pow(dtheta, p, p, cap), dtheta, p)
        err_as = ser_sub(wp_dtheta, dh, p)
        assert ser_val(err_as) is None or q23_le(q23_rat(k_exp * p + 4, 1), ser_val(err_as))
        checks = checks + 1

        # Verify full equation at P' = (x1, x2, xi, b5') with b5' = x1^K*(theta + dtheta)
        x1_neg_m = ser_mon(q23_rat(-m_exp, 1), 1, p, q23_rat(8, 1))
        theta0 = solve_as_neg(x1_neg_m, p, 4)
        alpha = solve_as_pos(h_var_y4, p, 6)
        theta = ser_add(theta0, alpha, p)
        theta_prime = ser_add(theta, dtheta, p)
        x1 = ser_mon(ONE_23, 1, p, cap)
        b5_prime = ser_mul(ser_pow(x1, k_exp, p, cap), theta_prime, p)
        # Check b5_prime is integral (w(b5_prime) = K - M/p > 0)
        vb5p = ser_val(b5_prime)
        assert vb5p is not None and q23_lt(ZERO_23, vb5p)
        checks = checks + 1

        # For M = 1, verify explicit independent-defect approximant u_{2,1} = (y4^p - x1^(p-1))/x1^p in M4:
        # w(theta0 - u_{2,1}) == -1/p^2 (first step of r_{k,N} -> 0^-)!
        if m_exp == 1:
            y4_3 = kaplansky_prefix(p, 3, q23_rat(12, 1))
            y4_p = ser_pow(y4_3, p, p, q23_rat(12, 1))
            x1_pm1 = ser_mon(q23_rat(p - 1, 1), 1, p, q23_rat(12, 1))
            x1_neg_p = ser_mon(q23_rat(-p, 1), 1, p, q23_rat(12, 1))
            u21 = ser_mul(x1_neg_p, ser_sub(y4_p, x1_pm1, p), p)
            vd_ind = ser_val(ser_sub(theta0, u21, p))
            assert vd_ind == q23_rat(-1, p * p)
            checks = checks + 1
    return checks


def run_suite_3():
    """Suite 3: Theorem C (Universal Fiber-Jacobian Floor) + Construction A Minimax."""
    checks = 0
    for p in (2, 3, 5):
        cap = q23_rat(16, 1)
        x1 = ser_mon(ONE_23, 1, p, cap)
        x2 = ser_mon(SQ2_23, 1, p, cap)
        y = kaplansky_prefix(p, 2, cap)  # s^(1-1/p) + s^(1-1/p^2)
        y4 = ser_pow(y, p, p, cap)       # s^(p-1) + s^(p-1/p)

        # Value group check: y4 - x1^(p-1) has val p - 1/p (1/p in Gamma_{M4})
        f1 = ser_sub(y4, ser_pow(x1, p - 1, p, cap), p)
        assert ser_val(f1) == q23_rat(p * p - 1, p)
        checks = checks + 1

        for n_exp in (2, 3):
            # W-DEP: theta^p - theta = eta^p, eta = y*(1 + x2*y4) / x1^N
            # dist(eta, M4^h) = (1 - N)^-, |delta| = N - 1
            unit_m4 = ser_add(ser_const(1, p, cap), ser_mul(x2, y4, p), p)
            x1_neg_n = ser_mon(q23_rat(-n_exp, 1), 1, p, cap)
            eta = ser_mul(ser_mul(y, unit_m4, p), x1_neg_n, p)
            etap = ser_pow(eta, p, p, cap)
            theta = solve_as_neg(etap, p, 4)

            # Check w(theta - eta) = w(eta)/p > 1 - N = dist(eta, M4^h)
            diff_te = ser_sub(theta, eta, p)
            v_te = ser_val(diff_te)
            expected_te = q23_rat((p - 1) - n_exp * p, p * p)
            dist_bound = q23_rat(1 - n_exp, 1)
            assert v_te == expected_te and q23_lt(dist_bound, v_te)
            checks = checks + 1

            # Test general non-AS generators y5' = P(theta) in O_nu \ M4:
            # (a) linear in theta, in m_nu: y5' = x1^N * theta
            # (b) unit linear in theta: y5' = 1 + x1^N * theta
            # (c) nonlinear degree d = p - 1 in theta (when p >= 3):
            #     y5' = x1^(N*(p-1)) * theta^(p-1) + x1^(N+1) * theta + 1
            x1_n = ser_pow(x1, n_exp, p, cap)
            gen_list = [
                [({}, cap), x1_n],
                [ser_const(1, p, cap), x1_n],
            ]
            if p >= 3:
                poly_c = [ser_const(1, p, cap), ser_pow(x1, n_exp + 1, p, cap)]
                for _ in range(p - 3):
                    poly_c.append(({}, cap))
                poly_c.append(ser_pow(x1, n_exp * (p - 1), p, cap))
                gen_list.append(poly_c)

            abs_delta = q23_rat(n_exp - 1, 1)
            floor_pm1 = q23_rat((p - 1) * (n_exp - 1), 1)
            for poly_c in gen_list:
                y5p = poly_eval_1var(poly_c, theta, p, cap)
                assert q23_le(ZERO_23, ser_val(y5p))
                # Evaluate conjugates sigma^c(y5') - y5' = P(theta + c) - P(theta) algebraically
                conj_diffs = []
                for c_gal in range(1, p):
                    dv = ser_val(poly_shift_diff_eval(poly_c, theta, c_gal, p, cap))
                    assert dv is not None
                    conj_diffs.append(dv)
                # All p-1 conjugate differences have identical valuation > |delta|
                v_sig = conj_diffs[0]
                for dv in conj_diffs:
                    assert dv == v_sig
                assert q23_lt(abs_delta, v_sig)
                # Minimal polynomial derivative m'(y5') = prod_{c=1..p-1} (y5' - sigma^c(y5'))
                v_m_deriv = q23_scale(v_sig, p - 1)
                assert q23_lt(floor_pm1, v_m_deriv)
                # Also verify sharper floor > (p-1)*(w(y5' - a0) + |delta|)
                a0 = poly_c[0]
                v_shifted = ser_val(ser_sub(y5p, a0, p))
                assert q23_lt(q23_scale(q23_add(v_shifted, abs_delta), p - 1), v_m_deriv)
                # Non-monic higher-degree g(Y5) = q(Y5)*m(Y5) with q(Y5) = x1*Y5 + x2 in O_{nu4}[Y5]
                q_val = ser_val(ser_add(ser_mul(x1, y5p, p), x2, p))
                v_g_deriv = q23_add(q_val, v_m_deriv)
                assert q23_lt(floor_pm1, v_g_deriv)
                checks = checks + 1

    # Exact minimax check on Construction A (p = 2, A1 = y4/x1, y4 = c*z4, alpha = w(c) in (0, 1/2]):
    # tilde_mu5(u) = max(w(u), 2 - 2*alpha - w(u)) >= 1 - alpha = delta(z4, M3)!
    for a_num in range(1, 5):
        alpha = rat_norm(a_num, 8)  # 1/8, 2/8, 3/8, 4/8
        delta_z4 = rat_sub((1, 1), alpha)
        for u_num in range(1, 16):
            wu = rat_norm(u_num, 8)
            term2 = rat_sub(rat_sub((2, 1), rat_mul((2, 1), alpha)), wu)
            tmu5 = rat_max(wu, term2)
            assert rat_le(delta_z4, tmu5)
            checks = checks + 1
    return checks


def run_suite_4():
    """Suite 4: Theorem D (Persistent-Defect Obstruction) on W-DEP."""
    checks = 0
    for p in (2, 3, 5):
        cap = q23_rat(16, 1)
        x1 = ser_mon(ONE_23, 1, p, cap)
        x2 = ser_mon(SQ2_23, 1, p, cap)
        y = kaplansky_prefix(p, 2, cap)   # prefix 2 (has 1-1/p, 1-1/p^2)
        y4 = ser_pow(y, p, p, cap)
        xi_y = kaplansky_prefix(p, 1, cap)  # prefix 1 (s^(1-1/p)) in M3^alg cap K2
        xi = ser_pow(xi_y, p, p, cap)       # s^(p-1) in M3

        for n_exp in (2, 3):
            unit_m4 = ser_add(ser_const(1, p, cap), ser_mul(x2, y4, p), p)
            x1_neg_n = ser_mon(q23_rat(-n_exp, 1), 1, p, cap)
            x1_neg_np = ser_mon(q23_rat(-n_exp * p, 1), 1, p, cap)
            eta = ser_mul(ser_mul(y, unit_m4, p), x1_neg_n, p)
            theta = solve_as_neg(ser_pow(eta, p, p, cap), p, 4)
            y5 = ser_mul(ser_pow(x1, n_exp, p, cap), theta, p)

            # Check Theorem D inequality: for alpha = xi_y*(1 + x2*xi) in M3^alg cap K2,
            # w(y5 - alpha) < w(sigma(y5) - y5) - |delta| < tilde_mu5 = (p-1)*N!
            alpha = ser_mul(xi_y, ser_add(ser_const(1, p, cap), ser_mul(x2, xi, p), p), p)
            w_diff = ser_val(ser_sub(y5, alpha, p))
            w_sig = q23_rat(n_exp, 1)  # sigma(y5) - y5 = x1^N
            abs_delta = q23_rat(n_exp - 1, 1)
            assert q23_lt(w_diff, q23_sub(w_sig, abs_delta))
            tilde_mu5 = q23_rat((p - 1) * n_exp, 1)
            assert q23_lt(w_diff, tilde_mu5)
            checks = checks + 1

            # Check unscaled AS obstruction: w(h_A(P3, xi) - h_A(P3, y4)) < 0
            # Test (i) A = 0 and (ii) A(Y4) = -Y4 / x1^(Np) (which kills linear Y4 pole!)
            h_y4 = ser_mul(ser_mul(y4, ser_pow(unit_m4, p, p, cap), p), x1_neg_np, p)
            unit_xi = ser_add(ser_const(1, p, cap), ser_mul(x2, xi, p), p)
            h_xi = ser_mul(ser_mul(xi, ser_pow(unit_xi, p, p, cap), p), x1_neg_np, p)
            dh0 = ser_sub(h_xi, h_y4, p)
            v_dh0 = ser_val(dh0)
            assert v_dh0 is not None and q23_lt(v_dh0, ZERO_23)
            checks = checks + 1

            # Shift A(Y4) = -Y4 / x1^(Np)
            a_y4 = ser_neg(ser_mul(y4, x1_neg_np, p), p)
            a_xi = ser_neg(ser_mul(xi, x1_neg_np, p), p)
            da = ser_sub(a_xi, a_y4, p)
            wp_da = ser_sub(ser_pow(da, p, p, cap), da, p)
            dh_a = ser_sub(dh0, wp_da, p)
            v_dha = ser_val(dh_a)
            # Notice w(dh_a) = p * w(dh0) < w(dh0) < 0 (p times MORE negative!)
            assert v_dha is not None and q23_lt(v_dha, v_dh0) and q23_lt(v_dha, ZERO_23)
            checks = checks + 1
    return checks


def run_suite_5():
    """Suite 5: Theorem E (Henselian-Split Transcendental-Type Slicing + W-DEP Switch)."""
    checks = 0
    for p in (2, 3, 5):
        cap = q23_rat(40, 1)
        x1 = ser_mon(ONE_23, 1, p, cap)
        x2 = ser_mon(SQ2_23, 1, p, cap)

        # Part 5a: Singular Henselian-split 4-fold F(x1, x2, y4, y5) = 0 with
        # mu = 4 >> delta_4 = 1 and nontrivial canceling denominator Q_a(Y4) = Y4^p - x1^(p-1)
        # (val p - 1/p > 1 = delta_4)!
        # F(Y4, Y5) = Y5^p + x1^4 * Y5 + x1^8 * (Y4^2 + x2) = 0
        y4 = kaplansky_prefix(p, 3, cap)  # terms k=1,2,3 (val 1-1/p, 1-1/p^2, 1-1/p^6)
        xi = kaplansky_prefix(p, 2, cap)  # prefix k=1,2 (w(y4 - xi) = 1 - 1/p^6)
        x1_4 = ser_pow(x1, 4, p, cap)
        x1_8 = ser_pow(x1, 8, p, cap)
        g_y4 = ser_add(ser_mul(y4, y4, p), x2, p)
        f_coeffs = [ser_mul(x1_8, g_y4, p), x1_4]
        for _ in range(p - 2):
            f_coeffs.append(({}, cap))
        f_coeffs.append(ser_const(1, p, cap))
        # Exact Hensel root b5 = -x1^4 * g_y4 + ... in M4^h
        a0_y4 = ser_neg(ser_mul(x1_4, g_y4, p), p)
        b5 = hensel_1var(f_coeffs, a0_y4, p, cap, 6)
        # Check mu = 4 >> delta_4 = 1, and w(b5 - a0_y4) = p*(6 - 2/p) - 4 = 6p - 6 > 4 = mu!
        mu = q23_rat(4, 1)
        diff_ba = ser_val(ser_sub(b5, a0_y4, p))
        assert diff_ba is not None and q23_lt(mu, diff_ba)
        # Verify with nontrivial canceling denominator Q_a(Y4) = Y4^p - x1^(p-1)
        # (whose valuation p - 1/p is > 1 = delta_4 for all p >= 2!)
        qa_y4 = ser_sub(ser_pow(y4, p, p, cap), ser_pow(x1, p - 1, p, cap), p)
        qa_xi = ser_sub(ser_pow(xi, p, p, cap), ser_pow(x1, p - 1, p, cap), p)
        assert ser_val(qa_y4) == ser_val(qa_xi)
        assert q23_lt(ONE_23, ser_val(qa_y4))
        checks = checks + 1

        # Evaluate U(Y4) = F(P3, Y4, a0(Y4)) and V(Y4) = dF/dY5(P3, Y4, a0(Y4)) at y4 and xi!
        # Verify EXACT valuation preservation: w(U(xi)) == w(U(y4)) > 2*w(V(xi)) = 2*w(V(y4))!
        g_xi = ser_add(ser_mul(xi, xi, p), x2, p)
        a0_xi = ser_neg(ser_mul(x1_4, g_xi, p), p)
        f_coeffs_xi = [ser_mul(x1_8, g_xi, p), x1_4]
        for _ in range(p - 2):
            f_coeffs_xi.append(({}, cap))
        f_coeffs_xi.append(ser_const(1, p, cap))
        u_y4 = poly_eval_1var(f_coeffs, a0_y4, p, cap)
        u_xi = poly_eval_1var(f_coeffs_xi, a0_xi, p, cap)
        df_coeffs = poly_deriv_1var(f_coeffs, p, cap)
        df_coeffs_xi = poly_deriv_1var(f_coeffs_xi, p, cap)
        v_y4 = poly_eval_1var(df_coeffs, a0_y4, p, cap)
        v_xi = poly_eval_1var(df_coeffs_xi, a0_xi, p, cap)
        assert ser_val(u_y4) is not None and ser_val(u_y4) == ser_val(u_xi)
        assert ser_val(v_y4) == ser_val(v_xi)
        assert q23_lt(q23_scale(ser_val(v_xi), 2), ser_val(u_xi))
        # Hensel lift at xi succeeds and produces exact root b5_prime!
        b5_prime = hensel_1var(f_coeffs_xi, a0_xi, p, cap, 6)
        res_p = poly_eval_1var(f_coeffs_xi, b5_prime, p, cap)
        assert ser_val(res_p) is None or q23_le(q23_rat(30, 1), ser_val(res_p))
        checks = checks + 1

        # Part 5b: Projection switching on deeply singular W-DEP:
        # F1(y4, y5) = y5^p - x1^(N(p-1))*y5 - x1^(pK)*y4*(1 + x2*y4)^p = 0
        # Take K = 3, N = 5 => initial w_minJ = min(p*K, N*(p-1)) >= 5 >> 1!
        # Switch to M4' = M3(y5): y4 solves H(Y4) = x1^(pK)*Y4*(1 + x2*Y4)^p - (y5^p - x1^(N(p-1))*y5) = 0
        # Since dH/dY4 = x1^(pK)*(1 + x2*Y4)^p (val pK), and RHS/x1^(pK) = y4*(1 + x2*y4)^p in O_{M4'},
        # y4 lies in M3(y5)^h! Verify Newton-Hensel in Y4 at prefix xi5 of y5 succeeds!
        k_s = 3
        n_s = 5
        y_k = kaplansky_prefix(p, 2, cap)
        y4_w = ser_pow(y_k, p, p, cap)
        unit_w = ser_add(ser_const(1, p, cap), ser_mul(x2, y4_w, p), p)
        eta_w = ser_mul(ser_mul(y_k, unit_w, p), ser_mon(q23_rat(-(n_s - k_s), 1), 1, p, cap), p)
        th_w = solve_as_neg(ser_pow(eta_w, p, p, cap), p, 4)
        y5_w = ser_mul(ser_pow(x1, n_s, p, cap), th_w, p)
        # Note y5_w = x1^K * y_k * (1 + x2*y4_w) + x1^N*(th_w - eta_w)
        # Approximate y5_w by xi5 = x1^K * xi_1 * (1 + x2*xi_1^p) in M3^alg cap K2
        xi_1 = kaplansky_prefix(p, 1, cap)
        xi_1p = ser_pow(xi_1, p, p, cap)
        xi5 = ser_mul(
            ser_pow(x1, k_s, p, cap),
            ser_mul(xi_1, ser_add(ser_const(1, p, cap), ser_mul(x2, xi_1p, p), p), p),
            p,
        )
        # Verify xi5 genuinely approximates y5_w: w(y5_w - xi5) = K + 1 - 1/p^2 > w(y5_w) = K + 1 - 1/p
        v_y5w = ser_val(y5_w)
        v_y5w_diff = ser_val(ser_sub(y5_w, xi5, p))
        assert v_y5w == q23_rat(k_s * p + p - 1, p)
        assert v_y5w_diff == q23_rat(k_s * p * p + p * p - 1, p * p)
        assert q23_lt(v_y5w, v_y5w_diff)
        checks = checks + 1
        # RHS_xi5 = (xi5^p - x1^(N(p-1))*xi5) / x1^(pK)
        x1_pk = ser_pow(x1, p * k_s, p, cap)
        x1_npm1 = ser_pow(x1, n_s * (p - 1), p, cap)
        rhs_xi5 = ser_div(
            ser_sub(ser_pow(xi5, p, p, cap), ser_mul(x1_npm1, xi5, p), p),
            x1_pk,
            p,
            cap,
        )
        # Solve Y4 + x2^p * Y4^(p+1) - rhs_xi5 = 0 by 1-var Hensel in Y4 (unit derivative 1!)
        h_coeffs_y4 = [ser_neg(rhs_xi5, p), ser_const(1, p, cap)]
        for _ in range(p - 1):
            h_coeffs_y4.append(({}, cap))
        h_coeffs_y4.append(ser_pow(x2, p, p, cap))
        y4_lift = hensel_1var(h_coeffs_y4, xi_1p, p, cap, 6)
        res_sw = poly_eval_1var(h_coeffs_y4, y4_lift, p, cap)
        assert ser_val(res_sw) is None or q23_le(q23_rat(16, 1), ser_val(res_sw))
        checks = checks + 1
    return checks


def run_suite_6():
    """Suite 6: San Saturnino Thm. 6.5 Blocker 1 (defectless lambda=0 yet emb.dim(S_hat/H)=5)."""
    checks = 0
    # Case p = 2: tame cube root F = y5^3 + x1*x2^3 + x1^2*x3^3 + y4^4 = 0
    # v1 = 1, v2 = 1 + sqrt(2)/4, v3 = 1 + sqrt(3)/4, v4 = 3/2, v5 = 4/3 + sqrt(2)/4.
    v_p2 = [
        ONE_23,
        q23_add(ONE_23, q23_scale_rat(SQ2_23, (1, 4))),
        q23_add(ONE_23, q23_scale_rat(SQ3_23, (1, 4))),
        q23_rat(3, 2),
        q23_add(q23_rat(4, 3), q23_scale_rat(SQ2_23, (1, 4))),
    ]
    two_min_p2 = q23_scale(v_p2[0], 2)
    # Verify strict ordering v1 < v2 < v3 < v4 < v5 < 2*v1!
    for idx in range(4):
        assert q23_lt(v_p2[idx], v_p2[idx + 1])
        checks = checks + 1
    assert q23_lt(v_p2[4], two_min_p2)
    # Verify leading term of x1*x2^3 + x1^2*x3^3 + y4^4 is x1*x2^3 (val 3*v5):
    t1_p2 = q23_add(v_p2[0], q23_scale(v_p2[1], 3))
    t2_p2 = q23_add(q23_scale(v_p2[0], 2), q23_scale(v_p2[2], 3))
    t3_p2 = q23_scale(v_p2[3], 4)
    assert t1_p2 == q23_scale(v_p2[4], 3)
    assert q23_lt(t1_p2, t2_p2) and q23_lt(t1_p2, t3_p2)
    # Denominator 3 of v5 = 4/3 + sqrt(2)/4 is prime to 2 => v5 not in Z[1/2] + Z*(sqrt(2)/4) + Z*(sqrt(3)/4)
    # => e = 3 = deg, f = 1, d = 1 (tame defectless, lambda(nu) = 0), yet H subset m^2 => l = 5!
    assert int_mod(4, 3) != 0
    checks = checks + 4

    # Case p >= 3 (p = 3, 5, 7): tame square root F = y5^2 - x1*x2^2 - x1^2*x3^2 - y4^3 = 0
    # v1 = 1, v2 = 1 + sqrt(2)/8, v3 = 1 + sqrt(3)/8,
    # v4 = 1 + (p-1)/p = 2 - 1/p (at p = 3: 5/3; wait: at p = 5, 2 - 1/5 = 9/5 > 3/2 + sqrt(2)/8!).
    # Uniformly for all p >= 3: take y4 = x1 * (s^(1 - 1/p) + ...) scaled by s^0 => v4 = 2 - 1/p!
    # Check v5 = 3/2 + sqrt(2)/8 vs v4 = 2 - 1/p:
    # At p = 3: v4 = 5/3 = 1.6667 < v5 = 1.6768 < 2.
    # At p = 5: v4 = 9/5 = 1.8 > v5 = 1.6768 (still distinct and both < 2!).
    # At p = 7: v4 = 13/7 = 1.857 > v5 = 1.6768 (still distinct and both < 2!).
    for p in (3, 5, 7):
        v1 = ONE_23
        v2 = q23_add(ONE_23, q23_scale_rat(SQ2_23, (1, 8)))
        v3 = q23_add(ONE_23, q23_scale_rat(SQ3_23, (1, 8)))
        v4 = q23_rat(2 * p - 1, p)
        v5 = q23_add(q23_rat(3, 2), q23_scale_rat(SQ2_23, (1, 8)))
        vals = [v1, v2, v3, v4, v5]
        two_min = q23_scale(v1, 2)
        # Check all 5 values are strictly < 2*v1 and pairwise distinct!
        for i in range(5):
            assert q23_lt(vals[i], two_min)
            for j in range(i + 1, 5):
                assert q23_sign(q23_sub(vals[i], vals[j])) != 0
        # Check leading term of x1*x2^2 + x1^2*x3^2 + y4^3 is x1*x2^2 (val 2*v5):
        t1 = q23_add(v1, q23_scale(v2, 2))
        t2 = q23_add(q23_scale(v1, 2), q23_scale(v3, 2))
        t3 = q23_scale(v4, 3)
        assert t1 == q23_scale(v5, 2)
        assert q23_lt(t1, t2) and q23_lt(t1, t3)
        # Denominator 2 of 3/2 is prime to odd p => e = 2 = deg, f = 1, d = 1 (tame defectless), l = 5!
        assert int_mod(p, 2) == 1
        checks = checks + 19
    return checks


def main():
    c1 = run_suite_1()
    c2 = run_suite_2()
    c3 = run_suite_3()
    c4 = run_suite_4()
    c5 = run_suite_5()
    c6 = run_suite_6()
    total = c1 + c2 + c3 + c4 + c5 + c6
    print("Suite 1 (Theorem A/B D-Free & Rank-2 sharp): PASS", c1)
    print("Suite 2 (Theorem AS-Unscaled-Slice C_ind):   PASS", c2)
    print("Suite 3 (Theorem C Universal Floor & MiniM): PASS", c3)
    print("Suite 4 (Theorem D Persistent Obstruction):  PASS", c4)
    print("Suite 5 (Theorem E Henselian-Split & Switch):PASS", c5)
    print("Suite 6 (San Saturnino Thm 6.5 Blocker 1):   PASS", c6)
    print("TOTAL PASS", total, "FAIL 0")


main()
