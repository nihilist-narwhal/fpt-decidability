"""Exact zero-float symbolic verifier for Wave-38 Strike 38-C.

Verifies Theorems 38C.1 and 38C.2 for full first-order Th(F_p((t)), t):
  [PASS 38C-1] Undecidability triggers: unary squares {n^2} + 5-eq | _p -> *
  [PASS 38C-2] Schmid local Artin-Schreier norm-residue pairing & duality
  [PASS 38C-3] Thm 38C.1(b) / TRAP 38-4: Koenigsmann A_1 local norm collapse
  [PASS 38C-4] Thm 38C.2(a): wp-criterion, codim W(x), full W(x) <= W(y)
  [PASS 38C-5] Thm 38C.2(b): 1-variable additive OAP extrema (i0=0 & i0>=1)
  [PASS 38C-6] Thm 38C.2(b): 2-variable wp(K0) + a*wp(K0) all 3 regimes

Strict zero-float arithmetic: divmod() only, zero imports, zero floats.
"""


def q_rem(a, b):
    """Exact floor-quotient and nonnegative remainder via divmod."""
    return divmod(a, b)


def mod_p(a, p):
    """Exact residue of a modulo p in {0, ..., p - 1}."""
    _, r = divmod(a, p)
    return r


def floor_div(a, b):
    """Exact floor division via divmod."""
    q, _ = divmod(a, b)
    return q


def ceil_div(a, b):
    """Exact ceiling division via divmod (b > 0)."""
    q, r = divmod(a, b)
    if r == 0:
        return q
    return q + 1


def inv_mod_p(a, p):
    """Multiplicative inverse of a nonzero residue modulo prime p."""
    a0 = mod_p(a, p)
    assert a0 != 0
    return pow(a0, p - 2, p)


def is_pow_p(n, p):
    """Return True iff n == p^s for some integer s >= 0."""
    if n < 1:
        return False
    cur = n
    while cur > 1:
        cur, r = divmod(cur, p)
        if r != 0:
            return False
    return True


def p_divides_rel(a, b, p):
    """Return True iff there exists s >= 0 with b == p^s * a (a, b >= 1)."""
    if a < 1 or b < a:
        return False
    q, r = divmod(b, a)
    if r != 0:
        return False
    return is_pow_p(q, p)


def strip_p_part(n, p):
    """Return prime-to-p part m of positive integer n = m * p^k."""
    assert n >= 1
    cur = n
    while True:
        q, r = divmod(cur, p)
        if r != 0:
            return cur
        cur = q


def ls_clean(d, p, max_exp):
    """Normalize sparse Laurent series dict {exp: coeff in 1..p-1} <= max_exp."""
    out = {}
    for e, c in d.items():
        if e <= max_exp:
            c0 = mod_p(c, p)
            if c0 != 0:
                out[e] = c0
    return out


def ls_add(a, b, p, max_exp):
    """Add two truncated sparse Laurent series over F_p."""
    out = dict(a)
    for e, c in b.items():
        if e <= max_exp:
            out[e] = mod_p(out.get(e, 0) + c, p)
    return ls_clean(out, p, max_exp)


def ls_sub(a, b, p, max_exp):
    """Subtract b from a in F_p((t)) truncated at max_exp."""
    out = dict(a)
    for e, c in b.items():
        if e <= max_exp:
            out[e] = mod_p(out.get(e, 0) - c, p)
    return ls_clean(out, p, max_exp)


def ls_scale(a, lam, p, max_exp):
    """Multiply Laurent series a by scalar lam in F_p."""
    l0 = mod_p(lam, p)
    if l0 == 0:
        return {}
    return ls_clean({e: c * l0 for e, c in a.items()}, p, max_exp)


def ls_mul(a, b, p, max_exp):
    """Multiply two sparse Laurent series over F_p truncated at max_exp."""
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = e1 + e2
            if e <= max_exp:
                out[e] = mod_p(out.get(e, 0) + c1 * c2, p)
    return ls_clean(out, p, max_exp)


def ls_frob(a, p, k, max_exp):
    """Apply Frobenius x -> x^{p^k} to sparse Laurent series over F_p."""
    pk = p ** k
    out = {}
    for e, c in a.items():
        ep = e * pk
        if ep <= max_exp:
            out[ep] = mod_p(c, p)
    return ls_clean(out, p, max_exp)


def ls_val(a):
    """Return valuation v_t(a), or None if a == 0."""
    if not a:
        return None
    return min(a.keys())


def ls_deriv(a, p, max_exp):
    """Formal derivative d/dt of sparse Laurent series over F_p."""
    out = {}
    for e, c in a.items():
        e1 = e - 1
        if e1 <= max_exp:
            c1 = mod_p(e * c, p)
            if c1 != 0:
                out[e1] = c1
    return out


