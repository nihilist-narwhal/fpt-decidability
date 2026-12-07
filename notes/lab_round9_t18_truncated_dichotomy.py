# Lab Round 9: Hostile Test of the Repaired Truncated 3-Way Dichotomy for T18 (UKP_3 Artin-Schreier)
# Zero floats, exact F_2[[t]] arithmetic.
# Engines tested on F_trunc (obtained by dropping all monomials of val > m_* on O^3):
#   (E1) T1_Add: F_trunc is already 100% additive in (X, Y, Z) (or on pinned ball {v(U)>=1} / {v(V)>=1})
#   (E2) F1_Lead: Fine leading-term initial form f(Z1, Z2, Z3) at 1 has nonzero gradient (exact root!)
#   (E3) 1var_NH: Exact 1-var NH in U or V on F_trunc
#   (E4) L4_with_a: Anisotropic 2x2 NH with (Z, B1)-absorption on F_trunc
# Every survivor of (E1)-(E4) is printed with full anatomy to expose the TRUE irreducible UKP_3 core!


def int_mod(a, m):
    _, r = divmod(a, m)
    return r


def int_floordiv(a, m):
    q, _ = divmod(a, m)
    return q


def is_pow2(n):
    return n > 0 and (n & (n - 1)) == 0


def binom_mod2(n, k):
    if k < 0 or k > n:
        return 0
    return 1 if (k & n) == k else 0


def s_val(a):
    if a == 0:
        return 1000000
    return (a & -a).bit_length() - 1


def s_mul(a, b, prec):
    mask = (1 << prec) - 1
    res = 0
    x = a & mask
    y = b & mask
    while y:
        lsb = y & -y
        sh = lsb.bit_length() - 1
        res ^= (x << sh)
        y ^= lsb
    return res & mask


def s_sq(a, prec):
    res = 0
    k = 0
    while a and (2 * k) < prec:
        if a & 1:
            res |= (1 << (2 * k))
        a >>= 1
        k += 1
    return res


def s_split2(a, prec):
    u = 0
    v = 0
    k = 0
    while a and k < prec:
        if a & 1:
            u |= (1 << k)
        if a & 2:
            v |= (1 << k)
        a >>= 2
        k += 1
    return u, v


def s_inv_unit(a, prec):
    assert (a & 1) == 1
    inv = 1
    cur_p = 1
    while cur_p < prec:
        nxt_p = min(2 * cur_p, prec)
        err = 1 ^ s_mul(a, inv, nxt_p)
        inv = inv ^ s_mul(inv, err, nxt_p)
        cur_p = nxt_p
    return inv


def s_div_exact(num, den, prec):
    vd = s_val(den)
    vn = s_val(num)
    assert vn >= vd
    if num == 0:
        return 0
    return s_mul(num >> vd, s_inv_unit(den >> vd, prec), prec)


def poly2_eval(P, x, y, prec):
    max_i = max((i for i, _ in P), default=0)
    max_j = max((j for _, j in P), default=0)
    xp = [1] * (max_i + 1)
    yp = [1] * (max_j + 1)
    for i in range(1, max_i + 1):
        xp[i] = s_mul(xp[i - 1], x, prec)
    for j in range(1, max_j + 1):
        yp[j] = s_mul(yp[j - 1], y, prec)
    acc = 0
    for (i, j), c in P.items():
        if c:
            acc ^= s_mul(c, s_mul(xp[i], yp[j], prec), prec)
    return acc


def poly2_shift(P, x0, y0, prec):
    max_i = max((i for i, _ in P), default=0)
    max_j = max((j for _, j in P), default=0)
    xp = [1] * (max_i + 1)
    yp = [1] * (max_j + 1)
    for i in range(1, max_i + 1):
        xp[i] = s_mul(xp[i - 1], x0, prec)
    for j in range(1, max_j + 1):
        yp[j] = s_mul(yp[j - 1], y0, prec)
    out = {}
    for (i, j), c in P.items():
        if not c:
            continue
        for a in range(i + 1):
            if binom_mod2(i, a) == 0:
                continue
            cx = s_mul(c, xp[i - a], prec)
            for b in range(j + 1):
                if binom_mod2(j, b) == 0:
                    continue
                val = s_mul(cx, yp[j - b], prec)
                if val:
                    out[(a, b)] = out.get((a, b), 0) ^ val
    return {k: v for k, v in out.items() if v}


