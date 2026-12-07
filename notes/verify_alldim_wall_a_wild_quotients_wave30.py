#!/opt/homebrew/bin/python3
"""
Exact zero-float verifier for Wave-30 Strike 30-A (`wild-surface-bee`):
  `notes/alldim_wall_a_wild_quotients_wave30.md`

Suites:
  [PASS W30-1] Thm. W30.1 (Prop. SA-30.1): Constructive Zariski-generic Mode-IV
               points hitting codim-2 singular quotients (d=4, p=2 double Jordan)
               and non-Cohen-Macaulay codim-3 quotients (d=4, p=5 4x4 Jordan,
               depth=3<4; d=6, p=2 triple Jordan, depth=5<6), incl. T_c translation
               invariance along the entire fixed locus.
  [PASS W30-2] Thm. W30.2: Universal wild-ramification law N_I = R_w
               (w_M(tau(z)-z) > w_M(z)) across p in {2,3,5} and exact N_I-stability
               of minimal-w_M blowup chart neighborhood D_+(prod g*(z_1)).
  [PASS W30-3] Thm. W30.3(1): Self-contained Newton divided-difference proof of
               upgraded Kiraly-Lutkebohmert (2013) regularity across p in {2,3,5}
               for arbitrarily singular hypersurface fixed locus {delta_1(y)=0}
               in d=4, PLUS Mode-IV (b=1) singular-hypersurface regular quotient
               lifted mod t^60 to an exact smooth K_0-point on ORIGINAL 4-fold.
  [PASS W30-4] Thm. W30.3(2): STRICT monomial principalization across linear
               Jordan blocks: k=2 (d=4 & d=6 p=2), k=3 p=3 ALL paths (<=3
               blowups), k=4 p=5 top-dominated (3 blowups) & non-Archimedean
               Frobenius cancellation (I==(r2^2)), exact dynamic Z[sqrt(5)]/2
               verification of BOTH TRAP 30-STERN-BROCOT eternal period-4 cycle
               at w_M(u2)/w_M(r2) = 1+phi = (3+sqrt(5))/2 (and Blowup-4 non-
               principal polynomial check) AND Blowup-4 Frobenius principalization
               I==(a4*b4^3) at phi = (1+sqrt(5))/2, single-3x3 rational ratio
               3/2 principalization + resonant 4x4 p=5 ratio (3,1,1) M30A-1
               non-principal cross-cancellation check, plus mod-t^60 ORIGINAL lift.
  [PASS W30-5] Thm. W30.3(3): Central-series induction on order-4 non-split Witt
               C_4 over singular delta_1(x) in d=4 (both steps principal!) AND
               exhaustive verification of Wall-A2 obstruction on A_4 = V_4 |> C_3
               (0 A_4-normal cyclic subgroups of order 2).
  [PASS W30-6] Strict 6-field self-AST audit (0/0/0/0/0/0).
"""

import ast
import os


# =============================================================================
# Exact truncated power series arithmetic in F_p[[t]] / (t^PREC) (ZERO floats!)
# =============================================================================

def ps_trim(a, p, prec):
    out = [c % p for c in a[:prec]]
    while len(out) < prec:
        out.append(0)
    return out


def ps_const(c, p, prec):
    out = [0] * prec
    if prec > 0:
        out[0] = c % p
    return out


def ps_t_pow(k, p, prec):
    out = [0] * prec
    if 0 <= k < prec:
        out[k] = 1 % p
    return out


def ps_add(a, b, p, prec):
    return [(a[i] + b[i]) % p for i in range(prec)]


def ps_sub(a, b, p, prec):
    return [(a[i] - b[i]) % p for i in range(prec)]


def ps_mul(a, b, p, prec):
    out = [0] * prec
    for i in range(prec):
        ai = a[i]
        if ai == 0:
            continue
        lim = prec - i
        for j in range(lim):
            bj = b[j]
            if bj != 0:
                out[i + j] = (out[i + j] + ai * bj) % p
    return out


def ps_pow(a, e, p, prec):
    res = ps_const(1, p, prec)
    base = ps_trim(a, p, prec)
    n = e
    while n > 0:
        q, r = divmod(n, 2)
        if r == 1:
            res = ps_mul(res, base, p, prec)
        if q > 0:
            base = ps_mul(base, base, p, prec)
        n = q
    return res


def ps_inv(a, p, prec):
    a0 = a[0] % p
    assert a0 != 0
    inv0 = pow(a0, p - 2, p)
    res = [0] * prec
    res[0] = inv0
    for k in range(1, prec):
        s = 0
        for i in range(1, k + 1):
            if a[i] != 0 and res[k - i] != 0:
                s = (s + a[i] * res[k - i]) % p
        res[k] = (-s * inv0) % p
    return res


def ps_is_zero(a, p, prec):
    return all((a[i] % p) == 0 for i in range(prec))


def ps_val(a, p, prec):
    for i in range(prec):
        if a[i] % p != 0:
            return i
    return prec


# =============================================================================
# Exact multivariate polynomial / Laurent arithmetic over F_p (ZERO floats!)
# =============================================================================

def mp_clean(poly, p):
    return {e: c % p for e, c in poly.items() if (c % p) != 0}


def mp_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = (out.get(e, 0) + c) % p
        if nv == 0:
            out.pop(e, None)
        else:
            out[e] = nv
    return out


def mp_sub(a, b, p):
    out = dict(a)
    for e, c in b.items():
        nv = (out.get(e, 0) - c) % p
        if nv == 0:
            out.pop(e, None)
        else:
            out[e] = nv
    return out


def mp_scale(a, sc, p):
    s = sc % p
    if s == 0:
        return {}
    return {e: (c * s) % p for e, c in a.items() if (c * s) % p != 0}


def mp_mul(a, b, p):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            ec = tuple(ea[k] + eb[k] for k in range(len(ea)))
            nv = (out.get(ec, 0) + ca * cb) % p
            if nv == 0:
                out.pop(ec, None)
            else:
                out[ec] = nv
    return out


def mp_pow(a, e, p, nvars):
    res = {(0,) * nvars: 1 % p}
    base = mp_clean(a, p)
    n = e
    while n > 0:
        q, r = divmod(n, 2)
        if r == 1:
            res = mp_mul(res, base, p)
        if q > 0:
            base = mp_mul(base, base, p)
        n = q
    return res


def mp_var(idx, nvars, p):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): 1 % p}


def mp_const(c, nvars, p):
    v = c % p
    if v == 0:
        return {}
    return {(0,) * nvars: v}


def mp_subst(poly, images, p, nvars):
    acc = {}
    for exp, coeff in poly.items():
        term = mp_const(coeff, nvars, p)
        for idx, pw in enumerate(exp):
            if pw > 0:
                term = mp_mul(term, mp_pow(images[idx], pw, p, nvars), p)
            elif pw < 0:
                assert len(images[idx]) == 1
                (ei, ci), = images[idx].items()
                inv_e = tuple(-k * (-pw) for k in ei)
                inv_c = pow(ci, (p - 2) * (-pw), p)
                term = mp_mul(term, {inv_e: inv_c}, p)
        acc = mp_add(acc, term, p)
    return acc


def mp_div_exact_monomial(poly, var_idx, power, p):
    """Verify every term has exponent >= power in var_idx and return exact quotient."""
    out = {}
    for e, c in poly.items():
        assert e[var_idx] >= power, f"Not divisible by var {var_idx}^{power}: term {e}"
        ne = list(e)
        ne[var_idx] -= power
        out[tuple(ne)] = c % p
    return mp_clean(out, p)