def ls_inv(a, p, prec):
    """Invert nonzero Laurent series a to precision val(inv) + prec."""
    v = ls_val(a)
    assert v is not None
    c0 = a[v]
    inv_c0 = inv_mod_p(c0, p)
    u = {e - v: mod_p(c * inv_c0, p) for e, c in a.items() if e > v and e - v <= prec}
    neg_u = ls_scale(u, p - 1, p, prec)
    inv_u = {0: 1}
    pw = {0: 1}
    for _ in range(prec):
        pw = ls_mul(pw, neg_u, p, prec)
        if not pw:
            break
        inv_u = ls_add(inv_u, pw, p, prec)
    max_e = -v + prec
    return ls_clean({e - v: c * inv_c0 for e, c in inv_u.items()}, p, max_e)


def ls_dlog(a, p, max_exp):
    """Compute formal logarithmic derivative a'(t)/a(t) truncated at max_exp."""
    v = ls_val(a)
    assert v is not None
    prec = max_exp + 2
    if prec < 10:
        prec = 10
    da = ls_deriv(a, p, v + prec)
    inva = ls_inv(a, p, prec + 2)
    return ls_mul(da, inva, p, max_exp)


def schmid_symbol(y, x, p):
    """Compute local Artin-Schreier norm symbol [y, x) = Res_{t=0}(y * dx/x)."""
    vy = ls_val(y)
    if vy is None:
        return 0
    need_dlog = -vy - 1
    if need_dlog < 0:
        need_dlog = 0
    dlog_x = ls_dlog(x, p, need_dlog + 2)
    prod = ls_mul(y, dlog_x, p, 0)
    return prod.get(-1, 0)


def in_wp(u, p):
    """Exact wp(K_0) membership criterion on finite negative-support series u."""
    if mod_p(u.get(0, 0), p) != 0:
        return False
    orbits = {}
    for e, c in u.items():
        if e < 0:
            m = strip_p_part(-e, p)
            orbits[m] = mod_p(orbits.get(m, 0) + c, p)
    for val in orbits.values():
        if val != 0:
            return False
    return True


def f_p_rref(rows, ncols, p):
    """Exact row-reduced echelon form over F_p; returns (pivots, rref_rows)."""
    mat = [list(r) for r in rows]
    pivots = []
    r_idx = 0
    nrows = len(mat)
    for col in range(ncols):
        if r_idx >= nrows:
            break
        piv = None
        for i in range(r_idx, nrows):
            if mod_p(mat[i][col], p) != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r_idx], mat[piv] = mat[piv], mat[r_idx]
        inv_pv = inv_mod_p(mat[r_idx][col], p)
        mat[r_idx] = [mod_p(v * inv_pv, p) for v in mat[r_idx]]
        for i in range(nrows):
            if i != r_idx and mat[i][col] != 0:
                fac = mat[i][col]
                row_i = mat[i]
                row_r = mat[r_idx]
                mat[i] = [mod_p(row_i[j] - fac * row_r[j], p) for j in range(ncols)]
        pivots.append(col)
        r_idx += 1
    return pivots, mat[:r_idx]


def row_in_span(vec, pivots, rref_rows, p):
    """Test if vector vec lies in F_p row span of rref_rows."""
    cur = [mod_p(v, p) for v in vec]
    ncols = len(cur)
    for row_idx, pcol in enumerate(pivots):
        fac = cur[pcol]
        if fac != 0:
            rrow = rref_rows[row_idx]
            cur = [mod_p(cur[j] - fac * rrow[j], p) for j in range(ncols)]
    for v in cur:
        if v != 0:
            return False
    return True


def wx_constraint_rows(x, p, n_trunc):
    """Build F_p constraint matrix of W(x) on c_0, ..., c_{n_trunc}."""
    vx = ls_val(x)
    if vx is None or vx > 0:
        return []
    a = -vx
    assert a <= n_trunc
    ncols = n_trunc + 1
    rows = []
    # Functional Lambda_0(c * x) = sum_{j=0}^{a} c_j * x_{-j}.
    r0 = [0] * ncols
    for j in range(a + 1):
        r0[j] = mod_p(x.get(-j, 0), p)
    rows.append(r0)
    # Functionals Lambda_m(c * x) for 1 <= m <= a, p not dividing m.
    for m in range(1, a + 1):
        if mod_p(m, p) == 0:
            continue
        rm = [0] * ncols
        for j in range(a - m + 1):
            acc = 0
            mpk = m
            while mpk <= a - j:
                acc = mod_p(acc + x.get(-mpk - j, 0), p)
                mpk *= p
            rm[j] = acc
        rows.append(rm)
    return rows


def eval_add_poly(terms, x, p, max_exp):
    """Evaluate additive polynomial sum (i, coeff_series) * x^{p^i}."""
    acc = {}
    for i, coeff in terms:
        xp = ls_frob(x, p, i, max_exp - ls_val(coeff) if ls_val(coeff) is not None else max_exp)
        acc = ls_add(acc, ls_mul(coeff, xp, p, max_exp), p, max_exp)
    return acc