def poly2_add(A, B):
    out = dict(A)
    for k, v in B.items():
        nv = out.get(k, 0) ^ v
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def poly2_mul(A, B, prec):
    out = {}
    for (i1, j1), c1 in A.items():
        for (i2, j2), c2 in B.items():
            v = s_mul(c1, c2, prec)
            if v:
                k = (i1 + i2, j1 + j2)
                nv = out.get(k, 0) ^ v
                if nv:
                    out[k] = nv
                elif k in out:
                    del out[k]
    return out


def poly2_sq(A, prec):
    return {(2 * i, 2 * j): s_sq(c, prec) for (i, j), c in A.items() if s_sq(c, prec)}


def poly2_scale(A, scalar, prec):
    if scalar == 0:
        return {}
    out = {}
    for k, c in A.items():
        v = s_mul(c, scalar, prec)
        if v:
            out[k] = v
    return out


def poly2_swap(A):
    return {(j, i): c for (i, j), c in A.items()}


def trunc_poly2(P, m_star):
    # Keep ONLY monomials whose coeff has s_val <= m_star (exact mod t^{m_star + 1} on O^2)
    mask = (1 << (m_star + 1)) - 1
    out = {}
    for k, v in P.items():
        nv = v & mask
        if nv:
            out[k] = nv
    return out


def is_additive_poly2(P):
    # Check if every monomial (i, j) with i+j > 0 is either (2^k, 0) or (0, 2^k)
    for (i, j), c in P.items():
        if not c or (i == 0 and j == 0):
            continue
        if i > 0 and j > 0:
            return False
        if i > 0 and not is_pow2(i):
            return False
        if j > 0 and not is_pow2(j):
            return False
    return True


def check_t1_additive(B1, S, a_poly, m_star):
    # Check if F_trunc = Z^2 + a_trunc*Z + t*B1_trunc^2 + S_trunc is 100% additive on O^3!
    # For a_trunc*Z to be additive: every non-constant (i+j > 0) coeff of a must have val > m_star!
    for (i, j), c in a_poly.items():
        if (i > 0 or j > 0) and s_val(c) <= m_star:
            return False
    # For t*B1^2 to be additive mod t^{m_star+1}: every non-additive term of B1 must satisfy 1 + 2*v(c) > m_star!
    for (i, j), c in B1.items():
        if i == 0 and j == 0:
            continue
        is_add = (i > 0 and j == 0 and is_pow2(i)) or (j > 0 and i == 0 and is_pow2(j))
        if not is_add and (1 + 2 * s_val(c)) <= m_star:
            return False
    # For S to be additive mod t^{m_star+1}: S_trunc must be additive!
    return is_additive_poly2(trunc_poly2(S, m_star))


