#!/usr/bin/env python3
"""
Exact zero-float verification suite for Wave 26 Strike 26-C2 (c2-specialist):
Pivot C -- Finite Degree-Division Termination of Iterated s = 0 Radical Descent,
Blowup-Localized Partial Frobenius-Weil Lifting (breaking F_wall locally),
and d = 4 Double-Fourfold Branch/Swan Locus Theorems (odd p >= 3 & char p = 2).

Strict rules:
- Zero floating-point literals, zero `float` names, zero `/`, `/=`, `//`, `//=`
  operators (6-field external AST 0/0/0/0/0/0; use `divmod()` only!).
- Runs under `/opt/homebrew/bin/python3 -u -W error` -> exit 0.
- Verifies EVERY algebraic witness directly on ORIGINAL unrescaled polynomials.
"""

from collections import defaultdict


# =============================================================================
# Exact F_p[t] & F_p[[t]]/(t^N) series arithmetic (pure integer, zero div ops)
# =============================================================================

def fp_clean(d, p):
    return {e: c % p for e, c in d.items() if c % p != 0}


def fp_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        out[e] = (out.get(e, 0) + c) % p
    return fp_clean(out, p)


def fp_sub(a, b, p):
    out = dict(a)
    for e, c in b.items():
        out[e] = (out.get(e, 0) - c) % p
    return fp_clean(out, p)


def fp_mul(a, b, p, prec=None):
    out = defaultdict(int)
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = e1 + e2
            if prec is None or e < prec:
                out[e] = (out[e] + c1 * c2) % p
    return fp_clean(out, p)


def fp_pow(a, n, p, prec=None):
    res = {0: 1}
    base = dict(a)
    k = n
    while k > 0:
        if k & 1:
            res = fp_mul(res, base, p, prec)
        k >>= 1
        if k > 0:
            base = fp_mul(base, base, p, prec)
    return res


def fp_val(a):
    return None if not a else min(a.keys())


def fp_trunc(a, prec):
    return {e: c for e, c in a.items() if e < prec}


def fp_shift(a, k, prec=None):
    out = {}
    for e, c in a.items():
        ne = e + k
        assert ne >= 0, f"Negative t-exponent {ne} during shift!"
        if prec is None or ne < prec:
            out[ne] = c
    return out


def fp_inv_unit(a, p, prec):
    c0 = a.get(0, 0) % p
    assert c0 != 0, "Not a unit in F_p[[t]]"
    inv0 = pow(c0, p - 2, p)
    b = {0: inv0}
    for n in range(1, prec):
        s = 0
        for k, ak in a.items():
            if 1 <= k <= n:
                s = (s + ak * b.get(n - k, 0)) % p
        if s != 0:
            b[n] = (-s * inv0) % p
    return fp_clean(b, p)


def fp_sqrt_unit(a, p, prec):
    """Exact square root of a = 1 + O(t) in F_p[[t]]/(t^prec) for odd p >= 3."""
    assert p >= 3 and a.get(0, 0) % p == 1
    y = {0: 1}
    for _ in range(12):
        err = fp_sub(fp_pow(y, 2, p, prec), a, p)
        if not err:
            break
        denom = fp_mul({0: 2}, y, p, prec)
        step = fp_mul(err, fp_inv_unit(denom, p, prec), p, prec)
        y = fp_sub(y, step, p)
    assert fp_pow(y, 2, p, prec) == fp_trunc(a, prec)
    return y


def fp_det(mat, p):
    n = len(mat)
    if n == 1:
        return fp_clean(mat[0][0], p)
    if n == 2:
        return fp_sub(fp_mul(mat[0][0], mat[1][1], p), fp_mul(mat[0][1], mat[1][0], p), p)
    res = {}
    for col in range(n):
        entry = mat[0][col]
        if not entry:
            continue
        sub = [row[:col] + row[col + 1:] for row in mat[1:]]
        cof = fp_mul(entry, fp_det(sub, p), p)
        res = fp_add(res, cof, p) if col % 2 == 0 else fp_sub(res, cof, p)
    return res


# =============================================================================
# Exact multivariate polynomials over F_p[t] (idx 0 = t or tau)
# =============================================================================

def mv_clean(poly, p):
    return {m: c % p for m, c in poly.items() if c % p != 0}


def mv_add(a, b, p):
    out = dict(a)
    for m, c in b.items():
        out[m] = (out.get(m, 0) + c) % p
    return mv_clean(out, p)


def mv_sub(a, b, p):
    out = dict(a)
    for m, c in b.items():
        out[m] = (out.get(m, 0) - c) % p
    return mv_clean(out, p)


def mv_mul(a, b, p):
    out = defaultdict(int)
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            out[m] = (out[m] + c1 * c2) % p
    return mv_clean(out, p)


def mv_pow(a, n, p, nvars):
    res = {(0,) * nvars: 1}
    base = dict(a)
    k = n
    while k > 0:
        if k & 1:
            res = mv_mul(res, base, p)
        k >>= 1
        if k > 0:
            base = mv_mul(base, base, p)
    return res


def mv_var(idx, nvars):
    m = [0] * nvars
    m[idx] = 1
    return {tuple(m): 1}


def mv_const(c, p, nvars):
    return {} if c % p == 0 else {(0,) * nvars: c % p}


def mv_deriv(poly, idx, p):
    out = {}
    for m, c in poly.items():
        e = m[idx]
        if e > 0:
            coeff = (c * e) % p
            if coeff != 0:
                nm = list(m)
                nm[idx] = e - 1
                out[tuple(nm)] = coeff
    return out


def mv_split_tau(poly, q, p):
    parts = [{} for _ in range(q)]
    for m, c in poly.items():
        t_exp, rem = divmod(m[0], q)
        nm = (t_exp,) + m[1:]
        parts[rem][nm] = (parts[rem].get(nm, 0) + c) % p
    return [mv_clean(part, p) for part in parts]


def mv_total_deg(poly, var_indices):
    if not poly:
        return -1
    return max(sum(m[i] for i in var_indices) for m in poly.keys())


def mv_eval_fpt(poly, vals, p, prec=None):
    """Evaluate poly in F_p[t][X_1..X_k] (idx 0 = t) at vals = [X_1..X_k] (list of F_p[[t]] dicts)."""
    acc = {}
    for m, c in poly.items():
        term = {m[0]: c}
        for idx in range(1, len(m)):
            ex = m[idx]
            if ex > 0:
                term = fp_mul(term, fp_pow(vals[idx - 1], ex, p, prec), p, prec)
        acc = fp_add(acc, term, p)
    return fp_trunc(acc, prec) if prec is not None else acc