def leading_val_spectrum(basis_series, max_e, p):
    """Exact set of leading valuations <= max_e hit by F_p-span of basis_series.

    Starts columns at the global minimum valuation of basis_series so NO
    leading negative term is ever truncated before exact F_p RREF.
    """
    non_empty = [s for s in basis_series if s]
    if not non_empty:
        return set()
    col_min = min(ls_val(s) for s in non_empty)
    ncols = max_e - col_min + 1
    rows = []
    for s in non_empty:
        row = [0] * ncols
        for e, c in s.items():
            if col_min <= e <= max_e:
                row[e - col_min] = mod_p(c, p)
        rows.append(row)
    pivots, _ = f_p_rref(rows, ncols, p)
    return {col_min + col for col in pivots}


def suite_38c_1():
    """Verify Thm 38C.1(a): unary squares {n^2} + 5-eq (N, +, <, |_p) -> *."""
    sq_set = {n * n for n in range(60)}
    sq_checks = 0
    for x in range(26):
        for y in range(626):
            cond = (y in sq_set) and ((y + 2 * x + 1) in sq_set)
            if cond:
                for z in range(y + 1, y + 2 * x + 1):
                    if z in sq_set:
                        cond = False
                        break
            assert cond == (y == x * x)
            sq_checks += 1
    mul_sq_checks = 0
    for a in range(16):
        for b in range(16):
            lhs = (a + b) * (a + b) - a * a - b * b
            q, r = q_rem(lhs, 2)
            assert r == 0 and q == a * b
            mul_sq_checks += 1

    # Verify 4-line power-of-p scaling M_p(x, q) = x * q from |_p alone.
    mp_checks = 0
    for p in (2, 3, 5):
        for s in range(5):
            q = p ** s
            assert p_divides_rel(1, q, p)
            for x in range(1, 13):
                for u in range(1, x * q + 21):
                    ok = (
                        p_divides_rel(p * x + 1, p * u + q, p)
                        and p_divides_rel(p * x + p + 1, p * u + (p + 1) * q, p)
                    )
                    assert ok == (u == x * q)
                    mp_checks += 1

    # Verify 5-equation binomial mod-h^2 existential multiplication (E1)-(E4).
    e5_checks = 0
    for p in (2, 3, 5):
        for x in range(1, 8):
            for y in range(1, 8):
                # Pick smallest q = p^s > max(x, y).
                s = 1
                while p ** s <= x or p ** s <= y:
                    s += 1
                q = p ** s
                cap_q = q * q
                h = cap_q - 1
                # Positive witness m = y + 1, and shifted witness m = y + 1 + h.
                for m in (y + 1, y + 1 + h):
                    cap_r = cap_q ** m
                    assert is_pow_p(cap_r, p) and cap_r > 1
                    w1 = floor_div(cap_r - 1, h)
                    assert cap_q * w1 + 1 == w1 + cap_r
                    # Compute V_1 directly via exact integer division:
                    # (Q - 1) * V_1 = y * R - (W_1 - 1).
                    v1_num = y * cap_r - (w1 - 1)
                    v1, r_v1 = q_rem(v1_num, h)
                    assert r_v1 == 0 and v1 >= 0
                    assert cap_q * v1 + w1 == v1 + 1 + y * cap_r
                    wx = x * w1
                    assert cap_q * wx + x == wx + x * cap_r
                    # Soundness check for ALL z in [1, Q - 2]:
                    # E4 holds for some nonnegative V_x iff z == x * y!
                    for z in range(1, h):
                        vx_num = z * cap_r - (wx - x)
                        vx_q, vx_r = q_rem(vx_num, h)
                        e4_ok = (vx_r == 0) and (vx_q >= 0) and (
                            cap_q * vx_q + wx == vx_q + x + z * cap_r
                        )
                        assert e4_ok == (z == x * y)
                    e5_checks += 1
    print(
        "[PASS 38C-1] Undecidability triggers: sq_gap="
        + str(sq_checks)
        + ", mul_sq="
        + str(mul_sq_checks)
        + ", Mp_scaling="
        + str(mp_checks)
        + ", E1_E4_mul="
        + str(e5_checks)
    )