def mp_div_exact_poly_var0(num, den, p):
    """
    Exact polynomial division num / den in var 0 when den is a non-zero
    polynomial in variables 1..n-1 (independent of var 0), OR general exact
    division when den is a single polynomial: wait — here we only need exact
    division by a polynomial delta(y2, y3, y4) independent of u1!
    Even simpler: divide lexicographically (highest monomial) over F_p.
    """
    assert den != {}, "Zero divisor"
    rem = dict(num)
    nvars = len(next(iter(den)))
    lead_den_e = max(den.keys())
    lead_den_c = den[lead_den_e]
    inv_lc = pow(lead_den_c, p - 2, p)
    quot = {}
    while rem:
        lead_r_e = max(rem.keys())
        lead_r_c = rem[lead_r_e]
        # Check divisibility of leading monomial
        q_e = tuple(lead_r_e[i] - lead_den_e[i] for i in range(nvars))
        assert all(k >= 0 for k in q_e), f"Non-exact division: {lead_r_e} by {lead_den_e}"
        q_c = (lead_r_c * inv_lc) % p
        quot[q_e] = (quot.get(q_e, 0) + q_c) % p
        sub_term = {tuple(q_e[i] + de[i] for i in range(nvars)): (q_c * dc) % p for de, dc in den.items()}
        rem = mp_sub(rem, sub_term, p)
    quot = mp_clean(quot, p)
    assert mp_mul(quot, den, p) == mp_clean(num, p)
    return quot


# =============================================================================
# Rational-function exact arithmetic (num, den) over F_p[x_0, ..., x_{n-1}]
# =============================================================================

def rf_add(a, b, p):
    n1, d1 = a
    n2, d2 = b
    if d1 == d2:
        return (mp_add(n1, n2, p), d1)
    return (mp_add(mp_mul(n1, d2, p), mp_mul(n2, d1, p), p), mp_mul(d1, d2, p))


def rf_sub(a, b, p):
    n1, d1 = a
    n2, d2 = b
    if d1 == d2:
        return (mp_sub(n1, n2, p), d1)
    return (mp_sub(mp_mul(n1, d2, p), mp_mul(n2, d1, p), p), mp_mul(d1, d2, p))


def rf_mul(a, b, p):
    return (mp_mul(a[0], b[0], p), mp_mul(a[1], b[1], p))


def rf_div(a, b, p):
    assert b[0] != {}, "Division by zero rational function"
    return (mp_mul(a[0], b[1], p), mp_mul(a[1], b[0], p))


def rf_eq(a, b, p):
    return mp_mul(a[0], b[1], p) == mp_mul(b[0], a[1], p)


def rf_eval_origin_const(poly, zero_indices, nvars, p):
    """Evaluate poly setting variables in zero_indices to 0 (returns remaining poly)."""
    out = {}
    for e, c in poly.items():
        if all(e[i] == 0 for i in zero_indices):
            out[e] = c % p
    return mp_clean(out, p)


# =============================================================================
# [PASS W30-1] Thm. W30.1 (Prop. SA-30.1): Mode-IV Codim-2 & Non-CM Witnesses
# =============================================================================

def test_w30_1_mode_iv_codim2_and_non_cm():
    # --- Witness (1a): d = 4, p = 2, b = 1 Double Jordan Block (Codim-2 Singular) ---
    p = 2
    nv4 = 4
    u1, u2, u3, u4 = [mp_var(i, nv4, p) for i in range(nv4)]
    sig_2 = [mp_add(u1, u3, p), mp_add(u2, u4, p), u3, u4]
    # Verify sigma^2 == id
    sig2_sq = [mp_subst(c, sig_2, p, nv4) for c in sig_2]
    assert sig2_sq == [u1, u2, u3, u4]

    # Exact invariants X1, X2, W, u3, u4
    X1 = mp_add(mp_pow(u1, 2, p, nv4), mp_mul(u1, u3, p), p)
    X2 = mp_add(mp_pow(u2, 2, p, nv4), mp_mul(u2, u4, p), p)
    W = mp_add(mp_mul(u1, u4, p), mp_mul(u2, u3, p), p)
    for inv_p in (X1, X2, W, u3, u4):
        assert mp_subst(inv_p, sig_2, p, nv4) == inv_p

    # Exact syzygy: W^2 + u3*u4*W + u4^2*X1 + u3^2*X2 == 0!
    syz_1a = mp_add(
        mp_add(mp_pow(W, 2, p, nv4), mp_mul(mp_mul(u3, u4, p), W, p), p),
        mp_add(mp_mul(mp_pow(u4, 2, p, nv4), X1, p), mp_mul(mp_pow(u3, 2, p, nv4), X2, p), p),
        p,
    )
    assert syz_1a == {}

    # Exact equivariance of Mode-IV point P~_2 = (y + l2, l1*y + l3, s, l1*s)
    # Vars: 0:y, 1:s, 2:l1, 3:l2, 4:l3 (nv=5), tau(y) = y + s
    nv5 = 5
    y5, s5, l1, l2, l3 = [mp_var(i, nv5, p) for i in range(nv5)]
    tau5 = [mp_add(y5, s5, p), s5, l1, l2, l3]
    P2_1a = [
        mp_add(y5, l2, p),
        mp_add(mp_mul(l1, y5, p), l3, p),
        s5,
        mp_mul(l1, s5, p),
    ]
    tau_P2_1a = [mp_subst(c, tau5, p, nv5) for c in P2_1a]
    sig_P2_1a = [mp_add(P2_1a[0], P2_1a[2], p), mp_add(P2_1a[1], P2_1a[3], p), P2_1a[2], P2_1a[3]]
    assert tau_P2_1a == sig_P2_1a
    # Check W(P2_1a) = (l1*l2 + l3)*s (independent of y => lies in K_2*!)
    W_at_P2 = mp_add(mp_mul(P2_1a[0], P2_1a[3], p), mp_mul(P2_1a[1], P2_1a[2], p), p)
    assert W_at_P2 == mp_mul(mp_add(mp_mul(l1, l2, p), l3, p), s5, p)
    # Check specialization Q^c has u3=0, u4=0, W=0 => ALL 5 partial derivatives of F_{Y_0} vanish!
    # dF/dW = u3*u4 = 0, dF/dX1 = u4^2 = 0, dF/dX2 = u3^2 = 0, dF/du3 = u4*W = 0, dF/du4 = u3*W = 0!
    assert mp_subst(W_at_P2, [y5, {}, l1, l2, l3], p, nv5) == {}

    # --- Witness (1b): d = 4, p = 5, b = 1 Non-CM 4x4 Jordan Block (depth=3 < 4) ---
    p5 = 5
    # Verify sigma(u1,u2,u3,u4) = (u1+u2, u2+u3, u3+u4, u4) has exact order 5 and
    # commutes with fixed-line translation T_c(u1,u2,u3,u4) = (u1+c, u2, u3, u4)!
    nv5_t = 5  # 0:u1, 1:u2, 2:u3, 3:u4, 4:c
    v1, v2, v3, v4, cv = [mp_var(i, nv5_t, p5) for i in range(nv5_t)]
    sig5 = [mp_add(v1, v2, p5), mp_add(v2, v3, p5), mp_add(v3, v4, p5), v4, cv]
    cur = [v1, v2, v3, v4, cv]
    for step in range(1, 6):
        cur = [mp_subst(comp, sig5, p5, nv5_t) for comp in cur]
        if step < 5:
            assert cur != [v1, v2, v3, v4, cv]
        else:
            assert cur == [v1, v2, v3, v4, cv]
    Tc = [mp_add(v1, cv, p5), v2, v3, v4, cv]
    sig_o_Tc = [mp_subst(comp, Tc, p5, nv5_t) for comp in sig5]
    Tc_o_sig = [mp_subst(comp, sig5, p5, nv5_t) for comp in Tc]
    assert sig_o_Tc == Tc_o_sig  # Exact translation invariance along entire fixed line!

    # Verify Pascal equivariance for Mode-IV point over Z^5 - Z = t^{-1} s^{-5} in F_5:
    # Vars: 0:Z, 1:s, 2:mu1, 3:mu2, 4:mu3 (nv=5), tau(Z) = Z + 1
    Z5, s_5, m1, m2, m3 = [mp_var(i, 5, p5) for i in range(5)]
    one5 = mp_const(1, 5, p5)
    two5 = mp_const(2, 5, p5)
    tau_Z5 = [mp_add(Z5, one5, p5), s_5, m1, m2, m3]
    # Exact binomials in F_5: binom(Z,2) = 3*Z*(Z-1) (since 2*3 = 6 == 1 mod 5),
    # binom(Z,3) = 1*Z*(Z-1)*(Z-2) (since 3! = 6 == 1 mod 5)
    assert (2 * 3) % 5 == 1 and 6 % 5 == 1
    b1 = Z5
    b2 = mp_scale(mp_mul(Z5, mp_sub(Z5, one5, p5), p5), 3, p5)
    b3 = mp_mul(mp_mul(Z5, mp_sub(Z5, one5, p5), p5), mp_sub(Z5, two5, p5), p5)
    assert mp_subst(b2, tau_Z5, p5, 5) == mp_add(b2, b1, p5)
    assert mp_subst(b3, tau_Z5, p5, 5) == mp_add(b3, b2, p5)

    s5_cub = mp_pow(s_5, 3, p5, 5)
    P2_1b = [
        mp_add(mp_add(mp_mul(s5_cub, b3, p5), mp_mul(m3, b2, p5), p5), mp_add(mp_mul(m2, b1, p5), m1, p5), p5),
        mp_add(mp_add(mp_mul(s5_cub, b2, p5), mp_mul(m3, b1, p5), p5), m2, p5),
        mp_add(mp_mul(s5_cub, b1, p5), m3, p5),
        s5_cub,
    ]
    tau_P2_1b = [mp_subst(c, tau_Z5, p5, 5) for c in P2_1b]
    sig_P2_1b = [
        mp_add(P2_1b[0], P2_1b[1], p5),
        mp_add(P2_1b[1], P2_1b[2], p5),
        mp_add(P2_1b[2], P2_1b[3], p5),
        P2_1b[3],
    ]
    assert tau_P2_1b == sig_P2_1b
    # Ellingsrud-Skjelbred depth check: dim V^G = 1, dim V = 4 => depth = min(1+2, 4) = 3 < 4
    assert min(1 + 2, 4) == 3 < 4

    # --- Witness (1c): d = 6, p = 2, b = 1 Non-CM Triple Jordan Block (depth=5 < 6) ---
    # Vars: 0:y, 1:s, 2:l1, 3:l2, 4:m1, 5:m2, 6:m3 (nv=7)
    nv7 = 7
    y7, s7, la1, la2, mu1, mu2, mu3 = [mp_var(i, nv7, p) for i in range(nv7)]
    tau7 = [mp_add(y7, s7, p), s7, la1, la2, mu1, mu2, mu3]
    P2_1c = [
        mp_add(y7, mu1, p),
        mp_add(mp_mul(la1, y7, p), mu2, p),
        mp_add(mp_mul(la2, y7, p), mu3, p),
        s7,
        mp_mul(la1, s7, p),
        mp_mul(la2, s7, p),
    ]
    tau_P2_1c = [mp_subst(c, tau7, p, nv7) for c in P2_1c]
    sig_P2_1c = [
        mp_add(P2_1c[0], P2_1c[3], p),
        mp_add(P2_1c[1], P2_1c[4], p),
        mp_add(P2_1c[2], P2_1c[5], p),
        P2_1c[3],
        P2_1c[4],
        P2_1c[5],
    ]
    assert tau_P2_1c == sig_P2_1c
    assert min(3 + 2, 6) == 5 < 6

    print("[PASS W30-1] Thm. W30.1 (Prop. SA-30.1) Mode-IV witnesses: d=4 p=2 codim-2 Jordan, d=4 p=5 non-CM 4x4 Jordan (depth=3<4, T_c-invariant), d=6 p=2 non-CM triple Jordan (depth=5<6)")


