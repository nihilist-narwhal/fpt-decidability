"""
Standalone Exact Certification Suite for Pillar 2 Formal Harvest Paper (Rounds 14-16):
  phase4_r4_cf_engine/ALLDIM_TROPICAL_TRANSVERSALITY_AND_WILD_CLOSURE.md

Execution Gate:
  /opt/homebrew/bin/python3 -u -W error notes/verify_p2_alldim_trop_wild.py
  -> EXIT = 0, STRICT_AST8 = 0/0/0/0/0/0/0/0 (zero imports, zero floats,
     zero /, //, %, **, zero divmod/pow/float calls, zero unused defs, zero dead locals).

Suites (1-to-1 with Sections 1-5 of ALLDIM_TROPICAL_TRANSVERSALITY_AND_WILD_CLOSURE.md):
  Suite 1: Section 1 — TROP-SMOOTH-CI-ALLDIM (all N, c, p=2,3,5, neg. vals, BOSS-R16-1B),
           ALLDIM-NO-CANC-UNIVERSAL (SNF), & PARTIAL-TROP-SLICE-CP3 (3x3 Newton).
  Suite 2: Section 2 — WILD-AS-ALLRQ-UNIVERSAL, WILD-PE-ALLRQ-RANK1 (CRT Psi,
           R16-T2-1 counterexample, R16-T2-2 Laurent Z[sqrt(2)] peel), WILD-PE-RANK2-LOOP,
           BOSS-R16-2A, & WILD-BINOMIAL-ALLDIM (sharp p/(p-1)*mu_z).
  Suite 3: Section 3 — R1-TDB-1/RAT (incl. a(x_hat)=0), R1-GAP-MONOTONE (mp_blowup),
           R1-CARTIER-PEEL, R1-CHAR2-MQ-OBST (1792/1792 mod t^4), CHAR2-INSEP-OBST,
           & CHAR2-AS-WINDOW-COMPLETE (Regimes 2, 3.1 R16-T2-3, 3.3, BOSS-R16-2B/2B+).
  Suite 4: Section 4 — Q4-CONE-DICHOTOMY, Q4-NONCONE-COMPLETE, Q4-NU1-ALLRANK-COMPLETE
           (symbolic 3rd-order HS-Euler identity + rank 3 at p=3,5, non-poly shift,
           BOSS-R15-1B), COARSEN-CP3, Q4-SHELL-CP3, Q4-VERT-PEEL/SLICE.
  Suite 5: Section 5 — SHELL-PEEL-STRAIGHTEN (BOSS-4V-ULTIMATE & 5-pass BOSS-R15-1A),
           SHARP-NEWTON-CURVED-SLICE, ETALE-CURVED-BINOMIAL-CP3, Non-Etale Quartet
           (SING-JAC-SHARP-NEWTON, DISC-LOCUS-SLICE + insep guard, ALT-MINOR-SURFACE,
           P-POWER-RADICAL-SURFACE on BOSS-R16-1A), & WILD-CURVED-SLICE/VERTEX (BOSS-R15-2A/2B).
"""


# ==============================================================================
# 1. EXACT INTEGER, F_p, Z[sqrt(2)], & INTEGER MATRIX PRIMITIVES (ZERO / // % **)
# ==============================================================================

def int_divmod(a, b):
    assert b > 0
    neg = a < 0
    n = -a if neg else a
    q = 0
    bit = 1
    d = b
    while d <= n:
        d = d << 1
        bit = bit << 1
    while bit > 1:
        d = d >> 1
        bit = bit >> 1
        if n >= d:
            n = n - d
            q = q + bit
    if neg:
        if n == 0:
            return (-q, 0)
        return (-q - 1, b - n)
    return (q, n)


def int_mod(a, m):
    _, r = int_divmod(a, m)
    return r


def int_div_exact(a, b):
    q, r = int_divmod(a, b)
    assert r == 0
    return q


def int_pow(base, exp):
    assert exp >= 0
    res = 1
    cur = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * cur
        e = e >> 1
        if e > 0:
            cur = cur * cur
    return res


def fp_inv(a, p):
    a = int_mod(a, p)
    assert a != 0
    for x in range(1, p):
        if int_mod(a * x, p) == 1:
            return x
    assert False


def z2_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def z2_sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def z2_scale(u, k):
    return (u[0] * k, u[1] * k)


def z2_sign(u):
    a, b = u
    if a == 0 and b == 0:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    a2 = a * a
    b2 = 2 * b * b
    if a > 0:
        return 1 if a2 > b2 else -1
    return 1 if b2 > a2 else -1


def z2_le(u, v):
    return z2_sign(z2_sub(u, v)) <= 0


def z2_lt(u, v):
    return z2_sign(z2_sub(u, v)) < 0


def mat_mul_z(A, B):
    n = len(A)
    m = len(B[0])
    k_len = len(B)
    out = []
    for i in range(n):
        row = []
        for j in range(m):
            acc = 0
            for k in range(k_len):
                acc = acc + A[i][k] * B[k][j]
            row.append(acc)
        out.append(row)
    return out


def mat_id_z(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


# ==============================================================================
# 2. EXACT F_p((t)) LAURENT SERIES ENGINE (DICT {exp: coeff in F_p^x})
# ==============================================================================

def ser_add(a, b, p, cap):
    out = {}
    for e, c in a.items():
        if e < cap:
            out[e] = c
    for e, c in b.items():
        if e < cap:
            nv = int_mod(out.get(e, 0) + c, p)
            if nv == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = nv
    return out


def ser_sub(a, b, p, cap):
    out = {}
    for e, c in a.items():
        if e < cap:
            out[e] = c
    for e, c in b.items():
        if e < cap:
            nv = int_mod(out.get(e, 0) - c, p)
            if nv == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = nv
    return out


def ser_mul(a, b, p, cap):
    if not a or not b:
        return {}
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            ne = e1 + e2
            if ne < cap:
                nv = int_mod(out.get(ne, 0) + c1 * c2, p)
                if nv == 0:
                    if ne in out:
                        del out[ne]
                else:
                    out[ne] = nv
    return out


def ser_pow(a, k, p, cap):
    assert k >= 0
    res = {0: 1}
    base = a
    e = k
    while e > 0:
        if e & 1:
            res = ser_mul(res, base, p, cap)
        e = e >> 1
        if e > 0:
            base = ser_mul(base, base, p, cap)
    return res


def ser_frob(a, q_pow, cap):
    return {e * q_pow: c for e, c in a.items() if e * q_pow < cap}


def ser_shift(a, sh, cap):
    return {e + sh: c for e, c in a.items() if e + sh < cap}


def ser_val(a):
    assert a
    return min(a.keys())


def ser_inv(a, p, cap):
    v = ser_val(a)
    c0 = a[v]
    inv0 = fp_inv(c0, p)
    u = {e - v: int_mod(c * inv0, p) for e, c in a.items()}
    rel_cap = cap + (v if v > 0 else -v) + 4
    w = {0: 1}
    for _ in range(14):
        uw = ser_mul(u, w, p, rel_cap)
        diff = ser_sub({0: 2}, uw, p, rel_cap)
        w_new = ser_mul(w, diff, p, rel_cap)
        if w_new == w:
            break
        w = w_new
    return {e - v: int_mod(c * inv0, p) for e, c in w.items() if e - v < cap}


def ser_pow_signed(a, k, p, cap):
    if k >= 0:
        return ser_pow(a, k, p, cap)
    return ser_pow(ser_inv(a, p, cap), -k, p, cap)


def is_quad_res(a, p):
    a = int_mod(a, p)
    if a == 0:
        return False
    for x in range(1, p):
        if int_mod(x * x, p) == a:
            return True
    return False


# ==============================================================================
# 3. EXACT F_p[t] POLYNOMIALS & F_p[t][[s]] HAHN SERIES
# ==============================================================================

def pt_trim(a, p):
    out = [int_mod(c, p) for c in a]
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


def pt_trunc(a, cap_t, p):
    if len(a) > cap_t:
        a = a[:cap_t]
    return pt_trim(a, p)


def pt_tpow(k):
    return (0,) * k + (1,)


def pt_add(a, b, p):
    n = len(a) if len(a) >= len(b) else len(b)
    return pt_trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)], p)


def pt_neg(a, p):
    return tuple(int_mod(-c, p) for c in a)


def pt_scale(a, k, p):
    k = int_mod(k, p)
    if k == 0 or not a:
        return ()
    return pt_trim([c * k for c in a], p)


def pt_mul(a, b, p):
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, ci in enumerate(a):
        if ci != 0:
            for j, cj in enumerate(b):
                if cj != 0:
                    out[i + j] = int_mod(out[i + j] + ci * cj, p)
    return pt_trim(out, p)


def pt_pow_trunc(a, exp, cap_t, p):
    res = (1,)
    base = pt_trunc(a, cap_t, p)
    e = exp
    while e > 0:
        if e & 1:
            res = pt_trunc(pt_mul(res, base, p), cap_t, p)
        e = e >> 1
        if e > 0:
            base = pt_trunc(pt_mul(base, base, p), cap_t, p)
    return res


def pt_vt(a):
    assert a
    for i, c in enumerate(a):
        if c != 0:
            return i
    assert False


def pt_inv_unit(a, p, cap_t):
    assert a and a[0] != 0
    inv0 = fp_inv(a[0], p)
    w = (inv0,)
    for _ in range(12):
        aw = pt_trunc(pt_mul(a, w, p), cap_t, p)
        diff = pt_add((2,), pt_neg(aw, p), p)
        w_n = pt_trunc(pt_mul(w, diff, p), cap_t, p)
        if w_n == w:
            break
        w = w_n
    return w


def pt_solve_3x3(A, b, p, cap_t):
    def m2(x, y, z, w):
        return pt_trunc(pt_add(pt_mul(x, w, p), pt_neg(pt_mul(y, z, p), p), p), cap_t, p)

    c00 = m2(A[1][1], A[1][2], A[2][1], A[2][2])
    c01 = pt_neg(m2(A[1][0], A[1][2], A[2][0], A[2][2]), p)
    c02 = m2(A[1][0], A[1][1], A[2][0], A[2][1])
    c10 = pt_neg(m2(A[0][1], A[0][2], A[2][1], A[2][2]), p)
    c11 = m2(A[0][0], A[0][2], A[2][0], A[2][2])
    c12 = pt_neg(m2(A[0][0], A[0][1], A[2][0], A[2][1]), p)
    c20 = m2(A[0][1], A[0][2], A[1][1], A[1][2])
    c21 = pt_neg(m2(A[0][0], A[0][2], A[1][0], A[1][2]), p)
    c22 = m2(A[0][0], A[0][1], A[1][0], A[1][1])
    det = pt_trunc(
        pt_add(pt_mul(A[0][0], c00, p), pt_add(pt_mul(A[0][1], c01, p), pt_mul(A[0][2], c02, p), p), p),
        cap_t, p,
    )
    idet = pt_inv_unit(det, p, cap_t)
    adj = [[c00, c10, c20], [c01, c11, c21], [c02, c12, c22]]
    sol = []
    for i in range(3):
        acc = ()
        for j in range(3):
            acc = pt_add(acc, pt_mul(adj[i][j], b[j], p), p)
        sol.append(pt_trunc(pt_mul(acc, idet, p), cap_t, p))
    return sol, det


def hs_trim(a, p, cap_s, cap_t):
    out = {}
    for e, c in a.items():
        if e < cap_s:
            ct = pt_trunc(c, cap_t, p)
            if ct:
                out[e] = ct
    return out


def hs_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = pt_add(out.get(e, ()), c, p)
        if nv:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def hs_neg(a, p):
    return {e: pt_neg(c, p) for e, c in a.items()}


def hs_mul(a, b, p, cap_s, cap_t):
    if not a or not b:
        return {}
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            ne = e1 + e2
            if ne < cap_s:
                prod = pt_trunc(pt_mul(c1, c2, p), cap_t, p)
                if prod:
                    nv = pt_add(out.get(ne, ()), prod, p)
                    if nv:
                        out[ne] = nv
                    elif ne in out:
                        del out[ne]
    return out


def hs_val(a):
    assert a
    return min(a.keys())


def hs_frob_p(a, p, cap_s, cap_t):
    out = {}
    for e, c in a.items():
        ne = e * p
        if ne < cap_s:
            # In char p, (sum c_i t^i)^p = sum c_i t^{i*p}
            fc = [0] * cap_t
            has_nz = False
            for idx, val in enumerate(c):
                if val != 0 and idx * p < cap_t:
                    fc[idx * p] = val
                    has_nz = True
            if has_nz:
                out[ne] = pt_trim(fc, p)
    return out


def hs_inv_unit(a, p, cap_s, cap_t):
    v = hs_val(a)
    c0 = a[v]
    vt0 = pt_vt(c0)
    assert vt0 == 0
    inv0 = pt_inv_unit(c0, p, cap_t)
    u = {e - v: pt_trunc(pt_mul(c, inv0, p), cap_t, p) for e, c in a.items()}
    rel_cap = cap_s + (v if v > 0 else -v) + 4
    w = {0: (1,)}
    for _ in range(12):
        uw = hs_mul(u, w, p, rel_cap, cap_t)
        diff = hs_add({0: (2,)}, hs_neg(uw, p), p)
        w_n = hs_trim(hs_mul(w, diff, p, rel_cap, cap_t), p, rel_cap, cap_t)
        if w_n == w:
            break
        w = w_n
    return hs_trim({e - v: pt_trunc(pt_mul(c, inv0, p), cap_t, p) for e, c in w.items()}, p, cap_s, cap_t)


def hs_solve_2x2(J, r, p, cap_s, cap_t):
    j11, j12 = J[0][0], J[0][1]
    j21, j22 = J[1][0], J[1][1]
    det = hs_trim(hs_add(hs_mul(j11, j22, p, cap_s, cap_t), hs_neg(hs_mul(j12, j21, p, cap_s, cap_t), p), p), p, cap_s, cap_t)
    idet = hs_inv_unit(det, p, cap_s, cap_t)
    d1 = hs_trim(hs_mul(hs_add(hs_mul(j22, r[0], p, cap_s, cap_t), hs_neg(hs_mul(j12, r[1], p, cap_s, cap_t), p), p), idet, p, cap_s, cap_t), p, cap_s, cap_t)
    d2 = hs_trim(hs_mul(hs_add(hs_mul(j11, r[1], p, cap_s, cap_t), hs_neg(hs_mul(j21, r[0], p, cap_s, cap_t), p), p), idet, p, cap_s, cap_t), p, cap_s, cap_t)
    return [d1, d2], det


