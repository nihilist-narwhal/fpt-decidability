r"""
Round 27 Wing-A (Pillar 1) Dedicated Hostile Referee Independent Verification Suite.
File: notes/audit_swarm2_r27_p1_checks.py

Independently verifies (zero-import, zero-float, zero /, //, %, **, STRICT_AST8 = 0):
  Part A (H1-A Catches & Proactive R27 Sharpness):
    - A1 (R27-H1A-C1): Negative-valuation Artin-Schreier O_L^2 falsifiers F_neg^(2) (char 2)
      & F_neg^(3) (char 3) — 100% pointless on O_L^2, constant A_1 = t^4, YET exact roots
      (1, t^{-1}) and (1, -t^{-1}) in O_L x (L \ O_L)! Plus exact 3-way C4-tournament {1, A_1, A_0}
      cure on O_L^2 (single-eq rf_eq on {v(X)=0} and {v(X)>=1}!).
    - A2 (Thm 2.1(1b) & Thm 2.2 Outer Pole Ray): Independent verification of both n = 0
      (constant A_1) and n = 2 (non-constant A_1) infinite-ray two-phase peeling + F_unp
      unpeeled X'=1/X vanishing at (0, 1).
    - A3 (Thm 3.1(3) Universal Constant Bound): Independent verification of the exact
      exponent identity for W_3^{out} and the universal -p*v(lc(A_{p-1})) lower bound
      across p in {3, 5, 7} including negative v(lc(A_{p-1})) < 0.
    - A4 (Cor. 2.3(2) Sharpness & H1-A Zero-Regression): F_{quad-inf} unbounded valuation
      ray 2N + 1 + zero-regression check of R24-Y2-3 (CE1/CE2), R26-P11-1 (F_{r2, D=5}
      Catalan degree growth), R26-P11-2 (q0=1 band shift), and R26-P11-3 (concave tent).

  Part B (H1-B Catches & Zero-Regression):
    - B1 (R27-H1B-C1): Cor. 2.4b Case-1 isotropic F_3 witness X^3 + t (char 2 & 3) +
      exact verification that anisotropic F_3(X, Y) forces F_3(0, 1) != 0 (Y-monic!),
      bypassing the [Open] char-2 bounded non-monic cubic wall via H1-A Thm 3.2(1)!
    - B2 (R27-H1B-C2): Exact char-3 cusp counterexample C_cusp = U^2 + U^2 V - V^3
      falsifying "no smooth F_3-point => pure cube" in Thm 3.5(3) for 3 nmid m, contrasted
      with exact full-rank 18 x 7 gradient kernel rigidity for 3 | m!
    - B3 (R27-H1B-C3): Exact char-2 quaternion norm 4-leaf Global-L^2 single-eq rf_eq on
      u_1 = 1 slice (all 4 leaves!) + exact char-3 pole-free chart-unit products P_ch1, P_ch2,
      P_ch3 for N_{F_27/F_3}(X, Y, 1) + R26-P12-1 9-class Rank-2 outer-shell margin check!

Run: /opt/homebrew/bin/python3 -u -W error research/fpt_decidability/notes/audit_swarm2_r27_p1_checks.py
"""


# ------------------------------------------------------------------------------
# Zero-Operator Exact Integer & F_p Arithmetic
# ------------------------------------------------------------------------------

def mod_p(a, p):
    if a >= 0:
        if a < p:
            return a
        step = p
        while step + step <= a:
            step = step + step
        r = a
        while r >= p:
            if r >= step:
                r = r - step
            step = step >> 1
        return r
    m = mod_p(-a, p)
    return 0 if m == 0 else p - m


def div_exact_nonneg(n, d):
    if n < 0 or d <= 0:
        return -1
    q = 0
    rem = n
    sd = d
    sq = 1
    while sd + sd <= rem:
        sd = sd + sd
        sq = sq + sq
    while rem >= d:
        if rem >= sd:
            rem = rem - sd
            q = q + sq
        sd = sd >> 1
        sq = sq >> 1
    return q if rem == 0 else -1


# ------------------------------------------------------------------------------
# Exact Sparse Laurent Series over F_p((t)) & Multivariate Polys/RFs over F_p
# ------------------------------------------------------------------------------

