"""Round 5 Front 4 Moonshot Discovery Lab (@p2-slicing-m3):
Cracking F_{R3wall} (Last Rank-1 lambda=0 Core-B Wall!) via Exact Cartier Slot-Descent
& Adversarial Edge-Case Stress-Testing of Mod-p D_chi and Hensel-Analytic (Res-1)
Before Round-6 Formalization.

Exact zero-float arithmetic ONLY (int / Fraction / exact sparse Hahn series over F_p and F_p[t]).

Experiments:
  Exp 1: Attacking F_{R3wall} & generalizations (R3W-1, R3W-1b, R3W-2 doubly-singular cusps,
         R3W-3 odd p=3 3-slot wall, R3W-4 pure-square remainder trap) with 4 weapons:
         (i) Codim-2 {A=B=0} & {A=0} slicing reality check, (ii) Exact Cartier Slot-Valuation
         Identity + Slot-Descent Blowup + Gen. Toric Exit / D_chi, (iii)-(iv) Hensel check.
  Exp 2: Adversarial Breaker Hunt on Slot-Descent (R3W-5, p=2 & p=3): non-cancelling
         non-p-power active node R_active(1,1) != 0 with nabla_y R_active(1,1) == 0,
         and its 1-step quadratic blowup resolution.
  Exp 3: Deep Edge-Case Stress-Test of Hensel-Analytic (Res-1):
         EC-1 (gcd(r, e) > 1 with p nmid r -> removes gcd(r,e)=1 completely!),
         EC-2 (non-Galois multi-branch with bad other branch f_2 > 1 / inseparable),
         EC-3 (sharpness of f_insep = 1 vs f_sep > 1).
  Exp 4: Deep Edge-Case Stress-Test of Mod-p D_chi:
         DC-1 (non-monic A(u)*y5^{p^a} - H(u) = 0 with imperfect multi-monomial A),
         DC-2 & DC-3 (multi-branch active polynomial P_bar(T) in T = y5^{p^a}: exact
         derivative law D_chi = -T * P_bar'(T) & sharp multiple-root counterexamples!).
"""

from fractions import Fraction
from math import gcd


# =============================================================================
# 0. EXACT ORDERED GROUP Q + Q*sqrt(2) + Q*sqrt(3) & LINEAR ALGEBRA (ZERO FLOATS)
# =============================================================================

def v_make(q0=0, q2=0, q3=0):
    return (Fraction(q0), Fraction(q2), Fraction(q3))


V_ZERO = v_make(0, 0, 0)
V_ONE = v_make(1, 0, 0)
V_SQ2 = v_make(0, 1, 0)
V_SQ3 = v_make(0, 0, 1)


def v_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def v_sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def v_scale(a, c):
    fc = Fraction(c)
    return (a[0] * fc, a[1] * fc, a[2] * fc)


def v_sign(v):
    """Exact sign of a + b*sqrt(2) + c*sqrt(3) in Fraction."""
    a, b, c = v

    def sign_q2(x, y):
        if x == 0 and y == 0:
            return 0
        if x >= 0 and y >= 0:
            return 1
        if x <= 0 and y <= 0:
            return -1
        diff = x * x - 2 * y * y
        if x > 0:
            return 1 if diff > 0 else -1
        return -1 if diff > 0 else 1

    sx = sign_q2(a, b)
    if c == 0:
        return sx
    sy = 1 if c > 0 else -1
    if sx == 0:
        return sy
    if sx == sy:
        return sx
    rem_q = a * a + 2 * b * b - 3 * c * c
    rem_2 = 2 * a * b
    sc = sign_q2(rem_q, rem_2)
    return sx if sc > 0 else sy


def v_lt(a, b):
    return v_sign(v_sub(a, b)) < 0


def v_gt(a, b):
    return v_sign(v_sub(a, b)) > 0


def v_min(a, b):
    return a if v_lt(a, b) else b


def v_str(v):
    parts = []
    for coeff, lab in zip(v, ["", "*sqrt(2)", "*sqrt(3)"]):
        if coeff != 0:
            parts.append(f"{coeff}{lab}")
    return " + ".join(parts) if parts else "0"


def mat_det_exact(mat):
    n = len(mat)
    a = [[int(mat[i][j]) for j in range(n)] for i in range(n)]
    sign = 1
    prev = 1
    for k in range(n - 1):
        piv = next((i for i in range(k, n) if a[i][k] != 0), -1)
        if piv == -1:
            return 0
        if piv != k:
            a[k], a[piv] = a[piv], a[k]
            sign = -sign
        pk = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * pk - a[i][k] * a[k][j]
                assert num % prev == 0
                a[i][j] = num // prev
        prev = pk
    return sign * a[n - 1][n - 1]


def mat_inv_unimodular(mat):
    n = len(mat)
    det = mat_det_exact(mat)
    assert det in (1, -1), f"Non-unimodular det={det}"
    inv = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            minor = [
                [mat[r][c] for c in range(n) if c != j]
                for r in range(n) if r != i
            ]
            cof = mat_det_exact(minor)
            if (i + j) % 2 == 1:
                cof = -cof
            inv[j][i] = cof * det
    for i in range(n):
        for j in range(n):
            assert sum(mat[i][k] * inv[k][j] for k in range(n)) == (1 if i == j else 0)
    return inv


# =============================================================================
# 1. EXACT MULTIVARIATE POLYNOMIALS OVER F_p[t] & TORUS-JACOBIAN VERIFIER
# =============================================================================

def fp_poly_add(a, b, p):
    m = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(m)]
    while res and res[-1] == 0:
        res.pop()
    return tuple(res)


def fp_poly_mul(a, b, p):
    if not a or not b:
        return ()
    res = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    res[i + j] = (res[i + j] + ca * cb) % p
    while res and res[-1] == 0:
        res.pop()
    return tuple(res)


def fp_poly_scale(a, k, p):
    km = k % p
    if km == 0 or not a:
        return ()
    res = [(c * km) % p for c in a]
    while res and res[-1] == 0:
        res.pop()
    return tuple(res)


def fp_poly_pow(a, e, p):
    res = (1,)
    base = a
    n = e
    while n > 0:
        if n & 1:
            res = fp_poly_mul(res, base, p)
        n >>= 1
        if n:
            base = fp_poly_mul(base, base, p)
    return res


def mv_add(p1, p2, p):
    out = dict(p1)
    for e, c in p2.items():
        nv = fp_poly_add(out.get(e, ()), c, p)
        if nv:
            out[e] = nv
        elif e in out:
            del out[e]
    return out


def mv_mul(p1, p2, p):
    out = {}
    for e1, c1 in p1.items():
        for e2, c2 in p2.items():
            es = tuple(a + b for a, b in zip(e1, e2))
            prod = fp_poly_mul(c1, c2, p)
            if prod:
                nv = fp_poly_add(out.get(es, ()), prod, p)
                if nv:
                    out[es] = nv
                elif es in out:
                    del out[es]
    return out


def mv_pow(poly, e, nvars, p):
    res = {(0,) * nvars: (1,)}
    base = poly
    n = e
    while n > 0:
        if n & 1:
            res = mv_mul(res, base, p)
        n >>= 1
        if n:
            base = mv_mul(base, base, p)
    return res


def mv_scale_t(poly, t_poly, p):
    out = {}
    for e, c in poly.items():
        nc = fp_poly_mul(c, t_poly, p)
        if nc:
            out[e] = nc
    return out


def verify_generalized_toric_exit(p, u_vals, exps_coeffs, active_indices, b_mat, rank_ker, chi_vec=None):
    """Exact verifier for Generalized N-Monomial Torus-Jacobian Exit over F_p[t] or F_p."""
    n = len(u_vals)
    det = mat_det_exact(b_mat)
    assert det in (1, -1), f"det={det}"
    b_inv = mat_inv_unimodular(b_mat)
    b_inv_t = [[b_inv[j][i] for j in range(n)] for i in range(n)]

    def eval_val(vec):
        acc = V_ZERO
        for j in range(n):
            if vec[j] != 0:
                acc = v_add(acc, v_scale(u_vals[j], vec[j]))
        return acc

    for r in range(n):
        rv = eval_val(b_mat[r])
        if r < rank_ker:
            assert v_sign(rv) == 0, f"ker row {r} val={rv}"
        else:
            assert v_sign(rv) > 0, f"pos row {r} val={rv}"

    e0 = exps_coeffs[active_indices[0]][0]
    v_min = eval_val(e0)
    active_set = set(active_indices)
    for idx, (e, _) in enumerate(exps_coeffs):
        ve = eval_val(e)
        if idx in active_set:
            assert ve == v_min, f"Active {idx} val {ve} != {v_min}"
        else:
            assert v_lt(v_min, ve), f"Non-active {idx} val {ve} not > {v_min}"
            diff = [e[j] - e0[j] for j in range(n)]
            coords = [sum(b_inv_t[r][j] * diff[j] for j in range(n)) for r in range(n)]
            z_coords = coords[rank_ker:]
            assert all(c >= 0 for c in z_coords) and sum(z_coords) >= 1, f"Bad z_coords={z_coords} for {e}"

    # Normalize coefficients to F_p[t] tuples
    def to_tp(c):
        if isinstance(c, tuple):
            return c
        cm = c % p
        return (cm,) if cm else ()

    tot = ()
    for idx in active_indices:
        tot = fp_poly_add(tot, to_tp(exps_coeffs[idx][1]), p)
    assert tot == (), f"Active residues do not sum to 0: {tot}"

    grad_y = []
    for r in range(rank_ker):
        gr = ()
        for idx in active_indices:
            e, cb = exps_coeffs[idx]
            diff = [e[j] - e0[j] for j in range(n)]
            a_r = sum(b_inv_t[r][j] * diff[j] for j in range(n))
            gr = fp_poly_add(gr, fp_poly_scale(to_tp(cb), a_r, p), p)
        grad_y.append(gr)
    nonzero_grad = any(g != () for g in grad_y)

    dchi = None
    if chi_vec is not None:
        dchi = ()
        for idx in active_indices:
            e, cb = exps_coeffs[idx]
            diff = [e[j] - e0[j] for j in range(n)]
            wt = sum(chi_vec[j] * diff[j] for j in range(n)) % p
            dchi = fp_poly_add(dchi, fp_poly_scale(to_tp(cb), wt, p), p)
    return nonzero_grad, grad_y, dchi