def check_f1_leading(B1, S, a_poly, x2, y2, z2, prec):
    # Check F1 (Fine Leading-Term Jacobian at 1) on F(X, Y, Z) = Z^2 + a*Z + t*B1^2 + S!
    # Only works when x2, y2, z2 are all nonzero!
    if x2 == 0 or y2 == 0 or z2 == 0:
        return False
    vx, vy, vz = s_val(x2), s_val(y2), s_val(z2)
    # Collect all monomials (i, j, k) of F(X, Y, Z) with their exact valuation at (x2, y2, z2)!
    terms = {}  # (i, j, k) -> coeff_mask
    terms[(0, 0, 2)] = 1
    for (i, j), c in a_poly.items():
        if c:
            terms[(i, j, 1)] = terms.get((i, j, 1), 0) ^ c
    B1_sq = poly2_sq(B1, prec)
    for (i, j), c in B1_sq.items():
        c2 = s_mul(2, c, prec)
        if c2:
            terms[(i, j, 0)] = terms.get((i, j, 0), 0) ^ c2
    for (i, j), c in S.items():
        if c:
            terms[(i, j, 0)] = terms.get((i, j, 0), 0) ^ c
    min_v = 1000000
    for (i, j, k), c in terms.items():
        if c:
            tv = s_val(c) + i * vx + j * vy + k * vz
            if tv < min_v:
                min_v = tv
    # Active leading monomials over F_2 (all have residue 1 in F_2!):
    # Sum of active i (mod 2), j (mod 2), k (mod 2) = partial derivatives at (1, 1, 1)!
    dx = 0
    dy = 0
    dz = 0
    cnt = 0
    for (i, j, k), c in terms.items():
        if c:
            tv = s_val(c) + i * vx + j * vy + k * vz
            if tv == min_v:
                cnt += 1
                dx ^= (i & 1)
                dy ^= (j & 1)
                dz ^= (k & 1)
    # Need f(1,1,1) == 0 (cnt even) and grad f(1,1,1) != 0!
    return (cnt & 1) == 0 and (dx | dy | dz) == 1


def check_1var_nh(P_sh, m_star):
    for axis in (0, 1):
        coeffs = {}
        for (a, b), c in P_sh.items():
            if axis == 0 and b == 0:
                coeffs[a] = c
            elif axis == 1 and a == 0:
                coeffs[b] = c
        p0 = coeffs.get(0, 0)
        p1 = coeffs.get(1, 0)
        v0 = s_val(p0)
        v1 = s_val(p1)
        if p1 == 0 or v0 < v1:
            continue
        if p0 == 0:
            return True
        ok = True
        for j, pj in coeffs.items():
            if j >= 2:
                if (j - 1) * v0 <= j * v1 - s_val(pj):
                    ok = False
                    break
        if ok:
            return True
    return False


def check_l4_core(G1, G2, m_star, prec):
    bX = G1.get((1, 0), 0)
    bY = G1.get((0, 1), 0)
    sX = G2.get((1, 0), 0)
    sY = G2.get((0, 1), 0)
    if bX == 0:
        return False
    J = s_mul(bX, sY, prec) ^ s_mul(bY, sX, prec)
    if J == 0:
        return False
    p0 = G2.get((0, 0), 0)
    if p0 == 0:
        return True
    v0 = s_val(p0)
    if v0 < m_star + 1:
        return False
    vbX = s_val(bX)
    vJ = s_val(J)
    rhoV = v0 - (vJ - vbX)
    if rhoV < 0:
        return False
    G2t = poly2_add(poly2_scale(G2, bX, prec), poly2_scale(G1, sX, prec))
    for (a, b), c in G1.items():
        if a == 1 and b >= 1 and s_val(c) + b * rhoV <= vbX:
            return False
    for (a, b), c in G2t.items():
        if a == 0 and b >= 2 and s_val(c) + b * rhoV <= vbX + v0:
            return False
    min_rhoU = 0
    for (a, b), c in G1.items():
        if a >= 2:
            rhs = vbX - s_val(c) - b * rhoV
            if rhs >= 0:
                need = int_floordiv(rhs, a - 1) + 1
                if need > min_rhoU:
                    min_rhoU = need
    for (a, b), c in G2t.items():
        if a >= 1 and a + b >= 2:
            rhs = vbX + v0 - s_val(c) - b * rhoV
            if rhs >= 0:
                need = int_floordiv(rhs, a) + 1
                if need > min_rhoU:
                    min_rhoU = need
    max_rhoU = 1000000
    for (a, b), c in G1.items():
        if a == 0 and b >= 1:
            ub = s_val(c) + b * rhoV - vbX - 1
            if ub < max_rhoU:
                max_rhoU = ub
    return min_rhoU <= max_rhoU


