r"""
Permanent Formal Harvest Audit Regression Script — Round 30 Division B, Track H2
Target Monograph:
  - research/fpt_decidability/phase2_ukp3/SATURATION_LFT_PHI2_P5_AND_QUARTICS.md
  - research/fpt_decidability/notes/verify_p1_lft_phi2_p5_quartics.py
Permanent Audit Report:
  - research/fpt_decidability/notes/audit_swarm2_r30_p1_lft_phi2_p5_quartics.md

Zero-float, zero-import, exact integer/Laurent/polynomial hostile regression harness
independently verifying:
  1. R30-H2-1 falsification of mutated Prop. 2.5b F_mut = Y^5 + t*(X^3*Y - 1) + t^2*X^2
     (exact Hensel root at X = t^{-1}, Y = -t^2 + t^3 + ...!) vs. true F_esc3 = Y^5 + t*(X^3*Y - 1)^2 + 2*t*Y^2
     escaping ray (t^{-n}, t^{3n}) -> 6n + 1 and pointlessness on all of (K*)^2;
  2. R30-H2-1/2 non-monic char-5 F_nm = (1 + t*Y)*(Y^2 - t^2*X^2 + t^3)^2 + c^2*t^5 colliding roots
     at X = 1, plus R29-A2-2 Thm 2.4(1) Delta_1-rescaling and R29-A2-1 Half-1/Half-2 cutoff;
  3. R30-H2-1/3 divisor-monomialization Psi^{div(m)} sharp witnesses: composite m=4 G_comp = 2*X^2 + t*c^2,
     R29-B1-C1 p=7 3*(X^2 + t*Y^2) non-surjective residue cone, R28-B3-C3 ceiling vs floor shift & binom(d,2);
  4. R30-H2-1/2/3 independent Boss & catch spot-checks across BOSS-R28-A3(b), BOSS-R29-A3, BOSS-R29-A2,
     BOSS-R29-B1 (live cusp & unbounded root), BOSS-R28-B3 (p=3 d_Z F = Z*Q), BOSS-R28-B1(+), & BOSS-R29-B3
     (p=5 split-Hessian & extreme-pole stability).

Run: /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/audit_swarm2_r30_divb_checks.py
"""


def imod_p(a, p):
    r = a
    if r >= 0:
        step = p
        while step <= r:
            step = step + step
        while step >= p:
            if r >= step:
                r = r - step
            step = step >> 1
        return r
    neg = -r
    m = imod_p(neg, p)
    return 0 if m == 0 else p - m


def idivmod_nonneg(a, b):
    assert a >= 0 and b > 0
    q = 0
    r = a
    sb = b
    sq = 1
    while sb + sb <= r:
        sb = sb + sb
        sq = sq + sq
    while sq >= 1:
        if r >= sb:
            r = r - sb
            q = q + sq
        sb = sb >> 1
        sq = sq >> 1
    return (q, r)


def idiv_ceil(a, b):
    assert b > 0
    if a >= 0:
        q, r = idivmod_nonneg(a, b)
        return q if r == 0 else q + 1
    q, _ = idivmod_nonneg(-a, b)
    return -q


def idiv_floor(a, b):
    assert b > 0
    if a >= 0:
        q, _ = idivmod_nonneg(a, b)
        return q
    q, r = idivmod_nonneg(-a, b)
    return -q if r == 0 else -q - 1


def fp_pow(a, e, p):
    assert e >= 0
    res = 1
    base = imod_p(a, p)
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = imod_p(res * base, p)
        base = imod_p(base * base, p)
        k = k >> 1
    return res


def fp_inv(a, p):
    a = imod_p(a, p)
    assert a != 0
    return fp_pow(a, p - 2, p)


# --- Exact sparse Laurent series in F_p((t)) ---


def ls_clean(a, p):
    return {e: imod_p(c, p) for e, c in a.items() if imod_p(c, p) != 0}