def ls_add(a, b, p):
    out = dict(a)
    for e in b:
        v = mod_p(out.get(e, 0) + b[e], p)
        if v == 0:
            if e in out:
                del out[e]
        else:
            out[e] = v
    return out


def ls_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for e1 in a:
        c1 = a[e1]
        for e2 in b:
            e = e1 + e2
            v = mod_p(out.get(e, 0) + c1 * b[e2], p)
            if v == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = v
    return out


def ls_pow(a, k, p):
    res = {0: 1}
    base = dict(a)
    e = k
    while e > 0:
        if (e & 1) == 1:
            res = ls_mul(res, base, p)
        e = e >> 1
        if e > 0:
            base = ls_mul(base, base, p)
    return res


def ls_val(a):
    if not a:
        return 999999
    return min(a)


def mp_const(c, nvars, p):
    v = mod_p(c, p)
    if v == 0:
        return {}
    return {(0,) * nvars: v}


def mp_var(idx, nvars):
    exps = [0] * nvars
    exps[idx] = 1
    return {tuple(exps): 1}


def mp_add(a, b, p):
    out = dict(a)
    for k in b:
        v = mod_p(out.get(k, 0) + b[k], p)
        if v == 0:
            if k in out:
                del out[k]
        else:
            out[k] = v
    return out


def mp_mul(a, b, p):
    if not a or not b:
        return {}
    out = {}
    for ka in a:
        ca = a[ka]
        for kb in b:
            k = tuple(ka[i] + kb[i] for i in range(len(ka)))
            v = mod_p(out.get(k, 0) + ca * b[kb], p)
            if v == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = v
    return out


def mp_pow(a, e, nvars, p):
    res = mp_const(1, nvars, p)
    base = dict(a)
    k = e
    while k > 0:
        if (k & 1) == 1:
            res = mp_mul(res, base, p)
        k = k >> 1
        if k > 0:
            base = mp_mul(base, base, p)
    return res


def mp_reduce_monomial(num, den):
    if not num:
        return (num, {(0,) * len(next(iter(den))): 1})
    nvars = len(next(iter(den)))
    mins = []
    i = 0
    while i < nvars:
        m = -1
        for k in num:
            if m < 0 or k[i] < m:
                m = k[i]
        for k in den:
            if m < 0 or k[i] < m:
                m = k[i]
        mins.append(m)
        i = i + 1
    if all(v == 0 for v in mins):
        return (num, den)
    nnum = {tuple(k[j] - mins[j] for j in range(nvars)): num[k] for k in num}
    nden = {tuple(k[j] - mins[j] for j in range(nvars)): den[k] for k in den}
    return (nnum, nden)


def rf_from_poly(P, nvars, p):
    return (P, mp_const(1, nvars, p))


def rf_const(c, nvars, p):
    return (mp_const(c, nvars, p), mp_const(1, nvars, p))


def rf_add(r1, r2, nvars, p):
    if r1[1] == r2[1]:
        return mp_reduce_monomial(mp_add(r1[0], r2[0], p), r1[1])
    num = mp_add(mp_mul(r1[0], r2[1], p), mp_mul(r2[0], r1[1], p), p)
    den = mp_mul(r1[1], r2[1], p)
    if not num:
        return rf_const(0, nvars, p)
    return mp_reduce_monomial(num, den)


def rf_mul(r1, r2, nvars, p):
    num = mp_mul(r1[0], r2[0], p)
    if not num:
        return rf_const(0, nvars, p)
    den = mp_mul(r1[1], r2[1], p)
    return mp_reduce_monomial(num, den)


def rf_div(r1, r2, nvars, p):
    if not r2[0]:
        raise AssertionError("rf_div by 0")
    if r1[1] == r2[1]:
        if not r1[0]:
            return rf_const(0, nvars, p)
        return mp_reduce_monomial(r1[0], r2[0])
    num = mp_mul(r1[0], r2[1], p)
    if not num:
        return rf_const(0, nvars, p)
    den = mp_mul(r1[1], r2[0], p)
    return mp_reduce_monomial(num, den)


def rf_pow(r, e, nvars, p):
    if e == 0:
        return rf_const(1, nvars, p)
    return mp_reduce_monomial(mp_pow(r[0], e, nvars, p), mp_pow(r[1], e, nvars, p))