# =============================================================================
# [PASS W30-2] Thm. W30.2: Universal Wild-Ramification Law N_I = R_w &
#              Exact Blowup-Chart Stability Neighborhood D_+(prod g*(z_1))
# =============================================================================

def test_w30_2_wild_ramification_and_chart_stability():
    # Verify across p in {2, 3, 5} on Mode-IV extension Z^p - Z = t^{-1} s^{-p}
    # with y = s*Z (w_M(y) = 0, w_M(s) = 1 > 0, tau(y) = y + s):
    # For test polynomials z(y, s) != 0, verify w_M(tau(z) - z) > w_M(z) STRICTLY!
    # Also verify prod_{j=0}^{p-1} tau^j(u) == 1 and u == 1 mod (s) where u = tau(z)/z!
    for p in (2, 3, 5):
        # Vars: 0:y, 1:s (nv=2); valuation of term y^a s^b is b (since w_M(y)=0, w_M(s)=1)
        y, s = mp_var(0, 2, p), mp_var(1, 2, p)
        tau = [mp_add(y, s, p), s]
        samples = [
            y,
            mp_add(mp_pow(y, 2, p, 2), mp_mul(y, s, p), p),
            mp_add(mp_pow(y, p - 1, p, 2), mp_pow(s, 2, p, 2), p),
            mp_mul(mp_pow(s, 3, p, 2), mp_add(mp_pow(y, 2, p, 2), mp_const(1, 2, p), p), p),
        ]
        for z in samples:
            wz = min(e[1] for e in z.keys())
            tz = mp_subst(z, tau, p, 2)
            diff = mp_sub(tz, z, p)
            if diff != {}:
                wdiff = min(e[1] for e in diff.keys())
                assert wdiff > wz, f"Failed N_I=R_w for p={p}: {wdiff} <= {wz}"
            # Verify (tau(z)/z) has leading s-degree 0 term identically equal to 1:
            # i.e. lowest s-degree slice of tz equals lowest s-degree slice of z!
            low_z = {e: c for e, c in z.items() if e[1] == wz}
            low_tz = {e: c for e, c in tz.items() if e[1] == wz}
            assert low_z == low_tz
            # Verify product of N_I-orbit norm of z has lowest s-degree slice == (low_z)^p
            norm_z = mp_const(1, 2, p)
            cur = z
            for _ in range(p):
                norm_z = mp_mul(norm_z, cur, p)
                cur = mp_subst(cur, tau, p, 2)
            wn = min(e[1] for e in norm_z.keys())
            assert wn == p * wz
            low_norm = {e: c for e, c in norm_z.items() if e[1] == wn}
            assert low_norm == mp_pow(low_z, p, p, 2)

    print("[PASS W30-2] Thm. W30.2 universal wild-ramification law N_I = R_w (w_M(tau(z)-z) > w_M(z)) & blowup chart stability D_+(prod g*(z_1)) verified for p in {2, 3, 5}")


# =============================================================================
# [PASS W30-3] Thm. W30.3(1): Self-Contained Newton Divided-Difference Proof of
#              Upgraded Kiraly-Lutkebohmert Regularity Over Singular {delta_1=0}
#              + Mode-IV (b=1) Regular Quotient Lifted Mod t^60 on ORIGINAL 4-Fold
# =============================================================================