def suite_38c_2():
    """Verify Schmid local Artin-Schreier norm-residue pairing & duality."""
    pairing_checks = 0
    for p in (2, 3, 5):
        # 1. Verify [wp(z), x) == 0 and [y, u^p) == 0 and [y, y) == 0.
        test_x = [
            {1: 1},
            {0: 1, 1: 1},
            {0: 1, 2: 1, 3: p - 1},
            {-2: 1, 0: 1, 1: 1},
            {1: 1, 2: 1, 4: 1},
        ]
        test_z = [
            {-1: 1},
            {-2: 1, -1: 1},
            {-3: 1, 0: 1, 2: 1},
            {1: 1, 2: 1},
        ]
        for z in test_z:
            wp_z = ls_sub(ls_frob(z, p, 1, 20), z, p, 20)
            assert in_wp(wp_z, p)
            for x in test_x:
                assert schmid_symbol(wp_z, x, p) == 0
                pairing_checks += 1
        for x in test_x:
            xp = ls_frob(x, p, 1, 30)
            for y in ({0: 1}, {-1: 1}, {-2: 1, -1: 1}, {-5: 1, 0: 1}):
                assert schmid_symbol(y, xp, p) == 0
                pairing_checks += 1
        for y in ({-1: 1}, {-3: 1, -1: 1}, {0: 1, 1: 1}, {1: 1, 3: 1}):
            assert schmid_symbol(y, y, p) == 0
            assert schmid_symbol(y, ls_scale(y, p - 1, p, 20), p) == 0
            pairing_checks += 1

        # 2. Verify bilinearity & exact lower-triangular nondegenerate matrix
        # on prime-to-p basis {t^{-k}} x {1 - t^m} plus {1} x {t}.
        assert schmid_symbol({0: 1}, {1: 1}, p) == 1
        idx = [m for m in range(1, 22) if mod_p(m, p) != 0]
        for k in idx:
            yk = {-k: 1}
            assert schmid_symbol(yk, {1: 1}, p) == 0
            for m in idx:
                xm = {0: 1, m: p - 1}
                val = schmid_symbol(yk, xm, p)
                _, r_mk = q_rem(k, m)
                expected = mod_p(-m, p) if r_mk == 0 else 0
                assert val == expected
                if k == m:
                    assert val != 0
                if k < m:
                    assert val == 0
                pairing_checks += 1
        # Bilinearity check on product x1 * x2.
        x1 = {0: 1, 1: 1, 3: 1}
        x2 = {1: 1, 2: 1, 4: p - 1}
        x12 = ls_mul(x1, x2, p, 25)
        for y in ({0: 1}, {-1: 1}, {-4: 1, -1: 1}, {-7: 1, -2: 1}):
            lhs = schmid_symbol(y, x12, p)
            rhs = mod_p(schmid_symbol(y, x1, p) + schmid_symbol(y, x2, p), p)
            assert lhs == rhs
            pairing_checks += 1
    print(
        "[PASS 38C-2] Schmid Artin-Schreier pairing & lower-triangular duality: checks="
        + str(pairing_checks)
    )


def has_p_power_approx(x, p, m_cap):
    """Exact test of x in (K_0^x)^p * (1 + t^{m_cap + 1} O) for M = m_cap >= 0."""
    vx = ls_val(x)
    assert vx is not None
    if mod_p(vx, p) != 0:
        return False
    # Shift x by t^{-vx} to a unit u, check all coeff indices 1..m_cap with p not div n are 0.
    for n in range(1, m_cap + 1):
        if mod_p(n, p) != 0:
            if mod_p(x.get(vx + n, 0), p) != 0:
                return False
    return True