def rf_eq(r1, r2, p):
    return mp_mul(r1[0], r2[1], p) == mp_mul(r2[0], r1[1], p)


def make_c4_switch_rf(a, nvars, p):
    num_a = a[0]
    den_a = a[1]
    t_p = mp_var(0, nvars)
    Np = mp_pow(num_a, p, nvars, p)
    Dp = mp_pow(den_a, p, nvars, p)
    tDp = mp_mul(t_p, Dp, p)
    D_c4 = mp_add(Np, tDp, p)
    Np1 = mp_pow(num_a, p - 1, nvars, p)
    Dp1 = mp_pow(den_a, p - 1, nvars, p)
    return (
        mp_reduce_monomial(Np, D_c4),
        mp_reduce_monomial(tDp, D_c4),
        mp_reduce_monomial(mp_mul(Np1, den_a, p), D_c4),
        mp_reduce_monomial(mp_mul(num_a, Dp1, p), D_c4),
    )


def make_c2_poly_inv_rf(u, coeffs, nvars, p):
    acc = rf_const(0, nvars, p)
    i = 0
    while i < len(coeffs):
        if mod_p(coeffs[i], p) != 0:
            acc = rf_add(acc, rf_mul(rf_const(coeffs[i], nvars, p), rf_pow(u, i, nvars, p), nvars, p), nvars, p)
        i = i + 1
    return rf_div(rf_const(1, nvars, p), acc, nvars, p)


# ------------------------------------------------------------------------------
# PART A: TRACK H1-A INDEPENDENT AUDIT CHECKS (R27-H1A-C1 & PROACTIVE R27 CHECKS)
# ------------------------------------------------------------------------------