def check_l4_on_trunc(B1_sh, S_sh, a_sh, z2, b1_0, m_star, prec):
    # Truncate B1_sh (for 1+2*v > m_*), S_sh (v > m_*), a_sh (v > m_* on non-const) FIRST!
    # Wait: keep constant term of G2_base exact (val >= m_star + 1) while dropping dead higher terms of S_sh!
    S_tr = {(a, b): c for (a, b), c in S_sh.items() if (a == 0 and b == 0) or s_val(c) <= m_star}
    a_tr = {(a, b): c for (a, b), c in a_sh.items() if (a == 0 and b == 0) or s_val(c) <= m_star}
    B1_tr = {(a, b): c for (a, b), c in B1_sh.items() if (a == 0 and b == 0) or (1 + 2 * s_val(c)) <= m_star}

    G1_base = {k: v for k, v in B1_tr.items() if k != (0, 0)}
    c0_extra = s_sq(z2, prec) ^ s_mul(2, s_sq(b1_0, prec), prec)
    G2_base = poly2_add(S_tr, poly2_scale(a_tr, z2, prec))
    G2_base[(0, 0)] = G2_base.get((0, 0), 0) ^ c0_extra
    if G2_base.get((0, 0), 0) == 0:
        G2_base.pop((0, 0), None)

    for swap in (False, True):
        G1 = poly2_swap(G1_base) if swap else dict(G1_base)
        G2 = poly2_swap(G2_base) if swap else dict(G2_base)
        a_cur = poly2_swap(a_tr) if swap else dict(a_tr)
        if check_l4_core(G1, G2, m_star, prec):
            return True
        bX = G1.get((1, 0), 0)
        sX = G2.get((1, 0), 0)
        if bX == 0:
            continue
        G2t = poly2_add(poly2_scale(G2, bX, prec), poly2_scale(G1, sX, prec))
        vbX = s_val(bX)
        phi0 = {}
        phi1 = {}
        for (a, b), c in G2t.items():
            if (a & 1) == 0 and (b & 1) == 0 and (a + b) >= 2 and s_val(c) >= vbX:
                q = s_div_exact(c, bX, prec)
                u, v = s_split2(q, prec)
                if u:
                    phi0[(a >> 1, b >> 1)] = phi0.get((a >> 1, b >> 1), 0) ^ u
                if v:
                    phi1[(a >> 1, b >> 1)] = phi1.get((a >> 1, b >> 1), 0) ^ v
        if phi0 or phi1:
            G1_abs = poly2_add(G1, phi1)
            G2_abs = poly2_add(
                G2,
                poly2_add(
                    poly2_add(poly2_sq(phi0, prec), poly2_scale(poly2_sq(phi1, prec), 2, prec)),
                    poly2_mul(a_cur, phi0, prec),
                ),
            )
            if check_l4_core(G1_abs, G2_abs, m_star, prec):
                return True
    return False