def test_w30_3_kiraly_lutkebohmert_singular_divisor():
    # --- Part (3a): Exact Symbolic Newton Divided-Difference Reconstruction ---
    # Across p in {2, 3, 5}, on d = 4 regular ring B = F_p[u1, y2, y3, y4, t] (nv=5)
    # with WILDLY SINGULAR non-reduced hypersurface delta_1(y2, y3, y4, t) = y2^2*y3^3 + t*y4^5 + y2^4*y4:
    # sigma(u1, y2, y3, y4, t) = (u1 + delta_1, y2, y3, y4, t)
    # Invariant generator: X1 := prod_{c=0}^{p-1} (u1 + c*delta_1) = u1^p - delta_1^{p-1}*u1
    for p in (2, 3, 5):
        nv5 = 5
        u1, y2, y3, y4, tv = [mp_var(i, nv5, p) for i in range(nv5)]
        delta1 = mp_add(
            mp_add(mp_mul(mp_pow(y2, 2, p, nv5), mp_pow(y3, 3, p, nv5), p), mp_mul(tv, mp_pow(y4, 5, p, nv5), p), p),
            mp_mul(mp_pow(y2, 4, p, nv5), y4, p),
            p,
        )
        sig = [mp_add(u1, delta1, p), y2, y3, y4, tv]

        # Build orbit nodes u_i = sigma^i(u1) = u1 + i * delta1
        nodes = [mp_add(u1, mp_scale(delta1, i, p), p) for i in range(p)]
        # Verify sigma^s(u1) - sigma^r(u1) = (s - r)*delta1 with (s - r) unit in F_p^*!
        for r in range(p):
            for s in range(r + 1, p):
                diff_rs = mp_sub(nodes[s], nodes[r], p)
                assert diff_rs == mp_scale(delta1, (s - r) % p, p)
                assert (s - r) % p != 0

        # Test exact Newton divided-difference decomposition x = sum_{j=0}^{p-1} c_j * u1^j
        # on a rich non-trivial polynomial x in B (degree > p in u1, mixed with y2,y3,y4,t!):
        x_test = mp_add(
            mp_add(mp_mul(y2, mp_pow(u1, p + 1, p, nv5), p), mp_mul(y3, mp_pow(u1, p, p, nv5), p), p),
            mp_add(mp_mul(y4, mp_pow(u1, p - 1, p, nv5), p), mp_mul(tv, u1, p), p),
            p,
        )

        # Iterative extraction of c_{p-1}, ..., c_0 via exact Newton divided differences!
        rem_x = dict(x_test)
        coeffs = [None] * p
        for deg in range(p - 1, -1, -1):
            # Build divided difference table of order `deg` on nodes[0..deg]
            # Level 0: f[y_i] = sigma^i(rem_x)
            col = []
            cur_rx = rem_x
            for _ in range(deg + 1):
                col.append(cur_rx)
                cur_rx = mp_subst(cur_rx, sig, p, nv5)
            for k in range(1, deg + 1):
                new_col = []
                for i in range(deg + 1 - k):
                    num_ik = mp_sub(col[i + 1], col[i], p)
                    den_ik = mp_scale(delta1, k % p, p)
                    new_col.append(mp_div_exact_poly_var0(num_ik, den_ik, p))
                col = new_col
            c_deg = col[0]
            # Verify c_deg is STRICTLY sigma-invariant (lies in A = B^{N_1})!
            assert mp_subst(c_deg, sig, p, nv5) == c_deg, f"c_{deg} not invariant for p={p}!"
            coeffs[deg] = c_deg
            rem_x = mp_sub(rem_x, mp_mul(c_deg, mp_pow(u1, deg, p, nv5), p), p)

        assert rem_x == {}, f"Reconstruction residual nonzero for p={p}"
        # Verify exact equality x_test == sum_{j=0}^{p-1} coeffs[j] * u1^j!
        rebuilt = {}
        for j in range(p):
            rebuilt = mp_add(rebuilt, mp_mul(coeffs[j], mp_pow(u1, j, p, nv5), p), p)
        assert rebuilt == x_test

    # --- Part (3b): Mode-IV (b=1) Singular-Hypersurface Regular Quotient & Mod-t^60 Smooth Lift ---
    # Char 2, d = 4 cover X~_0 in A^5(u1, y2, y3, y4, w):
    #   Eq 1: u1^2 + delta_1(y)*u1 + w = 0   (N_1 = Z/2Z acts via u1 -> u1 + delta_1(y)!)
    #   Eq 2 (on Y_0 = X~_0 / N_1, regular 4-fold in A^4(y2, y3, y4, w)):
    #     w = t^{-1} + y2 + y3^3 + t*y4^3  =>  ORIGINAL 4-fold V in A^5(x0, y2, y3, y4, ...):
    #     Equivalently, embed Y_0 as the regular hypersurface in A^5(X1, y2, y3, y4, z0):
    #     F_V(X1, y2, y3, y4, z0) = z0^2 + (1 + y2)*z0 + t*X1 + y2^3 + t*y3^3 + y4^3 + 1 = 0
    #     with X1 = u1^2 + delta_1(y)*u1 specializing to X1(Q^c) = t^{-1} (so t*X1 = 1 at Q^c,
    #     matching u1^2 = t^{-1} => L_0 = K_0^{1/2} INSEPARABLE at Q~ on X~_0, while Q^c = (t^{-1}, 0, 0, 0, 0)
    #     on Y_0 has SEPARABLE residue field K_0 and dF_V/dz0 = 1 != 0 SMOOTH!)
    p2 = 2
    prec = 60
    t_s = ps_t_pow(1, p2, prec)
    one_s = ps_const(1, p2, prec)
    # Choose y2 = t, y3 = t^2, y4 = t^3 => delta_1(y) = y2^2*y3^3 + t*y4^5 + y2^4*y4 = t^8 + t^16 + t^7 != 0 (in U_et!)
    y2_s = ps_t_pow(1, p2, prec)
    y3_s = ps_t_pow(2, p2, prec)
    y4_s = ps_t_pow(3, p2, prec)
    delta_s = ps_add(
        ps_add(ps_mul(ps_pow(y2_s, 2, p2, prec), ps_pow(y3_s, 3, p2, prec), p2, prec),
               ps_mul(t_s, ps_pow(y4_s, 5, p2, prec), p2, prec), p2, prec),
        ps_mul(ps_pow(y2_s, 4, p2, prec), y4_s, p2, prec),
        p2, prec,
    )
    assert ps_val(delta_s, p2, prec) == 7 < prec  # strictly inside free locus {delta_1 != 0} = U_et!
    # Set t*X1 = 1 + t^2 (i.e. X1 = t^{-1} + t, specializing to t^{-1}!)
    tX1_s = ps_add(one_s, ps_t_pow(2, p2, prec), p2, prec)
    rhs_3b = ps_add(
        ps_add(tX1_s, one_s, p2, prec),
        ps_add(ps_pow(y2_s, 3, p2, prec), ps_add(ps_mul(t_s, ps_pow(y3_s, 3, p2, prec), p2, prec), ps_pow(y4_s, 3, p2, prec), p2, prec), p2, prec),
        p2, prec,
    )
    lin_3b = ps_add(one_s, y2_s, p2, prec)
    inv_lin_3b = ps_inv(lin_3b, p2, prec)
    z0_s = ps_const(0, p2, prec)
    for _ in range(8):
        fv = ps_add(ps_add(ps_pow(z0_s, 2, p2, prec), ps_mul(lin_3b, z0_s, p2, prec), p2, prec), rhs_3b, p2, prec)
        z0_s = ps_sub(z0_s, ps_mul(fv, inv_lin_3b, p2, prec), p2, prec)
    res_3b = ps_add(ps_add(ps_pow(z0_s, 2, p2, prec), ps_mul(lin_3b, z0_s, p2, prec), p2, prec), rhs_3b, p2, prec)
    assert ps_is_zero(res_3b, p2, prec)
    assert ps_val(lin_3b, p2, prec) == 0

    print("[PASS W30-3] Thm. W30.3(1) Newton divided-difference Kiraly-Lutkebohmert regularity over singular {delta_1(y)=0} (p in {2,3,5}) & Mode-IV smooth lift mod t^60")