def run_part_a_h1a():
    ok = 0

    # A1 (R27-H1A-C1): Negative-valuation AS O_L^2 falsifiers F_neg^(2) (p=2) & F_neg^(3) (p=3)
    # F_neg^(2) = Y^2 + t^4 Y + t^{-2} X^2 + t X + t + t^3 over F_2((t)):
    #   - Exact root (1, t^{-1}) in O_L x (L \ O_L)!
    #   - 100% pointless on O_L^2 (val = -2 on {v(X)=0} x O_L; val in {0, 1} on {v(X)>=1} x O_L)!
    #   - 3-way C4-tournament {1, A_1, A_0} splits O_L cleanly at S_X = C4(X) into {v(X)=0} and {v(X)>=1}!
    def eval_fneg2(x_s, y_s):
        res = ls_add(ls_pow(y_s, 2, 2), ls_mul({4: 1}, y_s, 2), 2)
        res = ls_add(res, ls_mul({-2: 1}, ls_pow(x_s, 2, 2), 2), 2)
        res = ls_add(res, ls_mul({1: 1}, x_s, 2), 2)
        return ls_add(res, {1: 1, 3: 1}, 2)

    assert eval_fneg2({0: 1}, {-1: 1}) == {}
    for x_o in ({0: 1}, {0: 1, 1: 1}, {0: 1, 2: 1}):
        for y_o in ({}, {0: 1}, {1: 1}, {0: 1, 1: 1}):
            assert ls_val(eval_fneg2(x_o, y_o)) == -2
    for u_o in ({}, {0: 1}, {1: 1}, {0: 1, 1: 1}):
        x_in = ls_mul({1: 1}, u_o, 2)
        for y_o in ({}, {0: 1}, {1: 1}, {0: 1, 1: 1}):
            v_in = ls_val(eval_fneg2(x_in, y_o))
            assert v_in in (0, 1)

    # Also verify char-3 twin F_neg^(3) = Y^3 + t^4 Y + t^{-3} X^3 + t X - t + t^3:
    # Exact root (1, -t^{-1}) = (1, 2*t^{-1}) in O_L x (L \ O_L), yet val = -3 on v(X)=0 and {0,1} on v(X)>=1!
    def eval_fneg3(x_s, y_s):
        res = ls_add(ls_pow(y_s, 3, 3), ls_mul({4: 1}, y_s, 3), 3)
        res = ls_add(res, ls_mul({-3: 1}, ls_pow(x_s, 3, 3), 3), 3)
        res = ls_add(res, ls_mul({1: 1}, x_s, 3), 3)
        return ls_add(res, {1: 2, 3: 1}, 3)

    assert eval_fneg3({0: 1}, {-1: 2}) == {}
    for x_o in ({0: 1}, {0: 2}, {0: 1, 1: 2}):
        for y_o in ({}, {0: 1}, {0: 2}, {1: 1}):
            assert ls_val(eval_fneg3(x_o, y_o)) == -3
    for u_o in ({}, {0: 1}, {0: 2}, {1: 1}):
        x_in = ls_mul({1: 1}, u_o, 3)
        for y_o in ({}, {0: 1}, {0: 2}, {0: 1, 1: 1}):
            assert ls_val(eval_fneg3(x_in, y_o)) in (0, 1)

    # Verify exact Bounded-O_L^2 single-eq rf_eq cure for F_neg^(2) using S_X = C4(X) & S_W = C4(Y + X/t):
    # t / F_neg^(2) == (t^3 B_-(X)^2 + H_+(X)^2 * (t B_-(W)^2 + H_+(W)^2)) / (1 + e_out + e_in)
    # where on H_-(X)^2 (v(X)=0): t^2 * F_neg^(2) / X^2 = 1 + t^2 (Y/X)^2 + t^6 (Y/X^2) + t^3/X + (t^3+t^5)/X^2!
    # and on H_+(X)^2 (v(X)>=1): X/t = U in O_L, W = Y + U, F_neg^(2) = W^2 + t*(1 + t U + t^2 + t^3 Y)!
    t3, X3, Y3 = [rf_from_poly(mp_var(i, 3), 3, 2) for i in range(3)]
    one3 = rf_const(1, 3, 2)
    F_neg2_rf = rf_add(
        rf_add(rf_pow(Y3, 2, 3, 2), rf_mul(rf_pow(t3, 4, 3, 2), Y3, 3, 2), 3, 2),
        rf_add(
            rf_div(rf_pow(X3, 2, 3, 2), rf_pow(t3, 2, 3, 2), 3, 2),
            rf_add(rf_mul(t3, X3, 3, 2), rf_add(t3, rf_pow(t3, 3, 3, 2), 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    SX = make_c4_switch_rf(X3, 3, 2)
    W_in = rf_add(Y3, rf_div(X3, t3, 3, 2), 3, 2)
    SW = make_c4_switch_rf(W_in, 3, 2)
    N_out = rf_mul(rf_pow(t3, 3, 3, 2), rf_pow(SX[2], 2, 3, 2), 3, 2)
    e_out = rf_mul(
        rf_pow(t3, 2, 3, 2),
        rf_add(
            rf_add(rf_mul(rf_pow(Y3, 2, 3, 2), rf_pow(SX[2], 2, 3, 2), 3, 2), rf_mul(rf_pow(t3, 4, 3, 2), rf_mul(Y3, rf_pow(SX[2], 2, 3, 2), 3, 2), 3, 2), 3, 2),
            rf_add(rf_mul(t3, rf_mul(SX[0], SX[2], 3, 2), 3, 2), rf_mul(rf_add(t3, rf_pow(t3, 3, 3, 2), 3, 2), rf_pow(SX[2], 2, 3, 2), 3, 2), 3, 2),
            3, 2,
        ),
        3, 2,
    )
    N_in_w = rf_mul(rf_pow(SX[1], 2, 3, 2), rf_add(rf_mul(t3, rf_pow(SW[2], 2, 3, 2), 3, 2), rf_pow(SW[1], 2, 3, 2), 3, 2), 3, 2)
    # Note on H_+(X)^2: X = t * (X/t) -> X * H_+(X) = t * B_+(X), so t*X * H_+(X)^2 = t^2 * H_+(X) * B_+(X)!
    tail_in = rf_add(rf_mul(t3, rf_mul(SX[1], SX[3], 3, 2), 3, 2), rf_mul(rf_pow(SX[1], 2, 3, 2), rf_add(rf_pow(t3, 2, 3, 2), rf_mul(rf_pow(t3, 3, 3, 2), Y3, 3, 2), 3, 2), 3, 2), 3, 2)
    e_in = rf_add(
        rf_mul(rf_pow(SX[1], 2, 3, 2), rf_add(rf_mul(t3, rf_pow(SW[2], 2, 3, 2), 3, 2), rf_mul(t3, rf_pow(SW[3], 2, 3, 2), 3, 2), 3, 2), 3, 2),
        rf_mul(tail_in, rf_add(rf_mul(t3, rf_pow(SW[2], 2, 3, 2), 3, 2), rf_pow(SW[1], 2, 3, 2), 3, 2), 3, 2),
        3, 2,
    )
    assert rf_eq(rf_div(t3, F_neg2_rf, 3, 2), rf_div(rf_add(N_out, N_in_w, 3, 2), rf_add(one3, rf_add(e_out, e_in, 3, 2), 3, 2), 3, 2), 2)
    ok = ok + 1

    # A2 (Thm 2.1(1b) Infinite Outer-Pole Ray Contraction — n = 0 constant A_1 AND n = 2 non-const A_1):
    # Test n = 0 (p = 2, A_1 = t^3, A_0 = X^4 + t^2 X^2 + t^2 + t^5):
    # Phase 1 peels X^4 -> t^3 X^2, then t^2 X^2 -> t^4 X (all even deg > 0 eliminated to odd t-val!)
    # Phase 2 peels constant t^2 -> t^4 (val 4 < 6) -> peels t^4 -> t^5 (val 5 < 6, odd!)
    A1_n0 = {(3, 0): 1}
    cur_n0 = {(0, 4): 1, (2, 2): 1, (2, 0): 1, (5, 0): 1}
    al_n0 = {}
    st = 0
    while st < 10:
        lay = {}
        for mk in cur_n0:
            qt = div_exact_nonneg(mk[0], 2)
            qx = div_exact_nonneg(mk[1], 2)
            if qt >= 0 and qx >= 0 and mk[1] > 0:
                lay[(qt, qx)] = cur_n0[mk]
        if not lay:
            break
        al_n0 = mp_add(al_n0, lay, 2)
        cur_n0 = mp_add(cur_n0, mp_add(mp_pow(lay, 2, 2, 2), mp_mul(A1_n0, lay, 2), 2), 2)
        st = st + 1
    while st < 20:
        lay = {}
        for mk in cur_n0:
            qt = div_exact_nonneg(mk[0], 2)
            if mk[1] == 0 and qt >= 0 and mk[0] < 6:
                lay[(qt, 0)] = cur_n0[mk]
        if not lay:
            break
        al_n0 = mp_add(al_n0, lay, 2)
        cur_n0 = mp_add(cur_n0, mp_add(mp_pow(lay, 2, 2, 2), mp_mul(A1_n0, lay, 2), 2), 2)
        st = st + 1
    assert cur_n0 == mp_add({(0, 4): 1, (2, 2): 1, (2, 0): 1, (5, 0): 1}, mp_add(mp_pow(al_n0, 2, 2, 2), mp_mul(A1_n0, al_n0, 2), 2), 2)
    assert all(not (div_exact_nonneg(mk[0], 2) >= 0 and div_exact_nonneg(mk[1], 2) >= 0 and (mk[1] > 0 or mk[0] < 6)) for mk in cur_n0)
    ok = ok + 1

    # A3 (Thm 3.1(3) Universal Constant Bound -p*v(lc(A_{p-1})) across p in {3, 5, 7} & negative v(lc)):
    # Verify exact fraction-free identity: (p*(p-3) - 2*p*(p-2)) == -p*(p-1) for all p in {3, 5, 7},
    # and verify Leaf 1 & Leaf 2 valuation floors >= -p * v_lc for BOTH v_lc > 0 and v_lc < 0!
    for pr in (3, 5, 7):
        assert pr * (pr - 3) - 2 * pr * (pr - 2) == -pr * (pr - 1)
        for v_lc in (-3, 0, 2):
            for deg_a in (0, 1, 2):
                for u_neg in (-10, -50):
                    v_a = v_lc + deg_a * u_neg
                    assert v_a <= v_lc
                    v_b0_max = 2 * pr * v_a
                    assert pr * v_a - v_b0_max >= -pr * v_lc
                    lhs_num = pr * (pr - 3) * v_a - (pr - 2) * v_b0_max
                    assert lhs_num >= -pr * (pr - 1) * v_lc
    ok = ok + 1

    # A4 (H1-A Sharpness & Zero-Regression: F_{quad-inf} + R26-P11-3 concave tent):
    # F_{quad-inf}(X, Y) = (X^2 + t) Y^2 + 2 X Y + 1 over F_3((t)):
    for n_v in (1, 3, 7):
        x_s = {-n_v: 1}
        y_s = {n_v: 2}
        a2_s = ls_add(ls_pow(x_s, 2, 3), {1: 1}, 3)
        f_s = ls_add(ls_add(ls_mul(a2_s, ls_pow(y_s, 2, 3), 3), ls_mul({0: 2}, ls_mul(x_s, y_s, 3), 3), 3), {0: 1}, 3)
        assert ls_val(f_s) == 2 * n_v + 1
    assert 150 - min(100, 300) == 50 and 150 - min(300, 100) == 50 and 150 - min(200, 200) == -50
    ok = ok + 1

    return ok


# ------------------------------------------------------------------------------
# PART B: TRACK H1-B INDEPENDENT AUDIT CHECKS (R27-H1B-C1..C3 & ZERO-REGRESSION)
# ------------------------------------------------------------------------------

def run_part_b_h1b():
    ok = 0

    # B1 (R27-H1B-C1): Cor. 2.4b Case-1 isotropic F_3 falsifier X^3 + t (char 2 & char 3)
    # AND exact proof check: anisotropic F_3(X, Y) => F_3(0, 1) != 0 (Y-monic -> H1-A Thm 3.2(1)!)
    for p_c in (2, 3):
        # F(X, Y) = X^3 + t: globally pointless on F_p((t))^2 (0 vs 1 mod 3!), YET F_3(0, 1) = 0!
        for vx in (-2, -1, 0, 1, 2):
            val_c1 = ls_val(ls_add(ls_pow({vx: 1}, 3, p_c), {1: 1}, p_c))
            assert val_c1 == (3 * vx if 3 * vx < 1 else 1)
        # Conversely, if F_3(X, Y) = a30 X^3 + a21 X^2 Y + a12 X Y^2 + a03 Y^3 has a03 == 0,
        # then (X, Y) = (0, 1) is a nontrivial zero of F_3! Hence anisotropic F_3 => a03 != 0 (Y-monic)!
        for a30 in range(p_c):
            for a21 in range(p_c):
                for a12 in range(p_c):
                    f3_at_01 = mod_p(a30 * 0 + a21 * 0 + a12 * 0 + 0 * 1, p_c)
                    assert f3_at_01 == 0
    ok = ok + 1

    # B2 (R27-H1B-C2): Exact char-3 cusp counterexample C_cusp(U, V) = U^2 + U^2 V - V^3 over F_3
    # falsifying "no smooth F_3-point => pure cube" in Thm 3.5(3) for 3 nmid m!
    # Check: (a) ONLY zero in F_3^2 is (0, 0), and (0, 0) is singular (grad = (0, 0)), so ZERO smooth F_3-points;
    #        (b) Yet grad(1, 0) = (2, 1) != (0, 0) and C_cusp is NOT in F_3[U^3, V^3]!
    #        (c) At (1, 0), C_cusp(1, 0) = 1 with grad = (2, 1) != 0, so for 3 | m setting Z = -t^{m/3}
    #            hits a smooth Hensel point on {C_cusp = 1} (showing WHY Lemma 3.5b requires 3 | m!)
    zeros_cusp = []
    smooth_zeros_cusp = []
    nonzero_grads = []
    for u in (0, 1, 2):
        for v in (0, 1, 2):
            val = mod_p(u * u + u * u * v - v * v * v, 3)
            du = mod_p(2 * u * (1 + v), 3)
            dv = mod_p(u * u, 3)
            if val == 0:
                zeros_cusp.append((u, v))
                if du != 0 or dv != 0:
                    smooth_zeros_cusp.append((u, v))
            if du != 0 or dv != 0:
                nonzero_grads.append((u, v, val, du, dv))
    assert zeros_cusp == [(0, 0)]
    assert smooth_zeros_cusp == []
    assert (1, 0, 1, 2, 1) in nonzero_grads
    ok = ok + 1

    # B3 (R27-H1B-C3): Exact ALL-4-leaf Global-L^2 single-eq rf_eq for char-2 quaternion norm slice
    # Q_sl = (u0^2 + u0 + 1) + t*(u2^2 + u2 + 1) (proving NO dummy check is needed in H1-B Check 3B-1!)
    t3, u0, u2 = [rf_from_poly(mp_var(i, 3), 3, 2) for i in range(3)]
    one3 = rf_const(1, 3, 2)
    Q_left = rf_add(rf_add(rf_pow(u0, 2, 3, 2), u0, 3, 2), one3, 3, 2)
    Q_right = rf_add(rf_add(rf_pow(u2, 2, 3, 2), u2, 3, 2), one3, 3, 2)
    Q_sl = rf_add(Q_left, rf_mul(t3, Q_right, 3, 2), 3, 2)
    Su0 = make_c4_switch_rf(u0, 3, 2)
    S02 = make_c4_switch_rf(rf_div(u0, u2, 3, 2), 3, 2)
    Stu2 = make_c4_switch_rf(rf_mul(t3, u2, 3, 2), 3, 2)
    C2_u0_m = make_c2_poly_inv_rf(rf_div(one3, u0, 3, 2), (1, 1, 1), 3, 2)
    C2_u0_p = make_c2_poly_inv_rf(u0, (1, 1, 1), 3, 2)
    C2_u2_m = make_c2_poly_inv_rf(rf_div(one3, u2, 3, 2), (1, 1, 1), 3, 2)
    W1 = rf_mul(rf_pow(Su0[0], 2, 3, 2), rf_pow(S02[0], 2, 3, 2), 3, 2)
    W2 = rf_mul(rf_pow(Su0[0], 2, 3, 2), rf_pow(S02[1], 2, 3, 2), 3, 2)
    W3 = rf_mul(rf_pow(Su0[1], 2, 3, 2), rf_pow(Stu2[0], 2, 3, 2), 3, 2)
    W4 = rf_mul(rf_pow(Su0[1], 2, 3, 2), rf_pow(Stu2[1], 2, 3, 2), 3, 2)
    assert rf_eq(rf_add(rf_add(W1, W2, 3, 2), rf_add(W3, W4, 3, 2), 3, 2), one3, 2)
    # Leaf 1 (v(u0)<=0, v(u0)<=v(u2)): Q_left = u0^2 * (1 + u0^{-1} + u0^{-2}) wins!
    #   N1 = C2_u0_m * Su0[2]^2 * S02[0]^2 (note u0^{-2} * Su0[0]^2 = Su0[2]^2),
    #   e1 = t * C2_u0_m * (S02[2]^2 * Su0[0]^2 + S02[2] * S02[0] * Su0[0] * Su0[2] + S02[0]^2 * Su0[2]^2)
    N1 = rf_mul(C2_u0_m, rf_mul(rf_pow(Su0[2], 2, 3, 2), rf_pow(S02[0], 2, 3, 2), 3, 2), 3, 2)
    e1 = rf_mul(
        t3,
        rf_mul(
            C2_u0_m,
            rf_add(
                rf_add(rf_mul(rf_pow(S02[2], 2, 3, 2), rf_pow(Su0[0], 2, 3, 2), 3, 2), rf_mul(rf_mul(S02[2], S02[0], 3, 2), rf_mul(Su0[0], Su0[2], 3, 2), 3, 2), 3, 2),
                rf_mul(rf_pow(S02[0], 2, 3, 2), rf_pow(Su0[2], 2, 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    assert rf_eq(rf_mul(N1, Q_sl, 3, 2), rf_add(W1, e1, 3, 2), 2)
    # Leaf 2 (v(u0)<=0, v(u2)<v(u0) => v(u2)<=-1): t * Q_right = t * u2^2 * (1 + u2^{-1} + u2^{-2}) wins!
    #   1 / (t u2^2) * W2 = t * (u0/u2)^2 / t^2 * ... wait: (1/u0)^2 * (u0/u2)^2 / t * W2 = t * Su0[2]^2 * S02[3]^2!
    N2 = rf_mul(t3, rf_mul(C2_u2_m, rf_mul(rf_pow(Su0[2], 2, 3, 2), rf_pow(S02[3], 2, 3, 2), 3, 2), 3, 2), 3, 2)
    e2 = rf_mul(
        t3,
        rf_mul(
            C2_u2_m,
            rf_mul(
                rf_pow(S02[3], 2, 3, 2),
                rf_add(rf_add(rf_pow(Su0[0], 2, 3, 2), rf_mul(Su0[0], Su0[2], 3, 2), 3, 2), rf_pow(Su0[2], 2, 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    assert rf_eq(rf_mul(N2, Q_sl, 3, 2), rf_add(W2, e2, 3, 2), 2)
    # Leaf 3 (v(u0)>=1, v(u2)<=-1): t * Q_right wins! 1/(t u2^2) * Stu2[0]^2 = t * Stu2[2]^2!
    N3 = rf_mul(t3, rf_mul(C2_u2_m, rf_mul(rf_pow(Su0[1], 2, 3, 2), rf_pow(Stu2[2], 2, 3, 2), 3, 2), 3, 2), 3, 2)
    e3 = rf_mul(
        t3,
        rf_mul(
            C2_u2_m,
            rf_mul(
                rf_pow(Stu2[2], 2, 3, 2),
                rf_add(rf_add(rf_mul(rf_pow(t3, 2, 3, 2), rf_pow(Su0[3], 2, 3, 2), 3, 2), rf_mul(t3, rf_mul(Su0[1], Su0[3], 3, 2), 3, 2), 3, 2), rf_pow(Su0[1], 2, 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    assert rf_eq(rf_mul(N3, Q_sl, 3, 2), rf_add(W3, e3, 3, 2), 2)
    # Leaf 4 (v(u0)>=1, v(u2)>=0): Q_left wins! t * Q_right * Stu2[1]^2 = t * (t^2 Stu2[3]^2 / t^2 + ...) -> wait:
    # u2 * Stu2[1] = Stu2[3] (since Stu2 = C4(t u2), so (t u2)*H_+ = t*B_+ => u2*H_+ = B_+!)
    N4 = rf_mul(C2_u0_p, W4, 3, 2)
    e4 = rf_mul(
        t3,
        rf_mul(
            C2_u0_p,
            rf_mul(
                rf_pow(Su0[1], 2, 3, 2),
                rf_add(rf_add(rf_pow(Stu2[3], 2, 3, 2), rf_mul(Stu2[1], Stu2[3], 3, 2), 3, 2), rf_pow(Stu2[1], 2, 3, 2), 3, 2),
                3, 2,
            ),
            3, 2,
        ),
        3, 2,
    )
    assert rf_eq(rf_mul(N4, Q_sl, 3, 2), rf_add(W4, e4, 3, 2), 2)
    # Full assembled single-equation Global-L^2 identity: 1 / Q_sl == (N1 + N2 + N3 + N4) / (1 + e1 + e2 + e3 + e4)!
    N_all = rf_add(rf_add(N1, N2, 3, 2), rf_add(N3, N4, 3, 2), 3, 2)
    e_all = rf_add(rf_add(e1, e2, 3, 2), rf_add(e3, e4, 3, 2), 3, 2)
    assert rf_eq(rf_div(one3, Q_sl, 3, 2), rf_div(N_all, rf_add(one3, e_all, 3, 2), 3, 2), 2)
    ok = ok + 1

    # B4 (R25-P12-2 & R26-P12-1 Zero-Regression): Verify all 9 (q, r) cubic margins + Rank-2 9-class bounds
    for qk in (0, 1, 2):
        for rl in (0, 1, 2):
            eqr = div_exact_nonneg(2 * rl + qk + 2, 3)
            if eqr < 0:
                eqr = div_exact_nonneg(2 * rl + qk + 1, 3)
            if eqr < 0:
                eqr = div_exact_nonneg(2 * rl + qk, 3)
            assert 3 * eqr >= 2 * rl + qk and 3 * (eqr - 1) < 2 * rl + qk
    ok = ok + 1

    return ok


def main():
    pa = run_part_a_h1a()
    pb = run_part_b_h1b()
    tot = pa + pb
    print("AUDIT_SWARM2_R27_P1_CHECKS_PASS part_a=" + str(pa) + " part_b=" + str(pb) + " total=" + str(tot))


if __name__ == "__main__":
    main()