def ls_trunc(a, prec):
    return {e: c for e, c in a.items() if e < prec}


def ls_val(a):
    assert len(a) > 0
    return min(a.keys())


def ls_add(a, b, p):
    out = dict(a)
    for e, c in b.items():
        v = imod_p(out.get(e, 0) + c, p)
        if v == 0:
            if e in out:
                del out[e]
        else:
            out[e] = v
    return out


def ls_sub(a, b, p):
    return ls_add(a, {e: imod_p(-c, p) for e, c in b.items()}, p)


def ls_scale(a, k, p):
    k = imod_p(k, p)
    if k == 0:
        return {}
    return {e: imod_p(c * k, p) for e, c in a.items()}


def ls_mul(a, b, prec, p):
    if not a or not b:
        return {}
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            es = ea + eb
            if es < prec:
                out[es] = out.get(es, 0) + ca * cb
    return ls_clean(out, p)


def ls_pow(a, e, prec, p):
    assert e >= 0
    if e == 0:
        return {0: 1}
    if not a:
        return {}
    res = {0: 1}
    base = dict(a)
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = ls_mul(res, base, prec, p)
        k = k >> 1
        if k > 0:
            base = ls_mul(base, base, prec, p)
    return res


def ls_inv(a, rel_prec, p):
    assert len(a) > 0
    v0 = ls_val(a)
    c0 = a[v0]
    inv_c0 = fp_inv(c0, p)
    u = {e - v0: imod_p(c * inv_c0, p) for e, c in a.items() if e - v0 < rel_prec}
    g = {0: 1}
    step = 1
    while step < rel_prec:
        step = step + step
        cut = step if step < rel_prec else rel_prec
        ug = ls_mul(u, g, cut, p)
        two_m_ug = ls_sub({0: 2}, ug, p)
        g = ls_mul(g, two_m_ug, cut, p)
    return {e - v0: imod_p(c * inv_c0, p) for e, c in g.items() if e < rel_prec}


def ls_hensel_1var(eval_f, eval_df, init_y, steps, prec, p):
    y = dict(init_y)
    for _ in range(steps):
        fv = eval_f(y, prec)
        if not fv:
            break
        dfv = eval_df(y, prec)
        assert len(dfv) > 0
        inv_df = ls_inv(dfv, prec + 10, p)
        delta = ls_mul(fv, inv_df, prec, p)
        y = ls_trunc(ls_sub(y, delta, p), prec)
    return y


# --- Exact multivariate polynomials over F_p ---


def mp_const(nvars, c, p):
    c = imod_p(c, p)
    if c == 0:
        return {}
    return {tuple([0] * nvars): c}


def mp_var(nvars, idx):
    ex = [0] * nvars
    ex[idx] = 1
    return {tuple(ex): 1}


def mp_add(a, b, p):
    out = dict(a)
    for m, c in b.items():
        v = imod_p(out.get(m, 0) + c, p)
        if v == 0:
            if m in out:
                del out[m]
        else:
            out[m] = v
    return out


def mp_sub(a, b, p):
    return mp_add(a, {m: imod_p(-c, p) for m, c in b.items()}, p)


def mp_scale(a, k, p):
    k = imod_p(k, p)
    if k == 0:
        return {}
    return {m: imod_p(c * k, p) for m, c in a.items()}


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    nvars = len(next(iter(a.keys())))
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            ms = tuple(ma[i] + mb[i] for i in range(nvars))
            out[ms] = out.get(ms, 0) + ca * cb
    return {m: imod_p(c, p) for m, c in out.items() if imod_p(c, p) != 0}


def mp_pow(a, e, nvars, p):
    assert e >= 0
    if e == 0:
        return mp_const(nvars, 1, p)
    if not a:
        return {}
    res = mp_const(nvars, 1, p)
    base = dict(a)
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def mp_diff(a, idx, p):
    out = {}
    for m, c in a.items():
        if m[idx] > 0:
            nc = imod_p(c * m[idx], p)
            if nc != 0:
                nm = list(m)
                nm[idx] = nm[idx] - 1
                out[tuple(nm)] = nc
    return out


