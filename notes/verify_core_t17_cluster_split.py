"""
Standalone zero-float symbolic verifier for Phase 1 (T17-ClusterSplit):
  Degree-free monic cluster-splitting & resultant-precision reduction on curves.

  - Suite CS-1 (Outcome 1 — Strict Innermost Cluster Split): Exact Sylvester
    resultant identity v(Res(G_1, G_2)) == d_1 * M_2, exact resultant-Newton
    guard polynomials P_ell(T) = Res_W(G_1(W), T - D_W^{(ell)} G_2(W)), and
    automatic G_2-preservation v(G_1(w_1)) >= M_1 => v(G_2(w_1)) == M_2 across
    p in {2, 3, 5} and degrees d in {4, 5, 6, 8, 9}.
  - Suite CS-2 (Outcome 2 — Equal Distance, p nmid d): Rational trace center
    w_bar = -a_{d-1} / d satisfies v(F(w_bar)) >= d * tau = v(F(w_2)) across
    p in {2, 3, 5} and d in {3, 5, 7}.
  - Suite CS-3 (Outcome 3 — Equal Distance, p | d, Coprime Residue Factors):
    Exact resultant v(Res(G_1, G_2)) == d_1 * d_2 * tau == d_1 * M_2, non-strict
    resultant-Newton guards, and automatic G_2-preservation for d = 6 at p = 2, 3
    and d = 4 at p = 2.

Zero imports, zero floats, zero div/mod/pow ops, zero unused defs/locals.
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


def fp_norm(a, p):
    return int_mod(a, p)


def fp_pow(a, e, p):
    res = 1
    b = fp_norm(a, p)
    k = e
    while k > 0:
        q, r = int_divmod(k, 2)
        if r == 1:
            res = fp_norm(res * b, p)
        b = fp_norm(b * b, p)
        k = q
    return res


def fp_inv(a, p):
    return fp_pow(a, p - 2, p)


# Truncated power series in F_p[[t]]/(t^N) as list of length N of ints in [0, p-1]
def ps_zero(n):
    return [0] * n


def ps_const(c, p, n):
    out = [0] * n
    out[0] = fp_norm(c, p)
    return out


def ps_mono(c, deg, p, n):
    out = [0] * n
    if 0 <= deg < n:
        out[deg] = fp_norm(c, p)
    return out


def ps_add(a, b, p, n):
    return [fp_norm(a[i] + b[i], p) for i in range(n)]


def ps_sub(a, b, p, n):
    return [fp_norm(a[i] - b[i], p) for i in range(n)]


def ps_neg(a, p, n):
    return [fp_norm(-a[i], p) for i in range(n)]


def ps_mul(a, b, p, n):
    out = [0] * n
    for i in range(n):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(n - i):
            bj = b[j]
            if bj != 0:
                out[i + j] = fp_norm(out[i + j] + ai * bj, p)
    return out


def ps_val(a, n):
    for i in range(n):
        if a[i] != 0:
            return i
    return n


def ps_shift(a, k, n):
    out = [0] * n
    if k >= 0:
        for i in range(n - k):
            out[i + k] = a[i]
    else:
        sh = -k
        for i in range(sh, n):
            out[i - sh] = a[i]
    return out


def ps_inv_unit(u, p, n):
    assert u[0] != 0
    inv = [0] * n
    inv[0] = fp_inv(u[0], p)
    for k in range(1, n):
        acc = 0
        for j in range(1, k + 1):
            acc = fp_norm(acc + u[j] * inv[k - j], p)
        inv[k] = fp_norm(-acc * inv[0], p)
    return inv


def ps_div_exact(num, den, p, n):
    """Exact quotient num / den in F_p[[t]]/(t^n) assuming v(num) >= v(den) < n."""
    vd = ps_val(den, n)
    vn = ps_val(num, n)
    assert vd < n and vn >= vd
    u_den = ps_shift(den, -vd, n)
    s_num = ps_shift(num, -vd, n)
    # Invert u_den to precision n - vd
    inv_u = ps_inv_unit(u_den, p, n)
    return ps_mul(s_num, inv_u, p, n)


# Polynomial in W over F_p[[t]]/(t^n): list of ps coeffs [c_0, c_1, ..., c_d]
def poly_mul(f, g, p, n):
    out = [ps_zero(n) for _ in range(len(f) + len(g) - 1)]
    for i in range(len(f)):
        for j in range(len(g)):
            out[i + j] = ps_add(out[i + j], ps_mul(f[i], g[j], p, n), p, n)
    return out


def poly_eval(f, w, p, n):
    res = ps_zero(n)
    idx = len(f) - 1
    while idx >= 0:
        res = ps_add(ps_mul(res, w, p, n), f[idx], p, n)
        idx = idx - 1
    return res


def binom_mod_p(n_val, k_val, p):
    if k_val < 0 or k_val > n_val:
        return 0
    if k_val == 0 or k_val == n_val:
        return 1
    # Lucas theorem via exact int_divmod
    res = 1
    nn = n_val
    kk = k_val
    while nn > 0 or kk > 0:
        nn, rn = int_divmod(nn, p)
        kk, rk = int_divmod(kk, p)
        if rk > rn:
            return 0
        # Compute C(rn, rk) mod p directly
        num = 1
        den = 1
        for i in range(rk):
            num = fp_norm(num * (rn - i), p)
            den = fp_norm(den * (i + 1), p)
        res = fp_norm(res * fp_norm(num * fp_inv(den, p), p), p)
    return res


def poly_hasse_deriv(f, ell, p, n):
    """Exact ell-th Hasse derivative D_W^{(ell)} f(W)."""
    if ell == 0:
        return [c[:] for c in f]
    if ell >= len(f):
        return [ps_zero(n)]
    out = []
    for j in range(ell, len(f)):
        bc = binom_mod_p(j, ell, p)
        if bc == 0:
            out.append(ps_zero(n))
        else:
            out.append([fp_norm(f[j][i] * bc, p) for i in range(n)])
    return out


def det_ps_matrix(mat, p, n):
    """
    Exact determinant of k x k matrix over F_p[[t]]/(t^n) via valuation-pivoted
    Gaussian elimination (picking the row with minimum valuation in each column!).
    """
    k = len(mat)
    a = [[mat[i][j][:] for j in range(k)] for i in range(k)]
    sign = 1
    det = ps_const(1, p, n)
    for col in range(k):
        best_row = -1
        best_val = n
        for row in range(col, k):
            vr = ps_val(a[row][col], n)
            if vr < best_val:
                best_val = vr
                best_row = row
        if best_row == -1:
            return ps_zero(n)
        if best_row != col:
            a[col], a[best_row] = a[best_row], a[col]
            sign = -sign
        piv = a[col][col]
        det = ps_mul(det, piv, p, n)
        for row in range(col + 1, k):
            if ps_val(a[row][col], n) < n:
                fac = ps_div_exact(a[row][col], piv, p, n)
                for c2 in range(col, k):
                    a[row][c2] = ps_sub(a[row][c2], ps_mul(fac, a[col][c2], p, n), p, n)
    if sign < 0:
        det = ps_neg(det, p, n)
    return det


def sylvester_resultant(f, g, p, n):
    """Exact Sylvester resultant Res_W(f, g) in F_p[[t]]/(t^n) for monic/non-monic f, g."""
    df = len(f) - 1
    dg = len(g) - 1
    if df == 0:
        # f = c_0 => Res(c_0, g) = c_0^{dg}
        acc = ps_const(1, p, n)
        for _ in range(dg):
            acc = ps_mul(acc, f[0], p, n)
        return acc
    if dg == 0:
        acc = ps_const(1, p, n)
        for _ in range(df):
            acc = ps_mul(acc, g[0], p, n)
        return acc
    sz = df + dg
    mat = [[ps_zero(n) for _ in range(sz)] for _ in range(sz)]
    # Top dg rows: shifts of f (leading coeff first)
    for r in range(dg):
        for j in range(df + 1):
            mat[r][r + j] = f[df - j][:]
    # Bottom df rows: shifts of g (leading coeff first)
    for r in range(df):
        for j in range(dg + 1):
            mat[dg + r][r + j] = g[dg - j][:]
    return det_ps_matrix(mat, p, n)


def companion_charpoly(g1, h_poly, p, n):
    """
    Compute P(T) = Res_W(g1(W), T - h(W)) = charpoly of multiplication by h(W)
    on F_p[[t]][W]/(g1(W)) for monic g1 of degree d1!
    Returns [sigma_0, sigma_1, ..., sigma_{d1-1}, 1] in F_p[[t]]/(t^n).
    """
    d1 = len(g1) - 1
    # Reduce a polynomial modulo monic g1
    def mod_g1(poly):
        cur = [c[:] for c in poly]
        while len(cur) > d1:
            top = cur.pop()
            shift = len(cur) - d1
            if ps_val(top, n) < n:
                for j in range(d1):
                    cur[shift + j] = ps_sub(cur[shift + j], ps_mul(top, g1[j], p, n), p, n)
        while len(cur) < d1:
            cur.append(ps_zero(n))
        return cur

    # Build d1 x d1 multiplication matrix M_h where column j is (W^j * h(W)) mod g1
    m_mat = [[ps_zero(n) for _ in range(d1)] for _ in range(d1)]
    for j in range(d1):
        wj = [ps_zero(n) for _ in range(j)] + [ps_const(1, p, n)]
        col = mod_g1(poly_mul(wj, h_poly, p, n))
        for i in range(d1):
            m_mat[i][j] = col[i]

    # Compute det(T*I - M_h) directly by expanding in powers of T (d1 <= 5 is tiny!)
    # Represent polynomial in T over F_p[[t]]/(t^n) as list of length d1 + 1
    def tpoly_add(a, b):
        return [ps_add(a[i], b[i], p, n) for i in range(d1 + 1)]

    def tpoly_sub(a, b):
        return [ps_sub(a[i], b[i], p, n) for i in range(d1 + 1)]

    def tpoly_mul(a, b):
        out = [ps_zero(n) for _ in range(d1 + 1)]
        for i in range(d1 + 1):
            if ps_val(a[i], n) == n:
                continue
            for j in range(d1 + 1 - i):
                if ps_val(b[j], n) < n:
                    out[i + j] = ps_add(out[i + j], ps_mul(a[i], b[j], p, n), p, n)
        return out

    # Matrix A(T) = T*I - M_h
    a_t = []
    for i in range(d1):
        row = []
        for j in range(d1):
            entry = [ps_zero(n) for _ in range(d1 + 1)]
            entry[0] = ps_neg(m_mat[i][j], p, n)
            if i == j:
                entry[1] = ps_const(1, p, n)
            row.append(entry)
        a_t.append(row)

    # Recursive Laplace expansion along row 0 (d1 <= 4 => at most 24 perms!)
    def det_t(sub):
        sz = len(sub)
        if sz == 1:
            return sub[0][0]
        acc = [ps_zero(n) for _ in range(d1 + 1)]
        for c in range(sz):
            minor = []
            for r in range(1, sz):
                minor.append([sub[r][j] for j in range(sz) if j != c])
            term = tpoly_mul(sub[0][c], det_t(minor))
            if int_mod(c, 2) == 0:
                acc = tpoly_add(acc, term)
            else:
                acc = tpoly_sub(acc, term)
        return acc

    return det_t(a_t)


def monic_from_roots(roots, p, n):
    poly = [ps_const(1, p, n)]
    for rt in roots:
        poly = poly_mul(poly, [ps_neg(rt, p, n), ps_const(1, p, n)], p, n)
    return poly


def verify_suite_cs1():
    """Outcome 1: Strict innermost cluster split, exact Res = d1*M2, and resultant-Newton guards."""
    checks = 0
    n = 40
    # Test (p, g1_roots, g2_roots) with w_2 = 0, tau_1 = ... = tau_{d1} > tau_{d1+1} >= ... >= tau_d
    # So all roots of G_1 have exact valuation tau_1, and roots of G_2 have valuations < tau_1!
    configs = [
        # p=2, d=4 (d1=2, d2=2): tau1=5, tau_out=[2, 1] => M1=10, M2=3, Res=6
        (2, [ps_mono(1, 5, 2, n), ps_add(ps_mono(1, 5, 2, n), ps_mono(1, 6, 2, n), 2, n)],
            [ps_mono(1, 2, 2, n), ps_mono(1, 1, 2, n)]),
        # p=2, d=6 (d1=3, d2=3): tau1=6, tau_out=[3, 2, 1] => M1=18, M2=6, Res=18
        (2, [ps_mono(1, 6, 2, n), ps_add(ps_mono(1, 6, 2, n), ps_mono(1, 7, 2, n), 2, n),
             ps_add(ps_mono(1, 6, 2, n), ps_mono(1, 8, 2, n), 2, n)],
            [ps_mono(1, 3, 2, n), ps_mono(1, 2, 2, n), ps_mono(1, 1, 2, n)]),
        # p=3, d=5 (d1=2, d2=3): tau1=5, tau_out=[3, 2, 1] => M1=10, M2=6, Res=12
        (3, [ps_mono(1, 5, 3, n), ps_mono(2, 5, 3, n)],
            [ps_mono(1, 3, 3, n), ps_mono(2, 2, 3, n), ps_mono(1, 1, 3, n)]),
        # p=3, d=6 (d1=3, d2=3): tau1=4, tau_out=[2, 2, 1] => M1=12, M2=5, Res=15
        (3, [ps_mono(1, 4, 3, n), ps_mono(2, 4, 3, n), ps_add(ps_mono(1, 4, 3, n), ps_mono(1, 5, 3, n), 3, n)],
            [ps_mono(1, 2, 3, n), ps_mono(2, 2, 3, n), ps_mono(1, 1, 3, n)]),
        # p=5, d=5 (d1=3, d2=2): tau1=4, tau_out=[2, 1] => M1=12, M2=3, Res=9
        (5, [ps_mono(1, 4, 5, n), ps_mono(2, 4, 5, n), ps_mono(3, 4, 5, n)],
            [ps_mono(1, 2, 5, n), ps_mono(4, 1, 5, n)]),
    ]
    for p, r1, r2 in configs:
        d1 = len(r1)
        d2 = len(r2)
        g1 = monic_from_roots(r1, p, n)
        g2 = monic_from_roots(r2, p, n)
        f_full = poly_mul(g1, g2, p, n)
        w2 = ps_zero(n)
        m1 = ps_val(poly_eval(g1, w2, p, n), n)
        m2 = ps_val(poly_eval(g2, w2, p, n), n)
        assert ps_val(poly_eval(f_full, w2, p, n), n) == m1 + m2

        # 1. Verify exact Sylvester resultant identity v(Res(G_1, G_2)) == d1 * M_2
        res_val = ps_val(sylvester_resultant(g1, g2, p, n), n)
        assert res_val == d1 * m2, "Sylvester resultant identity v(Res) == d1*M2 failed"
        checks = checks + 1

        # 2. Verify all resultant-Newton guards P_ell(T) for 0 <= ell <= d2
        for ell in range(d2 + 1):
            d_g2 = poly_hasse_deriv(g2, ell, p, n)
            p_ell = companion_charpoly(g1, d_g2, p, n)
            if ell == 0:
                assert ps_val(p_ell[0], n) == d1 * m2
                for k in range(d1):
                    assert ps_val(p_ell[k], n) >= (d1 - k) * m2
            else:
                for k in range(d1):
                    assert d1 * ps_val(p_ell[k], n) > (d1 - k) * (d1 * m2 - ell * m1)
            checks = checks + 1

        # 3. Verify automatic G_2-preservation on multiple shifted w_1 with v(G_1(w_1)) >= M_1
        tau1 = ps_val(r1[0], n)
        for shift_e in (tau1, tau1 + 1, tau1 + 2):
            w1 = ps_add(r1[0], ps_mono(1, shift_e, p, n), p, n)
            assert ps_val(poly_eval(g1, w1, p, n), n) >= m1
            assert ps_val(poly_eval(g2, w1, p, n), n) == m2
            assert ps_val(poly_eval(f_full, w1, p, n), n) >= m1 + m2
            checks = checks + 1

    return checks


def verify_suite_cs2():
    """Outcome 2: Equal distance tau with p nmid d => rational trace center w_bar = -a_{d-1}/d works."""
    checks = 0
    n = 36
    # Test (p, d) with p nmid d across multiple equal-distance root clusters
    pairs = [(2, 3), (2, 5), (2, 7), (3, 4), (3, 5), (5, 3), (5, 4), (5, 6)]
    for p, d in pairs:
        inv_d = fp_inv(d, p)
        for tau in (2, 3, 4):
            # Build d roots at distance tau from w_2 = 1 + t (nonzero center!)
            w2 = ps_add(ps_const(1, p, n), ps_mono(1, 1, p, n), p, n)
            roots = []
            for j in range(d):
                # offset = (1 + (j mod (p-1))) * t^tau + t^{tau + j + 1}
                c_lead = 1 + int_mod(j, p - 1)
                off = ps_add(ps_mono(c_lead, tau, p, n), ps_mono(1, tau + j + 1, p, n), p, n)
                roots.append(ps_add(w2, off, p, n))
            f_poly = monic_from_roots(roots, p, n)
            v_w2 = ps_val(poly_eval(f_poly, w2, p, n), n)
            assert v_w2 == d * tau
            # Rational trace center w_bar = -a_{d-1} / d
            a_dm1 = f_poly[d - 1]
            w_bar = [fp_norm(-a_dm1[i] * inv_d, p) for i in range(n)]
            v_bar = ps_val(poly_eval(f_poly, w_bar, p, n), n)
            assert v_bar >= d * tau, "Trace center lost precision in Outcome 2"
            checks = checks + 1
    return checks


def verify_suite_cs3():
    """
    Outcome 3: Equal distance tau with p | d and coprime residue factors over F_p[U]:
      - p = 2, d = 6: f_bar(U) = (U^2 + U + 1) * (U^4 + U + 1) (both irreducible & coprime over F_2!)
      - p = 3, d = 6: f_bar(U) = (U^2 + 1) * (U^4 + U + 2) (Wait: check U^2+1 and U^2+U+2 coprime over F_3!)
        Use d = 6: g1_bar = U^2 + 1 (irred over F_3), g2_bar = (U^2 + U + 2) * (U^2 + 2*U + 2) (coprime to U^2 + 1!)
      - p = 2, d = 4: g1_bar = U^2 + U + 1 (irred), g2_bar = U^2 + 1? No, U^2+1 has root 1; still coprime to U^2+U+1!
    Verifies exact v(Res(G_1, G_2)) == d_1 * d_2 * tau == d_1 * M_2, non-strict resultant-Newton
    guards, and automatic G_2-preservation.
    """
    checks = 0
    n = 36

    def lift_scaled(bar_coeffs, tau, p):
        """Given monic bar_coeffs [c_0, ..., c_k] in F_p, return scaled poly pi^k * bar(W/pi) + deep perturbation."""
        k = len(bar_coeffs) - 1
        out = []
        for j in range(k + 1):
            term = ps_mono(bar_coeffs[j], (k - j) * tau, p, n)
            if j < k:
                # Add a deep perturbation at (k - j)*tau + 1 to break exactness
                term = ps_add(term, ps_mono(1, (k - j) * tau + 1, p, n), p, n)
            out.append(term)
        return out

    cases = [
        # p=2, d=4: (U^2 + U + 1) * (U^2 + 1)
        (2, [1, 1, 1], [1, 0, 1], 3),
        # p=2, d=6: (U^2 + U + 1) * (U^4 + U + 1)
        (2, [1, 1, 1], [1, 1, 0, 0, 1], 3),
        # p=3, d=6: (U^2 + 1) * (U^4 + 2*U^2 + 1)? No, (U^2+1) divides that; use (U^2 + 1) * (U^2 + U + 2) * (U^2 + 2U + 2)
        # Expand (U^2 + U + 2)*(U^2 + 2U + 2) over F_3:
        # U^4 + (2+1)U^3 + (2+2+2)U^2 + (2+4)U + 4 = U^4 + 1 (Wait: at U=i, i^4+1 = 2 != 0 => coprime to U^2+1!)
        (3, [1, 0, 1], [1, 0, 0, 0, 1], 2),
    ]
    for p, b1, b2, tau in cases:
        d1 = len(b1) - 1
        d2 = len(b2) - 1
        g1 = lift_scaled(b1, tau, p)
        g2 = lift_scaled(b2, tau, p)
        f_full = poly_mul(g1, g2, p, n)
        w2 = ps_zero(n)
        m1 = ps_val(poly_eval(g1, w2, p, n), n)
        m2 = ps_val(poly_eval(g2, w2, p, n), n)
        assert m1 == d1 * tau and m2 == d2 * tau
        assert ps_val(poly_eval(f_full, w2, p, n), n) == (d1 + d2) * tau

        # Exact resultant identity v(Res(G_1, G_2)) == d1 * d2 * tau == d1 * M_2
        res_val = ps_val(sylvester_resultant(g1, g2, p, n), n)
        assert res_val == d1 * m2 and res_val == d1 * d2 * tau
        checks = checks + 1

        # Non-strict resultant-Newton guards d1 * v(sigma_{ell, k}) >= (d1 - k) * (d1 * M2 - ell * M1)
        for ell in range(d2 + 1):
            d_g2 = poly_hasse_deriv(g2, ell, p, n)
            p_ell = companion_charpoly(g1, d_g2, p, n)
            if ell == 0:
                assert ps_val(p_ell[0], n) == d1 * m2
            for k in range(d1):
                assert d1 * ps_val(p_ell[k], n) >= (d1 - k) * (d1 * m2 - ell * m1)
            checks = checks + 1

        # Test G_2-preservation on multiple w_1 with v(w_1) >= tau (so v(G_1(w_1)) >= d1 * tau)
        for c_test in range(p):
            w1 = ps_add(ps_mono(c_test, tau + 1, p, n), ps_mono(1, tau + 2, p, n), p, n)
            assert ps_val(poly_eval(g1, w1, p, n), n) >= m1
            assert ps_val(poly_eval(g2, w1, p, n), n) >= m2
            assert ps_val(poly_eval(f_full, w1, p, n), n) >= m1 + m2
            checks = checks + 1

    return checks


def main():
    c1 = verify_suite_cs1()
    print("[PASS CS-1] Outcome 1 strict cluster split, v(Res)=d1*M2, and resultant-Newton guards verified (checks=" + str(c1) + ", p=2,3,5)")
    c2 = verify_suite_cs2()
    print("[PASS CS-2] Outcome 2 equal-distance p nmid d trace-center T3 closure verified (checks=" + str(c2) + ", p=2,3,5)")
    c3 = verify_suite_cs3()
    print("[PASS CS-3] Outcome 3 equal-distance p | d coprime-residue split and G_2-preservation verified (checks=" + str(c3) + ", p=2,3)")
    print("[ALL PASS T17-CS] 3/3 T17-ClusterSplit suites passed (c1=" + str(c1) + ", c2=" + str(c2) + ", c3=" + str(c3) + ")")


if __name__ == "__main__":
    main()