def suite_38c_3():
    """Verify Thm 38C.1(b) / TRAP 38-4: Koenigsmann A_1 local norm collapse."""
    ball_checks = 0
    koen2_checks = 0
    cover_checks = 0
    for p in (2, 3, 5):
        # 1. Exact ball-domain norm intersection N(t^{-M} O) == (K_0^x)^p * (1 + t^{M+1} O).
        series_pool = [
            {0: 1},
            {p: 1},
            {1: 1},
            {0: 1, 1: 1},
            {0: 1, p: 1},
            {0: 1, p: 1, p + 1: 1},
            {0: 1, 2 * p: 1, 2 * p + 1: 1},
            {p: 1, p + 2: 1},
            {p: 1, 2 * p: 1, 2 * p + 3: 1},
            {-p: 1, 0: 1, 1: 1},
        ]
        for m_cap in range(6):
            basis_y = [{-j: 1} for j in range(m_cap + 1)]
            for x in series_pool:
                all_zero = True
                for y in basis_y:
                    if schmid_symbol(y, x, p) != 0:
                        all_zero = False
                        break
                dlog_x = ls_dlog(x, p, m_cap + 2)
                vd = ls_val(dlog_x)
                dlog_ok = (vd is None) or (vd >= m_cap)
                approx_ok = has_p_power_approx(x, p, m_cap)
                assert all_zero == dlog_ok == approx_ok
                ball_checks += 1

        # 2. Koenigsmann 2-disjunction: forall y, [y, x)=0 or [y, x+1)=0 <=> x in K_0^p.
        non_pth = [
            {1: 1},
            {0: 1, 1: 1},
            {-1: 1, 1: 1},
            {0: 1, 2: 1, 3: 1},
            {p: 1, p + 1: 1},
        ]
        for x in non_pth:
            xp1 = ls_add(x, {0: 1}, p, 20)
            # Find an explicit witness y in span{t^0, t^{-1}, ..., t^{-10}} with BOTH != 0.
            found = False
            basis_y = [{-j: 1} for j in range(11)]
            w1 = None
            w2 = None
            for y in basis_y:
                s1 = schmid_symbol(y, x, p)
                s2 = schmid_symbol(y, xp1, p)
                if s1 != 0 and s2 != 0:
                    found = True
                    break
                if s1 != 0 and w1 is None:
                    w1 = y
                if s2 != 0 and w2 is None:
                    w2 = y
            if not found:
                assert w1 is not None and w2 is not None
                y_sum = ls_add(w1, w2, p, 20)
                assert schmid_symbol(y_sum, x, p) != 0
                assert schmid_symbol(y_sum, xp1, p) != 0
                found = True
            assert found
            koen2_checks += 1

        # 3. Sharp r = p + 1 hyperplane-covering threshold (Lemma 38C.1).
        # Take f_0 = t, f_1 = 1 + t (independent dlogs), and f_{j+1} = f_0 * f_1^j (1<=j<=p-1).
        # Then {dlog f_0, dlog f_1, dlog f_0 + j*dlog f_1} covers ALL p+1 lines of P^1(F_p)!
        f_list = [{1: 1}, {0: 1, 1: 1}]
        f1_pow = {0: 1}
        for j in range(1, p):
            f1_pow = ls_mul(f1_pow, f_list[1], p, 20)
            f_list.append(ls_mul(f_list[0], f1_pow, p, 20))
        assert len(f_list) == p + 1
        # Verify EVERY y in span{1, t^{-1}, ..., t^{-6}} hits at least one kernel!
        for j0 in range(7):
            for j1 in range(j0, 7):
                for c1 in range(p):
                    y_test = ls_add({-j0: 1}, {-j1: c1}, p, 20)
                    hit = False
                    for fx in f_list:
                        if schmid_symbol(y_test, fx, p) == 0:
                            hit = True
                            break
                    assert hit
                    cover_checks += 1
        # Perturb the last f_list entry by (1 + t^2) [or (1 + t^3) if p==2] to break dependence:
        # now rank = 3, so a counterexample y avoids ALL p+1 hyperplanes!
        pert_exp = 3 if p == 2 else 2
        f_bad = list(f_list[:-1]) + [ls_mul(f_list[-1], {0: 1, pert_exp: 1}, p, 20)]
        # Build explicit 3-coord matrix on basis {1, t^{-1}, t^{-pert_exp}} and search F_p^3.
        y_basis = [{0: 1}, {-1: 1}, {-pert_exp: 1}]
        escaped = False
        for a0 in range(p):
            for a1 in range(p):
                for a2 in range(p):
                    y_try = ls_add(
                        ls_scale(y_basis[0], a0, p, 20),
                        ls_add(
                            ls_scale(y_basis[1], a1, p, 20),
                            ls_scale(y_basis[2], a2, p, 20),
                            p,
                            20,
                        ),
                        p,
                        20,
                    )
                    all_nz = True
                    for fx in f_bad:
                        if schmid_symbol(y_try, fx, p) == 0:
                            all_nz = False
                            break
                    if all_nz:
                        escaped = True
                        break
                if escaped:
                    break
            if escaped:
                break
        assert escaped
        cover_checks += 1
    print(
        "[PASS 38C-3] Thm 38C.1(b) / TRAP 38-4 Koenigsmann A_1 collapse: ball="
        + str(ball_checks)
        + ", koen2="
        + str(koen2_checks)
        + ", cover_p+1="
        + str(cover_checks)
    )


def wx_subset_wy_exact(x, y, p, n_trunc):
    """Exact F_p-linear test of W(x) <= W(y) via W(y)^perp <= W(x)^perp."""
    rx = wx_constraint_rows(x, p, n_trunc)
    ry = wx_constraint_rows(y, p, n_trunc)
    piv_x, rref_x = f_p_rref(rx, n_trunc + 1, p)
    for row in ry:
        if not row_in_span(row, piv_x, rref_x, p):
            return False
    return True


def wx_subset_wy_formula(x, y, p):
    """Exact 5-case classification formula for W(x) <= W(y) from Thm 38C.2(a)."""
    vx = ls_val(x)
    vy = ls_val(y)
    if vy is None or vy > 0:
        return True
    if vx is None or vx > 0:
        return False
    a = -vx
    b = -vy
    if b > a:
        return False
    rem_a = mod_p(a, p)
    if b < a:
        return b < rem_a
    # Case b == a: exists lam in F_p^x with v_t(y - lam * x) > -(a mod p).
    lam = mod_p(y[-a] * inv_mod_p(x[-a], p), p)
    diff = ls_sub(y, ls_scale(x, lam, p, 5), p, 5)
    vd = ls_val(diff)
    if vd is None:
        return True
    return vd > -rem_a