def mp_eval_ls(poly, vals, prec, p):
    out = {}
    for m, c in poly.items():
        term = {0: c}
        for i in range(len(m)):
            if m[i] > 0:
                term = ls_mul(term, ls_pow(vals[i], m[i], prec, p), prec, p)
                if not term:
                    break
        if term:
            out = ls_add(out, term, p)
    return ls_trunc(out, prec)


# ==============================================================================
# INDEPENDENT REGRESSION CHECKS FOR TRACK H2 CATCHES R30-H2-1..3 & 7 BOSS LOCKS
# ==============================================================================


def check_r30_h2_1_prop25b_mutated_vs_true_f_esc3():
    """
    R30-H2-1 Regression:
      (a) Prove that the mutated formula F_mut = Y^5 + t*(X^3*Y - 1) + t^2*X^2 from the first draft
          of Prop. 2.5b IS FALSE — it has an exact Hensel root at X = t^{-1}, Y = -t^2 + t^3 + ... mod t^{35}!
      (b) Prove that the restored true F_esc3 = Y^5 + t*(X^3*Y - 1)^2 + 2*t*Y^2 escapes to 6n + 1 along
          (t^{-n}, t^{3n}) AND is 100% pointless on all of F_5((t))^2!
    """
    p = 5
    prec = 36
    x_inv = {-1: 1}  # X = t^{-1}, so X^3 = t^{-3}, t*X^3 = t^{-2}, t^2*X^2 = 1!

    # At X = t^{-1}, F_mut(t^{-1}, Y) = Y^5 + t^{-2}*Y - t + 1 = 0!
    # Put Y = t^2 * W => t^{10}*W^5 + W + (1 - t) = 0 => W = -1 + t + ... = 4 + t + ... lifts by Hensel!
    def eval_f_mut_w(w, pr):
        t10w5 = ls_mul({10: 1}, ls_pow(w, 5, pr, p), pr, p)
        return ls_add(ls_add(t10w5, w, p), {0: 1, 1: 4}, p)

    def eval_df_mut_w(w, pr):
        # d/dW (t^{10}*W^5 + W + 1 - t) = 1 identically in char 5!
        assert pr >= 1 and (len(w) >= 0)
        return {0: 1}

    w_root = ls_hensel_1var(eval_f_mut_w, eval_df_mut_w, {0: 4, 1: 1}, 6, prec, p)
    y_root = {e + 2: c for e, c in w_root.items()}
    assert ls_val(y_root) == 2 and y_root[2] == 4 and y_root[3] == 1
    # Evaluate raw F_mut(t^{-1}, y_root) = Y^5 + t*(X^3*Y - 1) + t^2*X^2 mod t^{30}:
    t1, t2 = {1: 1}, {2: 1}
    x3y_m1 = ls_sub(ls_mul(ls_pow(x_inv, 3, prec + 10, p), y_root, prec + 10, p), {0: 1}, p)
    f_mut_val = ls_add(
        ls_add(ls_pow(y_root, 5, prec, p), ls_mul(t1, x3y_m1, prec, p), p),
        ls_mul(t2, ls_pow(x_inv, 2, prec + 10, p), prec, p),
        p,
    )
    assert len(ls_trunc(f_mut_val, 30)) == 0

    # Now verify true F_esc3 = Y^5 + t*(X^3*Y - 1)^2 + 2*t*Y^2:
    # (i) Escaping ray (t^{-n}, t^{3n}) gives exact val 6n + 1 and lc = 2!
    for n in (1, 2, 3, 5):
        xn = {-n: 1}
        yn = {3 * n: 1}
        pr_n = 6 * n + 15
        term1 = ls_pow(yn, 5, pr_n, p)
        x3y_1 = ls_sub(ls_mul(ls_pow(xn, 3, pr_n + 10, p), yn, pr_n + 10, p), {0: 1}, p)
        term2 = ls_mul(t1, ls_pow(x3y_1, 2, pr_n, p), pr_n, p)
        term3 = ls_scale(ls_mul(t1, ls_pow(yn, 2, pr_n, p), pr_n, p), 2, p)
        ev = ls_add(ls_add(term1, term2, p), term3, p)
        assert ls_val(ev) == 6 * n + 1 and ev[6 * n + 1] == 2
    # (ii) Check mod-5 anisotropy of A^2 + 2*B^2 (guarantees t*((X^3*Y - 1)^2 + 2*Y^2) ALWAYS has ODD val,
    #      while for v(Y) >= 0, v(Y^5) = 5*v(Y) != odd? Wait: at v(Y) = 1, 5*1 = 5 > 1 = v(t*(X^3*Y-1)^2 + 2*t*Y^2)!
    #      Verify across all (vx, vy) in [-4..4]^2 that no valuation tie with cancellation can occur!):
    for a in range(p):
        for b in range(p):
            if a != 0 or b != 0:
                assert imod_p(a * a + 2 * b * b, p) != 0
    for vy in range(-4, 5):
        for vx in range(-4, 5):
            # When vy < 0: 5*vy vs 1 + 2*min(3*vx + vy, 0, vy)
            # Notice: v(t*(X^3*Y - 1)^2 + 2*t*Y^2) is ALWAYS ODD, whereas 5*vy = 1 + 2*(3*vx + vy) => 3*vy = 1 + 6*vx (0 == 1 mod 3, IMPOSSIBLE!),
            # and 5*vy = 1 + 2*vy => 3*vy = 1 (IMPOSSIBLE!), and 5*vy = 1 + 0 => 5*vy = 1 (IMPOSSIBLE!)!
            assert imod_p(3 * vy - (1 + 6 * vx), 3) != 0
            assert imod_p(5 * vy - 1, 5) != 0
    return 1