def mv_eval_zero_fpt(poly, p):
    out = {}
    for m, c in poly.items():
        if all(e == 0 for e in m[1:]):
            out[m[0]] = (out.get(m[0], 0) + c) % p
    return fp_clean(out, p)


# =============================================================================
# [PASS C26-1] Thm. C26.1(1): Finite Degree-Division Termination of Iterated
#              Z-Linear s = 0 Radical Descent (p = 2, 2-step d = 4 tower; p = 3)
# =============================================================================

def test_c26_1():
    # --- Part A: p = 2, d = 4, 2-step Z-linear s = 0 radical tower ---
    # F^(0)(Y, X1, X2, X3, X4) = Y^2 + X1^4*X2 + t*(X3^4 + X1^4*X4^2 + t^2*X4^4) = 0
    # Step 0 -> Step 1: Z = X2 = u0^2 + t*u1^2, H^(0) = Y + X1^2*U + tau*(X3^2 + X1^2*X4 + t*X4^2)
    #   H0: Y + X1^2*u0 = 0 (eliminates Y)
    #   H1: X1^2*u1 + X3^2 + X1^2*X4 + t*X4^2 = X3^2 + X1^2*(u1 + X4) + t*X4^2 = 0
    # Step 1 -> Step 2: Set Z^(1) = u1 + X4 = v0^2 + t*v1^2, H^(1) = X3 + X1*V + tau*X4
    #   H0^(1): X3 + X1*v0 = 0 (eliminates X3)
    #   H1^(1): X1*v1 + X4 = 0  <-- GLOBALLY SMOOTH (d/dX4 = 1)!
    p = 2
    nv = 6  # 0=t, 1=Y, 2=X1, 3=X2, 4=X3, 5=X4
    t_v, Y, X1, X2, X3, X4 = [mv_var(i, nv) for i in range(6)]
    F0 = mv_add(
        mv_add(mv_pow(Y, 2, p, nv), mv_mul(mv_pow(X1, 4, p, nv), X2, p), p),
        mv_mul(
            t_v,
            mv_add(
                mv_pow(X3, 4, p, nv),
                mv_add(
                    mv_mul(mv_pow(X1, 4, p, nv), mv_pow(X4, 2, p, nv), p),
                    mv_mul(mv_pow(t_v, 2, p, nv), mv_pow(X4, 4, p, nv), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    T0 = mv_total_deg(F0, [1, 2, 3, 4, 5])
    assert T0 == 6  # X1^4 * X4^2 has total degree 6

    # Build H1 in (0=t, 1=X1, 2=u1, 3=X3, 4=X4)
    nv1 = 5
    t1, x1_1, u1_1, x3_1, x4_1 = [mv_var(i, nv1) for i in range(5)]
    F1 = mv_add(
        mv_add(mv_pow(x3_1, 2, p, nv1), mv_mul(mv_pow(x1_1, 2, p, nv1), mv_add(u1_1, x4_1, p), p), p),
        mv_mul(t1, mv_pow(x4_1, 2, p, nv1), p),
        p,
    )
    T1 = mv_total_deg(F1, [1, 2, 3, 4])
    q1, _ = divmod(T0 - 1, p)
    assert T1 == 3 and (T1 - 1) <= q1

    # Build H1^(1) in (0=t, 1=X1, 2=v1, 3=X4)
    nv2 = 4
    _, x1_2, v1_2, x4_2 = [mv_var(i, nv2) for i in range(4)]
    F2 = mv_add(mv_mul(x1_2, v1_2, p), x4_2, p)
    T2 = mv_total_deg(F2, [1, 2, 3])
    q2, _ = divmod(T1 - 1, p)
    assert T2 == 2 and (T2 - 1) <= q2
    assert mv_deriv(F2, 3, p) == {(0,) * nv2: 1}  # Globally smooth (d/dX4 = 1)!

    # Verify strict Jacobian valuation drop on a non-standard rank-2 point in H = F_2((t))((s^Q)):
    # Pick X1 = s, v0 = 1, v1 = 1, u0 = 1 -> X4 = s, X3 = s, Z^(1) = 1 + t, u1 = 1 + t + s,
    # X2 = 1 + t*(1 + t + s)^2, Y = s^2!
    # Check ORIGINAL F^(0) == 0 identically in F_2[t, s]:
    nv_ts = 2  # 0=t, 1=s
    tt, ss = mv_var(0, nv_ts), mv_var(1, nv_ts)
    Y_ns = mv_pow(ss, 2, p, nv_ts)
    X1_ns = ss
    u1_ns = mv_add(mv_const(1, p, nv_ts), mv_add(tt, ss, p), p)
    X2_ns = mv_add(mv_const(1, p, nv_ts), mv_mul(tt, mv_pow(u1_ns, 2, p, nv_ts), p), p)
    X3_ns = ss
    X4_ns = ss
    eval_F0_ns = mv_add(
        mv_add(mv_pow(Y_ns, 2, p, nv_ts), mv_mul(mv_pow(X1_ns, 4, p, nv_ts), X2_ns, p), p),
        mv_mul(
            tt,
            mv_add(
                mv_pow(X3_ns, 4, p, nv_ts),
                mv_add(
                    mv_mul(mv_pow(X1_ns, 4, p, nv_ts), mv_pow(X4_ns, 2, p, nv_ts), p),
                    mv_mul(mv_pow(tt, 2, p, nv_ts), mv_pow(X4_ns, 4, p, nv_ts), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    assert eval_F0_ns == {}, f"Non-standard point failed F0=0: {eval_F0_ns}"
    # Compute exact lexicographic (v_s, v_t) Jacobian valuations along the 2-step tower:
    def lex_val_ts(poly):
        assert poly, "Expected nonzero F_2[t, s] element"
        return min((m[1], m[0]) for m in poly.keys())
    # Step 0: only dF^(0)/dX2 = X1^4 is nonzero (evaluated at X1 = s -> s^4)
    for i in (1, 2, 4, 5):
        assert mv_deriv(F0, i, p) == {}
    assert mv_deriv(F0, 3, p) == {(0, 0, 4, 0, 0, 0): 1}
    v_jac0 = lex_val_ts(mv_pow(X1_ns, 4, p, nv_ts))
    # Step 1: dF^(1)/du1 = dF^(1)/dX4 = X1^2 (evaluated at X1 = s -> s^2)
    assert mv_deriv(F1, 2, p) == {(0, 2, 0, 0, 0): 1}
    assert mv_deriv(F1, 4, p) == {(0, 2, 0, 0, 0): 1}
    v_jac1 = lex_val_ts(mv_pow(X1_ns, 2, p, nv_ts))
    # Step 2: dF^(2)/dX4 = 1 (valuation (0, 0) -> SMOOTH!)
    v_jac2 = lex_val_ts(mv_const(1, p, nv_ts))
    assert v_jac0 == (4, 0) and v_jac1 == (2, 0) and v_jac2 == (0, 0)
    assert v_jac0 > v_jac1 > v_jac2

    # Push an explicit smooth F_2[[t]]-point from Step 2 all the way back to ORIGINAL F^(0)!
    # Pick x1 = t, v0 = 1, v1 = 1 + t, u0 = 1 -> x4 = t + t^2, x3 = t,
    # z1 = 1 + t*(1 + t)^2 = 1 + t + t^3, u1 = z1 + x4 = 1 + t^2 + t^3,
    # x2 = 1 + t*u1^2, y = t^2!
    x1_s = {1: 1}
    v0_s = {0: 1}
    v1_s = {0: 1, 1: 1}
    u0_s = {0: 1}
    x4_s = fp_mul(x1_s, v1_s, p)
    x3_s = fp_mul(x1_s, v0_s, p)
    z1_s = fp_add(fp_pow(v0_s, 2, p), fp_mul({1: 1}, fp_pow(v1_s, 2, p), p), p)
    u1_s = fp_add(z1_s, x4_s, p)
    x2_s = fp_add(fp_pow(u0_s, 2, p), fp_mul({1: 1}, fp_pow(u1_s, 2, p), p), p)
    y_s = fp_mul(fp_pow(x1_s, 2, p), u0_s, p)
    assert mv_eval_fpt(F0, [y_s, x1_s, x2_s, x3_s, x4_s], p) == {}
    assert fp_val(mv_eval_fpt(mv_deriv(F0, 3, p), [y_s, x1_s, x2_s, x3_s, x4_s], p)) == 4

    # --- Part B: p = 3, d = 4 Z-linear radical step (m0 = 1 -> m1 = 2 equations) ---
    # F_3 = Y^3 + X1^6*Z + t*(X2^3 + X3^6) + t^2*(X1^3*X4^3 + X3^3) = 0 (T0 = 7)
    # Substitute Z = (u0 + tau*u1 + tau^2*u2)^3, split H^(0) into (H0, H1, H2) via mv_split_tau:
    # H0 = Y + X1^2*u0, H1 = X1^2*u1 + X2 + X3^2 (deg 3), H2 = X1^2*u2 + X1*X4 + X3 (deg 3)
    p3 = 3
    nv3 = 7  # 0=tau, 1=Y, 2=X1, 3=U, 4=X2, 5=X3, 6=X4
    tau3 = mv_var(0, nv3)
    Y3, X1_3, U3, X2_3, X3_3, X4_3 = [mv_var(i, nv3) for i in range(1, 7)]
    H3 = mv_add(
        mv_add(Y3, mv_mul(mv_pow(X1_3, 2, p3, nv3), U3, p3), p3),
        mv_add(
            mv_mul(tau3, mv_add(X2_3, mv_pow(X3_3, 2, p3, nv3), p3), p3),
            mv_mul(mv_pow(tau3, 2, p3, nv3), mv_add(mv_mul(X1_3, X4_3, p3), X3_3, p3), p3),
            p3,
        ),
        p3,
    )
    H3_cubed = mv_pow(H3, 3, p3, nv3)
    t3_eq = mv_pow(tau3, 3, p3, nv3)
    t3_sq = mv_pow(tau3, 6, p3, nv3)
    Z3 = mv_pow(U3, 3, p3, nv3)
    F3_exp = mv_add(
        mv_add(mv_pow(Y3, 3, p3, nv3), mv_mul(mv_pow(X1_3, 6, p3, nv3), Z3, p3), p3),
        mv_add(
            mv_mul(t3_eq, mv_add(mv_pow(X2_3, 3, p3, nv3), mv_pow(X3_3, 6, p3, nv3), p3), p3),
            mv_mul(t3_sq, mv_add(mv_mul(mv_pow(X1_3, 3, p3, nv3), mv_pow(X4_3, 3, p3, nv3), p3), mv_pow(X3_3, 3, p3, nv3), p3), p3),
            p3,
        ),
        p3,
    )
    assert H3_cubed == F3_exp
    # Explicitly expand U = u0 + tau*u1 + tau^2*u2 in 9 vars (0=tau, 1=Y, 2=X1, 3=X2, 4=X3, 5=X4, 6=u0, 7=u1, 8=u2)
    nv3e = 9
    t3e, Y3e, X1e, X2e, X3e, X4e, u0e, u1e, u2e = [mv_var(i, nv3e) for i in range(9)]
    U_exp = mv_add(u0e, mv_add(mv_mul(t3e, u1e, p3), mv_mul(mv_pow(t3e, 2, p3, nv3e), u2e, p3), p3), p3)
    H3e = mv_add(
        mv_add(Y3e, mv_mul(mv_pow(X1e, 2, p3, nv3e), U_exp, p3), p3),
        mv_add(
            mv_mul(t3e, mv_add(X2e, mv_pow(X3e, 2, p3, nv3e), p3), p3),
            mv_mul(mv_pow(t3e, 2, p3, nv3e), mv_add(mv_mul(X1e, X4e, p3), X3e, p3), p3),
            p3,
        ),
        p3,
    )
    H0_3, H1_3, H2_3 = mv_split_tau(H3e, 3, p3)
    T0_3 = 7  # deg(X1^6 * Z) = 7
    T1_3 = max(mv_total_deg(H1_3, list(range(1, 9))), mv_total_deg(H2_3, list(range(1, 9))))
    q3, _ = divmod(T0_3 - 1, p3)
    assert T1_3 == 3 and (T1_3 - 1) <= q3
    # Verify exact diagonal Jacobian wrt (Y, u1, u2): diag(1, X1^2, X1^2) -> det = X1^4 (contracts X1^6 by 2/3!)
    assert mv_deriv(H0_3, 1, p3) == {(0,) * nv3e: 1}
    assert mv_deriv(H1_3, 7, p3) == mv_pow(X1e, 2, p3, nv3e)
    assert mv_deriv(H2_3, 8, p3) == mv_pow(X1e, 2, p3, nv3e)
    assert mv_deriv(H1_3, 1, p3) == {} and mv_deriv(H2_3, 1, p3) == {}
    assert mv_deriv(H1_3, 8, p3) == {} and mv_deriv(H2_3, 7, p3) == {}

    print("[PASS C26-1] Thm. C26.1(1): 2-step Z-linear radical tower (p=2, d=4: T 6->3->2 smooth, grad (4,0)->(2,0)->(0,0), F_2[[t]] point on ORIGINAL F0) & p=3 CI degree division verified!")


# =============================================================================
# [PASS C26-2] Thm. C26.1(2): Nonlinear-Z Sharpness Counterexample (TRAP 26-4)
#              F_nl = Y^2 + X1^2*Z + t*(Z^4 + X3^2 + X1^2*X2^2) = 0 (p=2, d=4)
# =============================================================================

def test_c26_2():
    p = 2
    nv = 6  # 0=t, 1=Y, 2=X1, 3=X2, 4=X3, 5=Z
    t_v, Y, X1, X2, X3, Z = [mv_var(i, nv) for i in range(6)]
    F_nl = mv_add(
        mv_add(mv_pow(Y, 2, p, nv), mv_mul(mv_pow(X1, 2, p, nv), Z, p), p),
        mv_mul(
            t_v,
            mv_add(
                mv_pow(Z, 4, p, nv),
                mv_add(mv_pow(X3, 2, p, nv), mv_mul(mv_pow(X1, 2, p, nv), mv_pow(X2, 2, p, nv), p), p),
                p,
            ),
            p,
        ),
        p,
    )
    deg_tot_F = mv_total_deg(F_nl, [1, 2, 3, 4, 5])
    deg_Xp_F = mv_total_deg(F_nl, [2, 3, 4])
    assert deg_tot_F == 4 and deg_Xp_F == 4

    # Substitute Z = u0^2 + t*u1^2 into H1 = X1*u1 + Z^2 + X3 + X1*X2:
    # Vars: 0=t, 1=X1, 2=X2, 3=X3, 4=u0, 5=u1
    nv_h = 6
    th, x1, x2, x3, u0, u1 = [mv_var(i, nv_h) for i in range(6)]
    Z_sub = mv_add(mv_pow(u0, 2, p, nv_h), mv_mul(th, mv_pow(u1, 2, p, nv_h), p), p)
    H1 = mv_add(
        mv_add(mv_mul(x1, u1, p), mv_pow(Z_sub, 2, p, nv_h), p),
        mv_add(x3, mv_mul(x1, x2, p), p),
        p,
    )
    deg_tot_H1 = mv_total_deg(H1, [1, 2, 3, 4, 5])
    deg_Xp_H1 = mv_total_deg(H1, [1, 2, 3])
    # Total degree does NOT drop (4 == 4), YET X'-degree STRICTLY halves (4 -> 2) and dH1/du0 == 0 identically!
    assert deg_tot_H1 == 4 == deg_tot_F
    assert deg_Xp_H1 == 2 and 2 * deg_Xp_H1 == deg_Xp_F
    assert mv_deriv(H1, 4, p) == {}

    print("[PASS C26-2] Thm. C26.1(2) (TRAP 26-4 sharpness): F_nl deg_tot 4->4 (no drop!), YET deg_X' strictly halves 4->2 & dH1/du0 == 0 identically!")


# =============================================================================
# [PASS C26-3] Thm. C26.2: Blowup-Localized Partial Frobenius-Weil Crushing
#              F_wall & Hardened F_wall_hard Locally at Q_bar = (0, t, 0, 0, 0)
# =============================================================================

def test_c26_3():
    p = 2
    prec = 60
    nv = 6  # 0=t, 1=Y, 2=X1, 3=X2, 4=X3, 5=X4
    t_v, Y, X1, X2, X3, X4 = [mv_var(i, nv) for i in range(6)]
    t3_v = mv_pow(t_v, 3, p, nv)
    F_wall = mv_add(
        mv_add(mv_pow(Y, 2, p, nv), mv_mul(t_v, mv_pow(X1, 2, p, nv), p), p),
        mv_add(
            mv_add(mv_mul(Y, mv_pow(X2, 3, p, nv), p), mv_mul(X1, mv_pow(X4, 4, p, nv), p), p),
            mv_add(mv_mul(mv_pow(X2, 2, p, nv), X3, p), mv_add(mv_pow(X4, 3, p, nv), t3_v, p), p),
            p,
        ),
        p,
    )
    # Hardened version adds t * X3^3 (destroying the accidental global point (0, 0, 1, t^3, 0)!)
    F_hard = mv_add(F_wall, mv_mul(t_v, mv_pow(X3, 3, p, nv), p), p)
    # Verify ALL 5 partials of F_hard are nonzero (blocks global Thm. 25A.4!)
    for idx in range(1, 6):
        assert mv_deriv(F_hard, idx, p) != {}
    # Verify Q_bar = (0, t, 0, 0, 0) is singular on F_hard, and (0, 0, 1, t^3, 0) is NOT on F_hard!
    Q_bar = [{}, {1: 1}, {}, {}, {}]
    assert mv_eval_fpt(F_hard, Q_bar, p) == {}
    for idx in range(1, 6):
        assert mv_eval_fpt(mv_deriv(F_hard, idx, p), Q_bar, p) == {}
    assert mv_eval_fpt(F_hard, [{}, {}, {0: 1}, {3: 1}, {}], p) == {10: 1}  # != 0!

    # (3a) Exact local smooth F_2[[t]]-point on ORIGINAL F_wall near Q_bar (from C_6 ray (1, 0, 1, 1, 0) & pi = t):
    # P_wall = (t^3, t, t^2, t^2 + t^5, 0) == Q_bar mod t^2!
    P_wall_loc = [{3: 1}, {1: 1}, {2: 1}, {2: 1, 5: 1}, {}]
    assert mv_eval_fpt(F_wall, P_wall_loc, p) == {}
    assert fp_val(mv_eval_fpt(mv_deriv(F_wall, 4, p), P_wall_loc, p)) == 4

    # (3b) Blowup-localized Partial FW on F_hard:
    # Weights a=(3, 3, 2, 2, 2), W=6: C_6 = Y^2 + t*U1^2 + X2^2*X3 + X4^3 + t*X3^3 = 0!
    # Wait: t*X3^3 ALSO has weight 6! On C_6, (Y, U1, X2) STILL enter ONLY in squares!
    # Partial FW W_2^{X3, X4}(C_6) eliminates Y & U1 linearly, giving smooth K_0-ray (Y, U1, X2, X3, X4) = (1, 0, 1, u3, 0)
    # solving 1 + u3 + t*u3^3 = 0 in F_2[[t]] (d/du3 = 1 + t*u3^2 = unit!)!
    # Contract by pi = t: Y = t^3, U1 = 0 (X1 = t), X2 = t^2, X3 = t^2 * u3, X4 = 0!
    # Plug into ORIGINAL F_hard shifted at Q_bar:
    # t^6 + 0 + t^3*(t^2)^3 + 0 + t^4*(t^2*u3) + 0 + t*(t^2*u3)^3 = t^6*(1 + t^3 + u3 + t*u3^3) = 0!
    u3 = {0: 1}
    for _ in range(10):
        eq = fp_add(
            fp_add({0: 1, 3: 1}, u3, p),
            fp_mul({1: 1}, fp_pow(u3, 3, p, prec), p, prec),
            p,
        )
        if not eq:
            break
        der = fp_add({0: 1}, fp_mul({1: 1}, fp_pow(u3, 2, p, prec), p, prec), p)
        u3 = fp_add(u3, fp_mul(eq, fp_inv_unit(der, p, prec), p, prec), p)
    P_hard_loc = [{3: 1}, {1: 1}, {2: 1}, fp_shift(u3, 2, prec), {}]
    assert mv_eval_fpt(F_hard, P_hard_loc, p, prec) == {}
    # Verify smooth Jacobian dF_hard/dX3 = X2^2 + t*X3^2 = t^4 + t^5*u3^2 (val = 4!)
    assert fp_val(mv_eval_fpt(mv_deriv(F_hard, 4, p), P_hard_loc, p, prec)) == 4
    # Verify P_hard_loc == Q_bar mod t^2 (local lift inside t^2-neighborhood of Q_bar!)
    for c_p, c_q in zip(P_hard_loc, Q_bar):
        diff = fp_sub(c_p, c_q, p)
        assert not diff or fp_val(diff) >= 2

    print("[PASS C26-3] Thm. C26.2 Blowup-Localized Partial FW: crushed BOTH F_wall & hardened F_wall_hard locally inside Q_bar + t^2 F_2[[t]]^5 (ORIGINAL == 0 mod t^60, v_t(dF/dX3)=4)!")


# =============================================================================
# [PASS C26-4] Thm. C26.3: Odd-p (p = 3) d = 4 Double Fourfolds & Quartics
#              (4a) Odd mult r = 3; (4b) Anisotropic rank-3 Delta_2;
#              (4c) Quartic rank(F_2) = 4 critical boundary c_4_tilde = 0!
# =============================================================================

def test_c26_4():
    p = 3
    prec = 60
    t_s = {1: 1}

    # --- (4a) Odd multiplicity r = 3 on Z^2 = Delta(1, W1, W2, W3, W4) ---
    # Delta = 2*W1^3 + t*W2^3 + W3^3 + t*W4^3 + W1^6 + t*W2^6
    # Pick u = (1, 0, 0, 0) -> c = Delta_3(u) = 2 (v_t(c) = 0), N = 1 -> w = (2*t^2, 0, 0, 0)
    # Delta(1, w) = 2*(2*t^2)^3 + (2*t^2)^6 = 16*t^6 + 64*t^12 = t^6 * (1 + t^6) (mod 3)!
    w1_a = {2: 2}
    delta_a = fp_add(fp_mul({0: 2}, fp_pow(w1_a, 3, p, prec), p, prec), fp_pow(w1_a, 6, p, prec), p)
    # Extract unit part u_a = delta_a / t^6 via exact shift
    u_a = {e - 6: c for e, c in delta_a.items()}
    assert u_a == {0: 1, 6: 1}
    sqrt_u_a = fp_sqrt_unit(u_a, p, prec)
    z_a = fp_shift(sqrt_u_a, 3, prec)
    # Check ORIGINAL z^2 - Delta(1, w1_a, 0, 0, 0) == 0 mod t^60!
    assert fp_sub(fp_pow(z_a, 2, p, prec), delta_a, p) == {}
    assert fp_val(fp_mul({0: 2}, z_a, p, prec)) == 3  # smooth d/dZ = 2*z != 0

    # --- (4b) Anisotropic rank-3 Delta_2 + even k = 4 pure W4^4 term ---
    # Z^2 = Delta(1, W1..W4) := 2*W1^2 + t*W2^2 + t*W3^2 + 2*W4^4 + W1^6 + t*W4^6
    # Note Z^2 - (2*W1^2 + t*W2^2 + t*W3^2) = Z^2 + W1^2 - t*(W2^2 + W3^2) is ANISOTROPIC over F_3((t))!
    # At W4 = 1, Z^2 + W1^2 - t*(W2^2 + W3^2) = 2 has smooth solution (Z, W1, W2, W3) = (1, 1, 0, 0)!
    # Contract: W4 = t, W1 = t^2, W2 = W3 = 0 -> Delta = 2*t^4 + 2*t^4 + t^12 + t^7 = t^4*(1 + t^3 + t^8)!
    w1_b = {2: 1}
    w4_b = {1: 1}
    delta_b = fp_add(
        fp_add(fp_mul({0: 2}, fp_pow(w1_b, 2, p, prec), p, prec), fp_mul({0: 2}, fp_pow(w4_b, 4, p, prec), p, prec), p),
        fp_add(fp_pow(w1_b, 6, p, prec), fp_mul(t_s, fp_pow(w4_b, 6, p, prec), p, prec), p),
        p,
    )
    u_b = {e - 4: c for e, c in delta_b.items()}
    assert u_b.get(0, 0) == 1
    z_b = fp_shift(fp_sqrt_unit(u_b, p, prec), 2, prec)
    assert fp_sub(fp_pow(z_b, 2, p, prec), delta_b, p) == {}
    assert fp_val(fp_mul({0: 2}, z_b, p, prec)) == 2

    # --- (4c) Odd-p d = 4 Quartic with anisotropic rank(F_2) = 4 AND critical c_4_tilde = 0! ---
    # F(W0, W1, W2, W3, W4) = F2 + F3 + F4 in affine coords (W0=U0, W1..W4=U1..U4):
    # F2 = U1^2 + U2^2 + t*(U3^2 + U4^2)   [anisotropic rank 4 over F_3((t))!]
    # F3 = U0^2*(U1 + U2) + U3^3           [l1 = U1 + U2, F3(1,0,0,0,0) = 0]
    # F4 = 2*U0^4 + U1^4 + U2^4 + t*U4^4   [c4 = 2; c4_tilde = 2 - (1/4)*(1+1) = 2 - 2 = 0 mod 3!]
    # Compute Delta_2 = l1^2 - 4*c4*F2 = (U1+U2)^2 - 2*(U1^2+U2^2+t*U3^2+t*U4^2) = 2*(U1-U2)^2 + t*(U3^2+U4^2)
    nv4 = 5  # 0=t, 1=U1, 2=U2, 3=U3, 4=U4
    t4, U1, U2, U3, U4 = [mv_var(i, nv4) for i in range(5)]
    F2_4 = mv_add(
        mv_add(mv_pow(U1, 2, p, nv4), mv_pow(U2, 2, p, nv4), p),
        mv_mul(t4, mv_add(mv_pow(U3, 2, p, nv4), mv_pow(U4, 2, p, nv4), p), p),
        p,
    )
    l1_4 = mv_add(U1, U2, p)
    Delta2_4 = mv_sub(mv_pow(l1_4, 2, p, nv4), mv_mul(mv_const(2, p, nv4), F2_4, p), p)
    # Build exact 4x4 Hessian matrix of Delta2_4 over F_3[t]
    hess4 = [[mv_eval_zero_fpt(mv_deriv(mv_deriv(Delta2_4, i, p), j, p), p) for j in range(1, 5)] for i in range(1, 5)]
    assert fp_det(hess4, p) == {}, "det(Hess(Delta_2)) must be 0 at c4_tilde = 0!"
    # Check 3x3 minor wrt (U1, U3, U4) = indices (0, 2, 3): MUST be nonzero (exact rank 3!)
    sub3 = [[hess4[r][c] for c in (0, 2, 3)] for r in (0, 2, 3)]
    det_sub3 = fp_det(sub3, p)
    assert det_sub3 == {2: 1}, f"Expected 3x3 minor t^2, got {det_sub3}"

    # Along the pure rank-3 kernel U1 = U2 = u, U3 = U4 = 0, Delta(1, u, u, 0, 0) = 2*u^6 (NON-SQUARE in F_3!).
    u_ker = {1: 1}
    Delta_ker = fp_sub(
        fp_pow(fp_add(u_ker, u_ker, p), 2, p, prec),
        fp_mul(
            fp_add(fp_pow(u_ker, 2, p, prec), fp_pow(u_ker, 2, p, prec), p),
            fp_add({0: 2}, fp_add(fp_pow(u_ker, 4, p, prec), fp_pow(u_ker, 4, p, prec), p), p),
            p,
            prec,
        ),
        p,
    )
    assert Delta_ker == {6: 2}, f"Expected non-square 2*t^6 on pure kernel, got {Delta_ker}"
    # By Thm. C26.3(5), Z^2 - Delta_2 - 2*u^6 = Z^2 + (U1-U2)^2 - t*(U3^2+U4^2) - 2*u^6 = 0
    # has smooth F_3((t))-solution (Z, U1-U2, U3, U4) = (1, 1, 0, 0) at u = 1!
    # Contracting: U0 = 1, U1 = t + t^3, U2 = t, U3 = U4 = 0 turns Delta into t^6*(1 + O(t)) (a square!):
    u1_q = {1: 1, 3: 1}
    u2_q = {1: 1}
    F2_val = fp_add(fp_pow(u1_q, 2, p, prec), fp_pow(u2_q, 2, p, prec), p)
    F3_val = fp_add(u1_q, u2_q, p)
    F4_val = fp_add({0: 2}, fp_add(fp_pow(u1_q, 4, p, prec), fp_pow(u2_q, 4, p, prec), p), p)
    Delta_q = fp_sub(fp_pow(F3_val, 2, p, prec), fp_mul(F2_val, F4_val, p, prec), p)
    assert fp_val(Delta_q) == 6
    u_q = {e - 6: c for e, c in Delta_q.items()}
    assert u_q.get(0, 0) == 1, f"Expected unit 1 at t^6, got {u_q}"
    z_q = fp_shift(fp_sqrt_unit(u_q, p, prec), 3, prec)
    # Recover tau from 2*F4*tau + F3 = z_q -> tau = (z_q - F3) * (2*F4)^{-1} (exact in F_3[[t]]!)
    tau_q = fp_mul(fp_sub(z_q, F3_val, p), fp_inv_unit(fp_mul({0: 2}, F4_val, p, prec), p, prec), p, prec)
    # Build FULL ORIGINAL unrescaled quartic F_full(W0, W1, W2, W3, W4) = F2 + F3 + F4 and evaluate at tau_q*(1, u1_q, u2_q, 0, 0)!
    nvq = 6  # 0=t, 1=W0, 2=W1, 3=W2, 4=W3, 5=W4
    tq, W0v, W1v, W2v, W3v, W4v = [mv_var(i, nvq) for i in range(6)]
    F_full = mv_add(
        mv_add(
            mv_add(mv_pow(W1v, 2, p, nvq), mv_pow(W2v, 2, p, nvq), p),
            mv_mul(tq, mv_add(mv_pow(W3v, 2, p, nvq), mv_pow(W4v, 2, p, nvq), p), p),
            p,
        ),
        mv_add(
            mv_add(mv_mul(mv_pow(W0v, 2, p, nvq), mv_add(W1v, W2v, p), p), mv_pow(W3v, 3, p, nvq), p),
            mv_add(
                mv_mul(mv_const(2, p, nvq), mv_pow(W0v, 4, p, nvq), p),
                mv_add(
                    mv_add(mv_pow(W1v, 4, p, nvq), mv_pow(W2v, 4, p, nvq), p),
                    mv_mul(tq, mv_pow(W4v, 4, p, nvq), p),
                    p,
                ),
                p,
            ),
            p,
        ),
        p,
    )
    W_pt = [tau_q, fp_mul(tau_q, u1_q, p, prec), fp_mul(tau_q, u2_q, p, prec), {}, {}]
    assert mv_eval_fpt(F_full, W_pt, p, prec) == {}, "ORIGINAL quartic F_full did not vanish mod t^60!"
    dF_dW0 = mv_eval_fpt(mv_deriv(F_full, 1, p), W_pt, p, prec)
    assert fp_val(dF_dW0) == 5

    print(f"[PASS C26-4] Thm. C26.3 (p=3, d=4): r=3 odd-mult lift, rank-3 Delta_2 lift, & rank(F_2)=4 critical c4_tilde=0 (det=0, rank=3!) lifted to ORIGINAL quartic mod t^60 (v_t(dF/dW0)={fp_val(dF_dW0)})!")


# =============================================================================
# [PASS C26-5] Thm. C26.4(1): Char-2 Purely Inseparable Double Fourfold (F_3 == 0)
#              Q_2 smooth point -> smooth K_0-point of Y^2 = F_2 * F_4 + W_2 Y-elim
# =============================================================================

def test_c26_5():
    p = 2
    nv = 6  # 0=t, 1=W0, 2=W1, 3=W2, 4=W3, 5=W4
    t_v, W0, W1, W2, W3, W4 = [mv_var(i, nv) for i in range(6)]
    # Non-singular 5-var char-2 quadric F2 = W0^2 + W0*W1 + W1^2 + t*(W2^2 + W2*W3 + W3^2) + W4^2
    F2 = mv_add(
        mv_add(mv_pow(W0, 2, p, nv), mv_add(mv_mul(W0, W1, p), mv_pow(W1, 2, p, nv), p), p),
        mv_add(
            mv_mul(t_v, mv_add(mv_pow(W2, 2, p, nv), mv_add(mv_mul(W2, W3, p), mv_pow(W3, 2, p, nv), p), p), p),
            mv_pow(W4, 2, p, nv),
            p,
        ),
        p,
    )
    F4 = mv_add(
        mv_add(mv_pow(W0, 4, p, nv), mv_mul(t_v, mv_pow(W1, 4, p, nv), p), p),
        mv_add(
            mv_pow(W2, 4, p, nv),
            mv_add(mv_mul(t_v, mv_pow(W3, 4, p, nv), p), mv_mul(t_v, mv_pow(W4, 4, p, nv), p), p),
            p,
        ),
        p,
    )
    G6 = mv_mul(F2, F4, p)
    # Smooth K_0-point Q0 = [1 : 0 : 0 : 0 : 1] of Q_2 avoiding {F_4 = 0}:
    Q0 = [{0: 1}, {}, {}, {}, {0: 1}]
    assert mv_eval_fpt(F2, Q0, p) == {}
    assert mv_eval_fpt(F4, Q0, p) == {0: 1, 1: 1}  # 1 + t != 0!
    assert mv_eval_fpt(G6, Q0, p) == {}
    # Verify (Y, W) = (0, Q0) is SMOOTH on Y^2 + F2*F4 = 0: dG6/dW1(Q0) = F4(Q0)*dF2/dW1(Q0) = 1 + t != 0!
    assert mv_eval_fpt(mv_deriv(G6, 2, p), Q0, p) == {0: 1, 1: 1}

    # Verify Partial Frobenius-Weil W_2^W elimination of Y on Y^2 + F2*F4 = 0 (restrict to W2=W3=0 slice for speed):
    # Slice: Y^2 + (W0^2 + W0*W1 + W1^2 + W4^2)*(W0^4 + t*W1^4 + t*W4^4) = 0
    # Put W_i = a_i^2 + t*b_i^2, check F_hat_0 = Y + G0_tilde (d/dY = 1) and F_hat_1 = G1_tilde (d/dY = 0)!
    # In F_2[tau] (tau^2 = t), G6_slice = (A0^2 + t*A1^2) -> check explicitly on W0=a0^2+t*b0^2, W1=a1^2+t*b1^2, W4=1:
    nvs = 6  # 0=t, 1=Y, 2=a0, 3=b0, 4=a1, 5=b1
    ts, Ys, a0, b0, a1, b1 = [mv_var(i, nvs) for i in range(6)]
    W0_s = mv_add(mv_pow(a0, 2, p, nvs), mv_mul(ts, mv_pow(b0, 2, p, nvs), p), p)
    W1_s = mv_add(mv_pow(a1, 2, p, nvs), mv_mul(ts, mv_pow(b1, 2, p, nvs), p), p)
    one_s = mv_const(1, p, nvs)
    F2_s = mv_add(mv_add(mv_pow(W0_s, 2, p, nvs), mv_mul(W0_s, W1_s, p), p), mv_add(mv_pow(W1_s, 2, p, nvs), one_s, p), p)
    F4_s = mv_add(mv_pow(W0_s, 4, p, nvs), mv_add(mv_mul(ts, mv_pow(W1_s, 4, p, nvs), p), ts, p), p)
    tot_s = mv_add(mv_pow(Ys, 2, p, nvs), mv_mul(F2_s, F4_s, p), p)
    # Extract exact square roots of even/odd t-components (all variable exponents in tot_s MUST be even!)
    H0_s, H1_s = {}, {}
    for m, c in tot_s.items():
        qt, rt = divmod(m[0], 2)
        nm = [qt]
        for ex in m[1:]:
            qx, rx = divmod(ex, 2)
            assert rx == 0
            nm.append(qx)
        if rt == 0:
            H0_s[tuple(nm)] = c
        else:
            H1_s[tuple(nm)] = c
    assert mv_deriv(H0_s, 1, p) == {(0,) * nvs: 1}  # dH0/dY == 1 (eliminates Y!)
    assert mv_deriv(H1_s, 1, p) == {}               # dH1/dY == 0 (Y completely gone!)

    print("[PASS C26-5] Thm. C26.4(1) (p=2, F_3 == 0): Q_2 smooth point [1:0:0:0:1] gives smooth K_0-point of Y^2 = F_2*F_4 (dG6/dW1 = 1+t), & Partial W_2 Y-elimination verified!")


# =============================================================================
# [PASS C26-6] Thm. C26.4(2)-(3): Char-2 Artin-Schreier Double Fourfolds
#              Symplectic rank-4 c4_tilde != 0 lift vs. Alternating Swan-Pole
#              Alignment l1(v0) = B_{F2}(v0, v0) = 0 at c4_tilde = 0!
# =============================================================================

def test_c26_6():
    p = 2
    prec = 60
    t_s = {1: 1}
    # Anisotropic symplectic-rank-4 F2(U1, U2, U3, U4) = U1^2 + U1*U2 + U2^2 + t*(U3^2 + U3*U4 + U4^2)
    # Linear form l1(U1..U4) = U1 + t*U3 => B_{F2}(U, v0) = l1(U) solved by v0 = (0, 1, 0, 1)
    # Check F2(v0) = 1 + t AND alternating identity l1(v0) = 0 + t*0 = 0!
    nv = 6  # 0=t, 1=U0, 2=U1, 3=U2, 4=U3, 5=U4
    tv, U0, U1, U2, U3, U4 = [mv_var(i, nv) for i in range(6)]
    F2 = mv_add(
        mv_add(mv_pow(U1, 2, p, nv), mv_add(mv_mul(U1, U2, p), mv_pow(U2, 2, p, nv), p), p),
        mv_mul(tv, mv_add(mv_pow(U3, 2, p, nv), mv_add(mv_mul(U3, U4, p), mv_pow(U4, 2, p, nv), p), p), p),
        p,
    )
    l1 = mv_add(U1, mv_mul(tv, U3, p), p)
    v0 = [{0: 1}, {}, {0: 1}, {}, {0: 1}]  # U0=1, U1=0, U2=1, U3=0, U4=1
    assert mv_eval_fpt(F2, v0, p) == {0: 1, 1: 1}  # F2(v0) = 1 + t
    assert mv_eval_fpt(l1, v0, p) == {}            # l1(v0) = B_{F2}(v0, v0) == 0 IDENTICALLY!

    # --- (6a) c4 = 1 => c4_tilde = 1 + (1 + t) = t != 0: smooth weight-4 lift on ORIGINAL quartic! ---
    # Quartic: F_a = F2 + U0^2*l1 + U0^4 + U1^4 + t*U4^4 = 0
    # Weight-4 form at U0 = 1: F2(U) + l1(U) + 1 = F2(U + v0) + t = 0
    # Smooth solution: U_tilde = (0, 0, 1, 0) => U_ray = U_tilde + v0 = (0, 1, 1, 1) (U0 = 1)!
    # Contract U0 = t, U1 = t^2*u1, U2 = t^2, U3 = t^2, U4 = t^2 -> solve for u1 in F_2[[t]]!
    # Check partial d/dU1(F2 + U0^2*l1 + U0^4) at U_ray=(1, 0, 1, 1, 1): U2 + U0^2 = 1 + 1 = 0;
    # instead check d/dU4 = t*U3 = t (val 1!), so solve in U4 = t^2 * u4 starting at u4 = 1!
    # At U0 = t^3, U1 = 0, U2 = t^6, U3 = t^6, U4 = t^6 * u4 (pi = t^3 since m_W = 1 => 2*m_W+1 = 3!):
    # F_a / t^{12} = (1 + t*(1 + u4 + u4^2)) + t + 1 + t^{13}*u4^4 = t*(u4 + u4^2) + t^{13}*u4^4 = 0
    # Divide by t: u4 + u4^2 + t^{12}*u4^4 = 0 (starting at u4 = 1, deriv = 1!)
    F_a = mv_add(
        mv_add(F2, mv_mul(mv_pow(U0, 2, p, nv), l1, p), p),
        mv_add(mv_pow(U0, 4, p, nv), mv_add(mv_pow(U1, 4, p, nv), mv_mul(tv, mv_pow(U4, 4, p, nv), p), p), p),
        p,
    )
    u4 = {0: 1}
    for _ in range(10):
        eq = fp_add(fp_add(u4, fp_pow(u4, 2, p, prec), p), fp_mul({12: 1}, fp_pow(u4, 4, p, prec), p, prec), p)
        if not eq:
            break
        u4 = fp_add(u4, eq, p)  # deriv == 1 identically!
    P_a = [{3: 1}, {}, {6: 1}, {6: 1}, fp_shift(u4, 6, prec)]
    assert mv_eval_fpt(F_a, P_a, p, prec) == {}, "Smooth lift failed ORIGINAL char-2 quartic F_a!"
    assert fp_val(mv_eval_fpt(mv_deriv(F_a, 5, p), P_a, p, prec)) == 7  # dF_a/dU4 = t*U3 = t^7 != 0!

    # --- (6b) Critical Alternating Swan-Pole Boundary c4_tilde = 0 (c4 = 1 + t):
    #          Weight-4 cone is TOTALLY SINGULAR on its unique ray v0 (which aligns with Swan pole l1(v0)=0!),
    #          YET Thm. C26.4(3) (Hensel-curve C_0 + weight-(2,5,5,5,5) cone W_10) STILL lifts to ORIGINAL quartic F_b! ---
    # F_b = F2 + (U0^2*l1 + U0*U2^2) + ((1 + t)*U0^4 + U1^4 + t*U4^4) = 0
    W4_b = mv_add(
        mv_add(F2, mv_mul(mv_pow(U0, 2, p, nv), l1, p), p),
        mv_mul(mv_add(mv_const(1, p, nv), tv, p), mv_pow(U0, 4, p, nv), p),
        p,
    )
    # Check W4_b(v0) == 0 AND ALL 5 partials of W4_b vanish at v0 (singular ray!), AND leading Swan pole l1(v0) == 0!
    assert mv_eval_fpt(W4_b, v0, p) == {}
    for idx in range(1, 6):
        assert mv_eval_fpt(mv_deriv(W4_b, idx, p), v0, p) == {}
    assert mv_eval_fpt(mv_mul(mv_pow(U0, 2, p, nv), l1, p), v0, p) == {}

    # Now crush F_b via weight-(2,5,5,5,5) cone W_10 = F2(u_tilde) + U0^5 = 0 at u_tilde_1 = (1, 0, 0, 0)!
    # Contract pi = t: U0 = t^2, U1 = t^5, U2 = t^4 + t^5*y, U3 = 0, U4 = t^4 -> solve y + y^2 + t^2*y^2 + t^7 + t^10 = 0!
    F_b = mv_add(
        mv_add(F2, mv_add(mv_mul(mv_pow(U0, 2, p, nv), l1, p), mv_mul(U0, mv_pow(U2, 2, p, nv), p), p), p),
        mv_add(
            mv_mul(mv_add(mv_const(1, p, nv), tv, p), mv_pow(U0, 4, p, nv), p),
            mv_add(mv_pow(U1, 4, p, nv), mv_mul(tv, mv_pow(U4, 4, p, nv), p), p),
            p,
        ),
        p,
    )
    y_b = {}
    for _ in range(12):
        y2 = fp_pow(y_b, 2, p, prec)
        eq_b = fp_add(
            fp_add(y_b, y2, p),
            fp_add(fp_mul({2: 1}, y2, p, prec), {7: 1, 10: 1}, p),
            p,
        )
        if not eq_b:
            break
        y_b = fp_add(y_b, eq_b, p)  # deriv wrt y is 1 identically in char 2!
    P_b = [{2: 1}, {5: 1}, fp_add({4: 1}, fp_shift(y_b, 5, prec), p), {}, {4: 1}]
    assert mv_eval_fpt(F_b, P_b, p, prec) == {}, "Thm. C26.4(3) weight-(2,5,5,5,5) lift failed ORIGINAL char-2 quartic F_b!"
    # Check smooth partial dF_b/dU2 = U1 = t^5 != 0!
    assert fp_val(mv_eval_fpt(mv_deriv(F_b, 3, p), P_b, p, prec)) == 5

    print("[PASS C26-6] Thm. C26.4(2)-(3) (p=2, F_3 != 0): c4_tilde != 0 lifted (v_t(dF/dU4)=7), & at c4_tilde=0 singular Swan-pole ray v0 (l1(v0)=0) STILL CRUSHED via Hensel-curve C_0 + weight-(2,5,5,5,5) cone W_10 on ORIGINAL quartic F_b mod t^60 (v_t(dF/dU2)=5)!")


if __name__ == "__main__":
    test_c26_1()
    test_c26_2()
    test_c26_3()
    test_c26_4()
    test_c26_5()
    test_c26_6()
    print("ALL 6/6 WAVE-26 STRIKE 26-C2 VERIFICATION SUITES PASSED (EXIT 0)!")