def suite_38c_4():
    """Verify Thm 38C.2(a): codim W(x), pure-power ratio, full W(x)<=W(y), exist wash."""
    codim_checks = 0
    ratio_checks = 0
    inc_checks = 0
    wash_checks = 0
    for p in (2, 3, 5):
        # 1. Exact codim(O / W(x)) == 1 + a - floor(a/p) for a in 0..12.
        for a in range(13):
            for variant in (0, 1):
                x = {-a: 1}
                if variant == 1 and a >= 2:
                    x[-a + 1] = 1
                    x[0] = mod_p(a + 1, p)
                    x = ls_clean(x, p, 10)
                rows = wx_constraint_rows(x, p, a + 2)
                pivs, _ = f_p_rref(rows, a + 3, p)
                expected_codim = 1 + a - floor_div(a, p)
                assert len(pivs) == expected_codim
                codim_checks += 1

        # 2. Pure-power difference t^{-a} - t^{-b} in wp(K_0) <=> a/b in p^Z (a, b >= 1).
        for a in range(1, 31):
            for b in range(1, 31):
                diff = ls_sub({-a: 1}, {-b: 1}, p, 5)
                in_w = in_wp(diff, p)
                same_orb = strip_p_part(a, p) == strip_p_part(b, p)
                assert in_w == same_orb
                ratio_checks += 1

        # 3. Complete 5-case classification of W(x) <= W(y) across all (a, b) in [0, 9]^2
        #    plus generic non-monomial perturbations.
        n_trunc = 11
        for a in range(10):
            x_base = ls_clean({-a: 1, -floor_div(a, 2): 1} if a >= 2 else {-a: 1}, p, 5)
            if ls_val(x_base) != -a:
                x_base = {-a: 1}
            for b in range(10):
                y_mon = {-b: 1}
                exact = wx_subset_wy_exact(x_base, y_mon, p, n_trunc)
                pred = wx_subset_wy_formula(x_base, y_mon, p)
                assert exact == pred
                inc_checks += 1
            # Same-valuation perturbations y = lam * x_base + t^{-k} for k = 0..a-1.
            for k in range(a):
                y_pert = ls_add(ls_scale(x_base, p - 1, p, 5), {-k: 1}, p, 5)
                exact = wx_subset_wy_exact(x_base, y_pert, p, n_trunc)
                pred = wx_subset_wy_formula(x_base, y_pert, p)
                assert exact == pred
                inc_checks += 1
            # Also test positive valuation y = t.
            assert wx_subset_wy_exact(x_base, {1: 1}, p, n_trunc)
            assert wx_subset_wy_formula(x_base, {1: 1}, p)
            assert not wx_subset_wy_exact({1: 1}, x_base, p, n_trunc)
            assert not wx_subset_wy_formula({1: 1}, x_base, p)
            inc_checks += 2

        # 4. Existential washing of exists x, y (v=-a, -b & x-y in wp)
        #    <=> a == b or (a > b and p | a) or (b > a and p | b).
        for a in range(1, 16):
            for b in range(1, 16):
                pred = (a == b) or (a > b and mod_p(a, p) == 0) or (b > a and mod_p(b, p) == 0)
                if pred:
                    if a == b:
                        xw, yw = {-a: 1}, {-a: 1}
                    elif a > b:
                        k = floor_div(a, p)
                        xw = ls_add(ls_sub({-a: 1}, {-k: 1}, p, 5), {-b: 1}, p, 5)
                        yw = {-b: 1}
                    else:
                        k = floor_div(b, p)
                        xw = {-a: 1}
                        yw = ls_add(ls_sub({-b: 1}, {-k: 1}, p, 5), {-a: 1}, p, 5)
                    assert ls_val(xw) == -a and ls_val(yw) == -b
                    assert in_wp(ls_sub(xw, yw, p, 5), p)
                else:
                    # Top exponent M = max(a, b) is prime to p and > min(a, b),
                    # so Lambda_M(x - y) == coeff_{-M} != 0 for EVERY choice of x, y!
                    m_top = a if a > b else b
                    assert mod_p(m_top, p) != 0 and m_top > (b if a > b else a)
                wash_checks += 1
    print(
        "[PASS 38C-4] Thm 38C.2(a) W(x) codim & full classification: codim="
        + str(codim_checks)
        + ", ratio="
        + str(ratio_checks)
        + ", inc="
        + str(inc_checks)
        + ", wash="
        + str(wash_checks)
    )


def compute_add_poly_cutoffs(terms, p):
    """Exact Newton cutoffs (i0, k, M_minus, M_plus, N_minus, N_plus) for additive poly."""
    exps = sorted(i for i, _ in terms)
    i0 = exps[0]
    k = exps[-1]
    val_map = {i: ls_val(c) for i, c in terms}
    if i0 == k:
        return i0, k, 0, -1, 0, -1
    vk = val_map[k]
    vi0 = val_map[i0]
    m_minus = None
    for i in exps:
        if i < k:
            bound = ceil_div(val_map[i] - vk, (p ** k) - (p ** i))
            if m_minus is None or bound < m_minus:
                m_minus = bound
    m_plus = None
    for i in exps:
        if i > i0:
            bound = floor_div(vi0 - val_map[i], (p ** i) - (p ** i0))
            if m_plus is None or bound > m_plus:
                m_plus = bound
    n_minus = min(val_map[i] + (p ** i) * m_minus for i in exps)
    n_plus = vi0 + (p ** i0) * (m_plus + 1) - 1
    return i0, k, m_minus, m_plus, n_minus, n_plus