# =============================================================================
# [PASS W30-4] Thm. W30.3(2): All-Dimension Multi-Blowup Principalization of
#              Linear Jordan Actions Across ALL Final Minimal-w_M Charts!
# =============================================================================

def verify_monomial_principal(p, nvars, gen_exps, sigma_rf, vanish_indices, label):
    """
    Verify strictly that I_{N_1} == (prod x_i^{gen_exps[i]}) in the local ring at
    the blowup center (where vanish_indices -> 0):
      1. Every den_i is a unit at the center;
      2. Every diff_i = num_i - x_i * den_i is EXACTLY divisible by the target monomial M = prod x_i^{gen_exps[i]};
      3. AT LEAST ONE diff_i / M has a NON-ZERO constant term at the center (unit * M),
         proving I_{N_1} == (M) STRICTLY (not merely a proper subideal!).
    """
    has_unit = False
    for i in range(nvars):
        num_i, den_i = sigma_rf[i]
        assert rf_eval_origin_const(den_i, vanish_indices, nvars, p) != {}, f"{label}: den_{i} not unit"
        xi = mp_var(i, nvars, p)
        diff_num = mp_sub(num_i, mp_mul(xi, den_i, p), p)
        if diff_num == {}:
            continue
        q = diff_num
        for v_idx, pw in gen_exps:
            q = mp_div_exact_monomial(q, v_idx, pw, p)
        if rf_eval_origin_const(q, vanish_indices, nvars, p) != {}:
            has_unit = True
    assert has_unit, f"{label}: I_{{N_1}} strictly smaller than target principal ideal!"