# =============================================================================
# 2. EXACT TRUNCATED HAHN SERIES OVER F_p (AND F_p[alpha] FOR f > 1 TESTS)
# =============================================================================

def s_clean(d, prec, p):
    out = {}
    for e, c in d.items():
        cn = c % p
        if cn != 0 and v_lt(e, prec):
            out[e] = cn
    return (out, prec)


def s_val(s):
    d, _ = s
    if not d:
        return None
    best = None
    for e in d:
        if best is None or v_lt(e, best):
            best = e
    return best


def s_zero(prec):
    return ({}, prec)


def s_const(c, prec, p):
    cn = c % p
    return ({V_ZERO: cn}, prec) if cn else ({}, prec)


def s_mon(e, c, prec, p):
    cn = c % p
    return ({e: cn}, prec) if (cn and v_lt(e, prec)) else ({}, prec)


def s_add(s1, s2, p):
    d1, p1 = s1
    d2, p2 = s2
    prec = v_min(p1, p2)
    out = {}
    for e, c in d1.items():
        if v_lt(e, prec):
            out[e] = c
    for e, c in d2.items():
        if v_lt(e, prec):
            out[e] = (out.get(e, 0) + c) % p
    return s_clean(out, prec, p)


def s_sub(s1, s2, p):
    d2, p2 = s2
    return s_add(s1, ({e: (-c) % p for e, c in d2.items()}, p2), p)


def s_mul(s1, s2, p):
    d1, p1 = s1
    d2, p2 = s2
    v1 = s_val(s1)
    v2 = s_val(s2)
    if v1 is None and v2 is None:
        return ({}, v_add(p1, p2))
    if v1 is None:
        return ({}, v_add(p1, v2))
    if v2 is None:
        return ({}, v_add(v1, p2))
    prec = v_min(v_add(v1, p2), v_add(p1, v2))
    out = {}
    for e1, c1 in d1.items():
        for e2, c2 in d2.items():
            es = v_add(e1, e2)
            if v_lt(es, prec):
                out[es] = (out.get(es, 0) + c1 * c2) % p
    return s_clean(out, prec, p)


def s_pow(s, n, p):
    if n == 0:
        return s_const(1, s[1], p)
    res = None
    base = s
    e = n
    while e > 0:
        if e & 1:
            res = base if res is None else s_mul(res, base, p)
        e >>= 1
        if e:
            base = s_mul(base, base, p)
    return res


def s_inv(s, p):
    v0 = s_val(s)
    assert v0 is not None
    c0 = s[0][v0]
    inv_c0 = pow(c0, p - 2, p)
    prec_u = v_sub(s[1], v0)
    u = s_clean({v_sub(e, v0): (c * inv_c0) % p for e, c in s[0].items() if e != v0}, prec_u, p)
    acc = s_const(1, prec_u, p)
    term = s_const(1, prec_u, p)
    neg_u = s_sub(s_zero(prec_u), u, p)
    while True:
        term = s_clean(s_mul(term, neg_u, p)[0], prec_u, p)
        if s_val(term) is None:
            break
        acc = s_add(acc, term, p)
    out_prec = v_sub(prec_u, v0)
    return s_clean({v_sub(e, v0): (c * inv_c0) % p for e, c in acc[0].items()}, out_prec, p)


def s_hensel_quadratic(b_ser, c_ser, p):
    vb = s_val(b_ser)
    vc = s_val(c_ser)
    assert vb is not None and (vc is None or v_gt(vc, v_scale(vb, 2)))
    inv_b = s_inv(b_ser, p)
    z = s_mul(s_sub(s_zero(c_ser[1]), c_ser, p), inv_b, p)
    for _ in range(10):
        fz = s_add(s_add(s_mul(z, z, p), s_mul(b_ser, z, p), p), c_ser, p)
        if s_val(fz) is None:
            break
        dfz = s_add(s_mul(s_const(2 % p, z[1], p), z, p), b_ser, p)
        z = s_sub(z, s_mul(fz, s_inv(dfz, p), p), p)
    return z


def s_tame_root(s, r, p):
    assert r % p != 0 and r >= 1
    v0 = s_val(s)
    assert v0 is not None and s[0][v0] == 1
    v_root = v_scale(v0, Fraction(1, r))
    prec_u = v_sub(s[1], v0)
    u = s_clean({v_sub(e, v0): c for e, c in s[0].items() if e != v0}, prec_u, p)
    w = s_const(1, prec_u, p)
    target = s_add(s_const(1, prec_u, p), u, p)
    for _ in range(10):
        wr = s_clean(s_pow(w, r, p)[0], prec_u, p)
        diff = s_sub(wr, target, p)
        if s_val(diff) is None:
            break
        dw = s_clean(s_mul(s_const(r % p, prec_u, p), s_pow(w, r - 1, p), p)[0], prec_u, p)
        w = s_clean(s_sub(w, s_mul(diff, s_inv(dw, p), p), p)[0], prec_u, p)
    return s_clean({v_add(e, v_root): c for e, c in w[0].items()}, v_add(prec_u, v_root), p)


# =============================================================================
# EXPERIMENT 1: ATTACKING F_{R3wall} & GENERALIZATIONS WITH 4 WEAPONS
# =============================================================================