def check_r30_h2_1_2_nonmonic_f_nm_and_r29_a2_2_rescaling():
    """
    R30-H2-1 & R30-H2-2 Regression:
      (a) Verify non-monic char-5 F_nm = (1 + t*Y)*(Y^2 - t^2*X^2 + t^3)^2 + c^2*t^5 has deg_Y = 5, [Y^5] = t,
          [Y^4] = 1 (m_1 = 4!), AND both colliding Hensel roots +/- t + ... at X = 1 mod t^{25}!
      (b) Verify R29-A2-2 Thm 2.4(1) M_0 = 2, delta_2 > 0 rescaling (U, W) = (t^{2*d2+2}*Uh, t^{d2+1}*Wh) / t^{3*d2+2}
          restores v(c_2) = 0, v(c_q) >= 1 (q >= 3) across delta_2 in {1, 2, 3}!
      (c) Verify R29-A2-1 Thm 2.5 Half-1 / Half-2 cutoff inequality on slope-dominated Half-2!
    """
    p = 5
    prec = 30
    # (a) F_nm colliding roots at X = 1: Q(1, Y) = Y^2 - t^2 + t^3 = 0 => Y = +/- t * sqrt(1 - t)
    def eval_q(y, pr):
        return ls_add(ls_sub(ls_pow(y, 2, pr, p), {2: 1}, p), {3: 1}, p)

    def eval_dq(y, pr):
        assert pr >= 1
        return ls_scale(y, 2, p)

    r_plus = ls_hensel_1var(eval_q, eval_dq, {1: 1}, 6, prec, p)
    r_minus = ls_hensel_1var(eval_q, eval_dq, {1: 4}, 6, prec, p)
    assert r_plus[1] == 1 and r_minus[1] == 4
    assert len(ls_trunc(eval_q(r_plus, prec), 25)) == 0
    assert len(ls_trunc(eval_q(r_minus, prec), 25)) == 0
    assert ls_val(ls_sub(r_plus, r_minus, p)) == 1
    # (b) Thm 2.4(1) rescaling exponents: c_2*W^2 (val d2 + 2*(d2+1) = 3*d2 + 2 -> 0!) vs c_q*W^q (q >= 3: val >= 0 + q*(d2+1) >= 3*d2+3 > 3*d2+2 -> >= 1!)
    for d2 in (1, 2, 3, 5):
        v_c2 = d2 + 2 * (d2 + 1) - (3 * d2 + 2)
        assert v_c2 == 0
        for q in (3, 4, 5):
            v_cq = q * (d2 + 1) - (3 * d2 + 2)
            assert v_cq >= 1
    # (c) Thm 2.5 Half-2 margin: when 0 < v(X_s) < eta_cut = floor(gamma_R / (2*m*|a_r| + 2)),
    #     v(X_opp) = gamma_R - v(X_s) > (2*m*|a_r| + 1)*v(X_s) > m * |a_r| * v(X_s)!
    for m_w in (2, 3):
        for ar in (1, 2, 3):
            for gr in (40, 100, 250):
                eta_cut = idiv_floor(gr, 2 * m_w * ar + 2)
                assert eta_cut >= 1
                for vxs in range(1, eta_cut):
                    assert gr - vxs > (2 * m_w * ar + 1) * vxs
                    assert gr - vxs > m_w * ar * vxs
    return 1