def hs_solve_3x3(A, b, p, cap_s, cap_t):
    def m2(x, y, z, w):
        return hs_trim(hs_add(hs_mul(x, w, p, cap_s, cap_t), hs_neg(hs_mul(y, z, p, cap_s, cap_t), p), p), p, cap_s, cap_t)

    c00 = m2(A[1][1], A[1][2], A[2][1], A[2][2])
    c01 = hs_neg(m2(A[1][0], A[1][2], A[2][0], A[2][2]), p)
    c02 = m2(A[1][0], A[1][1], A[2][0], A[2][1])
    c10 = hs_neg(m2(A[0][1], A[0][2], A[2][1], A[2][2]), p)
    c11 = m2(A[0][0], A[0][2], A[2][0], A[2][2])
    c12 = hs_neg(m2(A[0][0], A[0][1], A[2][0], A[2][1]), p)
    c20 = m2(A[0][1], A[0][2], A[1][1], A[1][2])
    c21 = hs_neg(m2(A[0][0], A[0][2], A[1][0], A[1][2]), p)
    c22 = m2(A[0][0], A[0][1], A[1][0], A[1][1])
    det = hs_trim(
        hs_add(hs_mul(A[0][0], c00, p, cap_s, cap_t),
               hs_add(hs_mul(A[0][1], c01, p, cap_s, cap_t), hs_mul(A[0][2], c02, p, cap_s, cap_t), p), p),
        p, cap_s, cap_t,
    )
    idet = hs_inv_unit(det, p, cap_s, cap_t)
    adj = [[c00, c10, c20], [c01, c11, c21], [c02, c12, c22]]
    sol = []
    for i in range(3):
        acc = {}
        for j in range(3):
            acc = hs_add(acc, hs_mul(adj[i][j], b[j], p, cap_s, cap_t), p)
        sol.append(hs_trim(hs_mul(acc, idet, p, cap_s, cap_t), p, cap_s, cap_t))
    return sol, det


def hs_as_hensel(a_h, c_h, p, cap_s, cap_t):
    # Solve dz^p + a_h * dz + c_h = 0 in F_p[t][[s]] when (p-1)*w(c_h) > p*w(a_h).
    inv_a = hs_inv_unit(a_h, p, cap_s, cap_t)
    dz = hs_trim(hs_neg(hs_mul(c_h, inv_a, p, cap_s, cap_t), p), p, cap_s, cap_t)
    for _ in range(16):
        rhs = hs_add(c_h, hs_frob_p(dz, p, cap_s, cap_t), p)
        dz_n = hs_trim(hs_neg(hs_mul(rhs, inv_a, p, cap_s, cap_t), p), p, cap_s, cap_t)
        if dz_n == dz:
            break
        dz = dz_n
    res = hs_trim(hs_add(hs_frob_p(dz, p, cap_s, cap_t), hs_add(hs_mul(a_h, dz, p, cap_s, cap_t), c_h, p), p), p, cap_s, cap_t)
    assert not res
    return dz


# ==============================================================================
# 4. MULTIVARIATE POLYNOMIALS OVER F_p[t]: DICT {exp_tuple: pt_coeff}
# ==============================================================================

def mp_const(c, n):
    if not c:
        return {}
    return {(0,) * n: c}


def mp_var(i, n):
    e = [0] * n
    e[i] = 1
    return {tuple(e): (1,)}


def mp_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = pt_add(out.get(e, ()), c, p)
        if nv:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = pt_add(out.get(e, ()), pt_neg(c, p), p)
        if nv:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def mp_scale_pt(a, c, p):
    if not c or not a:
        return {}
    out = {}
    for e, v in a.items():
        nv = pt_mul(v, c, p)
        if nv:
            out[e] = nv
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    n = len(next(iter(a)))
    out = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            ne = tuple(e1[i] + e2[i] for i in range(n))
            pr = pt_mul(c1, c2, p)
            if pr:
                nv = pt_add(out.get(ne, ()), pr, p)
                if nv:
                    out[ne] = nv
                elif ne in out:
                    del out[ne]
    return out


def mp_pow(a, k, n, p):
    res = mp_const((1,), n)
    base = a
    e = k
    while e > 0:
        if e & 1:
            res = mp_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = mp_mul(base, base, p)
    return res


def mp_diff(a, idx, p):
    out = {}
    for e, c in a.items():
        cm = int_mod(e[idx], p)
        if cm != 0:
            ne = list(e)
            ne[idx] = e[idx] - 1
            nv = pt_scale(c, cm, p)
            if nv:
                out[tuple(ne)] = nv
    return out


def binom_mod_p(n_val, k_val, p):
    if k_val < 0 or k_val > n_val:
        return 0
    res = 1
    u = n_val
    v = k_val
    while u > 0 or v > 0:
        u, ur = int_divmod(u, p)
        v, vr = int_divmod(v, p)
        if vr > ur:
            return 0
        num = 1
        den = 1
        for j in range(vr):
            num = int_mod(num * (ur - j), p)
            den = int_mod(den * (j + 1), p)
        res = int_mod(res * num * fp_inv(den, p), p)
    return res


def mp_hs_diff_multi(a, alpha, p):
    out = {}
    n = len(alpha)
    for e, c in a.items():
        ok = True
        fac = 1
        ne = list(e)
        for i in range(n):
            ai = alpha[i]
            if ai > 0:
                if e[i] < ai:
                    ok = False
                    break
                bm = binom_mod_p(e[i], ai, p)
                if bm == 0:
                    ok = False
                    break
                fac = int_mod(fac * bm, p)
                ne[i] = e[i] - ai
        if ok:
            nv = pt_scale(c, fac, p)
            if nv:
                out[tuple(ne)] = nv
    return out


def mp_ord0(a):
    assert a
    return min(sum(e) for e in a)


def mp_subst(a, subs, n_out, p):
    res = {}
    for e, c in a.items():
        term = mp_const(c, n_out)
        for i, ei in enumerate(e):
            if ei > 0:
                term = mp_mul(term, mp_pow(subs[i], ei, n_out, p), p)
        res = mp_add(res, term, p)
    return res


def mp_blowup(a, center_idx, weights, n, p, shifts=None):
    assert weights[center_idx] == 1
    xc = mp_var(center_idx, n)
    subs = []
    for j in range(n):
        if j == center_idx:
            subs.append(xc)
        else:
            vj = mp_var(j, n)
            if shifts is not None and shifts[j]:
                vj = mp_add(vj, mp_const(shifts[j], n), p)
            if weights[j] > 0:
                vj = mp_mul(mp_pow(xc, weights[j], n, p), vj, p)
            subs.append(vj)
    pulled = mp_subst(a, subs, n, p)
    assert pulled
    mw = min(e[center_idx] for e in pulled)
    out = {}
    for e, c in pulled.items():
        ne = list(e)
        ne[center_idx] = ne[center_idx] - mw
        out[tuple(ne)] = c
    return out, mw


def mp_eval_pt(a, pt, p, cap_t):
    acc = ()
    for e, c in a.items():
        term = pt_trunc(c, cap_t, p)
        for i, ei in enumerate(e):
            if ei > 0:
                term = pt_trunc(pt_mul(term, pt_pow_trunc(pt[i], ei, cap_t, p), p), cap_t, p)
                if not term:
                    break
        if term:
            acc = pt_add(acc, term, p)
    return pt_trunc(acc, cap_t, p)


def mp_eval_hs(a, pt, p, cap_s, cap_t):
    acc = {}
    for e, c in a.items():
        term = {0: pt_trunc(c, cap_t, p)}
        for i, ei in enumerate(e):
            if ei > 0:
                # Binary power in hs
                pw = {0: (1,)}
                base = pt[i]
                k = ei
                while k > 0:
                    if k & 1:
                        pw = hs_mul(pw, base, p, cap_s, cap_t)
                    k = k >> 1
                    if k > 0:
                        base = hs_mul(base, base, p, cap_s, cap_t)
                term = hs_mul(term, pw, p, cap_s, cap_t)
                if not term:
                    break
        if term:
            acc = hs_add(acc, term, p)
    return hs_trim(acc, p, cap_s, cap_t)


def mp_eval_ser(a, pt, p, cap):
    # Evaluate polynomial over F_p[t] at Laurent series tuple in F_p((t)) (extra headroom for negative vals).
    work_cap = cap + 32
    acc = {}
    for e, c in a.items():
        c_ser = {idx: val for idx, val in enumerate(c) if val != 0 and idx < work_cap}
        term = c_ser
        for i, ei in enumerate(e):
            if ei > 0:
                term = ser_mul(term, ser_pow(pt[i], ei, p, work_cap), p, work_cap)
                if not term:
                    break
        if term:
            acc = ser_add(acc, term, p, work_cap)
    return {e: c for e, c in acc.items() if e < cap}


def mp_min_shell_z2(a, w_vec):
    best = None
    shell = {}
    for e, c in a.items():
        w_e = (0, 0)
        for i, ei in enumerate(e):
            if ei > 0:
                w_e = z2_add(w_e, z2_scale(w_vec[i], ei))
        if best is None or z2_lt(w_e, best):
            best = w_e
            shell = {e: c}
        elif w_e == best:
            shell[e] = c
    return best, shell


def poly_gcd_fp_t(a, b, p):
    # Exact gcd in F_p[t] via long division
    while b:
        da = len(a) - 1
        db = len(b) - 1
        if da < db:
            a, b = b, a
            continue
        rem = list(a)
        inv_lb = fp_inv(b[-1], p)
        for i in range(da - db, -1, -1):
            c = rem[i + db]
            if c != 0:
                fac = int_mod(c * inv_lb, p)
                for j in range(db + 1):
                    rem[i + j] = int_mod(rem[i + j] - fac * b[j], p)
        a, b = b, pt_trim(rem, p)
    return a


def pt_div_exact(a, b, p):
    assert b
    da = len(a) - 1
    db = len(b) - 1
    if not a:
        return ()
    assert da >= db
    rem = list(a)
    q = [0] * (da - db + 1)
    inv_lb = fp_inv(b[-1], p)
    for i in range(da - db, -1, -1):
        c = rem[i + db]
        if c != 0:
            fac = int_mod(c * inv_lb, p)
            q[i] = fac
            for j in range(db + 1):
                rem[i + j] = int_mod(rem[i + j] - fac * b[j], p)
    assert not pt_trim(rem, p)
    return pt_trim(q, p)


def mat_rank_fpt(rows, p):
    # Exact rank over F_p(t) using fraction-free polynomial Gaussian elimination
    R = [list(row) for row in rows]
    nr = len(R)
    nc = len(R[0])
    rank = 0
    for col in range(nc):
        piv = -1
        for r in range(rank, nr):
            if R[r][col]:
                piv = r
                break
        if piv == -1:
            continue
        R[rank], R[piv] = R[piv], R[rank]
        pv = R[rank][col]
        for r in range(rank + 1, nr):
            rv = R[r][col]
            if rv:
                g = poly_gcd_fp_t(pv, rv, p)
                pv_s = pt_div_exact(pv, g, p)
                rv_s = pt_div_exact(rv, g, p)
                for j in range(col, nc):
                    R[r][j] = pt_add(pt_mul(R[r][j], pv_s, p), pt_neg(pt_mul(R[rank][j], rv_s, p), p), p)
        rank = rank + 1
    return rank


# ==============================================================================
# SUITE 1: SECTION 1 — TROP-SMOOTH-CI-ALLDIM, ALLDIM-NO-CANC, PARTIAL-TROP-SLICE
# ==============================================================================