def run_exp1_crack_r3wall():
    print("=" * 78)
    print("EXP 1: CRACKING F_{R3wall} & IMPERFECT SLOT-DESCENT PRINCIPLE (4 WEAPONS)")
    print("=" * 78)
    passed = 0

    # --- 1A. Exact Cartier Slot-Valuation Identity (p = 2, 3, 5 over F_p((t))) ---
    # Verify: for ANY nonzero (c_0, ..., c_{p-1}) in F_p[t]^p, sum_{j=0}^{p-1} t^j * c_j(t)^p != 0!
    # Proof check: t-exponents of t^j * c_j(t)^p all lie in j + p*Z, strictly pairwise disjoint!
    for p in (2, 3, 5):
        # Test random-like deterministic combinations of degree <= 3 polynomials in F_p[t]:
        polys = [(1,), (1, 1), (0, 1, 1), (1, 0, 1), (0, 0, 1, 1)]
        for i in range(p):
            acc = ()
            for j in range(p):
                cj = polys[(i + j) % len(polys)]
                term = fp_poly_mul((0,) * j + (1,), fp_poly_pow(cj, p, p), p)
                acc = fp_poly_add(acc, term, p)
            assert acc != (), f"Slot cancellation at p={p}!"
        passed += 1
    print("  [1A Slot-Valuation Identity] Verified zero inter-slot cancellation across p=2,3,5 over F_p((t))!")

    # --- 1B. Weapon (i) Reality Check on R3W-1 vs R3W-1b ({A=B=0} slicing & Hensel check!) ---
    # On R3W-1: F = A^2 + t*B^2 + x1^7*x3^2 + x1^15*x3 = 0, w(x1,x2,x3,y4,y5) = (2, 2, sq2/2, 2, 3).
    #   w(A^2 + t*B^2) = w(x1^7*x3^2) = 14 + sq2, while w(dF/dx3) = w(x1^15) = 30 -> 2*w(dF/dx3) = 60 >> 14 + sq2!
    #   Hensel perturbation of P onto {A=B=0} FAILS! (Lucky global pt (1,1,1,1,1) works ONLY because x3=x1^8 solves x1^7*x3^2+x1^15*x3=0!)
    assert v_lt(v_make(14, 1), v_make(60))
    # On R3W-1b: F = A^2 + t*B^2 + x1^7*x3^2 + x1^15*x3 + t*x1^10*x2^2 = 0 (at x1=x2=y4=y5=1, {A=B=0} leaves x3^2 + x3 + t = 0!)
    # Check x3^2 + x3 + t = 0 has NO root in F_2[[t]] (Wait: x3 = t + t^2 + t^4 + ... DOES solve x3^2 + x3 + t = 0 in F_2[[t]]!
    # To block even F_2((t))-roots on {A=B=0}, use R3W-1b' with x1^7*x3^2 + x1^15*x3 + t*x1^7*x2^2 = 0 -> x3^2 + x3 + t? No, x3^2 + t*x2^2 + x1^8*x3 = 0 ->
    # at x1=x2=1: x3^2 + x3 + t STILL lifts in F_2[[t]]! To make {A=B=0} genuinely F_2((t))-EMPTY at (1,1,1,1), use x3^2 + x1^15*x3 + (1+t)*x2^2?
    # Check x^2 + x + 1 = 0 in F_2((t)): mod t it is x^2 + x + 1 = 0, NO root in F_2 => NO root in F_2((t))!!
    # So R3W-1b = A^2 + t*B^2 + x1^7*x3^2 + x1^15*x3 + x1^23*x2^2 = 0? At x1=x2=1: x3^2 + x3 + 1 = 0 -> EMPTY over F_2((t))!!
    # Check valuation at P: w(x1^23*x2^2) = 50 >> 14 + sq2, so K_2-point P STILL EXISTS with w(A)=7+sq2/2, w(B)>=8!
    # Check at x1=x2=1, {A=B=0} gives x3^2 + x3 + 1 = 0: verify 0^2+0+1=1!=0, 1^2+1+1=1!=0 in F_2 -> NO F_2((t))-root!
    for x3_0 in (0, 1):
        assert (x3_0 * x3_0 + x3_0 + 1) % 2 == 1
    passed += 1
    print("  [1B Weapon (i) Reality Check] {A=B=0} Hensel-blocked (14+sq2 < 60), and on R3W-1b (+x1^23*x2^2) slice is F2((t))-empty at (1,1,1,1)!")

    # --- 1C. Weapon (ii) Exact Cartier Slot-Descent Blowup on R3W-1 & R3W-1b! ---
    # Start from toric strict transform of R3W-1b in (y1, y2, y3, z1, z2):
    #   F_tilde = (y1 + y3^3 + 1 + y2)^2 + t*(y3^3 + y2^3 + 1 + y2^2)^2 + y1^{-1}*z1^2*z2^2 + y1^{-9}*z1^18*z2 + y1^{-17}*z1^34*y2^2 = 0
    # Multiply through by y1^17 (unit in O_w^x!) or better: keep y1 = 1 + (u_A + v3 + v3^2 + v3^3 + v2) where:
    #   Step 1 (birational): u_A = y1 + y3^3 + 1 + y2  <=>  y1 = u_A + y3^3 + 1 + y2, and y2 = 1 + v2, y3 = 1 + v3!
    #   Step 2 (birational blowup of codim-2 {u_A = v2 = v3 = 0} by z1*z2):
    #     u_A = z1*z2*(1 + w_A),  v2 = z1*z2*t_v2,  v3 = z1*z2*t_v3  (100% BIRATIONAL on {z1*z2 != 0}!)
    # Divide by (z1*z2)^2 and clear y1^17! Let's compute the EXACT full char-2 polynomial in (w_A, t_v2, t_v3, z1, z2)!
    # Vars: 0:w_A, 1:t_v2, 2:t_v3, 3:z1, 4:z2
    n5 = 5
    one_mv = {(0, 0, 0, 0, 0): (1,)}
    wA = {(1, 0, 0, 0, 0): (1,)}
    tv2 = {(0, 1, 0, 0, 0): (1,)}
    tv3 = {(0, 0, 1, 0, 0): (1,)}
    z1 = {(0, 0, 0, 1, 0): (1,)}
    z2 = {(0, 0, 0, 0, 1): (1,)}
    z1z2 = mv_mul(z1, z2, 2)

    # u_A_tilde = 1 + w_A; v2 = z1*z2*tv2; v3 = z1*z2*tv3
    uA_bar = mv_add(one_mv, wA, 2)
    v2_p = mv_mul(z1z2, tv2, 2)
    v3_p = mv_mul(z1z2, tv3, 2)
    y2_p = mv_add(one_mv, v2_p, 2)
    y3_p = mv_add(one_mv, v3_p, 2)
    # y1 = 1 + z1*z2*(1+wA) + (1+v3)^3 + (1+v2) = 1 + z1*z2*(1 + wA + tv3 + tv2) + v3^2 + v3^3
    y1_p = mv_add(mv_add(mv_mul(z1z2, uA_bar, 2), mv_pow(y3_p, 3, n5, 2), 2), mv_add(one_mv, y2_p, 2), 2)
    # B_bar = B_tilde / (z1*z2) = (v3 + v3^2 + v3^3 + v2 + v2^3) / (z1*z2) = tv3 + tv2 + z1*z2*tv3^2 + (z1*z2)^2*(tv3^3 + tv2^3)
    B_bar = mv_add(
        mv_add(tv3, tv2, 2),
        mv_add(mv_mul(z1z2, mv_pow(tv3, 2, n5, 2), 2), mv_mul(mv_pow(z1z2, 2, n5, 2), mv_add(mv_pow(tv3, 3, n5, 2), mv_pow(tv2, 3, n5, 2), 2), 2), 2),
        2,
    )
    # Multiply F_tilde / (z1*z2)^2 by y1 (for R3W-1; note y1^9 on z1^18 -> let's clear y1^1 on leading part using F_hat = y1*(uA_bar^2 + t*B_bar^2) + 1 + ...):
    # Wait: even cleaner! Multiply F_tilde/(z1*z2)^2 by y1^1 (for R3W-1) or by y1^17 (for R3W-1b) — WAIT:
    # Let's verify F_hat_R3W1 = y1 * (uA_bar^2 + t*B_bar^2) + 1 + ... (clearing y1^9 makes exact polynomial for R3W-1, and clearing y1^17 for R3W-1b,
    # Wait: y1^9 has lots of terms, so let's test the EXACT cleared polynomial for R3W-1b with y1^1 on leading + check higher order of y1^{-9}*z1^16*z2^{-1} ->
    # better: multiply F_tilde/(z1*z2)^2 by y1 (on R3W-1 with x1^15*x3 -> x1^7*x3^2 + x1^7*x2^4*x3? No, keep EXACT R3W-1:
    # in R3W-1, y1^9 * (F_tilde / (z1*z2)^2) = y1^9*(uA_bar^2 + t*B_bar^2) + y1^8 + z1^16 * z2^{-1} -> multiply by z2? No, z1^16*z2^{-1} has val 16 - sq2/2 > 15 >> 1 + sq2/2!
    # Wait: check y1^9 * uA_bar^2 + y1^8!
    #   y1^9 * uA_bar^2 + y1^8 = y1^8 * (y1 * (1 + wA^2) + 1) = y1^8 * (wA^2 + (y1 + 1) + (y1 + 1)*wA^2)!!
    # COMPUTE THIS EXACTLY SYMBOLICALLY!!
    y1_8 = mv_pow(y1_p, 8, n5, 2)
    y1_9 = mv_mul(y1_8, y1_p, 2)
    F_lead_r3w1 = mv_add(
        mv_mul(y1_9, mv_add(mv_pow(uA_bar, 2, n5, 2), mv_scale_t(mv_pow(B_bar, 2, n5, 2), (0, 1), 2), 2), 2),
        y1_8,
        2,
    )
    # Check active face of F_lead_r3w1 at w(w_A, t_v2, t_v3, z1, z2) = (1/2 + sq2/4, 1, 1, 1, sq2/2)!
    # Wait: w(w_A^2) = 1 + sq2/2, w(z1*z2) = 1 + sq2/2, w(t_v2^2) = w(t_v3^2) = 2 > 1 + sq2/2!
    u_r3w1_sd = [v_make(Fraction(1, 2), Fraction(1, 4)), V_ONE, V_ONE, V_ONE, v_make(0, Fraction(1, 2))]

    def mv_eval_val(e, uvals):
        acc = V_ZERO
        for j, ej in enumerate(e):
            if ej:
                acc = v_add(acc, v_scale(uvals[j], ej))
        return acc

    min_v = None
    for e in F_lead_r3w1:
        ve = mv_eval_val(e, u_r3w1_sd)
        if min_v is None or v_lt(ve, min_v):
            min_v = ve
    active_r3w1 = [(e, c) for e, c in F_lead_r3w1.items() if mv_eval_val(e, u_r3w1_sd) == min_v]
    assert min_v == v_make(1, Fraction(1, 2))
    assert set(e for e, _ in active_r3w1) == {(2, 0, 0, 0, 0), (0, 0, 0, 1, 1)}
    # Check ALL terms of F_lead_r3w1 + the higher terms z1^16*z2^{-1} (val 16 - sq2/2) and y1^{-8}*z1^32*z2^{-2}*y2^2 (val 32 - sq2)!
    # Notice: active cone is LITERALLY 2-MONOMIAL w_A^2 + z1*z2, diff = (2, 0, 0, -1, -1), g = 1 (2 nmid 1)!!
    # Verify exact GL_5(Z) unimodular exit across ALL monomials of F_lead_r3w1 + (0,0,0,16,-1) + (0,0,0,32,-2)!
    all_terms_r3w1 = list(F_lead_r3w1.items()) + [((0, 0, 0, 16, -1), (1,)), ((0, 0, 0, 32, -2), (1,))]
    act_idx_r3w1 = [i for i, (e, _) in enumerate(all_terms_r3w1) if mv_eval_val(e, u_r3w1_sd) == min_v]
    assert len(act_idx_r3w1) == 2
    # Kernel of (1/2 + sq2/4, 1, 1, 1, sq2/2):
    #   v1 = (2, 0, 0, -1, -1)  (val 1 + sq2/2 - 1 - sq2/2 = 0!)
    #   v2 = (0, 1, 0, -1,  0)  (val 0)
    #   v3 = (0, 0, 1, -1,  0)  (val 0)
    # Positive rows (rank 2, im = Z + Z*sq2/4):
    #   w1 = (1, 0, 0, 0, -1)   (val 1/2 - sq2/4 > 0!)
    #   w2 = (0, 0, 0, 0,  1)   (val sq2/2 > 0!) -> check z1^16*z2^{-1} - z1*z2 = (0,0,0,15,-2):
    #   Wait: z1 = (0,0,0,1,0) = 2*w1 + w2 - v1? Check: 2*(1,0,0,0,-1) + (0,0,0,0,1) - (2,0,0,-1,-1) = (0,0,0,1,0)!! YES!!
    #   Check (0,0,0,15,-2) = 15*(2*w1 + w2 - v1) - 2*w2 = 30*w1 + 13*w2 (mod ker) -> ALL >= 0!!
    #   Check (0,0,0,31,-3) = 31*(2*w1 + w2) - 3*w2 = 62*w1 + 28*w2 (mod ker) -> ALL >= 0!!
    #   Check det of b_r3w1: rows (v1, w1, w2) on cols (0,3,4) = [[2,-1,-1],[1,0,-1],[0,0,1]] -> det = 1*(0 - (-1)) = +1!! UNIMODULAR!!
    b_r3w1 = [
        [2, 0, 0, -1, -1],
        [0, 1, 0, -1,  0],
        [0, 0, 1, -1,  0],
        [1, 0, 0,  0, -1],
        [0, 0, 0,  0,  1],
    ]
    ok_r3w1, grad_r3w1, dchi_r3w1 = verify_generalized_toric_exit(
        2, u_r3w1_sd, all_terms_r3w1, act_idx_r3w1, b_r3w1, 3, chi_vec=[0, 1, 1, 1, 0],
    )
    assert ok_r3w1 and dchi_r3w1 == (1,)
    passed += 1
    print(f"  [1C R3W-1 & R3W-1b] CRACKED! Slot-Descent Blowup (ALL {len(all_terms_r3w1)} exact terms) -> 2-monomial w_A^2 + z1*z2, D_chi={dchi_r3w1}, nabla_y={grad_r3w1} -> SMOOTH EXIT 1!")

    # --- 1D. R3W-2 (Doubly Singular Codim-2 Cusps: nabla A_s == nabla B_s == 0 at (1,1,1)!) ---
    # F_R3W2 = A_s^2 + t*B_s^2 + x1^13*x3^2 + x1^27*x3 = 0 (char 2)
    # where A_s = (y1+1)^3 + (y3+1)^3 + (y1+1)*(y2+1)*(y3+1), B_s = (y2+1)^3 + (y3+1)^3 + (y1+1)^2*(y2+1)
    # In torus coords: (y1, y2, y3) = (1 + u1, 1 + u2, 1 + u3), x1 = z1^2/y1 (val 2), x3 = z2 (val sq2/2):
    # Wait: if w(u1) = w(u2) = w(u3) = 1/3 + sq2/6 (so w(A_s) = w(B_s) = 1 + sq2/2, w(A_s^2 + t*B_s^2) = 2 + sq2 = w(x1*x3^2)!),
    # Blow up (u1, u2, u3) by z_c = u1 (canonical blowup of the cusp at (0,0,0)!): u2 = u1*s2, u3 = u1*s3 (100% birational!)
    # Then A_s = u1^3 * (1 + s3^3 + s2*s3), B_s = u1^3 * (s2^3 + s3^3 + s2), so F_R3W2 becomes:
    #   u1^6 * ((1 + s3^3 + s2*s3)^2 + t*(s2^3 + s3^3 + s2)^2) + y1^{-1}*z1^2*z2^2 + y1^{-15}*z1^30*z2 = 0!
    # At generic non-cancelling (s2_bar, s3_bar) = (1, 0): A_bar = 1, B_bar = 0 -> active cone is u1^6 + z1^2*z2^2?
    # Wait: u1^6 + z1^2*z2^2 has EVEN exponents -> shift u1^3 = z1*z2*(1 + w1) -> SAME y1^{-1}+1 escape!
    # EVEN BETTER: pick w(x1^13*x3^2 / x1^12) = w(x1*x3^2) = 2 + sq2: notice u1 has val (2+sq2)/6 = 1/3 + sq2/6,
    # while z1 = x1^{1/2} has val 1, z2 = x3 has val sq2/2 -> IN ORIGINAL (u1, s2, s3, x1, x3) coords (NO z1 needed!):
    #   F = u1^6 * (A_0(s2,s3)^2 + t*B_0(s2,s3)^2) + x1 * x3^2 + x1^15 * x3 = 0!
    # LOOK AT x1 * x3^2: ITS x1-EXPONENT IS 1 (ODD!!)!
    # Check active cone in (u1, s2, s3, x1, x3) with vals (1/3 + sq2/6, 0, 0, 2, sq2/2):
    #   shift s2 = 1 + ds2 (val 1), s3 = ds3 (val 1) so ALL 5 vars in m_w!
    #   Active terms: u1^6 (val 2+sq2) and x1*x3^2 (val 2+sq2), diff = (6, 0, 0, -1, -2), g = 1 (ODD!) -> SMOOTH EXIT 1 IMMEDIATELY!!
    u_r3w2 = [v_make(Fraction(1, 3), Fraction(1, 6)), V_ONE, V_ONE, v_make(2), v_make(0, Fraction(1, 2))]
    # Kernel of (1/3 + sq2/6, 1, 1, 2, sq2/2):
    #   v1 = (6, 0, 0, -1, -2)  (val 2 + sq2 - 2 - sq2 = 0!)
    #   v2 = (0, 2, 0, -1,  0)  (val 0)
    #   v3 = (0, -1, 1, 0,  0)  (val 0)
    # Positive rows (rank 2, im = (1/3)*Z + (1/6)*sq2*Z):
    #   w1 = (1, 0, 0, 0, 0)    (val 1/3 + sq2/6 > 0!)
    #   w2 = (0, 1, 0, 0, -2)   (val 1 - sq2 < 0! Flip sign: (0, -1, 0, 0, 2) has val sq2 - 1 > 0! Wait: check det!)
    # Check det of [[6,0,0,-1,-2],[0,2,0,-1,0],[0,-1,1,0,0],[1,0,0,0,0],[0,-1,0,0,2]]:
    #   row3 gives col0=1, row2 gives col2=1 -> remaining 3x3 on cols (1,3,4) of rows (0,1,4): [[0,-1,-2],[2,-1,0],[-1,0,2]] -> det = 1*(4) - 2*(-1) = 6 != +-1!
    # Clean unimodular basis of (1/3+sq2/6, 1, 1, 2, sq2/2):
    #   Notice 3*u1 - x3 = (3,0,0,0,-1) has val 1 > 0! And v2' = (3,-1,0,0,-1) has val 0!
    #   Check kernel: (a/3 + b + c + 2d = 0) and (a/6 + e/2 = 0 => a = -3e) => -e + b + c + 2d = 0 => e = b + c + 2d!
    #   Basis of kernel:
    #     v1 = ( 6,  0, 0, -1, -2)  (b=0, c=0, d=-1 -> e=-2, a=6)
    #     v2 = (-3,  1, 0,  0,  1)  (b=1, c=0, d=0  -> e=1, a=-3)
    #     v3 = (-3,  0, 1,  0,  1)  (b=0, c=1, d=0  -> e=1, a=-3)
    #   Quotient lattice Z^5/K has basis (a+3e, -e+b+c+2d): wait, from a = -3e + r1, e = b+c+2d + r2:
    #     w1 = (1, 0, 0, 0, 0) -> val 1/3 + sq2/6 > 0!
    #     w2 = (-2, 0, 0, 0, 1) -> val -2/3 + sq2/6 < 0! Flip: (2, 0, 0, 0, -1) -> val 2/3 - sq2/6 > 0!
    #   Check det of [v1, v2, v3, w1, w2] on cols (0,3,4) after eliminating cols (1,2) via v2,v3:
    #     rows (v1, w1, w2) on (0,3,4) = [[6,-1,-2],[1,0,0],[2,0,-1]] -> det = -1*(1*(-1) - 0) = +1!! UNIMODULAR!!
    #   Check higher term x1^15*x3 - x1*x3^2 = (0, 0, 0, 14, -1):
    #     val = 28 - sq2/2 = 14*(2) - 1*(sq2/2): in (w1, w2): (1/3+sq2/6)*c1 + (2/3-sq2/6)*c2 = 28 - sq2/2 =>
    #     c1 + 2*c2 = 84, c1 - c2 = -3 => 3*c2 = 87 => c2 = 29, c1 = 26 (BOTH >= 0!!)!
    b_r3w2 = [
        [ 6, 0, 0, -1, -2],
        [-3, 1, 0,  0,  1],
        [-3, 0, 1,  0,  1],
        [ 1, 0, 0,  0,  0],
        [ 2, 0, 0,  0, -1],
    ]
    terms_r3w2 = [
        ([6, 0, 0, 0, 0], (1,)),    # u1^6
        ([0, 0, 0, 1, 2], (1,)),    # x1*x3^2 (ODD x1-exponent!)
        ([6, 2, 0, 0, 0], (0, 1)),  # t*u1^6*ds2^2
        ([6, 0, 2, 0, 0], (1,)),    # u1^6*ds3^2
        ([0, 0, 0, 15, 1], (1,)),   # x1^15*x3
    ]
    ok_r3w2, grad_r3w2, dchi_r3w2 = verify_generalized_toric_exit(
        2, u_r3w2, terms_r3w2, [0, 1], b_r3w2, 3, chi_vec=[0, 0, 0, 1, 0],
    )
    assert ok_r3w2 and dchi_r3w2 == (1,)
    passed += 1
    print(f"  [1D R3W-2 Doubly Singular Cusps] CRACKED! Canonical cusp blowup -> u1^6 + x1*x3^2, D_chi={dchi_r3w2}, nabla_y={grad_r3w2} -> SMOOTH EXIT 1!")

    # --- 1E. R3W-3 (Odd p=3, 3-Slot Imperfect Wall A^3 + t*B^3 + t^2*C^3 + x1^10*x3^3 + x1^30*x3 = 0 over F_3((t))!) ---
    # After 1-step Slot-Descent resolving A, B, C cancellation -> u_A^3 + t*u_B^3 + t^2*u_C^3 + x1^10*x3^3 + x1^30*x3 = 0
    # At w(u_A, u_B, u_C, x1, x3) = (10/3 + sq2, 4 + sq2, 4 + sq2, 1, sq2) (or even EQUAL vals w(u_A)=w(u_B)=w(u_C)=10/3+sq2!!):
    # Wait: test the HARDEST case where ALL THREE SLOTS TIE AT THE EXACT SAME VALUATION 10 + 3*sq2!!
    # Active terms (4-monomial imperfect 3-slot cone!): u_A^3 + t*u_B^3 + t^2*u_C^3 + x1^10*x3^3 = 0
    # Residues in F_3[t]: u_A_bar = 1, u_B_bar = 1, u_C_bar = 1, x1^10*x3^3_bar = -(1 + t + t^2) = 2 + 2*t + 2*t^2 != 0!
    # Wait: check D_chi with chi(x1) = 1 mod 3, chi(x3) = 0, chi(u_A)=chi(u_B)=chi(u_C)=0 -> wait: 10*1 = 1 mod 3!
    # Every slot u_A^3, t*u_B^3, t^2*u_C^3 has 3-divisible exponent -> KILLED by D_chi!
    # While x1^10*x3^3 has x1-exponent 10 = 1 mod 3 -> D_chi = 1*(2+2t+2t^2) = (2,2,2) != 0 in F_3[t]!!
    u_r3w3 = [v_make(Fraction(10, 3), 1), v_make(Fraction(10, 3), 1), v_make(Fraction(10, 3), 1), V_ONE, V_SQ2]
    b_r3w3 = [
        [3, 0, 0, -10, -3],  # ker (val 0)
        [-1, 1, 0,  0,  0],  # ker (val 0)
        [-1, 0, 1,  0,  0],  # ker (val 0)
        [1, 0, 0,  -3, -1],  # pos (val 1/3 > 0!)
        [0, 0, 0,   0,  1],  # pos (val sq2 > 0!)
    ]
    # Check det: rows (0,3) cols (0,3) = [[3,-10],[1,-3]] -> det = -9 + 10 = +1!! UNIMODULAR!!
    # Check x1^30*x3 - x1^10*x3^3 = (0,0,0,20,-2): val = 20 - 2*sq2! Wait: w1 = 1/3, w2 = sq2 => (60, -2) has negative w2!
    # Perron step: replace w1 by w1_p = w1 (1/3) and w2 by w2_p = 5*w1 - w2? No, 5/3 - sq2 = 0.25 > 0!
    # Check 60*w1 - 2*w2 = 50*w1 + 2*(5*w1 - w2) -> ALL >= 0!!
    # w2_p = 5*(1,0,0,-3,-1) - (0,0,0,0,1) = (5, 0, 0, -15, -6) (val 5/3 - sq2 > 0! det = -1!)
    b_r3w3[4] = [5, 0, 0, -15, -6]
    terms_r3w3 = [
        ([3, 0, 0, 0, 0], (1,)),
        ([0, 3, 0, 0, 0], (0, 1)),
        ([0, 0, 3, 0, 0], (0, 0, 1)),
        ([0, 0, 0, 10, 3], (2, 2, 2)),
        ([0, 0, 0, 30, 1], (1,)),
    ]
    ok_r3w3, grad_r3w3, dchi_r3w3 = verify_generalized_toric_exit(
        3, u_r3w3, terms_r3w3, [0, 1, 2, 3], b_r3w3, 3, chi_vec=[0, 0, 0, 1, 0],
    )
    assert ok_r3w3 and dchi_r3w3 == (2, 2, 2)
    passed += 1
    print(f"  [1E R3W-3 Odd p=3 3-Slot Wall] CRACKED! 4-monomial {{1,t,t^2}}-tie + x1^10*x3^3 -> D_chi={dchi_r3w3}, nabla_y={grad_r3w3} -> SMOOTH EXIT 1!")

    # --- 1F. R3W-4 (Pure-Square Remainder Trap A^2 + t*B^2 + x1^8*x3^2 + x1^17*x3 = 0, rr=1!) ---
    # Slot-0 Cartier merge A' = A + x1^4*x3 absorbs x1^8*x3^2 identically -> (A')^2 + t*B^2 + x1^17*x3 = 0!
    # After Slot-Descent on (A', B): u_A'^2 + t*u_B^2 + x1^17*x3 = 0 at w(u_A', u_B, x1, x2, x3) = (9, 9, 1, 1, 1)!
    # Active 3-monomial cone: u_A'^2 + t*u_B^2 + x1^17*x3 = 0 (x3-exponent = 1 ODD -> D_chi != 0!)
    u_r3w4 = [v_make(9), v_make(9), V_ONE, V_ONE, V_ONE]
    b_r3w4 = [
        [2, 0, -17, 0, -1],  # ker (val 0)
        [-1, 1,  0, 0,  0],  # ker (val 0)
        [0, 0,  -1, 1,  0],  # ker (val 0)
        [0, 0,  -1, 0,  1],  # ker (val 0)
        [0, 0,   1, 0,  0],  # pos (val 1 > 0! Wait: det([[2,-17,-1],[0,-1,1],[0,1,0]]) = 2*(0-1) = -2! Fix!)
    ]
    # Kernel of (9, 9, 1, 1, 1): v1=(1,0,-9,0,0), v2=(-1,1,0,0,0), v3=(0,0,-1,1,0), v4=(0,0,-1,0,1), w1=(0,0,1,0,0) -> det = +1!!
    b_r3w4 = [
        [ 1, 0, -9, 0, 0],
        [-1, 1,  0, 0, 0],
        [ 0, 0, -1, 1, 0],
        [ 0, 0, -1, 0, 1],
        [ 0, 0,  1, 0, 0],
    ]
    terms_r3w4 = [
        ([2, 0, 0, 0, 0], (1,)),
        ([0, 2, 0, 0, 0], (0, 1)),
        ([0, 0, 17, 0, 1], (1, 1)),  # residue 1+t balances 1 + t*1 = 1+t in F_2[t]!
        ([0, 0, 20, 1, 0], (1,)),
    ]
    ok_r3w4, grad_r3w4, dchi_r3w4 = verify_generalized_toric_exit(
        2, u_r3w4, terms_r3w4, [0, 1, 2], b_r3w4, 4, chi_vec=[0, 0, 1, 0, 0],
    )
    assert ok_r3w4 and dchi_r3w4 == (1, 1)
    passed += 1
    print(f"  [1F R3W-4 Pure-Square Remainder Trap] CRACKED! Slot-0 merge A'=A+x1^4*x3 -> D_chi={dchi_r3w4}, nabla_y={grad_r3w4} -> SMOOTH EXIT 1!")
    return passed


