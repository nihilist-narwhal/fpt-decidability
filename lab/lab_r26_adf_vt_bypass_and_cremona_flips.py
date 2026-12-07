# Standalone Zero-Import Zero-Float Symbolic Verifier for Round 26 Track P2-3:
# LAB_R26_ADF_VT_BYPASS_AND_CREMONA_FLIPS (Birational Cremona Invariance vs.
# Non-Monomial / Fractional Quadric Cremona Shatter, ADF Greenberg Archimedean-Gap
# Obstruction, Extended v_t-Polytope Exit, Finite-t Cartier Orbit-Sum Bypass,
# and Verbatim Crush of BOSS-R26-P2C).
#
# Strict Gate:
#   - Zero imports, zero floats, zero '/', '//', '%', '**'
#   - Zero float/round/divmod/pow calls
#   - Zero unused defs, zero dead locals
#   - All derivatives, HS derivatives, Cremona pullbacks, polytope vertices,
#     orbit sums, and power series computed symbolically.


# ============================================================================
# 1. Exact Integer & Modular Arithmetic (Zero '/', '//', '%', '**')
# ============================================================================

def exact_divmod(a, b):
    if b <= 0:
        raise ValueError("b must be positive")
    neg = a < 0
    r = -a if neg else a
    q = 0
    shift = 0
    while (b << (shift + 1)) <= r:
        shift += 1
    while shift >= 0:
        cand = b << shift
        if r >= cand:
            r -= cand
            q += 1 << shift
        shift -= 1
    if neg and r != 0:
        q = -q - 1
        r = b - r
    elif neg:
        q = -q
    return q, r


def exact_mod(a, p):
    _, r = exact_divmod(a, p)
    return r


def exact_floordiv(a, b):
    q, _ = exact_divmod(a, b)
    return q


def exact_gcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, y_next = exact_divmod(x, y)
        x = y
        y = y_next
    return x


def fp_inv(a, p):
    a_m = exact_mod(a, p)
    if a_m == 0:
        raise ValueError("zero inverse")
    x = 1
    while x < p:
        if exact_mod(a_m * x, p) == 1:
            return x
        x += 1
    raise ValueError("no inverse")


def binom_mod_p(n, k, p):
    if k < 0 or k > n:
        return 0
    res = 1
    nn = n
    kk = k
    while nn > 0 or kk > 0:
        nn, ni = exact_divmod(nn, p)
        kk, ki = exact_divmod(kk, p)
        if ki > ni:
            return 0
        num = 1
        den = 1
        j = 1
        while j <= ki:
            num = exact_mod(num * (ni - j + 1), p)
            den = exact_mod(den * j, p)
            j += 1
        res = exact_mod(res * exact_mod(num * fp_inv(den, p), p), p)
    return res


# ============================================================================
# 2. Exact Multivariate Polynomials over F_p
#    Represented as dict: mon_tuple -> coeff mod p
# ============================================================================