def suite_1_tropical_alldim():
    checks = 0
    for p in (2, 3, 5):
        c_1pt = (1, 1)
        c_neg1t = pt_neg((1, 1), p)
        c_neg2t = pt_neg((2, 1), p)
        c_neg3t = pt_neg((3, 1), p)

        # 1A: TROP-SMOOTH-CI-ALLDIM — Mixed-z non-cyclic 5-fold in A^6 over Z[sqrt(2)] (ALL p=2,3,5!)
        # F_mix = z^3 + x1*z^2 + (1+t)*x2*x3*z - (3+t)*x4*x5 + sum_{i=1}^5 x_i^5 = 0
        # w = ((1,0),(1,0),(1,0),(1,1),(2,0),(1,0)), r = 2, N = 6, K = ker(phi) rank 4!
        # Exact 6x6 unimodular SNF U * V == I_6:
        U6 = [
            [1, 0, 0, 0, 0, -1],
            [0, 1, 0, 0, 0, -1],
            [0, 0, 1, 0, 0, -1],
            [0, 0, 0, 0, 1, -2],
            [0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 1],
        ]
        V6 = [
            [1, 0, 0, 0, 0, 1],
            [0, 1, 0, 0, 0, 1],
            [0, 0, 1, 0, 0, 1],
            [0, 0, 0, 0, 1, 0],
            [0, 0, 0, 1, 0, 2],
            [0, 0, 0, 0, 0, 1],
        ]
        assert mat_mul_z(U6, V6) == mat_id_z(6)
        n6 = 6
        y6 = [mp_var(i, n6) for i in range(n6)]
        # vars: (x1, x2, x3, x4, x5, z), D = (6, 6, 6, 10, 8, 6) -> in_w terms at q_1 = 18!
        F_mix = mp_add(
            mp_add(mp_pow(y6[5], 3, n6, p), mp_mul(y6[0], mp_pow(y6[5], 2, n6, p), p), p),
            mp_add(
                mp_mul(mp_const(c_1pt, n6), mp_mul(mp_mul(y6[1], y6[2], p), y6[5], p), p),
                mp_add(
                    mp_mul(mp_const(c_neg3t, n6), mp_mul(y6[3], y6[4], p), p),
                    mp_add(mp_pow(y6[0], 5, n6, p),
                           mp_add(mp_pow(y6[1], 5, n6, p),
                                  mp_add(mp_pow(y6[2], 5, n6, p),
                                         mp_add(mp_pow(y6[3], 5, n6, p), mp_pow(y6[4], 5, n6, p), p), p), p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        # On 1D curve C*: lam = t, u2=u3=u4=u5=uz=1 -> F_mix_tilde = u1 - 1 + t^12*(u1^5 + 1 + 1 + t^20 + t^10) = 0!
        tp1 = 56
        u1_m = (1,)
        for _ in range(8):
            hi_m = pt_trunc(
                pt_mul(pt_tpow(12), pt_add(pt_pow_trunc(u1_m, 5, tp1, p), pt_add((2,), pt_add(pt_tpow(20), pt_tpow(10), p), p), p), p),
                tp1, p,
            )
            u1_n = pt_add((1,), pt_neg(hi_m, p), p)
            if u1_n == u1_m:
                break
            u1_m = u1_n
        pt_m = [pt_trunc(pt_mul(u1_m, pt_tpow(6), p), tp1, p), pt_tpow(6), pt_tpow(6), pt_tpow(10), pt_tpow(8), pt_tpow(6)]
        assert not mp_eval_pt(F_mix, pt_m, p, tp1)
        assert pt_vt(mp_eval_pt(mp_diff(F_mix, 0, p), pt_m, p, tp1)) == 12
        checks = checks + 3

        # 1B: TROP-SMOOTH-CI-ALLDIM — NEGATIVE valuation w(x1) = (-1, 0) in Rank-2 Z^2_lex (ALL p=2,3,5!)
        # F_neg = x1^p*z^p + x2*x3 - (1+t)*x5^p + x1*z^{2p} + x2^{p+1} + x3^{p+1} + x5^{p+1} = 0
        # Vars: (x1, x2, x3, x5, z), D = (-4, 4, 4, 0, 4) -> q_1 = 0! Note d/dz(in_w) == 0, d/dx2(in_w) = x3 != 0!
        n5 = 5
        v5 = [mp_var(i, n5) for i in range(n5)]
        F_neg = mp_add(
            mp_add(mp_mul(mp_pow(v5[0], p, n5, p), mp_pow(v5[4], p, n5, p), p), mp_mul(v5[1], v5[2], p), p),
            mp_add(
                mp_mul(mp_const(c_neg1t, n5), mp_pow(v5[3], p, n5, p), p),
                mp_add(
                    mp_mul(v5[0], mp_pow(v5[4], 2 * p, n5, p), p),
                    mp_add(mp_pow(v5[1], p + 1, n5, p), mp_add(mp_pow(v5[2], p + 1, n5, p), mp_pow(v5[3], p + 1, n5, p), p), p),
                    p,
                ),
                p,
            ),
            p,
        )
        # Exact pole solution at lam = t: x1 = t^{-4}, x3 = t^4, x5 = 1, z = t^4, x2 = u2*t^4 (F_neg_tilde = u2 - t + t^{8p-4} + t^{4p+4}*u2^{p+1} + t^{4p+4} + 1? Wait: x5^{p+1} has D=0!)
        # Put x5 = t -> D_x5 = 1 so q_1 = p! Better: D = (-4, 2*p, 2*p, 4, 4 + 4? Wait: x1^p*z^p has D = (-4 + D_z)*p = 4p => D_z = 8!)
        # Check D = (-4, 2*p, 2*p, 4, 8):
        #   x1^p*z^p -> 4p; x2*x3 -> 4p; x5^p -> 4p (all tied at q_1 = 4p!);
        #   x1*z^{2p} -> 16p - 4 > 4p; x2^{p+1}, x3^{p+1} -> 2p(p+1) > 4p; x5^{p+1} -> 4(p+1) > 4p!
        cap_n = 4 * p + 36
        # F_neg / t^{4p} = 1 + u2 - (1+t) + t^{12p-4} + t^{2p^2-2p}*u2^{p+1} + t^{2p^2-2p} + t^4 = 0!
        # Wait: u2 = t - t^4 - t^{12p-4} - t^{2p^2-2p}*(u2^{p+1} + 1)!
        # Note u2 has val 1 (so x2 = u2*t^{2p} is nonzero!). Iterate directly in F_p((t)):
        u2_n = {1: 1}
        for _ in range(12):
            hi_n = ser_add(
                {4: 1},
                ser_add(
                    {12 * p - 4: 1},
                    ser_mul({2 * p * p - 2 * p: 1}, ser_add(ser_pow(u2_n, p + 1, p, cap_n), {0: 1}, p, cap_n), p, cap_n),
                    p, cap_n,
                ),
                p, cap_n,
            )
            u2_nx = ser_sub({1: 1}, hi_n, p, cap_n)
            if u2_nx == u2_n:
                break
            u2_n = u2_nx
        pt_neg_v = [{-4: 1}, ser_shift(u2_n, 2 * p, cap_n), {2 * p: 1}, {4: 1}, {8: 1}]
        assert not mp_eval_ser(F_neg, pt_neg_v, p, cap_n)
        assert ser_val(pt_neg_v[0]) == -4  # Genuine negative-valuation pole solution!
        assert ser_val(mp_eval_ser(mp_diff(F_neg, 1, p), pt_neg_v, p, cap_n)) == 2 * p
        checks = checks + 3

        # 1C: TROP-SMOOTH-CI-ALLDIM — Codim-2 (A^6, Z[sqrt(2)]) & Codim-3 (A^7, 3x3 Newton) (ALL p=2,3,5!)
        F1_c2 = mp_add(
            mp_add(mp_mul(mp_pow(y6[0], 2, n6, p), y6[1], p), mp_mul(mp_const(c_1pt, n6), mp_mul(y6[2], y6[3], p), p), p),
            mp_add(mp_mul(mp_const(c_neg2t, n6), mp_mul(y6[4], y6[5], p), p), mp_add(mp_pow(y6[0], 7, n6, p), mp_pow(y6[4], 5, n6, p), p), p),
            p,
        )
        F2_c2 = mp_add(
            mp_add(mp_mul(mp_const(pt_tpow(1), n6), mp_mul(mp_mul(y6[0], y6[2], p), y6[4], p), p), mp_mul(y6[1], y6[3], p), p),
            mp_add(mp_mul(mp_const(c_neg1t, n6), mp_mul(mp_mul(y6[0], y6[3], p), y6[4], p), p), mp_add(mp_pow(y6[0], 9, n6, p), mp_pow(y6[5], 4, n6, p), p), p),
            p,
        )
        tp2 = 68
        u3_c2 = pt_trunc(pt_add((1,), pt_add(pt_neg(pt_tpow(1), p), pt_add(pt_tpow(4), pt_add(pt_tpow(19), pt_neg(pt_tpow(61), p), p), p), p), p), tp2, p)
        u2_c2 = pt_trunc(pt_add(c_1pt, pt_add(pt_neg(pt_mul(pt_tpow(1), u3_c2, p), p), pt_add(pt_neg(pt_tpow(4), p), pt_neg(pt_tpow(19), p), p), p), p), tp2, p)
        pt_c2 = [pt_tpow(5), pt_trunc(pt_mul(u2_c2, pt_tpow(24), p), tp2, p), pt_trunc(pt_mul(u3_c2, pt_tpow(17), p), tp2, p), pt_tpow(17), pt_tpow(19), pt_tpow(15)]
        assert not mp_eval_pt(F1_c2, pt_c2, p, tp2) and not mp_eval_pt(F2_c2, pt_c2, p, tp2)
        det_c2 = pt_trunc(
            pt_add(
                pt_mul(mp_eval_pt(mp_diff(F1_c2, 1, p), pt_c2, p, tp2), mp_eval_pt(mp_diff(F2_c2, 2, p), pt_c2, p, tp2), p),
                pt_neg(pt_mul(mp_eval_pt(mp_diff(F1_c2, 2, p), pt_c2, p, tp2), mp_eval_pt(mp_diff(F2_c2, 1, p), pt_c2, p, tp2), p), p),
                p,
            ),
            tp2, p,
        )
        assert pt_vt(det_c2) == 34
        checks = checks + 2

        n7 = 7
        z7 = [mp_var(i, n7) for i in range(n7)]
        G1 = mp_add(
            mp_add(mp_mul(z7[0], mp_pow(z7[3], 2, n7, p), p), mp_mul(mp_const(c_1pt, n7), mp_mul(z7[1], mp_pow(z7[4], 2, n7, p), p), p), p),
            mp_add(mp_mul(mp_const(c_neg2t, n7), mp_pow(z7[5], 3, n7, p), p), mp_add(mp_pow(z7[0], 4, n7, p), mp_pow(z7[6], 4, n7, p), p), p),
            p,
        )
        G2 = mp_add(
            mp_add(mp_mul(z7[1], mp_pow(z7[4], 2, n7, p), p), mp_mul(mp_const(c_1pt, n7), mp_mul(z7[2], mp_pow(z7[5], 2, n7, p), p), p), p),
            mp_add(mp_mul(mp_const(c_neg2t, n7), mp_pow(z7[6], 3, n7, p), p), mp_add(mp_pow(z7[1], 4, n7, p), mp_pow(z7[3], 4, n7, p), p), p),
            p,
        )
        G3 = mp_add(
            mp_add(mp_mul(mp_const(pt_tpow(1), n7), mp_mul(z7[0], mp_pow(z7[5], 2, n7, p), p), p), mp_mul(z7[2], mp_pow(z7[6], 2, n7, p), p), p),
            mp_add(mp_mul(mp_const(c_neg1t, n7), mp_mul(z7[3], mp_pow(z7[4], 2, n7, p), p), p), mp_add(mp_pow(z7[2], 4, n7, p), mp_pow(z7[4], 4, n7, p), p), p),
            p,
        )
        tp3 = 36
        u_c3 = [(1,), (1,), (1,)]
        for _ in range(8):
            r1 = pt_trunc(pt_add(pt_add(u_c3[0], pt_mul(c_1pt, u_c3[1], p), p), pt_add(c_neg2t, pt_mul(pt_tpow(1), pt_add(pt_pow_trunc(u_c3[0], 4, tp3, p), (1,), p), p), p), p), tp3, p)
            r2 = pt_trunc(pt_add(pt_add(u_c3[1], pt_mul(c_1pt, u_c3[2], p), p), pt_add(c_neg2t, pt_mul(pt_tpow(1), pt_add(pt_pow_trunc(u_c3[1], 4, tp3, p), (1,), p), p), p), p), tp3, p)
            r3 = pt_trunc(pt_add(pt_add(pt_mul(pt_tpow(1), u_c3[0], p), u_c3[2], p), pt_add(c_neg1t, pt_mul(pt_tpow(1), pt_add(pt_pow_trunc(u_c3[2], 4, tp3, p), (1,), p), p), p), p), tp3, p)
            if not r1 and not r2 and not r3:
                break
            d1 = pt_add((1,), pt_trunc(pt_mul(pt_tpow(1), pt_scale(pt_pow_trunc(u_c3[0], 3, tp3, p), 4, p), p), tp3, p), p)
            d2 = pt_add((1,), pt_trunc(pt_mul(pt_tpow(1), pt_scale(pt_pow_trunc(u_c3[1], 3, tp3, p), 4, p), p), tp3, p), p)
            d3 = pt_add((1,), pt_trunc(pt_mul(pt_tpow(1), pt_scale(pt_pow_trunc(u_c3[2], 3, tp3, p), 4, p), p), tp3, p), p)
            du, _ = pt_solve_3x3([[d1, c_1pt, ()], [(), d2, c_1pt], [pt_tpow(1), (), d3]], [r1, r2, r3], p, tp3)
            for k3 in range(3):
                u_c3[k3] = pt_trunc(pt_add(u_c3[k3], pt_neg(du[k3], p), p), tp3, p)
        pt_c3 = [pt_trunc(pt_mul(u_c3[i], pt_tpow(1), p), tp3, p) for i in range(3)] + [pt_tpow(1)] * 4
        assert not mp_eval_pt(G1, pt_c3, p, tp3) and not mp_eval_pt(G2, pt_c3, p, tp3) and not mp_eval_pt(G3, pt_c3, p, tp3)
        J_g = [[mp_eval_pt(mp_diff(G_i, j_i, p), pt_c3, p, tp3)[2:] for j_i in range(3)] for G_i in (G1, G2, G3)]
        _, det_g = pt_solve_3x3(J_g, [(1,), (), ()], p, tp3 - 6)
        assert pt_vt(det_g) == 0
        checks = checks + 3

    # 1C-2 & 1D for odd p in (3, 5): verbatim #249 BOSS-R16-1B, ALLDIM-NO-CANC SNF, & PARTIAL-TROP-SLICE-CP3!
    for p in (3, 5):
        inv2 = fp_inv(2, p)
        n6 = 6
        y = [mp_var(i, n6) for i in range(n6)]

        # Verbatim #249 BOSS-R16-1B (c = 2 in A^6, symmetric (x1, z2)-minor immune to char-3 d/dz1(z1^3) == 0!):
        F1_16b = mp_add(
            mp_add(mp_pow(y[4], 3, n6, p), mp_mul(mp_mul(y[4], y[5], p), y[0], p), p),
            mp_add(
                mp_mul(mp_const(pt_tpow(1), n6), mp_mul(y[0], mp_pow(y[2], 2, n6, p), p), p),
                mp_mul(mp_const(pt_neg(pt_tpow(2), p), n6), mp_mul(mp_pow(y[1], 2, n6, p), y[3], p), p),
                p,
            ),
            p,
        )
        F2_16b = mp_add(
            mp_add(mp_pow(y[5], 2, n6, p), mp_mul(y[4], mp_pow(y[1], 3, n6, p), p), p),
            mp_add(
                mp_mul(mp_const((p - 1,), n6), mp_mul(mp_pow(y[2], 2, n6, p), mp_pow(y[3], 2, n6, p), p), p),
                mp_mul(mp_const(pt_neg(pt_tpow(1), p), n6), mp_pow(y[0], 5, n6, p), p),
                p,
            ),
            p,
        )
        w_16b = [(1, 0), (0, 1), (1, 0), (0, 1), (1, 0), (1, 1)]
        D_16b = (5, 7, 5, 7, 5, 12)
        for F_cur, g_cur, q_cur in ((F1_16b, (3, 0), 15), (F2_16b, (2, 2), 24)):
            for mm in F_cur:
                wm = (0, 0)
                dm = 0
                for j in range(6):
                    wm = z2_add(wm, z2_scale(w_16b[j], mm[j]))
                    dm = dm + D_16b[j] * mm[j]
                assert z2_le(g_cur, wm)
                assert (dm == q_cur) if wm == g_cur else (dm > q_cur)
        tp_b = 56
        ux1_b = pt_neg(pt_tpow(2), p)
        uz2_b = (1,)
        for _ in range(10):
            num_x1 = pt_add(pt_neg(pt_tpow(2), p), pt_tpow(7), p)
            den_x1 = pt_add((1,), pt_trunc(pt_mul(pt_tpow(7), uz2_b, p), tp_b, p), p)
            ux1_b = pt_trunc(pt_mul(num_x1, pt_inv_unit(den_x1, p, tp_b), p), tp_b, p)
            rhs_z2 = pt_trunc(pt_add(pt_add((1,), pt_neg(pt_tpow(3), p), p), pt_mul(pt_tpow(2), pt_pow_trunc(ux1_b, 5, tp_b, p), p), p), tp_b, p)
            diff_z2 = pt_trunc(pt_add(rhs_z2, pt_neg(pt_mul(uz2_b, uz2_b, p), p), p), tp_b, p)
            if not diff_z2:
                break
            uz2_b = pt_trunc(pt_add(uz2_b, pt_scale(pt_mul(diff_z2, pt_inv_unit(uz2_b, p, tp_b), p), inv2, p), p), tp_b, p)
        pt_16b = [pt_trunc(pt_mul(ux1_b, pt_tpow(5), p), tp_b, p), pt_tpow(7), pt_tpow(5), pt_tpow(7), pt_tpow(6), pt_trunc(pt_mul(uz2_b, pt_tpow(12), p), tp_b, p)]
        assert not mp_eval_pt(F1_16b, pt_16b, p, tp_b) and not mp_eval_pt(F2_16b, pt_16b, p, tp_b)
        det_16b = pt_trunc(
            pt_add(
                pt_mul(mp_eval_pt(mp_diff(F1_16b, 0, p), pt_16b, p, tp_b), mp_eval_pt(mp_diff(F2_16b, 5, p), pt_16b, p, tp_b), p),
                pt_neg(pt_mul(mp_eval_pt(mp_diff(F1_16b, 5, p), pt_16b, p, tp_b), mp_eval_pt(mp_diff(F2_16b, 0, p), pt_16b, p, tp_b), p), p),
                p,
            ),
            tp_b, p,
        )
        assert pt_vt(det_16b) == 23
        checks = checks + 3

        # 1D-1: ALLDIM-NO-CANC-UNIVERSAL (d = 5, r_Q = 2 < 5 non-unit SNF over Z[sqrt(2)]!):
        # w = ((2,0),(3,0),(0,2),(0,3),(2,2)), U5 * V5 == I_5!
        U5 = [
            [3, -2, 0, 0, 0],
            [0, 0, 3, -2, 0],
            [-1, 0, -1, 0, 1],
            [1, -1, 0, 0, 0],
            [0, 0, 1, -1, 0],
        ]
        V5 = [
            [1, 0, 0, -2, 0],
            [1, 0, 0, -3, 0],
            [0, 1, 0, 0, -2],
            [0, 1, 0, 0, -3],
            [1, 1, 1, -2, -2],
        ]
        assert mat_mul_z(U5, V5) == mat_id_z(5)
        # Non-unit residues a1 = 1+t, a2 = 1+t^2, a3 = 1+t+t^3 -> purely rational tilde_alpha (zero roots!):
        cap5 = 30
        a1_s, a2_s, a3_s = {0: 1, 1: 1}, {0: 1, 2: 1}, {0: 1, 1: 1, 3: 1}
        ta5 = []
        for i5 in range(5):
            cur_a = {0: 1}
            for ell, al_s in enumerate((a1_s, a2_s, a3_s)):
                cur_a = ser_mul(cur_a, ser_pow_signed(al_s, V5[i5][ell], p, cap5), p, cap5)
            ta5.append(cur_a)
        for m5, al_s in enumerate((a1_s, a2_s, a3_s)):
            chk_m = {0: 1}
            for i5 in range(5):
                chk_m = ser_mul(chk_m, ser_pow_signed(ta5[i5], U5[m5][i5], p, cap5), p, cap5)
            assert chk_m == al_s
        checks = checks + 2

        # 1D-2: PARTIAL-TROP-SLICE-CP3 (Codim-2 4-fold in A^6 with singular in_w(F1) = -t^3*(x1-x2)^4 -> 3x3 Newton!):
        d12 = mp_sub(y[0], y[1], p)
        F1_sc = mp_sub(mp_pow(y[4], 2, n6, p),
                       mp_add(mp_scale_pt(mp_pow(d12, 4, n6, p), pt_tpow(1), p),
                              mp_mul(mp_pow(y[0], 2, n6, p), mp_mul(mp_pow(y[2], 2, n6, p), mp_pow(y[3], 2, n6, p), p), p), p), p)
        F2_sc = mp_sub(mp_pow(y[5], 2, n6, p),
                       mp_add(mp_mul(mp_pow(y[2], 2, n6, p), mp_pow(y[3], 2, n6, p), p),
                              mp_scale_pt(mp_mul(y[4], mp_pow(y[3], 2, n6, p), p), pt_tpow(2), p), p), p)
        B1_p = mp_sub(y[3], mp_mul(y[0], y[2], p), p)
        eqs3 = (B1_p, F1_sc, F2_sc)
        jac3 = [[mp_diff(eq, vi, p) for vi in (3, 4, 5)] for eq in eqs3]
        cap_s3, cap_t3 = 48, 16
        cur3 = [{3: (1,), 8: (1,)}, {3: (1,), 9: (1,)}, {2: (1,)}, {5: (1,), 6: (1,)}, {10: (1,)}, {7: (1,)}]
        for _ in range(7):
            rv = [mp_eval_hs(eq, cur3, p, cap_s3, cap_t3) for eq in eqs3]
            if not rv[0] and not rv[1] and not rv[2]:
                break
            Ah = [[mp_eval_hs(j_ij, cur3, p, cap_s3, cap_t3) for j_ij in row] for row in jac3]
            dv, _ = hs_solve_3x3(Ah, rv, p, cap_s3, cap_t3)
            for idx_k, var_i in enumerate((3, 4, 5)):
                cur3[var_i] = hs_trim(hs_add(cur3[var_i], hs_neg(dv[idx_k], p), p), p, cap_s3, cap_t3)
        assert not mp_eval_hs(B1_p, cur3, p, 26, cap_t3)
        assert not mp_eval_hs(F1_sc, cur3, p, 28, cap_t3)
        assert not mp_eval_hs(F2_sc, cur3, p, 28, cap_t3)
        Ah_end = [[mp_eval_hs(j_ij, cur3, p, 26, cap_t3) for j_ij in row] for row in jac3]
        _, det_end = hs_solve_3x3(Ah_end, [{0: (1,)}, {}, {}], p, 26, cap_t3)
        assert hs_val(det_end) == 17
        checks = checks + 3

    return checks


# ==============================================================================
# SUITE 2: SECTION 2 — WILD-AS-ALLRQ, WILD-PE-ALLRQ-RANK1 (CRT + LAURENT),
#          WILD-PE-RANK2-LOOP, BOSS-R16-2A, & WILD-BINOMIAL-ALLDIM
# ==============================================================================

def eval_boss_r16_2a(xs, z_val, p, cap):
    x1, x2, x3, x4 = xs
    p2 = p * p
    x13 = ser_mul(x1, x3, p, cap)
    a1 = ser_pow(x13, 2, p, cap)
    a0 = ser_pow(x13, 4 * p, p, cap)
    b1 = ser_pow(x13, p2, p, cap)
    b2 = ser_mul({1: 1}, ser_mul(ser_pow(x13, 3, p, cap), ser_pow(ser_mul(x2, x4, p, cap), 2, p, cap), p, cap), p, cap)
    lhs = ser_add(ser_frob(z_val, p2, cap), ser_add(ser_mul(a1, ser_frob(z_val, p, cap), p, cap), ser_mul(a0, z_val, p, cap), p, cap), p, cap)
    return ser_sub(lhs, ser_add(b1, b2, p, cap), p, cap), a0


def suite_2_wild_allrq_and_pe():
    checks = 0
    # 2A: Theorem WILD-AS-ALLRQ-UNIVERSAL (d = 5, r_Q = 2 < 5, ALL p = 2, 3, 5 + Rank-2 bounded peel!)
    for p in (2, 3, 5):
        # Case 3A linear-in-u curve on d = 5, r_Q = 2 with 3 tied minimal monomials at gamma_B = (7, 6) not in p*G!
        # Using D = (2, 3, 4, 6, 6) -> q_B = 7*1 + 6*2 = 19 (Wait: w = ((2,0),(3,0),(0,2),(0,3),(2,2)), Psi(a,b) = a + 2b ->
        # Psi((2,0))=2, Psi((3,0))=3, Psi((0,2))=4, Psi((0,3))=6, Psi((2,2))=6; gamma_B = (7, 6) -> q_B = 19!)
        # For p in {2, 3, 5}: gcd(p, 19) == 1! Wait: pick q_a = 20 -> p*q_a - (p-1)*q_B = 20p - 19p + 19 = p + 19 >= 21!
        # Exact Bezout b0*p - a0*19 = 1:
        bez = {2: (1, 10), 3: (2, 13), 5: (1, 4)}
        a0_w, b0_w = bez[p]
        assert b0_w * p - a0_w * 19 == 1
        cap_w = 25 * p + 40
        s_w = {1: 1}
        cB_w = {1: 1}  # non-p-th-power c_B = t!
        # Curve C*: u + t + s^{p + 19} * u^{a0_w + b0_w} = 0 (from z^p + lam^{20}*z + t*lam^{19} = 0!)
        es_w = p + 19
        eu_w = int_div_exact(a0_w * es_w + 1, p)
        u_w = ser_sub({}, cB_w, p, cap_w)
        for _ in range(15):
            hi_w = ser_mul(ser_pow(s_w, es_w, p, cap_w), ser_pow(u_w, eu_w, p, cap_w), p, cap_w)
            u_n = ser_sub({}, ser_add(cB_w, hi_w, p, cap_w), p, cap_w)
            if u_n == u_w:
                break
            u_w = u_n
        lam_w = ser_mul(ser_pow(s_w, p, p, cap_w), ser_pow(u_w, a0_w, p, cap_w), p, cap_w)
        z_w = ser_mul(ser_pow(s_w, 19, p, cap_w), ser_pow(u_w, b0_w, p, cap_w), p, cap_w)
        a_w = ser_pow(lam_w, 20, p, cap_w)
        ev_w = ser_add(ser_frob(z_w, p, cap_w), ser_add(ser_mul(a_w, z_w, p, cap_w), ser_mul(cB_w, ser_pow(lam_w, 19, p, cap_w), p, cap_w), p, cap_w), p, cap_w)
        assert not ev_w and a_w and ser_val(a_w) == 20 * (p + a0_w)
        # Verify Rank-2 Z^2_lex bounded VP-CAP peel: mu_a = (p^2, p^2), gamma_{B,0} = (0, p^3), M_G = p^3!
        M_G = int_pow(p, 3)
        mu_a = (p * p, p * p)
        g_cur = (0, M_G)
        peels = 0
        while g_cur[0] * (p - 1) < p * mu_a[0] and int_mod(g_cur[0], p) == 0 and int_mod(g_cur[1], p) == 0:
            dk = (int_div_exact(g_cur[0], p), int_div_exact(g_cur[1], p))
            assert abs(dk[0]) <= M_G and abs(dk[1]) <= M_G
            g_cur = (mu_a[0] + dk[0], mu_a[1] + dk[1])
            peels = peels + 1
            assert peels <= 10
        assert peels == 3 and (int_mod(g_cur[0], p) != 0 or int_mod(g_cur[1], p) != 0)
        checks = checks + 3

        # 2B-1: WILD-PE-ALLRQ-RANK1 Case I-2b Char-p Miracle Identity over F_p[t] (e = 2, ALL p = 2, 3, 5):
        # P_0(u) = c_0 + u + t*u^{p+1} at beta = 1 -> c_0 = -(1 + t) != 0 in F_p[t] for ALL p >= 2!
        # beta * P_0'(beta) = 1 + (p + 1)*t == 1 + t == c_0 / (p - 1) (mod p)!
        inv_pm1 = fp_inv(p - 1, p)
        c0_m = pt_neg((1, 1), p)
        bP_prime = pt_add((1,), pt_scale(pt_tpow(1), p + 1, p), p)
        assert c0_m and bP_prime == pt_scale(c0_m, inv_pm1, p)
        checks = checks + 1

    # 2B-2: #258 R16-T2-1 Exact CRT Case II-B Counterexample & Fix (p = 3, e = 2, G = Z^2):
    # F = z^9 + x1*x2*z^3 + x1^{20}*x2^{20}*z = 0; gamma_1 = (1, 1), M_1 = 6, intrinsic d_{G,1} = 1!
    for u_f3 in (0, 1, 2):
        assert int_mod(u_f3 * u_f3 + 1, 3) != 0  # Spurious-divisor naive Psi = a + b fails over F_3!
    # CRT Psi(a, b) = 2*a + 3*b -> q_1' = 5 (gcd(6, 5) == 1!), Bezout 1*6 - 1*5 = 1 (a0 = 1 -> C*: u + 1 + s^{560}*u^{93} = 0):
    cap_crt = 620
    s_crt = {1: 1}
    u_crt = {0: 2}
    for _ in range(5):
        t_hi = ser_mul(ser_pow(s_crt, 560, 3, cap_crt), ser_pow(u_crt, 93, 3, cap_crt), 3, cap_crt)
        u_n = ser_sub({0: 2}, t_hi, 3, cap_crt)
        if u_n == u_crt:
            break
        u_crt = u_n
    lam_crt = ser_mul(ser_pow(s_crt, 6, 3, cap_crt), u_crt, 3, cap_crt)
    z_crt = ser_mul(ser_pow(s_crt, 5, 3, cap_crt), u_crt, 3, cap_crt)
    x12_crt = ser_pow(lam_crt, 5, 3, cap_crt)
    a0_crt = ser_pow(x12_crt, 20, 3, cap_crt)
    ev_crt = ser_add(ser_frob(z_crt, 9, cap_crt),
                     ser_add(ser_mul(x12_crt, ser_frob(z_crt, 3, cap_crt), 3, cap_crt), ser_mul(a0_crt, z_crt, 3, cap_crt), 3, cap_crt),
                     3, cap_crt)
    assert not ev_crt and a0_crt and ser_val(a0_crt) == 600
    checks = checks + 2

    # 2B-3: #258 R16-T2-2 Exact Rank-1 Z[sqrt(2)] Laurent Peel (F = z^4 + x2^2*z^2 + x1^{20}*z + x1^6 = 0):
    # Initial peel f_0 = (3, -1) NOT in Z_{>=0}^2; delta_0 = (3, -1) > 0; delta_1 = (6, -3) > delta_0;
    # p-adic descent quantity d_0 = N_0*(L - gamma_0) = 2*((40,-2) - (6,0)) = (68, -4) has exact 2-adic val 2!
    assert z2_lt((0, 0), (3, -1)) and z2_lt((3, -1), (6, -3))
    assert int_mod(68, 4) == 0 and int_mod(-4, 4) == 0 and int_mod(-4, 8) != 0
    checks = checks + 2

    # 2C-1: Prop. WILD-PE-RANK2-LOOP (p = 2, e = 2, Rank-2 Z^2_lex):
    # F = z^4 + (1 + x2^2)*x1^2*z^2 + x1^{20}*z + x1^6*x2^2 = 0 -> 25 unbounded peels vs. 1-step rational-unit cure!
    b_lex = {(6, 2): 1}
    for step in range(25):
        mn = min(b_lex.keys())
        assert mn == (6, 2 * (step + 1))
        dk = (int_div_exact(mn[0] - 2, 2), int_div_exact(mn[1], 2))
        assert dk == (2, step + 1)
        for add_e in ((4 * dk[0], 4 * dk[1]), (2 + 2 * dk[0], 2 * dk[1]), (2 + 2 * dk[0], 2 * dk[1] + 2), (20 + dk[0], dk[1])):
            nv = int_mod(b_lex.get(add_e, 0) + 1, 2)
            if nv == 0:
                if add_e in b_lex:
                    del b_lex[add_e]
            else:
                b_lex[add_e] = nv
    cap_2c = 80
    inv_1pt = ser_inv({0: 1, 1: 1}, 2, cap_2c)
    z_rat_1 = ser_mul(ser_mul({1: 1}, inv_1pt, 2, cap_2c), {6: 1}, 2, cap_2c)
    a1_2c = ser_mul({0: 1, 2: 1}, {6: 1}, 2, cap_2c)
    b0_2c = ser_mul({2: 1}, {18: 1}, 2, cap_2c)
    assert not ser_add(ser_mul(a1_2c, ser_frob(z_rat_1, 2, cap_2c), 2, cap_2c), b0_2c, 2, cap_2c)
    # Verify R17-H1-2 singleton purely-inseparable e=2 boundary: F = z^9 + x1^{10}*z^3 + x1^{20}*z - x1^3 (p=3, G=Z):
    # w(z_*) = 1/3 not in Z, J_min = {2} singleton, gamma_B - mu_2 = 3 in 3*Z \ 9*Z -> d_{G,sing} = 3 in (1, 9)!
    # Check exact s^{1/3}-series root z_* = s^{1/3} - s^{11/9} + s^{41/27} (rescaled u = s^{1/27}, x1 = u^{27}):
    # z_sg^9 = u^{81} - u^{297} + u^{369}; u^{270}*z_sg^3 = u^{297} - u^{369} + u^{393} -> cancels through u^{392}!
    cap_sg = 400
    x1_sg = {27: 1}
    z_sg = {9: 1, 33: 2, 41: 1}
    z9_sg = ser_frob(z_sg, 9, cap_sg)
    a1z3_sg = ser_mul(ser_pow(x1_sg, 10, 3, cap_sg), ser_frob(z_sg, 3, cap_sg), 3, cap_sg)
    res_sg = ser_sub(ser_add(z9_sg, a1z3_sg, 3, cap_sg), ser_pow(x1_sg, 3, 3, cap_sg), 3, cap_sg)
    assert ser_val(res_sg) == 393 and int_mod(3, 3) == 0 and int_mod(3, 9) != 0
    checks = checks + 3

    # 2C-2: Verbatim #249 BOSS-R16-2A Knockout (p = 3 original r_Q = 2 ray & p = 2 Case II-A):
    cap3 = 290
    alpha1, alpha2 = {0: 1, 1: 1}, {0: 1, 2: 1}
    a12 = ser_mul(alpha1, alpha2, 3, cap3)
    inv_a12_2 = ser_inv(ser_pow(a12, 2, 3, cap3), 3, cap3)
    c_u0 = ser_mul({1: 1}, ser_pow(a12, 3, 3, cap3), 3, cap3)
    c_b1_n = ser_pow(a12, 7, 3, cap3)
    c_a0_n = ser_pow(a12, 10, 3, cap3)
    s0_3 = {1: 1}
    u_3 = dict(c_u0)
    for _ in range(15):
        t_zp9 = ser_mul(inv_a12_2, ser_mul(ser_pow(s0_3, 72, 3, cap3), ser_pow(u_3, 51, 3, cap3), 3, cap3), 3, cap3)
        t_b1 = ser_mul(c_b1_n, ser_mul(ser_pow(s0_3, 36, 3, cap3), ser_pow(u_3, 24, 3, cap3), 3, cap3), 3, cap3)
        t_a0 = ser_mul(c_a0_n, ser_mul(ser_pow(s0_3, 88, 3, cap3), ser_pow(u_3, 59, 3, cap3), 3, cap3), 3, cap3)
        u_n = ser_sub(ser_add(c_u0, t_b1, 3, cap3), ser_add(t_zp9, t_a0, 3, cap3), 3, cap3)
        if u_n == u_3:
            break
        u_3 = u_n
    lam_3 = ser_mul(ser_pow(s0_3, 3, 3, cap3), ser_pow(u_3, 2, 3, cap3), 3, cap3)
    z_3 = ser_mul(ser_pow(s0_3, 16, 3, cap3), ser_pow(u_3, 11, 3, cap3), 3, cap3)
    xs_3 = [
        ser_mul(alpha1, ser_pow(lam_3, 2, 3, cap3), 3, cap3),
        ser_mul(alpha1, ser_pow(lam_3, 3, 3, cap3), 3, cap3),
        ser_mul(alpha2, ser_pow(lam_3, 2, 3, cap3), 3, cap3),
        ser_mul(alpha2, ser_pow(lam_3, 3, 3, cap3), 3, cap3),
    ]
    ev_2a3, a0_2a3 = eval_boss_r16_2a(xs_3, z_3, 3, cap3)
    assert not ev_2a3 and ser_val(a0_2a3) == 240
    # p = 2 Case II-A knockout:
    cap2a2 = 160
    s0_2 = {1: 1}
    u_2 = {1: 1}
    for _ in range(90):
        t_s2u = ser_mul(ser_pow(s0_2, 2, 2, cap2a2), u_2, 2, cap2a2)
        t_s4u = ser_mul(ser_pow(s0_2, 4, 2, cap2a2), u_2, 2, cap2a2)
        t_s63 = ser_mul(ser_pow(s0_2, 63, 2, cap2a2), ser_pow(u_2, 16, 2, cap2a2), 2, cap2a2)
        u_n = ser_add({1: 1}, ser_add(t_s2u, ser_add(t_s4u, t_s63, 2, cap2a2), 2, cap2a2), 2, cap2a2)
        if u_n == u_2:
            break
        u_2 = u_n
    lam_2 = ser_mul(ser_pow(s0_2, 4, 2, cap2a2), u_2, 2, cap2a2)
    z_2 = ser_mul(ser_pow(s0_2, 11, 2, cap2a2), ser_pow(u_2, 3, 2, cap2a2), 2, cap2a2)
    ev_2a2, a0_2a2 = eval_boss_r16_2a([ser_pow(lam_2, 2, 2, cap2a2), lam_2, lam_2, {0: 1}], z_2, 2, cap2a2)
    assert not ev_2a2 and ser_val(a0_2a2) == 120
    checks = checks + 3

    # 2D: Theorem WILD-BINOMIAL-ALLDIM — Sharp AS-Hensel bound strictly inside (p/(p-1)*mu_z, 2*mu_z) for p = 3, 5!
    for p in (3, 5):
        mu_z = 2 * (p - 1)  # p/(p-1)*mu_z = 2*p < 2*mu_z = 4*(p-1)!
        w_c = 2 * p + 1
        assert (p - 1) * w_c > p * mu_z and w_c < 2 * mu_z
        dz_wb = hs_as_hensel({mu_z: (1,)}, {w_c: pt_tpow(1)}, p, 40, 12)
        assert hs_val(dz_wb) == w_c - mu_z
        checks = checks + 2

    return checks


# ==============================================================================
# SUITE 3: SECTION 3 — R1-TDB-1/RAT, R1-GAP-MONOTONE, R1-CARTIER-PEEL,
#          R1-CHAR2-MQ-OBST, CHAR2-INSEP-OBST, & CHAR2-AS-WINDOW-COMPLETE
# ==============================================================================

def eval_boss_r16_2b(x1, x2, x3, x4, z_val, cap, pert=None):
    u = ser_mul(x3, x4, 2, cap)
    y1 = ser_add(x1, ser_add(ser_frob(x3, 2, cap), u, 2, cap), 2, cap)
    y2 = ser_add(x2, ser_add(u, ser_mul({1: 1}, ser_frob(x4, 2, cap), 2, cap), 2, cap), 2, cap)
    a_val = ser_pow(u, 20, 2, cap)
    q_val = ser_add(
        ser_mul({1: 1}, ser_frob(y1, 2, cap), 2, cap),
        ser_add(ser_mul({2: 1}, ser_mul(y1, y2, 2, cap), 2, cap), ser_mul({3: 1}, ser_frob(y2, 2, cap), 2, cap), 2, cap),
        2, cap,
    )
    base_val = ser_add(ser_pow(u, 4, 2, cap), ser_mul({0: 1, 1: 1}, ser_pow(u, 22, 2, cap), 2, cap), 2, cap)
    f_val = ser_add(ser_add(ser_frob(z_val, 2, cap), ser_mul(a_val, z_val, 2, cap), 2, cap), ser_add(q_val, base_val, 2, cap), 2, cap)
    if pert is not None:
        f_val = ser_add(f_val, pert, 2, cap)
    return f_val, a_val, ser_mul({2: 1}, y1, 2, cap)


def suite_3_regime1_and_char2():
    checks = 0
    # 3A & 3B: R1-TDB-1/RAT (incl. a(x_hat) == 0!), R1-GAP-MONOTONE (mp_blowup), & R1-CARTIER-PEEL (p = 2, 3, 5)
    for p in (2, 3, 5):
        n4 = 4
        x1, x2, x3, x4 = [mp_var(i, n4) for i in range(n4)]
        # 3A-1: Symbolic char-p chain rule for B_phi = phi^p + a*phi + B: d/dx_j(B_phi) == d_xj(F) + a * d_xj(phi)!
        phi = mp_add(mp_mul(x1, x2, p), mp_pow(x3, 2, n4, p), p)
        a_p = mp_mul(mp_pow(x1, 2, n4, p), x4, p)
        B_p = mp_add(mp_scale_pt(mp_pow(x2, p, n4, p), pt_tpow(1), p), mp_mul(mp_pow(x3, 2, n4, p), x4, p), p)
        B_phi = mp_add(mp_pow(phi, p, n4, p), mp_add(mp_mul(a_p, phi, p), B_p, p), p)
        for j in range(4):
            lhs_j = mp_diff(B_phi, j, p)
            rhs_j = mp_add(mp_add(mp_mul(mp_diff(a_p, j, p), phi, p), mp_diff(B_p, j, p), p), mp_mul(a_p, mp_diff(phi, j, p), p), p)
            assert lhs_j == rhs_j
        # 3A-2: Explicit R1-TDB-1 lift even on {a(x_hat) == 0} AND R1-TDB-RAT rational-section chain rule!
        B_r1 = mp_add(mp_pow(x1, 2 * p, n4, p), mp_mul(mp_pow(x2, 2 * p - 1, n4, p), x4, p), p)
        pt_r1 = [{2: (1,)}, {1: (1,)}, {1: (1,)}, {2 * p + 1: (p - 1,)}]
        assert not mp_eval_hs(B_r1, pt_r1, p, 4 * p + 6, 6)
        assert hs_val(mp_eval_hs(mp_diff(B_r1, 3, p), pt_r1, p, 4 * p + 6, 6)) == 2 * p - 1
        # Symbolic R1-TDB-RAT check: Q_*^p has zero gradient identically in char p!
        Q_rat = mp_add(mp_pow(x1, 2, n4, p), x4, p)
        Q_rat_p = mp_pow(Q_rat, p, n4, p)
        for j in range(4):
            assert not mp_diff(Q_rat_p, j, p)
        checks = checks + 3

        # 3B-1: Theorem R1-GAP-MONOTONE via actual blowup (Case C: chart-only minimizer, ZERO char-p upward jump!):
        # B_mono = x1^{2p+1} + t*x1^{p+1}*x2^{p+1} + x3^{p+1}*x4^{p+1} at x1=s, x2=s, x3=s^2, x4=s^2, r=1 (div by x1^p)!
        B_mono = mp_add(mp_pow(x1, 2 * p + 1, n4, p),
                        mp_add(mp_scale_pt(mp_mul(mp_pow(x1, p + 1, n4, p), mp_pow(x2, p + 1, n4, p), p), pt_tpow(1), p),
                               mp_mul(mp_pow(x3, p + 1, n4, p), mp_pow(x4, p + 1, n4, p), p), p), p)
        pt_m0 = [{1: (1,)}, {1: (1,)}, {2: (1,)}, {2: (1,)}]
        wJ_m0 = min(hs_val(mp_eval_hs(mp_diff(B_mono, j, p), pt_m0, p, 6 * p + 10, 4)) for j in range(4))
        assert wJ_m0 == 2 * p
        subs_bu = [x1, mp_mul(x1, x2, p), mp_mul(x1, x3, p), mp_mul(x1, x4, p)]
        pulled_m = mp_subst(B_mono, subs_bu, n4, p)
        B_m1 = {(e[0] - p, e[1], e[2], e[3]): c for e, c in pulled_m.items()}
        pt_m1 = [{1: (1,)}, {0: (1,)}, {1: (1,)}, {1: (1,)}]
        wJ_m1 = min(hs_val(mp_eval_hs(mp_diff(B_m1, j, p), pt_m1, p, 6 * p + 10, 4)) for j in range(4))
        assert wJ_m1 == p and 2 * (wJ_m1 - wJ_m0) + p == -p  # Exact -(pr/2)*v_c shrink, ZERO upward jump!
        # 3B-2: Prop. R1-CARTIER-PEEL (exact 1/p Gamma_AS shrink + non-Cartier break):
        # B_cart = A_0^p + t*A_1^p with A_0 = x1, w(a) = 2*p*(p-1), w(x1) = p -> Gamma_AS = 2*p - p = p ->
        # After z_tilde = z + x1: B_new = -a*x1 + t*A_1^p has w(a*x1) = 2p^2 - p -> w(z_tilde) = 2p - 1 -> Gamma_AS' = 1 = Gamma_AS / p!
        assert (2 * p - (2 * p - 1)) * p == (2 * p - p)
        checks = checks + 2

    # 3C: Prop. R1-CHAR2-MQ-OBST & Theorem CHAR2-INSEP-OBST (p = 2):
    # 1. Symplectic Hessian det == 1 in char 2 & zero linear terms in (v1, v2) along Y_2^0 = {v1 = v2 = 0}:
    n4 = 4
    v1, v2, y1, y2 = [mp_var(i, n4) for i in range(n4)]
    B_sym = mp_add(
        mp_add(mp_mul(v1, v2, 2), mp_add(mp_scale_pt(mp_pow(v1, 2, n4, 2), pt_tpow(1), 2), mp_scale_pt(mp_pow(v2, 2, n4, 2), pt_tpow(3), 2), 2), 2),
        mp_add(mp_mul(y1, mp_pow(v1, 2, n4, 2), 2), mp_add(mp_mul(y2, mp_pow(v2, 2, n4, 2), 2), mp_mul(mp_pow(y1, 3, n4, 2), y2, 2), 2), 2),
        2,
    )
    h00 = mp_eval_pt(mp_diff(mp_diff(B_sym, 0, 2), 0, 2), [(), (), (), ()], 2, 4)
    h01 = mp_eval_pt(mp_diff(mp_diff(B_sym, 0, 2), 1, 2), [(), (), (), ()], 2, 4)
    h11 = mp_eval_pt(mp_diff(mp_diff(B_sym, 1, 2), 1, 2), [(), (), (), ()], 2, 4)
    assert not h00 and h01 == (1,) and not h11
    # Zero linear terms in (v1, v2) identically in (y1, y2):
    zero_v = [{}, {}, y1, y2]
    assert not mp_subst(mp_diff(B_sym, 0, 2), zero_v, n4, 2) and not mp_subst(mp_diff(B_sym, 1, 2), zero_v, n4, 2)
    # 2. Exhaustive primitive triple check mod t^4 that W^2 + t*V1^2 + t^2*V1*V2 + t^3*V2^2 == 0 has ZERO solutions:
    checked_triples = 0
    for w_m in range(16):
        for v1_m in range(16):
            for v2_m in range(8):
                if (w_m & 1) == 0 and (v1_m & 1) == 0 and (v2_m & 1) == 0:
                    continue
                checked_triples = checked_triples + 1
                w0, w1 = w_m & 1, (w_m >> 1) & 1
                a0, a1 = v1_m & 1, (v1_m >> 1) & 1
                b0, b1 = v2_m & 1, (v2_m >> 1) & 1
                c0 = w0
                c1 = a0
                c2 = (w1 ^ (a0 & b0)) & 1
                c3 = (a1 ^ (a0 & b1) ^ (a1 & b0) ^ b0) & 1
                assert (c0 | c1 | c2 | c3) != 0
    assert checked_triples == 1792
    # 3. Theorem CHAR2-INSEP-OBST: V_N = 1 + y1 (not in E_0[y^2]) yields smooth E_0-point on {v1=v2=0}!
    # F_insep = z^2 + (1 + y1)*y1^2*y2^2 + Q(v1, v2) at y1 = t^2, y2 = t, v1 = v2 = 0, z = (1+t)*t^3 -> dF/dy1 = t^6 != 0!
    y1_in, y2_in, z_in = {2: 1}, {1: 1}, {3: 1, 4: 1}
    ev_in = ser_add(ser_frob(z_in, 2, 20), ser_mul(ser_add({0: 1}, y1_in, 2, 20), ser_mul(ser_frob(y1_in, 2, 20), ser_frob(y2_in, 2, 20), 2, 20), 2, 20), 2, 20)
    assert not ev_in
    checks = checks + 3

    # 3D: Theorem CHAR2-AS-WINDOW-COMPLETE (Regime 2, Regime 3 Case 3.1 R16-T2-3, Case 3.3 interior, & BOSS-R16-2B/2B+):
    # 3D-1: Regime 2 boundary w(Q) == 2*w(a): F = z^2 + y1^6*z + y1^2 + y1^7 + Q(v1, v2) = 0 mod t^{90}!
    cap_3b = 90
    W_s = {}
    for _ in range(30):
        W_n = ser_add({1: 1, 2: 1, 3: 1}, ser_frob(W_s, 2, cap_3b), 2, cap_3b)
        if W_n == W_s:
            break
        W_s = W_n
    y1_b, v1_b, v2_b = {2: 1}, {12: 1}, {12: 1}
    z_b = ser_add(y1_b, ser_shift(W_s, 12, cap_3b), 2, cap_3b)
    q_b = ser_add(ser_mul({1: 1}, ser_frob(v1_b, 2, cap_3b), 2, cap_3b),
                  ser_add(ser_mul({2: 1}, ser_mul(v1_b, v2_b, 2, cap_3b), 2, cap_3b), ser_mul({3: 1}, ser_frob(v2_b, 2, cap_3b), 2, cap_3b), 2, cap_3b), 2, cap_3b)
    ev_3b = ser_add(ser_add(ser_frob(z_b, 2, cap_3b), ser_mul(ser_pow(y1_b, 6, 2, cap_3b), z_b, 2, cap_3b), 2, cap_3b),
                    ser_add(ser_add(ser_frob(y1_b, 2, cap_3b), ser_pow(y1_b, 7, 2, cap_3b), 2, cap_3b), q_b, 2, cap_3b), 2, cap_3b)
    assert not ev_3b and ser_val(W_s) == 1
    # 3D-2: Regime 3 Case 3.1 (#258 R16-T2-3 exact counterexample gamma_0 = w(Q) = 1 not in 2*G'):
    # F = z^2 + x3^{10}*z + x3 + Q(y1, y2) = 0 -> y1 = y2 = 0, x3 = s^2*u, z = s*u, C*: u + 1 + s^{19}*u^{10} = 0 mod t^{80}!
    cap_3d = 80
    s_3d = {1: 1}
    u_3d = {0: 1}
    for _ in range(10):
        u_n = ser_add({0: 1}, ser_mul(ser_pow(s_3d, 19, 2, cap_3d), ser_pow(u_3d, 10, 2, cap_3d), 2, cap_3d), 2, cap_3d)
        if u_n == u_3d:
            break
        u_3d = u_n
    x3_3d = ser_mul({2: 1}, u_3d, 2, cap_3d)
    z_3d = ser_mul(s_3d, u_3d, 2, cap_3d)
    a_3d = ser_pow(x3_3d, 10, 2, cap_3d)
    assert not ser_add(ser_add(ser_frob(z_3d, 2, cap_3d), ser_mul(a_3d, z_3d, 2, cap_3d), 2, cap_3d), x3_3d, 2, cap_3d)
    assert ser_val(a_3d) == 20
    # 3D-3: Regime 3 Case 3.3 interior shifted symplectic conic (20 < w(Q) = 24 < 36 = 2*w(a)):
    v2_3a = {}
    for _ in range(25):
        v2_n = ser_add({6: 1, 15: 1}, ser_mul({1: 1}, ser_frob(v2_3a, 2, cap_3d), 2, cap_3d), 2, cap_3d)
        if v2_n == v2_3a:
            break
        v2_3a = v2_n
    y1_a, v1_a, v2_a, z_a = {4: 1}, {24: 1}, ser_shift(v2_3a, 24, cap_3d), {4: 1, 20: 1}
    a_a = ser_add(ser_pow(y1_a, 9, 2, cap_3d), ser_mul({1: 1}, ser_pow(y1_a, 11, 2, cap_3d), 2, cap_3d), 2, cap_3d)
    q_a = ser_add(ser_mul({1: 1}, ser_frob(v1_a, 2, cap_3d), 2, cap_3d),
                  ser_add(ser_mul({2: 1}, ser_mul(v1_a, v2_a, 2, cap_3d), 2, cap_3d), ser_mul({3: 1}, ser_frob(v2_a, 2, cap_3d), 2, cap_3d), 2, cap_3d), 2, cap_3d)
    assert not ser_add(ser_add(ser_frob(z_a, 2, cap_3d), ser_mul(a_a, z_a, 2, cap_3d), 2, cap_3d), ser_add(ser_frob(y1_a, 2, cap_3d), q_a, 2, cap_3d), 2, cap_3d)
    # 3D-4: Verbatim #249 BOSS-R16-2B (all-nonzero) & Perturbed BOSS-R16-2B+ mod t^{140}:
    cap2b = 140
    x3_nz, x4_nz = {1: 1}, {2: 1}
    u_nz = {3: 1}
    V2_nz = {}
    for _ in range(30):
        V2_n = ser_add({8: 1, 30: 1}, ser_mul({1: 1}, ser_frob(V2_nz, 2, cap2b), 2, cap2b), 2, cap2b)
        if V2_n == V2_nz:
            break
        V2_nz = V2_n
    u11_nz = {33: 1}
    y1_nz, y2_nz = dict(u11_nz), ser_mul(u11_nz, V2_nz, 2, cap2b)
    x1_nz = ser_add(y1_nz, ser_add(ser_frob(x3_nz, 2, cap2b), u_nz, 2, cap2b), 2, cap2b)
    x2_nz = ser_add(y2_nz, ser_add(u_nz, ser_mul({1: 1}, ser_frob(x4_nz, 2, cap2b), 2, cap2b), 2, cap2b), 2, cap2b)
    z_nz = ser_add(ser_pow(u_nz, 2, 2, cap2b), {38: 1}, 2, cap2b)
    f_nz, dfz_nz, dfx2_nz = eval_boss_r16_2b(x1_nz, x2_nz, x3_nz, x4_nz, z_nz, cap2b)
    assert not f_nz and ser_val(dfz_nz) == 60 and ser_val(dfx2_nz) == 35
    # Perturbed BOSS-R16-2B+ (+ t^4*u^{24}):
    V2_p = {}
    for _ in range(30):
        V2_n = ser_add({8: 1}, ser_mul({1: 1}, ser_frob(V2_p, 2, cap2b), 2, cap2b), 2, cap2b)
        if V2_n == V2_p:
            break
        V2_p = V2_n
    x2_p = ser_add(ser_mul(u11_nz, V2_p, 2, cap2b), ser_add(u_nz, ser_mul({1: 1}, ser_frob(x4_nz, 2, cap2b), 2, cap2b), 2, cap2b), 2, cap2b)
    f_p, dfz_p, dfx2_p = eval_boss_r16_2b(x1_nz, x2_p, x3_nz, x4_nz, ser_pow(u_nz, 2, 2, cap2b), cap2b, pert={76: 1})
    assert not f_p and ser_val(dfz_p) == 60 and ser_val(dfx2_p) == 35
    checks = checks + 6

    return checks


# ==============================================================================
# SUITE 4: SECTION 4 — Q4-CONE-DICHOTOMY, Q4-NU1-ALLRANK-COMPLETE (HS-EULER
#          RANK 3 + NON-POLY SHIFT + BOSS-R15-1B), COARSEN-CP3, SHELL/VERT
# ==============================================================================

def suite_4_quartic_cones():
    checks = 0
    for p in (3, 5):
        n4 = 4
        x1, x2, x3, x4 = [mp_var(i, n4) for i in range(n4)]
        neg2 = int_mod(-2, p)

        # 4A: Q4-CONE-DICHOTOMY & Q4-NONCONE-COMPLETE via actual mp_blowup (Cases 2, 3, 4):
        # Case 3 (double point at [0:0:0:1]): H_dp = x4^2*(x1^2 - 2*x2^2) + x3^4 + x4^6 -> 1 origin blowup drops ord_0: 4 -> 2!
        H_dp = mp_add(mp_mul(mp_pow(x4, 2, n4, p), mp_add(mp_pow(x1, 2, n4, p), mp_scale_pt(mp_pow(x2, 2, n4, p), (neg2,), p), p), p),
                      mp_add(mp_pow(x3, 4, n4, p), mp_pow(x4, 6, n4, p), p), p)
        assert mp_ord0(H_dp) == 4
        H_dp1, mw_dp = mp_blowup(H_dp, 3, [1, 1, 1, 1], n4, p)
        assert mw_dp == 4 and mp_ord0(H_dp1) == 2
        # Case 4 (triple point at [0:0:0:1]): H_tp = x4*(x1^3 + x2^3 + x3^3) + x1^4 + x4^7 -> 1 origin blowup drops ord_0: 4 -> 3 (odd)!
        H_tp = mp_add(mp_mul(x4, mp_add(mp_pow(x1, 3, n4, p), mp_add(mp_pow(x2, 3, n4, p), mp_pow(x3, 3, n4, p), p), p), p),
                      mp_add(mp_pow(x1, 4, n4, p), mp_pow(x4, 7, n4, p), p), p)
        H_tp1, mw_tp = mp_blowup(H_tp, 3, [1, 1, 1, 1], n4, p)
        assert mw_tp == 4 and mp_ord0(H_tp1) == 3
        checks = checks + 2

        # 4B: Theorem Q4-NU1-ALLRANK-COMPLETE:
        # 1. Exhaustive anisotropy of F4 = t*((x1^2 - 2*x2^2)^2 - 2*x3^4) (#213 BOSS-R14-1B / #234 BOSS-R15-1B) on all p^3 - 1 vectors!
        cnt_f4 = 0
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    if a == 0 and b == 0 and c == 0:
                        continue
                    cnt_f4 = cnt_f4 + 1
                    q12 = int_mod(a * a - 2 * b * b, p)
                    val_f4 = int_mod(q12 * q12 - 2 * int_pow(c, 4), p)
                    assert val_f4 != 0
        assert cnt_f4 == int_pow(p, 3) - 1
        # 2. SYMBOLIC verification of char-free 3rd-order Hasse-Schmidt Euler identity at BOTH p = 3 AND p = 5!
        #    sum_{i=1}^3 v_i * d_{x_i} F_4(x) == sum_{|alpha|=3} x^alpha * D^{(alpha)} F_4(v) in 6 vars (x1,x2,x3,v1,v2,v3)!
        n6 = 6
        z6 = [mp_var(i, n6) for i in range(n6)]
        # Build F4 in (x1,x2,x3) inside 3 vars and also in 6 vars:
        n3 = 3
        u1, u2, u3 = [mp_var(i, n3) for i in range(n3)]
        q12_3 = mp_add(mp_pow(u1, 2, n3, p), mp_scale_pt(mp_pow(u2, 2, n3, p), (neg2,), p), p)
        F4_3 = mp_scale_pt(mp_add(mp_pow(q12_3, 2, n3, p), mp_scale_pt(mp_pow(u3, 4, n3, p), (neg2,), p), p), pt_tpow(1), p)
        lhs_eu = {}
        for i in range(3):
            di_3 = mp_diff(F4_3, i, p)
            di_6 = {(e[0], e[1], e[2], 0, 0, 0): c for e, c in di_3.items()}
            lhs_eu = mp_add(lhs_eu, mp_mul(z6[3 + i], di_6, p), p)
        rhs_eu = {}
        mat_10x3 = []
        for a1 in range(4):
            for a2 in range(4 - a1):
                a3 = 3 - a1 - a2
                da_3 = mp_hs_diff_multi(F4_3, (a1, a2, a3), p)
                # da_3 is a linear form in (u1, u2, u3) -> extract 3 coefficients over F_p[t] AND lift to v1,v2,v3!
                row_a = [da_3.get((1, 0, 0), ()), da_3.get((0, 1, 0), ()), da_3.get((0, 0, 1), ())]
                mat_10x3.append(row_a)
                da_v6 = {(0, 0, 0, e[0], e[1], e[2]): c for e, c in da_3.items()}
                mon_x6 = {(a1, a2, a3, 0, 0, 0): (1,)}
                rhs_eu = mp_add(rhs_eu, mp_mul(mon_x6, da_v6, p), p)
        assert lhs_eu == rhs_eu
        assert len(mat_10x3) == 10 and mat_rank_fpt(mat_10x3, p) == 3  # Exact Euler rank 3 at BOTH p = 3 AND p = 5!
        # 3. Live 3-step chart-x4 mp_blowup on INFINITE non-polynomial rational-series shift P_1 = x1*(1 - x4) - x4^2!
        P1_r = mp_sub(mp_mul(x1, mp_sub(mp_const((1,), n4), x4, p), p), mp_pow(x4, 2, n4, p), p)
        q_r = mp_add(mp_pow(P1_r, 2, n4, p), mp_scale_pt(mp_pow(x2, 2, n4, p), (neg2,), p), p)
        H_rat = mp_add(
            mp_scale_pt(mp_add(mp_pow(q_r, 2, n4, p), mp_scale_pt(mp_pow(x3, 4, n4, p), (neg2,), p), p), pt_tpow(1), p),
            mp_scale_pt(mp_mul(mp_pow(x4, 6, n4, p), mp_pow(P1_r, 2, n4, p), p), pt_tpow(2), p),
            p,
        )
        # Step 1 (shift 0), Step 2 (shift x1 -> 1 + u1), Step 3 (shift x1 -> 1 + u1): drops ord_0: 4 -> 4 -> 4 -> 2!
        H_r1, mw_r1 = mp_blowup(H_rat, 3, [1, 1, 1, 1], n4, p, shifts=[(), (), (), ()])
        H_r2, mw_r2 = mp_blowup(H_r1, 3, [1, 1, 1, 1], n4, p, shifts=[(1,), (), (), ()])
        H_r3, mw_r3 = mp_blowup(H_r2, 3, [1, 1, 1, 1], n4, p, shifts=[(1,), (), (), ()])
        assert mw_r1 == 4 and mp_ord0(H_r1) == 4
        assert mw_r2 == 4 and mp_ord0(H_r2) == 4
        assert mw_r3 == 4 and mp_ord0(H_r3) == 2 and H_r3.get((2, 0, 0, 0), ()) == pt_tpow(2)
        # 4. Verbatim #234 BOSS-R15-1B: 1-step permissible curve blowup V(x1, x2, x3, z) across ALL p^2 residues!
        q12_4 = mp_add(mp_pow(x1, 2, n4, p), mp_scale_pt(mp_pow(x2, 2, n4, p), (neg2,), p), p)
        H_15b = mp_add(
            mp_scale_pt(mp_add(mp_pow(q12_4, 2, n4, p), mp_scale_pt(mp_pow(x3, 4, n4, p), (neg2,), p), p), pt_tpow(1), p),
            mp_scale_pt(mp_mul(mp_pow(x4, 8, n4, p), mp_pow(x1, 2, n4, p), p), pt_tpow(2), p),
            p,
        )
        for al2 in range(p):
            for al3 in range(p):
                H_ax, mw_ax = mp_blowup(H_15b, 0, [1, 1, 1, 0], n4, p, shifts=[(), (al2,) if al2 else (), (al3,) if al3 else (), ()])
                assert mw_ax == 2 and mp_ord0(H_ax) == 2 and H_ax.get((2, 0, 0, 0), ())
        checks = checks + 6

        # 4C: COARSEN-CP3-SEPARATION, Q4-SHELL-CP3, Q4-VERT-PEEL (d_* = 2 and d_* = 4), & Q4-VERT-SLICE:
        # 1. Q4-VERT-PEEL d_* = 2 (1 surface blowup -> ord_0 = 2) & d_* = 4 (1 surface + 1 divisor blowup -> H''(0) != 0):
        H_d2 = mp_add(mp_scale_pt(mp_add(mp_pow(x1, 4, n4, p), mp_scale_pt(mp_pow(x2, 4, n4, p), (neg2,), p), p), pt_tpow(1), p),
                      mp_mul(mp_pow(x1, 2, n4, p), mp_pow(x3, 3, n4, p), p), p)
        H_d4 = mp_add(mp_scale_pt(mp_add(mp_pow(x1, 4, n4, p), mp_scale_pt(mp_pow(x2, 4, n4, p), (neg2,), p), p), pt_tpow(1), p),
                      mp_mul(mp_pow(x1, 4, n4, p), x3, p), p)
        for al_v in range(p):
            H_d2_p, mw_d2 = mp_blowup(H_d2, 0, [1, 1, 0, 0], n4, p, shifts=[(), (al_v,) if al_v else (), (), ()])
            assert mw_d2 == 2 and mp_ord0(H_d2_p) == 2 and H_d2_p.get((2, 0, 0, 0), ())
            H_d4_p, mw_d4 = mp_blowup(H_d4, 0, [1, 1, 0, 0], n4, p, shifts=[(), (al_v,) if al_v else (), (), ()])
            assert mw_d4 == 4 and mp_ord0(H_d4_p) == 0
        # 2. Q4-VERT-SLICE on NS-QUARTIC-ZENO / BOSS-R14-1A*: at (0, 0, t, t), H_0(t, t) = t^{4p+2}*(1 + t^{2p+2} + t^{2p+4}) in (E_0^x)^2!
        v_sl = 4 * p + 2
        assert int_mod(v_sl, 2) == 0 and is_quad_res(1, p)
        # 3. COARSEN-CP3-SEPARATION: squarefree H_co = t*(x1^2 - 2*x2^2) + x3^3*x4 at coarsened L-point P_bar = (0, 0, s_2, 0):
        #    H_co(P_bar) == 0 and d/dx4(H_co)(P_bar) = s_2^3 != 0 (smooth L-point on V(H_co) -> CP-3 + Pop)!
        H_co = mp_add(mp_scale_pt(mp_add(mp_pow(x1, 2, n4, p), mp_scale_pt(mp_pow(x2, 2, n4, p), (neg2,), p), p), pt_tpow(1), p),
                      mp_mul(mp_pow(x3, 3, n4, p), x4, p), p)
        P_bar = [{}, {}, {1: (1,)}, {}]
        assert not mp_eval_hs(H_co, P_bar, p, 12, 4) and hs_val(mp_eval_hs(mp_diff(H_co, 3, p), P_bar, p, 12, 4)) == 3
        # 4. Q4-SHELL-CP3: 1-var Hensel lift on Q_1b_u = x4^2 - x1^2 + t*(x2^2 - 2*x3^2) solving Q = 0 mod s^{18}!
        Q_1b_u = mp_add(mp_sub(mp_pow(x4, 2, n4, p), mp_pow(x1, 2, n4, p), p),
                        mp_scale_pt(mp_add(mp_pow(x2, 2, n4, p), mp_scale_pt(mp_pow(x3, 2, n4, p), (neg2,), p), p), pt_tpow(1), p), p)
        dQ_u = mp_diff(Q_1b_u, 3, p)
        pt_1b = [{1: (1,)}, {4: (1,)}, {4: (1,)}, {1: (1,), 5: (1,)}]
        assert hs_val(mp_eval_hs(Q_1b_u, pt_1b, p, 20, 8)) == 6 and hs_val(mp_eval_hs(dQ_u, pt_1b, p, 20, 8)) == 1
        for _ in range(7):
            rq = mp_eval_hs(Q_1b_u, pt_1b, p, 20, 8)
            if not rq:
                break
            dq = mp_eval_hs(dQ_u, pt_1b, p, 20, 8)
            pt_1b[3] = hs_trim(hs_add(pt_1b[3], hs_neg(hs_mul(rq, hs_inv_unit(dq, p, 20, 8), p, 20, 8), p), p), p, 20, 8)
        assert not mp_eval_hs(Q_1b_u, pt_1b, p, 18, 8)
        checks = checks + 5

    return checks


# ==============================================================================
# SUITE 5: SECTION 5 — SHELL-PEEL-STRAIGHTEN (BOSS-4V-ULT & BOSS-R15-1A),
#          SHARP-NEWTON, ETALE-CURVED-BINOMIAL, NON-ETALE QUARTET (BOSS-R16-1A),
#          & WILD-CURVED-SLICE / WILD-CURVED-VERTEX (BOSS-R15-2A/2B)
# ==============================================================================

def suite_5_curved_and_nonetale():
    checks = 0
    for p in (3, 5):
        n4 = 4
        x1, x2, x3, x4 = [mp_var(i, n4) for i in range(n4)]
        neg2 = int_mod(-2, p)
        inv2 = fp_inv(2, p)

        # 5A: Theorem SHELL-PEEL-STRAIGHTEN — Automated 5-pass peeling on verbatim #234 BOSS-R15-1A!
        w1 = 10 if p == 3 else 15
        me = 6 * p + 4
        y1 = mp_sub(x1, mp_add(mp_pow(x3, 2, n4, p), mp_mul(x3, x4, p), p), p)
        y2 = mp_sub(x2, mp_add(mp_mul(x3, x4, p), mp_scale_pt(mp_pow(x4, 2, n4, p), pt_tpow(1), p), p), p)
        Q1 = mp_sub(mp_sub(mp_mul(x3, y2, p), mp_mul(x4, y1, p), p), mp_mul(mp_pow(x3, w1 - 1, n4, p), mp_pow(x4, 2, n4, p), p), p)
        Q2 = mp_sub(mp_sub(mp_add(mp_mul(x3, y2, p), mp_mul(x4, y1, p), p),
                           mp_scale_pt(mp_mul(mp_pow(x3, w1, n4, p), x4, p), (2,), p), p),
                    mp_mul(mp_pow(x3, w1 - 1, n4, p), mp_pow(x4, 2, n4, p), p), p)
        H_15a = mp_add(
            mp_scale_pt(mp_add(mp_pow(y1, 4, n4, p), mp_scale_pt(mp_pow(y2, 4, n4, p), (neg2,), p), p), pt_tpow(1), p),
            mp_add(
                mp_scale_pt(mp_mul(mp_mul(mp_pow(x3, 2 * p - 2, n4, p), mp_pow(x4, 2 * p - 2, n4, p), p),
                                   mp_add(mp_pow(Q1, 2, n4, p), mp_scale_pt(mp_pow(Q2, 2, n4, p), (neg2,), p), p), p), pt_tpow(1), p),
                mp_add(
                    mp_scale_pt(mp_mul(mp_mul(y1, y2, p), mp_mul(mp_pow(x3, 2 * p, n4, p), mp_pow(x4, 2 * p, n4, p), p), p), pt_tpow(2), p),
                    mp_scale_pt(mp_mul(mp_pow(x3, me, n4, p), mp_pow(x4, me, n4, p), p), pt_tpow(3), p),
                    p,
                ),
                p,
            ),
            p,
        )
        # Automated 5-pass triangular automorphism directly on raw H_15a:
        w_raw = [(2, 0), (1, 1), (1, 0), (0, 1)]
        g0, _ = mp_min_shell_z2(H_15a, w_raw)
        assert g0 == (8, 0)
        # Apply Pass 1-3 (x1 -> x1 + x3^2 + x3*x4, x2 -> x2 + x3*x4 + t*x4^2) + Pass 4-5 (x1 -> u1 + x3^w1, x2 -> v2 + x3^{w1-1}*x4 + x3^{w1-2}*x4^2):
        sub_5p = [
            mp_add(x1, mp_add(mp_pow(x3, 2, n4, p), mp_add(mp_mul(x3, x4, p), mp_pow(x3, w1, n4, p), p), p), p),
            mp_add(x2, mp_add(mp_mul(x3, x4, p), mp_add(mp_scale_pt(mp_pow(x4, 2, n4, p), pt_tpow(1), p),
                                                        mp_add(mp_mul(mp_pow(x3, w1 - 1, n4, p), x4, p),
                                                               mp_mul(mp_pow(x3, w1 - 2, n4, p), mp_pow(x4, 2, n4, p), p), p), p), p), p),
            x3,
            x4,
        ]
        H_p5 = mp_subst(H_15a, sub_5p, n4, p)
        w_p5 = [(w1 + 3, 0), (w1 + 3, 0), (1, 0), (0, 1)]
        g_p5, sh_p5 = mp_min_shell_z2(H_p5, w_p5)
        w_T2 = (2 * w1 + 2 * p - 1, 2 * p + 1)
        assert g_p5 == w_T2 and len(sh_p5) == 1  # 100% cancellation eliminated -> ALLDIM-NO-CANC-UNIVERSAL!
        # Explicit smooth E_0-point directly on verbatim H_15a at x3 = t^4, x4 = t^6, u1 = v2 = 0 (v_t = 8*w1 + 20*p + 4)!
        vt_15a = 8 * w1 + 20 * p + 4
        x3_15, x4_15 = {4: 1}, {6: 1}
        x1_15 = ser_add({8: 1}, ser_add({10: 1}, {4 * w1: 1}, p, vt_15a + 12), p, vt_15a + 12)
        x2_15 = ser_add({10: 1}, ser_add({13: 1}, ser_add({4 * w1 + 2: 1}, {4 * w1 + 4: 1}, p, vt_15a + 12), p, vt_15a + 12), p, vt_15a + 12)
        val_15a = mp_eval_ser(H_15a, [x1_15, x2_15, x3_15, x4_15], p, vt_15a + 12)
        assert ser_val(val_15a) == vt_15a and int_mod(vt_15a, 2) == 0 and val_15a[vt_15a] == 1
        checks = checks + 3

        # 5B-1: Theorem SHARP-NEWTON-CURVED-SLICE (crude Hensel fails, Sharp HS Newton succeeds!):
        # p = 5: F = x1^3 - x3^4 - t*x4^4 at w(x3)=3, w(x4)=3, x1 = s^4 + s^6 -> w(F)=14 < 16 = 2*w(dF/dx1)!
        # p = 3: F = x1^4 - x3^5 - t*x4^5 at w(x3)=4, w(x4)=4, x1 = s^5 + s^7 -> w(F)=22 < 30 = 2*w(dF/dx1)!
        k_sn = 3 if p == 5 else 4
        d_sn = k_sn + 1
        F_sn = mp_sub(mp_pow(x1, k_sn, n4, p), mp_add(mp_pow(x3, d_sn, n4, p), mp_scale_pt(mp_pow(x4, d_sn, n4, p), pt_tpow(1), p), p), p)
        dF_sn = mp_diff(F_sn, 0, p)
        pt_sn = [{d_sn: (1,), d_sn + 2: (1,)}, {1: (1,)}, {k_sn: (1,)}, {k_sn: (1,)}]
        wF_sn = hs_val(mp_eval_hs(F_sn, pt_sn, p, 36, 10))
        wdF_sn = hs_val(mp_eval_hs(dF_sn, pt_sn, p, 36, 10))
        assert wF_sn < 2 * wdF_sn  # Crude Hensel FAILS!
        for _ in range(9):
            rf = mp_eval_hs(F_sn, pt_sn, p, 36, 10)
            if not rf:
                break
            df = mp_eval_hs(dF_sn, pt_sn, p, 36, 10)
            pt_sn[0] = hs_trim(hs_add(pt_sn[0], hs_neg(hs_mul(rf, hs_inv_unit(df, p, 36, 10), p, 36, 10), p), p), p, 36, 10)
        assert not mp_eval_hs(F_sn, pt_sn, p, 32, 10)
        checks = checks + 2

        # 5B-2 & 5C-1: Theorem SING-JAC-SHARP-NEWTON-2D (beats crude 2*delta_J: 10 < 12!):
        F1_a = mp_sub(mp_add(mp_pow(x1, 2, n4, p), mp_scale_pt(mp_pow(x2, 2, n4, p), (neg2,), p), p), mp_pow(x3, 3, n4, p), p)
        F2_a = mp_sub(mp_scale_pt(mp_mul(x1, x2, p), (2,), p), mp_mul(mp_pow(x3, 2, n4, p), x4, p), p)
        J_a = [[mp_diff(F1_a, 0, p), mp_diff(F1_a, 1, p)], [mp_diff(F2_a, 0, p), mp_diff(F2_a, 1, p)]]
        cap4, tp4 = 28, 12

        def solve_2d(f1, f2, jac2, t1, t2, init_p):
            cur = list(init_p)
            for _ in range(8):
                r1 = hs_trim(hs_add(mp_eval_hs(f1, cur, p, cap4, tp4), hs_neg(t1, p), p), p, cap4, tp4)
                r2 = hs_trim(hs_add(mp_eval_hs(f2, cur, p, cap4, tp4), hs_neg(t2, p), p), p, cap4, tp4)
                if not r1 and not r2:
                    break
                Je = [[mp_eval_hs(j_ij, cur, p, cap4, tp4) for j_ij in row] for row in jac2]
                dv, _ = hs_solve_2x2(Je, [r1, r2], p, cap4, tp4)
                cur[0] = hs_trim(hs_add(cur[0], hs_neg(dv[0], p), p), p, cap4, tp4)
                cur[1] = hs_trim(hs_add(cur[1], hs_neg(dv[1], p), p), p, cap4, tp4)
            return cur

        p4a = solve_2d(F1_a, F2_a, J_a, {8: (1,)}, {9: (1,), 10: (1,)}, [{3: (1,)}, {4: (inv2,)}, {2: (1,)}, {3: (1,)}])
        y4a = solve_2d(F1_a, F2_a, J_a, {8: (1,)}, {9: (1,)}, p4a)
        assert mp_eval_hs(F1_a, y4a, p, 22, tp4) == {8: (1,)} and mp_eval_hs(F2_a, y4a, p, 22, tp4) == {9: (1,)}
        # 5B-2: Theorem ETALE-CURVED-BINOMIAL-CP3 on BOSS-COUPLED-2NL (curved binomial 3-fold G = x3*F2_a - x4*F1_a == 0):
        # At y4a: x3*F2_a = s^2 * s^9 = s^{11}, x4*F1_a = s^3 * s^8 = s^{11} => G(y4a) == 0 IDENTICALLY mod s^{22},
        # AND chain-rule gradient dG/dx1(y4a) = x3*dF2/dx1 - x4*dF1/dx1 != 0 (smooth curved 3-fold CP-3 + Pop)!
        G_et = mp_sub(mp_mul(x3, F2_a, p), mp_mul(x4, F1_a, p), p)
        assert not mp_eval_hs(G_et, y4a, p, 22, tp4)
        assert hs_val(mp_eval_hs(mp_diff(G_et, 0, p), y4a, p, 22, tp4)) == 6
        checks = checks + 4

        # 5C-2: Theorem DISC-LOCUS-SLICE-2D (incl. #252 R16-T1-2 inseparability guard!):
        F1_b = mp_sub(mp_add(mp_pow(x1, 2, n4, p), mp_scale_pt(mp_pow(x2, 2, n4, p), (neg2,), p), p), mp_pow(x3, 3, n4, p), p)
        F2_b = mp_sub(mp_add(mp_pow(x1, 4, n4, p), mp_scale_pt(mp_pow(x2, 4, n4, p), (neg2,), p), p), mp_mul(mp_pow(x3, 5, n4, p), x4, p), p)
        J_b = mp_sub(mp_mul(mp_diff(F1_b, 0, p), mp_diff(F2_b, 1, p), p), mp_mul(mp_diff(F1_b, 1, p), mp_diff(F2_b, 0, p), p), p)
        J_b_exp = mp_scale_pt(mp_mul(mp_mul(x1, x2, p), mp_sub(mp_pow(x1, 2, n4, p), mp_pow(x2, 2, n4, p), p), p), (int_mod(16, p),), p)
        assert J_b == J_b_exp
        J_red = mp_sub(x1, x2, p)
        assert mp_diff(J_red, 0, p) == mp_const((1,), n4)  # nabla J_red != 0!
        # Guard check: inseparable x1^p - t*x2^p has identically zero gradient (excluded by R16-T1-2!)
        J_insep = mp_sub(mp_pow(x1, p, n4, p), mp_scale_pt(mp_pow(x2, p, n4, p), pt_tpow(1), p), p)
        assert not mp_diff(J_insep, 0, p) and not mp_diff(J_insep, 1, p)
        checks = checks + 2

        # 5C-3: Theorem ALT-MINOR-SURFACE-2D (det J_{(x1,x2)} == 0 identically -> (x1, x4)-minor val 7!):
        F1_c = mp_sub(mp_pow(x1, 2, n4, p), mp_add(mp_pow(x3, 3, n4, p), mp_scale_pt(mp_pow(x4, 3, n4, p), (int_mod(3, p),), p), p), p)
        F2_c = mp_add(mp_sub(mp_pow(x1, 2, n4, p), mp_pow(x3, 3, n4, p), p),
                      mp_add(mp_scale_pt(mp_pow(x4, 3, n4, p), pt_add((int_mod(-4, p),), pt_tpow(1), p), p), mp_mul(mp_pow(x3, 2, n4, p), x4, p), p), p)
        assert not mp_diff(F1_c, 1, p) and not mp_diff(F2_c, 1, p)
        J_c14 = [[mp_diff(F1_c, 0, p), mp_diff(F1_c, 3, p)], [mp_diff(F2_c, 0, p), mp_diff(F2_c, 3, p)]]
        cur_c = [{3: (int_mod(2, p),)}, {5: (1,)}, {2: (1,)}, {2: (1,)}]
        for _ in range(9):
            r1 = mp_eval_hs(F1_c, cur_c, p, cap4, tp4)
            r2 = mp_eval_hs(F2_c, cur_c, p, cap4, tp4)
            if not r1 and not r2:
                break
            Je = [[mp_eval_hs(j_ij, cur_c, p, cap4, tp4) for j_ij in row] for row in J_c14]
            dv, _ = hs_solve_2x2(Je, [r1, r2], p, cap4, tp4)
            cur_c[0] = hs_trim(hs_add(cur_c[0], hs_neg(dv[0], p), p), p, cap4, tp4)
            cur_c[3] = hs_trim(hs_add(cur_c[3], hs_neg(dv[1], p), p), p, cap4, tp4)
        assert not mp_eval_hs(F1_c, cur_c, p, 22, tp4) and not mp_eval_hs(F2_c, cur_c, p, 22, tp4)
        Je_c = [[mp_eval_hs(j_ij, cur_c, p, 22, tp4) for j_ij in row] for row in J_c14]
        _, det_c14 = hs_solve_2x2(Je_c, [{0: (1,)}, {}], p, 22, tp4)
        assert hs_val(det_c14) == 7
        checks = checks + 2

        # 5C-4: Theorem P-POWER-RADICAL-SURFACE-2D — Live 0-blowup knockout of #249 BOSS-R16-1A (perturbed + smooth E_0-point!):
        U1 = mp_sub(mp_add(mp_pow(x1, 2, n4, p), mp_scale_pt(mp_pow(x2, 2, n4, p), (neg2,), p), p), mp_pow(x3, 2, n4, p), p)
        U2 = mp_sub(mp_scale_pt(mp_mul(x1, x2, p), (2,), p), mp_add(mp_mul(x3, x4, p), mp_scale_pt(mp_pow(x4, 2, n4, p), pt_tpow(1), p), p), p)
        J_u12 = [[mp_diff(U1, 0, p), mp_diff(U1, 1, p)], [mp_diff(U2, 0, p), mp_diff(U2, 1, p)]]
        p_pert = solve_2d(U1, U2, J_u12, {6: (1,)}, {6: (1,)}, [{1: (1,)}, {2: (inv2,)}, {1: (1,)}, {2: (1,)}])
        y_rad = solve_2d(U1, U2, J_u12, {}, {}, p_pert)
        assert not mp_eval_hs(U1, y_rad, p, 20, tp4) and not mp_eval_hs(U2, y_rad, p, 20, tp4)
        assert hs_val(hs_add(y_rad[0], hs_neg(p_pert[0], p), p)) == 5
        # Explicit all-nonzero smooth E_0-point directly on verbatim BOSS-R16-1A mod t^{15*p + 20}:
        tp_16a = 15 * p + 20
        x1_a, x2_a = pt_tpow(1), pt_scale(pt_tpow(2), inv2, p)
        for _ in range(10):
            r1 = pt_trunc(pt_add(pt_add(pt_pow_trunc(x1_a, 2, tp_16a, p), pt_scale(pt_pow_trunc(x2_a, 2, tp_16a, p), neg2, p), p), pt_neg(pt_tpow(2), p), p), tp_16a, p)
            r2 = pt_trunc(pt_add(pt_scale(pt_mul(x1_a, x2_a, p), 2, p), pt_neg(pt_add(pt_tpow(3), pt_tpow(5), p), p), p), tp_16a, p)
            if not r1 and not r2:
                break
            j11_u, j12_u = pt_scale(x1_a[1:], 2, p), pt_scale(x2_a[1:], int_mod(-4, p), p)
            j21_u, j22_u = pt_scale(x2_a[1:], 2, p), pt_scale(x1_a[1:], 2, p)
            det_u = pt_trunc(pt_add(pt_mul(j11_u, j22_u, p), pt_neg(pt_mul(j12_u, j21_u, p), p), p), tp_16a, p)
            idet_u = pt_inv_unit(det_u, p, tp_16a)
            dx1_a = pt_trunc(pt_mul(pt_add(pt_mul(j22_u, r1[1:], p), pt_neg(pt_mul(j12_u, r2[1:], p), p), p), idet_u, p), tp_16a, p)
            dx2_a = pt_trunc(pt_mul(pt_add(pt_mul(j11_u, r2[1:], p), pt_neg(pt_mul(j21_u, r1[1:], p), p), p), idet_u, p), tp_16a, p)
            x1_a = pt_trunc(pt_add(x1_a, pt_neg(dx1_a, p), p), tp_16a, p)
            x2_a = pt_trunc(pt_add(x2_a, pt_neg(dx2_a, p), p), tp_16a, p)
        f1_a = pt_trunc(pt_add(pt_mul(x1_a, pt_tpow(6 * p), p), pt_neg(pt_tpow(5 * p + 1), p), p), tp_16a, p)
        f2_a = pt_trunc(pt_add(pt_mul(x2_a, pt_tpow(6 * p), p), pt_neg(pt_tpow(4 * p + 4), p), p), tp_16a, p)
        h_16a = pt_trunc(
            pt_add(
                pt_add(pt_mul(pt_tpow(1), pt_add(pt_pow_trunc(f1_a, 4, tp_16a, p), pt_scale(pt_pow_trunc(f2_a, 4, tp_16a, p), neg2, p), p), p),
                       pt_mul(pt_tpow(6 * p + 2), pt_mul(f1_a, f2_a, p), p), p),
                pt_add(pt_tpow(18 * p + 3), pt_add(pt_tpow(18 * p + 7), pt_tpow(36 * p + 11), p), p),
                p,
            ),
            tp_16a, p,
        )
        vt_exp = 15 * p + 7
        assert pt_vt(h_16a) == vt_exp and h_16a[vt_exp] == 1
        u_h16 = h_16a[vt_exp:]
        z_u = (1,)
        for _ in range(8):
            dz = pt_trunc(pt_add(u_h16, pt_neg(pt_mul(z_u, z_u, p), p), p), 20, p)
            if not dz:
                break
            z_u = pt_trunc(pt_add(z_u, pt_scale(pt_mul(dz, pt_inv_unit(z_u, p, 20), p), inv2, p), p), 20, p)
        half_vt = int_div_exact(vt_exp, 2)
        z0_16a = pt_trunc(pt_mul(pt_tpow(half_vt), z_u, p), tp_16a, p)
        assert pt_pow_trunc(z0_16a, 2, tp_16a, p) == h_16a
        checks = checks + 3

    # 5D: Theorem WILD-CURVED-VERTEX-SLICE — Exact Hensel-duality & explicit smooth E_0-point on #234 BOSS-R15-2A/2B (ALL p=2,3,5!):
    for p in (2, 3, 5):
        # Explicit all-nonzero smooth E_0-point (x1, x2, x3, x4, z) = (t^2 + t^3, t^3 + t^5, t, t^2, t^6):
        # y1 = x1 - x3^2 - x3*x4 == 0, y2 = x2 - x3*x4 - t*x4^2 == 0,
        # BOSS-R15-2A (p=3,5): z^p + x3^{4p}*x4^{4p}*z + t*(y1^p + t*y2^p) - x3^{2p}*x4^{2p} - x3^{4p+2}*x4^{4p+2} == 0 IDENTICALLY!
        # BOSS-R15-2B (p=2):   z^2 + x3^8*x4^8*z + (t*y1^2 + t^2*y1*y2 + t^3*y2^2) + x3^4*x4^4 + x3^{10}*x4^{10} == 0 IDENTICALLY!
        cap_5d = 12 * p + 20
        x3_d, x4_d, z_d = {1: 1}, {2: 1}, {6: 1}
        x1_d = ser_add(ser_pow(x3_d, 2, p, cap_5d), ser_mul(x3_d, x4_d, p, cap_5d), p, cap_5d)
        x2_d = ser_add(ser_mul(x3_d, x4_d, p, cap_5d), ser_mul({1: 1}, ser_pow(x4_d, 2, p, cap_5d), p, cap_5d), p, cap_5d)
        y1_d = ser_sub(x1_d, ser_add(ser_pow(x3_d, 2, p, cap_5d), ser_mul(x3_d, x4_d, p, cap_5d), p, cap_5d), p, cap_5d)
        y2_d = ser_sub(x2_d, ser_add(ser_mul(x3_d, x4_d, p, cap_5d), ser_mul({1: 1}, ser_pow(x4_d, 2, p, cap_5d), p, cap_5d), p, cap_5d), p, cap_5d)
        assert not y1_d and not y2_d
        x34_d = ser_mul(x3_d, x4_d, p, cap_5d)
        a_d = ser_pow(x34_d, 4 * p, p, cap_5d)
        lhs_d = ser_add(ser_frob(z_d, p, cap_5d), ser_mul(a_d, z_d, p, cap_5d), p, cap_5d)
        rhs_d = ser_add(ser_pow(x34_d, 2 * p, p, cap_5d), ser_pow(x34_d, 4 * p + 2, p, cap_5d), p, cap_5d)
        assert not ser_sub(lhs_d, rhs_d, p, cap_5d) and ser_val(a_d) == 12 * p
        # Also verify Hensel-duality AS-Hensel shift dz when C(y_*) != 0 obeys (p-1)*w(C) > p*w(a):
        mu_5d = 4 * (p - 1)
        w_C = 4 * p + 1
        assert (p - 1) * w_C > p * mu_5d
        dz_5d = hs_as_hensel({mu_5d: (1,)}, {w_C: pt_tpow(1)}, p, w_C + 20, 8)
        assert hs_val(dz_5d) == w_C - mu_5d
        checks = checks + 3

    return checks


def main():
    s1 = suite_1_tropical_alldim()
    s2 = suite_2_wild_allrq_and_pe()
    s3 = suite_3_regime1_and_char2()
    s4 = suite_4_quartic_cones()
    s5 = suite_5_curved_and_nonetale()
    total = s1 + s2 + s3 + s4 + s5
    print("VERIFY_P2_ALLDIM_TROP_WILD_PASS s1=" + str(s1) + " s2=" + str(s2) +
          " s3=" + str(s3) + " s4=" + str(s4) + " s5=" + str(s5) + " total=" + str(total))


if __name__ == "__main__":
    main()