def classify_instance(B1, S, a_poly, x2, y2, z2, m_star, prec):
    # Verify witness validity first
    b1_0 = poly2_eval(B1, x2, y2, prec)
    val_S = poly2_eval(S, x2, y2, prec)
    a_val = poly2_eval(a_poly, x2, y2, prec)
    f0 = s_sq(z2, prec) ^ s_mul(a_val, z2, prec) ^ s_mul(2, s_sq(b1_0, prec), prec) ^ val_S
    assert s_val(f0) >= m_star + 1

    # (E1) T1 additive on O^3 (or on shifted ball around 0 if x2,y2 in m_v)
    if check_t1_additive(B1, S, a_poly, m_star):
        return "E1_T1_Add"
    # Check T1 additive after rescaling X -> t^vx * X, Y -> t^vy * Y when vx > 0 or vy > 0!
    vx = min(s_val(x2), m_star + 1)
    vy = min(s_val(y2), m_star + 1)
    if vx > 0 or vy > 0:
        B1_sc = {(i, j): (c << (i * vx + j * vy)) for (i, j), c in B1.items()}
        S_sc = {(i, j): (c << (i * vx + j * vy)) for (i, j), c in S.items()}
        a_sc = {(i, j): (c << (i * vx + j * vy)) for (i, j), c in a_poly.items()}
        if check_t1_additive(B1_sc, S_sc, a_sc, m_star):
            return "E1_T1_Add_Ball"

    # (E2) F1 fine leading-term Jacobian
    if check_f1_leading(B1, S, a_poly, x2, y2, z2, prec):
        return "E2_F1_Lead"

    # Shift to (x2, y2) for local NH checks on F_trunc!
    B1_sh = poly2_shift(B1, x2, y2, prec)
    S_sh = poly2_shift(S, x2, y2, prec)
    a_sh = poly2_shift(a_poly, x2, y2, prec)

    S_tr = {(a, b): c for (a, b), c in S_sh.items() if (a == 0 and b == 0) or s_val(c) <= m_star}
    a_tr = {(a, b): c for (a, b), c in a_sh.items() if (a == 0 and b == 0) or s_val(c) <= m_star}
    B1_tr = {(a, b): c for (a, b), c in B1_sh.items() if (a == 0 and b == 0) or (1 + 2 * s_val(c)) <= m_star}

    F_z2_tr = poly2_add(
        poly2_add(S_tr, poly2_scale(a_tr, z2, prec)),
        poly2_scale(poly2_sq(B1_tr, prec), 2, prec),
    )
    F_z2_tr[(0, 0)] = F_z2_tr.get((0, 0), 0) ^ s_sq(z2, prec)
    if F_z2_tr[(0, 0)] == 0:
        del F_z2_tr[(0, 0)]

    if check_1var_nh(F_z2_tr, m_star):
        return "E3_1var_NH"

    if check_l4_on_trunc(B1_sh, S_sh, a_sh, z2, b1_0, m_star, prec):
        return "E4_L4_Trunc"

    return "ESCAPED"