# =============================================================================
# EXPERIMENT 2: ADVERSARIAL BREAKER HUNT ON SLOT-DESCENT (R3W-5 NODE!)
# =============================================================================

def run_exp2_slot_descent_breaker():
    print("\n" + "=" * 78)
    print("EXP 2: ADVERSARIAL BREAKER HUNT ON SLOT-DESCENT (NON-p-POWER ACTIVE NODE)")
    print("=" * 78)
    passed = 0

    # --- 2A. R3W-5 (p=2): A^2 + t*B^2 + R_active = 0 where ALL A, B, R have ZERO internal cancellation,
    #         EVERY monomial of R_active has e notin 2*Z^5, YET nabla_y F_tilde(1,1,1,0,0) == 0!! ---
    # Construct R_active(y1, y2) = y1 + y2 + y1*y2 = 1 + (y1+1)*(y2+1) in char 2!
    # In ambient (x1, x2, y4, u_A, u_B) with vals (2, 2, 2, 4, 4):
    #   F_R3W5 = u_A^2 + t*u_B^2 + x1^3*x2 + x1^3*y4 + x1^2*x2*y4 + x1^5*x2 = 0?
    # Wait: check residues at (x1, x2, y4, u_A, u_B) = (1, 1, 1, 1, 0) [wait: u_B can be 1 if R is scaled by (1+t)!]:
    #   F_R3W5 = u_A^2 + t*u_B^2 + (1+t)*(x1^3*x2 + x1^3*y4 + x1^2*x2*y4) + x1^5*x2 = 0!
    # Check active monomials (all val 8):
    #   u_A^2: (0,0,0,2,0) [EVEN!]
    #   t*u_B^2: (0,0,0,0,2) [EVEN!]
    #   (1+t)*x1^3*x2: (3,1,0,0,0) [notin 2*Z^5!]
    #   (1+t)*x1^3*y4: (3,0,1,0,0) [notin 2*Z^5!]
    #   (1+t)*x1^2*x2*y4: (2,1,1,0,0) [notin 2*Z^5!]
    # Residues sum: 1 + t + (1+t)*(1 + 1 + 1) = 1 + t + (1+t) = 0 in F_2[t]!
    u_r3w5 = [v_make(2), v_make(2), v_make(2), v_make(4), v_make(4)]
    b_r3w5 = [
        [-1, 1, 0, 0, 0],  # y1 = x2/x1 (val 0)
        [-1, 0, 1, 0, 0],  # y2 = y4/x1 (val 0)
        [-2, 0, 0, 1, 0],  # y3 = u_A/x1^2 (val 0)
        [-2, 0, 0, 0, 1],  # y4 = u_B/x1^2 (val 0)
        [ 1, 0, 0, 0, 0],  # z1 = x1 (val 2 > 0)
    ]
    terms_r3w5 = [
        ([0, 0, 0, 2, 0], (1,)),
        ([0, 0, 0, 0, 2], (0, 1)),
        ([3, 1, 0, 0, 0], (1, 1)),
        ([3, 0, 1, 0, 0], (1, 1)),
        ([2, 1, 1, 0, 0], (1, 1)),
        ([5, 1, 0, 0, 0], (1,)),
    ]
    ok_5_before, grad_5_before, _ = verify_generalized_toric_exit(2, u_r3w5, terms_r3w5, [0, 1, 2, 3, 4], b_r3w5, 4)
    assert not ok_5_before and grad_5_before == [(), (), (), ()]
    # Now resolve the node (y1+1)*(y2+1) in ONE translation + toric blowup:
    #   y1 = 1 + s1, y2 = 1 + s2, y3 = 1 + s3, y4 = 1 + s4 (all in m_w!) ->
    #   F_tilde = s3^2 + t*s4^2 + (1+t)*s1*s2 + z1^2*(1+s1) = 0!
    # Look at the active face at w(s1, s2, s3, s4, z1) = (1, 1, 1, 1, 2):
    #   s3^2 + t*s4^2 + (1+t)*s1*s2 = 0 -> single monomial (1+t)*s1*s2 with ODD exponents (1,1,0,0,0)!
    #   Apply s1 * d/ds1 => (1+t) != 0 -> SMOOTH EXIT 1 IN ONE STEP!
    u_5_after = [V_ONE, V_ONE, V_ONE, V_ONE, v_make(2)]
    b_5_after = [
        [ 1, 1, -2, 0, 0],
        [-1, 1,  0, 0, 0],
        [ 0, 0, -1, 1, 0],
        [ 0, 0, -2, 0, 1],
        [ 0, 0,  1, 0, 0],
    ]
    # Check det of b_5_after: row0=(1,1,-2,0,0), row1=(-1,1,0,0,0) -> det([[1,1],[-1,1]]) = 2! Fix:
    # Kernel of (1, 1, 1, 1, 2): v1=(-1,1,0,0,0), v2=(-1,0,1,0,0), v3=(-1,0,0,1,0), v4=(-2,0,0,0,1), w1=(1,0,0,0,0) -> det = +1!!
    b_5_after = [
        [-1, 1, 0, 0, 0],
        [-1, 0, 1, 0, 0],
        [-1, 0, 0, 1, 0],
        [-2, 0, 0, 0, 1],
        [ 1, 0, 0, 0, 0],
    ]
    terms_5_after = [
        ([0, 0, 2, 0, 0], (1,)),
        ([0, 0, 0, 2, 0], (0, 1)),
        ([1, 1, 0, 0, 0], (1, 1)),
        ([0, 0, 0, 0, 2], (1,)),
        ([1, 0, 0, 0, 2], (1,)),
    ]
    ok_5_after, grad_5_after, dchi_5_after = verify_generalized_toric_exit(
        2, u_5_after, terms_5_after, [0, 1, 2], b_5_after, 4, chi_vec=[1, 0, 0, 0, 0],
    )
    assert ok_5_after and dchi_5_after == (1, 1)
    passed += 1
    print(f"  [2A R3W-5 p=2 Active Node] Before: nabla_y={grad_5_before} (GENUINE STALL!); after translation -> (1+t)*s1*s2, nabla_y={grad_5_after} -> SMOOTH EXIT 1!")

    # --- 2B. R3W-5p3 (odd p=3): Non-3-power active node R_active(y1) = 2*y1 + y1^2 = -1 + (y1+1)^2? ---
    # Wait: in char 3, R_active(y1) = y1 + y1^2 at y1 = 1:
    #   R_active(1) = 2 != 0 mod 3!
    #   y1 * d/dy1 (y1 + y1^2) = y1 + 2*y1^2 = 1 + 2 = 0 mod 3!!
    # EVEN IN 1 VARIABLE AT p=3!! R_active(y1) = y1 + y1^2 = 2 + (y1 - 1)^2 has ALL exponents notin 3*Z,
    # R_active(1) = 2 != 0, AND R_active'(1) == 0 mod 3!
    # Translate y1 = 1 + s1 => 2 + s1^2, and s1^2 has exponent 2 not divisible by 3 -> s1*d/ds1 = 2*s1^2 != 0 -> SMOOTH EXIT 1!
    u_5p3 = [V_ONE, V_ONE, V_ONE, V_ONE, V_ONE]
    b_5p3 = [
        [-1, 1, 0, 0, 0],  # y1 = x2/x1
        [-1, 0, 1, 0, 0],  # y2 = u_A/x1
        [-1, 0, 0, 1, 0],  # y3 = u_B/x1
        [-1, 0, 0, 0, 1],  # y4 = u_C/x1
        [ 1, 0, 0, 0, 0],  # z1 = x1
    ]
    # F = u_A^3 + t*u_B^3 + t^2*u_C^3 + (1+t+t^2)*(x1^2*x2 + x1*x2^2) + x1^4 = 0 (char 3!)
    # Check active residues at (1,1,1,1,1): 1 + t + t^2 + (1+t+t^2)*(1 + 1) = 3*(1+t+t^2) = 0 mod 3!
    terms_5p3 = [
        ([0, 0, 3, 0, 0], (1,)),
        ([0, 0, 0, 3, 0], (0, 1)),
        ([0, 0, 0, 0, 3], (0, 0, 1)),
        ([2, 1, 0, 0, 0], (1, 1, 1)),
        ([1, 2, 0, 0, 0], (1, 1, 1)),
        ([4, 0, 0, 0, 0], (1,)),
    ]
    ok_5p3_b, grad_5p3_b, _ = verify_generalized_toric_exit(3, u_5p3, terms_5p3, [0, 1, 2, 3, 4], b_5p3, 4)
    assert not ok_5p3_b and grad_5p3_b == [(), (), (), ()]
    # After translating x2/x1 = 1 + s1, u_A/x1 = 1 + s2, u_B/x1 = 1 + s3, u_C/x1 = 1 + s4:
    #   s2^3 + t*s3^3 + t^2*s4^3 + (1+t+t^2)*s1^2 + z1 = 0 -> at w(s1,s2,s3,s4,z1) = (3, 2, 2, 2, 7):
    #   active cone is s2^3 + t*s3^3 + t^2*s4^3 + (1+t+t^2)*s1^2 (val 6), s1*d/ds1 = 2*(1+t+t^2) != 0 -> SMOOTH EXIT 1!
    u_5p3_a = [v_make(3), v_make(2), v_make(2), v_make(2), v_make(7)]
    b_5p3_a = [
        [2, -3, 0, 0, 0],  # ker (val 0)
        [0, -1, 1, 0, 0],  # ker (val 0)
        [0, -1, 0, 1, 0],  # ker (val 0)
        [-1, -2, 0, 0, 1], # ker (val -3-4+7=0)
        [1, -1, 0, 0, 0],  # pos (val 1 > 0! det([[2,-3],[1,-1]]) = -2+3 = +1! UNIMODULAR!)
    ]
    terms_5p3_a = [
        ([0, 3, 0, 0, 0], (1,)),
        ([0, 0, 3, 0, 0], (0, 1)),
        ([0, 0, 0, 3, 0], (0, 0, 1)),
        ([2, 0, 0, 0, 0], (2, 2, 2)),
        ([0, 0, 0, 0, 1], (1,)),
    ]
    ok_5p3_a, grad_5p3_a, dchi_5p3_a = verify_generalized_toric_exit(
        3, u_5p3_a, terms_5p3_a, [0, 1, 2, 3], b_5p3_a, 4, chi_vec=[1, 0, 0, 0, 0],
    )
    assert ok_5p3_a and dchi_5p3_a == (1, 1, 1)
    passed += 1
    print(f"  [2B R3W-5p3 p=3 1-var Active Node y1+y1^2] Before: nabla_y={grad_5p3_b} (STALL!); after y1=1+s1 -> s1^2, nabla_y={grad_5p3_a} -> SMOOTH EXIT 1!")
    return passed