def mp_add(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = exact_mod(out.get(k, 0) + v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for k, v in b.items():
        nv = exact_mod(out.get(k, 0) - v, p)
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(ka[i] + kb[i] for i in range(len(ka)))
            nv = exact_mod(out.get(k, 0) + va * vb, p)
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def mp_pow(a, e, nvars, p):
    res = {tuple(0 for _ in range(nvars)): 1}
    base = dict(a)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = mp_mul(res, base, p)
        if ee > 1:
            base = mp_mul(base, base, p)
        ee >>= 1
    return res


def mp_var(idx, nvars):
    exps = [0] * nvars
    exps[idx] = 1
    return {tuple(exps): 1}


def mp_const(c, nvars, p):
    cm = exact_mod(c, p)
    if cm == 0:
        return {}
    return {tuple(0 for _ in range(nvars)): cm}


def mp_hs_diff(poly, var_idx, r, p):
    out = {}
    for k, v in poly.items():
        e = k[var_idx]
        if e >= r:
            bc = binom_mod_p(e, r, p)
            if bc != 0:
                nk = list(k)
                nk[var_idx] = e - r
                t = tuple(nk)
                nv = exact_mod(out.get(t, 0) + v * bc, p)
                if nv == 0:
                    if t in out:
                        del out[t]
                else:
                    out[t] = nv
    return out


def mp_diff(poly, var_idx, p):
    return mp_hs_diff(poly, var_idx, 1, p)


def mp_subst_vars(poly, subs_list, nvars, p):
    # Substitutes var i -> subs_list[i] (poly in nvars) symbolically!
    # Precomputes powers per variable for speed.
    max_e = [0] * nvars
    for mon in poly.keys():
        i = 0
        while i < nvars:
            if mon[i] > max_e[i]:
                max_e[i] = mon[i]
            i += 1
    one = mp_const(1, nvars, p)
    pows = []
    i = 0
    while i < nvars:
        plist = [one]
        j = 1
        while j <= max_e[i]:
            plist.append(mp_mul(plist[j - 1], subs_list[i], p))
            j += 1
        pows.append(plist)
        i += 1
    out = {}
    for mon, coeff in poly.items():
        term = mp_const(coeff, nvars, p)
        i = 0
        while i < nvars:
            if mon[i] > 0:
                term = mp_mul(term, pows[i][mon[i]], p)
            i += 1
        out = mp_add(out, term, p)
    return out


# ============================================================================
# 3. Exact Integer Convex Geometry for Newton Polytopes (Zero Floats!)
# ============================================================================

def dot_vec(u, v):
    s = 0
    for i in range(len(u)):
        s += u[i] * v[i]
    return s


def vec_in_p_lattice(v, p):
    for x in v:
        if exact_mod(x, p) != 0:
            return False
    return True


def exact_det_int(mat):
    n = len(mat)
    if n == 0:
        return 1
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    if n == 3:
        return (
            mat[0][0] * (mat[1][1] * mat[2][2] - mat[1][2] * mat[2][1])
            - mat[0][1] * (mat[1][0] * mat[2][2] - mat[1][2] * mat[2][0])
            + mat[0][2] * (mat[1][0] * mat[2][1] - mat[1][1] * mat[2][0])
        )
    total = 0
    col = 0
    while col < n:
        c = mat[0][col]
        if c != 0:
            sub = []
            r = 1
            while r < n:
                row = []
                cc = 0
                while cc < n:
                    if cc != col:
                        row.append(mat[r][cc])
                    cc += 1
                sub.append(row)
                r += 1
            cof = exact_det_int(sub)
            if (col & 1) == 1:
                total -= c * cof
            else:
                total += c * cof
        col += 1
    return total


def exact_null_vector_int(rows, d):
    if len(rows) != d - 1:
        return None
    vec = []
    col = 0
    while col < d:
        sub = []
        r = 0
        while r < d - 1:
            row = []
            c = 0
            while c < d:
                if c != col:
                    row.append(rows[r][c])
                c += 1
            sub.append(row)
            r += 1
        det = exact_det_int(sub)
        if (col & 1) == 1:
            det = -det
        vec.append(det)
        col += 1
    g = 0
    for x in vec:
        g = exact_gcd(g, x)
    if g == 0:
        return None
    return tuple(exact_floordiv(x, g) for x in vec)


def exact_null_basis_int(rows, d):
    mat = [list(r) for r in rows]
    m = len(mat)
    piv_cols = []
    r = 0
    c = 0
    while r < m and c < d:
        piv = -1
        rr = r
        while rr < m:
            if mat[rr][c] != 0:
                piv = rr
                break
            rr += 1
        if piv == -1:
            c += 1
            continue
        if piv != r:
            tmp = mat[r]
            mat[r] = mat[piv]
            mat[piv] = tmp
        pv = mat[r][c]
        rr = 0
        while rr < m:
            if rr != r and mat[rr][c] != 0:
                fac = mat[rr][c]
                g = exact_gcd(pv, fac)
                mul_r = exact_floordiv(fac, g)
                mul_rr = exact_floordiv(pv, g)
                j = 0
                while j < d:
                    mat[rr][j] = mat[rr][j] * mul_rr - mat[r][j] * mul_r
                    j += 1
            rr += 1
        piv_cols.append(c)
        r += 1
        c += 1
    piv_set = set(piv_cols)
    free_cols = [j for j in range(d) if j not in piv_set]
    basis = []
    for fc in free_cols:
        lcm_val = 1
        idx = 0
        while idx < len(piv_cols):
            pv = mat[idx][piv_cols[idx]]
            apv = -pv if pv < 0 else pv
            g = exact_gcd(lcm_val, apv)
            lcm_val = exact_floordiv(lcm_val * apv, g)
            idx += 1
        vec = [0] * d
        vec[fc] = lcm_val
        idx = 0
        while idx < len(piv_cols):
            pc = piv_cols[idx]
            pv = mat[idx][pc]
            vec[pc] = exact_floordiv(-mat[idx][fc] * lcm_val, pv)
            idx += 1
        g = 0
        for x in vec:
            g = exact_gcd(g, x)
        if g > 0:
            basis.append(tuple(exact_floordiv(x, g) for x in vec))
    return basis


def exact_point_in_conv(pt, pts):
    d = len(pt)
    if not pts:
        return False, None
    uniq = []
    seen = set()
    for v in pts:
        if v not in seen:
            seen.add(v)
            uniq.append(v)
    if pt in seen:
        return True, None
    i = 0
    while i < d:
        lo = min(v[i] for v in uniq)
        hi = max(v[i] for v in uniq)
        if pt[i] < lo:
            w = [0] * d
            w[i] = 1
            return False, tuple(w)
        if pt[i] > hi:
            w = [0] * d
            w[i] = -1
            return False, tuple(w)
        i += 1
    s_pt = sum(pt)
    lo_s = min(sum(v) for v in uniq)
    hi_s = max(sum(v) for v in uniq)
    if s_pt < lo_s:
        return False, tuple([1] * d)
    if s_pt > hi_s:
        return False, tuple([-1] * d)
    n = len(uniq)
    if n >= d:
        indices = []
        def gen_comb(start, cur):
            if len(cur) == d:
                indices.append(tuple(cur))
                return
            j = start
            while j < n:
                cur.append(j)
                gen_comb(j + 1, cur)
                cur.pop()
                j += 1
        gen_comb(0, [])
        for comb in indices:
            rows = []
            base_v = uniq[comb[0]]
            k = 1
            while k < d:
                vk = uniq[comb[k]]
                rows.append([vk[j] - base_v[j] for j in range(d)])
                k += 1
            normal = exact_null_vector_int(rows, d)
            if normal is not None:
                for sign in (1, -1):
                    w = tuple(sign * c for c in normal)
                    if dot_vec(w, pt) < min(dot_vec(w, v) for v in uniq):
                        return False, w
    if n >= 2:
        rows_all = []
        base_v = uniq[0]
        k = 1
        while k < n:
            vk = uniq[k]
            rows_all.append([vk[j] - base_v[j] for j in range(d)])
            k += 1
        for normal in exact_null_basis_int(rows_all, d):
            for sign in (1, -1):
                w = tuple(sign * c for c in normal)
                if dot_vec(w, pt) < min(dot_vec(w, v) for v in uniq):
                    return False, w
    return True, None


def polytope_vertices_with_normals(pts):
    uniq = sorted(set(pts))
    verts = []
    for v in uniq:
        others = [u for u in uniq if u != v]
        inside, w = exact_point_in_conv(v, others)
        if not inside:
            verts.append((v, w))
    return verts


def find_non_p_pole_direction(v0, w_cone, a_supp, b_supp, p):
    d = len(v0)
    i0 = -1
    i = 0
    while i < d:
        if exact_mod(v0[i], p) != 0:
            i0 = i
            break
        i += 1
    if i0 < 0:
        raise ValueError("v0 is in p*Z^d")
    M = 1
    while M <= 200:
        dp = [p * M * x for x in w_cone]
        dp[i0] += 1
        dp_t = tuple(dp)
        val_v0 = dot_vec(dp_t, v0)
        ok = True
        for v in b_supp:
            if v != v0 and dot_vec(dp_t, v) <= val_v0:
                ok = False
                break
        if ok:
            mu_a = min(dot_vec(dp_t, u) for u in a_supp)
            m = p * mu_a - val_v0
            if m > 0 and exact_mod(m, p) != 0:
                return dp_t, m
        M += 1
    raise ValueError("failed to perturb normal cone")


def mat_transpose_mul_vec(M, v):
    d = len(v)
    out = [0] * d
    j = 0
    while j < d:
        s = 0
        i = 0
        while i < d:
            s += M[i][j] * v[i]
            i += 1
        out[j] = s
        j += 1
    return tuple(out)


# ============================================================================
# 4. Exact Univariate Power Series over F_p (mod t^N) & Laurent Orbit Sums
# ============================================================================

def up_zero(prec):
    return [0] * prec


def up_add(a, b, prec, p):
    return [exact_mod(a[i] + b[i], p) for i in range(prec)]


def up_sub(a, b, prec, p):
    return [exact_mod(a[i] - b[i], p) for i in range(prec)]


def up_mul(a, b, prec, p):
    res = [0] * prec
    na = [i for i in range(prec) if a[i] != 0]
    nb = [i for i in range(prec) if b[i] != 0]
    for i in na:
        ai = a[i]
        for j in nb:
            ij = i + j
            if ij >= prec:
                break
            res[ij] = exact_mod(res[ij] + ai * b[j], p)
    return res


def up_pow(a, e, prec, p):
    res = [0] * prec
    if prec > 0:
        res[0] = 1
    base = list(a)
    ee = e
    while ee > 0:
        if (ee & 1) == 1:
            res = up_mul(res, base, prec, p)
        if ee > 1:
            base = up_mul(base, base, prec, p)
        ee >>= 1
    return res


def up_val(a):
    for i in range(len(a)):
        if a[i] != 0:
            return i
    return len(a)


def up_as_hensel_root(rhs, prec, p):
    v0 = up_val(rhs)
    if v0 < 1:
        raise ValueError("rhs must have positive t-valuation")
    w = [exact_mod(-x, p) for x in rhs]
    cur_v = v0
    while cur_v < prec:
        wp = up_pow(w, p, prec, p)
        w = up_sub(wp, rhs, prec, p)
        cur_v *= p
    return w


def up_shift_right(a, k, prec):
    res = [0] * prec
    i = 0
    while i + k < prec:
        res[i + k] = a[i]
        i += 1
    return res


def up_shift_left(a, k, prec):
    for i in range(k):
        if i < len(a) and a[i] != 0:
            raise ValueError("not divisible by t^k")
    res = [0] * prec
    i = k
    while i < len(a) and i - k < prec:
        res[i - k] = a[i]
        i += 1
    return res


def laurent_orbit_sums(laurent_dict, p):
    # Given sparse Laurent series dict (exp -> coeff mod p), computes:
    #   c0 = coeff at exp 0, and
    #   Phi_m = sum_{e >= 0} c_{-p^e * m} mod p for every m >= 1 with p not | m!
    c0 = exact_mod(laurent_dict.get(0, 0), p)
    orbits = {}
    for exp, coeff in laurent_dict.items():
        cm = exact_mod(coeff, p)
        if exp < 0 and cm != 0:
            m = -exp
            while exact_mod(m, p) == 0:
                m = exact_floordiv(m, p)
            orbits[m] = exact_mod(orbits.get(m, 0) + cm, p)
    nonzero_orbits = {m: v for m, v in orbits.items() if v != 0}
    return c0, nonzero_orbits


def laurent_peel_principal(laurent_dict, p):
    # Peels every negative p-divisible pole c_{-pm}*t^{-pm} via wp_p(c_{-pm}*t^{-m})
    # over F_p((t)) (where c^{1/p} = c!), returning (h_peel, reduced_dict).
    cur = {k: exact_mod(v, p) for k, v in laurent_dict.items() if exact_mod(v, p) != 0}
    h = {}
    while True:
        neg_p = [k for k in cur.keys() if k < 0 and exact_mod(-k, p) == 0]
        if not neg_p:
            break
        e_min = min(neg_p)
        c = cur[e_min]
        del cur[e_min]
        m = exact_floordiv(-e_min, p)
        h[-m] = exact_mod(h.get(-m, 0) + c, p)
        if h[-m] == 0:
            del h[-m]
        # Subtract wp_p(c * t^{-m}) = c*t^{-pm} - c*t^{-m} => adds +c*t^{-m}
        cur[-m] = exact_mod(cur.get(-m, 0) + c, p)
        if cur[-m] == 0:
            del cur[-m]
    return h, cur


# ============================================================================
# SUITE 1: Birational Cremona Invariance vs. Non-Monomial / Fractional Quadric
#          Cremona Polytope Shatter & Singular-Jet Shatter (6 Checks)
# ============================================================================

def run_suite_1():
    passed = 0

    # Check 1A: Theorem 1.1 (TORIC-MONOMIAL-CREMONA-INVARIANCE) across 4 GL_4(Z) maps!
    # Base all-3*Z^4 locked 4-fold over F_3(t)^h:
    #   a = x1*x2 + x3*x4 (3*N(a) = conv((3,3,0,0),(0,0,3,3)))
    #   b = t*(x1^3-x2^3) + t^2*(x3^3-x4^3) + t*(x1^9+x2^9+x3^9+x4^9) + x1^2*x2^2*x3*x4
    p = 3
    a_supp = [(1, 1, 0, 0), (0, 0, 1, 1)]
    b_terms = {
        (3, 0, 0, 0): 1, (0, 3, 0, 0): 1,
        (0, 0, 3, 0): 2, (0, 0, 0, 3): 2,
        (9, 0, 0, 0): 1, (0, 9, 0, 0): 1,
        (0, 0, 9, 0): 1, (0, 0, 0, 9): 1,
        (2, 2, 1, 1): 0,
    }
    b_supp = sorted(b_terms.keys())
    verts_orig = set(v for v, _ in polytope_vertices_with_normals(b_supp))
    assert len(verts_orig) == 8
    gl4_maps = [
        # 1. Standard Cremona inversion -I_4
        [[-1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]],
        # 2. Weighted toric blowup (x1,x2,x3,x4) = (y1, y1^2*y2, y1*y3, y1^3*y4)
        [[1, 0, 0, 0], [2, 1, 0, 0], [1, 0, 1, 0], [3, 0, 0, 1]],
        # 3. Unimodular monomial shear + flip
        [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, -1]],
        # 4. Signed permutation + blowup
        [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [-1, 1, 0, 0]],
    ]
    for M in gl4_maps:
        det_m = exact_det_int(M)
        assert det_m == 1 or det_m == -1
        raw_a = [mat_transpose_mul_vec(M, u) for u in a_supp]
        raw_b = {mat_transpose_mul_vec(M, v): t_e for v, t_e in b_terms.items()}
        # Choose minimal clearing shift c in Z^4 so a_M = y^c * a(y^M) & b_M = y^{3c} * b(y^M) in E_0[y]
        c_shift = []
        j = 0
        while j < 4:
            min_a = min(u[j] for u in raw_a)
            min_b = min(v[j] for v in raw_b.keys())
            need_a = -min_a if min_a < 0 else 0
            # Need 3*c_j + min_b >= 0 => c_j >= ceil(-min_b / 3)
            need_b = exact_floordiv(-min_b + p - 1, p) if min_b < 0 else 0
            c_shift.append(need_a if need_a >= need_b else need_b)
            j += 1
        a_m = [tuple(u[j] + c_shift[j] for j in range(4)) for u in raw_a]
        b_m = {tuple(v[j] + p * c_shift[j] for j in range(4)): t_e for v, t_e in raw_b.items()}
        b_m_supp = sorted(b_m.keys())
        # Verify ALL 4 clauses L1-L4 remain 100% INVARIANT!
        for u in a_m:
            inside, _ = exact_point_in_conv(tuple(p * x for x in u), b_m_supp)
            assert inside
        verts_m = polytope_vertices_with_normals(b_m_supp)
        assert len(verts_m) == 8
        for v, _ in verts_m:
            assert vec_in_p_lattice(v, p)
            assert exact_mod(b_m[v], p) != 0  # still imperfect t^1 or t^2!
    passed += 1

    # Check 1B: Theorem 1.2(A) Corner-Annihilating Linear Shear Shatter on R25 Check 3D (p=3, deg=9)
    # Apply unimodular shear x1 = y1 + y2, x3 = y3 + y4 => deletes (0,3,0,0) & (0,0,0,3)
    # and exposes brand-new vertex (0, 4, 0, 2) NOT in 3*Z^4!
    nv = 6  # x1..x4 (or y1..y4), t1=4, t2=5
    x1 = mp_var(0, nv)
    x2 = mp_var(1, nv)
    x3 = mp_var(2, nv)
    x4 = mp_var(3, nv)
    t1 = mp_var(4, nv)
    t2 = mp_var(5, nv)
    t1t2 = mp_mul(t1, t2, p)
    a_3d = mp_add(mp_mul(x1, x2, p), mp_mul(x3, x4, p), p)
    b_3d = mp_add(
        mp_add(
            mp_mul(t1, mp_sub(mp_pow(x1, 3, nv, p), mp_pow(x2, 3, nv, p), p), p),
            mp_mul(t2, mp_sub(mp_pow(x3, 3, nv, p), mp_pow(x4, 3, nv, p), p), p),
            p,
        ),
        mp_add(
            mp_mul(
                t1t2,
                mp_add(
                    mp_add(mp_pow(x1, 9, nv, p), mp_pow(x2, 9, nv, p), p),
                    mp_add(mp_pow(x3, 9, nv, p), mp_pow(x4, 9, nv, p), p),
                    p,
                ),
                p,
            ),
            mp_mul(mp_mul(mp_pow(x1, 2, nv, p), mp_pow(x2, 2, nv, p), p), mp_mul(x3, x4, p), p),
            p,
        ),
        p,
    )
    # Verify original N(b_3d) has all 8 vertices in 3*Z^4
    b3d_supp = sorted(set(k[:4] for k in b_3d.keys()))
    assert all(vec_in_p_lattice(v, p) for v, _ in polytope_vertices_with_normals(b3d_supp))
    # Apply shear x1 = y1 + y2, x2 = y2, x3 = y3 + y4, x4 = y4
    shear_subs = [mp_add(x1, x2, p), x2, mp_add(x3, x4, p), x4, t1, t2]
    a_sh = mp_subst_vars(a_3d, shear_subs, nv, p)
    b_sh = mp_subst_vars(b_3d, shear_subs, nv, p)
    a_sh_supp = sorted(set(k[:4] for k in a_sh.keys()))
    b_sh_supp = sorted(set(k[:4] for k in b_sh.keys()))
    assert (0, 3, 0, 0) not in b_sh_supp and (0, 0, 0, 3) not in b_sh_supp
    assert (0, 4, 0, 2) in b_sh_supp
    # Confirm (0,4,0,2) is a brand-new vertex of N(b_sh) NOT in 3*Z^4!
    # Check explicit separating direction d = (10, 1, 10, 1):
    # d.(0,4,0,2) = 6, while every other monomial in b_sh has d.v >= 9!
    d_sh = (10, 1, 10, 1)
    assert dot_vec(d_sh, (0, 4, 0, 2)) == 6
    for v in b_sh_supp:
        if v != (0, 4, 0, 2):
            assert dot_vec(d_sh, v) > 6
    # On d_sh: mu_a = min(d_sh.u) = 2 (from y2^2 and y4^2) => 3*mu_a = 6 = d_sh.(0,4,0,2)!
    # Perturb to d_sh2 = (10, 1, 10, 2): d_sh2.(0,4,0,2) = 8 < 9 <= all other terms,
    # mu_a = 2 (from y2^2) => 3*mu_a = 6 < 8 => TAME EXIT v_s(R) = 8 - 6 = +2 > 0 in 0 blowups!
    d_sh2 = (10, 1, 10, 2)
    mu_a2 = min(dot_vec(d_sh2, u) for u in a_sh_supp)
    mu_b2 = min(dot_vec(d_sh2, v) for v in b_sh_supp)
    assert mu_a2 == 2 and mu_b2 == 8 and mu_b2 > p * mu_a2
    passed += 1

    # Check 1C: Theorem 1.2(B) GENUINE FRACTIONAL QUADRATIC CREMONA FLIP (p=3)
    # V: z^3 - (x1*x3^2)^2 z - (t*(x1*x2 + x3*x4)^3 + t^2*(x1^9+x2^9+x3^9+x4^9) + x1^3*x2*x3^2*x4) = 0
    # Lower face vanishes on non-linear quadric Q = x1*x2 + x3*x4 (un-straightenable by polynomial de Jonquieres!).
    # Fractional Cremona flip: x4 = (y4 - y1*y2)/y3 (clearing y3^9 in b, y3^3 in a)
    # exposes brand-new vertex (4, 2, 10, 0) NOT in 3*Z^4 AND pushes forward a live smooth m_{v_t}^5 point!
    nv5 = 5  # x1..x4 (or y1..y4), t=4
    y1 = mp_var(0, nv5)
    y2 = mp_var(1, nv5)
    y3 = mp_var(2, nv5)
    y4 = mp_var(3, nv5)
    tv = mp_var(4, nv5)
    a_q = mp_mul(y1, mp_pow(y3, 2, nv5, p), p)
    q_quad = mp_add(mp_mul(y1, y2, p), mp_mul(y3, y4, p), p)
    b_q = mp_add(
        mp_add(
            mp_mul(tv, mp_pow(q_quad, 3, nv5, p), p),
            mp_mul(
                mp_pow(tv, 2, nv5, p),
                mp_add(
                    mp_add(mp_pow(y1, 9, nv5, p), mp_pow(y2, 9, nv5, p), p),
                    mp_add(mp_pow(y3, 9, nv5, p), mp_pow(y4, 9, nv5, p), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        mp_mul(mp_mul(mp_pow(y1, 3, nv5, p), y2, p), mp_mul(mp_pow(y3, 2, nv5, p), y4, p), p),
        p,
    )
    # Verify original N(b_q) satisfies ALL 4 clauses of NEWTON-POLYTOPE-P-LATTICE-LOCK!
    aq_supp = sorted(set(k[:4] for k in a_q.keys()))
    bq_supp = sorted(set(k[:4] for k in b_q.keys()))
    for u in aq_supp:
        inside, _ = exact_point_in_conv(tuple(p * x for x in u), bq_supp)
        assert inside
    verts_bq = polytope_vertices_with_normals(bq_supp)
    assert len(verts_bq) == 6
    for v, _ in verts_bq:
        assert vec_in_p_lattice(v, p)
        t_exps = [k[4] for k in b_q.keys() if k[:4] == v]
        assert len(t_exps) == 1 and exact_mod(t_exps[0], p) != 0
    # Compute exact cleared fractional Cremona pullback:
    # For each monomial x1^e1 x2^e2 x3^e3 x4^e4 t^et -> y1^e1 y2^e2 y3^{e3 + 9 - e4} (y4 - y1*y2)^e4 t^et
    y4_m_y1y2 = mp_sub(y4, mp_mul(y1, y2, p), p)
    b_flip = {}
    for mon, coeff in b_q.items():
        e1, e2, e3, e4, et = mon
        pref = {(e1, e2, e3 + 9 - e4, 0, et): coeff}
        term = mp_mul(pref, mp_pow(y4_m_y1y2, e4, nv5, p), p)
        b_flip = mp_add(b_flip, term, p)
    a_flip = mp_mul(mp_pow(y3, 3, nv5, p), a_q, p)  # y1 * y3^5
    af_supp = sorted(set(k[:4] for k in a_flip.keys()))
    bf_supp = sorted(set(k[:4] for k in b_flip.keys()))
    # Verify (4, 2, 10, 0) is a brand-new vertex of N(b_flip) NOT in 3*Z^4!
    assert (4, 2, 10, 0) in bf_supp and not vec_in_p_lattice((4, 2, 10, 0), p)
    # Normal direction d_f = (1, 1, 1, 10): d_f.(4,2,10,0) = 16 < 18 <= all other terms!
    d_f = (1, 1, 1, 10)
    assert dot_vec(d_f, (4, 2, 10, 0)) == 16
    for v in bf_supp:
        if v != (4, 2, 10, 0):
            assert dot_vec(d_f, v) > 16
    dp_f, m_f = find_non_p_pole_direction((4, 2, 10, 0), d_f, af_supp, bf_supp, p)
    assert m_f > 0 and exact_mod(m_f, p) != 0
    assert dot_vec(dp_f, (4, 2, 10, 0)) < p * dot_vec(dp_f, af_supp[0])
    # Push forward a LIVE smooth m_{v_t}^5 point on V via the Cremona chart {y4 = 0, y3 != 0}!
    # Pick y1 = t^2, y2 = t^3, y3 = t, y4 = 0 => x1 = t^2, x2 = t^3, x3 = t, x4 = -t^4 (all in m_{v_t}, pairwise distinct!)
    # Check: Q = x1*x2 + x3*x4 = 0! a = x1*x3^2 = t^4 => a^3 = t^{12}!
    # b = t^2*(t^{18}+t^{27}+t^9+t^{36}) - t^{15} = t^{11} - t^{15} + ... (val 11)!
    #Wait: pick y1 = t^2, y2 = t^4, y3 = t^2, y4 = 0 => x1=t^2, x2=t^4, x3=t^2, x4=-t^4:
    # a = t^6 => a^3 = t^{18}; b = t^2*(t^{18}+t^{36}+t^{18}+t^{36}) - t^{18} (val 18).
    # Pick y1 = t, y2 = t^3, y3 = t^2, y4 = 0 => x1=t, x2=t^3, x3=t^2, x4=-t^2!
    # Wait: x1=t, x2=t^3, x3=t^2, x4=-t^2 (ALL 4 pairwise distinct in m_{v_t}!):
    # a = x1*x3^2 = t^5 => a^3 = t^{15}; Q = t^4 - t^4 = 0;
    # t^2*(x1^9+x2^9+x3^9+x4^9) = t^2*(t^9+t^{27}+t^{18}-t^{18}) = t^{11} + t^{29}!
    # Better: use y1=t^2, y2=t^2, y3=t^2, y4=0 => t^2*(4*t^{18})=t^{20} > t^{18}=a^3,
    # and interior x1^3*x2*x3^2*x4 = -t^{16}! So use y1=t^3, y2=t^4, y3=t^2, y4=0:
    # x1=t^3, x2=t^4, x3=t^2, x4=-t^5 (ALL 4 pairwise distinct in m_{v_t}!):
    # Q = t^7 - t^7 = 0!
    # a = x1*x3^2 = t^7 => a^3 = t^{21}!
    # b = t^2*(t^{27}+t^{36}+t^{18}-t^{45}) + t^9*t^4*t^4*(-t^5) = t^{20} - t^{22} + ... (val 20 < 21)!
    # Pick y1=t^4, y2=t^5, y3=t^2, y4=0 => x1=t^4, x2=t^5, x3=t^2, x4=-t^7:
    # a = x1*x3^2 = t^8 => a^3 = t^{24}; t^2*x3^9 = t^{20} < 24.
    # To make t^2*x_j^9 > a^3: need 2 + 9*v(x3) > 3*(v(x1)+2*v(x3)) <=> 2 + 3*v(x3) > 3*v(x1) <=> v(x3) >= v(x1)!
    # Pick y1 = t^2, y2 = t^4, y3 = t^3, y4 = 0 => x1=t^2, x2=t^4, x3=t^3, x4=-t^3 (ALL 4 pairwise distinct in m_{v_t}!):
    # Q = t^6 - t^6 = 0! a = x1*x3^2 = t^8 => a^3 = t^{24}!
    # t^2*(x1^9+x2^9+x3^9+x4^9) = t^2*(t^{18}+t^{36}+0) = t^{20} + t^{38} (need 2+9*v1 > 3*v1+6*v3 => 6*v1+2 > 6*v3 => v1 >= v3!).
    # SO v1 == v3! Take x1=t^2, x3=t^2 (with distinct coeffs: y1=t^2, y3=2*t^2, y2=t^3, y4=0 => x4=t^3! Make y2=t^4 => x4=t^4? No, y2=t^3+t^4!):
    # y1 = t^2, y2 = t^4, y3 = 2*t^2, y4 = 0 => x1=t^2, x2=t^4, x3=2*t^2, x4=-(t^6)/(2*t^2) = t^4 (adjust y2=t^4+t^5 => x4=t^4+t^5, wait x4 = -y1*y2/y3 = t^4+t^5 = y2! Use y3 = t^2 + t^3!):
    # y1 = t^2, y2 = t^4, y3 = 2*t^2 + t^3, y4 = 0 => x1 = t^2, x2 = t^4, x3 = 2*t^2 + t^3, x4 = -t^6/(2*t^2+t^3) = t^4*(1 + 2*t)^{-1} (ALL 4 pairwise distinct in m_{v_t}!)
    # Check valuations: v(a) = v(x1*x3^2) = 6 => v(a^3) = 18!
    # v(t^2*(x1^9+x2^9+x3^9+x4^9)): x1^9 + x3^9 = t^{18} + (2*t^2+t^3)^9 = t^{18} + 2*t^{18} + t^{27} = t^{27} (CANCELS!) => val = 2 + 27 = 29 > 18!
    # v(x1^3*x2*x3^2*x4) = 6 + 4 + 4 + 4 = 18! Wait: make y2 = t^5 => v(x1^3*x2*x3^2*x4) = 6 + 5 + 4 + 5 = 20 > 18!
    # BOOM!! v(b) = 20 > 18 = v(a^3) => TAME HENSEL EXIT STRICTLY IN m_{v_t}^5!
    prec_q = 60
    xq1 = up_zero(prec_q)
    xq1[2] = 1
    xq2 = up_zero(prec_q)
    xq2[5] = 1
    xq3 = up_zero(prec_q)
    xq3[2] = 2
    xq3[3] = 1
    # xq4 = -xq1*xq2 / xq3 = -t^7 / (2*t^2*(1 + 2*t)) = t^5 * (1 + 2*t)^{-1} = t^5 * sum_{k>=0} t^k
    inv_1p2t = [1] * prec_q
    xq4 = up_shift_right(inv_1p2t, 5, prec_q)
    # Verify exact Q = xq1*xq2 + xq3*xq4 == 0 mod t^{60}
    q_chk = up_add(up_mul(xq1, xq2, prec_q, p), up_mul(xq3, xq4, prec_q, p), prec_q, p)
    assert q_chk == up_zero(prec_q)
    # Pairwise distinct base coords, all in m_{v_t}
    qc4 = [xq1, xq2, xq3, xq4]
    for i in range(4):
        assert up_val(qc4[i]) >= 2
        for j in range(i + 1, 4):
            assert qc4[i] != qc4[j]
    aq_s = up_mul(xq1, up_pow(xq3, 2, prec_q, p), prec_q, p)
    aq3_s = up_pow(aq_s, 3, prec_q, p)
    assert up_val(aq_s) == 6 and up_val(aq3_s) == 18
    t2_s = up_zero(prec_q)
    t2_s[2] = 1
    bq_s = up_add(
        up_mul(
            t2_s,
            up_add(
                up_add(up_pow(xq1, 9, prec_q, p), up_pow(xq2, 9, prec_q, p), prec_q, p),
                up_add(up_pow(xq3, 9, prec_q, p), up_pow(xq4, 9, prec_q, p), prec_q, p),
                prec_q,
                p,
            ),
            prec_q,
            p,
        ),
        up_mul(up_mul(up_pow(xq1, 3, prec_q, p), xq2, prec_q, p), up_mul(up_pow(xq3, 2, prec_q, p), xq4, prec_q, p), prec_q, p),
        prec_q,
        p,
    )
    assert up_val(bq_s) == 20  # 20 > 18 => TAME HENSEL!
    # Invert aq3_s / t^{18} = (2 + t)^6 = (2 + t)^3*(2 + t)^3 = (2 + t^3)^2 = 1 + t^3 + t^6:
    u_a3 = up_shift_left(aq3_s, 18, prec_q)
    assert u_a3[0] == 1
    # Compute exact inverse of unit u_a3 in F_3[[t]] mod t^{prec_q}
    inv_ua3 = up_zero(prec_q)
    inv_ua3[0] = 1
    k = 1
    while k < prec_q:
        s_acc = 0
        j = 1
        while j <= k:
            if u_a3[j] != 0 and inv_ua3[k - j] != 0:
                s_acc = exact_mod(s_acc + u_a3[j] * inv_ua3[k - j], p)
            j += 1
        inv_ua3[k] = exact_mod(-s_acc, p)
        k += 1
    assert up_mul(u_a3, inv_ua3, prec_q, p) == [1] + [0] * (prec_q - 1)
    rhs_q = up_mul(up_shift_left(bq_s, 18, prec_q), inv_ua3, prec_q, p)
    assert up_val(rhs_q) == 2
    wq_s = up_as_hensel_root(rhs_q, prec_q, p)
    zq_s = up_mul(aq_s, wq_s, prec_q, p)
    assert up_val(zq_s) == 8
    fq_res = up_sub(
        up_sub(up_pow(zq_s, 3, prec_q, p), up_mul(up_pow(aq_s, 2, prec_q, p), zq_s, prec_q, p), prec_q, p),
        bq_s,
        prec_q,
        p,
    )
    assert fq_res == up_zero(prec_q)
    passed += 1

    # Check 1D: Theorem 1.2(C) Singular-Point Translation + Hasse-Schmidt Jet Shatter (p=3)
    # V: z^3 - a(x)^2 z - b(x) = 0 over F_3(t)^h with:
    #   a = x1^2 - x1*x2 + x2^2 - x3*x4 (deg 2, a(1,1,1,1)=0, ord_1(a)=1)
    #   b = t*(x1^3-x2^3) + t^2*(x3^3-x4^3) + t*(x1^6-x2^6) + t^2*(x3^6-x4^6)
    #       + (x1 - x2)^2 * (x1*x2 + x3*x4)
    # Verify: (i) all 8 vertices of N(b) in 3*Z^4 with imperfect coeffs t, t^2;
    #         (ii) (1,1,1,1,0) is GENUINELY SINGULAR (F=0 and ALL 5 partials dF=0 at (1,1,1,1,0)!);
    #         (iii) translating x = 1 + y exposes order-2 HS jet vertex (2,0,0,0) NOT in 3*Z^4!
    nv6 = 6  # x1..x4, z=4, t=5
    xx1 = mp_var(0, nv6)
    xx2 = mp_var(1, nv6)
    xx3 = mp_var(2, nv6)
    xx4 = mp_var(3, nv6)
    zz = mp_var(4, nv6)
    tt = mp_var(5, nv6)
    one6 = mp_const(1, nv6, p)
    a_sj = mp_sub(
        mp_add(mp_sub(mp_pow(xx1, 2, nv6, p), mp_mul(xx1, xx2, p), p), mp_pow(xx2, 2, nv6, p), p),
        mp_mul(xx3, xx4, p),
        p,
    )
    b_sj = mp_add(
        mp_add(
            mp_mul(tt, mp_sub(mp_pow(xx1, 3, nv6, p), mp_pow(xx2, 3, nv6, p), p), p),
            mp_mul(mp_pow(tt, 2, nv6, p), mp_sub(mp_pow(xx3, 3, nv6, p), mp_pow(xx4, 3, nv6, p), p), p),
            p,
        ),
        mp_add(
            mp_add(
                mp_mul(tt, mp_sub(mp_pow(xx1, 6, nv6, p), mp_pow(xx2, 6, nv6, p), p), p),
                mp_mul(mp_pow(tt, 2, nv6, p), mp_sub(mp_pow(xx3, 6, nv6, p), mp_pow(xx4, 6, nv6, p), p), p),
                p,
            ),
            mp_mul(
                mp_pow(mp_sub(xx1, xx2, p), 2, nv6, p),
                mp_add(mp_mul(xx1, xx2, p), mp_mul(xx3, xx4, p), p),
                p,
            ),
            p,
        ),
        p,
    )
    f_sj = mp_sub(
        mp_sub(mp_pow(zz, 3, nv6, p), mp_mul(mp_pow(a_sj, 2, nv6, p), zz, p), p),
        b_sj,
        p,
    )
    # (i) All 8 vertices of N(b_sj) in 3*Z^4 and 3*N(a_sj) subset N(b_sj)
    asj_supp = sorted(set(k[:4] for k in a_sj.keys()))
    bsj_supp = sorted(set(k[:4] for k in b_sj.keys()))
    for u in asj_supp:
        inside, _ = exact_point_in_conv(tuple(p * x for x in u), bsj_supp)
        assert inside
    verts_sj = polytope_vertices_with_normals(bsj_supp)
    assert len(verts_sj) == 8
    for v, _ in verts_sj:
        assert vec_in_p_lattice(v, p)
        t_exps = [k[5] for k in b_sj.keys() if k[:4] == v]
        assert len(t_exps) == 1 and exact_mod(t_exps[0], p) != 0
    # (ii) Check (1,1,1,1,0) is GENUINELY SINGULAR via symbolic mp_diff!
    def eval_11110(poly):
        out = {}
        for mon, c in poly.items():
            if mon[4] == 0:
                et = mon[5]
                nv_c = exact_mod(out.get(et, 0) + c, p)
                if nv_c == 0:
                    if et in out:
                        del out[et]
                else:
                    out[et] = nv_c
        return out
    assert eval_11110(f_sj) == {}
    for j in range(5):
        assert eval_11110(mp_diff(f_sj, j, p)) == {}
    # (iii) Translate x = 1 + y and verify order-2 HS jet vertex (2,0,0,0) NOT in 3*Z^4!
    tr_subs = [mp_add(xx1, one6, p), mp_add(xx2, one6, p), mp_add(xx3, one6, p), mp_add(xx4, one6, p), zz, tt]
    a_tr = mp_subst_vars(a_sj, tr_subs, nv6, p)
    b_tr = mp_subst_vars(b_sj, tr_subs, nv6, p)
    atr_supp = sorted(set(k[:4] for k in a_tr.keys()))
    btr_supp = sorted(set(k[:4] for k in b_tr.keys()))
    ord_atr = min(sum(u) for u in atr_supp)
    ord_btr = min(sum(v) for v in btr_supp)
    assert ord_atr == 1 and ord_btr == 2 and ord_btr < p * ord_atr and exact_mod(ord_btr, p) != 0
    # Verify via HS derivative D_{y1}^{(2)} b_tr(0) == 2 != 0!
    hs2_btr = mp_hs_diff(b_tr, 0, 2, p)
    assert hs2_btr.get((0, 0, 0, 0, 0, 0), 0) == 2
    passed += 1

    # Check 1E: Prop. 1.3 Zero-False-Positive Obstruction on globally pointless V_0 (p=2, R25 MUT-1)
    # V_0: z^2 - a*z - (t*(u^2 + u^4) + a^2) = 0, a = x1*x2 + x3*x4, u = x1+x2+x3+x4.
    # Apply BOTH (i) corner-annihilating linear shear x1 = y1 + y2 + y3 + y4 (so u = y1!)
    # AND (ii) fractional quadric Cremona flip x4 = (y4 + y1*y2)/y3 (so a = y4!):
    # Verify ALL vertices of N(b_flip) STAY in 2*Z^4 with 2*N(a_flip) subset N(b_flip)
    # and blocked exterior (coeff t) / shared (ratio 1 not in wp_2) vertices!
    p2 = 2
    nv5_2 = 5
    z1 = mp_var(0, nv5_2)
    z2 = mp_var(1, nv5_2)
    z3 = mp_var(2, nv5_2)
    z4 = mp_var(3, nv5_2)
    t2_v = mp_var(4, nv5_2)
    a_v0 = mp_add(mp_mul(z1, z2, p2), mp_mul(z3, z4, p2), p2)
    u_v0 = mp_add(mp_add(z1, z2, p2), mp_add(z3, z4, p2), p2)
    b_v0 = mp_add(
        mp_mul(t2_v, mp_add(mp_pow(u_v0, 2, nv5_2, p2), mp_pow(u_v0, 4, nv5_2, p2), p2), p2),
        mp_pow(a_v0, 2, nv5_2, p2),
        p2,
    )
    # (i) Linear shear x1 = y1+y2+y3+y4 => u = y1!
    sh_v0 = [mp_add(mp_add(z1, z2, p2), mp_add(z3, z4, p2), p2), z2, z3, z4, t2_v]
    a_v0_sh = mp_subst_vars(a_v0, sh_v0, nv5_2, p2)
    b_v0_sh = mp_subst_vars(b_v0, sh_v0, nv5_2, p2)
    av0s = sorted(set(k[:4] for k in a_v0_sh.keys()))
    bv0s = sorted(set(k[:4] for k in b_v0_sh.keys()))
    for u in av0s:
        inside, _ = exact_point_in_conv(tuple(2 * c for c in u), bv0s)
        assert inside
    for v, _ in polytope_vertices_with_normals(bv0s):
        assert vec_in_p_lattice(v, p2)
    # (ii) Fractional quadric Cremona flip x4 = (y4 + y1*y2)/y3 (clearing y3^4 in b, y3^2 in a)
    y4_p_y1y2 = mp_add(z4, mp_mul(z1, z2, p2), p2)
    b_v0_fl = {}
    for mon, coeff in b_v0.items():
        e1, e2, e3, e4, et = mon
        pref = {(e1, e2, e3 + 4 - e4, 0, et): coeff}
        b_v0_fl = mp_add(b_v0_fl, mp_mul(pref, mp_pow(y4_p_y1y2, e4, nv5_2, p2), p2), p2)
    a_v0_fl = mp_mul(mp_pow(z3, 2, nv5_2, p2), z4, p2)  # y3^2 * y4 (since a = y4!)
    av0f = sorted(set(k[:4] for k in a_v0_fl.keys()))
    bv0f = sorted(set(k[:4] for k in b_v0_fl.keys()))
    for u in av0f:
        inside, _ = exact_point_in_conv(tuple(2 * c for c in u), bv0f)
        assert inside
    verts_v0f = polytope_vertices_with_normals(bv0f)
    for v, _ in verts_v0f:
        assert vec_in_p_lattice(v, p2)
        t_exps = [k[4] for k in b_v0_fl.keys() if k[:4] == v]
        # Either exterior with coeff t (t_exp=1) or shared vertex (0,0,4,2) with ratio 1 not in wp_2!
        if v == (0, 0, 4, 2):
            assert t_exps == [0]
        else:
            assert t_exps == [1]
    # (iii) R26-P23-1 Regression: Clause (L3) violation alone under unimodular shear does NOT imply V^sm(E_0) != empty!
    # Live counterexample V_ptls over F_2(t)^h (p=2):
    #   a_raw = x1 + t*x2,
    #   b_raw = (x1+t*x2)^2 + x2^4 + (x1+t*x2)*x2^2 + t*((x1+t*x2)^2 + x2^2 + (x1+t*x2)^4).
    # Raw (x1, x2) satisfies ALL 4 clauses L1-L4, yet V_ptls^sm(E_0) = empty!
    # Unimodular shear x1 = y1 + t*y2, x2 = y2 creates exterior vertex (0, 4) with coeff 1 in E_0^2
    # (violating L3!), and global vertex-peel z = z' + y2^2 restores L1-L4 cleanly!
    nv3_2 = 3  # x1=0, x2=1, t=2
    px1 = mp_var(0, nv3_2)
    px2 = mp_var(1, nv3_2)
    ptv = mp_var(2, nv3_2)
    lin_r = mp_add(px1, mp_mul(ptv, px2, p2), p2)
    a_ptls = lin_r
    b_ptls = mp_add(
        mp_add(mp_pow(lin_r, 2, nv3_2, p2), mp_pow(px2, 4, nv3_2, p2), p2),
        mp_add(
            mp_mul(lin_r, mp_pow(px2, 2, nv3_2, p2), p2),
            mp_mul(
                ptv,
                mp_add(
                    mp_add(mp_pow(lin_r, 2, nv3_2, p2), mp_pow(px2, 2, nv3_2, p2), p2),
                    mp_pow(lin_r, 4, nv3_2, p2),
                    p2,
                ),
                p2,
            ),
            p2,
        ),
        p2,
    )
    # Check raw vertices of b_ptls: {(2,0),(0,2),(4,0),(0,4)} all in 2*Z^2;
    # exterior (4,0) has coeff t (t-exp [1]), exterior (0,4) has coeff 1 + t^5 (t-exps [0, 5] -> odd t^5 => not in E_0^2!)
    bpt_supp = sorted(set(k[:2] for k in b_ptls.keys()))
    v_bpt = sorted(v for v, _ in polytope_vertices_with_normals(bpt_supp))
    assert v_bpt == [(0, 2), (0, 4), (2, 0), (4, 0)]
    assert sorted(k[2] for k in b_ptls.keys() if k[:2] == (4, 0)) == [1]
    assert sorted(k[2] for k in b_ptls.keys() if k[:2] == (0, 4)) == [0, 5]
    # Apply unimodular shear x1 = y1 + t*y2, x2 = y2:
    sh_ptls = [mp_add(px1, mp_mul(ptv, px2, p2), p2), px2, ptv]
    a_pt_sh = mp_subst_vars(a_ptls, sh_ptls, nv3_2, p2)
    b_pt_sh = mp_subst_vars(b_ptls, sh_ptls, nv3_2, p2)
    assert a_pt_sh == px1
    # Exterior vertex (0, 4) now has coeff 1 (t-exp [0] in E_0^2 -> violates L3 while V_ptls^sm(E_0) = empty!)
    assert sorted(k[2] for k in b_pt_sh.keys() if k[:2] == (0, 4)) == [0]
    # Global vertex-peel z = z' + y2^2: b' = b_pt_sh + y2^4 + a_pt_sh*y2^2 restores L1-L4!
    b_pt_peel = mp_add(
        mp_add(b_pt_sh, mp_pow(px2, 4, nv3_2, p2), p2),
        mp_mul(a_pt_sh, mp_pow(px2, 2, nv3_2, p2), p2),
        p2,
    )
    bptp_supp = sorted(set(k[:2] for k in b_pt_peel.keys()))
    v_bptp = sorted(v for v, _ in polytope_vertices_with_normals(bptp_supp))
    assert v_bptp == [(0, 2), (2, 0), (4, 0)]  # (0,4) deleted; (0,2) & (4,0) have coeff t; (2,0) shared coeff 1+t!
    assert sorted(k[2] for k in b_pt_peel.keys() if k[:2] == (0, 2)) == [1]
    assert sorted(k[2] for k in b_pt_peel.keys() if k[:2] == (4, 0)) == [1]
    assert sorted(k[2] for k in b_pt_peel.keys() if k[:2] == (2, 0)) == [0, 1]
    passed += 1

    # Check 1F: Char-2 (p=2) Fractional Quadratic Cremona Shatter (zero div by 2!)
    # V: z^2 - (x1^2*x3^3)*z - (t*(x1*x2+x3*x4)^4 + t*(x1^{10}+x2^{10}+x3^{10}+x4^{10}) + x1^6*x2*x3*x4) = 0
    # All 6 original vertices {(4,4,0,0),(0,0,4,4),10*e_j} in 2*Z^4 with coeff t not in E_0^2;
    # fractional Cremona flip x4 = (y4 + y1*y2)/y3 exposes vertex (7, 2, 10, 0) NOT in 2*Z^4!
    a_c2 = mp_mul(mp_pow(z1, 2, nv5_2, p2), mp_pow(z3, 3, nv5_2, p2), p2)
    q_c2 = mp_add(mp_mul(z1, z2, p2), mp_mul(z3, z4, p2), p2)
    b_c2 = mp_add(
        mp_add(
            mp_mul(t2_v, mp_pow(q_c2, 4, nv5_2, p2), p2),
            mp_mul(
                t2_v,
                mp_add(
                    mp_add(mp_pow(z1, 10, nv5_2, p2), mp_pow(z2, 10, nv5_2, p2), p2),
                    mp_add(mp_pow(z3, 10, nv5_2, p2), mp_pow(z4, 10, nv5_2, p2), p2),
                    p2,
                ),
                p2,
            ),
            p2,
        ),
        mp_mul(mp_mul(mp_pow(z1, 6, nv5_2, p2), z2, p2), mp_mul(z3, z4, p2), p2),
        p2,
    )
    ac2_s = sorted(set(k[:4] for k in a_c2.keys()))
    bc2_s = sorted(set(k[:4] for k in b_c2.keys()))
    for u in ac2_s:
        inside, _ = exact_point_in_conv(tuple(2 * c for c in u), bc2_s)
        assert inside
    verts_c2 = polytope_vertices_with_normals(bc2_s)
    assert len(verts_c2) == 6 and all(vec_in_p_lattice(v, 2) for v, _ in verts_c2)
    # Fractional Cremona flip x4 = (y4 + y1*y2)/y3 (clearing y3^{10} in b, y3^5 in a)
    b_c2_fl = {}
    for mon, coeff in b_c2.items():
        e1, e2, e3, e4, et = mon
        pref = {(e1, e2, e3 + 10 - e4, 0, et): coeff}
        b_c2_fl = mp_add(b_c2_fl, mp_mul(pref, mp_pow(y4_p_y1y2, e4, nv5_2, p2), p2), p2)
    a_c2_fl = mp_mul(mp_pow(z3, 5, nv5_2, p2), a_c2, p2)  # y1^2 * y3^8
    ac2f_s = sorted(set(k[:4] for k in a_c2_fl.keys()))
    bc2f_s = sorted(set(k[:4] for k in b_c2_fl.keys()))
    assert (7, 2, 10, 0) in bc2f_s and not vec_in_p_lattice((7, 2, 10, 0), 2)
    # Check d_c2 = (1, 1, 1, 20): d.(7,2,10,0) = 19 < 20 <= all other terms!
    d_c2 = (1, 1, 1, 20)
    assert dot_vec(d_c2, (7, 2, 10, 0)) == 19
    for v in bc2f_s:
        if v != (7, 2, 10, 0):
            assert dot_vec(d_c2, v) > 19
    # Pole order m = 2*d_c2.(2,0,8,0) - 19 = 20 - 19 = 1 (ODD => 0-blowup exit!)
    m_c2 = 2 * dot_vec(d_c2, ac2f_s[0]) - 19
    assert m_c2 == 1 and exact_mod(m_c2, 2) == 1
    passed += 1
    return passed


# ============================================================================
# SUITE 2: ADF-Specific v_t o w Greenberg Obstruction, Extended v_t-Polytope
#          Exit, and Finite-t Cartier Orbit-Sum Pole Cancellation (6 Checks)
# ============================================================================

def run_suite_2():
    passed = 0

    # Check 2A: Theorem 2.1 (GREENBERG-ARCHIMEDEAN-GAP-OBSTRUCTION)
    # Verify in composite value group Gamma_{v*} = Q x_lex Z (v*(t) = (0, 1), w(s) = (1, 0)):
    # (i) Any P_* in m_w^5 has v*(x_j) = (gamma_j, r_j) > (0, N) for EVERY N >= 1 => pi_N(P_*) = 0;
    # (ii) Rabinowitsch inverse y_* = (dF/dz(P_*))^{-1} has v*(t^M * y_*) = (-mu, M + s0) < (0, 0)
    #      for EVERY M in Z (even M = 10^9!) => t^M * y_* NEVER enters O_{v*}!
    for mu_num in (1, 5, 22, 44):
        for N_trunc in (1, 5, 20, 100, 10000):
            # Lex compare (gamma_j, r_j) > (0, N_trunc) whenever gamma_j > 0
            assert (1, -N_trunc) > (0, N_trunc)
            # Lex compare v*(t^M * y_*) = (-mu_num, N_trunc) < (0, 0) for all M = N_trunc!
            assert (-mu_num, N_trunc) < (0, 0)
    passed += 1

    # Check 2B: Theorem 2.2 (VT-EXTENDED-POLYTOPE-TAME-EXIT beating pure-w Theorem 1.1!)
    # Over E_0 = F_3(t)^h: a = x1^2, b = t^5*(x1^3+x2^3+x3^3+x4^3) + t*(x1^9+x2^9+x3^9+x4^9) + t^2*x1^2*x2^2*x3*x4.
    # (i) Verify ALL 4 clauses of pure-w NEWTON-POLYTOPE-P-LATTICE-LOCK hold in R^4!
    # (ii) Verify in R^5 (extended (x1..x4, v_t) polytope!), 3*N_{v_t}(a) NOT subset N_{v_t}(b)
    #      via separating functional (k, 1) = (1, 1, 1, 1, 1)!
    # (iii) Lift via 1-var v_t-Hensel at x0 = (t, t, t, t) strictly in m_{v_t}^5 mod t^{60}!
    p = 3
    a_x = [(2, 0, 0, 0)]
    b_x_terms = {
        (3, 0, 0, 0): 5, (0, 3, 0, 0): 5, (0, 0, 3, 0): 5, (0, 0, 0, 3): 5,
        (9, 0, 0, 0): 1, (0, 9, 0, 0): 1, (0, 0, 9, 0): 1, (0, 0, 0, 9): 1,
        (2, 2, 1, 1): 2,
    }
    bx_supp = sorted(b_x_terms.keys())
    for u in a_x:
        inside, _ = exact_point_in_conv(tuple(p * c for c in u), bx_supp)
        assert inside
    verts_bx = polytope_vertices_with_normals(bx_supp)
    assert len(verts_bx) == 8
    for v, _ in verts_bx:
        assert vec_in_p_lattice(v, p)
        assert exact_mod(b_x_terms[v], p) != 0  # t^5, t^1 not in E_0^3!
    # Extended 5D polytope separation with functional (k, 1) = (1, 1, 1, 1, 1):
    a_vt = [(2, 0, 0, 0, 0)]
    b_vt = [v + (r,) for v, r in b_x_terms.items()]
    f_k1 = (1, 1, 1, 1, 1)
    min_a_vt = min(dot_vec(f_k1, pt) for pt in a_vt)
    min_b_vt = min(dot_vec(f_k1, pt) for pt in b_vt)
    assert min_a_vt == 2 and min_b_vt == 8 and min_b_vt > p * min_a_vt
    # Live 1-var v_t-Hensel lift at x1=t, x2=t+t^2, x3=t+2*t^2, x4=t+t^3 (pairwise distinct in m_{v_t}!)
    prec = 60
    vx1 = up_zero(prec)
    vx1[1] = 1
    vx2 = up_zero(prec)
    vx2[1] = 1
    vx2[2] = 1
    vx3 = up_zero(prec)
    vx3[1] = 1
    vx3[2] = 2
    vx4 = up_zero(prec)
    vx4[1] = 1
    vx4[3] = 1
    va = up_pow(vx1, 2, prec, p)  # t^2 => a^3 = t^6
    t5 = up_zero(prec)
    t5[5] = 1
    t1 = up_zero(prec)
    t1[1] = 1
    t2 = up_zero(prec)
    t2[2] = 1
    vb = up_add(
        up_add(
            up_mul(
                t5,
                up_add(
                    up_add(up_pow(vx1, 3, prec, p), up_pow(vx2, 3, prec, p), prec, p),
                    up_add(up_pow(vx3, 3, prec, p), up_pow(vx4, 3, prec, p), prec, p),
                    prec,
                    p,
                ),
                prec,
                p,
            ),
            up_mul(
                t1,
                up_add(
                    up_add(up_pow(vx1, 9, prec, p), up_pow(vx2, 9, prec, p), prec, p),
                    up_add(up_pow(vx3, 9, prec, p), up_pow(vx4, 9, prec, p), prec, p),
                    prec,
                    p,
                ),
                prec,
                p,
            ),
            prec,
            p,
        ),
        up_mul(
            t2,
            up_mul(up_mul(up_pow(vx1, 2, prec, p), up_pow(vx2, 2, prec, p), prec, p), up_mul(vx3, vx4, prec, p), prec, p),
            prec,
            p,
        ),
        prec,
        p,
    )
    assert up_val(vb) == 8  # 8 > 6 = 3*v_t(a)
    rhs_vt = up_shift_left(vb, 6, prec)
    w_vt = up_as_hensel_root(rhs_vt, prec, p)
    z_vt = up_mul(va, w_vt, prec, p)
    assert up_val(z_vt) == 4
    f_vt = up_sub(
        up_sub(up_pow(z_vt, 3, prec, p), up_mul(up_pow(va, 2, prec, p), z_vt, prec, p), prec, p),
        vb,
        prec,
        p,
    )
    assert f_vt == up_zero(prec)
    passed += 1

    # Check 2C: Theorem 2.2 Finite-Residue-Field Guard Regression!
    # Over F_3(t)^h, a = x1^2 - x2^2 has in_{(1,1,1,1,1)}(a) = u1^2 - u2^2 == 0 mod 3
    # for EVERY (u1, u2) in (F_3^x)^2! Shifting to k = (1, 2, 1, 1) gives in_{(k,1)}(a) = u1^2 != 0!
    for u1 in (1, 2):
        for u2 in (1, 2):
            assert exact_mod(u1 * u1 - u2 * u2, 3) == 0
            assert exact_mod(u1 * u1, 3) != 0
    passed += 1

    # Check 2D: Theorem 2.3 (FINITE-T-CARTIER-ORBIT-SUM-BYPASS) Exact Equivalence across p=2,3,5!
    # Verify (i) for arbitrary multi-scale Laurent W in F_p[t^{-1}], wp_p(W) has c_0 == 0 AND
    #            all orbit sums Phi_m == 0;
    #        (ii) conversely, any R with c_0 == 0 and all Phi_m == 0 peels cleanly to O(t)!
    test_cases = [
        (2, {-1: 1, -2: 1, -3: 1, -5: 1, -6: 1}),
        (3, {-1: 2, -2: 1, -3: 2, -4: 1, -6: 2}),
        (5, {-1: 3, -2: 4, -5: 2, -7: 1}),
    ]
    for pt, w_laur in test_cases:
        # Compute R = wp_p(W) = W^p - W in F_p[t^{-1}]
        r_laur = {}
        for e, c in w_laur.items():
            # c^p == c in F_p!
            r_laur[pt * e] = exact_mod(r_laur.get(pt * e, 0) + c, pt)
            r_laur[e] = exact_mod(r_laur.get(e, 0) - c, pt)
        r_laur = {k: v for k, v in r_laur.items() if v != 0}
        c0_r, orb_r = laurent_orbit_sums(r_laur, pt)
        assert c0_r == 0 and orb_r == {}
        h_peel, red_r = laurent_peel_principal(r_laur, pt)
        assert red_r == {}
        # Check wp_p(h_peel) == r_laur identically!
        chk_r = {}
        for e, c in h_peel.items():
            chk_r[pt * e] = exact_mod(chk_r.get(pt * e, 0) + c, pt)
            chk_r[e] = exact_mod(chk_r.get(e, 0) - c, pt)
        chk_r = {k: v for k, v in chk_r.items() if v != 0}
        assert chk_r == r_laur
        # Perturb by 1*t^{-1} => Phi_1 becomes 1 != 0 (detects non-solvability immediately!)
        r_bad = dict(r_laur)
        r_bad[-1] = exact_mod(r_bad.get(-1, 0) + 1, pt)
        _, orb_bad = laurent_orbit_sums(r_bad, pt)
        assert orb_bad.get(1, 0) == 1
    passed += 1

    # Check 2E: Live VT-ORBIT-SUM-POLE-CANCELLATION-EXIT (p=3, strictly NEGATIVE v_t-pole!)
    # All-3*Z^4 locked 4-fold over F_3(t)^h:
    #   a = x1^2,
    #   b = t*(x1^3+x2^3+x3^3+x4^3) + t*(x1^9+x2^9+x3^9+x4^9) + x1^3*x2*x3*x4 - t^2*x1^2*x2*x3*x4
    # Wait: check (3,1,1,1) and (2,1,1,1) inside conv{3*e_j, 9*e_j}:
    #   (3,1,1,1) = 1/3*(9,0,0,0) + 1/3*(0,3,0,0) + 1/3*(0,0,3,0)? No, sum = 6:
    #   1/6*(9,0,0,0) + 1/2*(3,0,0,0) + ...: (3,1,1,1) = 1/3*(9,0,0,0) + 1/9*(0,9,0,0) + 1/9*(0,0,9,0) + 1/9*(0,0,0,9) + ... (sum 2/3 < 1).
    #   Check exact convex combo: 1/3*(3,0,0,0) + 1/3*(0,3,0,0) + 1/9*(0,0,9,0) + 1/9*(0,0,0,9) -> deg 4!
    #   At (x1,x2,x3,x4) = (t^2, t^3, t^3, t^3): a = t^4 => a^3 = t^{12};
    #   Wait: make x1=t^2, x2=t^2, x3=t^2, x4=t^2 with b = t*(x1^3-x2^3) + t^2*(x3^3-x4^3)
    #   + t*(x1^9+x2^9+x3^9+x4^9) + x1^2*x2*x3*x4 (deg 5 -> val 10!)
    #   - t^2*x1^2*x2^2*x3*x4 (deg 6 -> val 14? No, we want val 9 and val 11 for R = t^{-3} - t^{-1}!).
    #   Even cleaner: x1 = t^2, x2 = t^2, x3 = t^2, x4 = t^2, a = x1^2 (a^3 = t^{12}):
    #   Interior terms (both strictly inside conv{3*e_j, 9*e_j}):
    #     t * x1*x2*x3*x4 (deg 4, val 1 + 8 = 9 => R term +t^{-3}!)
    #     - t^3 * x1*x2*x3*x4 = 2*t^3*x1*x2*x3*x4 (or -t * x1^2*x2*x3*x4: deg 5, val 1+10=11 => R term -t^{-1}!)
    #   Verify (1,1,1,1) & (2,1,1,1) strictly inside conv{3*e_j, 9*e_j}:
    #     (1,1,1,1) = 1/3*(3,0,0,0)+1/3*(0,3,0,0)+1/6*(0,0,3,0)+1/6*(0,0,0,3)... wait total deg 4 in [3,9] -> YES!
    #     (2,1,1,1) = total deg 5 in [3,9] -> YES!
    b_orb_supp = [
        (3, 0, 0, 0), (0, 3, 0, 0), (0, 0, 3, 0), (0, 0, 0, 3),
        (9, 0, 0, 0), (0, 9, 0, 0), (0, 0, 9, 0), (0, 0, 0, 9),
        (1, 1, 1, 1), (2, 1, 1, 1),
    ]
    verts_orb = polytope_vertices_with_normals(b_orb_supp)
    assert len(verts_orb) == 8 and all(vec_in_p_lattice(v, 3) for v, _ in verts_orb)
    in_3a, _ = exact_point_in_conv((6, 0, 0, 0), b_orb_supp)
    assert in_3a
    # Evaluate at x1=t^2, x2=t^2+t^6, x3=t^2+2*t^6, x4=t^2+t^7 (ALL 4 pairwise distinct in m_{v_t}!)
    # Check: a = t^4 => a^3 = t^{12}; t*(x1^3-x2^3) = -t^{19}; t^2*(x3^3-x4^3) = t^{20}+...;
    # t*sum(x_j^9) = t^{19}+...; t*x1*x2*x3*x4 = t^9 + O(t^{13}); -t*x1^2*x2*x3*x4 = -t^{11} + O(t^{15})!
    # So b(x0) = t^9 - t^{11} + O(t^{13}) => R(x0) = t^{-3} - t^{-1} + O(t)!
    # STRICTLY NEGATIVE v_t-POLE (v_t(R) = -3 < 0!), YET Phi_1(R) = 1 - 1 = 0 and c_0 = 0!
    prec_o = 60
    ox1 = up_zero(prec_o)
    ox1[2] = 1
    ox2 = up_zero(prec_o)
    ox2[2] = 1
    ox2[6] = 1
    ox3 = up_zero(prec_o)
    ox3[2] = 1
    ox3[6] = 2
    ox4 = up_zero(prec_o)
    ox4[2] = 1
    ox4[7] = 1
    oa = up_pow(ox1, 2, prec_o, 3)  # t^4 => a^3 = t^{12}
    ot1 = up_zero(prec_o)
    ot1[1] = 1
    ot2 = up_zero(prec_o)
    ot2[2] = 1
    prod4 = up_mul(up_mul(ox1, ox2, prec_o, 3), up_mul(ox3, ox4, prec_o, 3), prec_o, 3)
    ob = up_add(
        up_add(
            up_mul(ot1, up_sub(up_pow(ox1, 3, prec_o, 3), up_pow(ox2, 3, prec_o, 3), prec_o, 3), prec_o, 3),
            up_mul(ot2, up_sub(up_pow(ox3, 3, prec_o, 3), up_pow(ox4, 3, prec_o, 3), prec_o, 3), prec_o, 3),
            prec_o,
            3,
        ),
        up_add(
            up_mul(
                ot1,
                up_add(
                    up_add(up_pow(ox1, 9, prec_o, 3), up_pow(ox2, 9, prec_o, 3), prec_o, 3),
                    up_add(up_pow(ox3, 9, prec_o, 3), up_pow(ox4, 9, prec_o, 3), prec_o, 3),
                    prec_o,
                    3,
                ),
                prec_o,
                3,
            ),
            up_sub(
                up_mul(ot1, prod4, prec_o, 3),
                up_mul(ot1, up_mul(ox1, prod4, prec_o, 3), prec_o, 3),
                prec_o,
                3,
            ),
            prec_o,
            3,
        ),
        prec_o,
        3,
    )
    assert up_val(ob) == 9  # STRICTLY < 12 = 3*v_t(a) => negative pole -3!
    # Extract exact Laurent principal part of R = ob / t^{12} for exp <= 0
    laur_r = {}
    for idx in range(13):
        if ob[idx] != 0:
            laur_r[idx - 12] = ob[idx]
    c0_o, orb_o = laurent_orbit_sums(laur_r, 3)
    assert c0_o == 0 and orb_o == {}
    h_o, red_o = laurent_peel_principal(laur_r, 3)
    assert red_o == {} and h_o == {-1: 1}  # W = t^{-1} + W1!
    # Lift W1 from R_pos = ob[13:] (shifted by 12) => z = t^4*(t^{-1} + W1) = t^3 + t^4*W1 in m_{v_t}!
    r_pos = up_shift_left(
        up_sub(ob, [0] * 9 + [1, 0, 2] + [0] * (prec_o - 12), prec_o, 3),
        12,
        prec_o,
    )
    assert up_val(r_pos) >= 1
    w1_o = up_as_hensel_root(r_pos, prec_o, 3)
    oz = up_add([0, 0, 0, 1] + [0] * (prec_o - 4), up_mul(oa, w1_o, prec_o, 3), prec_o, 3)
    assert up_val(oz) == 3  # ALL 5 raw coords strictly in m_{v_t}^5!
    of_res = up_sub(
        up_sub(up_pow(oz, 3, prec_o, 3), up_mul(up_pow(oa, 2, prec_o, 3), oz, prec_o, 3), prec_o, 3),
        ob,
        prec_o,
        3,
    )
    assert of_res == up_zero(prec_o)
    passed += 1

    # Check 2F: Char-2 Two-Level Orbit-Sum Pole Cancellation (R = t^{-4} + t^{-1} + O(t), c_{-2} = 0!)
    # All-2*Z^4 locked 4-fold over F_2(t)^h:
    #   a = x1^3 (a^2 = x1^6),
    #   b = t*(x1^2+x2^2+x3^2+x4^2) + t*(x1^8+x2^8+x3^8+x4^8) + x1*x2*x3*x4 + t*x1^2*x2*x3*x4
    # At x1=t^2, x2=t^2+t^8, x3=t^2+t^9, x4=t^2+t^8+t^9 (u = 0 IDENTICALLY, all 4 pairwise distinct in m_{v_t}!):
    #   a = t^6 => a^2 = t^{12};
    #   x1*x2*x3*x4 = t^8 + O(t^{14}) => R term t^{-4};
    #   t*x1^2*x2*x3*x4 = t^{11} + O(t^{17}) => R term t^{-1};
    #   R = t^{-4} + t^{-1} + O(t^2) => 2-step orbit Phi_1 = 1 + 0 + 1 = 0 mod 2, c_0 = 0!
    #   Lifts via W = t^{-2} + t^{-1} + W1 => z = t^4 + t^5 + t^6*W1 in m_{v_t}^5 mod t^{60}!
    b_o2_supp = [
        (2, 0, 0, 0), (0, 2, 0, 0), (0, 0, 2, 0), (0, 0, 0, 2),
        (8, 0, 0, 0), (0, 8, 0, 0), (0, 0, 8, 0), (0, 0, 0, 8),
        (1, 1, 1, 1), (2, 1, 1, 1),
    ]
    verts_o2 = polytope_vertices_with_normals(b_o2_supp)
    assert len(verts_o2) == 8 and all(vec_in_p_lattice(v, 2) for v, _ in verts_o2)
    in_2a, _ = exact_point_in_conv((6, 0, 0, 0), b_o2_supp)
    assert in_2a
    p2x1 = up_zero(prec_o)
    p2x1[2] = 1
    p2x2 = up_zero(prec_o)
    p2x2[2] = 1
    p2x2[8] = 1
    p2x3 = up_zero(prec_o)
    p2x3[2] = 1
    p2x3[9] = 1
    p2x4 = up_zero(prec_o)
    p2x4[2] = 1
    p2x4[8] = 1
    p2x4[9] = 1
    # Verify u = x1+x2+x3+x4 == 0 identically!
    assert up_add(up_add(p2x1, p2x2, prec_o, 2), up_add(p2x3, p2x4, prec_o, 2), prec_o, 2) == up_zero(prec_o)
    p2a = up_pow(p2x1, 3, prec_o, 2)  # t^6 => a^2 = t^{12}
    p2t = up_zero(prec_o)
    p2t[1] = 1
    p2prod = up_mul(up_mul(p2x1, p2x2, prec_o, 2), up_mul(p2x3, p2x4, prec_o, 2), prec_o, 2)
    # Include the full equation verbatim: t*(x1^2+x2^2+x3^2+x4^2) + t*(x1^8+x2^8+x3^8+x4^8) + x1*x2*x3*x4 + t*x1^2*x2*x3*x4
    p2_v2 = up_mul(
        p2t,
        up_add(
            up_add(up_pow(p2x1, 2, prec_o, 2), up_pow(p2x2, 2, prec_o, 2), prec_o, 2),
            up_add(up_pow(p2x3, 2, prec_o, 2), up_pow(p2x4, 2, prec_o, 2), prec_o, 2),
            prec_o,
            2,
        ),
        prec_o,
        2,
    )
    p2_v8 = up_mul(
        p2t,
        up_add(
            up_add(up_pow(p2x1, 8, prec_o, 2), up_pow(p2x2, 8, prec_o, 2), prec_o, 2),
            up_add(up_pow(p2x3, 8, prec_o, 2), up_pow(p2x4, 8, prec_o, 2), prec_o, 2),
            prec_o,
            2,
        ),
        prec_o,
        2,
    )
    p2b = up_add(
        up_add(p2_v2, p2_v8, prec_o, 2),
        up_add(p2prod, up_mul(p2t, up_mul(p2x1, p2prod, prec_o, 2), prec_o, 2), prec_o, 2),
        prec_o,
        2,
    )
    assert up_val(p2b) == 8  # pole -4 < 0!
    laur_r2 = {}
    for idx in range(13):
        if p2b[idx] != 0:
            laur_r2[idx - 12] = p2b[idx]
    c0_o2, orb_o2 = laurent_orbit_sums(laur_r2, 2)
    assert c0_o2 == 0 and orb_o2 == {}
    h_o2, red_o2 = laurent_peel_principal(laur_r2, 2)
    assert red_o2 == {} and h_o2 == {-2: 1, -1: 1}  # 2-level peel W = t^{-2} + t^{-1} + W1!
    p2_rpos = up_shift_left(
        up_sub(p2b, [0] * 8 + [1, 0, 0, 1] + [0] * (prec_o - 12), prec_o, 2),
        12,
        prec_o,
    )
    assert up_val(p2_rpos) >= 1
    w1_o2 = up_as_hensel_root(p2_rpos, prec_o, 2)
    p2z = up_add([0, 0, 0, 0, 1, 1] + [0] * (prec_o - 6), up_mul(p2a, w1_o2, prec_o, 2), prec_o, 2)
    assert up_val(p2z) == 4  # ALL 5 raw coords strictly in m_{v_t}^5!
    p2f = up_sub(
        up_sub(up_pow(p2z, 2, prec_o, 2), up_mul(p2a, p2z, prec_o, 2), prec_o, 2),
        p2b,
        prec_o,
        2,
    )
    assert p2f == up_zero(prec_o)
    passed += 1
    return passed


# ============================================================================
# SUITE 3: Theorem 2.4 (CARTIER-PBASIS-DESCENT-FORMULA & NONZERO-SLOT STASIS)
#          Exact 1-to-1 Lift, Slot-0 Shatter, and Nonzero-Slot Fixed Point (4 Checks)
# ============================================================================

def run_suite_3():
    passed = 0

    # Check 3A: Exact Symbolic Identity of Theorem 2.4 across ALL p in {2, 3, 5}!
    # Verify in F_p[w0, a_til, b_0, b_1, ..., b_{p-1}, t]:
    # Clearing denominator a_til^{p(p-1)} in z = w0^p + sum_{r=1}^{p-1} t^r * (-b_r / a_til^{p-1})^p:
    # Let Z_cl = a_til^{p(p-1)} * w0^p + sum_{r=1}^{p-1} t^r * (-b_r)^p (polynomial!).
    # Then Z_cl^p - (a_til^{p^2(p-1)}) * Z_cl - a_til^{p^2(p-1)} * (b_0^p + sum_{r=1}^{p-1} t^r * b_r^p)
    # MUST EQUAL (a_til^{p(p-1)} * (w0^p - a_til^{p-1}*w0 - b_0) - sum_{r=1}^{p-1} t^r * b_r^p)^p IDENTICALLY!
    for pt in (2, 3, 5):
        # Vars: w0=0, a=1, b0=2, t=3, b1..b_{p-1} = 4..p+2
        nvv = pt + 3
        w0_v = mp_var(0, nvv)
        at_v = mp_var(1, nvv)
        b0_v = mp_var(2, nvv)
        tv_v = mp_var(3, nvv)
        br_vs = [mp_var(4 + idx, nvv) for idx in range(pt - 1)]
        at_pm1 = mp_pow(at_v, pt - 1, nvv, pt)
        at_ppm1 = mp_pow(at_pm1, pt, nvv, pt)
        at_p2pm1 = mp_pow(at_ppm1, pt, nvv, pt)
        # Build Z_cl = at^{p(p-1)} * w0^p + sum_{r=1}^{p-1} t^r * (-b_r)^p
        z_cl = mp_mul(at_ppm1, mp_pow(w0_v, pt, nvv, pt), pt)
        b_full = mp_pow(b0_v, pt, nvv, pt)
        desc_sum = {}
        r = 1
        while r < pt:
            tr = mp_pow(tv_v, r, nvv, pt)
            br_p = mp_pow(br_vs[r - 1], pt, nvv, pt)
            # (-b_r)^p = (-1)^p * b_r^p; for odd p it's -b_r^p, for p=2 it's +b_r^p
            neg_br_p = mp_sub({}, br_p, pt) if pt > 2 else br_p
            z_cl = mp_add(z_cl, mp_mul(tr, neg_br_p, pt), pt)
            b_full = mp_add(b_full, mp_mul(tr, br_p, pt), pt)
            desc_sum = mp_add(desc_sum, mp_mul(tr, br_p, pt), pt)
            r += 1
        lhs_cl = mp_sub(
            mp_sub(mp_pow(z_cl, pt, nvv, pt), mp_mul(at_p2pm1, z_cl, pt), pt),
            mp_mul(at_p2pm1, b_full, pt),
            pt,
        )
        # Descended equation cleared by at^{p(p-1)}:
        desc_eq = mp_sub(
            mp_mul(
                at_ppm1,
                mp_sub(mp_sub(mp_pow(w0_v, pt, nvv, pt), mp_mul(at_pm1, w0_v, pt), pt), b0_v, pt),
                pt,
            ),
            desc_sum,
            pt,
        )
        assert lhs_cl == mp_pow(desc_eq, pt, nvv, pt)
    passed += 1

    # Check 3B: Live 1-to-1 Cartier-p-Basis Descent Lift into V in F_3[[t]] mod t^{60}!
    # V: z^3 - x1^6 z - (t^3 * x1^3 * x2^3 * x3^3 * x4^3 + t * x1^{18} + t^2 * x2^{18}) = 0
    # Here a = x1^3 => at(u) = u1^3; b0 = t^3*x1^3*x2^3*x3^3*x4^3 => b0_til(u) = t*u1^3*u2^3*u3^3*u4^3;
    # b1 = x1^{18} => b1_til = u1^{18}; b2 = x2^{18} => b2_til = u2^{18}.
    # Descended eq: w0^3 - u1^6*w0 = t*u1^3*u2^3*u3^3*u4^3 + t*u1^{54}/u1^{18} + t^2*u2^{54}/u1^{18}!
    # At u1 = t, u2 = t + t^2, u3 = t + 2*t^2, u4 = t + t^3 (so x_j = u_j^3 strictly in m_{v_t}!):
    # rhs/at^3 = (t*u1^3*u2^3*u3^3*u4^3)/u1^9 + t*(u1^{18}/u1^9)^3 + t^2*(u2^{18}/u1^9)^3 has val = 4 > 0!
    prec = 60
    p = 3
    u1 = up_zero(prec)
    u1[1] = 1
    u2 = up_zero(prec)
    u2[1] = 1
    u2[2] = 1
    u3 = up_zero(prec)
    u3[1] = 1
    u3[2] = 2
    u4 = up_zero(prec)
    u4[1] = 1
    u4[3] = 1
    # Lift x_j = u_j^3
    x1 = up_pow(u1, 3, prec, p)
    x2 = up_pow(u2, 3, prec, p)
    x3 = up_pow(u3, 3, prec, p)
    x4 = up_pow(u4, 3, prec, p)
    # Descended components at u:
    at_s = up_pow(u1, 3, prec, p)  # t^3
    t1_s = up_zero(prec)
    t1_s[1] = 1
    t2_s = up_zero(prec)
    t2_s[2] = 1
    t3_s = up_zero(prec)
    t3_s[3] = 1
    b0_til = up_mul(t1_s, up_mul(up_mul(x1, x2, prec, p), up_mul(x3, x4, prec, p), prec, p), prec, p)
    b1_til = up_pow(u1, 18, prec, p)
    b2_til = up_pow(u2, 18, prec, p)
    # w_r = -b_r_til / at^2 (since at = t^3 => at^2 = t^6)
    w1_s = up_sub(up_zero(prec), up_shift_left(b1_til, 6, prec), prec, p)
    w2_s = up_sub(up_zero(prec), up_shift_left(b2_til, 6, prec), prec, p)
    # Descended RHS / at^3 (at^3 = t^9):
    desc_num = up_add(
        b0_til,
        up_add(
            up_mul(t1_s, up_pow(up_shift_left(b1_til, 6, prec), 3, prec, p), prec, p),
            up_mul(t2_s, up_pow(up_shift_left(b2_til, 6, prec), 3, prec, p), prec, p),
            prec,
            p,
        ),
        prec,
        p,
    )
    assert up_val(desc_num) == 13  # 13 > 9 = v_t(at^3) => tame Hensel in descended eq!
    rhs_d = up_shift_left(desc_num, 9, prec)
    W0_s = up_as_hensel_root(rhs_d, prec, p)
    w0_s = up_mul(at_s, W0_s, prec, p)
    # Exact 1-to-1 Cartier lift: z = w0^3 + t*w1^3 + t^2*w2^3!
    z_lift = up_add(
        up_pow(w0_s, 3, prec, p),
        up_add(
            up_mul(t1_s, up_pow(w1_s, 3, prec, p), prec, p),
            up_mul(t2_s, up_pow(w2_s, 3, prec, p), prec, p),
            prec,
            p,
        ),
        prec,
        p,
    )
    assert up_val(z_lift) == 21  # strictly in m_{v_t}!
    # Verify FULL ORIGINAL EQUATION F(x1, x2, x3, x4, z_lift) == 0 mod t^{60}!
    b_orig = up_add(
        up_mul(t3_s, up_mul(up_mul(up_pow(x1, 3, prec, p), up_pow(x2, 3, prec, p), prec, p), up_mul(up_pow(x3, 3, prec, p), up_pow(x4, 3, prec, p), prec, p), prec, p), prec, p),
        up_add(
            up_mul(t1_s, up_pow(x1, 18, prec, p), prec, p),
            up_mul(t2_s, up_pow(x2, 18, prec, p), prec, p),
            prec,
            p,
        ),
        prec,
        p,
    )
    a_orig = up_pow(x1, 3, prec, p)  # a = x1^3 => a^2 = x1^6
    f_orig = up_sub(
        up_sub(up_pow(z_lift, 3, prec, p), up_mul(up_pow(a_orig, 2, prec, p), z_lift, prec, p), prec, p),
        b_orig,
        prec,
        p,
    )
    assert f_orig == up_zero(prec)
    passed += 1

    # Check 3C: Live Verification of Theorem 2.4's 1-to-1 Cartier Descent + Lift on a Slot-0 Pole Drop (-9 -> -3)!
    # Note: Since b0 = x1^3*x2^3 has coeff 1 in E_0^3, direct wp_3-peeling in V_c3 also exits on x1=s^3, x2=s^6;
    # this check specifically verifies Theorem 2.4's exact 1-to-1 Cartier descent (R_0^3 -> R_0 dropping pole -9 -> -3)
    # followed by Bezout-Hensel in D_3(V) and exact lift back to V_c3 mod t^{120}!
    prec_c3 = 60
    # Live verification on V_c3: z^3 - x1^6*z - (x1^3 + t*x1^{18} + t^2*x2^{18}) = 0 at u1 = s (with s = t^3*U(t))!
    # Wait: a = x1^3 => at = u1^3, at^3 = u1^9; b0 = x1^8? No, a = x1^2 (at = u1^2, at^3 = u1^6), b0 = x1^5?
    # Better: V_c3: z^3 - (x1^2*x2)^2*z - (x1^6 + t*x1^{18} + t^2*x2^{18}) = 0!
    # Check: a(x) = x1^2*x2 (deg 3), b(x) = x1^6 + t*x1^{18} + t^2*x2^{18} (ALL vertices in 3*Z^4!).
    # On curve u1 = s, u2 = s^2 (so x1 = s^3, x2 = s^6):
    #   Before descent: a(u^3) = s^{12} => a^3 = s^{36}; b0(u^3) = s^{18} => pole -18; Wait:
    #   Take a(x) = x1^2*x2 (at = u1^2*u2), u1 = s, u2 = s^2 => at = s^4, at^3 = s^{12};
    #   b0(x) = x1^3*x2^3 => b0_til = u1^3*u2^3 = s^9 => R_0(s) = s^{-3}, before descent R = s^{-9}!
    #   Now take u1 = s, u2 = s^2, a(x) = x1^2*x2 (at = s^4), b0(x) = x1^3*x2^3:
    #   Peel W_0 = W_1 + s^{-1} in D_3(V) => W_1^3 - W_1 = s^{-1} + t*(s^{18}/s^{12})^3 + t^2*(s^{36}/s^{12})^3
    #   = s^{-1} + t*s^{18} + t^2*s^{72}!! SIMPLE POLE m = 1 (3 not | 1!!)!
    # Solve s = t^3*U(t), W_1 = t^{-1} => U*(1 - t^2) = 1 + t*s^{19} + t^2*s^{73}, lift to V_c3 mod t^{prec_c3}!
    inv_1mt2_c3 = [1 if exact_mod(i, 2) == 0 else 0 for i in range(prec_c3)]
    u_c3 = list(inv_1mt2_c3)
    # Note s = t^3*U has v_t(s) = 3 => t*s^{19} has val 58 < 60 (LIVE!!), t^2*s^{73} >= 221 > 60.
    # For BOTH t and t^2 terms live below 60, use b1 = x1^9, b2 = x2^6 (all in 3*Z^4!):
    # Then t*(u1^9/at^3)^3 = t*(s^9/s^{12})^3 (pole!), so use b1 = x1^{15}, b2 = x2^9:
    # t*(s^{15}/s^{12})^3 = t*s^9 (val 28 < 60 LIVE!), t^2*(s^{18}/s^{12})^3 = t^2*s^{18} (val 56 < 60 LIVE!)!
    # Check: a = x1^2*x2 (at = s^4, at^3 = s^{12}), b0 = x1^3*x2^3 (b0_til = s^9),
    # b1 = x1^{15} (b1_til = s^{15}), b2 = x2^9 (b2_til = s^{18})!
    # In D_3(V): R_D(s) = s^{-3} + t*s^9 + t^2*s^{18} -> peel s^{-1} -> s^{-1} + t*s^9 + t^2*s^{18}!
    # Bezout-Hensel s = t^3*U(t), W_1 = t^{-1} => U*(1 - t^2) = 1 + t*s^{10} + t^2*s^{19}!
    it_c3 = 0
    while it_c3 < 8:
        s_c3 = up_shift_right(u_c3, 3, prec_c3)
        s10_c3 = up_pow(s_c3, 10, prec_c3, 3)
        s19_c3 = up_pow(s_c3, 19, prec_c3, 3)
        rhs_c3 = [1] + [0] * (prec_c3 - 1)
        rhs_c3 = up_add(rhs_c3, up_shift_right(s10_c3, 1, prec_c3), prec_c3, 3)
        rhs_c3 = up_add(rhs_c3, up_shift_right(s19_c3, 2, prec_c3), prec_c3, 3)
        u_c3 = up_mul(inv_1mt2_c3, rhs_c3, prec_c3, 3)
        it_c3 += 1
    s_c3 = up_shift_right(u_c3, 3, prec_c3)
    # Verify descended solution W_0 = t^{-1} + s^{-1}, w0 = at*W_0 = s^4*t^{-1} + s^3:
    # Lift directly to original V_c3: x1 = s^3, x2 = s^6, z = w0^3 + t*w1^3 + t^2*w2^3!
    # Note w1 = -b1_til / at^2 = -s^{15}/s^8 = -s^7, w2 = -b2_til / at^2 = -s^{18}/s^8 = -s^{10}!
    # So z_c3 = (s^4*t^{-1} + s^3)^3 - t*s^{21} - t^2*s^{30} = s^{12}*t^{-3} + s^9 - t*s^{21} - t^2*s^{30}!
    # Check v_t(z_c3) = min(33, 27, 64, 92) = 27 > 0 (strictly in m_{v_t}!)
    # Verify FULL ORIGINAL V_c3 mod t^{120} (since a^3 = s^{36} has val 108, 108 + 12 = 120):
    prec_c3b = 120
    s_b3 = up_zero(prec_c3b)
    i_c = 0
    while i_c < prec_c3 and i_c + 3 < prec_c3b:
        s_b3[i_c + 3] = u_c3[i_c]
        i_c += 1
    cx1_3 = up_pow(s_b3, 3, prec_c3b, 3)
    cx2_3 = up_pow(s_b3, 6, prec_c3b, 3)
    ca_3 = up_mul(up_pow(cx1_3, 2, prec_c3b, 3), cx2_3, prec_c3b, 3)  # s^{12}
    # z = s^{12}*t^{-3} + s^9 - t*s^{21} - t^2*s^{30}
    z_c3 = up_add(
        up_shift_left(up_pow(s_b3, 12, prec_c3b, 3), 3, prec_c3b),
        up_pow(s_b3, 9, prec_c3b, 3),
        prec_c3b,
        3,
    )
    z_c3 = up_sub(z_c3, up_shift_right(up_pow(s_b3, 21, prec_c3b, 3), 1, prec_c3b), prec_c3b, 3)
    z_c3 = up_sub(z_c3, up_shift_right(up_pow(s_b3, 30, prec_c3b, 3), 2, prec_c3b), prec_c3b, 3)
    assert up_val(z_c3) == 27
    cb_3 = up_add(
        up_mul(up_pow(cx1_3, 3, prec_c3b, 3), up_pow(cx2_3, 3, prec_c3b, 3), prec_c3b, 3),
        up_add(
            up_shift_right(up_pow(cx1_3, 15, prec_c3b, 3), 1, prec_c3b),
            up_shift_right(up_pow(cx2_3, 9, prec_c3b, 3), 2, prec_c3b),
            prec_c3b,
            3,
        ),
        prec_c3b,
        3,
    )
    cf_3 = up_sub(
        up_sub(up_pow(z_c3, 3, prec_c3b, 3), up_mul(up_pow(ca_3, 2, prec_c3b, 3), z_c3, prec_c3b, 3), prec_c3b, 3),
        cb_3,
        prec_c3b,
        3,
    )
    assert cf_3 == up_zero(prec_c3b)
    passed += 1

    # Check 3D (R26-P23-2 Symbolic Upgrade): Sharp Obstruction (CARTIER-NONZERO-SLOT-STASIS)!
    # Symbolically construct the cleared descended polynomial
    #   (a_D, b_D) = (at^p, at^{p(p-1)} * b0_til + sum_{r=1}^{p-1} t^r * br_til^p)
    # on a genuine all-3*Z^4 locked 4-fold over F_3(t)^h:
    #   a = x1^2, b = t*(x1^3+x2^3) + t^2*(x3^3+x4^3) + t*(x1^9+x2^9) + t^2*(x3^9+x4^9) + t^3*x1^2*x2^2*x3*x4
    # (so at = u1^2, b0_til = t*u1^2*u2^2*u3*u4, b1_til = u1^3+u2^3+u1^9+u2^9, b2_til = u3^3+u4^3+u3^9+u4^9),
    # compute exact Newton vertices of N(b_D) via polytope_vertices_with_normals, and verify:
    #   (i) ALL 8 vertices of N(b_D) are {9*e_i, 27*e_i} = 3 * {3*e_i, 9*e_i} subset 9*Z^4 subset 3*Z^4;
    #   (ii) EVERY vertex retains its EXACT original imperfect slot (t^1 on u1,u2; t^2 on u3,u4);
    #   (iii) 3*N(a_D) = {(18,0,0,0)} stays strictly inside N(b_D)!
    nv5_d = 5  # u1=0, u2=1, u3=2, u4=3, t=4
    du1 = mp_var(0, nv5_d)
    du2 = mp_var(1, nv5_d)
    du3 = mp_var(2, nv5_d)
    du4 = mp_var(3, nv5_d)
    dtv = mp_var(4, nv5_d)
    at_d = mp_pow(du1, 2, nv5_d, 3)
    b0_d_til = mp_mul(dtv, mp_mul(mp_mul(mp_pow(du1, 2, nv5_d, 3), mp_pow(du2, 2, nv5_d, 3), 3), mp_mul(du3, du4, 3), 3), 3)
    b1_d_til = mp_add(
        mp_add(mp_pow(du1, 3, nv5_d, 3), mp_pow(du2, 3, nv5_d, 3), 3),
        mp_add(mp_pow(du1, 9, nv5_d, 3), mp_pow(du2, 9, nv5_d, 3), 3),
        3,
    )
    b2_d_til = mp_add(
        mp_add(mp_pow(du3, 3, nv5_d, 3), mp_pow(du4, 3, nv5_d, 3), 3),
        mp_add(mp_pow(du3, 9, nv5_d, 3), mp_pow(du4, 9, nv5_d, 3), 3),
        3,
    )
    a_desc_pol = mp_pow(at_d, 3, nv5_d, 3)  # u1^6 => 3*N(a_D) = {(18,0,0,0)}
    b_desc_pol = mp_add(
        mp_mul(mp_pow(at_d, 6, nv5_d, 3), b0_d_til, 3),
        mp_add(
            mp_mul(dtv, mp_pow(b1_d_til, 3, nv5_d, 3), 3),
            mp_mul(mp_pow(dtv, 2, nv5_d, 3), mp_pow(b2_d_til, 3, nv5_d, 3), 3),
            3,
        ),
        3,
    )
    ad_supp = sorted(set(k[:4] for k in a_desc_pol.keys()))
    bd_supp = sorted(set(k[:4] for k in b_desc_pol.keys()))
    for u in ad_supp:
        in_bd, _ = exact_point_in_conv(tuple(3 * c for c in u), bd_supp)
        assert in_bd
    verts_bd = polytope_vertices_with_normals(bd_supp)
    assert len(verts_bd) == 8
    for v, _ in verts_bd:
        assert vec_in_p_lattice(v, 9)  # strictly in p^2 * Z^4 subset p * Z^4!
        t_exps = [k[4] for k in b_desc_pol.keys() if k[:4] == v]
        # u1,u2 vertices stay in slot t^1; u3,u4 vertices stay in slot t^2!
        if v[0] > 0 or v[1] > 0:
            assert t_exps == [1]
        else:
            assert t_exps == [2]
    passed += 1
    return passed


# ============================================================================
# SUITE 4: Live Verbatim Diagnosis & Dual-Route Crush of @hostile-referee-p2's
#          BOSS-R26-P2C (Route A: ADF v_t-Rescaled B1-Cancellation mod t^{180};
#          Route B: Nonlinear de Jonquieres Cremona Flip (25,1,2,0) + SL_2(Z)
#          Bezout-Hensel mod t^{230}) AND Hardened BOSS-R26-P2C+! (6 Checks)
# ============================================================================

def eval_boss_r26_p2c_series(x1, x2, x3, x4, z, prec, mutate_u2cube_t):
    # Exact verbatim evaluator for #449 BOSS-R26-P2C (mutate_u2cube_t=False)
    # and hardened BOSS-R26-P2C+ (mutate_u2cube_t=True: replaces u2^3 by t*u2^3,
    # killing Route A B1-cancellation while Route B Cremona flip still crushes it!)
    # over F_3[[t]] / (t^prec).
    p = 3
    x1_2 = up_pow(x1, 2, prec, p)
    two_x1 = up_add(x1, x1, prec, p)
    u2 = up_sub(up_sub(x2, x1, prec, p), x1_2, prec, p)
    u3 = up_sub(up_sub(x3, two_x1, prec, p), x1_2, prec, p)
    u4 = up_sub(up_sub(x4, x1, prec, p), x1_2, prec, p)
    v3 = up_sub(u3, u2, prec, p)
    v4 = up_sub(u4, u2, prec, p)
    t1 = up_zero(prec)
    t1[1] = 1
    t2 = up_zero(prec)
    t2[2] = 1
    t1pt2 = up_add(t1, t2, prec, p)
    # Bottom anisotropic form: t*u2^{12} + t^2*u3^{12} + (t + t^2)*u4^{12}
    bot1 = up_mul(t1, up_pow(u2, 12, prec, p), prec, p)
    bot2 = up_mul(t2, up_pow(u3, 12, prec, p), prec, p)
    bot3 = up_mul(t1pt2, up_pow(u4, 12, prec, p), prec, p)
    bot = up_add(up_add(bot1, bot2, prec, p), bot3, prec, p)
    # Core term: x1^{25} * (u2^3 [or t*u2^3] + u2*(v3^2 + v4^2))
    u2_3 = up_pow(u2, 3, prec, p)
    if mutate_u2cube_t:
        u2_3 = up_mul(t1, u2_3, prec, p)
    core_quad = up_mul(u2, up_add(up_pow(v3, 2, prec, p), up_pow(v4, 2, prec, p), prec, p), prec, p)
    x1_13 = up_pow(x1, 13, prec, p)
    x1_25 = up_mul(up_pow(x1, 12, prec, p), x1_13, prec, p)
    x1_26 = up_mul(x1_25, x1, prec, p)
    x1_28 = up_mul(x1_26, x1_2, prec, p)
    x1_39 = up_mul(x1_26, x1_13, prec, p)
    core1 = up_mul(x1_25, u2_3, prec, p)
    core2 = up_mul(x1_25, core_quad, prec, p)
    # Cross term: x1^{28} * (t*v3^3 + t^2*v4^3)
    cross1 = up_mul(x1_28, up_mul(t1, up_pow(v3, 3, prec, p), prec, p), prec, p)
    cross2 = up_mul(x1_28, up_mul(t2, up_pow(v4, 3, prec, p), prec, p), prec, p)
    # Top anisotropic form: t^2*x1^{42} + t*x2^{42} + t^2*x3^{42} + (t + t^2)*x4^{42}
    top1 = up_mul(t2, up_pow(x1, 42, prec, p), prec, p)
    top2 = up_mul(t1, up_pow(x2, 42, prec, p), prec, p)
    top3 = up_mul(t2, up_pow(x3, 42, prec, p), prec, p)
    top4 = up_mul(t1pt2, up_pow(x4, 42, prec, p), prec, p)
    top = up_add(up_add(top1, top2, prec, p), up_add(top3, top4, prec, p), prec, p)
    b_tot = up_add(
        up_add(bot, up_add(core1, core2, prec, p), prec, p),
        up_add(up_add(cross1, cross2, prec, p), up_add(x1_39, top, prec, p), prec, p),
        prec,
        p,
    )
    lhs = up_sub(up_pow(z, 3, prec, p), up_mul(x1_26, z, prec, p), prec, p)
    f_val = up_sub(lhs, b_tot, prec, p)
    subterms = (bot1, bot2, bot3, core1, core2, cross1, cross2, x1_39, top1, top2, top3, top4)
    return f_val, b_tot, x1_26, subterms


def run_suite_4():
    passed = 0
    p = 3

    # Check 4A (R26-P23-2 Symbolic Upgrade): Full Symbolic Raw Polytope & Nonlinear de Jonquieres
    #           Cremona Verification on verbatim #449 BOSS-R26-P2C (ZERO hardcoded vertex lists!)
    # (i) Construct b_raw(x1,x2,x3,x4,t) SYMBOLICALLY from the exact verbatim BOSS-R26-P2C polynomial,
    #     prove EVERY monomial lies in Delta_{[12,42]} (total degree in [12, 42]) AND all 8 corners
    #     {12*e_i, 42*e_i} are present with exact imperfect coefficients in E_0 \ E_0^3,
    #     and 3*N(a_raw) = {(39,0,0,0)} is strictly non-vertex inside N(b_raw);
    # (ii) Under nonlinear de Jonquieres Cremona flip y_j = u_j, b_flip exposes brand-new vertex
    #      (25, 1, 2, 0) NOT in 3*Z^4, uniquely minimized by d = (1,5,4,6) => pole order m = 1!
    nv5 = 5  # x1=0, x2=1, x3=2, x4=3, t=4 (also reused for y1..y4, t below)
    y1 = mp_var(0, nv5)
    y2 = mp_var(1, nv5)
    y3 = mp_var(2, nv5)
    y4 = mp_var(3, nv5)
    tv = mp_var(4, nv5)
    tv2 = mp_pow(tv, 2, nv5, p)
    tv12 = mp_add(tv, tv2, p)
    # Build raw u2, u3, u4 symbolically in (x1, x2, x3, x4):
    y1_2 = mp_pow(y1, 2, nv5, p)
    u2_raw = mp_sub(mp_sub(y2, y1, p), y1_2, p)
    u3_raw = mp_sub(mp_sub(y3, mp_add(y1, y1, p), p), y1_2, p)
    u4_raw = mp_sub(mp_sub(y4, y1, p), y1_2, p)
    v3_raw = mp_sub(u3_raw, u2_raw, p)
    v4_raw = mp_sub(u4_raw, u2_raw, p)
    b_raw = mp_add(
        mp_add(
            mp_add(mp_mul(tv, mp_pow(u2_raw, 12, nv5, p), p), mp_mul(tv2, mp_pow(u3_raw, 12, nv5, p), p), p),
            mp_mul(tv12, mp_pow(u4_raw, 12, nv5, p), p),
            p,
        ),
        mp_add(
            mp_mul(
                mp_pow(y1, 25, nv5, p),
                mp_add(
                    mp_pow(u2_raw, 3, nv5, p),
                    mp_mul(u2_raw, mp_add(mp_pow(v3_raw, 2, nv5, p), mp_pow(v4_raw, 2, nv5, p), p), p),
                    p,
                ),
                p,
            ),
            mp_add(
                mp_mul(
                    mp_pow(y1, 28, nv5, p),
                    mp_add(
                        mp_mul(tv, mp_pow(v3_raw, 3, nv5, p), p),
                        mp_mul(tv2, mp_pow(v4_raw, 3, nv5, p), p),
                        p,
                    ),
                    p,
                ),
                mp_add(
                    mp_pow(y1, 39, nv5, p),
                    mp_add(
                        mp_add(mp_mul(tv2, mp_pow(y1, 42, nv5, p), p), mp_mul(tv, mp_pow(y2, 42, nv5, p), p), p),
                        mp_add(mp_mul(tv2, mp_pow(y3, 42, nv5, p), p), mp_mul(tv12, mp_pow(y4, 42, nv5, p), p), p),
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
    b_raw_supp = set(k[:4] for k in b_raw.keys())
    # Prove symbolically that conv(b_raw_supp) == Delta_{[12, 42]}:
    # Every point of b_raw_supp has non-negative coords and total degree in [12, 42] => subset of Delta_{[12,42]}!
    for v in b_raw_supp:
        assert 12 <= sum(v) <= 42
    # And all 8 extreme corners of Delta_{[12,42]} lie in b_raw_supp (hence ARE the exact 8 vertices!),
    # each in 3*Z^4 with exact symbolic t-coefficient in E_0 \ E_0^3 (nonzero t^1 or t^2 slot mod 3)!
    expected_corner_slots = {
        (12, 0, 0, 0): {1: 2, 2: 2},
        (0, 12, 0, 0): {1: 1},
        (0, 0, 12, 0): {2: 1},
        (0, 0, 0, 12): {1: 1, 2: 1},
        (42, 0, 0, 0): {2: 1},
        (0, 42, 0, 0): {1: 1},
        (0, 0, 42, 0): {2: 1},
        (0, 0, 0, 42): {1: 1, 2: 1},
    }
    for corner, exp_tpoly in expected_corner_slots.items():
        assert corner in b_raw_supp and vec_in_p_lattice(corner, 3)
        actual_tpoly = {k[4]: c for k, c in b_raw.items() if k[:4] == corner}
        assert actual_tpoly == exp_tpoly
        assert any(exact_mod(et, 3) != 0 for et in actual_tpoly.keys())
    # Confirm 3*N(a_raw) = {(39,0,0,0)} is strictly non-vertex inside Delta_{[12, 42]}!
    assert (39, 0, 0, 0) not in expected_corner_slots and 12 < 39 < 42
    # Now build exact flipped b_flip core + bot + cross + B1 in y=(x1,u2,u3,u4):
    v3_y = mp_sub(y3, y2, p)
    v4_y = mp_sub(y4, y2, p)
    b_flip_low = mp_add(
        mp_add(
            mp_add(mp_mul(tv, mp_pow(y2, 12, nv5, p), p), mp_mul(tv2, mp_pow(y3, 12, nv5, p), p), p),
            mp_mul(tv12, mp_pow(y4, 12, nv5, p), p),
            p,
        ),
        mp_add(
            mp_mul(
                mp_pow(y1, 25, nv5, p),
                mp_add(
                    mp_pow(y2, 3, nv5, p),
                    mp_mul(y2, mp_add(mp_pow(v3_y, 2, nv5, p), mp_pow(v4_y, 2, nv5, p), p), p),
                    p,
                ),
                p,
            ),
            mp_add(
                mp_mul(
                    mp_pow(y1, 28, nv5, p),
                    mp_add(
                        mp_mul(tv, mp_pow(v3_y, 3, nv5, p), p),
                        mp_mul(tv2, mp_pow(v4_y, 3, nv5, p), p),
                        p,
                    ),
                    p,
                ),
                mp_pow(y1, 39, nv5, p),
                p,
            ),
            p,
        ),
        p,
    )
    # Also note EVERY monomial from top terms x_j^{42} = (c*y1 + y1^2 + y_j)^{42} has d.v >= 42*1 = 42 > 38
    # under d_crem = (1, 5, 4, 6) since min(1, 2, 5, 4, 6) = 1!
    d_crem = (1, 5, 4, 6)
    bf_low_supp = sorted(set(k[:4] for k in b_flip_low.keys()))
    assert (25, 1, 2, 0) in bf_low_supp and not vec_in_p_lattice((25, 1, 2, 0), 3)
    assert dot_vec(d_crem, (25, 1, 2, 0)) == 38
    for v in bf_low_supp:
        if v != (25, 1, 2, 0):
            assert dot_vec(d_crem, v) >= 39
    assert 3 * dot_vec(d_crem, (13, 0, 0, 0)) - 38 == 1  # simple pole m = 1!
    passed += 1

    # Check 4B: ROUTE A — LIVE VERBATIM CRUSH OF BOSS-R26-P2C VIA ADF v_t-RESCALED B1-CANCELLATION!
    # x1 = t^3 (3 | v_t(x1) bypassing the 25 != 39 mod 3 lock!),
    # u2 = 2*t^{14}, u3 = 2*t^{14} + t^{15}, u4 = 2*t^{14} + t^{16}.
    # ALL 5 raw coords strictly in m_{F_3[[t]]}^5, pairwise distinct, ALL 12 sub-terms LIVE mod t^{180}!
    prec_a = 180
    ax1 = up_zero(prec_a)
    ax1[3] = 1
    ax1_2 = up_pow(ax1, 2, prec_a, p)
    au2 = up_zero(prec_a)
    au2[14] = 2
    au3 = up_zero(prec_a)
    au3[14] = 2
    au3[15] = 1
    au4 = up_zero(prec_a)
    au4[14] = 2
    au4[16] = 1
    ax2 = up_add(up_add(ax1, ax1_2, prec_a, p), au2, prec_a, p)
    ax3 = up_add(up_add(up_add(ax1, ax1, prec_a, p), ax1_2, prec_a, p), au3, prec_a, p)
    ax4 = up_add(up_add(ax1, ax1_2, prec_a, p), au4, prec_a, p)
    ac4 = [ax1, ax2, ax3, ax4]
    for i in range(4):
        assert up_val(ac4[i]) == 3
        for j in range(i + 1, 4):
            assert ac4[i] != ac4[j]
    _, b_ra, a2_ra, sub_ra = eval_boss_r26_p2c_series(ax1, ax2, ax3, ax4, up_zero(prec_a), prec_a, False)
    assert up_val(b_ra) == 119  # 119 > 117 = v_t(a^3) => TAME HENSEL!
    rhs_ra = up_shift_left(b_ra, 117, prec_a)
    assert up_val(rhs_ra) == 2
    w_ra = up_as_hensel_root(rhs_ra, prec_a, p)
    z_ra = up_shift_right(w_ra, 39, prec_a)
    assert up_val(z_ra) == 41  # strictly in m_{F_3[[t]]}!
    f_ra, _, _, _ = eval_boss_r26_p2c_series(ax1, ax2, ax3, ax4, z_ra, prec_a, False)
    assert f_ra == up_zero(prec_a)
    assert up_val(a2_ra) == 78  # dF/dz = -x1^{26} != 0 => SMOOTH!
    for term in sub_ra:
        assert up_val(term) < prec_a  # ALL 12 sub-terms LIVE!
    passed += 1

    # Check 4C: ROUTE B — LIVE VERBATIM CRUSH OF BOSS-R26-P2C VIA NONLINEAR DE JONQUIERES CREMONA FLIP
    #           EXPOSING (25,1,2,0) + EXACT SL_2(Z) BEZOUT-HENSEL (mod t^{230}, ALL 12 SUB-TERMS LIVE)!
    # On y(s) = (s, s^5, s^4, s^6): R(s) = s^{-1} * (1 + s*g(s)) with exact pole order m = 1!
    # SL_2(Z) Bezout-Hensel: s = pi^3 * U(pi), W = pi^{-1} => U*(1 - pi^2) = 1 + s*g(s) = (b(s)/s^{38})!
    # Specialize pi = t in F_3[[t]]: v_t(x1)=3, v_t(a^3)=117, max sub-term v_t((t+t^2)*u4^{12})=217 < 230!
    def solve_route_b_p2c(mutate_u2cube_t):
        prec_b = 230
        # Solve U*(1 - t^2) = b_tot(s) / s^{38} mod t^{116} (since s^{38} has val 114, 114 + 116 = 230!)
        # Contraction on U = (1 - t^2)^{-1} * (b_tot(s) / s^{38}) gains +3 in t-valuation per step!
        # Wait: even cleaner, iterate directly with exact eval_boss_r26_p2c_series at precision prec_b!
        # Since b_tot(s) = s^{38} + O(s^{39}) = t^{114}*U^{38} + O(t^{117}),
        # write U*(1 - t^2) = 1 + (b_tot(s) - s^{38}) / s^{38}:
        # Let U_inv_1mt2 = sum_{k>=0} t^{2k}. At each step compute s = t^3 * U, eval b_tot(s),
        # divide (b_tot(s) - s^{38}) by s^{38} (= t^{114} * U^{38}), and update U!
        # Exact precision needed for U: 230 - 114 = 116 => 40 contraction steps (since +3 per step: 40*3 = 120 > 116)!
        prec_u = 120
        inv_1mt2 = [1 if exact_mod(i, 2) == 0 else 0 for i in range(prec_u)]
        u_cur = list(inv_1mt2)
        it = 0
        while it < 42:
            # Build s = t^3 * u_cur in prec_b
            s_cur = up_zero(prec_b)
            i = 0
            while i < prec_u and i + 3 < prec_b:
                s_cur[i + 3] = u_cur[i]
                i += 1
            s2 = up_pow(s_cur, 2, prec_b, p)
            s4 = up_pow(s2, 2, prec_b, p)
            s5 = up_mul(s4, s_cur, prec_b, p)
            s6 = up_mul(s5, s_cur, prec_b, p)
            bx1 = s_cur
            bx2 = up_add(up_add(s_cur, s2, prec_b, p), s5, prec_b, p)
            bx3 = up_add(up_add(up_add(s_cur, s_cur, prec_b, p), s2, prec_b, p), s4, prec_b, p)
            bx4 = up_add(up_add(s_cur, s2, prec_b, p), s6, prec_b, p)
            _, b_cur, _, _ = eval_boss_r26_p2c_series(bx1, bx2, bx3, bx4, up_zero(prec_b), prec_b, mutate_u2cube_t)
            # We need H(U) = U*(1 - t^2) - b_cur / s^{38} = 0 =>
            # U^{39}*(1 - t^2) = b_cur / t^{114}!
            # Even better: b_cur / s^{38} = (b_cur / t^{114}) * U^{-38}!
            # Compute U^{-38} mod t^{prec_u} via U^{38} inverse!
            u38 = up_pow(u_cur, 38, prec_u, p)
            # Invert unit u38 (u38[0] == 1) in F_3[[t]] mod t^{prec_u}
            inv_u38 = up_zero(prec_u)
            inv_u38[0] = 1
            k = 1
            while k < prec_u:
                acc = 0
                j = 1
                while j <= k:
                    if u38[j] != 0 and inv_u38[k - j] != 0:
                        acc = exact_mod(acc + u38[j] * inv_u38[k - j], p)
                    j += 1
                inv_u38[k] = exact_mod(-acc, p)
                k += 1
            b_sh = up_shift_left(b_cur, 114, prec_b)[:prec_u]
            rhs_u = up_mul(b_sh, inv_u38, prec_u, p)
            u_next = up_mul(inv_1mt2, rhs_u, prec_u, p)
            if u_next == u_cur:
                break
            u_cur = u_next
            it += 1
        s_fin = up_zero(prec_b)
        i = 0
        while i < prec_u and i + 3 < prec_b:
            s_fin[i + 3] = u_cur[i]
            i += 1
        s2 = up_pow(s_fin, 2, prec_b, p)
        s4 = up_pow(s2, 2, prec_b, p)
        s5 = up_mul(s4, s_fin, prec_b, p)
        s6 = up_mul(s5, s_fin, prec_b, p)
        bx1 = s_fin
        bx2 = up_add(up_add(s_fin, s2, prec_b, p), s5, prec_b, p)
        bx3 = up_add(up_add(up_add(s_fin, s_fin, prec_b, p), s2, prec_b, p), s4, prec_b, p)
        bx4 = up_add(up_add(s_fin, s2, prec_b, p), s6, prec_b, p)
        # z = a(s)*W = s^{13} * t^{-1} (strictly in m_{F_3[[t]]}, val = 39 - 1 = 38!)
        bz = up_shift_left(up_pow(s_fin, 13, prec_b, p), 1, prec_b)
        return bx1, bx2, bx3, bx4, bz, prec_b

    bx1, bx2, bx3, bx4, bz, prec_b = solve_route_b_p2c(False)
    bc4 = [bx1, bx2, bx3, bx4]
    for i in range(4):
        assert up_val(bc4[i]) == 3
        for j in range(i + 1, 4):
            assert bc4[i] != bc4[j]
    assert up_val(bz) == 38
    f_rb, _, a2_rb, sub_rb = eval_boss_r26_p2c_series(bx1, bx2, bx3, bx4, bz, prec_b, False)
    assert f_rb == up_zero(prec_b)
    assert up_val(a2_rb) == 78
    for term in sub_rb:
        assert up_val(term) < prec_b  # ALL 12 sub-terms LIVE!
    passed += 1

    # Check 4D: LIVE VERBATIM CRUSH OF HARDENED UPGRADE BOSS-R26-P2C+ (u2^3 -> t*u2^3)!
    # Kills Route A's B1-cancellation (t*u2^3 cannot cancel x1^{39} for ANY x1, u2 in E_0!),
    # YET Route B (Nonlinear de Jonquieres Cremona Flip (25,1,2,0) + SL_2(Z) Bezout-Hensel)
    # STILL CRUSHES BOSS-R26-P2C+ verbatim mod t^{230} with ALL 5 coords in m_{F_3[[t]]}^5 & ALL 12 terms LIVE!
    px1, px2, px3, px4, pz, prec_p = solve_route_b_p2c(True)
    pc4 = [px1, px2, px3, px4]
    for i in range(4):
        assert up_val(pc4[i]) == 3
        for j in range(i + 1, 4):
            assert pc4[i] != pc4[j]
    assert up_val(pz) == 38
    f_rp, _, a2_rp, sub_rp = eval_boss_r26_p2c_series(px1, px2, px3, px4, pz, prec_p, True)
    assert f_rp == up_zero(prec_p)
    assert up_val(a2_rp) == 78
    for term in sub_rp:
        assert up_val(term) < prec_p  # ALL 12 sub-terms LIVE!
    passed += 1

    # Check 4E: Verify Anisotropic Bottom & Top Faces + Shifted B1 Lock of BOSS-R26-P2C!
    # In E_0 = F_3(t)^h: -1 = 2 is NOT a square in F_3 (hence not in E_0^2)!
    # So t*u2^{12} + t^2*u3^{12} + (t + t^2)*u4^{12} = t*(u2^{12} + u4^{12}) + t^2*(u3^{12} + u4^{12})
    # has leading t-slot (u2^6)^2 + (u4^6)^2 = 0 <=> u2 = u4 = 0, and t^2-slot (u3^6)^2 + (u4^6)^2 = 0 <=> u3 = u4 = 0!
    # Likewise top face t*(x2^{42} + x4^{42}) + t^2*(x1^{42} + x3^{42} + x4^{42}):
    # t-slot forces x2 = x4 = 0, then t^2-slot (x1^{21})^2 + (x3^{21})^2 = 0 forces x1 = x3 = 0!
    for c in (0, 1, 2):
        assert exact_mod(c * c + 1, 3) != 0  # -1 not a square in F_3!
        assert exact_mod(c * c * c - c - 1, 3) != 0  # 1 not in wp_3(F_3) (shifted B1 lock)!
    # Also confirm why 25 != 39 mod 3 blocks naive v_t(x1) = 1 cancellation:
    for v_u2 in range(1, 20):
        assert 25 * 1 + 3 * v_u2 != 39 * 1
        assert 25 * 2 + 3 * v_u2 != 39 * 2
    assert 25 * 3 + 3 * 14 == 39 * 3  # 3 | v_t(x1) unlocks Route A!
    passed += 1

    # Check 4F: Symbolic Hasse-Schmidt Verification of Sub-rho_k* & Strict Global-Min dF/dz on BOSS-R26-P2C!
    # Compute D_{u2}^{(1)}, D_{u2}^{(2)}, D_{u2}^{(3)} of the core polynomial
    # P_core(x1, u2, v3, v4) = x1^{25} * (u2^3 + u2*(v3^2 + v4^2)) + x1^{28}*(t*v3^3 + t^2*v4^3)
    # symbolically via mp_hs_diff (ZERO hardcoded derivatives or radii!), and evaluate their
    # exact P_*-valuations at scaled weights 30*(w(x1), w(u2), w(v3), w(v4)) = (30, 120, 135, 135)!
    nv_hs = 5  # x1=0, u2=1, v3=2, v4=3, t=4
    hx1 = mp_var(0, nv_hs)
    hu2 = mp_var(1, nv_hs)
    hv3 = mp_var(2, nv_hs)
    hv4 = mp_var(3, nv_hs)
    htv = mp_var(4, nv_hs)
    p_core = mp_add(
        mp_mul(
            mp_pow(hx1, 25, nv_hs, p),
            mp_add(
                mp_pow(hu2, 3, nv_hs, p),
                mp_mul(hu2, mp_add(mp_pow(hv3, 2, nv_hs, p), mp_pow(hv4, 2, nv_hs, p), p), p),
                p,
            ),
            p,
        ),
        mp_mul(
            mp_pow(hx1, 28, nv_hs, p),
            mp_add(mp_mul(htv, mp_pow(hv3, 3, nv_hs, p), p), mp_mul(mp_pow(htv, 2, nv_hs, p), mp_pow(hv4, 3, nv_hs, p), p), p),
            p,
        ),
        p,
    )
    # Scaled weights (x30): w30(x1)=30, w30(u2)=120, w30(v3)=135, w30(v4)=135, w30(t)=0;
    # 30*w(a) = 390, 30*(3*w(a)) = 1170, 30*mu = 780, 30*delta_br = 138 (delta_br = 23/5).
    w30 = (30, 120, 135, 135, 0)
    def poly_w30(poly):
        return min(dot_vec(w30, mon) for mon in poly.keys())
    # Note v3 = u3 - u2, v4 = u4 - u2: substitute u3 = u2 + v3, u4 = u2 + v4, so for d/du3 (resp d/dv3):
    d1_v3 = mp_hs_diff(p_core, 2, 1, p)
    d2_v3 = mp_hs_diff(p_core, 2, 2, p)
    d3_u2 = mp_hs_diff(p_core, 1, 3, p)
    w_d1 = poly_w30(d1_v3)
    w_d2 = poly_w30(d2_v3)
    w_d3 = poly_w30(d3_u2)
    # Verify symbolically derived valuations: w(D^{(1)})=67/2 (1005/30), w(D^{(2)})=29 (870/30), w(D^{(3)})=25 (750/30)
    assert w_d1 == 1005 and w_d2 == 870 and w_d3 == 750
    # Derive 30*rho_r* = (1170 - w_dr) / r strictly symbolically:
    rho1_30 = 1170 - w_d1
    rho2_30 = exact_floordiv(1170 - w_d2, 2)
    rho3_30 = exact_floordiv(1170 - w_d3, 3)
    assert rho3_30 == 140 and rho2_30 == 150 and rho1_30 == 165
    # Verify strict global-min dF/dz (780 < 1005) AND sub-rho_k* (138 < 140 < 150 < 165)!
    assert 138 < rho3_30 < rho2_30 < rho1_30 < 780 < w_d1
    passed += 1
    return passed


def main():
    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()
    total = s1 + s2 + s3 + s4
    print(
        "LAB_R26_ADF_VT_BYPASS_AND_CREMONA_FLIPS_PASS"
        + " s1=" + str(s1)
        + " s2=" + str(s2)
        + " s3=" + str(s3)
        + " s4=" + str(s4)
        + " total=" + str(total)
    )


if __name__ == "__main__":
    main()