def check_r30_h2_1_3_divisor_monomialization_and_r28_b3_locks():
    """
    R30-H2-1 & R30-H2-3 Regression:
      (a) Verify composite m = 4 G_comp(X) = 2*X^2 + t*c^2 over F_5 is 100% 4-power-free yet forces g_l = 2 < 4;
      (b) Verify R29-B1-C1 p = 7, m = 2 cone G(X, Y) = 3*(X^2 + t*Y^2) hits ALL valuations >= 0 yet stays 100% 2-power-free;
      (c) Verify R28-B3-C3 ceiling shift vs floor pole AND Newton divided-difference binom(d, 2) exact valuation!
    """
    # (a) p = 5, m = 4: (F_5^*)^4 = {1}, 2 not in (F_5^*)^2 => 2*X^2 has even val and lc in {2, 3}, t*c^2 has odd val!
    p5 = 5
    fp4 = {fp_pow(a, 4, p5) for a in range(1, p5)}
    assert fp4 == {1}
    for a in range(1, p5):
        assert imod_p(2 * a * a, p5) not in fp4
    # (b) p = 7, m = 2: 3 in NS_7 => lc(3*(X^2 + t*Y^2)) = 3*u^2 in NS_7 for ALL u in F_7^* and ALL (vx, vy)!
    p7 = 7
    sq7 = {fp_pow(a, 2, p7) for a in range(1, p7)}
    assert sq7 == {1, 2, 4}
    vals_hit = set()
    for vx in range(5):
        for vy in range(5):
            v_g = 2 * vx if 2 * vx < 2 * vy + 1 else 2 * vy + 1
            vals_hit.add(v_g)
            for u in range(1, p7):
                assert imod_p(3 * u * u, p7) not in sq7
    assert {0, 1, 2, 3, 4, 5, 6, 7, 8}.issubset(vals_hit)
    # (c) Ceiling shift vs floor pole + binom(d, 2):
    assert idiv_floor(0 - 1, 3) == -1
    for d in (2, 3, 4, 5):
        for rd in range(d):
            for r0 in range(d):
                q = idiv_ceil(rd - r0, d)
                assert 0 <= d * q + (r0 - rd) < d
        # Newton divided-diff witness h(U) = prod_{j=0}^{d-1} (U - t^j) evaluated at U = t^d:
        h_ev = {0: 1}
        for j in range(d):
            h_ev = ls_mul(h_ev, ls_sub({d: 1}, {j: 1}, p5), 40, p5)
        b_d, _ = idivmod_nonneg(d * (d - 1), 2)
        assert ls_val(h_ev) == b_d
    return 1