def main():
    prec = 96
    print("=== LAB ROUND 9: REPAIRED TRUNCATED 3-WAY DICHOTOMY FOR T18 (UKP_3) ===")

    # ------------------------------------------------------------------------
    # TEST 0: Audit's Two Empty-Locus Counterexamples to P18(5) (N = 10, m_* = 20)
    # ------------------------------------------------------------------------
    N = 10
    m0 = 2 * N
    # Counterexample 1: B1 = t^{N+1}*X, a = t^{2N+2}*X, S = t*Y^2 + t^{N+1}*Y + t^{2N+1} + t^{2N+2}*Y^3
    r0a = classify_instance(
        {(1, 0): 1 << (N + 1)},
        {(0, 2): 2, (0, 1): 1 << (N + 1), (0, 0): 1 << (2 * N + 1), (0, 3): 1 << (2 * N + 2)},
        {(1, 0): 1 << (2 * N + 2)},
        0, 0, 0, m0, prec,
    )
    # Counterexample 2 (parity-peeled): B1_hat = t^{N+1}*X + Y + t^N, S_hat = t^{N+1}*Y + t^{2N+2}*Y^3 + t^{2N+1}*(X^3 + X)
    r0b = classify_instance(
        {(1, 0): 1 << (N + 1), (0, 1): 1, (0, 0): 1 << N},
        {(0, 1): 1 << (N + 1), (0, 3): 1 << (2 * N + 2), (3, 0): 1 << (2 * N + 1), (1, 0): 1 << (2 * N + 1)},
        {(1, 0): 1 << (2 * N + 2)},
        0, 0, 0, m0, prec,
    )
    print(f"  [Test 0] Audit Counterexample #1 -> {r0a} | #2 (peeled) -> {r0b}")

    # ------------------------------------------------------------------------
    # TEST 1: Mutating Audit #2 to have SURVIVING Non-Additive Terms (val <= m_*)!
    # ------------------------------------------------------------------------
    print("\n  [Test 1] Mutating Audit #2 (Empty Anisotropic Core + Surviving Non-Additive Terms <= m_*):")
    for label, S_extra, x2, y2 in [
        ("t^{2N}*X^3 at (0,0)", {(3, 0): 1 << (2 * N)}, 0, 0),
        ("t^{2N-2}*X^3 at (t,0)", {(3, 0): 1 << (2 * N - 2)}, 2, 0),
        ("t^{2N-1}*X*Y at (t,t^N)", {(1, 1): 1 << (2 * N - 1)}, 2, 1 << N),
        ("t^{2N-3}*(X^3+X*Y) at (t,t)", {(3, 0): 1 << (2 * N - 3), (1, 1): 1 << (2 * N - 3)}, 2, 2),
        ("t^{2N-6}*(X^3+X) at (1+t^3, 0) [NON-ADDITIVE ON BALL!]", {(3, 0): 1 << (2 * N - 6), (1, 0): 1 << (2 * N - 6)}, 1 ^ 8, 0),
        ("t^{2N-6}*(X^3+X) + t^{2N-5}*X*Y at (1+t^3, t^2)", {(3, 0): 1 << (2 * N - 6), (1, 0): 1 << (2 * N - 6), (1, 1): 1 << (2 * N - 5)}, 1 ^ 8, 4),
    ]:
        # Start from Audit #2's anisotropic core: B1 = t^{N+1}*X + Y + t^N, a = t^{2N+2}*X
        B1 = {(1, 0): 1 << (N + 1), (0, 1): 1, (0, 0): 1 << N}
        S = {(0, 1): 1 << (N + 1)}
        S = poly2_add(S, S_extra)
        a_poly = {(1, 0): 1 << (2 * N + 2)}
        # Adjust ONLY S(0,0) or z2? Keep z2 = 0, wait: at (1+t^3, 0), S_extra(1+t^3) = t^{2N-6}*(t^6 + t^9) = t^{2N} + t^{2N+3}!
        # So adjust z2, B1(0,0) to keep witness at val == 2N+1 while preserving anisotropic core!
        # Actually compute exact f0 at (x2, y2, z2=0):
        b1_0 = poly2_eval(B1, x2, y2, prec)
        val_S = poly2_eval(S, x2, y2, prec)
        a_val = poly2_eval(a_poly, x2, y2, prec)
        target = s_mul(2, s_sq(b1_0, prec), prec) ^ val_S
        # Split target ^ t^{2N+1} into z2^2 + t*delta_b^2? Only shift z2 & B1(0,0) if needed!
        z2, db = s_split2(target ^ (1 << (2 * N + 1)), prec)
        for _ in range(6):
            z2, db = s_split2(target ^ (1 << (2 * N + 1)) ^ s_mul(a_val, z2, prec), prec)
        B1[(0, 0)] = B1.get((0, 0), 0) ^ db
        res = classify_instance(B1, S, a_poly, x2, y2, z2, m0, prec)
        print(f"    {label:56s} -> {res}")

    # ------------------------------------------------------------------------
    # TEST 2: 200 Hostile Non-Additive-Truncated Adversarial Trials (m_* = 40)
    # Force: (i) x2 = 1 + t^k, y2 = 1 + t^l (so vx=vy=0, ball rescaling cannot kill!),
    #        (ii) surviving non-additive cubic/mixed terms of val <= m_*,
    #        (iii) anisotropic residue / deep grad S cancellation / aligned B1!
    # ------------------------------------------------------------------------
    print("\n  [Test 2] 200 Hostile Non-Additive-Truncated Adversarial Trials (m_* = 40, x2,y2 units!):")
    m2 = 40
    state = [20261204]

    def rnd():
        state[0] = (1103515245 * state[0] + 12345) & 0x7FFFFFFF
        return state[0]

    def rnd_s(vmin, vmax):
        v = vmin + int_mod(rnd(), vmax - vmin + 1)
        return ((1 | ((rnd() & 0xFFF) << 1)) << v) & ((1 << prec) - 1)

    counts = {}
    esc_details = []
    for tr in range(200):
        # Units x2 = 1 + t^k, y2 = 1 + t^l near critical point (1, 1) of X^3+X, Y^3+Y
        k_sh = 10 + int_mod(rnd(), 8)   # 10..17
        l_sh = 10 + int_mod(rnd(), 8)
        x2 = 1 ^ (1 << k_sh) ^ (1 << (k_sh + 3))
        y2 = 1 ^ (1 << l_sh) ^ (1 << (l_sh + 3))

        # Surviving non-additive S with critical point near (1, 1) and coeffs <= m2
        c1 = rnd_s(0, 12)
        c2 = rnd_s(0, 12)
        c3 = rnd_s(18, 35)
        S = {
            (3, 0): c1, (1, 0): c1,
            (0, 3): c2, (0, 1): c2,
            (1, 1): c3,
        }
        # Half of trials: aligned B1 = X + Y + t^q * X; half: nonlinear B1 with aligned grad
        if (tr & 1) == 0:
            q_al = 12 + int_mod(rnd(), 18)
            B1 = {(1, 0): 1 ^ (1 << q_al), (0, 1): 1}
        else:
            B1 = {(1, 0): 1, (0, 1): 1, (2, 1): rnd_s(10, 22), (1, 2): rnd_s(10, 22)}

        a_poly = {(0, 0): rnd_s(22, 34), (1, 0): rnd_s(22, 34), (0, 1): rnd_s(22, 34)}

        # Construct witness at val == m2 + 1
        val_S = poly2_eval(S, x2, y2, prec)
        a_val = poly2_eval(a_poly, x2, y2, prec)
        noise = 1 << (m2 + 1)
        z2, b1_need = s_split2(val_S ^ noise, prec)
        for _ in range(8):
            z2, b1_need = s_split2(val_S ^ noise ^ s_mul(a_val, z2, prec), prec)
        b1_cur = poly2_eval(B1, x2, y2, prec)
        B1[(0, 0)] = B1.get((0, 0), 0) ^ b1_cur ^ b1_need
        if B1[(0, 0)] == 0:
            del B1[(0, 0)]

        res = classify_instance(B1, S, a_poly, x2, y2, z2, m2, prec)
        counts[res] = counts.get(res, 0) + 1
        if res == "ESCAPED" and len(esc_details) < 6:
            # Check if shifting to the critical point (1, 1) makes F_trunc additive on the pinned ball!
            B1_c = poly2_shift(B1, 1, 1, prec)
            S_c = poly2_shift(S, 1, 1, prec)
            a_c = poly2_shift(a_poly, 1, 1, prec)
            # Rescale by (k_sh, l_sh) around (1, 1):
            B1_cb = {(i, j): (c << (i * k_sh + j * l_sh)) for (i, j), c in B1_c.items()}
            S_cb = {(i, j): (c << (i * k_sh + j * l_sh)) for (i, j), c in S_c.items()}
            a_cb = {(i, j): (c << (i * k_sh + j * l_sh)) for (i, j), c in a_c.items()}
            crit_add = check_t1_additive(B1_cb, S_cb, a_cb, m2)
            # Also check S_sh vals at (x2, y2)
            S_sh = poly2_shift(S, x2, y2, prec)
            B1_sh = poly2_shift(B1, x2, y2, prec)
            J = s_mul(B1_sh.get((1, 0), 0), S_sh.get((0, 1), 0), prec) ^ s_mul(
                B1_sh.get((0, 1), 0), S_sh.get((1, 0), 0), prec
            )
            esc_details.append((tr, k_sh, l_sh, s_val(S_sh.get((1, 0), 0)), s_val(S_sh.get((0, 1), 0)), s_val(J), crit_add))

    print(f"    Summary: {counts}")
    for d in esc_details:
        print(f"    ESC trial#{d[0]:3d}: k={d[1]}, l={d[2]}, v(Sx)={d[3]}, v(Sy)={d[4]}, v(J)={d[5]} | Additive_at_(1,1)_ball? {d[6]}")


if __name__ == "__main__":
    main()