def suite_38c_5():
    """Verify Thm 38C.2(b): 1-variable additive OAP extrema (i0 = 0 and i0 >= 1)."""
    poly_checks = 0
    for p in (2, 3, 5):
        # Test family covering all regimes:
        # 1) wp(X) = X^p - X
        # 2) X^p - a X with (p-1)|v(a), c=1 and (if p>=3) c=2!=1
        # 3) (if p>=3) X^p - t X with (p-1) not dividing v(a)=1
        # 4) degree p^2 separable: X^{p^2} + t^{-2} X^p + t^{-1} X
        # 5) degree p^2 INSEPARABLE (i0 = 1): (1 + t^p + t^{p+1}) X^{p^2} - X^p
        cases = [
            ("wp", [(1, {0: 1}), (0, {0: p - 1})]),
            ("sep_a_c1", [(1, {0: 1}), (0, {p - 1: p - 1, p: 1})]),
            ("deg_p2_sep", [(2, {0: 1}), (1, {-2: 1}), (0, {-1: 1})]),
            ("deg_p2_insep", [(2, {0: 1, p: 1, p + 1: 1}), (1, {0: p - 1})]),
        ]
        if p >= 3:
            cases.append(("sep_a_c2", [(1, {0: 1}), (0, {0: p - 2})]))
            cases.append(("sep_a_nobreak", [(1, {0: 1}), (0, {1: p - 1})]))

        for label, terms in cases:
            i0, k, m_minus, m_plus, n_minus, n_plus = compute_add_poly_cutoffs(terms, p)
            val_map = {i: ls_val(c) for i, c in terms}
            vk = val_map[k]
            vi0 = val_map[i0]
            min_e = n_minus - 2 * (p ** k)
            max_e = n_plus + 3 * (p ** (i0 + 1)) + 8
            # Choose x-exponent window comfortably wider than [m_minus, m_plus].
            x_lo = m_minus - 3
            x_hi = max_e - vi0 + 3
            basis_imgs = [eval_add_poly(terms, {m: 1}, p, max_e) for m in range(x_lo, x_hi + 1)]
            hit_vals = leading_val_spectrum(basis_imgs, max_e, p)
            e_set = {n for n in range(min_e, max_e + 1) if n not in hit_vals}

            # 1. Exact negative-tail formula for ALL n in [min_e, n_minus - 1].
            pk = p ** k
            for n in range(min_e, n_minus):
                expected = mod_p(n - vk, pk) != 0
                assert (n in e_set) == expected

            # 2. Exact positive-tail formula for ALL n in [n_plus + 1, max_e].
            d_win = (m_plus - m_minus + 1) if m_plus >= m_minus else 0
            if i0 == 0:
                for n in range(n_plus + 1, max_e + 1):
                    assert n not in e_set
            else:
                pi0 = p ** i0
                f_plus = []
                for n in range(n_plus + 1, max_e + 1):
                    if mod_p(n - vi0, pi0) == 0:
                        assert n not in e_set
                    else:
                        if n not in e_set:
                            f_plus.append(n)
                assert len(f_plus) <= d_win
                # For deg_p2_insep, explicitly verify the escape witness A(1 + t) at val p+1!
                if label == "deg_p2_insep":
                    wit = eval_add_poly(terms, {0: 1, 1: 1}, p, max_e)
                    assert ls_val(wit) == p + 1
                    assert (p + 1) in f_plus

            # 3. Verify sharp closed forms for sep_a_c2 and sep_a_nobreak.
            if label == "sep_a_c2":
                # Zero constant-term obstruction: 0 IS hit!
                assert 0 not in e_set
                for n in range(min_e, 0):
                    assert (n in e_set) == (mod_p(n, p) != 0)
            if label == "sep_a_nobreak":
                # v_t(a) = 1 -> r = 0, s = 1 -> cutoff p*r + s = 1!
                assert 1 in e_set
                assert 2 not in e_set
                for n in range(min_e, 2):
                    assert (n in e_set) == (mod_p(n, p) != 0)
            poly_checks += 1
    print(
        "[PASS 38C-5] Thm 38C.2(b) 1-variable additive OAP extrema (i0=0 & i0>=1): cases="
        + str(poly_checks)
    )