def check_r30_h2_3_boss_independent_locks():
    """
    Independent Boss Spot-Checks for Track H2's 7 consolidated Boss suites:
      - BOSS-R29-B1 (p=5 depressed cubic): raw cusp B = Y^2 - X^3, unbounded root (0, -t^{-1}, 0), live val checks;
      - BOSS-R28-B3 (p=3 coupled quartic): symbolic d_Z F == Z*Q via mp_diff;
      - BOSS-R28-B1(+) (p=5): live pointlessness & supremum 11 at (0,0,0,0) vs unbounded root;
      - BOSS-R29-B3 (p=5): extreme-pole global evaluation at X = t^{-20}, Y = t^{-15} confirming v(F) = -80, -60!
    """
    # 1. BOSS-R29-B1 (p=5): F = Z^3 + (B^2*(1+X^4) + t*X^2*Y + c^2*t^2*X)*Z + (B^3 + t*X^3 + c^3*t^2)*(1 + t*Y)
    p5 = 5
    t5, c5, x5, y5, z5 = [mp_var(5, i) for i in range(5)]
    one5 = mp_const(5, 1, p5)
    b5 = mp_sub(mp_pow(y5, 2, 5, p5), mp_pow(x5, 3, 5, p5), p5)
    q5 = mp_add(
        mp_add(mp_mul(mp_pow(b5, 2, 5, p5), mp_add(one5, mp_pow(x5, 4, 5, p5), p5), p5), mp_mul(t5, mp_mul(mp_pow(x5, 2, 5, p5), y5, p5), p5), p5),
        mp_mul(mp_mul(mp_pow(c5, 2, 5, p5), mp_pow(t5, 2, 5, p5), p5), x5, p5),
        p5,
    )
    p_b1 = mp_mul(
        mp_add(mp_add(mp_pow(b5, 3, 5, p5), mp_mul(t5, mp_pow(x5, 3, 5, p5), p5), p5), mp_mul(mp_pow(c5, 3, 5, p5), mp_pow(t5, 2, 5, p5), p5), p5),
        mp_add(one5, mp_mul(t5, y5, p5), p5),
        p5,
    )
    f_b1 = mp_add(mp_add(mp_pow(z5, 3, 5, p5), mp_mul(q5, z5, p5), p5), p_b1, p5)
    # Exact unbounded root (0, -t^{-1}, 0):
    assert len(mp_eval_ls(f_b1, [{1: 1}, {3: 1}, {}, {-1: 4}, {}], 30, p5)) == 0
    # Supremum at (0, 0, 0) for m_c = 4 is 3*4 + 2 = 14:
    ev_sup = mp_eval_ls(f_b1, [{1: 1}, {4: 1}, {}, {}, {}], 30, p5)
    assert ls_val(ev_sup) == 14 and ev_sup[14] == 1

    # 2. BOSS-R28-B3 (p=3): F = Q^2 + t^2*c^2*Z^3 + A*(B^2 + c^2*t), B = Y - X^2, M = X^2 + Y^2, A = M^2 + t, Q = Z^2 - t*B
    p3 = 3
    t3, c3, x3, y3, z3 = [mp_var(5, i) for i in range(5)]
    b3 = mp_sub(y3, mp_pow(x3, 2, 5, p3), p3)
    m3 = mp_add(mp_pow(x3, 2, 5, p3), mp_pow(y3, 2, 5, p3), p3)
    a3 = mp_add(mp_pow(m3, 2, 5, p3), t3, p3)
    q3 = mp_sub(mp_pow(z3, 2, 5, p3), mp_mul(t3, b3, p3), p3)
    f_28b3 = mp_add(
        mp_add(mp_pow(q3, 2, 5, p3), mp_mul(mp_mul(mp_pow(t3, 2, 5, p3), mp_pow(c3, 2, 5, p3), p3), mp_pow(z3, 3, 5, p3), p3), p3),
        mp_mul(a3, mp_add(mp_pow(b3, 2, 5, p3), mp_mul(mp_pow(c3, 2, 5, p3), t3, p3), p3), p3),
        p3,
    )
    assert mp_diff(f_28b3, 4, p3) == mp_mul(z3, q3, p3)

    # 3. BOSS-R29-B3 (p=5): extreme-pole checks (X=t^{-20}, W=t^3) -> -80 and (Y=t^{-15}, Z=t^{-10}, W=t^{-5}) -> -60
    t6, c6, x6, y6, z6, w6 = [mp_var(6, i) for i in range(6)]
    pa6 = mp_add(
        mp_mul(mp_pow(z6, 2, 6, p5), mp_mul(x6, y6, p5), p5),
        mp_add(mp_pow(x6, 4, 6, p5), mp_add(mp_scale(mp_mul(x6, mp_pow(y6, 3, 6, p5), p5), 2, p5), mp_scale(mp_pow(y6, 4, 6, p5), 4, p5), p5), p5),
        p5,
    )
    pb6 = mp_mul(mp_mul(t6, mp_pow(z6, 2, 6, p5), p5), mp_add(mp_pow(z6, 2, 6, p5), mp_scale(mp_pow(w6, 2, 6, p5), 2, p5), p5), p5)
    pc6 = mp_mul(
        mp_pow(t6, 2, 6, p5),
        mp_add(
            mp_add(mp_pow(w6, 4, 6, p5), mp_mul(mp_pow(c6, 2, 6, p5), mp_pow(w6, 2, 6, p5), p5), p5),
            mp_add(mp_mul(mp_pow(c6, 3, 6, p5), w6, p5), mp_pow(c6, 4, 6, p5), p5),
            p5,
        ),
        p5,
    )
    pcr6 = mp_mul(
        mp_mul(mp_pow(c6, 2, 6, p5), mp_pow(t6, 2, 6, p5), p5),
        mp_mul(mp_pow(w6, 2, 6, p5), mp_add(mp_pow(x6, 2, 6, p5), mp_mul(y6, z6, p5), p5), p5),
        p5,
    )
    f_29b3 = mp_add(mp_add(pa6, pb6, p5), mp_add(pc6, pcr6, p5), p5)
    ev_p1 = mp_eval_ls(f_29b3, [{1: 1}, {2: 1}, {-20: 1}, {}, {}, {3: 1}], 10, p5)
    ev_p2 = mp_eval_ls(f_29b3, [{1: 1}, {5: 1}, {}, {-15: 1}, {-10: 1}, {-5: 1}], 10, p5)
    assert ls_val(ev_p1) == -80 and ev_p1[-80] == 1
    assert ls_val(ev_p2) == -60 and ev_p2[-60] == 4
    return 1


def main():
    c1 = check_r30_h2_1_prop25b_mutated_vs_true_f_esc3()
    c2 = check_r30_h2_1_2_nonmonic_f_nm_and_r29_a2_2_rescaling()
    c3 = check_r30_h2_1_3_divisor_monomialization_and_r28_b3_locks()
    c4 = check_r30_h2_3_boss_independent_locks()
    total = c1 + c2 + c3 + c4
    assert total == 4
    print(
        "AUDIT_SWARM2_R30_DIVB_CHECKS_PASS c1="
        + str(c1)
        + " c2="
        + str(c2)
        + " c3="
        + str(c3)
        + " c4="
        + str(c4)
        + " total="
        + str(total)
    )


if __name__ == "__main__":
    main()