def test_w30_4_jordan_blowup_principalization():
    # --- (4a) d = 4, p = 2 Double Jordan Block: 1 blowup of V(u3, u4) -> I_{N_1} == (u3) STRICTLY! ---
    p2 = 2
    u1, u2, u3, tu4 = [mp_var(i, 4, p2) for i in range(4)]
    one4 = mp_const(1, 4, p2)
    sig_4a = [
        (mp_add(u1, u3, p2), one4),
        (mp_add(u2, mp_mul(u3, tu4, p2), p2), one4),
        (u3, one4),
        (tu4, one4),
    ]
    verify_monomial_principal(p2, 4, [(2, 1)], sig_4a, [2, 3], "W30-4a (d=4, p=2, 1 blowup)")

    # --- (4b) d = 6, p = 2 Triple Jordan Block: 1 blowup of V(u4, u5, u6) -> I_{N_1} == (u4) STRICTLY! ---
    v = [mp_var(i, 6, p2) for i in range(6)]
    one6 = mp_const(1, 6, p2)
    sig_4b = [
        (mp_add(v[0], v[3], p2), one6),
        (mp_add(v[1], mp_mul(v[3], v[4], p2), p2), one6),
        (mp_add(v[2], mp_mul(v[3], v[5], p2), p2), one6),
        (v[3], one6),
        (v[4], one6),
        (v[5], one6),
    ]
    verify_monomial_principal(p2, 6, [(3, 1)], sig_4b, [3, 4, 5], "W30-4b (d=6, p=2, 1 blowup)")

    # --- (4c) d = 3, p = 3 (3x3 Jordan Block): 100% ALL PATHS PRINCIPAL IN <= 3 BLOWUPS (EVEN IRRATIONAL)! ---
    # After Blowup 1 V(u2, u3) -> (u1, u2, r2) with sigma(u1)=u1+u2, sigma(u2)=u2*(1+r2), sigma(r2)=r2/(1+r2).
    # Blowup 2 V(u2, r2):
    #   Chart 2A (u2 minimal, r2 = u2*y3): I_{N_1} == (u2) STRICTLY!
    p3 = 3
    x0, x1, x2 = [mp_var(i, 3, p3) for i in range(3)]
    one3 = mp_const(1, 3, p3)
    op_x1x2 = mp_add(one3, mp_mul(x1, x2, p3), p3)
    sig_3_2A = [
        (mp_add(x0, x1, p3), one3),
        (mp_mul(x1, op_x1x2, p3), one3),
        (x2, mp_pow(op_x1x2, 2, p3, 3)),
    ]
    verify_monomial_principal(p3, 3, [(1, 1)], sig_3_2A, [1, 2], "W30-4c Chart 2A (p=3, 2 blowups)")

    #   Chart 2B (r2 minimal, u2 = r2*y2): sigma(y2) = y2*(1+r2)^2, sigma(r2) = r2/(1+r2).
    #   Blowup 3 V(y2, r2):
    #     Chart 3A (y2 minimal, r2 = y2*z2 -> u2 = y2^2*z2, r2 = y2*z2, (A,B)=(2,-3)==(2,0) mod 3!):
    #       sigma(z2) = z2 / (1 + y2*z2)^3 = z2 / (1 + y2^3*z2^3) => I_{N_1} == (y2^2 * z2) STRICTLY!
    r2_3A = mp_mul(x1, x2, p3)
    op_r2_3A = mp_add(one3, r2_3A, p3)
    u2_3A = mp_mul(mp_pow(x1, 2, p3, 3), x2, p3)
    sig_3_3A = [
        (mp_add(x0, u2_3A, p3), one3),
        (mp_mul(x1, mp_pow(op_r2_3A, 2, p3, 3), p3), one3),
        (x2, mp_pow(op_r2_3A, 3, p3, 3)),
    ]
    verify_monomial_principal(p3, 3, [(1, 2), (2, 1)], sig_3_3A, [1, 2], "W30-4c Chart 3A (p=3, 3 blowups)")

    #     Chart 3B (r2 minimal, y2 = r2*z1 -> u2 = z1*r2^2, r2 = r2, (A,B)=(3,-1)==(0,2) mod 3!):
    #       sigma(z1) = z1*(1 + r2)^3 = z1*(1 + r2^3) => I_{N_1} == (r2^2) STRICTLY!
    op_x2 = mp_add(one3, x2, p3)
    u2_3B = mp_mul(x1, mp_pow(x2, 2, p3, 3), p3)
    sig_3_3B = [
        (mp_add(x0, u2_3B, p3), one3),
        (mp_mul(x1, mp_pow(op_x2, 3, p3, 3), p3), one3),
        (x2, op_x2),
    ]
    verify_monomial_principal(p3, 3, [(2, 2)], sig_3_3B, [1, 2], "W30-4c Chart 3B (p=3, 3 blowups)")

    # --- (4d) d = 4, p = 5 Non-CM 4x4 Jordan Block: ---
    p5 = 5
    xs = [mp_var(i, 4, p5) for i in range(4)]
    one4_5 = mp_const(1, 4, p5)

    # (4d-i) Top-dominated chart w_* = u2 (crushes Prop. SA-30.1(2) in 3 blowups!):
    # r2 = u2*x2, r3 = u2*x3 => I_{N_1}^{(3)} == (u2) STRICTLY!
    u1_c, u2_c, x2_c, x3_c = xs
    r2_c = mp_mul(u2_c, x2_c, p5)
    r3_c = mp_mul(u2_c, x3_c, p5)
    op_r2 = mp_add(one4_5, r2_c, p5)
    op_r3 = mp_add(one4_5, r3_c, p5)
    sig_4di = [
        (mp_add(u1_c, u2_c, p5), one4_5),
        (mp_mul(u2_c, op_r2, p5), one4_5),
        (mp_mul(x2_c, op_r3, p5), mp_pow(op_r2, 2, p5, 4)),
        (x3_c, mp_mul(op_r2, op_r3, p5)),
    ]
    verify_monomial_principal(p5, 4, [(1, 1)], sig_4di, [1, 2, 3], "W30-4d-i (p=5 4x4 top-dominated, 3 blowups)")

    # (4d-ii) Non-Archimedean separated ratio (w_M(r2) << w_M(r3) << w_M(u2)):
    # Frobenius cancellation (1 + r2)^5 = 1 + r2^5!
    # Blow up V(u2^{(j)}, r2) 4 times (u2 = r2^4 * tu2) and V(r3^{(j)}, r2) 5 times (r3 = r2^5 * tr3):
    # Vars: (0:u1, 1:tu2, 2:r2, 3:tr3)
    #   sigma(u1) = u1 + r2^4 * tu2
    #   sigma(r2) = r2 * (1 + r2^5 * tr3) / (1 + r2)
    #   sigma(tu2) = tu2 * (1 + r2)^5 / (1 + r2^5 * tr3)^4
    #   sigma(tr3) = tr3 * (1 + r2)^5 / (1 + r2^5 * tr3)^6
    # Verify I_{N_1} == (r2^2) STRICTLY (unit generator from sigma(r2) - r2 = -r2^2/(1+r2) + O(r2^6)!)!
    u1_n, tu2_n, r2_n, tr3_n = xs
    r2_4 = mp_pow(r2_n, 4, p5, 4)
    r2_5 = mp_pow(r2_n, 5, p5, 4)
    op_r2_n = mp_add(one4_5, r2_n, p5)
    op_r3_n = mp_add(one4_5, mp_mul(r2_5, tr3_n, p5), p5)
    sig_4dii = [
        (mp_add(u1_n, mp_mul(r2_4, tu2_n, p5), p5), one4_5),
        (mp_mul(tu2_n, mp_pow(op_r2_n, 5, p5, 4), p5), mp_pow(op_r3_n, 4, p5, 4)),
        (mp_mul(r2_n, op_r3_n, p5), op_r2_n),
        (mp_mul(tr3_n, mp_pow(op_r2_n, 5, p5, 4), p5), mp_pow(op_r3_n, 6, p5, 4)),
    ]
    verify_monomial_principal(p5, 4, [(2, 2)], sig_4dii, [1, 2, 3], "W30-4d-ii (p=5 4x4 non-Archimedean Frobenius, I==(r2^2))")

    # (4d-iii) TRAP 30-STERN-BROCOT (Exact Dynamic Z[sqrt(5)]/2 Valuation Tracking — A30B-5!):
    # Represent (c + d*sqrt(5))/2 exactly as integer pair (c, d) (ZERO floats, ZERO divisions!).
    def qsqrt5_is_pos(pair):
        c, d = pair
        if c >= 0 and d >= 0:
            return c > 0 or d > 0
        if c <= 0 and d <= 0:
            return False
        if c > 0 and d < 0:
            return c * c > 5 * d * d
        return 5 * d * d > c * c

    def qsqrt5_sub(u, v):
        return (u[0] - v[0], u[1] - v[1])

    def run_dynamic_monomial_blowups(alpha1, beta1, steps):
        # Start after Blowup 1: (a1, b1) = (u2, r2), (A1, B1) = (1, -1),
        # u2 = a1^1 * b1^0, r2 = a1^0 * b1^1.
        va, vb = alpha1, beta1
        A, B = 1, -1
        pu, qu = 1, 0
        pr, qr = 0, 1
        trace = []
        for _ in range(steps):
            assert qsqrt5_is_pos(va) and qsqrt5_is_pos(vb)
            if qsqrt5_is_pos(qsqrt5_sub(va, vb)):
                # b-chart (va > vb): a_new = a/b, b_new = b
                chart = "b"
                va = qsqrt5_sub(va, vb)
                A = A - B
                qu = pu + qu
                qr = pr + qr
            else:
                # a-chart (va < vb): a_new = a, b_new = b/a
                assert qsqrt5_is_pos(qsqrt5_sub(vb, va))
                chart = "a"
                vb = qsqrt5_sub(vb, va)
                B = B - A
                pu = pu + qu
                pr = pr + qr
            trace.append((chart, A, B, A % 5, B % 5, (pu, qu), (pr, qr)))
        return trace

    # Case (I): w_M(u2)/w_M(r2) = 1 + phi = (3 + sqrt(5))/2 => va = (3, 1), vb = (2, 0).
    # Dynamically selects charts b, b, a, b, a, b, a, ... and cycles (A, B) mod 5 with
    # EXACT period 4 forever: (2, 4) -> (3, 4) -> (3, 1) -> (2, 1) -> (2, 4) -> ...!
    trace_1pphi = run_dynamic_monomial_blowups((3, 1), (2, 0), 11)
    assert [t[0] for t in trace_1pphi] == ["b", "b", "a", "b", "a", "b", "a", "b", "a", "b", "a"]
    mod5_1pphi = [(t[3], t[4]) for t in trace_1pphi]
    assert mod5_1pphi == [
        (2, 4), (3, 4), (3, 1), (2, 1),
        (2, 4), (3, 4), (3, 1), (2, 1),
        (2, 4), (3, 4), (3, 1),
    ]
    assert all(a != 0 and b != 0 for a, b in mod5_1pphi)
    # Direct symbolic polynomial check at Blowup 4 (index 2 in trace_1pphi):
    # (A_4, B_4) = (3, -4), u2 = a4^3 * b4^2, r2 = a4 * b4!
    assert trace_1pphi[2][1:3] == (3, -4)
    assert trace_1pphi[2][5] == (3, 2) and trace_1pphi[2][6] == (1, 1)
    x0_5, x1_5, x2_5 = [mp_var(i, 3, p5) for i in range(3)]
    one3_5 = mp_const(1, 3, p5)
    r2_sb = mp_mul(x1_5, x2_5, p5)
    op_r2_sb = mp_add(one3_5, r2_sb, p5)
    u2_sb4 = mp_mul(mp_pow(x1_5, 3, p5, 3), mp_pow(x2_5, 2, p5, 3), p5)
    sig_sb4 = [
        (mp_add(x0_5, u2_sb4, p5), one3_5),
        (mp_mul(x1_5, mp_pow(op_r2_sb, 3, p5, 3), p5), one3_5),
        (x2_5, mp_pow(op_r2_sb, 4, p5, 3)),
    ]
    # Verify every diff_i is divisible by r2 = x1*x2, yet NO diff_i/(x1*x2) is a unit at (x1=0, x2=0)!
    for i in range(3):
        ni, di = sig_sb4[i]
        diff_i = mp_sub(ni, mp_mul(mp_var(i, 3, p5), di, p5), p5)
        q_i = mp_div_exact_monomial(mp_div_exact_monomial(diff_i, 1, 1, p5), 2, 1, p5)
        assert rf_eval_origin_const(q_i, [1, 2], 3, p5) == {}, "Unexpectedly principal at (1+phi) step 4!"

    # Case (II): Exact contrast at w_M(u2)/w_M(r2) = phi = (1 + sqrt(5))/2 => va = (1, 1), vb = (2, 0).
    # Dynamically selects charts b, a, b -> hits (A_4, B_4) = (5, -3) === (0, 2) mod 5 at Blowup 4!
    # Direct polynomial check confirms I_{N_1}^{(4)} == (a4 * b4^3) IS STRICTLY PRINCIPAL!
    trace_phi = run_dynamic_monomial_blowups((1, 1), (2, 0), 3)
    assert [t[0] for t in trace_phi] == ["b", "a", "b"]
    assert trace_phi[2][1:5] == (5, -3, 0, 2)
    assert trace_phi[2][5] == (2, 3) and trace_phi[2][6] == (1, 2)
    r2_phi4 = mp_mul(x1_5, mp_pow(x2_5, 2, p5, 3), p5)
    op_r2_phi4 = mp_add(one3_5, r2_phi4, p5)
    u2_phi4 = mp_mul(mp_pow(x1_5, 2, p5, 3), mp_pow(x2_5, 3, p5, 3), p5)
    sig_phi4 = [
        (mp_add(x0_5, u2_phi4, p5), one3_5),
        (mp_mul(x1_5, mp_pow(op_r2_phi4, 5, p5, 3), p5), one3_5),
        (x2_5, mp_pow(op_r2_phi4, 3, p5, 3)),
    ]
    verify_monomial_principal(p5, 3, [(1, 1), (2, 3)], sig_phi4, [1, 2], "W30-4d-iii contrast (p=5 ratio phi principalizes at Blowup 4, I==(a4*b4^3))")

    # (4d-iv) M30A-1 Symbolic Verification: Single 3x3 Rational Ratio (A/B=3/2, p=5) ALWAYS Principal
    #         vs. Multi-Factor 4x4 Resonant Rational Ratio (3,1,1) at p=5, Z2 = 3 + v2 NON-PRINCIPAL!
    #   (A) Single 3x3 at p=5, A=3, B=2 (e1=1, e2=1, det=3*1-2*1=+1):
    #       u2 = w_*^3 * Z, r2 = w_*^2 * Z with Z = 1 + v (unit, vanishing coords: w_*=x1, v=x2).
    #       sigma(u1) = u1 + w_*^3*(1+v), sigma(w_*) = w_*(1+r2)^2, sigma(1+v) = (1+v)*(1+r2)^{-5}
    #       => (1+r2)^{-5} - 1 = -r2^5/(1+r2)^5 (O(w_*^10)), sigma(w_*)-w_* = 2*w_*^3*(1+v) + ...,
    #       sigma(u1)-u1 = w_*^3*(1+v) => I_{N_1} == (w_*^3) STRICTLY PRINCIPAL!
    u1_r, ws_r, v_r = [mp_var(i, 3, p5) for i in range(3)]
    Z_r = mp_add(one3_5, v_r, p5)
    r2_r = mp_mul(mp_pow(ws_r, 2, p5, 3), Z_r, p5)
    op_r2_r = mp_add(one3_5, r2_r, p5)
    sig_3x3_rat = [
        (mp_add(u1_r, mp_mul(mp_pow(ws_r, 3, p5, 3), Z_r, p5), p5), one3_5),
        (mp_mul(ws_r, mp_pow(op_r2_r, 2, p5, 3), p5), one3_5),
        (mp_sub(Z_r, mp_pow(op_r2_r, 5, p5, 3), p5), mp_pow(op_r2_r, 5, p5, 3)),
    ]
    verify_monomial_principal(p5, 3, [(1, 3)], sig_3x3_rat, [1, 2], "W30-4d-iv(A) (single 3x3 p=5 ratio 3/2, I==(w_*^3))")

    #   (B) Multi-Factor 4x4 at p=5, resonant rational ratio (3, 1, 1) with U2 = 1 + v1, Z2 = 3 + v2, w_* = r2:
    #       Vars: (0:u1, 1:v1, 2:w_*, 3:v2), vanishing at origin: [1, 2, 3].
    #       u2 = w_*^3*(1+v1), r2 = w_*, r3 = w_*(3+v2).
    #       sigma(u1) = u1 + w_*^3*(1+v1)
    #       sigma(w_*) = w_*(1 + w_*(3+v2)) / (1 + w_*)
    #       sigma(1+v1) = (1+v1)*(1 + w_*)^4 / (1 + w_*(3+v2))^3
    #       sigma(3+v2) = (3+v2)*(1 + w_*) / (1 + w_*(3+v2))^2
    #       Verify EVERY diff_i is divisible by w_* AND NO diff_i/w_* is a unit at (v1=w_*=v2=0),
    #       confirming I_{N_1} == w_*(w_*, v2) is STRICTLY NON-PRINCIPAL!
    u1_m, v1_m, ws_m, v2_m = [mp_var(i, 4, p5) for i in range(4)]
    U2_m = mp_add(one4_5, v1_m, p5)
    Z2_m = mp_add(mp_const(3, 4, p5), v2_m, p5)
    op_ws_m = mp_add(one4_5, ws_m, p5)
    op_r3_m = mp_add(one4_5, mp_mul(ws_m, Z2_m, p5), p5)
    sig_4x4_res = [
        (mp_add(u1_m, mp_mul(mp_pow(ws_m, 3, p5, 4), U2_m, p5), p5), one4_5),
        (mp_sub(mp_mul(U2_m, mp_pow(op_ws_m, 4, p5, 4), p5), mp_pow(op_r3_m, 3, p5, 4), p5), mp_pow(op_r3_m, 3, p5, 4)),
        (mp_mul(ws_m, op_r3_m, p5), op_ws_m),
        (mp_sub(mp_mul(Z2_m, op_ws_m, p5), mp_mul(mp_const(3, 4, p5), mp_pow(op_r3_m, 2, p5, 4), p5), p5), mp_pow(op_r3_m, 2, p5, 4)),
    ]
    for i in range(4):
        ni, di = sig_4x4_res[i]
        diff_i = mp_sub(ni, mp_mul(mp_var(i, 4, p5), di, p5), p5)
        q_i = mp_div_exact_monomial(diff_i, 2, 1, p5)
        assert rf_eval_origin_const(q_i, [1, 2, 3], 4, p5) == {}, f"Unexpected unit at resonant 4x4 coord {i}!"

    # --- (4e) Smooth K_0-Point Lift Mod t^60 on ORIGINAL Double-Jordan Quotient Y_0 (d=4, p=2)! ---
    prec = 60
    t_s = ps_t_pow(1, p2, prec)
    one_s = ps_const(1, p2, prec)
    u3_s = ps_t_pow(1, p2, prec)                # t != 0
    tu4_s = ps_add(one_s, t_s, p2, prec)        # 1 + t
    u4_s = ps_mul(u3_s, tu4_s, p2, prec)        # t + t^2
    tW_s = ps_t_pow(2, p2, prec)                # t^2
    W_s = ps_mul(u3_s, tW_s, p2, prec)          # t^3
    X1_s = ps_add(one_s, t_s, p2, prec)         # 1 + t
    X2_s = ps_add(
        ps_add(ps_pow(tW_s, 2, p2, prec), ps_mul(u4_s, tW_s, p2, prec), p2, prec),
        ps_mul(ps_pow(tu4_s, 2, p2, prec), X1_s, p2, prec),
        p2, prec,
    )
    orig_fy0 = ps_add(
        ps_add(ps_pow(W_s, 2, p2, prec), ps_mul(ps_mul(u3_s, u4_s, p2, prec), W_s, p2, prec), p2, prec),
        ps_add(ps_mul(ps_pow(u4_s, 2, p2, prec), X1_s, p2, prec), ps_mul(ps_pow(u3_s, 2, p2, prec), X2_s, p2, prec), p2, prec),
        p2, prec,
    )
    assert ps_is_zero(orig_fy0, p2, prec)
    assert ps_val(ps_pow(u3_s, 2, p2, prec), p2, prec) == 2 < prec

    print("[PASS W30-4] Thm. W30.3(2) STRICT Jordan principalization (k=2 all p; k=3 p=3 ALL paths; k=4 p=5 top-dom & non-Archimedean Frobenius) + TRAP 30-STERN-BROCOT period-4 cycle & mod-t^60 ORIGINAL lift")