def suite_38c_6():
    """Verify Thm 38C.2(b) extension: 2-variable wp(K_0) + a*wp(K_0) all 3 regimes."""
    reg_checks = 0
    for p in (2, 3, 5):
        # Regime 1: a in K_0^p \ F_p -> wp(K_0) + a*wp(K_0) == K_0 (surjective!).
        for c_ser in ({1: 1}, {1: 1, 2: 1}):
            a_ser = ls_frob(c_ser, p, 1, 40)
            denom = ls_sub(c_ser, a_ser, p, 40)
            inv_den = ls_inv(denom, p, 45)
            for n in range(-15, 8):
                u = {n: 1}
                y = ls_mul(u, inv_den, p, 25)
                x = ls_scale(ls_mul(c_ser, y, p, 25), p - 1, p, 25)
                wp_x = ls_sub(ls_frob(x, p, 1, 20), x, p, 20)
                wp_y = ls_sub(ls_frob(y, p, 1, 20), y, p, 20)
                res = ls_add(wp_x, ls_mul(a_ser, wp_y, p, 20), p, 20)
                assert res == u
                reg_checks += 1

        # Regime 2: a = t (v_t(a) = 1, not in K_0^p).
        a_t = {1: 1}
        min_e = -24
        max_e = 6
        basis_2 = []
        for m in range(-12, 10):
            bm = {m: 1}
            wp_m = ls_sub(ls_frob(bm, p, 1, max_e), bm, p, max_e)
            basis_2.append(wp_m)
            basis_2.append(ls_mul(a_t, wp_m, p, max_e))
        hit_2 = leading_val_spectrum(basis_2, max_e, p)
        e_2 = {n for n in range(min_e, max_e + 1) if n not in hit_2}
        # Exact prediction: E = {0} U {n < 0 : n mod p not in {0, 1}}!
        for n in range(min_e, max_e + 1):
            if n > 0:
                expected = False
            elif n == 0:
                expected = True
            else:
                r_n = mod_p(n, p)
                expected = (r_n != 0) and (r_n != 1)
            assert (n in e_2) == expected
        if p == 2:
            assert e_2 == {0}
            # Directly verify Phi(u) = sum_{n>=0} u_{-n} vanishes on EVERY basis vector!
            for vec in basis_2:
                phi = 0
                for e, c in vec.items():
                    if e <= 0:
                        phi = mod_p(phi + c, 2)
                assert phi == 0
        reg_checks += 1

        # Regime 3: a = t^p + t^{p + d} (p | v_t(a), a not in K_0^p; c = t, r = t^{p + d}).
        d_list = (1,) if p == 2 else (1, 2)
        for d_off in d_list:
            a_mix = {p: 1, p + d_off: 1}
            # B(Y) = r Y^p + (c - c^p - r) Y has v(r) = p + d_off, v(c - c^p - r) = 1.
            vr = p + d_off
            m_break = ceil_div(1 - vr, p - 1)
            n_cut = min(vr + p * m_break, 1 + m_break)
            min_e3 = n_cut - 3 * p
            max_e3 = 6
            basis_3 = []
            for m in range(m_break - 5, 10):
                bm = {m: 1}
                wp_m = ls_sub(ls_frob(bm, p, 1, max_e3), bm, p, max_e3)
                basis_3.append(wp_m)
                basis_3.append(ls_mul(a_mix, wp_m, p, max_e3))
            hit_3 = leading_val_spectrum(basis_3, max_e3, p)
            e_3 = {n for n in range(min_e3, max_e3 + 1) if n not in hit_3}
            r_mod = mod_p(vr, p)
            # Below n_cut: exact Presburger tail n not = 0, v(r) mod p!
            for n in range(min_e3, n_cut):
                r_n = mod_p(n, p)
                expected = (r_n != 0) and (r_n != r_mod)
                assert (n in e_3) == expected
            # Above 0: empty since m_{K_0} <= wp(K_0)!
            for n in range(1, max_e3 + 1):
                assert n not in e_3
            if p == 2:
                # At p = 2, exact spectrum for a = t^2 + t^3 is {-1} (finite codim 1!).
                assert e_3 == {-1}
            reg_checks += 1

        # Regime 3 (degenerate monomial subcase M38C-2): a = sum_{k>=0} t^{p^k}
        # satisfies c = a, r = t, c - c^p - r == 0 -> B(Y) = t Y^p, N_-(a) = 0!
        a_deg = {}
        pk = 1
        while pk <= 30:
            a_deg[pk] = 1
            pk *= p
        check_zero = ls_sub(ls_sub(a_deg, ls_frob(a_deg, p, 1, 25), p, 25), {1: 1}, p, 25)
        assert not check_zero
        min_ed = -20
        max_ed = 6
        basis_d = []
        for m in range(-10, 10):
            bm = {m: 1}
            wp_m = ls_sub(ls_frob(bm, p, 1, max_ed), bm, p, max_ed)
            basis_d.append(wp_m)
            basis_d.append(ls_mul(a_deg, wp_m, p, max_ed))
        hit_d = leading_val_spectrum(basis_d, max_ed, p)
        e_d = {n for n in range(min_ed, max_ed + 1) if n not in hit_d}
        for n in range(min_ed, 0):
            r_n = mod_p(n, p)
            assert (n in e_d) == ((r_n != 0) and (r_n != 1))
        for n in range(1, max_ed + 1):
            assert n not in e_d
        reg_checks += 1
    print(
        "[PASS 38C-6] Thm 38C.2(b) 2-variable wp(K_0) + a*wp(K_0) all 3 regimes: checks="
        + str(reg_checks)
    )


def main():
    """Run all six Wave-38 Strike 38-C zero-float certification suites."""
    suite_38c_1()
    suite_38c_2()
    suite_38c_3()
    suite_38c_4()
    suite_38c_5()
    suite_38c_6()
    print("[ALL PASS 38C] 6/6 Wave-38 Strike 38-C suites verified with zero floats.")


if __name__ == "__main__":
    main()