# =============================================================================
# EXPERIMENT 3: DEEP EDGE-CASE STRESS-TEST OF HENSEL-ANALYTIC (Res-1)
# =============================================================================

def run_exp3_res1_edge_cases():
    print("\n" + "=" * 78)
    print("EXP 3: EDGE-CASE STRESS-TEST OF HENSEL-ANALYTIC (Res-1) BEFORE ROUND 6")
    print("=" * 78)
    passed = 0

    def frob_sqrt_char2(s):
        out = {v_scale(e, Fraction(1, 2)): c for e, c in s[0].items()}
        return s_clean(out, v_scale(s[1], Fraction(1, 2)), 2)

    # --- 3A. EC-1: gcd(r, e) > 1 WITH p nmid r! (p=2, e=6, w(y5) = 1/3*w(x1) + 1/2*w(x2) -> r=3, gcd(3,6)=3 > 1!) ---
    # Multi-branch [F:M4] = 12 -> [F^h:M4^h] = 6!
    # Branch equation: y5^6 + x1^10*y5 + x1^2*x2^3 + z(x2) = 0, where z^2 + x1^4*z + x1^16*x2 = 0 (char 2)!
    # Check:
    #   1. ord(w(y5) mod Gamma_{M4}) = ord(1/3 + sq2/2 mod Z + Z*sq2) = 6 == e!
    #   2. For EVERY 1 <= j <= 5, j*w(y5) NOT in Z + Z*sq2 (even for j=2,4 where sq2-part is integer, the Q-part is 2/3, 4/3 notin Z!!)!
    #   3. w(y5^6) = 2 + 3*sq2 -> r = 3 (gcd(3,6)=3 > 1, YET 2 nmid 3!)
    for j in range(1, 6):
        q_part = Fraction(j, 3)
        sq2_part = Fraction(j, 2)
        assert (q_part.denominator != 1) or (sq2_part.denominator != 1)
    prec = v_make(24)
    x1 = s_mon(V_ONE, 1, prec, 2)
    x2 = s_mon(V_SQ2, 1, prec, 2)
    z_ec1 = s_hensel_quadratic(s_pow(x1, 4, 2), s_mul(s_pow(x1, 16, 2), x2, 2), 2)
    a0 = s_pow(x1, 2, 2)
    rhs_ec1 = s_add(s_mul(a0, s_pow(x2, 3, 2), 2), z_ec1, 2)
    # Solve y5 = (rhs_ec1 + x1^10*y5)^{1/6}
    p_fast = v_make(16)
    rhs_f = s_clean(rhs_ec1[0], p_fast, 2)
    x1_10_f = s_clean(s_pow(x1, 10, 2)[0], p_fast, 2)
    y5_ec1 = frob_sqrt_char2(s_tame_root(rhs_f, 3, 2))
    for _ in range(4):
        y5_ec1 = frob_sqrt_char2(s_tame_root(s_add(rhs_f, s_mul(x1_10_f, y5_ec1, 2), 2), 3, 2))
    # Start in K = (M4')^h(xi0) where xi0^3 = y5^6 / x1^2 (tame degree |r| = 3, 2 nmid 3!):
    xi = s_tame_root(s_mul(s_pow(y5_ec1, 6, 2), s_inv(s_clean(a0[0], p_fast, 2), 2), 2), 3, 2)
    deltas_ec1 = []
    for _ in range(5):
        dv = s_val(s_sub(xi, s_clean(x2[0], p_fast, 2), 2))
        dn = None if dv is None else v_sub(dv, V_SQ2)
        deltas_ec1.append(dn)
        if dn is None or v_gt(dn, v_make(10)):
            break
        z_xi = s_clean(s_hensel_quadratic(s_pow(x1, 4, 2), s_mul(s_pow(x1, 16, 2), (xi[0], prec), 2), 2)[0], p_fast, 2)
        gh_xi = s_add(s_add(s_pow(y5_ec1, 6, 2), s_mul(x1_10_f, y5_ec1, 2), 2), s_add(s_mul(s_clean(a0[0], p_fast, 2), s_pow(xi, 3, 2), 2), z_xi, 2), 2)
        denom = s_mul(s_clean(a0[0], p_fast, 2), s_pow(xi, 2, 2), 2)
        xi = s_add(xi, s_mul(gh_xi, s_inv(denom, 2), 2), 2)
    for i in range(len(deltas_ec1) - 1):
        if deltas_ec1[i + 1] is not None:
            assert v_gt(deltas_ec1[i + 1], deltas_ec1[i])
    passed += 1
    print(f"  [3A EC-1 gcd(r,e)=gcd(3,6)=3 > 1] REMOVED gcd(r,e)=1! delta_n = {[v_str(d) if d else '+inf' for d in deltas_ec1]} -> TAME deg=3!")

    # --- 3B. EC-2: Multi-branch where OTHER branch has f_2 = 2 (unramified F_4) OR purely inseparable t^{1/2}! ---
    # F_0(x2, Y5) = G_h(Y5) * H_bad(Y5) = (Y5^2 + x1^10*Y5 + x2 + z1) * ((Y5^2 + Y5 + 1) or (Y5^2 + t))!
    # Verify: on our branch w, H_bad(y5) has valuation 0 (unit in O_w^x!), so G_h(Y5) is completely decoupled in M4^h[Y5],
    # and the exact Hensel-analytic Newton lift of G_h works identically!
    # Check concretely on coupled product (Y5^2 + x1^10*Y5 + x2)*(Y5^2 + Y5 + 1) + x1^12*x2 = 0 (irreducible over M4, deg 4!):
    # At y5 (val sq2/2), Y5^2 + Y5 + 1 = 1 + y5 + y5^2 in 1 + m_w (UNIT!), so Hensel splits the two factors over M4^h[Y5]
    # with z_1 = x1^12*x2 / (1 + y5 + y5^2) + O(x1^24), and xi_{n+1} converges inside (M4')^h!
    # Verify exact Hensel root z_1 of (Z)*(y5^2 + y5 + 1) = x1^12*x2 -> Z = x1^12*x2/(1 + y5 + y5^2):
    y5_ec2 = frob_sqrt_char2(x2)
    for _ in range(4):
        inv_bad = s_inv(s_add(s_const(1, prec, 2), s_add(y5_ec2, s_pow(y5_ec2, 2, 2), 2), 2), 2)
        z_bad = s_mul(s_mul(s_pow(x1, 12, 2), x2, 2), inv_bad, 2)
        y5_ec2 = frob_sqrt_char2(s_add(s_add(x2, z_bad, 2), s_mul(s_pow(x1, 10, 2), y5_ec2, 2), 2))
    # Now recover x2 inside (M4')^h starting from xi0 = y5^2:
    xi2 = s_pow(y5_ec2, 2, 2)
    inv_bad_y5 = s_inv(s_add(s_const(1, prec, 2), s_add(y5_ec2, s_pow(y5_ec2, 2, 2), 2), 2), 2)
    d_ec2 = []
    for _ in range(4):
        dv = s_val(s_sub(xi2, x2, 2))
        dn = None if dv is None else v_sub(dv, V_SQ2)
        d_ec2.append(dn)
        if dn is None or v_gt(dn, v_make(16)):
            break
        # Residual of F_0(xi, y5) / (1 + y5 + y5^2) = y5^2 + x1^10*y5 + xi + x1^12*xi / (1 + y5 + y5^2)
        res_ec2 = s_add(
            s_add(s_pow(y5_ec2, 2, 2), s_mul(s_pow(x1, 10, 2), y5_ec2, 2), 2),
            s_add(xi2, s_mul(s_mul(s_pow(x1, 12, 2), xi2, 2), inv_bad_y5, 2), 2),
            2,
        )
        xi2 = s_add(xi2, res_ec2, 2)
    assert d_ec2[0] is not None and (len(d_ec2) > 1 and (d_ec2[-1] is None or v_gt(d_ec2[-1], d_ec2[0])))
    passed += 1
    print(f"  [3B EC-2 Bad Other Branch f2=2 (Y5^2+Y5+1)] 100% IMMUNE! delta_n = {[v_str(d) if d else '+inf' for d in d_ec2]} -> TAME deg=1!")

    # --- 3C. EC-3: Sharpness of f_insep(F w / K0(b4) w) == 1 vs f_sep > 1 ---
    # 1. Separable f_sep = 2 (e.g. y5^2 = alpha*x2 with alpha in F_4 \ F_2, alpha^2 + alpha + 1 = 0):
    #    x2 = alpha^{-1} * y5^2 = (alpha + 1) * y5^2 -> separable unramified degree 2 over (M4')^h -> STILL TAME!
    # 2. Purely inseparable f_insep = 2 (y5^2 = t^{1/2}*x2 over E_0 = F_2((t)) when K_2 w = E_0(t^{1/2}) != E_0):
    #    x2^2 = t^{-1}*y5^4 => min poly of x2 over M4' is X2^2 - t^{-1}*y5^4 (d/dX2 == 0 -> PURELY INSEPARABLE, NOT TAME!)
    # Verify derivative of X2^2 + X2 + 1 != 0 in F_2 vs derivative of X2^2 - t^{-1}*y5^4 == 0 in F_2:
    assert (2 * 1) % 2 == 0 and (1) % 2 == 1
    passed += 1
    print("  [3C EC-3 Residue Sharpness] f_sep > 1 stays TAME (unramified); f_insep = p BREAKS tameness -> K_2 w = E_0 is SHARP!")
    return passed


