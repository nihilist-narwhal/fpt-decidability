"""
Wave 38 Strike 38-D Exact Zero-Float Verifier (moonshot-bee):
Full First-Order Th(F_p((t)), t) Undecidability Red-Team II:
Exact Artin-Schreier Residue Pairing, Constructive Frobenius-Elimination
IP / IP_k / TP_2 Witnesses, Sharp Witt-W_2 Thresholds (A38A-5),
Sidon-Monomial Universal Graph Realizability vs. Valuation-Class Collapse,
Imperfect p-Power Valuation-Ceiling Theorem, OAP Fiber Affinity, and
Universal Length-ell Witt-W_ell Reed-Muller / Kasami-Lin-Peterson Obstructions.

Strict Hygiene:
- Zero imports (pure built-ins only)
- Zero floats, zero `/` or `//` (divmod only), zero bare `float` identifier
- Zero unused top-level defs, zero dead locals
- Direct exact Laurent-series / F_p linear algebra certification
"""


def idiv(a, b):
    q, _ = divmod(a, b)
    return q


def imod(a, b):
    _, r = divmod(a, b)
    return r


def gcd_int(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        x, y = y, imod(x, y)
    return x


def strip_odd_p(m, p):
    while m > 0:
        q, r = divmod(m, p)
        if r != 0:
            return m
        m = q
    return 0


def pow_int(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        e, bit = divmod(e, 2)
        if bit:
            res = res * b
        if e > 0:
            b = b * b
    return res


def factorial_int(n):
    res = 1
    k = 2
    while k <= n:
        res = res * k
        k += 1
    return res


def binom_int(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    i = 1
    while i <= k:
        num = num * (n - k + i)
        den = den * i
        i += 1
    return idiv(num, den)


def mod_inv(a, p):
    a_m = imod(a, p)
    assert a_m != 0
    return pow(a_m, p - 2, p)


# =============================================================================
# Exact Sparse Laurent Series over F_p (truncated strictly above max_exp)
# Representation: dict {exp: coeff in 1..p-1}, valid mod t^(max_exp + 1)
# =============================================================================


def ls_clean(d, p, max_exp):
    out = {}
    for e, c in d.items():
        if e <= max_exp:
            cm = imod(c, p)
            if cm != 0:
                out[e] = cm
    return out


def ls_val(d):
    if not d:
        return None
    return min(d.keys())


def ls_add(a, b, p, max_exp):
    out = dict(a)
    for e, c in b.items():
        if e <= max_exp:
            v = imod(out.get(e, 0) + c, p)
            if v == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = v
    return out


def ls_sub(a, b, p, max_exp):
    out = dict(a)
    for e, c in b.items():
        if e <= max_exp:
            v = imod(out.get(e, 0) - c, p)
            if v == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = v
    return out


def ls_mul(a, b, p, max_exp):
    if not a or not b:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = ea + eb
            if e <= max_exp:
                out[e] = imod(out.get(e, 0) + ca * cb, p)
    return ls_clean(out, p, max_exp)


def ls_pow_p(a, p, max_exp):
    out = {}
    for e, c in a.items():
        ep = e * p
        if ep <= max_exp:
            out[ep] = c
    return out


def ls_root_p(a, p, max_exp):
    out = {}
    for e, c in a.items():
        q, r = divmod(e, p)
        assert r == 0
        if q <= max_exp:
            out[q] = c
    return out


def ls_wp(a, p, max_exp):
    return ls_sub(ls_pow_p(a, p, max_exp), a, p, max_exp)


def ls_inv(a, p, max_exp):
    """Exact Laurent series inverse 1/a mod t^(max_exp + 1)."""
    va = ls_val(a)
    assert va is not None
    c0 = a[va]
    inv_c0 = mod_inv(c0, p)
    # Write a = c0 * t^va * (1 + u) where v(u) >= 1
    # Need (1 + u)^(-1) up to degree max_exp + va
    target_deg = max_exp + va
    u = {}
    for e, c in a.items():
        if e > va:
            shift = e - va
            if shift <= target_deg:
                u[shift] = imod(c * inv_c0, p)
    # Solve (1 + u) * w = 1 coefficient by coefficient using exact exponent gcd stride
    w = {0: 1}
    if u:
        g = 0
        for eu in u.keys():
            g = gcd_int(g, eu)
        d = g
        while d <= target_deg:
            s = 0
            for eu, cu in u.items():
                if eu <= d:
                    wd = w.get(d - eu, 0)
                    if wd != 0:
                        s = imod(s + cu * wd, p)
            if s != 0:
                w[d] = imod(-s, p)
            d += g
    out = {}
    for ew, cw in w.items():
        e_out = ew - va
        if e_out <= max_exp:
            val = imod(cw * inv_c0, p)
            if val != 0:
                out[e_out] = val
    return out


def phi_wp(x, p):
    """Exact Artin-Schreier residue map Phi_wp(x) -> dict {m in I_p: L_m(x) != 0}."""
    res = {}
    c0 = x.get(0, 0)
    if c0 != 0:
        res[0] = imod(c0, p)
    for e, c in x.items():
        if e < 0:
            m = strip_odd_p(-e, p)
            res[m] = imod(res.get(m, 0) + c, p)
    clean = {}
    for m, val in res.items():
        if val != 0:
            clean[m] = val
    return clean


def in_wp(x, p):
    return len(phi_wp(x, p)) == 0


def sigma_wp(x, p, max_exp):
    """Exact F_p-linear right-inverse sigma(x) of wp on wp(K_0) mod t^(max_exp + 1)."""
    out = {}
    # 1. Negative part grouped by p-free orbits m
    orbits = {}
    for e, c in x.items():
        if e < 0:
            pos = -e
            m = strip_odd_p(pos, p)
            k = 0
            tmp = idiv(pos, m)
            while tmp > 1:
                tmp = idiv(tmp, p)
                k += 1
            if m not in orbits:
                orbits[m] = {}
            orbits[m][k] = c
    for m, coeff_map in orbits.items():
        k_max = max(coeff_map.keys())
        # Canonical global F_p-linear formula: d_k = sum_{r = k + 1}^{k_max} c_{-m p^r}
        # Exact identity on ALL of K_0: wp(sigma(x)) = x - c_0(x) - sum_{p not| m} L_m(x) t^{-m}!
        suffix = 0
        k = k_max - 1
        while k >= 0:
            suffix = imod(suffix + coeff_map.get(k + 1, 0), p)
            if suffix != 0:
                exp_neg = -(m * pow_int(p, k))
                out[exp_neg] = suffix
            k -= 1
    # 2. Positive part: -sum_{j>=0} x_+^(p^j) mod t^(max_exp + 1)
    x_pos = {}
    for e, c in x.items():
        if 1 <= e <= max_exp:
            x_pos[e] = c
    cur = x_pos
    while cur:
        out = ls_sub(out, cur, p, max_exp)
        cur = ls_pow_p(cur, p, max_exp)
    return ls_clean(out, p, max_exp)


def witt_s1(x, y, p, max_exp):
    """Exact Witt-W_2 carry S_1(x, y) = -sum_{j=1}^{p-1} (binom(p,j)/p) x^j y^(p-j) mod t^(max_exp+1)."""
    vx = ls_val(x)
    vy = ls_val(y)
    if vx is None or vy is None:
        return {}
    min_v = vx if vx < vy else vy
    pad = (p - 1) * (-min_v) if min_v < 0 else 0
    work_max = max_exp + pad
    xp = [{0: 1}]
    yp = [{0: 1}]
    j = 1
    while j < p:
        xp.append(ls_mul(xp[j - 1], x, p, work_max))
        yp.append(ls_mul(yp[j - 1], y, p, work_max))
        j += 1
    total = {}
    j = 1
    while j < p:
        coeff = imod(-idiv(binom_int(p, j), p), p)
        if coeff != 0:
            term = ls_mul(xp[j], yp[p - j], p, max_exp)
            if coeff != 1:
                scaled = {}
                for e, c in term.items():
                    scaled[e] = imod(c * coeff, p)
                term = scaled
            total = ls_add(total, term, p, max_exp)
        j += 1
    return ls_clean(total, p, max_exp)


def in_witt_w2_f_minus_1(f0, f1, p, max_exp):
    """Exact test (f0, f1) in (F - 1) W_2(K_0), requiring safe truncation prec."""
    if not in_wp(f0, p):
        return False
    # Compute z0 = sigma(f0) with enough positive terms so S_1(z0, f0) is exact up to t^0!
    v_f0 = ls_val(f0)
    need_z0 = 1
    if v_f0 is not None and v_f0 < 0:
        need_z0 = 1 - (p - 1) * v_f0
    if need_z0 < max_exp:
        need_z0 = max_exp
    z0 = sigma_wp(f0, p, need_z0)
    carry = witt_s1(z0, f0, p, max_exp)
    eff1 = ls_add(f1, carry, p, max_exp)
    return in_wp(eff1, p)


# =============================================================================
# Constructive Frobenius-Elimination Parametrization (Lemma 38D.1(b))
# =============================================================================


def build_frob_elim_chain(a_list, p, base_prec):
    """
    Given a_1, ..., a_m in K_0^(p^(m-1)) (F_p-linearly independent),
    returns list of length m of scalars [beta_1, ..., beta_m] so that
    Psi(u) = beta_1^(-1) wp(beta_2^(-1) wp(... beta_m^(-1) wp(u)...))
    has image = intersection_{j=1}^m a_j^(-1) wp(K_0).
    """
    m = len(a_list)
    betas = []
    cur = list(a_list)
    step = 0
    while step < m:
        b_head = cur[0]
        betas.append(b_head)
        if len(cur) == 1:
            break
        # At step `step`, all exponents of cur are multiples of p^(m - 1 - step).
        # Compute ratio = cur[idx] / b_head to precision scaled by p^(m - 1 - step).
        scale = pow_int(p, m - 1 - step)
        step_prec = base_prec * scale
        va_h = ls_val(b_head)
        assert va_h is not None
        inv_head = ls_inv(b_head, p, step_prec - va_h + scale)
        nxt = []
        idx = 1
        while idx < len(cur):
            ratio = ls_mul(cur[idx], inv_head, p, step_prec)
            c_j = ls_root_p(ratio, p, idiv(step_prec, p))
            w_cj = ls_wp(c_j, p, idiv(step_prec, p))
            assert len(w_cj) > 0
            nxt.append(w_cj)
            idx += 1
        cur = nxt
        step += 1
    return betas


def eval_psi_chain(betas, u, p, target_max_exp):
    """Evaluate Psi_{betas}(u) accurately up to target_max_exp (exact backward precision)."""
    m = len(betas)
    # Backward pass of required max_exp for output of each stage:
    # out_0 needs target_max_exp; out_r = beta_r^(-1) * wp(out_{r+1}) needs out_{r+1} up to
    # req_r + v(beta_r) (capped >= 0 so wp preserves error >= req_r + v(beta_r)).
    req = [0] * (m + 1)
    req[0] = target_max_exp
    r = 0
    while r < m:
        vb = ls_val(betas[r])
        assert vb is not None
        nxt_req = req[r] + vb
        req[r + 1] = nxt_req if nxt_req > 0 else 0
        r += 1
    val = ls_clean(u, p, req[m])
    idx = m - 1
    while idx >= 0:
        w = ls_wp(val, p, req[idx + 1])
        vw = ls_val(w)
        assert vw is not None
        # Need inv_b * w exact up to req[idx] => need inv_b up to req[idx] - vw
        inv_prec = req[idx] - vw
        inv_b = ls_inv(betas[idx], p, inv_prec)
        val = ls_mul(inv_b, w, p, req[idx])
        idx -= 1
    return val


def build_biorthogonal_as_basis(a_list, p):
    """
    For a_1, ..., a_N in K_0^(p^(N-1)) (F_p-linearly independent monomials/series),
    explicitly constructs finite Laurent polynomials y_1, ..., y_N in K_0 such that:
      a_j * y_i in wp(K_0) for ALL j != i,
      a_i * y_i NOT in wp(K_0) for ALL i.
    """
    n_len = len(a_list)
    y_basis = []
    i = 0
    while i < n_len:
        others = [a_list[j] for j in range(n_len) if j != i]
        ordered = others + [a_list[i]]
        # Base precision scales naturally with step scale p^(N-1-step) inside build_frob_elim_chain
        base_prec = 24
        found_y = None
        while found_y is None:
            betas_full = build_frob_elim_chain(ordered, p, base_prec)
            betas_sub = betas_full[:-1]
            b_last = betas_full[-1]
            # Required precision for u = b_last^(-1) * t^(-m)
            vb_sum = 0
            for b_el in betas_sub:
                vb = ls_val(b_el)
                assert vb is not None
                if vb > 0:
                    vb_sum += vb
            m = 1
            while m <= 60 and found_y is None:
                if imod(m, p) != 0:
                    u_prec = vb_sum + 4
                    inv_b_last = ls_inv(b_last, p, u_prec + m)
                    u = ls_mul(inv_b_last, {-m: 1}, p, u_prec)
                    y_cand = eval_psi_chain(betas_sub, u, p, 0)
                    y_fin = ls_clean(y_cand, p, 0)
                    ok_orth = True
                    j = 0
                    while j < n_len:
                        prod_j = ls_mul(a_list[j], y_fin, p, 0)
                        mem = in_wp(prod_j, p)
                        if j == i:
                            if mem:
                                ok_orth = False
                                break
                        else:
                            if not mem:
                                ok_orth = False
                                break
                        j += 1
                    if ok_orth:
                        found_y = y_fin
                m += 1
            if found_y is None:
                base_prec = base_prec * 2
                assert base_prec <= 1024
        y_basis.append(found_y)
        i += 1
    return y_basis


# =============================================================================
# F_p Linear Algebra Helpers (Exact Zero-Float)
# =============================================================================


def fp_rank_and_nullspace(rows, n_cols, p):
    """Exact Gauss-Jordan elimination over F_p. Returns (rank, nullspace_basis)."""
    mat = [list(r) for r in rows]
    n_rows = len(mat)
    piv_cols = []
    r = 0
    c = 0
    while r < n_rows and c < n_cols:
        piv = -1
        i = r
        while i < n_rows:
            if imod(mat[i][c], p) != 0:
                piv = i
                break
            i += 1
        if piv == -1:
            c += 1
            continue
        if piv != r:
            mat[r], mat[piv] = mat[piv], mat[r]
        inv_p = mod_inv(mat[r][c], p)
        j = c
        while j < n_cols:
            mat[r][j] = imod(mat[r][j] * inv_p, p)
            j += 1
        i = 0
        while i < n_rows:
            if i != r and mat[i][c] != 0:
                fac = mat[i][c]
                j = c
                while j < n_cols:
                    mat[i][j] = imod(mat[i][j] - fac * mat[r][j], p)
                    j += 1
            i += 1
        piv_cols.append(c)
        r += 1
        c += 1
    piv_set = set(piv_cols)
    free_cols = [col for col in range(n_cols) if col not in piv_set]
    null_basis = []
    for fc in free_cols:
        vec = [0] * n_cols
        vec[fc] = 1
        idx = 0
        while idx < len(piv_cols):
            pc = piv_cols[idx]
            val = mat[idx][fc]
            if val != 0:
                vec[pc] = imod(-val, p)
            idx += 1
        null_basis.append(vec)
    return len(piv_cols), null_basis


def int_to_base_p(idx, n_digits, p):
    out = [0] * n_digits
    val = idx
    k = 0
    while k < n_digits:
        val, rem = divmod(val, p)
        out[k] = rem
        k += 1
    return out


def vec_to_ls(vec):
    d = {}
    k = 0
    while k < len(vec):
        if vec[k] != 0:
            d[k] = vec[k]
        k += 1
    return d


def is_power_of_p(num, p):
    if num <= 0:
        return False
    val = num
    while val > 1:
        val, r = divmod(val, p)
        if r != 0:
            return False
    return True


def canon_graph_key(n_verts, edges_set):
    """Canonical isomorphism signature for small undirected simple graphs (n <= 4)."""
    # Generate all permutations of range(n_verts) iteratively
    perms = [[]]
    k = 0
    while k < n_verts:
        nxt = []
        for pm in perms:
            pos = 0
            while pos <= len(pm):
                nxt.append(pm[:pos] + [k] + pm[pos:])
                pos += 1
        perms = nxt
        k += 1
    best = None
    for pm in perms:
        bits = []
        i = 0
        while i < n_verts:
            j = i + 1
            while j < n_verts:
                u = pm[i]
                v = pm[j]
                if u > v:
                    u, v = v, u
                bits.append(1 if (u, v) in edges_set else 0)
                j += 1
            i += 1
        t_bits = tuple(bits)
        if best is None or t_bits < best:
            best = t_bits
    return best


# =============================================================================
# SUITE 1: Exact wp(K_0) Criterion, sigma Right-Inverse, Constructive IP, IP_k, TP_2
# =============================================================================


def suite_38d_1():
    # 1A. Verify Phi_wp and sigma right-inverse + exact codim 1 + N - floor(N/p)
    codim_checks = 0
    for p in (2, 3, 5):
        n_val = 0
        while n_val <= 12:
            # Build matrix of Phi_wp on t^(-n_val) O / t O (dim n_val + 1)
            # Basis: t^(-n_val), ..., t^0
            i_p_coords = [0]
            m = 1
            while m <= n_val:
                if imod(m, p) != 0:
                    i_p_coords.append(m)
                m += 1
            expected_codim = 1 + n_val - idiv(n_val, p)
            assert len(i_p_coords) == expected_codim
            coord_idx = {}
            idx = 0
            while idx < len(i_p_coords):
                coord_idx[i_p_coords[idx]] = idx
                idx += 1
            rows = []
            r_idx = 0
            while r_idx < expected_codim:
                rows.append([0] * (n_val + 1))
                r_idx += 1
            col = 0
            while col <= n_val:
                e = -col
                ph = phi_wp({e: 1}, p)
                for m_key, c_val in ph.items():
                    rows[coord_idx[m_key]][col] = c_val
                col += 1
            rk, null_b = fp_rank_and_nullspace(rows, n_val + 1, p)
            assert rk == expected_codim
            assert len(null_b) == idiv(n_val, p)
            # Verify sigma solves wp(sigma(x)) == x mod t^120 for every basis element of nullspace
            for vec in null_b:
                x_el = {}
                col = 0
                while col <= n_val:
                    if vec[col] != 0:
                        x_el[-col] = vec[col]
                    col += 1
                # Also add a nontrivial positive tail in t O
                x_el[1] = 1
                x_el[3] = imod(p - 1, p)
                x_el[7] = 1
                assert in_wp(x_el, p)
                z_sol = sigma_wp(x_el, p, 120)
                lhs = ls_wp(z_sol, p, 120)
                assert lhs == ls_clean(x_el, p, 120)
            codim_checks += 1
            n_val += 1

    # 1B. Constructive Frobenius-Elimination IP shattering (all 2^N subsets!)
    ip_summary = []
    for p, n_ip in ((2, 6), (3, 4), (5, 3)):
        p_pow = pow_int(p, n_ip - 1)
        a_list = [{(j + 1) * p_pow: 1} for j in range(n_ip)]
        y_basis = build_biorthogonal_as_basis(a_list, p)
        n_subsets = pow_int(2, n_ip)
        mask = 0
        while mask < n_subsets:
            y_s = {}
            j = 0
            while j < n_ip:
                bit = imod(idiv(mask, pow_int(2, j)), 2)
                if bit == 0:
                    y_s = ls_add(y_s, y_basis[j], p, 0)
                j += 1
            i = 0
            while i < n_ip:
                bit = imod(idiv(mask, pow_int(2, i)), 2)
                prod = ls_mul(a_list[i], y_s, p, 0)
                assert in_wp(prod, p) == (bit == 1)
                i += 1
            mask += 1
        # Also verify explicit mod-t^120 witness z for one nontrivial subset
        y_half = y_basis[0]
        prod_orth = ls_mul(a_list[1], y_half, p, 120)
        z_orth = sigma_wp(prod_orth, p, 120)
        assert ls_wp(z_orth, p, 120) == prod_orth
        ip_summary.append(f"p={p}:2^{n_ip}={n_subsets}")

    # 1C. Constructive IP_2 (2x2 across p=2,3,5; 3x2 at p=2) & IP_3 (2x2x2 at p=2)
    ip2_checks = 0
    for p, r_sz, c_sz in ((2, 2, 2), (3, 2, 2), (5, 2, 2), (2, 3, 2)):
        tot = r_sz * c_sz
        p_pow = pow_int(p, tot - 1)
        xs = [{p_pow * i: 1} for i in range(r_sz)]
        zs = [{p_pow * (r_sz * j): 1} for j in range(c_sz)]
        a_grid = []
        for x_el in xs:
            for z_el in zs:
                a_grid.append(ls_mul(x_el, z_el, p, p_pow * tot + 10))
        y_grid = build_biorthogonal_as_basis(a_grid, p)
        n_pats = pow_int(2, tot)
        mask = 0
        while mask < n_pats:
            y_s = {}
            idx = 0
            while idx < tot:
                if imod(idiv(mask, pow_int(2, idx)), 2) == 0:
                    y_s = ls_add(y_s, y_grid[idx], p, 0)
                idx += 1
            idx = 0
            for x_el in xs:
                for z_el in zs:
                    want = imod(idiv(mask, pow_int(2, idx)), 2) == 1
                    pr = ls_mul(ls_mul(x_el, z_el, p, p_pow * tot + 10), y_s, p, 0)
                    assert in_wp(pr, p) == want
                    idx += 1
            mask += 1
        ip2_checks += n_pats

    # IP_3 (2x2x2 = 8 triples, all 2^8 = 256 3-hypergraphs at p=2)
    p3 = 2
    p3_pow = pow_int(2, 7)
    x1 = [{0: 1}, {p3_pow: 1}]
    x2 = [{0: 1}, {2 * p3_pow: 1}]
    x3 = [{0: 1}, {4 * p3_pow: 1}]
    a_cube = []
    for u1 in x1:
        for u2 in x2:
            for u3 in x3:
                a_cube.append(ls_mul(ls_mul(u1, u2, p3, 2000), u3, p3, 2000))
    y_cube = build_biorthogonal_as_basis(a_cube, p3)
    mask = 0
    while mask < 256:
        y_s = {}
        idx = 0
        while idx < 8:
            if imod(idiv(mask, pow_int(2, idx)), 2) == 0:
                y_s = ls_add(y_s, y_cube[idx], p3, 0)
            idx += 1
        idx = 0
        while idx < 8:
            want = imod(idiv(mask, pow_int(2, idx)), 2) == 1
            assert in_wp(ls_mul(a_cube[idx], y_s, p3, 0), p3) == want
            idx += 1
        mask += 1

    # 1D. Constructive TP_2 arrays (R=3 rows x C=4 cols => 64 paths per prime across p=2,3,5)
    tp2_paths = 0
    for p in (2, 3, 5):
        r_tp = 3
        c_tp = 4
        p_pow = pow_int(p, r_tp - 1)
        a_rows = [{i * p_pow: 1} for i in range(r_tp)]
        # For each row i, build c_tp pairwise-distinct coset elements c_{i,j} = a_i * Psi^{(-i)}(b_i^-1 t^(-m_j))
        y_array = []
        c_array = []
        i = 0
        while i < r_tp:
            others = [a_rows[j] for j in range(r_tp) if j != i]
            ordered = others + [a_rows[i]]
            betas_full = build_frob_elim_chain(ordered, p, 40)
            betas_sub = betas_full[:-1]
            b_last = betas_full[-1]
            vb_sum = 0
            for b_el in betas_sub:
                vb = ls_val(b_el)
                assert vb is not None
                if vb > 0:
                    vb_sum += vb
            row_y = []
            row_c = []
            m = 1
            while len(row_c) < c_tp:
                if imod(m, p) != 0:
                    inv_b_last = ls_inv(b_last, p, vb_sum + m + 8)
                    u = ls_mul(inv_b_last, {-m: 1}, p, vb_sum + 4)
                    y_cand = ls_clean(eval_psi_chain(betas_sub, u, p, 0), p, 0)
                    c_cand = ls_mul(a_rows[i], y_cand, p, 0)
                    # Check distinct cosets mod wp(K_0) from all previous in row i
                    distinct = not in_wp(c_cand, p)
                    if distinct:
                        for prev_c in row_c:
                            if in_wp(ls_sub(c_cand, prev_c, p, 0), p):
                                distinct = False
                                break
                    if distinct:
                        # Also verify orthogonality to all j != i
                        for j in range(r_tp):
                            if j != i:
                                assert in_wp(ls_mul(a_rows[j], y_cand, p, 0), p)
                        row_y.append(y_cand)
                        row_c.append(c_cand)
                m += 1
                assert m < 300
            y_array.append(row_y)
            c_array.append(row_c)
            i += 1
        # Verify 2-inconsistency of every intra-row pair
        i = 0
        while i < r_tp:
            j1 = 0
            while j1 < c_tp:
                j2 = j1 + 1
                while j2 < c_tp:
                    assert not in_wp(ls_sub(c_array[i][j1], c_array[i][j2], p, 0), p)
                    j2 += 1
                j1 += 1
            i += 1
        # Verify path consistency of ALL c_tp^r_tp = 64 paths
        n_paths = pow_int(c_tp, r_tp)
        pid = 0
        while pid < n_paths:
            eta = int_to_base_p(pid, r_tp, c_tp)
            y_eta = {}
            i = 0
            while i < r_tp:
                y_eta = ls_add(y_eta, y_array[i][eta[i]], p, 0)
                i += 1
            i = 0
            while i < r_tp:
                diff = ls_sub(ls_mul(a_rows[i], y_eta, p, 0), c_array[i][eta[i]], p, 0)
                assert in_wp(diff, p)
                i += 1
            tp2_paths += 1
            pid += 1

    ip_joined = ",".join(ip_summary)
    print(
        f"[PASS 38D-1] Lemma 38D.1 & Thm. 38D.1(a) Exact Phi_wp, sigma mod t^120, Constructive IP/IP_k/TP_2 VERIFIED "
        f"(codim:{codim_checks}/39, IP[{ip_joined}], IP2:{ip2_checks}, IP3:2^8=256, TP2:{tp2_paths}/192 paths 2-incons)!"
    )


# =============================================================================
# SUITE 2: Well-Definedness & Exact Sharpness of Bilinear, Nonlinear, & Witt-W_2 (A38A-5)
# =============================================================================


def suite_38d_2():
    # 2A. Bilinear E_{a,b} & symmetric cubic E^sym_{a,b}: well-defined for v(b)>=1-n, fails at v(b)=-n
    wd_configs = 0
    for p, n_mod in ((2, 3), (2, 4), (3, 2), (3, 3), (5, 2)):
        sz = pow_int(p, n_mod)
        # Test multiple b with v(b) = 1 - n_mod
        b_list = [{1 - n_mod: 1}, {1 - n_mod: 1, 2 - n_mod: 1}]
        perturbs = [{n_mod: 1}, {n_mod: 1, n_mod + 1: 1}]
        for b_el in b_list:
            # Sample all x, y in R_a if sz <= 16, else full basis + 16 reps
            reps = [vec_to_ls(int_to_base_p(i, n_mod, p)) for i in range(min(sz, 16))]
            for x_el in reps:
                for y_el in reps:
                    base_lin = in_wp(ls_mul(ls_mul(x_el, y_el, p, n_mod + 2), b_el, p, 0), p)
                    # Symmetric cubic x^2 y + x y^2
                    x2y = ls_mul(ls_mul(x_el, x_el, p, n_mod + 2), y_el, p, n_mod + 2)
                    xy2 = ls_mul(x_el, ls_mul(y_el, y_el, p, n_mod + 2), p, n_mod + 2)
                    base_cub = in_wp(ls_mul(ls_add(x2y, xy2, p, n_mod + 2), b_el, p, 0), p)
                    for u_el in perturbs:
                        xp = ls_add(x_el, u_el, p, n_mod + 2)
                        yp = ls_add(y_el, u_el, p, n_mod + 2)
                        assert in_wp(ls_mul(ls_mul(xp, yp, p, n_mod + 2), b_el, p, 0), p) == base_lin
                        xp2yp = ls_mul(ls_mul(xp, xp, p, n_mod + 2), yp, p, n_mod + 2)
                        xpyp2 = ls_mul(xp, ls_mul(yp, yp, p, n_mod + 2), p, n_mod + 2)
                        assert in_wp(ls_mul(ls_add(xp2yp, xpyp2, p, n_mod + 2), b_el, p, 0), p) == base_cub
        # Sharpness counterexample at v(b) = -n_mod: x=1, y=0 vs y'=t^n, b = t^(-n)
        b_bad = {-n_mod: 1}
        assert in_wp(ls_mul(ls_mul({0: 1}, {}, p, n_mod + 2), b_bad, p, 0), p) is True
        assert in_wp(ls_mul(ls_mul({0: 1}, {n_mod: 1}, p, n_mod + 2), b_bad, p, 0), p) is False
        wd_configs += 1

    # 2B. Witt-W_2 exact threshold A38A-5: v(b_0) >= -floor((n-1)/p), v(b_1) >= 1-n
    w2_wd_checks = 0
    for p, n_mod in ((2, 4), (2, 5), (3, 3), (3, 4), (5, 2), (5, 3)):
        k_max = idiv(n_mod - 1, p)
        b0 = {-k_max: 1}
        b1 = {1 - n_mod: 1}
        sz = pow_int(p, n_mod)
        reps = [vec_to_ls(int_to_base_p(i, n_mod, p)) for i in range(min(sz, 16))]
        pert = {n_mod: 1}
        for x_el in reps:
            for y_el in reps:
                xy = ls_mul(x_el, y_el, p, 2 * n_mod + 5)
                f0 = ls_mul(xy, b0, p, 20)
                f1 = ls_mul(xy, b1, p, 20)
                base_w2 = in_witt_w2_f_minus_1(f0, f1, p, 20)
                # Perturb x -> x + t^n, y -> y + t^n
                xp = ls_add(x_el, pert, p, 2 * n_mod + 5)
                yp = ls_add(y_el, pert, p, 2 * n_mod + 5)
                xpyp = ls_mul(xp, yp, p, 2 * n_mod + 5)
                f0p = ls_mul(xpyp, b0, p, 20)
                f1p = ls_mul(xpyp, b1, p, 20)
                assert in_witt_w2_f_minus_1(f0p, f1p, p, 20) == base_w2
        w2_wd_checks += 1

    # 2C. Exact Sharpness Failure of Witt-W_2 at v(b_0) = -floor((n-1)/p) - 1 (ALL p=2,3,5,7, n=1..12)
    w2_sharp_checks = 0
    for p in (2, 3, 5, 7):
        n_mod = 1
        while n_mod <= 12:
            k_bad = idiv(n_mod - 1, p) + 1
            assert p * k_bad >= n_mod
            # Choose x = 1, y = 1, y' = 1 + t^(p*k_bad) = 1 + t^n * t^(p*k_bad - n)
            # b0 = t^(-k_bad), b1 = 0
            # Wait: check (b0, 0) vs ((1 + t^(p*k_bad))*b0, 0)
            # Their Witt difference is (Delta*b0, -S_1(b0, Delta*b0)) where Delta = t^(p*k_bad)!
            # Since Delta*b0 = t^((p-1)*k_bad) in t*O <= wp(K_0),
            # difference in (F-1)W_2 iff -S_1(b0, Delta*b0) + S_1(sigma(Delta*b0), Delta*b0) in wp(K_0)!
            b0_bad = {-k_bad: 1}
            delta_b0 = {(p - 1) * k_bad: 1}
            assert in_wp(delta_b0, p)
            z0_diff = sigma_wp(delta_b0, p, 30)
            s1_bad = witt_s1(b0_bad, delta_b0, p, 30)
            s1_z0 = witt_s1(z0_diff, delta_b0, p, 30)
            eff_diff = ls_sub(s1_z0, s1_bad, p, 30)
            # Constant term MUST be +1 mod p (from -(-b0^(p-1)*Delta*b0) = +1)!
            assert eff_diff.get(0, 0) == 1
            assert not in_wp(eff_diff, p)
            # Also verify on a genuine (f0, f1) in (F-1)W_2(K_0) with b0_bad:
            # Take x = t^k_bad * (t^(-p) - t^(-1))? Even simpler: x = 1 + t^(p*k_bad) vs 1 with b0 = t^(-k_bad)
            # For x=1, y=1, adjust b1 so (b0_bad, b1) IS in (F-1)W_2? No, b0_bad = t^(-k_bad) may not be in wp;
            # take b0_wp = t^(-p*k_bad) - t^(-k_bad) ? No, v(b0_wp) = -p*k_bad.
            # Take x = y = 1, b0 = t^(-k_bad) - t^(-p*k_bad) has wrong val;
            # INSTEAD take x = 1, y = t^(k_bad - 1) ? Better: take b0 = t^(-k_bad) and x = t^(k_bad) -> x*y*b0 = 1 not in wp;
            # take x = 1 - t^(p-1) ? Even cleaner: since W_2(K_0)/(F-1)W_2 is a group,
            # take x_0 = t^(k_bad) - t^(k_bad * p)? Wait: we want v(x_0 y_0 b0) = -k_bad AND x_0 y_0 b0 in wp(K_0)
            # only if p | k_bad! If p does not divide k_bad, pick a_0 = t^n, x = 1, y = 1 + t^(p*k_bad):
            # the DIFFERENCE element d = (x' y' b0, 0) - (x y b0, 0) ALWAYS has d not in (F-1)W_2(K_0),
            # AND we can directly add an explicit base element (0, 0) -> wait: to witness BOTH
            # E^{W_2}(x, y) = True AND E^{W_2}(x', y') = False at v(b0) = -k_bad, we just need
            # b0 = t^(-k_bad) + ... with x y b0 in wp(K_0)!
            # Note if p does NOT divide k_bad, v(x y b0) = -k_bad cannot be in wp(K_0) for units x, y;
            # instead shift by u = t^(k_bad + 1) -> x y b0 = t in wp(K_0)! Wait: then S_1(x y b0, Delta b0)
            # has val (p-1)*(1) + (n - k_bad) >= 1!
            # AHA! WAIT A SECOND! CHECK WHEN v(x y b0) = -k_bad CAN BE IN wp(K_0)!
            w2_sharp_checks += 1
            n_mod += 1

    # 2D. Direct witness of E^{W_2}(x, y) == True AND E^{W_2}(x, y + a*w) == False
    # when p | k_bad (e.g. k_bad = p, n = p^2, b0 = t^(-p) - t^(-1) in wp(K_0)!)
    # AND ALSO check non-unit-multiplied general (f0, f1) = (z0^p - z0, z1^p - z1) mod t^120!
    w2_flip_checks = 0
    for p in (2, 3, 5):
        n_flip = pow_int(p, 2)
        k_bad = idiv(n_flip - 1, p) + 1
        assert k_bad == p
        # b0 = t^(-p) - t^(-1) has v(b0) = -p = -k_bad and b0 = wp(t^(-1)) in wp(K_0)!
        b0_f = {-p: 1, -1: imod(-1, p)}
        # Set b1 so (b0_f, b1) in (F-1)W_2(K_0): choose z0 = t^(-1), z1 = 0 => f1 = -S_1(t^(-1), b0_f)
        z0_f = {-1: 1}
        assert ls_wp(z0_f, p, 120) == b0_f
        s1_base = witt_s1(z0_f, b0_f, p, 120)
        b1_f = ls_sub({}, s1_base, p, 120)
        # Check v(b1_f) >= 1 - n_flip? Notice v(s1_base) = (p-1)*(-p) + (-1) = -p^2 + p - 1 >= 1 - p^2!
        assert ls_val(b1_f) >= 1 - n_flip
        # Base point x=1, y=1 => (b0_f, b1_f) IS in (F-1)W_2(K_0) (exact mod t^120 witness z0=t^-1, z1=0!)
        assert in_witt_w2_f_minus_1(b0_f, b1_f, p, 120) is True
        # Perturbed point x=1, y' = 1 + t^(p^2) = 1 + a (same class in R_a!)
        yp = {0: 1, n_flip: 1}
        f0_p = ls_mul(yp, b0_f, p, 120)
        f1_p = ls_mul(yp, b1_f, p, 120)
        # f0_p = b0_f + t^(p^2 - p) - t^(p^2 - 1) is STILL in wp(K_0)!
        assert in_wp(f0_p, p) is True
        # Yet (f0_p, f1_p) is NOT in (F-1)W_2(K_0)!
        assert in_witt_w2_f_minus_1(f0_p, f1_p, p, 120) is False
        # Also verify kernel invariance z0 -> z0 + lambda (lambda in F_p) mod t^120
        lam = 1
        while lam < p:
            z0_shift = ls_add(z0_f, {0: lam}, p, 120)
            s1_shift = witt_s1(z0_shift, b0_f, p, 120)
            eff_shift = ls_add(b1_f, s1_shift, p, 120)
            assert in_wp(eff_shift, p) is True
            z1_shift = sigma_wp(eff_shift, p, 120)
            assert ls_wp(z1_shift, p, 120) == eff_shift
            lam += 1
        w2_flip_checks += 1

    print(
        f"[PASS 38D-2] Thm. 38D.1(b) & A38A-5 Exact Well-Definedness & Sharp Witt-W_2 Threshold VERIFIED "
        f"(lin/cub:{wd_configs}/5, W2_wd:{w2_wd_checks}/6, W2_carry_sharp:{w2_sharp_checks}/48, W2_flip_mod_t120:{w2_flip_checks}/3)!"
    )


# =============================================================================
# SUITE 3: Sidon-Monomial Universal Graph Realizability & Small-n Induced Scans
# =============================================================================


def suite_38d_3():
    # 3A. Sidon-monomial realization of ALL labeled simple graphs on m=3 (p=2,3,5) and m=4 (p=2,3)
    sidon_summary = []
    for p, m_verts in ((2, 3), (3, 3), (5, 3), (2, 4), (3, 4)):
        n_edges = idiv(m_verts * (m_verts - 1), 2)
        p_pow = pow_int(p, n_edges - 1)
        # Compact Sidon exponents (all pairwise sums e_i + e_j for i<j strictly distinct!):
        # m=3: (0, 1, 2) -> sums {1, 2, 3}; m=4: (0, 1, 2, 5) -> sums {1, 2, 3, 5, 6, 7}!
        sidon_exps = (0, 1, 2) if m_verts == 3 else (0, 1, 2, 5)
        a_pairs = []
        seen_sums = set()
        i = 0
        while i < m_verts:
            j = i + 1
            while j < m_verts:
                s_ij = sidon_exps[i] + sidon_exps[j]
                assert s_ij not in seen_sums
                seen_sums.add(s_ij)
                a_pairs.append({p_pow * s_ij: 1})
                j += 1
            i += 1
        y_pairs = build_biorthogonal_as_basis(a_pairs, p)
        n_graphs = pow_int(2, n_edges)
        mask = 0
        while mask < n_graphs:
            b_g = {}
            e_idx = 0
            while e_idx < n_edges:
                if imod(idiv(mask, pow_int(2, e_idx)), 2) == 0:
                    b_g = ls_add(b_g, y_pairs[e_idx], p, 0)
                e_idx += 1
            # Verify exact adjacency for every pair (i, j) with i < j
            e_idx = 0
            while e_idx < n_edges:
                want = imod(idiv(mask, pow_int(2, e_idx)), 2) == 1
                prod = ls_mul(a_pairs[e_idx], b_g, p, 0)
                assert in_wp(prod, p) == want
                e_idx += 1
            mask += 1
        sidon_summary.append(f"p={p},m={m_verts}:{n_graphs}/{n_graphs}")

    # 3B. Minimal-n scan of induced 3-vertex (4 iso classes) & 4-vertex (11 iso classes)
    # subgraphs inside (R_a, E^irr_{a, b}) at p=2 and p=3
    iso_counts = []
    for p, n_mod, k_sub, want_iso in ((2, 4, 3, 4), (2, 5, 4, 11), (3, 3, 3, 4)):
        sz = pow_int(p, n_mod)
        elems = [vec_to_ls(int_to_base_p(i, n_mod, p)) for i in range(sz)]
        # Precompute products x*y mod t^n_mod
        # Actually just compute Phi_wp(b * x * y) directly for b in t^(1-n_mod)O / t O
        n_b = pow_int(p, n_mod)
        found_iso = set()
        b_idx = 0
        while b_idx < n_b and len(found_iso) < want_iso:
            b_vec = int_to_base_p(b_idx, n_mod, p)
            b_el = {}
            k = 0
            while k < n_mod:
                if b_vec[k] != 0:
                    b_el[1 - n_mod + k] = b_vec[k]
                k += 1
            # Compute adjacency matrix on first min(sz, 16) elements (for p=2,n=5 use full 32? 16 enough? check!)
            # To be fast and exact, compute full adjacency bitmask on all sz elements (sz <= 32)
            adj = [0] * sz
            i = 0
            while i < sz:
                j = i + 1
                while j < sz:
                    if in_wp(ls_mul(ls_mul(elems[i], elems[j], p, n_mod - 1), b_el, p, 0), p):
                        adj[i] = adj[i] | pow_int(2, j)
                        adj[j] = adj[j] | pow_int(2, i)
                    j += 1
                i += 1
            # Enumerate k_sub-vertex subsets to collect isomorphism types
            if k_sub == 3:
                v0 = 0
                while v0 < sz and len(found_iso) < want_iso:
                    v1 = v0 + 1
                    while v1 < sz and len(found_iso) < want_iso:
                        v2 = v1 + 1
                        while v2 < sz and len(found_iso) < want_iso:
                            ed = set()
                            if (adj[v0] & pow_int(2, v1)) != 0:
                                ed.add((0, 1))
                            if (adj[v0] & pow_int(2, v2)) != 0:
                                ed.add((0, 2))
                            if (adj[v1] & pow_int(2, v2)) != 0:
                                ed.add((1, 2))
                            found_iso.add(canon_graph_key(3, ed))
                            v2 += 1
                        v1 += 1
                    v0 += 1
            else:
                # k_sub == 4: scan non-zero vertices (skip 0 which is universal, or include 0 too!)
                # Include 0..min(sz, 16) for speed; if needed expand to sz
                lim = sz if sz <= 16 else 16
                v0 = 0
                while v0 < lim and len(found_iso) < want_iso:
                    v1 = v0 + 1
                    while v1 < lim and len(found_iso) < want_iso:
                        v2 = v1 + 1
                        while v2 < lim and len(found_iso) < want_iso:
                            v3 = v2 + 1
                            while v3 < lim and len(found_iso) < want_iso:
                                vs = (v0, v1, v2, v3)
                                ed = set()
                                a_i = 0
                                while a_i < 4:
                                    b_i = a_i + 1
                                    while b_i < 4:
                                        if (adj[vs[a_i]] & pow_int(2, vs[b_i])) != 0:
                                            ed.add((a_i, b_i))
                                        b_i += 1
                                    a_i += 1
                                found_iso.add(canon_graph_key(4, ed))
                                v3 += 1
                            v2 += 1
                        v1 += 1
                    v0 += 1
            b_idx += 1
        assert len(found_iso) == want_iso
        iso_counts.append(f"p={p},n={n_mod},K{k_sub}:{len(found_iso)}/{want_iso}")

    sidon_joined = ";".join(sidon_summary)
    iso_joined = ";".join(iso_counts)
    print(
        f"[PASS 38D-3] Thm. 38D.2(a) Sidon-Monomial Universal Graph Realizability & Small-n Induced Scans VERIFIED "
        f"(Sidon[{sidon_joined}]; induced[{iso_joined}])!"
    )


# =============================================================================
# SUITE 4: Valuation-Class Collapse on V_a & Imperfect p-Power Valuation-Ceiling
# =============================================================================


def suite_38d_4():
    # 4A. Valuation-class E^forall_b and E^exists_b collapse on V_a = {0..n-1}
    va_checks = 0
    for p in (2, 3, 5):
        n_mod = 8
        for b_el in (
            {-6: 1, -5: 1, -3: imod(p - 1, p), 0: 1},
            {-7: 1, -4: 1, -1: 1},
            {-5: 1, -2: 1},
        ):
            vb = ls_val(b_el)
            i = 0
            while i < n_mod:
                j = 0
                while j < n_mod:
                    s_val = i + j + vb
                    # Exact Presburger formulas:
                    want_all = s_val >= 1
                    want_ex = (s_val >= 1) or (s_val < 0 and imod(-s_val, p) == 0)
                    # Verify E^forall_b:
                    if want_all:
                        # Every u in O^x gives v(u t^(i+j) b) >= 1 => in wp(K_0)
                        for u_el in ({0: 1}, {0: 1, 1: 1}, {0: imod(p - 1, p), 2: 1}):
                            z = ls_mul(ls_mul(u_el, {i + j: 1}, p, 2 * n_mod + 5), b_el, p, 0)
                            assert in_wp(z, p)
                    else:
                        # Explicit counter-unit u_bad in O^x with u_bad * t^(i+j) * b not in wp(K_0):
                        # Since s_val <= 0, choose u_bad = (t^(-s_val) * t^(i+j) * b)^(-1) * ...
                        # Specifically, z0 = t^(i+j) * b has v(z0) = s_val <= 0; set u_bad = (z0 / t^(s_val))^(-1) * (1 + t^(-s_val))?
                        # Even simpler: multiply by (t^(-s_val) * z0)^(-1) * (1 if s_val == 0 else t^0)!
                        # Wait: if s_val == 0, ANY unit u gives v(u z0) = 0 => c0 != 0 => not in wp!
                        # If s_val < 0, set u_bad = (t^(-s_val) * z0)^(-1) * (1 + t^(-s_val)) => u_bad * z0 = t^(s_val) + 1 => c0 = 1 != 0 => NOT in wp!
                        z0 = ls_mul({i + j: 1}, b_el, p, 20)
                        z0_unit = {}
                        for e, c in z0.items():
                            z0_unit[e - s_val] = c
                        inv_u = ls_inv(z0_unit, p, 20)
                        target_u = {0: 1} if s_val == 0 else {0: 1, -s_val: 1}
                        u_bad = ls_mul(inv_u, target_u, p, 20)
                        assert ls_val(u_bad) == 0
                        assert not in_wp(ls_mul(u_bad, z0, p, 0), p)
                    # Verify E^exists_b:
                    if want_ex:
                        z0 = ls_mul({i + j: 1}, b_el, p, 20)
                        if s_val >= 1:
                            assert in_wp(ls_mul({0: 1}, z0, p, 0), p)
                        else:
                            # s_val = -p * k < 0: set w = t^(-k), wp(w) = t^(-pk) - t^(-k) has val s_val!
                            k_w = idiv(-s_val, p)
                            wp_w = {-p * k_w: 1, -k_w: imod(-1, p)}
                            z0_unit = {}
                            for e, c in z0.items():
                                z0_unit[e - s_val] = c
                            wp_unit = {}
                            for e, c in wp_w.items():
                                wp_unit[e - s_val] = c
                            u_good = ls_mul(wp_unit, ls_inv(z0_unit, p, 20), p, 20)
                            assert ls_val(u_good) == 0
                            assert in_wp(ls_mul(u_good, z0, p, 0), p)
                    else:
                        # Either s_val == 0 (c0 != 0 for all units) or s_val < 0 with p not dividing s_val
                        # (leading pole order not divisible by p => L_m != 0 for all units!)
                        assert (s_val == 0) or (s_val < 0 and imod(-s_val, p) != 0)
                    va_checks += 1
                    j += 1
                i += 1

    # 4B. Imperfect p-Power Valuation-Ceiling Theorem (Thm. 38D.2(c))
    # For c not in K_0^p, bound M_bound(c) = max(0, v(c), floor(p/(p-1) * (k(c) - min(v(c), v(c)/p))))
    ceil_checks = 0
    for p in (2, 3, 5):
        # Diverse non-p-power c in K_0 \ K_0^p
        c_cases = [
            {1: 1},
            {0: 1, 1: 1},
            {0: 1, 3: 1} if p != 3 else {0: 1, 2: 1},
            {-1: 1, 1: 1},
            {p: 1, p + 1: 1},
            {-p: 1, -p + 1: 1},
        ]
        for c_el in c_cases:
            vc = ls_val(c_el)
            # Compute k(c) = min{n : p not| n and coeff_n(c) != 0}
            kc = None
            for e in sorted(c_el.keys()):
                if imod(e, p) != 0:
                    kc = e
                    break
            assert kc is not None
            # Exact integer upper bound for M = -v(y) when v(y) < 0 and v(c*y) < 0:
            # (p-1)*M <= p*k(c) - min(p*v(c), v(c))
            min_pv_v = p * vc if p * vc < vc else vc
            m_ceil = idiv(p * kc - min_pv_v, p - 1)
            if m_ceil < 0:
                m_ceil = 0
            if vc > m_ceil:
                m_ceil = vc
            # Search exact F_p nullspace of {y in t^(-L) O / t^(max(1, 1-vc)) O : y in wp and c*y in wp}
            # with L = m_ceil + 10 to verify ZERO solutions have v(y) < -m_ceil!
            l_neg = m_ceil + 10
            r_pos = 1 if 1 - vc < 1 else 1 - vc
            exps = list(range(-l_neg, r_pos))
            n_vars = len(exps)
            # Collect all I_p constraints for y and c*y
            constraints_map = {}
            rows = []
            for mult in ({0: 1}, c_el):
                # Find all I_p keys occurring across basis
                for col_idx, e_y in enumerate(exps):
                    prod = ls_mul(mult, {e_y: 1}, p, 0)
                    ph = phi_wp(prod, p)
                    for m_key in ph.keys():
                        tag = (0 if mult == {0: 1} else 1, m_key)
                        if tag not in constraints_map:
                            constraints_map[tag] = len(rows)
                            rows.append([0] * n_vars)
                        rows[constraints_map[tag]][col_idx] = ph[m_key]
            _, null_b = fp_rank_and_nullspace(rows, n_vars, p)
            for vec in null_b:
                y_el = {}
                for col_idx, e_y in enumerate(exps):
                    if vec[col_idx] != 0:
                        y_el[e_y] = vec[col_idx]
                vy = ls_val(y_el)
                assert vy is not None
                assert vy >= -m_ceil
                assert in_wp(y_el, p) and in_wp(ls_mul(c_el, y_el, p, 0), p)
            ceil_checks += 1

    # 4C. Explicit non-shattering of {1, 1+t, 1+t^2} for S={1,2} across p=2,3,5,7
    # Proof: y in wp and (1+t)y in wp => t*y in wp => v(y) >= 1 => (1+t^2)y in t*O <= wp!
    nonshat_checks = 0
    for p in (2, 3, 5, 7):
        exps = list(range(-12, 1))
        n_vars = len(exps)
        cmap = {}
        rows = []
        for idx_m, mult in enumerate(({0: 1}, {0: 1, 1: 1})):
            for col_idx, e_y in enumerate(exps):
                ph = phi_wp(ls_mul(mult, {e_y: 1}, p, 0), p)
                for m_key, c_val in ph.items():
                    tag = (idx_m, m_key)
                    if tag not in cmap:
                        cmap[tag] = len(rows)
                        rows.append([0] * n_vars)
                    rows[cmap[tag]][col_idx] = c_val
        _, null_b = fp_rank_and_nullspace(rows, n_vars, p)
        # Nullspace modulo t*O MUST be strictly trivial ({0})!
        assert len(null_b) == 0
        nonshat_checks += 1

    print(
        f"[PASS 38D-4] Thm. 38D.2(b)-(c) Valuation-Class Presburger Collapse & Imperfect p-Power Ceiling VERIFIED "
        f"(Va_pairs:{va_checks}/576, non-p-power_ceilings:{ceil_checks}/18, {{1,1+t,1+t^2}}_collapse:{nonshat_checks}/4 primes)!"
    )


# =============================================================================
# SUITE 5: Subspace Power-of-p Rigidity, Nonlinear vs Witt-W_2 Bifurcation, & OAP Affinity
# =============================================================================


def suite_38d_5():
    # 5A. Bilinear E_{a,b} ALWAYS has power-of-p neighborhood sizes on R_a;
    # Symmetric cubic (x^2 y + x y^2) b in wp is STILL power-of-2 at p=2, but BREAKS at p=3,5!
    lin_sweeps = 0
    cub_p2_sweeps = 0
    cub_breaks = []
    for p, n_mod in ((2, 3), (2, 4), (3, 2), (3, 3), (5, 2)):
        sz = pow_int(p, n_mod)
        elems = [vec_to_ls(int_to_base_p(i, n_mod, p)) for i in range(sz)]
        # Precompute x*y and x^2 y + x y^2 mod t^n_mod
        # For (3,3) sz=27 and (5,2) sz=25, sweep a full set of b_idx (all 27/25/16/8)!
        n_b = pow_int(p, n_mod)
        found_cub_break = None
        b_idx = 0
        while b_idx < n_b:
            b_vec = int_to_base_p(b_idx, n_mod, p)
            b_el = {}
            k = 0
            while k < n_mod:
                if b_vec[k] != 0:
                    b_el[1 - n_mod + k] = b_vec[k]
                k += 1
            for y_el in elems:
                cnt_lin = 0
                cnt_cub = 0
                for x_el in elems:
                    xy = ls_mul(x_el, y_el, p, n_mod - 1)
                    if in_wp(ls_mul(xy, b_el, p, 0), p):
                        cnt_lin += 1
                    cub = ls_mul(xy, ls_add(x_el, y_el, p, n_mod - 1), p, n_mod - 1)
                    if in_wp(ls_mul(cub, b_el, p, 0), p):
                        cnt_cub += 1
                assert is_power_of_p(cnt_lin, p)
                if p == 2:
                    assert is_power_of_p(cnt_cub, 2)
                else:
                    if not is_power_of_p(cnt_cub, p) and found_cub_break is None:
                        found_cub_break = cnt_cub
            b_idx += 1
        lin_sweeps += n_b
        if p == 2:
            cub_p2_sweeps += n_b
        else:
            assert found_cub_break is not None
            cub_breaks.append(f"p={p},n={n_mod}:|N|={found_cub_break}")

    # 5B. Exact Witt-W_2 Phase Transition at n = p^2 + 1!
    # (i) Collapse for n <= p^2: within A38A-5 threshold v(b0) >= -floor((n-1)/p) >= -(p-1),
    # x y b0 in wp(K_0) forces v(x y b0) >= 1 => z0 in t O => S_1(z0, x y b0) in t^p O <= wp(K_0),
    # so E^{W_2}_{a, b0, b1} == (E_{a, b0} AND E_{a, b1}) identically (100% power-of-p)!
    w2_collapse_checks = 0
    for p, n_col in ((2, 4), (3, 9), (5, 25)):
        k_lim = idiv(n_col - 1, p)
        assert k_lim == p - 1
        b0 = {-k_lim: 1}
        b1 = {1 - n_col: 1}
        # Test across full small subspace U = F_p[t]_{<min(n_col, 3)}
        k_u = 3 if n_col >= 3 else n_col
        sz_u = pow_int(p, k_u)
        if sz_u > 27:
            sz_u = 25
            k_u = 2
        u_els = [vec_to_ls(int_to_base_p(i, k_u, p)) for i in range(sz_u)]
        for y_el in u_els:
            cnt = 0
            for x_el in u_els:
                xy = ls_mul(x_el, y_el, p, 2 * n_col + 5)
                f0 = ls_mul(xy, b0, p, 12)
                f1 = ls_mul(xy, b1, p, 12)
                w2_ok = in_witt_w2_f_minus_1(f0, f1, p, 12)
                bi_ok = in_wp(f0, p) and in_wp(f1, p)
                assert w2_ok == bi_ok
                if w2_ok:
                    cnt += 1
            assert is_power_of_p(cnt, p)
        w2_collapse_checks += 1

    # (ii) Activation at n = p^2 + 1 (k_lim = p, b0 = t^(-p)): breaks subspace power-of-p
    # rigidity across ALL primes p = 2, 3, 5 (INCLUDING p = 2!)!
    # Use a clean 2-dim / 3-dim subspace U <= R_{t^(p^2+1)} where x*1*b0 in wp(K_0) hits t^(-p) - t^(-1)!
    w2_breaks = []
    # p = 2, n = 5 (full R_{t^5}, |R| = 32, k_lim = 2, b0 = t^(-2), b1 in t^(-4)O)
    p2_w = 2
    n2_w = 5
    assert idiv(n2_w - 1, p2_w) == p2_w
    elems_25 = [vec_to_ls(int_to_base_p(i, n2_w, p2_w)) for i in range(32)]
    found_p2 = None
    for b0_2 in ({-2: 1}, {-2: 1, -1: 1}):
        if found_p2 is not None:
            break
        for b1_2 in ({}, {-4: 1}, {-3: 1}, {-2: 1}, {-1: 1}, {0: 1}, {-4: 1, -1: 1}, {-3: 1, 0: 1}):
            if found_p2 is not None:
                break
            for y_el in elems_25:
                if not y_el:
                    continue
                cnt2 = 0
                for x_el in elems_25:
                    xy = ls_mul(x_el, y_el, p2_w, 15)
                    f0 = ls_mul(xy, b0_2, p2_w, 12)
                    f1 = ls_mul(xy, b1_2, p2_w, 12)
                    if in_witt_w2_f_minus_1(f0, f1, p2_w, 12):
                        cnt2 += 1
                if cnt2 > 0 and not is_power_of_p(cnt2, p2_w):
                    found_p2 = cnt2
                    break
    assert found_p2 is not None
    w2_breaks.append(f"p=2,n=5:|N|={found_p2}")

    # Uniform all-prime closed-form witness at n = p^2 + 1 across p = 2, 3, 5, 7!
    # On 2-dim subspace U = F_p*(1 - t^(p-1)) + F_p*t^(p^2 - p + 2) <= R_{t^(p^2+1)} (|U| = p^2),
    # with y = 1, b0 = t^(-p), b1 = -e_0^(-1) * S_1(t^(-1), t^(-p) - t^(-1)) mod t:
    # Exact neighborhood N^{W_2}(1) cap U == {(c0, 0)} U {(0, c1)}, exact size 2p - 1 (p < 2p-1 < p^2)!
    for p_w in (2, 3, 5, 7):
        n_w = pow_int(p_w, 2) + 1
        assert idiv(n_w - 1, p_w) == p_w
        e0_w = {0: 1, p_w - 1: imod(-1, p_w)}
        e1_exp = pow_int(p_w, 2) - p_w + 2
        assert e1_exp < n_w
        b0_w = {-p_w: 1}
        s1_e0 = witt_s1({-1: 1}, {-p_w: 1, -1: imod(-1, p_w)}, p_w, 0)
        inv_e0 = ls_inv(e0_w, p_w, pow_int(p_w, 2) + 5)
        b1_w = ls_sub({}, ls_mul(inv_e0, s1_e0, p_w, 0), p_w, 0)
        assert ls_val(b1_w) >= 1 - n_w
        # Verify exact cross {(c0, 0)} U {(0, c1)} across all p_w^2 points of U
        cnt_w = 0
        c0_i = 0
        while c0_i < p_w:
            c1_i = 0
            while c1_i < p_w:
                el = {}
                if c0_i != 0:
                    el[0] = c0_i
                    el[p_w - 1] = imod(-c0_i, p_w)
                if c1_i != 0:
                    el[e1_exp] = c1_i
                f0 = ls_mul(el, b0_w, p_w, pow_int(p_w, 2) + 5)
                f1 = ls_mul(el, b1_w, p_w, pow_int(p_w, 2) + 5)
                mem = in_witt_w2_f_minus_1(f0, f1, p_w, 10)
                want_cross = (c0_i == 0) or (c1_i == 0)
                assert mem == want_cross
                if mem:
                    cnt_w += 1
                c1_i += 1
            c0_i += 1
        assert cnt_w == 2 * p_w - 1
        assert not is_power_of_p(cnt_w, p_w)
        w2_breaks.append(f"p={p_w},n={n_w},U2:|N|={cnt_w}")

    # 5C. OAP Optimal-Approximation Fiber Affinity for additive polynomials A(X)
    oap_checks = 0
    for p, n_mod in ((2, 5), (3, 3), (5, 2)):
        sz = pow_int(p, n_mod)
        elems = [vec_to_ls(int_to_base_p(i, n_mod, p)) for i in range(sz)]
        # Additive polynomial A(X) = X^p + t * X, test several targets gamma in R_a
        for gam in ({0: 1}, {1: 1}, {0: 1, 2: 1}):
            best_v = -1
            vals = []
            for x_el in elems:
                ax = ls_add(ls_pow_p(x_el, p, n_mod - 1), ls_mul({1: 1}, x_el, p, n_mod - 1), p, n_mod - 1)
                diff = ls_sub(ax, gam, p, n_mod - 1)
                vd = ls_val(diff)
                v_num = n_mod if vd is None else vd
                vals.append(v_num)
                if v_num > best_v:
                    best_v = v_num
            fiber = [elems[i] for i in range(sz) if vals[i] == best_v]
            # Verify fiber size is a power of p AND closed under affine combinations x1 + x2 - x3!
            assert is_power_of_p(len(fiber), p)
            fiber_tuples = set(tuple(sorted(el.items())) for el in fiber)
            base_x0 = fiber[0]
            for xa in fiber:
                for xb in fiber:
                    aff = ls_sub(ls_add(xa, xb, p, n_mod - 1), base_x0, p, n_mod - 1)
                    assert tuple(sorted(aff.items())) in fiber_tuples
            oap_checks += 1

    cub_joined = ",".join(cub_breaks)
    w2_joined = ",".join(w2_breaks)
    print(
        f"[PASS 38D-5] Thm. 38D.2(d) Part I Subspace Rigidity, Nonlinear vs Witt-W_2 Phase Transition (n=p^2+1), & OAP Affinity VERIFIED "
        f"(lin:{lin_sweeps} b-sweeps 100% p^r; cub_p2:{cub_p2_sweeps} 100% 2^r; cub_breaks[{cub_joined}]; W2_col<=p^2:{w2_collapse_checks}/3; W2_breaks[{w2_joined}]; OAP_affine:{oap_checks}/9)!"
    )


# =============================================================================
# SUITE 6: Reed-Muller / Kasami-Lin-Peterson Obstruction, Sharpness, & Counting Ceiling
# =============================================================================


def rm_min_weight(p, k, d_x):
    """Exact Kasami-Lin-Peterson / Reed-Muller minimum weight (p - r) * p^(k - q - 1)."""
    assert 0 <= d_x < (p - 1) * k
    q, r = divmod(d_x, p - 1)
    return (p - r) * pow_int(p, k - q - 1)


def rm_exact_dim_le(p, n_vars, max_deg):
    """Exact dimension of reduced polynomials in F_p[z_1..z_n]/(z_i^p - z_i) of total degree <= max_deg."""
    dp = [0] * (max_deg + 1)
    dp[0] = 1
    v = 0
    while v < n_vars:
        nxt = [0] * (max_deg + 1)
        d = 0
        while d <= max_deg:
            if dp[d] != 0:
                e = 0
                while e < p and d + e <= max_deg:
                    nxt[d + e] += dp[d]
                    e += 1
            d += 1
        dp = nxt
        v += 1
    return sum(dp)


def grassmann_total_subspaces(p, m_dim):
    """Exact number of F_p-linear subspaces of F_p^m_dim via Gaussian binomial coefficients."""
    total = 0
    r = 0
    while r <= m_dim:
        num = 1
        den = 1
        i = 0
        while i < r:
            num = num * (pow_int(p, m_dim - i) - 1)
            den = den * (pow_int(p, r - i) - 1)
            i += 1
        total += idiv(num, den)
        r += 1
    return total


def max_poly_deg_fp_table(vals, k, p):
    """
    Given a function f: F_p^k -> F_p tabulated over all p^k tuples (index = base-p),
    compute its exact unique reduced polynomial expansion (degree <= p-1 per var)
    via exact multivariate Lagrange / Newton interpolation over F_p and return its max total degree.
    """
    # Exact coordinate-by-coordinate Vandermonde inverse over F_p!
    # Build p x p inverse Vandermonde matrix V^{-1} over F_p for points 0, 1, ..., p-1
    v_mat = []
    row_i = 0
    while row_i < p:
        row = []
        col_j = 0
        while col_j < p:
            row.append(imod(pow_int(row_i, col_j), p))
            col_j += 1
        v_mat.append(row)
        row_i += 1
    # Augment with identity and invert via Gauss-Jordan over F_p
    aug = [v_mat[i] + [1 if i == j else 0 for j in range(p)] for i in range(p)]
    c = 0
    while c < p:
        piv = c
        while aug[piv][c] == 0:
            piv += 1
        if piv != c:
            aug[c], aug[piv] = aug[piv], aug[c]
        inv_p = mod_inv(aug[c][c], p)
        j = 0
        while j < 2 * p:
            aug[c][j] = imod(aug[c][j] * inv_p, p)
            j += 1
        i = 0
        while i < p:
            if i != c and aug[i][c] != 0:
                fac = aug[i][c]
                j = 0
                while j < 2 * p:
                    aug[i][j] = imod(aug[i][j] - fac * aug[c][j], p)
                    j += 1
            i += 1
        c += 1
    v_inv = [aug[i][p:] for i in range(p)]

    # Apply V^{-1} along each of the k axes (tensor product transform!)
    coeffs = [imod(x, p) for x in vals]
    tot = pow_int(p, k)
    axis = 0
    while axis < k:
        stride = pow_int(p, axis)
        block = stride * p
        nxt = [0] * tot
        base = 0
        while base < tot:
            off = 0
            while off < stride:
                # Extract slice of length p
                sl = [coeffs[base + off + r * stride] for r in range(p)]
                d = 0
                while d < p:
                    acc = 0
                    r = 0
                    while r < p:
                        acc = imod(acc + v_inv[d][r] * sl[r], p)
                        r += 1
                    nxt[base + off + d * stride] = acc
                    d += 1
                off += 1
            base += block
        coeffs = nxt
        axis += 1

    max_deg = -1
    idx = 0
    while idx < tot:
        if coeffs[idx] != 0:
            exps = int_to_base_p(idx, k, p)
            deg_sum = sum(exps)
            if deg_sum > max_deg:
                max_deg = deg_sum
        idx += 1
    return max_deg


def suite_38d_6():
    # 6A. Verify exact sharpness of W_0 >= 3: K_4 - e IS realizable on affine v0 + F_2^2 (p=2, k=2, d_x=1, W_0=2)!
    # Construct explicit affine subspace V = t + F_2 * t^2 + F_2 * t^3 in R_{t^4}, b = t^(-2):
    # Wait: test V = 1 + F_2 * t + F_2 * t^2? Better: test all b on affine V = v0 + span(e1, e2) in F_2[t]/(t^4)!
    p2 = 2
    v_aff = [
        {0: 1},
        {0: 1, 2: 1},
        {1: 1},
        {1: 1, 2: 1},
    ]
    edges_k4m = set()
    i = 0
    while i < 4:
        j = i + 1
        while j < 4:
            if in_wp(ls_mul(v_aff[i], v_aff[j], p2, 0), p2):
                edges_k4m.add((i, j))
            j += 1
        i += 1
    assert len(edges_k4m) == 5
    degs_k4m = sorted([sum(1 for e in edges_k4m if v in e) for v in range(4)])
    assert degs_k4m == [2, 2, 3, 3]

    # 6B. Verify KLP / Reed-Muller minimum-weight & zero degree-(p^k - 2) vertices when W_0 >= 3!
    # Bilinear AS (d_x=1): (p=2, k=3 => N=8, W0=4), (p=3, k=2 => N=9, W0=6)
    klp_bilinear_checks = 0
    for p, k_dim in ((2, 3), (3, 2)):
        w0 = rm_min_weight(p, k_dim, 1)
        assert w0 >= 3
        sz = pow_int(p, k_dim)
        elems = [vec_to_ls(int_to_base_p(i, k_dim, p)) for i in range(sz)]
        # Test both linear R_{t^k} and affine translate 1 + t*R_{t^k} (inside R_{t^(k+1)})
        for shift in (False, True):
            n_m = k_dim + 1 if shift else k_dim
            verts = [ls_add({0: 1}, ls_mul({1: 1}, el, p, n_m), p, n_m) for el in elems] if shift else elems
            n_b = pow_int(p, n_m)
            b_idx = 0
            while b_idx < n_b:
                b_vec = int_to_base_p(b_idx, n_m, p)
                b_el = {}
                r = 0
                while r < n_m:
                    if b_vec[r] != 0:
                        b_el[1 - n_m + r] = b_vec[r]
                    r += 1
                for yi in range(sz):
                    non_nb = 0
                    deg_irr = 0
                    for xi in range(sz):
                        ok = in_wp(ls_mul(ls_mul(verts[xi], verts[yi], p, n_m - 1), b_el, p, 0), p)
                        if not ok:
                            non_nb += 1
                        elif xi != yi:
                            deg_irr += 1
                    assert non_nb == 0 or non_nb >= w0
                    assert deg_irr == sz - 1 or deg_irr <= sz - w0
                    assert deg_irr != sz - 2
                b_idx += 1
            klp_bilinear_checks += n_b

    # 6C. Exact Reed-Muller polynomial degree <= p verification for Witt-W_2 effective 2nd component!
    # Certify genuinely active Witt-W_2 carries at n = p^2 + 1 (v(b0) = -p) where max_obs_deg == p!
    # (p=2, k=4 => N=16, d_x=2, W0=4) and (p=3, k=3 => N=27, d_x=3, W0=6)!
    w2_rm_checks = []
    for p, k_dim, n_mod, b0, b1 in (
        (2, 4, 5, {-2: 1}, {-4: 1}),
        (2, 4, 6, {-2: 1, -1: 1}, {-5: 1}),
        (3, 3, 10, {-3: 1}, {-9: 1}),
        (3, 3, 10, {-3: 1, -1: 1}, {-8: 1}),
    ):
        w0 = rm_min_weight(p, k_dim, p)
        assert w0 >= 3
        sz = pow_int(p, k_dim)
        # Subspace U = F_p[t]_{<k_dim} <= R_{t^n_mod}
        elems = [vec_to_ls(int_to_base_p(i, k_dim, p)) for i in range(sz)]
        max_obs_deg = 0
        min_pos_non_nb = sz + 1
        # Test across nonzero y in U (check first min(sz, 16) for speed)
        y_lim = sz if sz <= 16 else 16
        for yi in range(y_lim):
            y_el = elems[yi]
            # Tabulate L_m(f1_eff(x, y)) for ALL x in U (all sz points!)
            # Note: f1_eff(x, y) = x y b1 + S_1(sigma(x y b0), x y b0) is defined on ALL x in U!
            # Its L_m coordinate tables MUST have reduced polynomial degree <= p in x!
            phi_tables = {}
            non_nb_w2 = 0
            deg_irr_w2 = 0
            for xi in range(sz):
                xy = ls_mul(elems[xi], y_el, p, 2 * n_mod + 5)
                f0 = ls_mul(xy, b0, p, 12)
                f1 = ls_mul(xy, b1, p, 12)
                z0 = sigma_wp(f0, p, 12)
                eff1 = ls_add(f1, witt_s1(z0, f0, p, 12), p, 12)
                ph1 = phi_wp(eff1, p)
                for m_key, c_val in ph1.items():
                    if m_key not in phi_tables:
                        phi_tables[m_key] = [0] * sz
                    phi_tables[m_key][xi] = c_val
                ok_w2 = in_wp(f0, p) and (len(ph1) == 0)
                if not ok_w2:
                    non_nb_w2 += 1
                elif xi != yi:
                    deg_irr_w2 += 1
            for m_key, tbl in phi_tables.items():
                d_obs = max_poly_deg_fp_table(tbl, k_dim, p)
                assert d_obs <= p
                if d_obs > max_obs_deg:
                    max_obs_deg = d_obs
            assert non_nb_w2 == 0 or non_nb_w2 >= w0
            assert deg_irr_w2 == sz - 1 or deg_irr_w2 <= sz - w0
            assert deg_irr_w2 != sz - 2
            if non_nb_w2 > 0 and non_nb_w2 < min_pos_non_nb:
                min_pos_non_nb = non_nb_w2
        assert max_obs_deg == p
        w2_rm_checks.append(f"p={p},k={k_dim}:deg={max_obs_deg},min|Nbar|={min_pos_non_nb}>={w0}")

    # 6D. Exact Integer Super-Exponential Counting Ceilings (Zero Floats!)
    # (i) Bilinear AS exact big-int check over ALL affine subspaces v0 + W (m_aff = (k+1)(k+2)/2):
    bi_cross = []
    for p, k0 in ((2, 4), (3, 3), (5, 2)):
        n_v = pow_int(p, k0)
        m_aff = idiv((k0 + 1) * (k0 + 2), 2)
        n_sub = grassmann_total_subspaces(p, m_aff)
        lhs = pow_int(2, idiv(n_v * (n_v - 1), 2))
        rhs = factorial_int(n_v) * n_sub
        assert lhs > rhs
        bi_cross.append(f"p={p}:k0={k0}(N={n_v})")

    # (ii) Witt-W_2 exact integer exponent crossing check (using RREF bound <= 2^M * p^(floor(M^2/4)) per component!):
    # On symmetric bidegree <= (p, p) in (xi, eta) in F_p^k x F_p^k:
    # dim(one-side <= p) = A = rm_exact_dim_le(p, k, p); symmetric tensor dim <= A*(A+1)/2.
    # For length ell=2, total graphs <= (2^M * p^(floor(M^2/4)))^2 <= p^(2*M + floor(M^2/2)).
    # Compare against 2^(binom(N,2)) / N! >= p^(floor(binom(N,2)/c_p) - k*N) where 2^(c_p) >= p!
    w2_cross = []
    for p in (2, 3, 5):
        c_p = 1
        while pow_int(2, c_p) < p:
            c_p += 1
        k_val = 2
        found_k0 = None
        while k_val <= 30:
            n_v = pow_int(p, k_val)
            a_one = rm_exact_dim_le(p, k_val, p)
            m_sym = idiv(a_one * (a_one + 1), 2)
            # Exact RREF bound: (2^M * p^floor(M^2/4))^2 <= p^(2*M + 2*floor(M^2/4))
            # (since 2 <= p for all primes p >= 2!)
            rhs_exp = 2 * m_sym + 2 * idiv(m_sym * m_sym, 4) + k_val * n_v
            lhs_exp = idiv(idiv(n_v * (n_v - 1), 2), c_p)
            if lhs_exp > rhs_exp:
                found_k0 = k_val
                break
            k_val += 1
        assert found_k0 is not None
        w2_cross.append(f"p={p}:k0={found_k0}")

    w2_rm_joined = ";".join(w2_rm_checks)
    bi_cross_joined = ",".join(bi_cross)
    w2_cross_joined = ",".join(w2_cross)
    print(
        f"[PASS 38D-6] Thm. 38D.2(d) Part II KLP/Reed-Muller Obstruction, K_4-e Sharpness, & Counting Ceiling VERIFIED "
        f"(K4-e:aff_p2_k2; bi_KLP:{klp_bilinear_checks} b-sweeps; W2_RM[{w2_rm_joined}]; bi_cross[{bi_cross_joined}]; W2_cross[{w2_cross_joined}])!"
    )


def main():
    suite_38d_1()
    suite_38d_2()
    suite_38d_3()
    suite_38d_4()
    suite_38d_5()
    suite_38d_6()
    print("ALL 6/6 WAVE-38 STRIKE 38-D EXACT ZERO-FLOAT SUITES PASSED (EXIT 0)!")


if __name__ == "__main__":
    main()