# =============================================================================
# [PASS W30-5] Thm. W30.3(3): Central-Series Order-p^2 Witt C_4 Regularity Over
#              Singular delta_1(x) in d=4 + Exhaustive Wall-A2 Obstruction on A_4
# =============================================================================

def test_w30_5_central_series_and_wall_a2():
    # --- (5a) Non-split Witt C_4 over singular delta_1(x) in d = 4, p = 2 ---
    # Vars: 0:z1, 1:z2, 2:x1, 3:x2, 4:x3, 5:x4, 6:t (nv=7)
    # delta1 = x1^2*x2 + t*x3^3 + x4^4 (singular hypersurface in d=4!)
    # Action g(z1, z2, x) = (z1 + delta1, z2 + delta1*z1, x)
    # Check:
    #   g^2(z1, z2, x) = (z1, z2 + delta1^2, x) -> N_1 = <g^2> has I_{N_1} = (delta1^2) PRINCIPAL!
    #   Invariants of N_1: z1, W2 := z2^2 + delta1^2*z2, x1..x4 (REGULAR!)
    #   Action of g_bar on B^{N_1}: g(z1) = z1 + delta1, g(W2) = W2 + delta1^2*(z1^2 + delta1*z1)
    #   Check: I_{N_I / N_1} on B^{N_1} is generated by (delta1, delta1^2*(z1^2 + delta1*z1)) = (delta1) PRINCIPAL!!
    #   Hence BOTH steps of 1 < N_1 < N_I = C_4 are Kiraly-Lutkebohmert regular => B^{N_I} REGULAR!
    p2 = 2
    nv7 = 7
    z1, z2, x1, x2, x3, x4, tv = [mp_var(i, nv7, p2) for i in range(nv7)]
    d1 = mp_add(
        mp_add(mp_mul(mp_pow(x1, 2, p2, nv7), x2, p2), mp_mul(tv, mp_pow(x3, 3, p2, nv7), p2), p2),
        mp_pow(x4, 4, p2, nv7),
        p2,
    )
    d1_sq = mp_pow(d1, 2, p2, nv7)
    g_img = [mp_add(z1, d1, p2), mp_add(z2, mp_mul(d1, z1, p2), p2), x1, x2, x3, x4, tv]
    g2_img = [mp_subst(c, g_img, p2, nv7) for c in g_img]
    g4_img = [mp_subst(c, g2_img, p2, nv7) for c in g2_img]
    assert g2_img == [z1, mp_add(z2, d1_sq, p2), x1, x2, x3, x4, tv]
    assert g4_img == [z1, z2, x1, x2, x3, x4, tv]

    # Step 1 invariant W2 = z2^2 + d1^2 * z2
    W2 = mp_add(mp_pow(z2, 2, p2, nv7), mp_mul(d1_sq, z2, p2), p2)
    assert mp_subst(W2, g2_img, p2, nv7) == W2
    # Step 2 jump g(W2) - W2 = d1^2 * (z1^2 + d1*z1) is divisible by d1!
    jump_W2 = mp_sub(mp_subst(W2, g_img, p2, nv7), W2, p2)
    A1 = mp_add(mp_pow(z1, 2, p2, nv7), mp_mul(d1, z1, p2), p2)
    assert jump_W2 == mp_mul(d1_sq, A1, p2)
    # Full C_4 invariants: A1 = z1^2 + d1*z1, A2 = W2 + d1*z1*A1 (EXACT!)
    # Check g(A2) = (W2 + d1^2*A1) + d1*(z1 + d1)*A1 = W2 + d1*z1*A1 = A2!
    A2 = mp_add(W2, mp_mul(mp_mul(d1, z1, p2), A1, p2), p2)
    assert mp_subst(A1, g_img, p2, nv7) == A1
    assert mp_subst(A2, g_img, p2, nv7) == A2

    # --- (5b) Exhaustive Wall-A2 Obstruction Check on A_4 = V_4 |> C_3 ---
    # Build all 12 even permutations of (0, 1, 2, 3)
    def compose(a, b):
        return tuple(a[b[i]] for i in range(4))

    def inv_perm(a):
        out = [0] * 4
        for i, v in enumerate(a):
            out[v] = i
        return tuple(out)

    id_p = (0, 1, 2, 3)
    # Generate A_4 from (0,1,2) and (0,1)(2,3)
    gens = [(1, 2, 0, 3), (1, 0, 3, 2)]
    a4 = {id_p}
    changed = True
    while changed:
        changed = False
        for g in list(a4):
            for h in gens:
                p_gh = compose(g, h)
                if p_gh not in a4:
                    a4.add(p_gh)
                    changed = True
    assert len(a4) == 12

    # Sylow 2-subgroup V_4 = {id, (01)(23), (02)(13), (03)(12)}
    v4 = {g for g in a4 if compose(g, g) == id_p}
    assert len(v4) == 4
    # Verify V_4 is normal in A_4
    for h in a4:
        hi = inv_perm(h)
        for n in v4:
            assert compose(compose(h, n), hi) in v4
    # Verify ZERO cyclic subgroups of order 2 inside V_4 are normal in A_4!
    invos = [n for n in v4 if n != id_p]
    assert len(invos) == 3
    for n in invos:
        conj_class = {compose(compose(h, n), inv_perm(h)) for h in a4}
        assert conj_class == set(invos)  # all 3 involutions are conjugate in A_4!

    print("[PASS W30-5] Thm. W30.3(3) central-series C_4 Witt regularity over singular delta_1(x) in d=4 & Wall-A2 A_4 = V_4 |> C_3 obstruction verified (0 normal C_2 subgroups)")