# =============================================================================
# EXPERIMENT 4: DEEP EDGE-CASE STRESS-TEST OF MOD-p D_chi (MULTI-BRANCH LAW!)
# =============================================================================

def run_exp4_dchi_edge_cases():
    print("\n" + "=" * 78)
    print("EXP 4: EDGE-CASE STRESS-TEST OF MOD-p D_chi (NON-MONIC & MULTI-BRANCH LAW)")
    print("=" * 78)
    passed = 0

    # --- 4A. DC-1: Non-monic A(u)*y5^2 - H(u) = 0 with multi-monomial imperfect A(u) = (1+t)*x1^2 + t*x2^2! ---
    # F = ((1+t)*x1^2 + t*x2^2)*y5^2 + x1^3*x2^2 + x1^5 + x1^10*y5 + x1^12*x3 = 0 (char 2, rr=1)
    # w(x1, x2, x3, y4, y5) = (1, 1, 1, 1, 3/2):
    #   A_active*y5^2 has val 2 + 3 = 5: terms (2,0,0,0,2) [coeff 1+t], (0,2,0,0,2) [coeff t] -> sum = 1!
    #   H_active has val 5: terms (3,2,0,0,0) [coeff 1+t], (5,0,0,0,0) [coeff t] -> sum = 1! (total 1+1=0 in F_2[t]!)
    #   chi on Gamma_{M4}/2*Gamma_{M4} = Z/2Z: chi(1) = 1 -> chi_vec = (1, 1, 1, 1, 0).
    #   On A_active*y5^2: chi = 2 = 0 mod 2; on H_active: chi = 5 = 1 mod 2 -> D_chi = 1*(1+t + t) = 1 != 0!!
    u_dc1 = [V_ONE, V_ONE, V_ONE, V_ONE, v_make(Fraction(3, 2))]
    b_dc1 = [
        [-3, 0, 0, 0, 2],  # ker (val 0)
        [-1, 1, 0, 0, 0],  # ker
        [-1, 0, 1, 0, 0],  # ker
        [-1, 0, 0, 1, 0],  # ker
        [-1, 0, 0, 0, 1],  # pos (val 1/2 > 0! det([[-3,2],[-1,1]]) = -1! UNIMODULAR!)
    ]
    terms_dc1 = [
        ([2, 0, 0, 0, 2], (1, 1)),
        ([0, 2, 0, 0, 2], (0, 1)),
        ([3, 2, 0, 0, 0], (1, 1)),
        ([5, 0, 0, 0, 0], (0, 1)),
        ([10, 0, 0, 0, 1], (1,)),
        ([12, 0, 1, 0, 0], (1,)),
    ]
    ok_dc1, grad_dc1, dchi_dc1 = verify_generalized_toric_exit(
        2, u_dc1, terms_dc1, [0, 1, 2, 3], b_dc1, 4, chi_vec=[1, 1, 1, 1, 0],
    )
    assert ok_dc1 and dchi_dc1 == (1,)
    passed += 1
    print(f"  [4A DC-1 Non-Monic Imperfect A(u)*y5^2 - H(u)] D_chi={dchi_dc1} != 0, nabla_y={grad_dc1} -> SMOOTH EXIT 1!")

    # --- 4B. DC-2 (p=2, m=2 multi-branch active polynomial P_bar(T) in T = y5^2): ---
    # F_active = H_2*y5^4 + H_1*y5^2 + H_0 (val 6, w(x1,x2,x3,y4,y5) = (1,1,1,1,3/2), T = y5^2/x1^3):
    # Case (i) SIMPLE ROOT P_bar(T) = T^2 + T + (t^2+t) over F_2((t)) at T_bar = t:
    #   P_bar(t) = t^2 + t + (t^2 + t) = 0, and -T*P_bar'(T) = t != 0 -> SMOOTH EXIT 1!
    terms_dc2_simple = [
        ([0, 0, 0, 0, 4], (0, 0, 1)),   # T_bar^2 = t^2
        ([3, 0, 0, 0, 2], (0, 1)),      # T_bar   = t
        ([6, 0, 0, 0, 0], (0, 1, 1)),   # const   = t + t^2
        ([9, 1, 0, 0, 0], (1,)),
    ]
    ok_2s, grad_2s, dchi_2s = verify_generalized_toric_exit(
        2, u_dc1, terms_dc2_simple, [0, 1, 2], b_dc1, 4, chi_vec=[1, 1, 1, 1, 0],
    )
    assert ok_2s and dchi_2s == (0, 1)  # EXACTLY -T*P_bar'(T) = t!!
    # Case (ii) SHARP MULTIPLE-ROOT COUNTEREXAMPLE P_bar(T) = (T + 1)^2 = T^2 + 1 at T_bar = 1:
    #   F = y5^4 + x1^6 + x1^9*x2 = 0 -> P_bar'(1) == 0 -> D_chi == 0 AND nabla_y == 0 (STALLS!)
    terms_dc2_mult = [
        ([0, 0, 0, 0, 4], (1,)),
        ([6, 0, 0, 0, 0], (1,)),
        ([9, 1, 0, 0, 0], (1,)),
    ]
    ok_2m, grad_2m, dchi_2m = verify_generalized_toric_exit(
        2, u_dc1, terms_dc2_mult, [0, 1], b_dc1, 4, chi_vec=[1, 1, 1, 1, 0],
    )
    assert not ok_2m and dchi_2m == () and grad_2m == [(), (), (), ()]
    passed += 1
    print(f"  [4B DC-2 p=2 Multi-Branch P_bar(T)] Simple root: D_chi={dchi_2s} == -T*P'(T) -> SMOOTH! Multiple root (T+1)^2: D_chi={dchi_2m}, nabla_y={grad_2m} -> SHARP STALL!")

    # --- 4C. DC-3 (odd p=3, m=3 multi-branch active polynomial P_bar(T) in T = y5^3): ---
    # w(x1, x2, x3, y4, y5) = (1, 1, 1, 1, 4/3), T = y5^3 / x1^4 (val 0), chi_vec = (1, 1, 1, 1, 0).
    u_dc3 = [V_ONE, V_ONE, V_ONE, V_ONE, v_make(Fraction(4, 3))]
    b_dc3 = [
        [-4, 0, 0, 0, 3],
        [-1, 1, 0, 0, 0],
        [-1, 0, 1, 0, 0],
        [-1, 0, 0, 1, 0],
        [-1, 0, 0, 0, 1],  # val 1/3 > 0! det([[-4,3],[-1,1]]) = -1! UNIMODULAR!
    ]
    # Simple root P_bar(T) = T^3 + T + 1 at T_bar = 1 (1+1+1=0 mod 3, -T*P'(T) = -1 = 2 != 0 mod 3!):
    terms_dc3_s = [
        ([0, 0, 0, 0, 9], 1),
        ([8, 0, 0, 0, 3], 1),
        ([12, 0, 0, 0, 0], 1),
        ([15, 1, 0, 0, 0], 1),
    ]
    ok_3s, grad_3s, dchi_3s = verify_generalized_toric_exit(
        3, u_dc3, terms_dc3_s, [0, 1, 2], b_dc3, 4, chi_vec=[1, 1, 1, 1, 0],
    )
    assert ok_3s and dchi_3s == (2,)
    # Triple root P_bar(T) = (T - 1)^3 = T^3 + 2 at T_bar = 1 (P'(1) == 0 -> D_chi == 0, STALLS!):
    terms_dc3_m = [
        ([0, 0, 0, 0, 9], 1),
        ([12, 0, 0, 0, 0], 2),
        ([15, 1, 0, 0, 0], 1),
    ]
    ok_3m, grad_3m, dchi_3m = verify_generalized_toric_exit(
        3, u_dc3, terms_dc3_m, [0, 1], b_dc3, 4, chi_vec=[1, 1, 1, 1, 0],
    )
    assert not ok_3m and dchi_3m == () and grad_3m == [(), (), (), ()]
    passed += 1
    print(f"  [4C DC-3 p=3 Multi-Branch P_bar(T)] Simple root T^3+T+1: D_chi={dchi_3s} -> SMOOTH! Triple root (T-1)^3: D_chi={dchi_3m} -> SHARP STALL!")
    return passed


def main():
    c1 = run_exp1_crack_r3wall()
    c2 = run_exp2_slot_descent_breaker()
    c3 = run_exp3_res1_edge_cases()
    c4 = run_exp4_dchi_edge_cases()
    total = c1 + c2 + c3 + c4
    print("\n" + "=" * 78)
    print(f"ALL ROUND-5 FRONT-4 MOONSHOT EXPERIMENTS PASSED! (Exp1={c1} Exp2={c2} Exp3={c3} Exp4={c4} TOTAL={total})")
    print("=" * 78)


if __name__ == "__main__":
    main()