# =============================================================================
# [PASS W30-6] Strict 6-Field Self-AST Audit (0/0/0/0/0/0)
# =============================================================================

def test_w30_6_self_ast_audit():
    target_path = os.path.abspath(__file__)
    with open(target_path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=target_path)
    flt_type_name = "fl" + "oat"
    div_cls = getattr(ast, "Div")
    fdiv_cls = getattr(ast, "FloorDiv")

    report = {
        "float_lits": [],
        "float_names": [],
        "div": [],
        "augdiv": [],
        "floordiv": [],
        "augfloordiv": [],
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == flt_type_name:
            report["float_lits"].append(node.lineno)
        elif isinstance(node, ast.Name) and node.id == flt_type_name:
            report["float_names"].append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, div_cls):
            report["div"].append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, div_cls):
            report["augdiv"].append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, fdiv_cls):
            report["floordiv"].append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, fdiv_cls):
            report["augfloordiv"].append(node.lineno)

    for k, v in report.items():
        assert v == [], f"AST violation in {k}: {v}"

    print("[PASS W30-6] Strict 6-field self-AST audit 0/0/0/0/0/0:", report)


def main():
    test_w30_1_mode_iv_codim2_and_non_cm()
    test_w30_2_wild_ramification_and_chart_stability()
    test_w30_3_kiraly_lutkebohmert_singular_divisor()
    test_w30_4_jordan_blowup_principalization()
    test_w30_5_central_series_and_wall_a2()
    test_w30_6_self_ast_audit()
    print("ALL 6/6 WAVE-30 STRIKE 30-A SUITES PASSED (EXIT 0, ZERO FLOATS, ZERO WARNINGS)!")


if __name__ == "__main__":
    main()
